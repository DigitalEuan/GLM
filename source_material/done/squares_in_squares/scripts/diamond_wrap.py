#!/usr/bin/env python3
r"""diamond_wrap.py — the n = 5 diamond frame generalised, and the bottom-up wrap test.

Run 178.  Two parts, two questions.

PART 1 — THE GENERALISED Q(sqrt 2) DIAMOND FRAME.

  The delivered n = 5 pose is an axis frame with four corner pockets around one
  45-degree square: centres (0.5, 0.5), (2.207107, 0.5), ... and the tilted square
  at (1.353553, 1.353553) with word (sqrt2/2, sqrt2/2).  Its side is exactly

      L = 2 + 1/sqrt 2 = 2.7071067811865475...,

  1.26e-9 under the delivered 2.707106782448 (the render pad; doc 120 §C3 already
  recorded that agreement).  Reading it as "a frame of thickness a with a central
  m x m grain whose half-bbox is m/sqrt2" gives the family

      n = m^2 + 4 p^2,          L = 2 p + m / sqrt2,          a = 2 p,

  i.e. an m x m block of unit squares at 45 degrees (its bounding box is exactly
  m*sqrt2) centred in a box whose four corners carry p x p blocks of upright unit
  squares.  The construction is *exactly tight for every (m, p)*: the inner corner
  (p, p) of each corner block lies on the diamond's boundary, because

      |dx| + |dy| = (L/2 - p) + (L/2 - p) = L - 2p = m/sqrt2,

  so the layout has four exact point contacts and nothing else.  It is legal iff
  the grain fits, i.e. L >= m*sqrt2, i.e. m <= 2*sqrt2*p.

  The sweep below enumerates every (m, p) with n <= 1000 (m = 1..31, which covers
  the brief's m = 1..22 and the whole arithmetic range), gates each layout with
  the exact Q(sqrt2) SAT, and applies removal closure to the 293 open ties.  It is
  float-free: every side, every count and every comparison is integer/Fraction.

  The defect budget of run 177 bounds the sweep before it runs.  Every non-axis
  square has bbox defect (|cos t| + |sin t|)^2 - 1 >= 1, with equality at 45
  degrees, so a grain of m^2 tilted squares has defect m^2 and a beat at an open
  tie needs

      m^2 <= sum e_i < r <= 25   =>   m <= 4.

  m = 5..22 cannot appear at any open tie however the frame is built.  The sweep
  confirms it the other way round: no (m, p) with m >= 2 beats its own ceiling at
  all, and the only beats in the family are m = 1 (n = 4p^2 + 1, the known Block45
  law), every one of which is an already-delivered row.

PART 2 — THE BOTTOM-UP WRAP TEST ON THE FIVE LARGEST-r OPEN TIES.

  For each of the five open ties with the largest deficit (n = 999 r = 25, 937 and
  1000 r = 24, 877 and 938 r = 23 — n = 998, the brief's example, is not an open
  tie) the box is seeded at L = K - 0.005 with a central 45-degree m x m grain
  (m = 4: the largest defect the budget allows at r = 24) surrounded by free
  upright squares on a jittered lattice, and relaxed with coupled (x, y, theta)
  dynamics: min-translation separation projection for the centres, a per-square
  coordinate descent on theta over a candidate fan, walls clamped.  No rigid strip
  template is imposed and no contact graph is declared: the contacts that form are
  whatever the projection produces.

  Floats propose; nothing here decides.  A pose with worst penetration < 1e-6 is
  snapped to rational spinors and handed to the exact gate (`snap_certify` +
  `qsqrt2`), and only a candidate that passes that gate and beats the delivered
  side by more than 1e-9 would enter C1-C4.  The residuals are the result.

    python3 scripts/diamond_wrap.py --scan
    python3 scripts/diamond_wrap.py --selftest
"""
from __future__ import annotations

import bisect
import json
import math
import os
import sys
import time
from decimal import Decimal, getcontext
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import numpy as np                       # noqa: E402  (part 2 proposes only)

import composite_scan as CS              # noqa: E402  (the open-tie definition)
import qsqrt2 as QS                      # noqa: E402  (C1's exact judge)
import snap_certify as SC                # noqa: E402  (rational-spinor frames)

getcontext().prec = 60

LEDGER = os.path.join(ROOT, "workspace/push/diamond_wrap.json")

Q2 = QS.Q2
HALF = Q2(F(1, 2))
M_MAX, P_MAX = 31, 15
GRAIN_MAX = 4            # m^2 < r <= 25, so the grain cannot exceed 4 x 4
WRAP = 0.005             # part 2 seeds the box this far under K
REACH = 2.05             # two unit squares overlap only below this centre distance
PEN_FLOOR = 1e-6         # below this a pose enters the exact path


