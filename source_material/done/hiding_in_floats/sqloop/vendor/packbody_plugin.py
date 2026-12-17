#!/usr/bin/env python3
r"""packbody_plugin.py -- PackBody as one plugin file for squares_in_squares.

Drop it into scripts/ and run it from the repository root.

    python3 scripts/packbody_plugin.py selftest
    python3 scripts/packbody_plugin.py full                 # polish every beaten row, propagate, stage
    python3 scripts/packbody_plugin.py promote              # dry run: what a promotion would change
    python3 scripts/packbody_plugin.py promote --write      # change submission.csv and table.json
    python3 scripts/packbody_plugin.py evolve --n 40-41 --minutes 60
    python3 scripts/packbody_plugin.py model --n 5,11,17 --poly 18

Outputs go to workspace/push/packbody/.  Only `promote --write` touches the
delivered table, and it takes a backup first.

DISCIPLINE (DIRECTORS-NOTE section 1).  Search is a discovery instrument: it is
floating point and uses seeded pseudo-random streams, and it only proposes.  The
verdicts are exact: `Fraction` separating-axis certificates here, plus this
repository's own verify_certificates, true_geom, sqscore and packlib at staging.

Needs: Python 3, numpy, scipy (for the HiGHS linear solver) and a C++17
compiler.  Optional: mpmath (only for `model --poly`).  Tested on Linux only:
Python 3.13, and the selftest also on 3.10.

This file is generated from the PackBody package; sections below are its modules.
"""
from __future__ import annotations

import argparse
import csv
import ctypes as C
import html
import json
import math
import os
import shutil
import subprocess
import sys
import tempfile
import time
import types
from concurrent.futures import ProcessPoolExecutor, as_completed
from decimal import Decimal as D
from decimal import localcontext
from fractions import Fraction as F

os.environ.setdefault("OMP_NUM_THREADS", "1")

import numpy as np
from scipy.optimize import linprog, nnls
from scipy.sparse import coo_matrix
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__))


CPP_SOURCE = r'''
// packcore.cpp : the "muscle" of PackBody.
// n unit squares in the box [0,L]^2.  State = (x,y,theta) per square.
//
// Pair energy.  Two convex squares are disjoint iff some edge normal of one of
// them separates them.  For a face (owner A, outward normal m) the cost of
// separating B beyond that face is  sum over B's 4 corners c of
//      max(0, 1/2 - m.(c - pA))^2
// and the pair energy is the minimum over the 8 faces.  It is zero exactly when
// the pair does not overlap.  Using all four corners (not only the deepest one)
// gives face-to-face contacts a torque that aligns them.
//
// The search is floating point.  Nothing here is a proof: packbody/certify.py
// re-checks every kept result in exact rational arithmetic.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <vector>

namespace {

const double PI = 3.14159265358979323846;
const double HX[4] = {0.5, -0.5, -0.5, 0.5};
const double HY[4] = {0.5, 0.5, -0.5, -0.5};

struct Rng {  // deterministic counter generator (splitmix64)
  uint64_t s;
  explicit Rng(uint64_t seed) : s(seed) {}
  uint64_t next() {
    uint64_t z = (s += 0x9E3779B97F4A7C15ULL);
    z = (z ^ (z >> 30)) * 0xBF58476D1CE4E5B9ULL;
    z = (z ^ (z >> 27)) * 0x94D049BB133111EBULL;
    return z ^ (z >> 31);
  }
  double u() { return (next() >> 11) * (1.0 / 9007199254740992.0); }
  double r(double a, double b) { return a + (b - a) * u(); }
  int i(int n) { return int(next() % uint64_t(n)); }
  double g() {  // standard normal
    double a = u(), b = u();
    return std::sqrt(-2.0 * std::log(a + 1e-300)) * std::cos(2 * PI * b);
  }
};

struct Body {
  int n;
  double L;
  std::vector<double> c, s, ox, oy;  // cos, sin, corner offsets
  std::vector<int> pairs;
  std::vector<double> ref;
  std::vector<double> stress;  // per-square energy from the last evaluation
  Body(int n_, double L_) : n(n_), L(L_), c(n_), s(n_), ox(4 * n_), oy(4 * n_), stress(n_) {}

  void neighbours(const double* z) {
    const double reach = 1.4143 + 0.3;
    pairs.clear();
    for (int i = 0; i < n; ++i)
      for (int j = i + 1; j < n; ++j) {
        double dx = z[3 * j] - z[3 * i], dy = z[3 * j + 1] - z[3 * i + 1];
        if (dx * dx + dy * dy < reach * reach) { pairs.push_back(i); pairs.push_back(j); }
      }
    ref.assign(z, z + 3 * n);
  }
  bool stale(const double* z) const {
    if ((int)ref.size() != 3 * n) return true;
    for (int i = 0; i < n; ++i) {
      double dx = z[3 * i] - ref[3 * i], dy = z[3 * i + 1] - ref[3 * i + 1];
      if (dx * dx + dy * dy > 0.15 * 0.15) return true;
    }
    return false;
  }

  double eval(const double* z, double* gr) {
    if (stale(z)) neighbours(z);
    std::memset(gr, 0, sizeof(double) * 3 * n);
    std::fill(stress.begin(), stress.end(), 0.0);
    double E = 0;
    for (int i = 0; i < n; ++i) {
      c[i] = std::cos(z[3 * i + 2]);
      s[i] = std::sin(z[3 * i + 2]);
      double e = 0;
      for (int k = 0; k < 4; ++k) {
        double rx = HX[k] * c[i] - HY[k] * s[i], ry = HX[k] * s[i] + HY[k] * c[i];
        ox[4 * i + k] = rx; oy[4 * i + k] = ry;
        double px = z[3 * i] + rx, py = z[3 * i + 1] + ry;
        double vx = px < 0 ? px : (px > L ? px - L : 0.0);
        double vy = py < 0 ? py : (py > L ? py - L : 0.0);
        if (vx != 0 || vy != 0) {
          e += vx * vx + vy * vy;
          gr[3 * i] += 2 * vx;
          gr[3 * i + 1] += 2 * vy;
          gr[3 * i + 2] += 2 * (vx * (-ry) + vy * rx);
        }
      }
      E += e;
      stress[i] += e;
    }
    for (size_t p = 0; p < pairs.size(); p += 2) {
      int i = pairs[p], j = pairs[p + 1];
      double dx = z[3 * j] - z[3 * i], dy = z[3 * j + 1] - z[3 * i + 1];
      if (dx * dx + dy * dy >= 2.0) continue;
      double best = 1e300;
      int bA = -1, bB = -1; double bmx = 0, bmy = 0;
      for (int o = 0; o < 2; ++o) {
        int A = o ? j : i, B = o ? i : j;
        double qx = o ? -dx : dx, qy = o ? -dy : dy;
        for (int f = 0; f < 4; ++f) {
          double mx, my;
          if (f == 0) { mx = c[A]; my = s[A]; }
          else if (f == 1) { mx = -s[A]; my = c[A]; }
          else if (f == 2) { mx = -c[A]; my = -s[A]; }
          else { mx = s[A]; my = -c[A]; }
          double proj = mx * qx + my * qy;
          if (proj <= 0) continue;
          double e = 0;
          for (int k = 0; k < 4; ++k) {
            double d = 0.5 - proj - (mx * ox[4 * B + k] + my * oy[4 * B + k]);
            if (d > 0) e += d * d;
            if (e >= best) break;
          }
          if (e < best) { best = e; bA = A; bB = B; bmx = mx; bmy = my; }
          if (e == 0) goto done;
        }
      }
    done:
      if (bA < 0) {  // coincident centres: push apart along x
        best = 4.0; gr[3 * i] += 4; gr[3 * j] -= 4; E += best;
        continue;
      }
      if (best <= 0) continue;
      E += best; stress[i] += best; stress[j] += best;
      {
        double qx = z[3 * bB] - z[3 * bA], qy = z[3 * bB + 1] - z[3 * bA + 1];
        double proj = bmx * qx + bmy * qy;
        for (int k = 0; k < 4; ++k) {
          double rx = ox[4 * bB + k], ry = oy[4 * bB + k];
          double d = 0.5 - proj - (bmx * rx + bmy * ry);
          if (d <= 0) continue;
          double w = -2 * d;
          gr[3 * bB] += w * bmx;      gr[3 * bB + 1] += w * bmy;
          gr[3 * bA] -= w * bmx;      gr[3 * bA + 1] -= w * bmy;
          gr[3 * bB + 2] += w * (bmx * (-ry) + bmy * rx);
          // dm/dthetaA = (-my, mx)
          gr[3 * bA + 2] += w * (-bmy * (qx + rx) + bmx * (qy + ry));
        }
      }
    }
    return E;
  }

  // L-BFGS with backtracking; returns the final energy.
  double relax(std::vector<double>& z, int iters) {
    const int M = 10, N = 3 * n;
    std::vector<double> g(N), q(N), zn(N), gn(N), S(M * N), Y(M * N), rho(M), al(M);
    ref.clear();
    double E = eval(z.data(), g.data());
    int used = 0, head = 0, slow = 0;
    for (int it = 0; it < iters && E > 1e-26; ++it) {
      q = g;
      for (int h = 0; h < used; ++h) {
        int k = (head - 1 - h + M) % M;
        double d = 0;
        for (int t = 0; t < N; ++t) d += S[k * N + t] * q[t];
        al[k] = rho[k] * d;
        for (int t = 0; t < N; ++t) q[t] -= al[k] * Y[k * N + t];
      }
      if (used) {
        int k = (head - 1 + M) % M;
        double sy = 0, yy = 0;
        for (int t = 0; t < N; ++t) { sy += S[k * N + t] * Y[k * N + t]; yy += Y[k * N + t] * Y[k * N + t]; }
        double gam = sy / yy;
        for (int t = 0; t < N; ++t) q[t] *= gam;
      } else {
        for (int t = 0; t < N; ++t) q[t] *= 0.25;
      }
      for (int h = used - 1; h >= 0; --h) {
        int k = (head - 1 - h + M) % M;
        double d = 0;
        for (int t = 0; t < N; ++t) d += Y[k * N + t] * q[t];
        double b = rho[k] * d;
        for (int t = 0; t < N; ++t) q[t] += S[k * N + t] * (al[k] - b);
      }
      double gd = 0, mx = 0;
      for (int t = 0; t < N; ++t) { gd -= g[t] * q[t]; mx = std::max(mx, std::fabs(q[t])); }
      if (gd >= 0) {  // not a descent direction: reset memory
        used = 0; gd = 0; mx = 0;
        for (int t = 0; t < N; ++t) { q[t] = 0.25 * g[t]; gd -= g[t] * q[t]; mx = std::max(mx, std::fabs(q[t])); }
        if (gd >= 0) break;
      }
      double step = mx > 0.2 ? 0.2 / mx : 1.0;
      double En = 0; bool ok = false;
      for (int ls = 0; ls < 30; ++ls) {
        for (int t = 0; t < N; ++t) zn[t] = z[t] - step * q[t];
        En = eval(zn.data(), gn.data());
        if (En <= E + 1e-4 * step * gd) { ok = true; break; }
        step *= 0.5;
      }
      if (!ok) break;
      double sy = 0;
      for (int t = 0; t < N; ++t) {
        S[head * N + t] = zn[t] - z[t];
        Y[head * N + t] = gn[t] - g[t];
        sy += S[head * N + t] * Y[head * N + t];
      }
      if (sy > 1e-30) { rho[head] = 1.0 / sy; head = (head + 1) % M; if (used < M) ++used; }
      else { used = 0; head = 0; }
      slow = (E - En < 1e-5 * E) ? slow + 1 : 0;
      z.swap(zn); g.swap(gn); E = En;
      if (slow > 40) break;
    }
    return eval(z.data(), g.data());
  }
};

// ---------------------------------------------------------------- reflexes
enum { OP_JITTER, OP_RELOCATE, OP_TWIST, OP_CLUSTER, OP_SWAP, OP_ALIGN, OP_BURST, OP_SLIDE, NOPS };

double pick_angle(const std::vector<double>& z, int n, Rng& r) {
  int k = r.i(5);
  if (k == 0) return 0.0;
  if (k == 1) return PI / 4;
  if (k == 2) return r.r(0, PI / 2);
  return z[3 * r.i(n) + 2] + (r.i(2) ? 0.0 : r.g() * 0.03);
}

void find_void(const std::vector<double>& z, int n, double L, int skip, Rng& r, double& bx, double& by) {
  double best = -1e9;
  for (int t = 0; t < 160; ++t) {
    double x = r.r(0.35, L - 0.35), y = r.r(0.35, L - 0.35);
    double m = std::min({x, L - x, y, L - y}) * 2.0;
    for (int i = 0; i < n && m > best; ++i) {
      if (i == skip) continue;
      double dx = z[3 * i] - x, dy = z[3 * i + 1] - y;
      m = std::min(m, std::sqrt(dx * dx + dy * dy));
    }
    if (m > best) { best = m; bx = x; by = y; }
  }
}

// prefer squares that carry little stress (rattlers) with probability 1/2
int pick_square(const std::vector<double>& stress, int n, Rng& r) {
  int a = r.i(n);
  if (r.i(2)) return a;
  for (int t = 0; t < 3; ++t) { int b = r.i(n); if (stress[b] < stress[a]) a = b; }
  return a;
}

void perturb(int op, std::vector<double>& z, int n, double L, const std::vector<double>& stress, Rng& r) {
  switch (op) {
    case OP_JITTER: {
      double a = std::exp(r.r(std::log(0.004), std::log(0.12)));
      for (int i = 0; i < n; ++i) { z[3 * i] += a * r.g(); z[3 * i + 1] += a * r.g(); z[3 * i + 2] += a * r.g(); }
    } break;
    case OP_RELOCATE: {
      int i = pick_square(stress, n, r);
      double x, y; find_void(z, n, L, i, r, x, y);
      z[3 * i] = x; z[3 * i + 1] = y; z[3 * i + 2] = pick_angle(z, n, r);
    } break;
    case OP_TWIST: {
      int m = 1 + r.i(3);
      for (int t = 0; t < m; ++t) { int i = r.i(n); z[3 * i + 2] = pick_angle(z, n, r); z[3 * i] += 0.05 * r.g(); z[3 * i + 1] += 0.05 * r.g(); }
    } break;
    case OP_CLUSTER: {
      int k = r.i(n);
      double cx = z[3 * k], cy = z[3 * k + 1], R = r.r(1.1, 2.4);
      double a = r.i(3) ? r.g() * 0.25 : (r.i(2) ? PI / 2 : PI / 4);
      for (int i = 0; i < n; ++i) {
        double dx = z[3 * i] - cx, dy = z[3 * i + 1] - cy;
        if (dx * dx + dy * dy > R * R) continue;
        z[3 * i] = cx + std::cos(a) * dx - std::sin(a) * dy;
        z[3 * i + 1] = cy + std::sin(a) * dx + std::cos(a) * dy;
        z[3 * i + 2] += a;
      }
    } break;
    case OP_SWAP: {
      int i = r.i(n), j = r.i(n);
      if (r.i(2)) std::swap(z[3 * i + 2], z[3 * j + 2]);
      else { std::swap(z[3 * i], z[3 * j]); std::swap(z[3 * i + 1], z[3 * j + 1]); z[3 * i + 2] += 0.1 * r.g(); }
    } break;
    case OP_ALIGN: {
      int k = r.i(n);
      double R = r.r(1.1, 2.0), a = r.i(3) ? z[3 * k + 2] : (r.i(2) ? 0.0 : PI / 4);
      for (int i = 0; i < n; ++i) {
        double dx = z[3 * i] - z[3 * k], dy = z[3 * i + 1] - z[3 * k + 1];
        if (dx * dx + dy * dy <= R * R) z[3 * i + 2] = a + 0.01 * r.g();
      }
    } break;
    case OP_BURST: {
      int k = r.i(n), m = 2 + r.i(3);
      std::vector<std::pair<double, int>> d;
      for (int i = 0; i < n; ++i) {
        double dx = z[3 * i] - z[3 * k], dy = z[3 * i + 1] - z[3 * k + 1];
        d.push_back({dx * dx + dy * dy, i});
      }
      std::sort(d.begin(), d.end());
      m = std::min(m, n);
      for (int t = 0; t < m; ++t) { int i = d[t].second; z[3 * i] += 0.6 * r.g(); z[3 * i + 1] += 0.6 * r.g(); z[3 * i + 2] = pick_angle(z, n, r); }
    } break;
    case OP_SLIDE: {
      int k = r.i(n), ax = r.i(2);
      double line = z[3 * k + 1 - ax], d = r.r(-0.8, 0.8);
      for (int i = 0; i < n; ++i)
        if (std::fabs(z[3 * i + 1 - ax] - line) < 0.5) z[3 * i + ax] += d;
    } break;
  }
  for (int i = 0; i < n; ++i) {
    z[3 * i] = std::min(std::max(z[3 * i], 0.4), L - 0.4);
    z[3 * i + 1] = std::min(std::max(z[3 * i + 1], 0.4), L - 0.4);
  }
}

}  // namespace

extern "C" {

int pb_nops() { return NOPS; }

double pb_energy(int n, double L, const double* z, double* grad) {
  Body b(n, L);
  return b.eval(z, grad);
}

double pb_relax(int n, double L, double* z, int iters) {
  Body b(n, L);
  std::vector<double> v(z, z + 3 * n);
  double E = b.relax(v, iters);
  std::memcpy(z, v.data(), sizeof(double) * 3 * n);
  return E;
}

// Monotone basin hopping at a fixed box side L.  z is updated to the best
// (lowest energy) state seen.  Returns the number of hops performed; stops early
// once the state is feasible (E < etol).
int pb_hop(int n, double L, double* z, uint64_t seed, int hops, int iters, double etol,
           const double* weights, double* out_E, int* tries, int* wins) {
  Body b(n, L);
  Rng r(seed);
  std::vector<double> cur(z, z + 3 * n), cand;
  double E = b.relax(cur, iters);
  std::vector<double> stress = b.stress;
  double tot = 0;
  for (int k = 0; k < NOPS; ++k) tot += weights[k];
  int h = 0;
  for (; h < hops && E > etol; ++h) {
    double x = r.u() * tot;
    int op = 0;
    while (op < NOPS - 1 && x >= weights[op]) x -= weights[op++];
    cand = cur;
    perturb(op, cand, n, L, stress, r);
    double En = b.relax(cand, iters);
    ++tries[op];
    if (En < E * (1.0 - 1e-3)) { cur.swap(cand); E = En; stress = b.stress; ++wins[op]; }
  }
  std::memcpy(z, cur.data(), sizeof(double) * 3 * n);
  *out_E = E;
  return h;
}

}  // extern "C"
'''

