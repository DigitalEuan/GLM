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
  double L, M;                       // box width and height
  std::vector<double> c, s, ox, oy;  // cos, sin, corner offsets
  std::vector<int> pairs;
  std::vector<double> ref;
  std::vector<double> stress;  // per-square energy from the last evaluation
  Body(int n_, double L_, double M_) : n(n_), L(L_), M(M_), c(n_), s(n_), ox(4 * n_), oy(4 * n_), stress(n_) {}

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
        double vy = py < 0 ? py : (py > M ? py - M : 0.0);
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

void find_void(const std::vector<double>& z, int n, double L, double M, int skip, Rng& r, double& bx, double& by) {
  double best = -1e9;
  for (int t = 0; t < 160; ++t) {
    double x = r.r(0.35, L - 0.35), y = r.r(0.35, M - 0.35);
    double m = std::min({x, L - x, y, M - y}) * 2.0;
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

void perturb(int op, std::vector<double>& z, int n, double L, double M, const std::vector<double>& stress, Rng& r) {
  switch (op) {
    case OP_JITTER: {
      double a = std::exp(r.r(std::log(0.004), std::log(0.12)));
      for (int i = 0; i < n; ++i) { z[3 * i] += a * r.g(); z[3 * i + 1] += a * r.g(); z[3 * i + 2] += a * r.g(); }
    } break;
    case OP_RELOCATE: {
      int i = pick_square(stress, n, r);
      double x, y; find_void(z, n, L, M, i, r, x, y);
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
    z[3 * i + 1] = std::min(std::max(z[3 * i + 1], 0.4), M - 0.4);
  }
}

}  // namespace

extern "C" {

int pb_nops() { return NOPS; }

double pb_energy(int n, double L, double M, const double* z, double* grad) {
  Body b(n, L, M);
  return b.eval(z, grad);
}

double pb_relax(int n, double L, double M, double* z, int iters) {
  Body b(n, L, M);
  std::vector<double> v(z, z + 3 * n);
  double E = b.relax(v, iters);
  std::memcpy(z, v.data(), sizeof(double) * 3 * n);
  return E;
}

// Monotone basin hopping at a fixed box side L.  z is updated to the best
// (lowest energy) state seen.  Returns the number of hops performed; stops early
// once the state is feasible (E < etol).
int pb_hop(int n, double L, double M, double* z, uint64_t seed, int hops, int iters, double etol,
           const double* weights, double* out_E, int* tries, int* wins) {
  Body b(n, L, M);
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
    perturb(op, cand, n, L, M, stress, r);
    double En = b.relax(cand, iters);
    ++tries[op];
    if (En < E * (1.0 - 1e-3)) { cur.swap(cand); E = En; stress = b.stress; ++wins[op]; }
  }
  std::memcpy(z, cur.data(), sizeof(double) * 3 * n);
  *out_E = E;
  return h;
}

}  // extern "C"