# =========================================================== part 1: the frame
def frame_layout(m: int, p: int):
    """The exact Q(sqrt2) layout: m x m grain at 45 degrees + four p x p corners.

    Returns (cells, words, L) with every quantity exact.  The grain is centred in
    the box and its bounding box is exactly m*sqrt2; the corner blocks fill
    [0,p]^2, [L-p,L]x[0,p], and so on.  Nothing is rounded and nothing is tested
    here: legality is the gate's business.
    """
    L = Q2(2 * p) + Q2(0, F(m, 2))                  # 2p + m/sqrt2
    c = HALF * L
    cells, words = [], []
    for u in range(m):
        for v in range(m):
            cells.append((c + Q2(0, F(u - v, 2)),      # (u - v)/sqrt2
                          c + Q2(0, F(u + v - (m - 1), 2))))
            words.append(QS.word_45())
    for bx in (0, 1):
        for by in (0, 1):
            x0 = Q2(0) if bx == 0 else L - Q2(p)
            y0 = Q2(0) if by == 0 else L - Q2(p)
            for i in range(p):
                for j in range(p):
                    cells.append((x0 + Q2(i) + HALF, y0 + Q2(j) + HALF))
                    words.append(QS.AXIS)
    return cells, words, L


GATE_REACH = 1.45        # two unit squares overlap only if |dx| < sqrt2 on both axes
GATE_FULL = 200          # below this cell count `qsqrt2.gate` also runs in full


def gate_pairs(cells, words, reach: float = GATE_REACH):
    """The exact SAT predicate over a conservative pair list.

    Two unit squares overlap only if |dx| < sqrt2 and |dy| < sqrt2 on both axes, so
    a pair at 1.45 or more on either axis cannot overlap.  The float step is that
    pair list and nothing else: every decision below is the exact sign of
    `qsqrt2.pair_axes`, which is the predicate `qsqrt2.gate` runs.  The full gate is
    also run on every layout with `n <= GATE_FULL` and the two verdicts must agree
    (selftest control 10), because the O(n^2) Python prune inside `QS.gate` costs
    seconds at n = 1000 while the pair list costs milliseconds.
    """
    xs = np.array([float(c[0]) for c in cells])
    ys = np.array([float(c[1]) for c in cells])
    hx = np.array([float(abs(c) + abs(s)) / 2.0 for c, s in words])
    pi, pj = pairs_within(xs, ys, reach)
    if pi.size:
        # a second necessary condition: if |dx| >= h_i + h_j the pair is separated
        # on the x axis, so it cannot overlap.  Exact contacts (|dx| = h_i + h_j)
        # are dropped here and are still separated, so the verdict is unchanged.
        keep = ((np.abs(xs[pi] - xs[pj]) < hx[pi] + hx[pj])
                & (np.abs(ys[pi] - ys[pj]) < hx[pi] + hx[pj]))
        pi, pj = pi[keep], pj[keep]
    viol = 0
    for i, j in zip(pi.tolist(), pj.tolist()):
        if not any(sl.sign() >= 0 for _q, sl, _n, _o
                   in QS.pair_axes(cells, words, i, j, Q2)):
            viol += 1
    return {"ok": viol == 0, "violations": viol, "L": QS.side(cells, words, Q2)}


def fits(m: int, p: int) -> bool:
    """The grain's bounding box fits the box: L >= m*sqrt2, exactly."""
    L = Q2(2 * p) + Q2(0, F(m, 2))
    return (L - Q2(0, m)).sign() >= 0


def slack(m: int, p: int) -> Q2:
    """L^2 - n, exactly: 2*sqrt2*p*m - m^2/2 (the empty corner triangles)."""
    L = Q2(2 * p) + Q2(0, F(m, 2))
    n = m * m + 4 * p * p
    return L * L - Q2(n)


def closure(N: int, L: Q2, opens, k_of) -> list:
    """Open ties <= N whose ceiling exceeds L: removal closure, decided exactly.

    A pose of N cells at side L covers every row m <= N, and K(m) is
    non-decreasing, so only rows with m > floor(L)^2 can have K(m) > L.
    """
    out = []
    lo = L.floor() ** 2 + 1
    i = bisect.bisect_left(opens, lo)
    while i < len(opens) and opens[i] <= N:
        mm = opens[i]
        if (Q2(k_of(mm)) - L).sign() > 0:
            out.append(mm)
        i += 1
    return out