# ======================================================================== core
# The C++ muscle is carried as text and compiled on first use.
OPS = ["jitter", "relocate", "twist", "cluster", "swap", "align", "burst", "slide"]
_LIB = None


def _build_dir():
    return os.environ.get("PACKBODY_BUILD") or os.path.join(tempfile.gettempdir(), "packbody_build_%d" % os.getuid()
                                                            if hasattr(os, "getuid") else "packbody_build")


def _lib():
    global _LIB
    if _LIB is not None:
        return _LIB
    d = _build_dir()
    os.makedirs(d, mode=0o700, exist_ok=True)
    src = os.path.join(d, "packcore.cpp")
    lib = os.path.join(d, "packcore." + ("dylib" if sys.platform == "darwin" else "so"))
    old = open(src).read() if os.path.exists(src) else None
    if old != CPP_SOURCE or not os.path.exists(lib) or os.path.getmtime(lib) < os.path.getmtime(src):
        if old != CPP_SOURCE:
            with open(src, "w") as fh:
                fh.write(CPP_SOURCE)
        cxx = os.environ.get("CXX") or shutil.which("c++") or shutil.which("g++") or shutil.which("clang++")
        if not cxx:
            raise RuntimeError("No C++ compiler found. macOS: `xcode-select --install`; Linux: install g++.")
        part = lib + ".%d.part" % os.getpid()
        base = [cxx, "-O3", "-std=c++17", "-shared", "-fPIC", src, "-o", part]
        if subprocess.run(base[:2] + ["-march=native", "-ffp-contract=off"] + base[2:],
                          capture_output=True).returncode != 0:
            subprocess.run(base, check=True)
        os.replace(part, lib)
    h = C.CDLL(lib)
    dp = np.ctypeslib.ndpointer(np.float64, flags="C_CONTIGUOUS")
    ip = np.ctypeslib.ndpointer(np.int32, flags="C_CONTIGUOUS")
    h.pb_energy.restype = C.c_double
    h.pb_energy.argtypes = [C.c_int, C.c_double, dp, dp]
    h.pb_relax.restype = C.c_double
    h.pb_relax.argtypes = [C.c_int, C.c_double, dp, C.c_int]
    h.pb_hop.restype = C.c_int
    h.pb_hop.argtypes = [C.c_int, C.c_double, dp, C.c_uint64, C.c_int, C.c_int, C.c_double, dp,
                         C.POINTER(C.c_double), ip, ip]
    assert h.pb_nops() == len(OPS)
    _LIB = h
    return h


def _flat(state):
    return np.array(state, dtype=np.float64).reshape(-1).copy()


def energy(state, L):
    z = _flat(state)
    g = np.zeros_like(z)
    return _lib().pb_energy(len(z) // 3, L, z, g), g.reshape(-1, 3)


def hop(state, L, seed, hops, weights, iters=600, etol=1e-20):
    """Basin hopping at side L."""
    z = _flat(state)
    w = np.array(weights, dtype=np.float64)
    tries = np.zeros(len(OPS), dtype=np.int32)
    wins = np.zeros(len(OPS), dtype=np.int32)
    E = C.c_double()
    done = _lib().pb_hop(len(z) // 3, L, z, seed & (2**64 - 1), hops, iters, etol, w, C.byref(E), tries, wins)
    return z.reshape(-1, 3), E.value, done, tries, wins


core = types.SimpleNamespace(OPS=OPS, hop=hop, energy=energy)

# ==================================================================== geometry
# Float geometry shared by the squeeze, the senses and the brain.
#
# A state is an (n,3) array of (x, y, theta); a packing's side is the side of the
# smallest axis-parallel square covering all corners.


HALF = np.array([(0.5, 0.5), (-0.5, 0.5), (-0.5, -0.5), (0.5, -0.5)])
SQ2 = 2.0 ** 0.5


def corners(z):
    c, s = np.cos(z[:, 2]), np.sin(z[:, 2])
    ox = np.outer(c, HALF[:, 0]) - np.outer(s, HALF[:, 1])
    oy = np.outer(s, HALF[:, 0]) + np.outer(c, HALF[:, 1])
    return ox, oy


def near_pairs(z, reach):
    if len(z) < 2:
        return np.zeros((0, 2), dtype=int)
    return cKDTree(z[:, :2]).query_pairs(reach, output_type="ndarray")


def face_normals(theta):
    """(m,4,2) outward normals of the four faces."""
    a = theta[:, None] + np.arange(4)[None, :] * (np.pi / 2)
    return np.stack([np.cos(a), np.sin(a)], axis=2)


def inflation(z):
    """Smallest factor >= 1 for the centres that removes every overlap.

    For each pair: over the faces m of either square with m.(pB-pA) > 0, the pair
    is separated once  s * m.(pB-pA) >= 1/2 + extent_B(m).
    """
    P = near_pairs(z, SQ2 + 1e-9)
    if not len(P):
        return 1.0
    i, j = P[:, 0], P[:, 1]
    d = z[j, :2] - z[i, :2]
    best = np.full(len(P), np.inf)
    delta = z[j, 2] - z[i, 2]
    need = 0.5 + 0.5 * (np.abs(np.cos(delta)) + np.abs(np.sin(delta)))
    for owner, sign in ((i, 1.0), (j, -1.0)):
        proj = sign * np.einsum("mfk,mk->mf", face_normals(z[owner, 2]), d)
        with np.errstate(divide="ignore", invalid="ignore"):
            s = np.where(proj > 1e-9, need[:, None] / proj, np.inf)
        best = np.minimum(best, s.min(axis=1))
    return float(max(1.0, best.max()))


def normalise(z):
    """Make a state feasible by inflation, shift it to the origin; return (z, side)."""
    s = inflation(z)
    if not np.isfinite(s):
        return None, np.inf
    z = z.copy()
    z[:, :2] *= s
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    w, h = X.max() - X.min(), Y.max() - Y.min()
    L = max(w, h)
    z[:, 0] += -X.min() + (L - w) / 2
    z[:, 1] += -Y.min() + (L - h) / 2
    return z, float(L)


def tilted_count(z, tol=1e-4):
    a = np.mod(z[:, 2], np.pi / 2)
    return int(np.sum(np.minimum(a, np.pi / 2 - a) > tol))

# ====================================================================== tables
# Read the best-known table from a squares_in_squares checkout, and rescore.


def load(path):
    """{n: (side, state)} from workspace/submission/table.json."""
    with open(path) as fh:
        t = json.load(fh)
    return {int(k): (float(v["L"]), np.array(v["state"], dtype=float)) for k, v in t.items()}


def grid_side(n):
    r = math.isqrt(n)
    return r if r * r == n else r + 1

# ===================================================================== squeeze
# Squeeze: sequential linear programming down to a jammed local optimum.
#
# Each step picks, for every nearby pair, the face that currently separates it
# best, linearises the four corner constraints, and asks an LP (HiGHS) for the
# move that shrinks the box most inside a trust region.  The moved state is then
# made truly feasible by inflation, and the step is kept only if that feasible
# side went down.  So the side is monotone and every iterate is a real packing.
#
# The LP's dual multipliers are contact forces.  That is the engine's sense of
# touch.  In a degenerate jam the forces are not unique, so a square that carries
# none in this solution ("unloaded") is either free to move or merely redundant.


def _linearise(z, L, radius):
    n = len(z)
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    rows, cols, vals, rhs, owners = [], [], [], [], []
    count = 0
    # Within the trust region no constraint value can change by more than about
    # 8*radius, so anything slacker than that cannot become active and is dropped.
    window = 12 * radius + 1e-11

    # walls, written as  A d <= b
    for axis, V, dV in ((0, X, -oy), (1, Y, ox)):
        for upper in (False, True):
            slack = (L - V) if upper else V
            i, k = np.nonzero(slack < window)
            m = len(i)
            r = np.arange(count, count + m)
            sg = 1.0 if upper else -1.0
            rows += [r, r]
            cols += [3 * i + axis, 3 * i + 2]
            vals += [np.full(m, sg), sg * dV[i, k]]
            if upper:
                rows.append(r); cols.append(np.full(m, 3 * n)); vals.append(np.full(m, -1.0))
            rhs.append(slack[i, k])
            owners.append(np.stack([i, i], axis=1))
            count += m

    P = near_pairs(z, SQ2 + window)
    if len(P):
        i, j = P[:, 0], P[:, 1]
        gaps, normals, vals_all = [], [], []
        for A, B in ((i, j), (j, i)):
            N = face_normals(z[A, 2])                          # (m,4,2)
            qx = X[B] - z[A, 0][:, None]                       # (m,4 corners)
            qy = Y[B] - z[A, 1][:, None]
            v = N[:, :, 0:1] * qx[:, None, :] + N[:, :, 1:2] * qy[:, None, :] - 0.5
            gaps.append(v.min(axis=2)); normals.append(N); vals_all.append(v)
        G = np.concatenate(gaps, axis=1)                       # (m,8)
        pick = G.argmax(axis=1)
        mm = np.arange(len(P))
        side = pick // 4
        f = pick % 4
        A = np.where(side == 0, i, j)
        B = np.where(side == 0, j, i)
        N = np.where(side[:, None, None] == 0, normals[0], normals[1])[mm, f]
        v = np.where(side[:, None, None] == 0, vals_all[0][mm, f][:, None, :],
                     vals_all[1][mm, f][:, None, :])[:, 0, :]  # (m,4)
        pm, k = np.nonzero(v < window)
        m = len(pm)
        r = np.arange(count, count + m)
        a, b = A[pm], B[pm]
        mx, my = N[pm, 0], N[pm, 1]
        rx, ry = ox[b, k], oy[b, k]
        qx, qy = X[b, k] - z[a, 0], Y[b, k] - z[a, 1]
        # value + grad.d >= 0   ->   -grad.d <= value
        rows += [r] * 6
        cols += [3 * b, 3 * b + 1, 3 * a, 3 * a + 1, 3 * b + 2, 3 * a + 2]
        vals += [-mx, -my, mx, my, -(mx * (-ry) + my * rx), -(-my * qx + mx * qy)]
        rhs.append(v[pm, k])
        owners.append(np.stack([a, b], axis=1))
        count += m

    Am = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))),
                    shape=(count, 3 * n + 1)).tocsr()
    return Am, np.concatenate(rhs), np.concatenate(owners)