def part_frame(opens, deliv, log):
    """Every (m, p) with n <= 1000: its exact margin, and the gate where it bites.

    A hit needs K(m') > L for some open tie m' <= N, and K is non-decreasing, so it
    needs K(N) > L: a layout whose margin L - K(N) is >= 0 cannot close onto any tie,
    legal or not.  The exact gate is therefore run where it decides something — the
    ceiling-beating members, the open-tie rows, and every layout small enough to be
    cheap — and the rest are decided by the margin alone.  Every margin and every
    comparison below is exact (Q2 and integers).
    """
    t0 = time.time()
    openset = set(opens)
    trials = feasible = gated = 0
    full_gates = [0]
    beats, hits, visited = 0, [], []
    m_beats = set()
    rows_beat = []
    closest_tie = None          # (margin, n, m, p) smallest L - K over open ties
    closest_deliv = None        # (delivered - L, n, m, p) best side against the table
    for m in range(1, M_MAX + 1):
        if m * m + 4 > 1000:
            break
        for p in range(1, P_MAX + 1):
            N = m * m + 4 * p * p
            if N > 1000:
                break
            trials += 1
            if not fits(m, p):
                continue
            feasible += 1
            L = Q2(2 * p) + Q2(0, F(m, 2))
            margin = L - Q2(CS.K(N))
            beat = margin.sign() < 0
            is_open = N in openset
            d = Decimal(deliv[N]) - Decimal(L.decimal(40))
            if beat:
                beats += 1
                m_beats.add(m)
                rows_beat.append({"m": m, "p": p, "n": N, "L": str(L),
                                  "K": CS.K(N), "delivered": str(deliv[N]),
                                  "vs_delivered": str(d), "vs_delivered_f": float(d)})
            if closest_deliv is None or d > closest_deliv[0]:
                closest_deliv = (d, N, m, p)
            if is_open:
                visited.append({"m": m, "p": p, "n": N, "L": str(L),
                                "K": CS.K(N), "margin": str(margin),
                                "margin_f": float(margin),
                                "gated": bool(N <= GATE_FULL or beat
                                              or float(margin) < 1.0)})
                if closest_tie is None or float(margin) < float(closest_tie[0]):
                    closest_tie = (margin, N, m, p)
            if N <= GATE_FULL or beat or (is_open and float(margin) < 1.0):
                cells, words, Lc = frame_layout(m, p)
                g = gate_pairs(cells, words)
                if not (g["ok"] and g["violations"] == 0 and g["L"] == L):
                    raise SystemExit(f"family refused at m={m}, p={p}: {g} "
                                     f"(declared L={L})")
                if len(cells) != N:
                    raise SystemExit(f"count failed at m={m}, p={p}")
                gated += 1
                if N <= GATE_FULL:
                    full = QS.gate(cells, words, Q2)
                    if not full["ok"] or full["L"] != L:
                        raise SystemExit(f"full gate disagrees at m={m}, p={p}")
                    full_gates[0] += 1
            for mm in closure(N, L, opens, CS.K):
                hits.append({"n": mm, "N": N, "m": m, "p": p, "L": str(L),
                             "K": CS.K(mm)})
    dt = time.time() - t0
    log["frame"] = {
        "pairs": trials, "feasible": feasible, "gated": gated,
        "full_gates": full_gates[0],
        "beats": beats, "beat_m": sorted(m_beats), "beat_rows": rows_beat,
        "open_ties_visited": visited, "hits": hits, "seconds": round(dt, 2),
        "closest_open_tie": None if closest_tie is None else
        {"n": closest_tie[1], "m": closest_tie[2], "p": closest_tie[3],
         "margin": str(closest_tie[0])},
        "closest_delivered": None if closest_deliv is None else
        {"n": closest_deliv[1], "m": closest_deliv[2], "p": closest_deliv[3],
         "gain": str(closest_deliv[0])},
    }
    print(f"(1) frame family: {trials} (m, p) pairs with n <= 1000; "
          f"{feasible} have the grain inside the box (m <= 2*sqrt2*p); "
          f"{gated} gated exactly ({full_gates[0]} by qsqrt2.gate in full), all legal")
    print(f"    beats its own ceiling: {beats}, at m = {sorted(m_beats)} only "
          f"(n = 4p^2 + 1, the Block45 law)")
    print(f"    rows of the family that are open ties: {len(visited)}"
          + (f"; closest margin L - K = {float(closest_tie[0]):+.9f} at "
             f"n = {closest_tie[1]} (m={closest_tie[2]}, p={closest_tie[3]})"
             if closest_tie else ""))
    if closest_deliv:
        print(f"    best side against the delivered table: {float(closest_deliv[0]):+.3e} "
              f"at n = {closest_deliv[1]} (m={closest_deliv[2]}, p={closest_deliv[3]})")
    print(f"    open ties beaten (removal closure): {len(hits)}")
    for h in hits[:10]:
        print(f"      n={h['n']} by N={h['N']} (m={h['m']}, p={h['p']}), "
              f"K={h['K']}, L={float(Q2(2 * h['p']) + Q2(0, F(h['m'], 2))):.9f}")
    return hits


# ==================================================== part 2: the wrap test
def grain_f(m: int, cx: float, cy: float):
    """The same m x m 45-degree grain in floats, centred at (cx, cy)."""
    h = 0.5 * (m - 1)
    s = math.sqrt(0.5)
    return [(cx + (u - v) * s, cy + (u + v - 2 * h) * s)
            for u in range(m) for v in range(m)]


def hits_diamond(x: float, y: float, cx: float, cy: float, r: float) -> bool:
    """Does the unit cell centred at (x, y) overlap {|dx| + |dy| <= r}?  Exactly."""
    dx = max(0.0, abs(x - cx) - 0.5)
    dy = max(0.0, abs(y - cy) - 0.5)
    return dx + dy < r - 1e-12