def _solve(z, L, radius, limit=30.0, method="highs"):
    n = len(z)
    A, b, owners = _linearise(z, L, radius)
    c = np.zeros(3 * n + 1); c[-1] = 1.0
    # solved in units of the radius, so solver tolerances stay relative to the step
    bounds = np.empty((3 * n + 1, 2))
    bounds[:, 0] = -1.0; bounds[:, 1] = 1.0
    bounds[-1] = (-4.0, 4.0)
    return linprog(c, A_ub=A, b_ub=b / radius, bounds=bounds, method=method,
                   options={"time_limit": limit}), owners


def contact_forces(z, L, radius=1e-6):
    """Share of the LP dual (contact force) carried by each square at a jammed state."""
    n = len(z)
    res, owners = _solve(z, L, radius)
    if res.status != 0:
        return None
    lam = np.maximum(-res.ineqlin.marginals, 0.0)
    forces = np.zeros(n)
    np.add.at(forces, owners[:, 0], lam)
    np.add.at(forces, owners[:, 1], lam)
    return forces


def squeeze(state, max_iter=120, radius=0.02, tol=1e-12, want_forces=False, deadline=None):
    """Return (state, side, info).  `state` may overlap slightly."""
    z, L = normalise(np.array(state, dtype=float))
    if z is None:
        return None, np.inf, {}
    n = len(z)
    it = 0
    for it in range(max_iter):
        if deadline is not None and time.time() > deadline:
            break
        limit = 30.0 if deadline is None else max(2.0, min(30.0, deadline - time.time()))
        res, _ = _solve(z, L, radius, limit)
        if res.status != 0:
            radius *= 0.25
            if radius < 1e-11:
                break
            continue
        predicted = -res.fun * radius
        d = res.x[:-1].reshape(n, 3) * radius
        zn, Ln = normalise(z + d)
        if Ln < L - 1e-14:
            ratio = (L - Ln) / max(predicted, 1e-300)
            z, L = zn, Ln
            if ratio > 0.6:
                radius = min(radius * 2.5, 0.08)
            elif ratio < 0.2:
                radius *= 0.5
        else:
            radius *= 0.2
        if radius < 1e-11 or predicted < tol:
            break
    info = {"iterations": it + 1}
    if want_forces:
        forces = contact_forces(z, L)
        if forces is not None:
            info["forces"] = forces
            info["unloaded"] = [int(k) for k in np.nonzero(forces < 1e-9)[0]]
    return z, L, info

# ===================================================================== certify
# Exact certification (standard library only; no float enters a verdict).
#
# A float state is converted once into rational data:
#     t = tan(theta/2) in Q  ->  cos = (1-t^2)/(1+t^2), sin = 2t/(1+t^2)
# so every square is exactly a unit square with rational corners.  Disjointness is
# then decided by the separating axis theorem in Fraction arithmetic, and the box
# side is the exact maximum extent.  A valid certificate proves  s(n) <= side.
#
#     python3 -m packbody.certify cert.json [more.json ...]


DEN = 10 ** 15


def _rat(x):
    return F(round(x * DEN), DEN)


def _square(x, y, t):
    d = 1 + t * t
    c, s = (1 - t * t) / d, 2 * t / d
    h = F(1, 2)
    pts = [(x + a * c - b * s, y + a * s + b * c) for a, b in ((h, h), (-h, h), (-h, -h), (h, -h))]
    return (x, y, c, s, pts)


def _separated(P, Q, clear=0):
    """True iff some face of P or of Q has the whole other square on its far side,
    at distance at least `clear`."""
    h = F(1, 2) + clear
    for A, B in ((P, Q), (Q, P)):
        x, y, c, s, _ = A
        for mx, my in ((c, s), (-s, c), (-c, -s), (s, -c)):
            if all(mx * (px - x) + my * (py - y) >= h for px, py in B[4]):
                return True
    return False


def check(squares, clear=0):
    """squares: list of (x, y, t) Fractions.  Returns (ok, side, message)."""
    S = [_square(*q) for q in squares]
    # Two unit squares can only overlap if their centres are closer than sqrt(2)
    # < 3/2, so with exact integer buckets of width 3/2 only adjacent buckets matter.
    cells = {}
    for i, q in enumerate(S):
        kx, ky = math.floor(q[0] * F(2, 3)), math.floor(q[1] * F(2, 3))
        for a in (-1, 0, 1):
            for b in (-1, 0, 1):
                for j in cells.get((kx + a, ky + b), ()):
                    dx, dy = q[0] - S[j][0], q[1] - S[j][1]
                    if dx * dx + dy * dy >= 2:      # circumcircles do not overlap
                        continue
                    if not _separated(S[j], q, clear):
                        return False, None, "squares %d and %d overlap" % (j, i)
        cells.setdefault((kx, ky), []).append(i)
    xs = [p[0] for q in S for p in q[4]]
    ys = [p[1] for q in S for p in q[4]]
    return True, max(max(xs) - min(xs), max(ys) - min(ys)), "ok"