def seed_row(n: int, k: int, m: int = GRAIN_MAX, where: str = "centre",
             jitter: float = 2e-3, rng_seed: int = 0):
    """Seed at L = K - WRAP: a central grain plus free upright squares.

    The upright seed is a jittered K x K lattice with every cell that overlaps the
    diamond removed and the outermost (corner) cells dropped until the count is
    exact — the same corner-notch shape the delivered frontier rows carry.  No
    strip template and no declared contact: the relaxation decides the contacts.
    """
    L = k - WRAP
    r = m / math.sqrt(2.0)
    cx, cy = (L / 2, L / 2) if where == "centre" else (r + 0.35, r + 0.35)
    grain = grain_f(m, cx, cy)
    free = [(i + 0.5, j + 0.5) for i in range(k) for j in range(k)
            if not hits_diamond(i + 0.5, j + 0.5, cx, cy, r)]
    need = n - m * m
    if len(free) < need:
        raise SystemExit(f"seed starved: n={n} k={k} m={m} has {len(free)} free "
                         f"cells for {need} upright squares")
    free.sort(key=lambda c: (-(abs(c[0] - L / 2) + abs(c[1] - L / 2)), c))
    keep = free[len(free) - need:]
    cells = [(x, y, math.pi / 4) for x, y in grain] + [(x, y, 0.0) for x, y in keep]
    xy = np.array([[x, y] for x, y, _ in cells], dtype=float)
    rng = np.random.default_rng(rng_seed)
    xy += rng.normal(0.0, jitter, xy.shape)
    th = np.array([t for _, _, t in cells], dtype=float)
    return xy[:, 0].copy(), xy[:, 1].copy(), th


def pairs_within(x, y, reach: float = REACH):
    """Every pair that can overlap: |dx| < reach and |dy| < reach (a 3x3 hash)."""
    grid: dict = {}
    for i in range(len(x)):
        grid.setdefault((int(math.floor(x[i] / reach)), int(math.floor(y[i] / reach))),
                        []).append(i)
    pi, pj = [], []
    for (cx, cy), ids in grid.items():
        for dx, dy in ((0, 0), (1, 0), (1, 1), (0, 1), (-1, 1)):
            other = grid.get((cx + dx, cy + dy))
            if not other:
                continue
            if dx == 0 and dy == 0:
                for a in range(len(ids)):
                    for b in range(a + 1, len(ids)):
                        pi.append(ids[a])
                        pj.append(ids[b])
            else:
                for a in ids:
                    for b in other:
                        pi.append(a)
                        pj.append(b)
    pi = np.array(pi, dtype=np.int64)
    pj = np.array(pj, dtype=np.int64)
    if pi.size:
        # the diagonal neighbour cells reach 2*reach on an axis: keep the pairs
        # that can actually overlap, so the list is exactly the brute-force one
        keep = (np.abs(x[pi] - x[pj]) < reach) & (np.abs(y[pi] - y[pj]) < reach)
        pi, pj = pi[keep], pj[keep]
        pi, pj = np.minimum(pi, pj), np.maximum(pi, pj)   # canonical order
    return pi, pj


def overlaps(x, y, th, pi, pj):
    """The four-axis SAT overlap of every pair, and the active axis index.

    On square i's own axis its extent is exactly 1/2, so the shared half-extent is
    `1/2 + (|cos dphi| + |sin dphi|) / 2` — the same closed form `regularize._pairs`
    uses.  Positive = overlap, negative = a gap.
    """
    c, s = np.cos(th), np.sin(th)
    ci, si, cj, sj = c[pi], s[pi], c[pj], s[pj]
    dx, dy = x[pj] - x[pi], y[pj] - y[pi]
    qx = np.stack([ci, -si, cj, -sj])
    qy = np.stack([si, ci, sj, cj])
    dq = dx * qx + dy * qy
    cD = ci * cj + si * sj
    sD = ci * sj - si * cj
    h = 0.5 + 0.5 * (np.abs(cD) + np.abs(sD))
    ov = h - np.abs(dq)
    k = ov.argmin(axis=0)
    col = np.arange(pi.size)
    return ov[k, col], k, qx, qy, dq


def wall_pen(x, y, th, L):
    """Per-square wall violation, four walls, exact in floats."""
    c, s = np.cos(th), np.sin(th)
    h = 0.5 * (np.abs(c) + np.abs(s))
    return np.maximum.reduce([np.zeros_like(x), h - x, x + h - L, h - y, y + h - L])


def worst_of(x, y, th, L, pi, pj) -> float:
    ov = np.maximum(overlaps(x, y, th, pi, pj)[0], 0.0)
    pen = float(ov.max()) if ov.size else 0.0
    return max(pen, float(wall_pen(x, y, th, L).max()))