def certify(state, clearance=1e-12):
    """Turn a float state into a verified certificate dict (or raise)."""
    eps = clearance
    for _ in range(12):
        sq = []
        for x, y, a in state:
            a = math.remainder(float(a), math.pi / 2)   # squares are 90-degree symmetric
            sq.append((_rat(float(x) * (1 + eps)), _rat(float(y) * (1 + eps)), _rat(math.tan(a / 2))))
        ok, side, msg = check(sq)
        if ok:
            ceil15 = -((-side.numerator * DEN) // side.denominator)
            return {"n": len(sq),
                    "side_upper_bound": "%d.%015d" % divmod(ceil15, DEN),
                    "side_exact": str(side),
                    "squares_x_y_tanhalf": [[str(v) for v in q] for q in sq]}
        eps *= 10
    raise ValueError("could not certify: " + msg)


def verify_certificate(cert):
    sq = [tuple(F(v) for v in q) for q in cert["squares_x_y_tanhalf"]]
    if len(sq) != cert["n"]:
        return False, "square count differs from n"
    ok, side, msg = check(sq)
    if not ok:
        return False, msg
    if side > F(cert["side_exact"]) or side > F(cert["side_upper_bound"]):
        return False, "claimed side is smaller than the true extent"
    return True, "s(%d) <= %s verified exactly" % (cert["n"], cert["side_upper_bound"])

# ===================================================================== genesis
# Ways a new body can be born.  All take a numpy Generator, so every birth is
# reproducible from (n, episode number, run seed).


QUARTER = math.pi / 2


def _angles(rng, m):
    base = rng.uniform(0, QUARTER)
    kind = rng.integers(0, 4, m)
    a = np.where(kind == 0, 0.0, rng.uniform(0, QUARTER, m))
    a = np.where(kind == 1, math.pi / 4, a)
    return np.where(kind == 2, base, a)


def scatter(n, L, rng):
    """Uniform random bodies."""
    z = np.empty((n, 3))
    z[:, :2] = rng.uniform(0.5, max(L - 0.5, 0.51), (n, 2))
    z[:, 2] = _angles(rng, n)
    return z


def crystal(n, L, rng):
    """A square lattice with holes, with one tilted grain (disc or diagonal band)."""
    k = grid_side(n)
    cells = np.array([(i, j) for i in range(k) for j in range(k)], dtype=float)
    cells = cells[rng.permutation(len(cells))[:n]]
    z = np.zeros((n, 3))
    z[:, :2] = (cells + 0.5) * (L / k)
    tilt = math.pi / 4 if rng.random() < 0.6 else rng.uniform(0.1, QUARTER - 0.1)
    if rng.random() < 0.5:                              # diagonal band
        s = 1.0 if rng.random() < 0.5 else -1.0
        d = z[:, 0] - s * z[:, 1] - (0 if s > 0 else L)
        hit = np.abs(d - rng.normal(0, 0.5)) < rng.uniform(0.6, 2.2)
    else:                                               # disc grain
        c = rng.uniform(0.25 * L, 0.75 * L, 2)
        hit = np.linalg.norm(z[:, :2] - c, axis=1) < rng.uniform(0.8, 0.45 * L + 0.8)
    z[hit, 2] = tilt
    z[:, :2] += rng.normal(0, 0.08, (n, 2))
    z[:, 2] += rng.normal(0, 0.03, n)
    return z


def void_point(z, L, rng, samples=600):
    p = rng.uniform(0.4, max(L - 0.4, 0.41), (samples, 2))
    d = np.linalg.norm(p[:, None, :] - z[None, :, :2], axis=2).min(axis=1) if len(z) else np.ones(samples)
    wall = 2 * np.minimum(p, L - p).min(axis=1)
    return p[np.argmax(np.minimum(d, wall))]


def remove_one(z, forces, rng):
    """Child with one square fewer: prefer one that carries no force."""
    if forces is not None and rng.random() < 0.7:
        order = np.argsort(forces + 1e-6 * rng.random(len(z)))
        k = order[rng.integers(0, min(4, len(z)))]
    else:
        k = rng.integers(0, len(z))
    return np.delete(z, k, axis=0)


def add_one(z, L, rng):
    """Child with one square more, born in the largest void."""
    p = void_point(z, L, rng)
    a = z[rng.integers(0, len(z)), 2] if len(z) and rng.random() < 0.6 else _angles(rng, 1)[0]
    return np.vstack([z, [p[0], p[1], a]])


def graft(a, La, b, Lb, n, L, rng):
    """Cut two parents along one random line and join the halves."""
    t = rng.uniform(0, 2 * math.pi)
    u = np.array([math.cos(t), math.sin(t)])
    A = a.copy(); A[:, :2] *= L / La
    B = b.copy(); B[:, :2] *= L / Lb
    if rng.random() < 0.5:                               # random mirror of one parent
        B[:, 0] = L - B[:, 0]; B[:, 2] = -B[:, 2]
    pa = (A[:, :2] - L / 2) @ u
    cut = np.quantile(pa, rng.uniform(0.25, 0.75))
    child = np.vstack([A[pa <= cut], B[(B[:, :2] - L / 2) @ u > cut]])
    while len(child) > n:
        d = np.linalg.norm(child[:, None, :2] - child[None, :, :2], axis=2) + 9 * np.eye(len(child))
        child = np.delete(child, int(np.argmin(d.min(axis=1))), axis=0)
    while len(child) < n:
        child = add_one(child, L, rng)
    return child


def l_strip(z, L, n_target):
    """Exact growth: wrap a unit-wide L-shaped strip round a packing of side L,
    giving side L+1 and room for 2*floor(L)+1 more squares.  Returns None if
    that is not enough to reach n_target."""
    m = n_target - len(z)
    k = int(math.floor(L + 1e-9))
    if m < 0 or m > 2 * k + 1:
        return None
    ox, oy = corners(z)
    z = z.copy()
    z[:, 0] -= (z[:, 0][:, None] + ox).min(); z[:, 1] -= (z[:, 1][:, None] + oy).min()
    cells = [(i + 0.5, L + 0.5) for i in range(k)] + [(L + 0.5, j + 0.5) for j in range(k)] + [(L + 0.5, L + 0.5)]
    new = np.array([(x, y, 0.0) for x, y in cells[:m]]).reshape(-1, 3)
    return np.vstack([z, new])

genesis = types.SimpleNamespace(scatter=scatter, crystal=crystal, void_point=void_point, remove_one=remove_one, add_one=add_one, graft=graft, l_strip=l_strip)

# ====================================================================== memory
# What the body remembers: elite packings per n, which habits paid, a journal.


KEEP = 16


class Memory:
    def __init__(self, path):
        self.path = path
        os.makedirs(os.path.join(path, "certificates"), exist_ok=True)
        self.file = os.path.join(path, "memory.json")
        self.d = {"episodes": 0, "elites": {}, "arms": {}, "ops": {}, "nstats": {}, "certified": {}}
        if os.path.exists(self.file):
            with open(self.file) as fh:
                self.d.update(json.load(fh))

    def save(self):
        tmp = self.file + ".tmp"
        with open(tmp, "w") as fh:
            json.dump(self.d, fh)
        os.replace(tmp, self.file)

    def journal(self, rec):
        with open(os.path.join(self.path, "journal.jsonl"), "a") as fh:
            fh.write(json.dumps(rec) + "\n")

    def elites(self, n):
        return self.d["elites"].get(str(n), [])

    def best(self, n):
        e = self.elites(n)
        return e[0] if e else None

    def offer(self, n, side, state, born, forces=None):
        """Returns 'best', 'elite' or None."""
        e = self.d["elites"].setdefault(str(n), [])
        if any(abs(x["side"] - side) < 2e-7 for x in e):
            if e and side < e[0]["side"] - 1e-10:
                pass
            else:
                return None
        better = not e or side < e[0]["side"] - 1e-9
        if len(e) >= KEEP and side >= e[-1]["side"]:
            return None
        rec = {"side": side, "state": np.asarray(state).tolist(), "born": born,
               "episode": self.d["episodes"]}
        if forces is not None:
            rec["forces"] = np.asarray(forces).tolist()
        e[:] = [x for x in e if abs(x["side"] - side) >= 2e-7]
        e.append(rec)
        e.sort(key=lambda x: x["side"])
        del e[KEEP:]
        return "best" if better else "elite"

# ======================================================================= brain
# The organism.  Each round it decides what to try (which n, which kind of
# birth, how hard to compress), runs those episodes in parallel, and learns from
# what came back.
#
# episode  =  birth (a starting body)  ->  reflexes (C++ basin hopping at a target
# side)  ->  squeeze (LP down to a jammed real packing)  ->  offer to memory.
# A new best is only announced after the exact certificate passes.
#
# Choices are made by UCB bandits; all randomness is a deterministic stream keyed
# by (seed, episode number), so a run with a fixed episode count replays exactly.


BIRTHS = ["scatter", "crystal", "evolve", "shake", "from_above", "from_below", "graft", "strip"]
SQUEEZES = [-0.06, -0.015, 0.001, 0.006, 0.02, 0.07]      # target = best - value


def ucb(stats, keys, c=0.6):
    total = sum(stats.get(k, [0, 0])[0] for k in keys) + 1
    def score(k):
        tries, reward = stats.get(k, [0, 0])
        if tries == 0:
            return 1e9
        return reward / tries + c * math.sqrt(math.log(total) / tries) * 0.25
    return max(keys, key=score)


def _bump(stats, key, tries, reward, decay=0.995):
    t, r = stats.get(key, [0, 0])
    stats[key] = [t * decay + tries, r * decay + reward]


def run_episode(job):
    """Pure function of the job (runs in a worker process)."""
    n, L, z = job["n"], job["target"], job["state"]
    z = z.copy()
    t0 = time.time()
    tries = np.zeros(len(core.OPS), dtype=int); wins = tries.copy(); hops = 0; E = 0.0
    if job["birth"] != "strip":
        z, E, hops, tries, wins = core.hop(z, L, job["seed"], job["hops"], job["weights"], iters=job["iters"])
    out = {"n": n, "birth": job["birth"], "delta": job["delta"], "target": L, "energy": E, "hops": hops,
           "tries": tries.tolist(), "wins": wins.tolist(), "side": None, "state": None, "forces": None}
    if E < 0.05:
        zz, side, info = squeeze(z, radius=0.02, max_iter=job["squeeze_iters"], want_forces=True)
        if zz is not None:
            out["side"] = side; out["state"] = zz; out["forces"] = info.get("forces")
    out["seconds"] = time.time() - t0
    return out


class Organism:
    def __init__(self, memory_dir, targets, seed=1, workers=1, hops=150, iters=700, log=print):
        self.m = Memory(memory_dir)
        self.targets = list(targets)
        self.seed, self.workers, self.hops, self.iters, self.log = seed, workers, hops, iters, log

    # ---------------------------------------------------------- decisions
    def _available(self, n):
        a = ["scatter", "crystal"]
        e = self.m.elites(n)
        if e:
            a += ["evolve", "shake"]
        if len(e) >= 3:
            a.append("graft")
        if self.m.elites(n + 1):
            a.append("from_above")
        if self.m.elites(n - 1):
            a.append("from_below")
        if self._strip_donor(n):
            a.append("strip")
        return a

    def _strip_donor(self, n):
        k = grid_side(n)
        best = self.m.best(n)
        limit = best["side"] if best else float(k)
        options = []
        for m in range(max(1, n - 2 * k - 1), n):
            b = self.m.best(m)
            if b and b["side"] + 1 < limit - 1e-7 and n - m <= 2 * int(b["side"] + 1e-9) + 1:
                options.append((b["side"], m))
        return min(options)[1] if options else None

    def _choose_n(self, pending):
        stats = self.m.d["nstats"]
        view = {str(n): [stats.get(str(n), [0, 0])[0] + pending.get(n, 0), stats.get(str(n), [0, 0])[1]]
                for n in self.targets}
        return int(ucb(view, [str(n) for n in self.targets], c=2.0))

    def _make_job(self, episode, pending_n, pending_arm):
        rng = np.random.default_rng([self.seed, episode])
        n = self._choose_n(pending_n)
        pending_n[n] = pending_n.get(n, 0) + 1
        arms = self.m.d["arms"].setdefault(str(n), {})
        pend = pending_arm.setdefault(n, {})
        def view(keys):
            return {k: [arms.get(k, [0, 0])[0] + pend.get(k, 0), arms.get(k, [0, 0])[1]] for k in keys}
        avail = self._available(n)
        birth = ucb(view(avail), avail)
        pend[birth] = pend.get(birth, 0) + 1
        dkeys = ["d%g" % d for d in SQUEEZES]
        dk = ucb(view(dkeys), dkeys)
        pend[dk] = pend.get(dk, 0) + 1
        delta = SQUEEZES[dkeys.index(dk)]

        best = self.m.best(n)
        ref = best["side"] if best else float(grid_side(n))
        L = max(ref - delta * float(rng.uniform(0.5, 1.5)), math.sqrt(n) * 1.001)
        e = self.m.elites(n)
        parent = e[int(len(e) * rng.random() ** 2)] if e else None
        hops = self.hops

        def scaled(rec):
            z = np.array(rec["state"]); z[:, :2] *= L / rec["side"]
            return z

        if birth == "scatter":
            z = genesis.scatter(n, L, rng)
        elif birth == "crystal":
            z = genesis.crystal(n, L, rng)
        elif birth == "evolve":
            z = scaled(parent)
        elif birth == "shake":
            z = scaled(parent)
            z[:, :2] += rng.normal(0, 0.25, (n, 2)); z[:, 2] += rng.normal(0, 0.25, n)
        elif birth == "graft":
            i, j = rng.choice(len(e), 2, replace=False)
            z = genesis.graft(np.array(e[i]["state"]), e[i]["side"], np.array(e[j]["state"]), e[j]["side"], n, L, rng)
        elif birth == "from_above":
            p = self.m.elites(n + 1)[int(rng.integers(0, min(3, len(self.m.elites(n + 1)))))]
            f = np.array(p["forces"]) if p.get("forces") else None
            z = genesis.remove_one(scaled(p), f, rng)
        elif birth == "from_below":
            p = self.m.elites(n - 1)[int(rng.integers(0, min(3, len(self.m.elites(n - 1)))))]
            z = genesis.add_one(scaled(p), L, rng)
        else:
            donor = self.m.best(self._strip_donor(n))
            L = donor["side"] + 1
            z = genesis.l_strip(np.array(donor["state"]), donor["side"], n)

        ops = self.m.d["ops"]
        w = np.array([(ops.get(o, [0, 0])[1] + 1.0) / (ops.get(o, [0, 0])[0] + 25.0) for o in core.OPS])
        w = 0.85 * w / w.sum() + 0.15 / len(w)
        return {"n": n, "birth": birth, "delta": delta, "target": float(L), "state": z, "weights": w,
                "seed": int(rng.integers(0, 2 ** 62)), "hops": hops, "iters": self.iters, "squeeze_iters": 120}

    # ------------------------------------------------------------ learning
    def _absorb(self, r):
        n = r["n"]
        self.m.d["episodes"] += 1
        outcome = None
        if r["side"] is not None and r["side"] <= grid_side(n) + 0.35:
            best = self.m.best(n)
            cert = None
            if best is None or r["side"] < best["side"] - 1e-9:
                cert = certify(r["state"])               # conscience: no certificate, no claim
                r["side"] = max(r["side"], float(cert["side_upper_bound"]) - 1e-9)
            outcome = self.m.offer(n, r["side"], r["state"], r["birth"], r["forces"])
            if outcome == "best":
                cert = cert or certify(r["state"])
                with open("%s/certificates/n%d.json" % (self.m.path, n), "w") as fh:
                    json.dump(cert, fh)
                self.m.d["certified"][str(n)] = cert["side_upper_bound"]
                gain = (best["side"] - r["side"]) if best else None
                self.m.journal({"episode": self.m.d["episodes"], "n": n, "side": r["side"],
                                "certified": cert["side_upper_bound"], "birth": r["birth"], "gain": gain})
                if r["side"] < grid_side(n) - 1e-6 and (gain is None or gain > 1e-6):
                    self.log("  ep %-6d n=%-4d new best %.9f  (%s)" % (self.m.d["episodes"], n, r["side"], r["birth"]))
        reward = {"best": 1.0, "elite": 0.25, None: 0.0}[outcome]
        arms = self.m.d["arms"].setdefault(str(n), {})
        _bump(arms, r["birth"], 1, reward)
        _bump(arms, "d%g" % r["delta"], 1, reward)
        _bump(self.m.d["nstats"], str(n), 1, reward, decay=0.99)
        for o, t, w in zip(core.OPS, r["tries"], r["wins"]):
            _bump(self.m.d["ops"], o, t, w, decay=1.0 - 1e-3)

    # ---------------------------------------------------------------- life
    def live(self, minutes=None, episodes=None, on_round=None):
        t0 = time.time(); done = 0; last = t0
        batch = max(1, self.workers * 3)
        with ProcessPoolExecutor(self.workers) as ex:
            while (minutes is None or time.time() - t0 < minutes * 60) and (episodes is None or done < episodes):
                pn, pa = {}, {}
                k = batch if episodes is None else min(batch, episodes - done)
                base = self.m.d["episodes"]
                jobs = [self._make_job(base + i, pn, pa) for i in range(k)]
                for r in ex.map(run_episode, jobs):
                    self._absorb(r)
                done += k
                if time.time() - last > 15:
                    self.m.save(); last = time.time()
                    if on_round:
                        on_round(self)
        self.m.save()
        if on_round:
            on_round(self)
        return done, time.time() - t0

# ======================================================================== view
# report.html: a self-contained picture of what the body currently holds.


CSS = """body{font:14px/1.45 system-ui,sans-serif;margin:24px;background:#f6f5f1;color:#1d1d1b}
.g{display:grid;grid-template-columns:repeat(auto-fill,minmax(270px,1fr));gap:18px}
.c{background:#fff;border:1px solid #ddd9ce;border-radius:8px;padding:12px}svg{width:100%;height:auto}
b{font-size:16px}.m{color:#666;font-size:12.5px}"""


def svg(state, side, forces=None):
    z = np.array(state)
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    top = max(forces) if forces is not None and max(forces) > 0 else None
    out = ['<svg viewBox="-0.03 -0.03 %f %f">' % (side + 0.06, side + 0.06),
           '<rect x="0" y="0" width="%f" height="%f" fill="none" stroke="#222" stroke-width="0.03"/>' % (side, side)]
    for i in range(len(z)):
        if forces is None or top is None:
            fill = "#d8cfae"
        elif forces[i] < 1e-9:
            fill = "#ffffff"                                  # unloaded: free or redundant
        else:
            t = math.sqrt(forces[i] / top)
            fill = "rgb(%d,%d,%d)" % (236 - 40 * t, 228 - 138 * t, 200 - 150 * t)
        pts = " ".join("%.5f,%.5f" % (X[i, k], side - Y[i, k]) for k in range(4))
        out.append('<polygon points="%s" fill="%s" stroke="#33302a" stroke-width="0.018"/>' % (pts, fill))
    return "".join(out) + "</svg>"


def report(memory, targets, path, refs=None, refresh=True):
    cards = []
    for n in targets:
        b = memory.best(n)
        if not b:
            continue
        z = np.array(b["state"])
        f = b.get("forces")
        lines = ["side %.10f &nbsp; (grid %d)" % (b["side"], grid_side(n)),
                 "%d tilted, %s unloaded, born by <i>%s</i>" % (
                     tilted_count(z), "?" if f is None else sum(v < 1e-9 for v in f), html.escape(b["born"]))]
        if refs and n in refs:
            gap = b["side"] - refs[n][0]
            lines.append("reference %.10f &nbsp; gap <b>%+.2e</b>" % (refs[n][0], gap))
        cards.append('<div class="c"><b>n = %d</b>%s<div class="m">%s</div></div>'
                     % (n, svg(z, b["side"], f), "<br>".join(lines)))
    doc = ('<!doctype html><meta charset="utf-8">%s<meta name="viewport" content="width=device-width">'
           '<title>PackBody</title><style>%s</style><h2>PackBody</h2>'
           '<p class="m">%d episodes lived. Darker squares carry more contact force; white squares carry none in this force solution (free, or redundant).</p>'
           '<div class="g">%s</div>') % ('<meta http-equiv="refresh" content="20">' if refresh else "", CSS,
                                         memory.d["episodes"], "".join(cards))
    with open(path + ".tmp", "w") as fh:
        fh.write(doc)
    os.replace(path + ".tmp", path)

# ===================================================================== closure
# Exact propagation of a gain to other n, working directly on rational
# certificates: removing squares keeps the side; wrapping a unit L-strip adds 1
# to the side and makes room for 2*floor(side)+1 more squares.


def _make(squares):
    ok, side, msg = check(squares)
    if not ok:
        raise ValueError("propagated certificate failed: " + msg)
    ceil15 = -((-side.numerator * DEN) // side.denominator)
    return {"n": len(squares), "side_upper_bound": "%d.%015d" % divmod(ceil15, DEN), "side_exact": str(side),
            "squares_x_y_tanhalf": [[str(v) for v in q] for q in squares]}


def _squares(cert):
    return [tuple(F(v) for v in q) for q in cert["squares_x_y_tanhalf"]]


def removed_certificate(cert, m):
    return _make(_squares(cert)[:m])


def strip_certificate(cert, m):
    sq = _squares(cert)
    pts = [p for q in sq for p in _square(*q)[4]]
    x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
    sq = [(x - x0, y - y0, t) for x, y, t in sq]
    S = F(cert["side_exact"])
    k, h, zero = math.floor(S), F(1, 2), F(0)
    new = [(i + h, S + h, zero) for i in range(k)] + [(S + h, j + h, zero) for j in range(k)] + [(S + h, S + h, zero)]
    extra = m - len(sq)
    if not 0 < extra <= len(new):
        raise ValueError("the strip cannot supply that many squares")
    return _make(sq + new[:extra])


def propagate(sides, improved, noise=1e-7):
    """sides: {n: best known side}; improved: {n: certificate}.
    Returns {m: (certificate, how)} for every other n the improvements also lower."""
    best = dict(sides)
    certs, out = dict(improved), {}
    for n, c in improved.items():
        best[n] = min(best[n], float(c["side_upper_bound"]))
    queue = sorted(improved)
    while queue:
        n = queue.pop(0)
        L = float(certs[n]["side_upper_bound"])
        k = int(math.floor(L))
        cand = [(m, L, "remove", "%d square(s) removed from n=%d" % (n - m, n)) for m in range(1, n)]
        cand += [(m, L + 1, "strip", "unit L-strip on n=%d" % n) for m in range(n + 1, n + 2 * k + 2)]
        for m, side, kind, how in cand:
            if m in best and side < best[m] - noise:
                c = (removed_certificate if kind == "remove" else strip_certificate)(certs[n], m)
                best[m] = float(c["side_upper_bound"]); certs[m] = c; out[m] = (c, how); queue.append(m)
    return out

# ====================================================================== polish
# Polish pass: squeeze every row of an existing table (positions AND angles
# jointly) and certify any gain exactly.


NOISE = 1e-7   # gains below this are recovered render clearance, not geometry


def _one(job):
    n, side, state, seconds = job
    t0 = time.time()
    z, L, info = squeeze(state, radius=0.002, max_iter=300, deadline=t0 + seconds)
    iterations = info.get("iterations")
    # a row that moved may have stalled on a small trust region: reopen it and go again
    while z is not None and side - L > NOISE and time.time() < t0 + seconds:
        z2, L2, info = squeeze(z, radius=0.02, max_iter=300, deadline=t0 + seconds)
        iterations += info.get("iterations")
        if L2 > L - 1e-8:
            break
        z, L = z2, L2
    out = {"n": n, "table_side": side, "squeezed_side": L, "gain": side - L,
           "iterations": iterations, "timed_out": time.time() > t0 + seconds}
    cert = None
    if z is not None and L < side:
        cert = certify(z)
        out["certified_side"] = float(cert["side_upper_bound"])
        out["certified_gain"] = side - out["certified_side"]
    out["seconds"] = round(time.time() - t0, 2)
    return out, cert


def _latest(path):
    """Last ledger record per n."""
    if not os.path.exists(path):
        return {}
    with open(path) as fh:
        return {r["n"]: r for r in map(json.loads, fh)}


def polish_rows(table, out_dir, rows=None, workers=1, seconds=90.0, log=print):
    """Resumable.  A row is skipped only if it was finished against the same table
    side, or timed out under a cap at least as long as this one.  A row with a
    saved certificate restarts from it."""
    t = load(table)
    if rows is None:
        rows = [n for n, (L, _) in t.items() if L < grid_side(n) - 1e-6]
    cdir = os.path.join(out_dir, "certificates")
    os.makedirs(cdir, exist_ok=True)
    path = os.path.join(out_dir, "polish.jsonl")
    done = {n for n, r in _latest(path).items()
            if n in t and abs(r["table_side"] - t[n][0]) < 1e-12
            and (not r["timed_out"] or r.get("cap", 0) >= seconds)}
    jobs, warm = [], {}
    for n in sorted(rows):
        if n in done:
            continue
        side, state = t[n]
        saved = os.path.join(cdir, "n%d.json" % n)
        if os.path.exists(saved):
            with open(saved) as fh:
                c = json.load(fh)
            if float(c["side_upper_bound"]) < side:
                warm[n] = float(c["side_upper_bound"])
                state = np.array([(float(F(x)), float(F(y)), 2 * math.atan(float(F(v))))
                                  for x, y, v in c["squares_x_y_tanhalf"]])
        jobs.append((n, side, state, seconds))
    log("polish: %d rows to do, %d already in %s" % (len(jobs), len(done), path))
    with ProcessPoolExecutor(workers) as ex, open(path, "a") as fh:
        for k, f in enumerate(as_completed([ex.submit(_one, j) for j in jobs]), 1):
            rec, cert = f.result()
            rec["cap"] = seconds
            n = rec["n"]
            if n in warm and (cert is None or float(cert["side_upper_bound"]) >= warm[n]):
                cert = None                      # keep the better certificate already saved
                rec["certified_side"] = warm[n]
                rec["certified_gain"] = rec["table_side"] - warm[n]
            fh.write(json.dumps(rec) + "\n"); fh.flush()
            if cert and rec.get("certified_gain", 0) > NOISE:
                with open(os.path.join(cdir, "n%d.json" % n), "w") as cf:
                    json.dump(cert, cf)
                log("  n=%d gain %.3e (certified)%s" % (n, rec["certified_gain"],
                                                        "  [hit time cap]" if rec["timed_out"] else ""))
            if k % 50 == 0:
                log("  ... %d/%d" % (k, len(jobs)))
    return polish_summary(path)


def polish_close(table, out_dir, log=print):
    """Push every certified gain to the other n it also lowers (exactly)."""
    sides = {n: v[0] for n, v in load(table).items()}
    cdir = os.path.join(out_dir, "certificates")
    improved = {}
    for name in os.listdir(cdir):
        with open(os.path.join(cdir, name)) as fh:
            c = json.load(fh)
        if c["n"] in sides and float(c["side_upper_bound"]) < sides[c["n"]] - NOISE:
            improved[c["n"]] = c
    extra = propagate(sides, improved)
    for n, (c, how) in extra.items():
        with open(os.path.join(cdir, "n%d.json" % n), "w") as fh:
            json.dump(c, fh)
        improved[n] = c
        log("  n=%d side %s (%s)" % (n, c["side_upper_bound"], how))
    rows = [{"n": n, "table_side": sides[n], "certified_side": float(c["side_upper_bound"]),
             "gain": sides[n] - float(c["side_upper_bound"])} for n, c in sorted(improved.items())]
    summary = {"rows_improved": len(rows), "score_gain": sum(r["gain"] / math.sqrt(r["n"]) for r in rows),
               "rows": rows}
    with open(os.path.join(out_dir, "improvements.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    return summary


def polish_summary(path):
    R = list(_latest(path).values())
    big = [r for r in R if r.get("certified_gain", 0) > NOISE]
    return {"rows": len(R),
            "rows_with_gain_above_1e-7": len(big),
            "score_gain_from_those": sum(r["certified_gain"] / math.sqrt(r["n"]) for r in big),
            "score_gain_render_clearance_only": sum(max(r.get("certified_gain", 0), 0) / math.sqrt(r["n"])
                                                    for r in R if r not in big),
            "timed_out": sum(r["timed_out"] for r in R),
            "largest": sorted(((r["certified_gain"], r["n"]) for r in big), reverse=True)[:10]}

# ====================================================================== export
# Turn PackBody certificates into the squares_in_squares repository's own
# `galois-certificate/1` format (field Q), so that repository's independent
# verifier (scripts/verify_certificates.py) can judge them.


def to_cell_sentence(cert, cid):
    cells, xs, ys = [], [], []
    for q in cert["squares_x_y_tanhalf"]:
        x, y, t = (F(v) for v in q)
        d = 1 + t * t
        c, s = (1 - t * t) / d, 2 * t / d
        e = (abs(c) + abs(s)) / 2
        xs += [x - e, x + e]; ys += [y - e, y + e]
        cells.append({"x": str(x), "y": str(y), "r": [str(c), str(-s), str(s), str(c)]})
    side = max(max(xs) - min(xs), max(ys) - min(ys))
    return {"id": cid, "family": "packbody", "field": "Q", "N": cert["n"], "L": str(side),
            "origin": [str(min(xs)), str(min(ys))], "cells": cells,
            "expected": {"ok": True, "violations": 0}}


def document(certificate_paths):
    out = []
    for p in certificate_paths:
        with open(p) as fh:
            c = json.load(fh)
        out.append(to_cell_sentence(c, "packbody-n%d" % c["n"]))
    return {"format": "galois-certificate/1", "certificates": out}

# ======================================================================= model
# The contact model: a jammed packing as a polynomial optimality system.
#
# With t = tan(theta/2) every corner is a rational function of (x, y, t).  At a
# jammed optimum a set of contacts is exactly tight:
#
#     wall      X_ik = 0     or   X_ik - L = 0
#     contact   m_Af . (corner_Bk - p_A) - 1/2 = 0
#
# Cleared of denominators these are polynomials with integer (or half-integer)
# coefficients.  Together with stationarity (the side cannot decrease to first
# order, e_L = J^T lam) they pin L down as an algebraic number.  This module reads
# the tight set off a squeezed packing and solves that system to as many digits as
# asked: residuals in Decimal at
# high precision, corrections from a double-precision least-squares Jacobian
# (iterative refinement).  It then checks every inequality at that precision,
# checks first-order optimality (non-negative multipliers), and issues an exact
# rational certificate.
#
# What it does NOT do: prove global optimality, or prove that a polynomial found
# numerically is the true minimal polynomial.


MHX = (1, -1, -1, 1)
MHY = (1, 1, -1, -1)
FACES = ((1, 0), (0, 1), (-1, 0), (0, -1))


class ModelError(ValueError):
    pass


def _reduce(z):
    z = z.copy()
    z[:, 2] -= np.round(z[:, 2] / (np.pi / 2)) * (np.pi / 2)
    return z


def active_set(z, L, tol):
    """Equations read off a float packing: ('lo'|'hi', i, k, axis) or ('pair', A, B, face, k)."""
    ox, oy = corners(z)
    X, Y = z[:, 0][:, None] + ox, z[:, 1][:, None] + oy
    eqs = []
    for axis, V in ((0, X), (1, Y)):
        eqs += [("lo", int(i), int(k), axis) for i, k in zip(*np.nonzero(V < tol))]
        eqs += [("hi", int(i), int(k), axis) for i, k in zip(*np.nonzero(L - V < tol))]
    for i, j in near_pairs(z, SQ2 + tol):
        best = None
        for A, B in ((i, j), (j, i)):
            N = face_normals(z[A:A + 1, 2])[0]
            v = N[:, 0:1] * (X[B] - z[A, 0]) + N[:, 1:2] * (Y[B] - z[A, 1]) - 0.5
            f = int(v.min(axis=1).argmax())
            if best is None or v[f].min() > best[0]:
                best = (v[f].min(), int(A), int(B), f, v[f])
        gap, A, B, f, v = best
        if gap < tol:
            eqs += [("pair", A, B, f, k) for k in range(4) if v[k] < tol]
    return eqs


def _frame(t):
    d = 1 + t * t
    return (1 - t * t) / d, 2 * t / d


def _corner(x, y, c, s, k):
    return x + (MHX[k] * c - MHY[k] * s) / 2, y + (MHX[k] * s + MHY[k] * c) / 2


def _residuals(v, n, eqs, half):
    fr = [_frame(v[3 * i + 2]) for i in range(n)]
    L = v[3 * n]
    out = []
    for e in eqs:
        if e[0] == "pair":
            _, A, B, f, k = e
            c, s = fr[A]
            mx, my = FACES[f][0] * c - FACES[f][1] * s, FACES[f][0] * s + FACES[f][1] * c
            px, py = _corner(v[3 * B], v[3 * B + 1], *fr[B], k)
            out.append(mx * (px - v[3 * A]) + my * (py - v[3 * A + 1]) - half)
        else:
            side, i, k, axis = e
            p = _corner(v[3 * i], v[3 * i + 1], *fr[i], k)[axis]
            out.append(p if side == "lo" else L - p)
    return out


def _gradient(e, vals, half, one):
    """Residual gradient of one equation as {variable index: value}.  Works with
    floats or Decimals; vals(i) returns variable i; index -1 stands for L."""
    def frame(i):
        t = vals(3 * i + 2)
        d = one + t * t
        return (one - t * t) / d, 2 * t / d, -4 * t / (d * d), 2 * (one - t * t) / (d * d)
    g = {}
    def add(k, x):
        g[k] = g.get(k, 0) + x
    if e[0] == "pair":
        _, A, B, f, k = e
        fx, fy = FACES[f]
        c, s, dc, ds = frame(A)
        cb, sb, dcb, dsb = frame(B)
        mx, my = fx * c - fy * s, fx * s + fy * c
        dmx, dmy = fx * dc - fy * ds, fx * ds + fy * dc
        px = vals(3 * B) + (MHX[k] * cb - MHY[k] * sb) * half
        py = vals(3 * B + 1) + (MHX[k] * sb + MHY[k] * cb) * half
        add(3 * B, mx); add(3 * B + 1, my)
        add(3 * A, -mx); add(3 * A + 1, -my)
        add(3 * A + 2, dmx * (px - vals(3 * A)) + dmy * (py - vals(3 * A + 1)))
        add(3 * B + 2, mx * (MHX[k] * dcb - MHY[k] * dsb) * half + my * (MHX[k] * dsb + MHY[k] * dcb) * half)
    else:
        side, i, k, axis = e
        sg = one if side == "lo" else -one
        _, _, dc, ds = frame(i)
        add(3 * i + axis, sg)
        dp = (MHX[k] * dc - MHY[k] * ds) * half if axis == 0 else (MHX[k] * ds + MHY[k] * dc) * half
        add(3 * i + 2, sg * dp)
        if side == "hi":
            add(-1, one)
    return g


def _jacobian(v, n, eqs):
    J = np.zeros((len(eqs), 3 * n + 1))
    for r, e in enumerate(eqs):
        for k, x in _gradient(e, lambda i: v[i], 0.5, 1.0).items():
            J[r, k % (3 * n + 1)] += x
    return J


def _hessian(v, n, eqs, lam, h=1e-6):
    """sum_k lam_k * (second derivative of equation k), by central differences."""
    H = np.zeros((3 * n + 1, 3 * n + 1))
    for e, w in zip(eqs, lam):
        if w == 0.0:
            continue
        squares = (e[1], e[2]) if e[0] == "pair" else (e[1],)
        for var in {3 * s + a for s in squares for a in range(3)}:
            hi = _gradient(e, lambda i: v[i] + (h if i == var else 0.0), 0.5, 1.0)
            lo = _gradient(e, lambda i: v[i] - (h if i == var else 0.0), 0.5, 1.0)
            for k in hi:
                H[k % (3 * n + 1), var] += w * (hi[k] - lo[k]) / (2 * h)
    return H


def _worst_slack(v, n, L, z):
    """Smallest inequality value over all walls and near pairs, in Decimal."""
    half = D(1) / 2
    fr = [_frame(v[3 * i + 2]) for i in range(n)]
    pts = [[_corner(v[3 * i], v[3 * i + 1], *fr[i], k) for k in range(4)] for i in range(n)]
    worst = min(min(min(p[0], p[1], L - p[0], L - p[1]) for p in q) for q in pts)
    for i, j in near_pairs(z, SQ2 + 1e-6):
        best = None
        for A, B in ((int(i), int(j)), (int(j), int(i))):
            c, s = fr[A]
            for fx, fy in FACES:
                mx, my = fx * c - fy * s, fx * s + fy * c
                g = min(mx * (px - v[3 * A]) + my * (py - v[3 * A + 1]) for px, py in pts[B]) - half
                if best is None or g > best:
                    best = g
        worst = min(worst, best)
    return worst


def _refine(z, L, eqs, digits, iterations):
    """Newton on the optimality (KKT) system

        g(v) = 0                    every tight contact holds
        e_L - J(v)^T lam = 0        the side cannot decrease to first order

    The second block matters: when contacts alone leave a free direction (a
    diamond that may still rotate, say), stationarity is the missing equation.
    """
    n = len(z)
    N, m = 3 * n + 1, len(eqs)
    t = np.tan(z[:, 2] / 2)
    v = []
    for i in range(n):
        v += [D(float(z[i, 0])), D(float(z[i, 1])), D(float(t[i]))]
    v.append(D(float(L)))
    e_L = np.zeros(N); e_L[-1] = 1.0
    J = _jacobian(np.array([float(x) for x in v]), n, eqs)
    lam = [D(float(x)) for x in nnls(J.T, e_L, maxiter=50 * m + 100)[0]]
    target, half, one = D(10) ** (-digits), D(1) / 2, D(1)
    history = []
    for _ in range(iterations):
        r1 = _residuals(v, n, eqs, half)
        r2 = [D(0)] * N
        r2[-1] = D(1)
        for e, w in zip(eqs, lam):
            if w:
                for k, x in _gradient(e, v.__getitem__, half, one).items():
                    r2[k] -= w * x
        size = max(max(abs(x) for x in r1), max(abs(x) for x in r2))
        history.append(size)
        if size < target:
            return v, lam, history
        if len(history) > 12 and size > history[-12] / 10:
            break                                  # not converging: wrong tight set
        fv = np.array([float(x) for x in v])
        fl = np.array([float(x) for x in lam])
        J = _jacobian(fv, n, eqs)
        K = np.block([[J, np.zeros((m, m))], [-_hessian(fv, n, eqs, fl), -J.T]])
        rhs = np.array([float(-x / size) for x in r1 + r2])
        step = np.linalg.lstsq(K, rhs, rcond=1e-10)[0]
        v = [a + D(float(b)) * size for a, b in zip(v, step[:N])]
        lam = [a + D(float(b)) * size for a, b in zip(lam, step[N:])]
    raise ModelError("optimality system did not close (residual %.1e)" % float(history[-1]))


def model_solve(state, digits=60, iterations=80):
    """Return a dict describing the contact model of a squeezed packing."""
    z, L = normalise(_reduce(np.array(state, dtype=float)))
    n = len(z)
    failures = []
    for tol in (1e-8, 3e-8, 1e-7, 3e-9, 1e-6, 1e-9, 1e-5):
        eqs = active_set(z, L, tol)
        try:
            with localcontext() as ctx:
                ctx.prec = digits + 25
                for round_ in range(8):
                    v, _, history = _refine(z, L, eqs, digits, iterations)
                    Lv = v[3 * n]
                    slack = _worst_slack(v, n, Lv, z)
                    if slack >= -D(10) ** (-(digits - 4)):
                        break
                    # the solution ran into a contact that was not in the set: add it
                    w = np.array([[float(v[3 * i]), float(v[3 * i + 1]),
                                   2 * np.arctan(float(v[3 * i + 2]))] for i in range(n)])
                    extra = [e for e in active_set(w, float(Lv), tol) if e not in eqs]
                    if not extra:
                        raise ModelError("an inequality outside the tight set is violated (%.1e)" % float(slack))
                    eqs = eqs + extra
                else:
                    raise ModelError("the tight set kept growing")
            break
        except ModelError as err:
            failures.append("tol %g: %s" % (tol, err))
    else:
        raise ModelError("; ".join(failures))

    fv = np.array([float(x) for x in v])
    J = _jacobian(fv, n, eqs)
    e_L = np.zeros(3 * n + 1); e_L[-1] = 1.0
    lam, kkt = nnls(J.T, e_L, maxiter=50 * len(eqs) + 100)
    used = sorted({e[1] for e in eqs} | {e[2] for e in eqs if e[0] == "pair"})
    cols = [3 * i + a for i in used for a in range(3)] + [3 * n]
    sv = np.linalg.svd(J[:, cols], compute_uv=False)
    rank = int(np.sum(sv > 1e-8 * sv[0]))

    with localcontext() as ctx:                      # exact certificate from the refined values
        ctx.prec = digits + 25
        den = 10 ** (digits - 5)
        eps = F(1, 10 ** (digits - 12))
        sq = [(F(int((v[3 * i] * den).to_integral_value()), den) * (1 + eps),
               F(int((v[3 * i + 1] * den).to_integral_value()), den) * (1 + eps),
               F(int((v[3 * i + 2] * den).to_integral_value()), den)) for i in range(n)]
    ok, side, msg = check(sq)
    if not ok:
        raise ModelError("exact certificate refused: " + msg)
    with localcontext() as ctx:
        ctx.prec = digits + 25
        side_d = D(side.numerator) / D(side.denominator)
        gap = side_d - v[3 * n]
        text = str(v[3 * n].quantize(D(10) ** (-(digits - 10))))
        stext = str(side_d.quantize(D(10) ** (-(digits - 10))))
    return {"n": n, "L": text, "certified_upper_bound_rounded": stext, "certificate_minus_model": "%.2e" % float(gap),
            "equations": len(eqs), "squares_in_system": len(used), "unknowns": 3 * len(used) + 1, "rank": rank,
            "loaded_squares": len({s for e, w in zip(eqs, lam) if w > 1e-9
                                   for s in ((e[1], e[2]) if e[0] == "pair" else (e[1],))}),
            "kkt_residual": float(kkt), "first_order_optimal": bool(kkt < 1e-7),
            "residual": "%.1e" % float(history[-1]), "iterations": len(history), "tolerance": tol,
            "_value": v[3 * n],
            "certificate": {"n": n, "side_exact": str(side),
                            "side_upper_bound": "%d.%015d" % divmod(-((-side.numerator * DEN) // side.denominator), DEN),
                            "squares_x_y_tanhalf": [[str(a) for a in q] for q in sq]}}


def find_polynomial(value, digits, max_degree=18, max_coeff=10 ** 12):
    """Search for an integer polynomial vanishing at `value` (needs mpmath).
    Uses 4/5 of the digits to find it and all of them to test it."""
    import mpmath as mp
    with mp.workdps(digits):
        x = mp.mpf(str(value))
        use = int(digits * 0.8)
        for deg in range(1, max_degree + 1):
            with mp.workdps(use):
                rel = mp.pslq([x ** k for k in range(deg, -1, -1)], tol=mp.mpf(10) ** (-(use - 8)),
                              maxcoeff=max_coeff, maxsteps=200000)
            if rel:
                res = abs(mp.polyval([mp.mpf(c) for c in rel], x))
                scale = max(abs(c) for c in rel) * max(abs(x), 1) ** deg
                if res / scale < mp.mpf(10) ** (-(digits - 14)):
                    if rel[0] < 0:
                        rel = [-c for c in rel]
                    return {"degree": deg, "coefficients_high_to_low": [int(c) for c in rel],
                            "relative_residual": "%.1e" % float(res / scale)}
    return None

# ============================================================== repository glue
class Repo:
    """Paths inside a squares_in_squares checkout."""

    def __init__(self, root):
        self.root = os.path.abspath(root)
        self.scripts = os.path.join(self.root, "scripts")
        self.table = os.path.join(self.root, "workspace/submission/table.json")
        self.csv = os.path.join(self.root, "workspace/submission/submission.csv")
        self.out = os.path.join(self.root, "workspace/push/packbody")
        for p in (self.table, self.csv, os.path.join(self.scripts, "sqscore.py")):
            if not os.path.exists(p):
                raise SystemExit("not a squares_in_squares root: %s is missing (use --root)" % p)

    def module(self, name):
        """Import one of the repository's own instruments."""
        if self.scripts not in sys.path:
            sys.path.append(self.scripts)
        return __import__(name)


NEW_SIDE_MARGIN = D("1e-8")            # snap_certify's C2 floor
PLACES = 12                            # CSV decimals
PRINT_CLEAR = F(1, 10 ** 30)           # required exact separation of the printed pose


def _atan_dec(r):
    term, total, k, r2 = r, D(0), 1, r * r
    while abs(term) > D(10) ** -55:
        total += term / k
        term *= -r2
        k += 2
    return total


def _cos_sin_dec(a):
    c, s, term, k = D(1), D(0), D(1), 0
    while abs(term) > D(10) ** -55 or k < 4:
        k += 1
        term = term * a / k
        if k % 4 == 1:
            s += term
        elif k % 4 == 2:
            c -= term
        elif k % 4 == 3:
            s -= term
        else:
            c += term
    return c, s


def render_row(cert, clearance):
    """CSV strings for a certificate, centres scaled by 1+clearance and re-boxed."""
    with localcontext() as ctx:
        ctx.prec = 60
        sq = [tuple(F(v) for v in q) for q in cert["squares_x_y_tanhalf"]]
        sq = [(x * (1 + clearance), y * (1 + clearance), t) for x, y, t in sq]
        pts = [p for q in sq for p in _square(*q)[4]]
        x0, y0 = min(p[0] for p in pts), min(p[1] for p in pts)
        lift = F(2, 10 ** 9)           # keeps every printed coordinate non-negative
        q = D(1).scaleb(-PLACES)
        out = []
        for x, y, t in sq:
            xx, yy = x - x0 + lift, y - y0 + lift
            angle = 2 * _atan_dec(D(t.numerator) / D(t.denominator))
            vals = [(D(xx.numerator) / D(xx.denominator)).quantize(q),
                    (D(yy.numerator) / D(yy.denominator)).quantize(q), angle.quantize(q)]
            out.append(tuple("0" if v == 0 else format(v, "f") for v in vals))
        return out


def gate_printed(cells):
    """Decide a row on the bytes that would be written.  The pose checked is
    rational, within 1e-40 rad of the printed angle, and every pair close enough
    to collide must be separated by at least 1e-30, so the printed pose itself is
    legal.  Returns the exact side of the checked pose, or None."""
    with localcontext() as ctx:
        ctx.prec = 60
        sq = []
        for xs, ys, ts in cells:
            c, s = _cos_sin_dec(D(ts))
            t = F((s / (1 + c)).quantize(D(1).scaleb(-45)))
            sq.append((F(D(xs)), F(D(ys)), t))
    ok, side, _ = check(sq, PRINT_CLEAR)
    return side if ok else None


def collect_certificates(repo):
    """Best certificate per n under workspace/push/packbody, each re-verified."""
    best = {}
    for base, _, files in os.walk(repo.out):
        if os.path.basename(base) != "certificates":
            continue
        for name in files:
            if not name.endswith(".json"):
                continue
            with open(os.path.join(base, name)) as fh:
                c = json.load(fh)
            if c["n"] not in best or F(c["side_exact"]) < F(best[c["n"]]["side_exact"]):
                best[c["n"]] = c
    return best


def stage(repo, log=print):
    """Turn certificates into candidate CSV rows, gated by the repository's own tools."""
    sqscore = repo.module("sqscore")
    true_geom = repo.module("true_geom")
    packlib = repo.module("packlib")
    verify_certificates = repo.module("verify_certificates")
    table = load(repo.table)
    sides = {n: v[0] for n, v in table.items()}
    certs = {}
    for n, c in collect_certificates(repo).items():
        if n in sides and float(c["side_upper_bound"]) < sides[n] - NOISE:
            ok, msg = verify_certificate(c)
            if not ok:
                raise SystemExit("certificate for n=%d failed: %s" % (n, msg))
            certs[n] = c
    for n, (c, how) in propagate(sides, certs).items():
        certs[n] = c
        log("  n=%d also follows: %s" % (n, how))
    with open(repo.table) as fh:
        raw = json.load(fh)
    rows, report_rows = {}, []
    for n in sorted(certs):
        old = D(str(raw[str(n)]["L"]))
        for clearance in (F(2, 10 ** 10), F(1, 10 ** 9), F(4, 10 ** 9)):
            cells = render_row(certs[n], clearance)
            side = gate_printed(cells)
            if side is not None:
                break
        if side is None:
            log("  n=%d refused: the printed row does not gate" % n)
            continue
        floats = [tuple(float(v) for v in cell) for cell in cells]
        true_side = true_geom.side(cells)
        if not packlib.verify(floats)["ok"]:
            log("  n=%d refused by packlib.verify" % n)
            continue
        if not true_side + NEW_SIDE_MARGIN <= old:
            log("  n=%d skipped: rendered gain %.1e is under the 1e-8 floor" % (n, float(old - true_side)))
            continue
        rows[n] = cells
        report_rows.append({"n": n, "old_side": str(old), "new_side": str(true_side), "gain": float(old - true_side),
                            "clearance": float(clearance)})
    out = os.path.join(repo.out, "stage")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "rows.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["n", "square_id", "x", "y", "angle"])
        for n in sorted(rows):
            for k, cell in enumerate(rows[n]):
                w.writerow([n, k, *cell])
    judged = {"ok": True, "verified": 0}
    if rows:
        doc = {"format": "galois-certificate/1",
               "certificates": [to_cell_sentence(certs[n], "packbody-n%d" % n) for n in sorted(rows)]}
        with open(os.path.join(out, "certificates_galois.json"), "w") as fh:
            json.dump(doc, fh)
        judged = verify_certificates.verify_document(doc)
        if not judged["ok"]:
            raise SystemExit("the repository's verify_certificates refused a certificate; nothing staged")
    per = sqscore.load()
    before = sqscore.summarise(per)
    for n, cells in rows.items():
        per[n] = [tuple(float(v) for v in cell) for cell in cells]
    after = sqscore.summarise(per)
    summary = {"rows": report_rows, "score_before": str(before["score"]), "score_after": str(after["score"]),
               "score_gain": float(before["score"] - after["score"]), "beats_before": before["beats"],
               "beats_after": after["beats"], "certificates_verified_by_repository": judged["verified"]}
    with open(os.path.join(out, "summary.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    log("staged %d row(s); verify_certificates passed %d" % (len(rows), judged["verified"]))
    log("score (sqscore) %.12f -> %.12f  (gain %.3e), beats %d -> %d"
        % (before["score"], after["score"], summary["score_gain"], before["beats"], after["beats"]))
    log("ledger: %s" % os.path.join(out, "summary.json"))
    return summary, rows


def _edit(path, pattern, replacement):
    import re
    with open(path) as fh:
        text = fh.read()
    new, count = re.subn(pattern, replacement, text, count=1, flags=re.M)
    if count != 1:
        raise RuntimeError("could not find %r in %s" % (pattern, path))
    with open(path, "w") as fh:
        fh.write(new)


def _run(repo, script, *args):
    r = subprocess.run([sys.executable, "-B", os.path.join("scripts", script), *args], cwd=repo.root,
                       capture_output=True, text=True)
    return r.returncode, (r.stdout + r.stderr).strip()


def promote(repo, write=False, update_constants=False, log=print):
    summary, rows = stage(repo, log)
    if not rows:
        log("nothing to promote")
        return 0
    if not write:
        log("dry run: nothing written.  Add --write to change submission.csv and table.json.")
        return 0
    sqscore = repo.module("sqscore")
    true_geom = repo.module("true_geom")
    provenance = repo.module("provenance_repair")
    guards = [os.path.join(repo.scripts, f) for f in ("sqscore.py", "record_guard.py", "synthesis_census.py")]
    backup = os.path.join(repo.out, "backup_%s" % time.strftime("%Y%m%d_%H%M%S"))
    os.makedirs(backup)
    touched = [repo.csv, repo.table] + (guards if update_constants else [])
    for p in touched:
        shutil.copy2(p, os.path.join(backup, os.path.basename(p)))

    def restore():
        for p in touched:
            shutil.copy2(os.path.join(backup, os.path.basename(p)), p)

    try:
        tmp = repo.csv + ".packbody"
        seen = {n: 0 for n in rows}
        with open(repo.csv, newline="") as src, open(tmp, "w", newline="") as dst:
            rd = csv.reader(src)
            w = csv.writer(dst, lineterminator="\n")
            head = next(rd)
            if head != ["id", "n", "square_id", "x", "y", "angle"]:
                raise RuntimeError("unexpected CSV header %r" % head)
            w.writerow(head)
            for r in rd:
                n = int(r[1])
                if n in rows:
                    r = [r[0], r[1], r[2], *rows[n][seen[n]]]
                    seen[n] += 1
                w.writerow(r)
        if any(seen[n] != n for n in rows):
            raise RuntimeError("the CSV does not hold n rows for every promoted n")
        os.replace(tmp, repo.csv)
        with open(repo.table) as fh:
            table = json.load(fh)
        for n, cells in rows.items():
            rec = table[str(n)]
            side = true_geom.side(cells)
            rec["state"] = [[float(v) for v in cell] for cell in cells]
            rec["L"] = str(side)
            rec["L_model"] = float(side)
            rec["src"] = "packbody:joint-squeeze"
            rec["state_src"] = "submission.csv"
            rec["state_digest"] = provenance.state_digest(rec["state"])
        with open(repo.table + ".packbody", "w") as fh:
            json.dump(table, fh, indent=1)
        os.replace(repo.table + ".packbody", repo.table)

        # judge what is now on disk, without relying on any recorded constant
        per = sqscore.load()
        now = sqscore.summarise(per)
        if abs(now["score"] - D(summary["score_after"])) > D("1e-12") or now["beats"] != summary["beats_after"]:
            raise RuntimeError("the written CSV does not score what was staged")
        for n in rows:
            if abs(true_geom.side(table[str(n)]["state"]) - D(table[str(n)]["L"])) > D("1e-9"):
                raise RuntimeError("n=%d: table side disagrees with its pose" % n)
        log("written.  score %.9f, beats %d.  backup: %s" % (now["score"], now["beats"], backup))

        if not update_constants:
            log("\nThe repository guards still record the old total, so they will refuse until updated:")
            log("  scripts/sqscore.py           DELIVERED_SCORE = Decimal(\"%.9f\")" % now["score"])
            log("  scripts/record_guard.py      CANON = \"%s\"" % ("%.9f" % now["score"])[:8])
            log("  scripts/synthesis_census.py  EXPECTED[\"score\"] = \"%.9f\"" % now["score"])
            log("Re-run with `promote --write --update-constants` to have those three lines edited for you.")
            return 0
        _edit(guards[0], r'^DELIVERED_SCORE = Decimal\("[0-9.]+"\)',
              'DELIVERED_SCORE = Decimal("%.9f")' % now["score"])
        _edit(guards[0], r"^DELIVERED_BEATS = \d+", "DELIVERED_BEATS = %d" % now["beats"])
        _edit(guards[1], r'^CANON = "[0-9.]+"', 'CANON = "%s"' % ("%.9f" % now["score"])[:8])
        _edit(guards[2], r'^    "score": "[0-9.]+",', '    "score": "%.9f",' % now["score"])
        for script, args in (("sqscore.py", ()), ("provenance_repair.py", ("--guard",))):
            code, text = _run(repo, script, *args)
            log("%s %s: %s" % (script, " ".join(args), "OK" if code == 0 else "REFUSED"))
            log("  " + "\n  ".join(text.splitlines()[-3:]))
            if code != 0:
                raise RuntimeError(script + " refused the promotion")
        attention = 0
        for script, args in (("record_guard.py", ()), ("synthesis_census.py", ()), ("glm_wheels.py", ("--audit",))):
            code, text = _run(repo, script, *args)
            report_path = os.path.join(backup, script.replace(".py", ".txt"))
            with open(report_path, "w") as fh:
                fh.write(text + "\n")
            log("%s %s: %s" % (script, " ".join(args), "OK" if code == 0 else "NOT GREEN, see " + report_path))
            if code != 0:
                attention += 1
                log("  " + (text.splitlines() or [""])[-1][:250])
        if attention:
            log("\nsubmission.csv and table.json are written.  The items above are yours to settle: "
                "documents are never edited here.  To undo, copy the files in %s back." % backup)
        return 2 if attention else 0
    except Exception as err:                                       # noqa: BLE001
        restore()
        log("promotion refused, every file restored: %s" % err)
        return 1


def run_model(repo, ns, digits, poly, log=print):
    table = load(repo.table)
    own = collect_certificates(repo)
    out = os.path.join(repo.out, "model")
    os.makedirs(os.path.join(out, "certificates"), exist_ok=True)
    if poly:
        try:
            import mpmath  # noqa: F401
        except ImportError:
            raise SystemExit("--poly needs mpmath:  pip install mpmath")
        digits = max(digits, 330)
    ledger = os.path.join(out, "model.jsonl")
    closed = 0
    for n in ns:
        side, state = table[n]
        if n in own and float(own[n]["side_upper_bound"]) < side:
            sq = [[float(F(v)) for v in q] for q in own[n]["squares_x_y_tanhalf"]]
            state = np.array([(x, y, 2 * math.atan(t)) for x, y, t in sq])
        t0 = time.time()
        try:
            z, _, _ = squeeze(state, radius=0.002, max_iter=300, deadline=t0 + 300)
            r = model_solve(z, digits=digits, iterations=140)
        except ModelError as err:
            log("n=%-4d model did not close: %s" % (n, str(err)[:150]))
            with open(ledger, "a") as fh:
                fh.write(json.dumps({"n": n, "closed": False, "why": str(err)[:600]}) + "\n")
            continue
        closed += 1
        cert, value = r.pop("certificate"), r.pop("_value")
        with open(os.path.join(out, "certificates", "n%d.json" % n), "w") as fh:
            json.dump(cert, fh)
        r["closed"] = True
        r["table_side"] = side
        if poly:
            r["polynomial"] = find_polynomial(value, digits - 12, max_degree=poly, max_coeff=10 ** 14)
        with open(ledger, "a") as fh:
            fh.write(json.dumps(r) + "\n")
        log("n=%-4d L = %s...  equations %d, rank %d/%d, first-order optimal %s  (%.1fs)"
            % (n, r["L"][:34], r["equations"], r["rank"], r["unknowns"], r["first_order_optimal"], time.time() - t0))
        if poly:
            p = r["polynomial"]
            log("      %s" % ("degree %d, coefficients high->low %s" % (p["degree"], p["coefficients_high_to_low"])
                              if p else "no integer polynomial found up to degree %d" % poly))
    log("model closed on %d of %d; ledger %s" % (closed, len(ns), ledger))


# ==================================================================== selftest
def selftest(repo, log=print):
    done = []

    def ok(name):
        done.append(name)
        log("ok %2d  %s" % (len(done), name))

    rng = np.random.default_rng(0)
    z = np.c_[rng.uniform(0.4, 2.6, (8, 2)), rng.uniform(0, 1.5, 8)]
    E, g = energy(z, 3.0)
    for i in range(8):
        for k in range(3):
            a, b = z.copy(), z.copy()
            a[i, k] += 1e-6; b[i, k] -= 1e-6
            assert abs((energy(a, 3.0)[0] - energy(b, 3.0)[0]) / 2e-6 - g[i, k]) < 1e-6
    ok("overlap energy gradient matches finite differences")
    h = F(1, 2)
    assert check([(h, h, F(0)), (F(3, 2), h, F(0))])[:2] == (True, F(2))
    assert not check([(h, h, F(0)), (F(3, 2) - F(1, 10 ** 30), h, F(0))])[0]
    assert not check([(h, h, F(0)), (F(3, 2), h, F(0))], F(1, 10 ** 30))[0]
    ok("exact gate: touching is legal, 1e-30 overlap is refused, clearance demand honoured")
    S5 = 2 + math.sqrt(0.5)
    exact = np.array([(0.5, 0.5, 0), (S5 - 0.5, 0.5, 0), (0.5, S5 - 0.5, 0), (S5 - 0.5, S5 - 0.5, 0),
                      (S5 / 2, S5 / 2, math.pi / 4)])
    start = exact * [1.02, 1.02, 1] + np.random.default_rng(3).normal(0, 0.01, (5, 3))
    zz, L, _ = squeeze(start)
    assert abs(L - S5) < 1e-9, L
    ok("squeeze reaches s(5) = 2 + sqrt(2)/2 to 1e-9")
    r = model_solve(zz, digits=60)
    with localcontext() as ctx:
        ctx.prec = 70
        assert abs(r["_value"] - (2 + D(2).sqrt() / 2)) < D("1e-55")
    assert verify_certificate(r["certificate"])[0] and r["first_order_optimal"]
    ok("contact model gives s(5) to 55 digits with an exact certificate")
    vc = repo.module("verify_certificates")
    res = vc.verify_document({"format": "galois-certificate/1",
                              "certificates": [to_cell_sentence(r["certificate"], "selftest-n5")]})
    assert res["ok"], res
    ok("the repository's verify_certificates accepts the exported certificate")
    cells = render_row(r["certificate"], F(2, 10 ** 10))
    assert gate_printed(cells) is not None
    assert gate_printed(render_row(r["certificate"], F(-2, 10 ** 10))) is None
    ok("printed-row gate accepts the padded render and refuses a 2e-10 compression")
    c2 = certify([(0.5, 0.5, 0.0), (1.6, 0.5, 0.0)])
    d5 = strip_certificate(c2, 5)
    assert verify_certificate(d5)[0] and F(d5["side_exact"]) == F(c2["side_exact"]) + 1
    assert verify_certificate(removed_certificate(d5, 3))[0]
    ok("closure: L-strip adds exactly 1, removal keeps the side")
    got = []
    for _ in range(2):
        tmp = tempfile.mkdtemp()
        org = Organism(tmp, [5], seed=7, workers=1, log=lambda s: None)
        org.live(episodes=30)
        got.append(org.m.best(5)["side"])
        shutil.rmtree(tmp)
    assert abs(got[0] - S5) < 1e-8 and got[0] == got[1], got
    ok("blind search finds s(5) from nothing and replays exactly")
    per = repo.module("sqscore").load()
    log("[selftest] %d controls passed; sqscore reads %.9f from this checkout"
        % (len(done), repo.module("sqscore").summarise(per)["score"]))


# ========================================================================= CLI
def _rows(text):
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


def _evolve(repo, a):
    targets = _rows(a.n)
    mem = os.path.join(repo.out, a.memory)
    org = Organism(mem, targets, seed=a.seed, workers=a.workers, hops=150)
    refs = load(repo.table)
    if not a.blind:
        near = sorted({m for n in targets for m in (n - 1, n, n + 1) if m in refs})
        for n in near:
            z, side, info = squeeze(refs[n][1], radius=0.002, want_forces=True)
            cert = certify(z)
            if org.m.offer(n, side, z, "imported", info.get("forces")) == "best":
                with open(os.path.join(mem, "certificates", "n%d.json" % n), "w") as fh:
                    json.dump(cert, fh)
        print("warm start from the table: %d rows" % len(near))
    page = os.path.join(mem, "report.html")
    show = lambda o: report(o.m, targets, page, refs)
    print("targets %s, %d worker(s); live view %s" % (a.n, a.workers, page))
    try:
        done, secs = org.live(minutes=a.minutes, episodes=a.episodes, on_round=show)
        print("%d episodes in %.0f s" % (done, secs))
    except KeyboardInterrupt:
        org.m.save()
        print("stopped; the same command resumes.")
    report(org.m, targets, page, refs, refresh=False)
    for n in targets:
        b = org.m.best(n)
        if b:
            print("n=%-4d side %.10f  table %.10f  difference %+.2e" % (n, b["side"], refs[n][0], b["side"] - refs[n][0]))
    print("to bank any gain: packbody_plugin.py promote")


def _polish(repo, a, log=print):
    s = polish_rows(repo.table, os.path.join(repo.out, "polish"), rows=_rows(a.n) if a.n else None,
                    workers=a.workers, seconds=a.seconds, log=log)
    log(json.dumps(s, indent=1))


def main(argv=None):
    p = argparse.ArgumentParser(prog="packbody_plugin.py", description="PackBody plugin for squares_in_squares")
    p.add_argument("--root", default=os.path.dirname(HERE), help="repository root (default: parent of this file's folder)")
    s = p.add_subparsers(dest="cmd", required=True)
    cores = os.cpu_count() or 1
    s.add_parser("selftest")
    for name in ("full", "polish"):
        q = s.add_parser(name)
        q.add_argument("--n", help="rows, e.g. 600-998 (default: every row that beats the grid)")
        q.add_argument("--workers", type=int, default=cores)
        q.add_argument("--seconds", type=float, default=600, help="time cap per row")
    e = s.add_parser("evolve", help="search; warm-started from the table unless --blind")
    e.add_argument("--n", required=True)
    e.add_argument("--minutes", type=float)
    e.add_argument("--episodes", type=int)
    e.add_argument("--memory", default="memory")
    e.add_argument("--blind", action="store_true")
    e.add_argument("--workers", type=int, default=cores)
    e.add_argument("--seed", type=int, default=1)
    m = s.add_parser("model", help="solve the contact model of table rows to high precision")
    m.add_argument("--n", required=True)
    m.add_argument("--digits", type=int, default=60)
    m.add_argument("--poly", type=int, default=0, metavar="MAXDEGREE", help="also search for an integer polynomial")
    s.add_parser("stage", help="gate certificates into candidate rows (writes only under workspace/push/packbody)")
    w = s.add_parser("promote")
    w.add_argument("--write", action="store_true")
    w.add_argument("--update-constants", action="store_true",
                   help="also edit the delivered score in sqscore, record_guard and synthesis_census")
    a = p.parse_args(argv)
    repo = Repo(a.root)
    os.makedirs(repo.out, exist_ok=True)
    _lib()
    if a.cmd == "selftest":
        selftest(repo)
    elif a.cmd == "polish":
        _polish(repo, a)
    elif a.cmd == "full":
        selftest(repo)
        _polish(repo, a)
        stage(repo)
        print("\nNothing delivered was changed.  Next: packbody_plugin.py promote   (then --write)")
    elif a.cmd == "evolve":
        _evolve(repo, a)
    elif a.cmd == "model":
        run_model(repo, _rows(a.n), a.digits, a.poly)
    elif a.cmd == "stage":
        stage(repo)
    elif a.cmd == "promote":
        return promote(repo, a.write, a.update_constants)
    return 0


if __name__ == "__main__":
    sys.exit(main())