def project(x, y, th, L, pi, pj, step: float) -> float:
    """One min-translation separation pass; returns the worst penetration."""
    if pi.size:
        ov, k, qx, qy, dq = overlaps(x, y, th, pi, pj)
        ov = np.maximum(ov, 0.0)
        col = np.arange(pi.size)
        ax, ay = qx[k, col], qy[k, col]
        proj = dxq = dq[k, col]
        sgn = np.where(proj >= 0.0, 1.0, -1.0)
        push = 0.5 * step * ov
        np.add.at(x, pi, -push * sgn * ax)
        np.add.at(x, pj, +push * sgn * ax)
        np.add.at(y, pi, -push * sgn * ay)
        np.add.at(y, pj, +push * sgn * ay)
    c, s = np.cos(th), np.sin(th)
    h = 0.5 * (np.abs(c) + np.abs(s))
    np.clip(x, h, L - h, out=x)
    np.clip(y, h, L - h, out=y)
    return worst_of(x, y, th, L, pi, pj)


def angle_pass(x, y, th, L, pi, pj, active, delta: float, fan: int = 5):
    """Per-square coordinate descent on theta over a fan of `fan` offsets.

    One global evaluation per trial, then each square takes its own best offset, so
    the sweep is a block coordinate descent on the angles (a physical relaxation
    step, not a search over templates).  Returns how many squares moved.
    """
    n = len(x)
    ks = np.arange(-(fan // 2), fan // 2 + 1)
    local = np.empty((len(ks), n))
    for t, k in enumerate(ks):
        th_t = th.copy()
        th_t[active] += k * delta
        if pi.size:
            ov = np.maximum(overlaps(x, y, th_t, pi, pj)[0], 0.0)
            acc = np.zeros(n)
            np.add.at(acc, pi, ov)
            np.add.at(acc, pj, ov)
        else:
            acc = np.zeros(n)
        local[t] = acc + wall_pen(x, y, th_t, L)
    best = local.argmin(axis=0)
    mid = fan // 2
    moved = 0
    for j in active:
        b = best[j]
        if b != mid and local[b, j] < local[mid, j] - 1e-15:
            th[j] += ks[b] * delta
            moved += 1
    return moved


def tilted_count(th) -> int:
    """How many squares are not on a multiple of 90 degrees (sin 2t != 0)."""
    return int(np.count_nonzero(np.abs(np.sin(2.0 * th)) > 1e-9))


def pose_side(x, y, th) -> float:
    """The axis-aligned bounding-box side the pose needs, in floats.

    Per-square half-extents: using one global `h` inflates the side by 2*(h_tilted -
    h_axis) = sqrt2 - 1 whenever the extreme square is upright, which is what the
    first version of this function reported.
    """
    c, s = np.cos(th), np.sin(th)
    h = 0.5 * (np.abs(c) + np.abs(s))
    return float(max((x + h).max() - (x - h).min(),
                     (y + h).max() - (y - h).min()))


def relax(x, y, th, L, iters: int = 300, step0: float = 0.6, delta0: float = 0.02,
          track: int = 40, rng_seed: int = 0):
    """Coupled (x, y, theta) relaxation; returns the best pose and its residual."""
    rng = np.random.default_rng(rng_seed)
    pi, pj = pairs_within(x, y)
    best = (worst_of(x, y, th, L, pi, pj), x.copy(), y.copy(), th.copy())
    tilted = set(np.nonzero(np.abs(np.sin(2.0 * th)) > 1e-9)[0].tolist())
    for it in range(iters):
        step = step0 * (0.65 ** (it // 60))
        w = project(x, y, th, L, pi, pj, step)
        if w < best[0]:
            best = (w, x.copy(), y.copy(), th.copy())
        if w < 1e-12:
            break
        if it % 3 == 0:
            pi, pj = pairs_within(x, y)
            if pi.size:
                ov = np.maximum(overlaps(x, y, th, pi, pj)[0], 0.0)
                acc = np.zeros(len(x))
                np.add.at(acc, pi, ov)
                np.add.at(acc, pj, ov)
                worst_idx = set(np.argsort(acc)[-track:].tolist())
            else:
                worst_idx = set()
            active = sorted(tilted | worst_idx)
            angle_pass(x, y, th, L, pi, pj, active, delta0 * (0.6 ** (it // 90)))
        if it % 25 == 24:                       # a small kick out of a jam
            x += rng.normal(0.0, 2e-4, x.shape)
            y += rng.normal(0.0, 2e-4, y.shape)
            c, s = np.cos(th), np.sin(th)
            h = 0.5 * (np.abs(c) + np.abs(s))
            np.clip(x, h, L - h, out=x)
            np.clip(y, h, L - h, out=y)
    w, bx, by, bth = best
    pi, pj = pairs_within(bx, by)
    w = worst_of(bx, by, bth, L, pi, pj)
    return {"worst": w, "x": bx, "y": by, "th": bth,
            "side": pose_side(bx, by, bth), "tilted": tilted_count(bth)}


def cold_polish(x, y, th, L, passes: int = 200):
    """Projection at full step, no jitter, until the residual stops falling.

    The annealed loop trades speed for the ability to escape a jam; a candidate that
    is already below 1e-6 needs the opposite, so the last stage is a cold run: 200
    full-step passes converge geometrically to the float floor, which is what makes
    the 1e-12 rational snap survivable.  Returns (worst, x, y).
    """
    x, y = x.copy(), y.copy()
    pi, pj = pairs_within(x, y)
    w = worst_of(x, y, th, L, pi, pj)
    best = (w, x.copy(), y.copy())
    for it in range(passes):
        if w < 1e-13:
            break
        if it % 5 == 0:
            pi, pj = pairs_within(x, y)
        w = project(x, y, th, L, pi, pj, 1.0)
        if w < best[0]:
            best = (w, x.copy(), y.copy())
    return best


def exact_path(cells, n: int):
    """C1's route: rational spinors, the exact SAT, an exact repair, a certificate.

    The snap moves every angle onto a rational spinor and every centre onto a 1e-12
    grid, so a float pose that is legal to 1e-9 can still overlap by 1e-10 in exact
    arithmetic.  The repair is `snap_certify.relax_simultaneous` at the pose's own
    side — damping + the exact closure, no tolerance — and the gate then decides.
    Nothing here can report `ok` on a pose the exact predicate refuses.
    """
    prop = {"cells": [{"x": f"{x:.13f}", "y": f"{y:.13f}", "a": f"{a:.13f}"}
                      for x, y, a in cells]}
    cc, ww = SC.snap_pose(prop)
    g = QS.gate(cc, ww, F)
    rec = {"status": "gated", "ok": bool(g["ok"]), "violations": g["violations"],
           "contacts": g["contacts"], "L": str(QS.side(cc, ww, F)),
           "clearance": None if g["clearance"] is None else str(g["clearance"])}
    if not g["ok"] and n <= 60:
        L0 = QS.side(cc, ww, F)
        cc2, it, res = SC.relax_simultaneous(cc, ww, L0, iters=120, damping=F(1, 2),
                                             closure=200)
        g2 = QS.gate(cc2, ww, F)
        rec["repair"] = {"iterations": it, "residual": str(res), "ok": bool(g2["ok"])}
        if g2["ok"]:
            cc, g = cc2, g2
    L = QS.side(cc, ww, F)
    rec.update(ok=bool(g["ok"]), violations=g["violations"], contacts=g["contacts"],
               L=str(L), clearance=None if g["clearance"] is None else str(g["clearance"]))
    if g["ok"]:
        cert = SC.certificate(cc, ww, n, L)
        try:
            summ = SC.VC.verify_certificate(cert)
        except SC.VC.Failure:
            summ = {"ok": False}
        rec["certificate"] = bool(summ["ok"])
    return rec


def part_wrap(opens, deliv, log, count: int = 5, iters: int = 300):
    """The five largest-deficit open ties: seed, relax, and gate any near-miss."""
    rows = sorted(opens, key=lambda m: (-(CS.K(m) ** 2 - m), m))[:count]
    out = []
    t0 = time.time()
    print(f"\n(2) bottom-up wrap test: the {count} open ties with the largest r")
    print(f"    {'n':>4} {'K':>2} {'r':>2} {'seed':>10} {'relax':>10} {'cold':>10} "
          f"{'needed':>10} {'vs K':>9} {'tilt':>4} {'s':>5}  gate")
    for n in rows:
        k = CS.K(n)
        r = k * k - n
        rec = {"n": n, "K": k, "r": r, "delivered": str(deliv[n]), "seeds": []}
        for where in ("centre", "corner"):
            x, y, th = seed_row(n, k, GRAIN_MAX, where, rng_seed=n + (0 if where == "centre" else 1))
            pi, pj = pairs_within(x, y)
            seed_pen = worst_of(x, y, th, k - WRAP, pi, pj)
            t1 = time.time()
            got = relax(x, y, th, k - WRAP, iters=iters,
                        rng_seed=n + (0 if where == "centre" else 1))
            dt = time.time() - t1
            pw, px, py = cold_polish(got["x"], got["y"], got["th"], k - WRAP)
            side = pose_side(px, py, got["th"])
            entry = {"where": where, "seed_pen": seed_pen,
                     "worst": got["worst"], "cold": pw, "side": side,
                     "deficit": side - k, "tilted": got["tilted"],
                     "seconds": round(dt, 1), "gate": "not entered"}
            if pw < PEN_FLOOR:
                cells = [(float(px[i]), float(py[i]), float(got["th"][i]))
                         for i in range(n)]
                entry["gate"] = exact_path(cells, n)
            rec["seeds"].append(entry)
            print(f"    {n:4d} {k:2d} {r:2d} {where:>10} {got['worst']:10.3e} "
                  f"{pw:10.3e} {side:10.6f} {side - k:+9.6f} "
                  f"{got['tilted']:4d} {dt:5.1f}  "
                  + ("exact" if entry["gate"] != "not entered"
                     else f">{PEN_FLOOR:.0e}"))
        out.append(rec)
    log["wrap"] = {"rows": out, "seconds": round(time.time() - t0, 1),
                   "iters": iters, "wrap": WRAP, "grain": GRAIN_MAX}
    ws = [s["cold"] for rec in out for s in rec["seeds"]]
    ds = [s["deficit"] for rec in out for s in rec["seeds"]]
    print(f"    residuals: cold penetration {min(ws):.3e}..{max(ws):.3e}; "
          f"needed side - K {min(ds):+.6f}..{max(ds):+.6f}")
    print(f"    candidates below {PEN_FLOOR:.0e}: "
          f"{sum(1 for rec in out for s in rec['seeds'] if s['gate'] != 'not entered')}")
    return out


# ================================================================== selftest
def selftest() -> int:
    ok = 0

    # 1. the delivered n = 5 seed is this family at (m, p) = (1, 1)
    cells, words, L = frame_layout(1, 1)
    g = QS.gate(cells, words, Q2)
    exact = Q2(2) + Q2(0, F(1, 2))
    delivered = Decimal("2.707106782448")
    gap = delivered - Decimal(exact.decimal(40))
    assert L == exact and g["ok"] and g["violations"] == 0
    assert len(cells) == 5 and g["clearance"] == Q2(0)
    print(f"  1. (m,p)=(1,1): {len(cells)} cells, L = {exact} = "
          f"{exact.decimal(20)}..., exact gate ok, clearance 0; "
          f"delivered pad {gap:+.3e}")
    ok += 1

    # 2. a larger member: (2, 5) has 104 cells at exactly 10 + sqrt2
    cells, words, L = frame_layout(2, 5)
    g = QS.gate(cells, words, Q2)
    assert len(cells) == 104 and g["ok"] and g["violations"] == 0
    assert L == Q2(10) + Q2(0, 1) and QS.side(cells, words, Q2) == L
    print(f"  2. (m,p)=(2,5): {len(cells)} cells, L = {L} exactly, exact gate "
          f"ok, {g['contacts']} contacts")
    ok += 1

    # 3. each of the four inner corners is on the diamond's boundary, for every (m, p)
    bad = 0
    checked = 0
    for m in range(1, 8):
        for p in range(1, 7):
            if not fits(m, p):
                continue
            cells, words, L = frame_layout(m, p)
            for bx in (0, 1):
                for by in (0, 1):
                    # the corner block's cell whose far corner is the inner corner
                    cx = (Q2(p) - HALF) if bx == 0 else (L - Q2(p) + HALF)
                    cy = (Q2(p) - HALF) if by == 0 else (L - Q2(p) + HALF)
                    corner = min(range(len(cells)),
                                 key=lambda i: abs(cells[i][0] - cx)
                                 + abs(cells[i][1] - cy))
                    touch = False
                    for i in range(m * m):
                        if any(sl == Q2(0) for _q, sl, _n, _o
                               in QS.pair_axes(cells, words, corner, i, Q2)):
                            touch = True
                            break
                    checked += 1
                    if not touch:
                        bad += 1
    assert bad == 0, (bad, checked)
    print(f"  3. {checked} inner corners over every feasible (m, p) with m <= 7, "
          f"p <= 6: the corner block touches the grain with slack exactly 0")
    ok += 1

    # 4. an infeasible member sticks out of its own box
    stuck = [0]
    for m, p in ((4, 1), (5, 1), (31, 1), (8, 2)):
        assert not fits(m, p)
        cells, words, L = frame_layout(m, p)
        if not (QS.side(cells, words, Q2) - L).sign() > 0:
            stuck[0] += 1
    assert stuck[0] == 0
    print("  4. m > 2*sqrt2*p is refused by geometry: (4,1), (5,1), (31,1), "
          "(8,2) all have extent > L")
    ok += 1

    # 5. the slack identity L^2 - n = 2*sqrt2*p*m - m^2/2, and the theorem's edge
    for m, p in ((1, 1), (2, 5), (4, 6), (7, 9)):
        got = slack(m, p)
        want = Q2(0, F(2 * p * m, 1)) - Q2(F(m * m, 2))
        assert got == want, (m, p, got, want)
    assert GRAIN_MAX * GRAIN_MAX < 24          # the widest open tie has r = 25
    print("  5. slack identity holds exactly on (1,1), (2,5), (4,6), (7,9); "
          f"grain defect {GRAIN_MAX ** 2} < r = 25, so m <= {GRAIN_MAX}")
    ok += 1

    # 6. the pair list is complete: it agrees with brute force below the reach
    rng = np.random.default_rng(7)
    x = rng.uniform(0.0, 8.0, 60)
    y = rng.uniform(0.0, 8.0, 60)
    th = rng.choice([0.0, math.pi / 4, 0.3], 60)
    pi, pj = pairs_within(x, y)
    listed = {(min(a, b), max(a, b)) for a, b in zip(pi.tolist(), pj.tolist())}
    brute = {(i, j) for i in range(60) for j in range(i + 1, 60)
             if abs(x[i] - x[j]) < REACH and abs(y[i] - y[j]) < REACH}
    assert listed == brute, (len(listed), len(brute))
    ov = overlaps(x, y, th, pi, pj)[0]
    for t in np.nonzero(ov > 0)[0]:
        assert (int(pi[t]), int(pj[t])) in listed
    print(f"  6. pair list: {len(listed)} pairs == brute force at reach {REACH}; "
          f"{int(np.count_nonzero(ov > 0))} overlapping pairs all present")
    ok += 1

    # 7. a legal rigid grid is left exactly alone
    k = 4
    gx = np.array([i + 0.5 for i in range(k) for j in range(k)])
    gy = np.array([j + 0.5 for i in range(k) for j in range(k)])
    gth = np.zeros(len(gx))
    gpi, gpj = pairs_within(gx, gy)
    before = worst_of(gx, gy, gth, 5.0, gpi, gpj)
    x0, y0 = gx.copy(), gy.copy()
    after = project(gx, gy, gth, 5.0, gpi, gpj, 0.6)
    assert before == 0.0 and after == 0.0
    assert np.array_equal(gx, x0) and np.array_equal(gy, y0)
    print(f"  7. a 4x4 grid at L = 5: penetration 0 before and after the "
          f"projection, and no square moves")
    ok += 1

    # 8. the relaxation cannot rescue an area-infeasible box (25 cells, L = 4.995)
    k = 5
    gx = np.array([i + 0.5 for i in range(k) for j in range(k)])
    gy = np.array([j + 0.5 for i in range(k) for j in range(k)])
    gth = np.zeros(len(gx))
    got = relax(gx, gy, gth, 4.995, iters=40, rng_seed=3)
    assert got["worst"] > 1e-6, got["worst"]      # 25 > 4.995^2 by area alone
    print(f"  8. 25 squares in a 4.995 box: the best residual stays "
          f"{got['worst']:.3e} (area 25 > {4.995 ** 2:.5f} forbids it)")
    ok += 1

    # 9. a kicked legal pose is repaired and the whole promote path runs on it
    tab = json.load(open(os.path.join(ROOT, "workspace/submission/table.json")))
    st = [(float(a), float(b), float(c)) for a, b, c in tab["5"]["state"]]
    exact5 = 2.0 + 1.0 / math.sqrt(2.0)
    kick = 1e-7
    x = np.array([c[0] for c in st]) + kick * np.array([math.sin(1.7 * i) for i in range(5)])
    y = np.array([c[1] for c in st]) + kick * np.array([math.cos(2.3 * i) for i in range(5)])
    th = np.array([c[2] for c in st])
    L9 = exact5 + 1.1e-10
    kicked = worst_of(x, y, th, L9, *pairs_within(x, y))
    got = relax(x, y, th, L9, iters=80, rng_seed=11)
    pw, px, py = cold_polish(got["x"], got["y"], got["th"], L9)
    assert kicked > 0.0 and pw < 1e-9, (kicked, got["worst"], pw)
    cells = [(float(px[i]), float(py[i]), float(got["th"][i])) for i in range(5)]
    rec = exact_path(cells, 5)
    assert rec["status"] == "gated"
    print(f"  9. the delivered n = 5 pose kicked {kick:.0e} has penetration "
          f"{kicked:.2e}; at L = {L9:.13f} the cold pass reaches {pw:.2e} and the "
          f"exact path -> ok={rec['ok']}, L={rec['L']}, "
          f"certificate={'yes' if rec.get('certificate') else 'no'}")
    ok += 1

    # 10. the conservative pair gate and the full gate decide the family identically
    checked = 0
    for m in range(1, 8):
        for p in range(1, 7):
            if not fits(m, p):
                continue
            cells, words, L = frame_layout(m, p)
            a, b = gate_pairs(cells, words), QS.gate(cells, words, Q2)
            assert a["ok"] == b["ok"] and a["L"] == b["L"] == L, (m, p)
            checked += 1
    big = []
    for m, p in ((2, 12), (4, 11)):
        cells, words, L = frame_layout(m, p)
        a, b = gate_pairs(cells, words), QS.gate(cells, words, Q2)
        assert a["ok"] == b["ok"] and a["L"] == b["L"] == L, (m, p)
        big.append(len(cells))
        checked += 1
    print(f"  10. the pair gate and qsqrt2.gate agree (ok and L) on {checked} "
          f"layouts, the last two at n = {big[0]} and {big[1]}")
    ok += 1

    print(f"\nselftest: {ok}/10 PASS")
    return 0


# ====================================================================== main
def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    beats, opens, deliv = CS.load()
    print(f"delivered: {len(beats)} beats, {len(opens)} open ties "
          f"(r = {CS.R_LO}..{CS.R_HI}, n <= 1000)")
    log = {"run": 178, "beats": len(beats), "open_ties": len(opens)}
    part_frame(opens, deliv, log)
    part_wrap(opens, deliv, log)
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(log, f, indent=1)
    print(f"\nledger -> {os.path.relpath(LEDGER, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
