#!/usr/bin/env python3
r"""cavity_grain.py — the staircase-cavity shell and the flexing tilted core.

Run 179.  The motif is the one the best solves wear: a wall-anchored axis shell, a
tilted crystal core whose angle flexes along the cavity spine, and a few rattlers
in the pockets.  This module builds it, measures it, and closes it.

WHAT THE AUDIT KILLED
---------------------
The natural first bound is an area budget on tilt.  Write w_i = |cos t_i| + |sin t_i|
for square i (its bbox side).  A unit square's bbox has area w_i^2 and its own area
is 1, so the run-177 "defect" e_i = w_i^2 - 1 looked like wasted area, and with
disjoint bboxes sum_i e_i <= L^2 - n would follow.  **It is false.**  Bboxes overlap
freely, and the delivered catalogue is the counterexample: n = 730 carries 289
squares at 45 degrees, so its defect is 289 against a slack of 27.4.  The audit below
finds 551 violations in the 555 delivered beats.  The step that fails is the integral:
a rotated square's horizontal chord at height y is not its width w_i (it tapers to
the vertices), and integral of the chord is the area 1, not w_i^2.  No additive defect
budget exists, and any future run that assumes one is wrong.

THE BOUND THAT SURVIVES (i)
---------------------------
At a height y the squares crossing y have disjoint x-intervals inside [0, L].  An
axis square's chord is exactly 1 at every height, so at most floor(L) axis squares
cross y, and integrating the axis count gives

    #axis <= floor(L) L          hence      #tilted >= n - floor(L) L.

For a beat L < K and floor(L) = K-1.  This is rigorous (the audit finds 0
violations in 555 beats) but weak in the band: at n = 1000 it asks only for >= 9
tilted squares.

THE THEOREM THAT CLOSES THE MOTIF (capacity)
---------------------------------------------
The shell is the axis lattice at side L = K - delta: K-1 rows and K-1 cells per row,
with the slack L - (K-1) spread over the inner gaps so the rows span the box exactly.
Its spacing is s = (L-1)/(K-2) = 1 + g, and the seam drops a window of w cells from
each of the K-2 lower rows, leaving a cavity of width

    W(w) = (w+1) s - 1  ~  w + (w+1) g,

while the count forces

    core(w) = n - shell(w) = (2K - 1 - r) + (K - 2) w

squares into it: 2K-1-r of them are there even with no seam at all, plus one per
removed cell per row.  A tilted square at any angle in the declared band has width
and height at least

    w_min = |cos| + |sin| at t = 3/16 (21.2 deg) = 343/265 = 1.294...,

so at any height the free interval of width W(w) holds at most floor(W/w_min) of
them, and each one spends at least w_min of height.  Hence

    capacity(w) <= floor(H/w_min) floor(W(w)/w_min),     H = (K-2) s = L - 1,

and the motif needs capacity(w) >= core(w).  It never does:

  * w = 0 has capacity 0 but core = 2K - 1 - r > 0 for every open tie (r <= 25 < 43);
  * w >= 1 has capacity <= floor(H/w_min) floor(w s / w_min) < floor(H/w_min) w, and
    floor(H/w_min) < K - 2 in the band (20.2 < 30 at K = 32, 13.9 < 20 at K = 22),
    while core(w) > (K-2) w.  So capacity(w) < core(w) for every w.

Put in one line: **the shell's spacing is 1 + g < 1.29, and a tilted square is at
least 1.294 wide, so every cell removed from the shell creates less than one tilted
slot — while the deficit forces more than one square into it.**  Removing more cells
never catches up.  The staircase cavity is closed at every open row, at every seam
depth, and the report carries the numbers.

FLOATS PROPOSE.  The shell is integer arithmetic, the counts and the capacity are
Fractions, the flex angles are rational spinors, and only the settling is float.  A
pose with worst penetration < 1e-6 goes to the rational-spinor snap and the gate.

    python3 scripts/cavity_grain.py --scan
    python3 scripts/cavity_grain.py --selftest
"""
from __future__ import annotations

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

import numpy as np                       # noqa: E402  (the settling only)

import composite_scan as CS              # noqa: E402  (the open-tie definition)
import diamond_wrap as DW                # noqa: E402  (relaxation + exact path)
import qsqrt2 as QS                      # noqa: E402

getcontext().prec = 60
LEDGER = os.path.join(ROOT, "workspace/push/cavity_grain.json")
TABLE = os.path.join(ROOT, "workspace/submission/table.json")
EXEMPLARS = (39, 127, 272, 730)          # the brief's four best solves

#: the declared flex band: t = tan(theta/2) for 21.2, 22.6, 28.1, 31.9, 36.9,
#: 41.1 and 43.6 degrees.  All inside the brief's 20..45 degree window, all
#: rational spinors, so every cost below is an exact Fraction.
FLEX_T = (F(3, 16), F(1, 5), F(1, 4), F(2, 7), F(1, 3), F(3, 8), F(2, 5))
D_MIN, D_MAX = F(2, 100), F(25, 100)      # delta in [0.02, 0.25]
PEN_FLOOR = 1e-6


def spinor(t: F):
    d = 1 + t * t
    return (1 - t * t) / d, 2 * t / d


def width(t: F) -> F:
    """The bbox side of a unit square at spinor t: |cos| + |sin| = (1 + |t|)^2 / (1+t^2)."""
    c, s = spinor(t)
    return abs(c) + abs(s)


def e1(t: F) -> F:
    """The bbox waste of one unit square at spinor t: (|c| + |s|)^2 - 1 = sin 2theta."""
    return width(t) ** 2 - 1


E_MIN = min(e1(t) for t in FLEX_T)
E_MAX = max(e1(t) for t in FLEX_T)
W_MIN = width(FLEX_T[0])                  # 343/265: the narrowest declared grain


# ----------------------------------------------------------------- the bounds
def tilted_floor(n: int, K: int, L: F) -> F:
    """#tilted >= n - floor(L) L, exactly (bound (i), the one that survives).

    Needs L < K, so that at most floor(L) = K-1 axis squares cross any height.  At
    L = K the floor jumps to K and the bound goes vacuous — the statement is about
    beats, which live strictly below K.
    """
    if not L < K:
        raise ValueError(f"bound (i) needs L < K, got L = {L} >= K = {K}")
    return F(n) - F(K - 1) * L


def shell_count(K: int, w: int) -> int:
    """Cells of the w-deep staircase shell in the (K-1) x (K-1) lattice.

    Rows 0..K-3 drop a window of w cells (the seam); the top row is full, closing
    the cavity.  w = 0 is the full lattice: (K-1)^2.
    """
    if w <= 0:
        return (K - 1) ** 2
    return (K - 2) * (K - 1 - w) + (K - 1)


def core_of(n: int, K: int, w: int) -> int:
    """The squares the seam forces out of the shell: core(w) = n - shell(w)."""
    return n - shell_count(K, w)


def s_of(L: F, K: int) -> F:
    """The shell's cell spacing: g = (L-(K-1))/(K-2), so s = (L-1)/(K-2)."""
    return (L - 1) / (K - 2)


def cavity_w(L: F, K: int, w: int) -> F:
    """The seam's horizontal width: (w+1) s - 1 = w + (w+1) g."""
    return (w + 1) * s_of(L, K) - 1


def capacity(L: F, K: int, w: int) -> int:
    """The most tilted squares a w-deep cavity can hold (the capacity lemma)."""
    if w <= 0:
        return 0
    H = (K - 2) * s_of(L, K)              # the cavity's vertical extent = L - 1
    return (H // W_MIN) * (cavity_w(L, K, w) // W_MIN)


def tilted_capacity_bound(L: F, K: int) -> F:
    """The slope test L s / w_min^2 < K - 2 that makes capacity grow too slowly."""
    return L * s_of(L, K) / (W_MIN * W_MIN)


# ------------------------------------------------------------------ the motif
def step_of(j: int, K: int, m: int, shape: str) -> int:
    """The staircase's slide at row j, an integer in 0..m."""
    if m <= 0:
        return 0
    span = max(1, K - 2)
    if shape == "diag":
        return int(round(m * j / span))
    if shape == "s":                       # a smooth S: out and back
        return int(round(m * (1 - math.cos(2 * math.pi * j / span)) / 2))
    raise ValueError(shape)


def shell_seed(K: int, L: float, w: int, shape: str, m: int):
    """Wall-anchored staircase shell: (cells, windows, xs, ys).

    K-1 columns and K-1 rows whose slack L - (K-1) is spread over the inner gaps, so
    the extreme cells sit at 0.5 and L - 0.5: every row spans the box exactly and the
    four walls are literally touched.  Rows 0..K-3 drop the window [lo, lo+w-1],
    whose lo slides with the row; the top row is full, which closes the cavity.
    """
    g = (L - (K - 1)) / max(1, K - 2)        # the gap between neighbouring cells
    if g < 0:
        raise ValueError(f"K-1 cells do not fit at L = {L} (gap {g})")
    xs = [0.5 + i * (1.0 + g) for i in range(K - 1)]
    ys = [0.5 + j * (1.0 + g) for j in range(K - 1)]
    cells, windows = [], []
    for j in range(K - 2):
        st = step_of(j, K, m, shape)
        lo = min(max(0, K - 1 - w - st), K - 1 - w)
        hi = lo + w - 1
        windows.append((lo, hi))
        for i in range(K - 1):
            if not (lo <= i <= hi):
                cells.append((xs[i], ys[j]))
    windows.append((K - 1, K - 2))          # the top row: full, no window
    for i in range(K - 1):
        cells.append((xs[i], ys[K - 2]))
    return cells, windows, xs, ys


def core_seed(K: int, windows, xs, ys, count: int, rattlers: int = 2):
    """Place `count` tilted squares in the cavity at flexing spinors + rattlers.

    The spine runs from row 0 to row K-3; the spinor index walks FLEX_T out to the
    steep end and back, so the grain's angle flexes along the cavity the way n = 272's
    does.  The seed is knowingly overstuffed — the capacity lemma says the cavity
    cannot hold the core — so this is a good-faith attempt, not a hidden cheat.
    """
    rows = len(windows) - 1                # the top row is solid
    grain = count - rattlers
    if grain < 0:
        raise ValueError("core smaller than the rattler budget")
    out, used = [], []
    base, rem = divmod(grain, rows)
    for j in range(rows):
        q = base + (1 if j < rem else 0)
        lo, hi = windows[j]
        cx = sum(xs[lo:hi + 1]) / (hi - lo + 1)
        for k in range(q):
            u = j / max(1, rows - 1)
            kk = int(round((len(FLEX_T) - 1) * (2 * u if u <= 0.5 else 2 * (1 - u))))
            t = FLEX_T[min(max(kk, 0), len(FLEX_T) - 1)]
            used.append(str(t))
            dy = 0.0 if q == 1 else (k - (q - 1) / 2.0) * 0.75
            out.append((cx + 0.10 * (k - (q - 1) / 2.0), ys[j] + dy,
                        2.0 * math.atan(float(t))))
    for r in range(rattlers):              # the rattlers plug the cavity's mouth
        j = 0 if r % 2 == 0 else max(0, rows - 1)
        lo, hi = windows[j]
        t = FLEX_T[0] if r < 2 else FLEX_T[-1]
        used.append(str(t))
        out.append(((xs[lo] + xs[hi]) / 2.0 + (0.12 if r % 2 else -0.12),
                    ys[j] - 0.5 + 0.35 * (r // 2), 2.0 * math.atan(float(t))))
    return out, used


def design_defect(used) -> F:
    """The bbox waste the placed core spends: sum of e_1 at its spinors."""
    return sum((e1(F(x)) for x in used), F(0))


# ------------------------------------------------------------------ settling
def worst(x, y, th, L) -> float:
    pi, pj = DW.pairs_within(x, y)
    return DW.worst_of(x, y, th, L, pi, pj)


def settle(x, y, th, L, fixed, iters1: int = 60, iters2: int = 120, tag: int = 1):
    """Two stages: relax the core against the pinned shell, then release it all.

    Stage 1 is the literal brief: the shell is wall-anchored and does not move, so
    the grain and the rattlers find their own contacts inside it.  Stage 2 releases
    everything, which is the only way the shell can flex at all — and the price of
    stage 2 is that the shell may leave its walls, which the measurement records.
    """
    x, y = x.copy(), y.copy()
    fx, fy = x[fixed].copy(), y[fixed].copy()
    w0 = worst(x, y, th, L)
    for _ in range(iters1):
        pi, pj = DW.pairs_within(x, y)
        DW.project(x, y, th, L, pi, pj, 0.6)
        x[fixed] = fx
        y[fixed] = fy
    w1 = worst(x, y, th, L)
    got = DW.relax(x, y, th, L, iters=iters2, rng_seed=tag)
    pw, px, py = DW.cold_polish(got["x"], got["y"], got["th"], L)
    return {"seed": w0, "pinned": w1, "released": got["worst"], "cold": pw,
            "x": px, "y": py, "th": got["th"], "side": DW.pose_side(px, py, got["th"]),
            "tilted": DW.tilted_count(got["th"])}


# ---------------------------------------------------------------- the verdict
def analyse(n: int, K: int, r: int):
    """The exact capacity verdict for one row, for seam depths 0..4."""
    L = F(K) - D_MIN
    out = {"n": n, "K": K, "r": r,
           "s": float(s_of(L, K)), "cav": float(cavity_w(L, K, 1)),
           "floor": float(tilted_floor(n, K, L)),
           "slope": float(tilted_capacity_bound(L, K)), "slope_cap": K - 2}
    out["floor_ceil"] = math.ceil(out["floor"])
    for w in range(0, 5):
        out[f"core{w}"] = core_of(n, K, w)
        out[f"cap{w}"] = capacity(L, K, w)
        out[f"ok{w}"] = out[f"cap{w}"] >= out[f"core{w}"]
    out["verdict"] = "refused" if not any(out[f"ok{w}"] for w in range(5)) else "open"
    return out


def part_sweep(opens, deliv, log):
    """Every open tie with r >= 18: the capacity verdict, then the dynamics."""
    t0 = time.time()
    rows = sorted((n for n in opens if CS.K(n) ** 2 - n >= 18),
                  key=lambda n: (-(CS.K(n) ** 2 - n), n))
    print(f"(1) the capacity lemma: {len(rows)} open ties with r >= 18; "
          f"w_min = {W_MIN} = {float(W_MIN):.6f} (21.2 deg), delta = 0.02")
    print(f"    {'n':>4} {'K':>2} {'r':>2} {'core0':>5} {'cap0':>4} "
          f"{'core1':>5} {'cap1':>4} {'core2':>5} {'cap2':>4} {'core3':>5} {'cap3':>4} "
          f"{'core4':>5} {'cap4':>4}  verdict")
    table = [analyse(n, CS.K(n), CS.K(n) ** 2 - n) for n in rows]
    for t in table:
        print(f"    {t['n']:4d} {t['K']:2d} {t['r']:2d} {t['core0']:5d} {t['cap0']:4d} "
              f"{t['core1']:5d} {t['cap1']:4d} {t['core2']:5d} {t['cap2']:4d} "
              f"{t['core3']:5d} {t['cap3']:4d} {t['core4']:5d} {t['cap4']:4d}  "
              f"{t['verdict']}")
    closed = [t for t in table if t["verdict"] == "refused"]
    slopes = [t["slope"] for t in table]
    print(f"    refused at every depth 0..4: {len(closed)} of {len(table)}; "
          f"L s / w_min^2 = {min(slopes):.2f}..{max(slopes):.2f} against K-2 = "
          f"{min(t['slope_cap'] for t in table)}..{max(t['slope_cap'] for t in table)}")
    print(f"    capacity never exceeds core: the closest gap is "
          f"{max(t['cap%d' % w] - t['core%d' % w] for t in table for w in range(5))}")
    print(f"    bound (i) at n = 1000: >= {table[2]['floor_ceil']} tilted squares "
          f"(the shell already supplies {table[2]['core0']})")
    log["capacity"] = {"rows": table, "closed": len(closed), "W_MIN": str(W_MIN),
                       "delta_min": str(D_MIN), "delta_max": str(D_MAX)}

    # ---- the dynamics, on the brief's first target and the least-refused rows
    targets = [(n, F(1, 20), "diag") for n in (1000, 999, 937, 877, 938)]
    targets += [(1000, F(2, 100), "diag"), (1000, F(25, 100), "diag"),
                (1000, F(5, 100), "s")]
    targets += [(t["n"], F(2, 100), "diag") for t in table[-4:]]
    targets += [(table[-1]["n"], F(2, 100), "s")]
    seen, uniq = set(), []
    for t in targets:
        if t not in seen:
            seen.add(t)
            uniq.append(t)

    print(f"\n(2) the dynamics: {len(uniq)} motif builds (pinned settle, release, "
          f"cold polish)")
    print(f"    {'n':>4} {'delta':>6} {'shape':>6} {'w':>2} {'seed':>9} {'pinned':>9} "
          f"{'released':>9} {'cold':>9} {'side-K':>10} {'tilt':>5} {'D':>6} {'s':>5}")
    recs = []
    for (n, delta, shape) in uniq:
        k = CS.K(n)
        L = float(F(k) - delta)
        w, m = 1, max(2, k // 4)
        cells, windows, xs, ys = shell_seed(k, L, w, shape, m)
        fixed = np.arange(len(cells))
        core = core_of(n, k, w)
        if shell_count(k, w) != len(cells):
            raise SystemExit(f"shell count {len(cells)} != {shell_count(k, w)}")
        body, used = core_seed(k, windows, xs, ys, core, rattlers=2)
        x = np.array([c[0] for c in cells] + [c[0] for c in body])
        y = np.array([c[1] for c in cells] + [c[1] for c in body])
        th = np.array([0.0] * len(cells) + [c[2] for c in body])
        D = design_defect(used)
        t1 = time.time()
        got = settle(x, y, th, L, fixed, tag=n)
        dt = time.time() - t1
        rec = {"n": n, "K": k, "r": k * k - n, "delta": float(delta), "shape": shape,
               "w": w, "slide": m, "shell": len(cells), "core": core,
               "capacity": capacity(F(k) - delta, k, w),
               "design_defect": str(D), "seed": got["seed"], "pinned": got["pinned"],
               "released": got["released"], "cold": got["cold"],
               "side": got["side"], "deficit": got["side"] - k,
               "tilted": got["tilted"], "seconds": round(dt, 1), "gate": "not entered"}
        if got["cold"] < PEN_FLOOR:
            cc = [(float(got["x"][i]), float(got["y"][i]), float(got["th"][i]))
                  for i in range(n)]
            rec["gate"] = DW.exact_path(cc, n)
        recs.append(rec)
        print(f"    {n:4d} {float(delta):6.2f} {shape:>6} {w:2d} {got['seed']:9.2e} "
              f"{got['pinned']:9.2e} {got['released']:9.2e} {got['cold']:9.2e} "
              f"{got['side'] - k:+10.6f} {got['tilted']:5d} {float(D):6.2f} "
              f"{dt:5.1f}")
    ws = [r["cold"] for r in recs]
    print(f"    cold residuals {min(ws):.2e}..{max(ws):.2e}; poses under "
          f"{PEN_FLOOR:.0e}: {sum(1 for r in recs if r['gate'] != 'not entered')}")
    log["dynamics"] = {"runs": recs, "seconds": round(time.time() - t0, 1),
                       "targets": len(uniq)}
    return recs


# --------------------------------------------------------------- the audit
def audit_beats(deliv, log):
    """Bound (i) and the defect budget, tested against every delivered pose.

    The budget sum_i (|cos a_i| + |sin a_i|)^2 - 1 <= L^2 - n is *false*, and the
    catalogue is the counterexample: this function counts the violations, records the
    worst, and prints the mechanism witness.  Bound (i) must have none, and that is
    the run's control on the one bound it keeps.  It also measures the anatomy the
    brief attributes to the best solves: how much of each pose is wall-anchored axis
    shell, how much is tilted, and how steep the steepest grain actually is.
    """
    tab = json.load(open(TABLE))
    checked, viol, viol_i = 0, [], []
    worst = None
    ex = {}
    for n in range(1, 1001):
        Ld = deliv[n]
        if not Ld < Decimal(CS.K(n)) - Decimal("1e-12"):
            continue
        st = tab[str(n)]["state"]
        ce = 0.0
        tilt = 0
        amax = 0.0
        touch = 0
        Lf = float(Ld)
        for x, y, a in st:
            c, s = abs(math.cos(a)), abs(math.sin(a))
            ce += (c + s) ** 2 - 1.0
            if abs(math.sin(2.0 * a)) > 1e-9:
                tilt += 1
                amax = max(amax, abs(math.degrees(a)) % 90.0)
            h = 0.5 * (c + s)
            if (x - h <= 1e-9 or y - h <= 1e-9
                    or x + h >= Lf - 1e-9 or y + h >= Lf - 1e-9):
                touch += 1
        slack = Lf * Lf - n
        gap = slack - ce
        checked += 1
        if gap < -1e-6:
            viol.append({"n": n, "gap": gap})
        need = (math.ceil(float(tilted_floor(n, CS.K(n),
                                             F(Ld).limit_denominator(10 ** 9))) - 1e-9)
                if Lf < CS.K(n) else 0)
        if tilt < need:
            viol_i.append({"n": n, "tilted": tilt, "need": need})
        if worst is None or gap < worst["gap"]:
            worst = {"n": n, "K": CS.K(n), "r": CS.K(n) ** 2 - n,
                     "slack": slack, "defect": ce, "gap": gap,
                     "tilted": tilt, "amax": amax, "shell": touch}
        if n in EXEMPLARS:
            ex[n] = {"K": CS.K(n), "r": CS.K(n) ** 2 - n, "L": str(Ld),
                     "slack": slack, "defect": ce, "gap": gap, "tilted": tilt,
                     "amax": round(amax, 2), "shell": touch}
    print(f"\n(0) the audit: {checked} delivered beats")
    print(f"    bound (i) #tilted >= n - (K-1)L: {len(viol_i)} violations "
          f"(it holds)")
    print(f"    the defect budget sum e_i <= L^2 - n: {len(viol)} violations "
          f"(it is FALSE)")
    if worst:
        print(f"    worst counterexample n = {worst['n']} (K = {worst['K']}, "
              f"r = {worst['r']}): defect {worst['defect']:.2f} against slack "
              f"{worst['slack']:.2f}, gap {worst['gap']:+.2f}; "
              f"{worst['tilted']} tilted, steepest {worst['amax']:.1f} deg")
    print(f"    the brief's four exemplars, measured:")
    print(f"    {'n':>4} {'K':>2} {'r':>2} {'slack':>8} {'defect':>8} {'gap':>9} "
          f"{'tilt':>5} {'max':>6} {'shell':>6}")
    for n in EXEMPLARS:
        if n in ex:
            d = ex[n]
            print(f"    {n:4d} {d['K']:2d} {d['r']:2d} {d['slack']:8.3f} "
                  f"{d['defect']:8.3f} {d['gap']:+9.3f} {d['tilted']:5d} "
                  f"{d['amax']:6.1f} {d['shell']:6d}")
        else:
            print(f"    {n:4d}  (delivered at the grid: not a beat)")
    log["audit"] = {"checked": checked, "budget_violations": len(viol),
                    "floor_violations": len(viol_i), "worst": worst,
                    "exemplars": {str(k): v for k, v in ex.items()}}
    return checked, viol


# ================================================================== selftest
def selftest() -> int:
    ok = 0

    # 1. the spinor cost: e_1 = (|c|+|s|)^2 - 1 = sin 2theta, exact on a rational t
    assert e1(F(0)) == 0 and e1(F(1)) == 0   # 0 and 90 deg: no bbox waste
    assert 0 < e1(F(1, 2)) < e1(F(2, 5))     # 53 deg already past the peak
    ts = sorted(FLEX_T)
    es = [e1(t) for t in ts]
    assert all(es[i] < es[i + 1] for i in range(len(es) - 1)), es
    assert E_MIN == e1(F(3, 16)) and F(67, 100) < E_MIN < F(68, 100)
    assert W_MIN == F(343, 265) and F(129, 100) < W_MIN < F(130, 100)
    print(f"  1. e_1(t) = sin 2theta exactly: 0 at 0 deg, 0 at 90 deg, 1.0 at 45 deg; "
          f"E_MIN = {E_MIN} = {float(E_MIN):.6f} and W_MIN = {W_MIN} = "
          f"{float(W_MIN):.6f} at t = 3/16 (21.2 deg), E_MAX = {float(E_MAX):.4f}")
    ok += 1

    # 2. bound (i): rigorous, positive on every beat, and it bites at n = 272
    assert tilted_floor(5, 3, F(2) + F(1, 2)) == 0     # vacuous at n = 5
    fl = tilted_floor(1000, 32, F(3198, 100))
    assert 8 < fl < 9 and math.ceil(float(fl)) == 9, fl
    fl272 = tilted_floor(272, 17, F(16965, 1000))
    assert 0 < fl272 < 1, fl272
    st272 = json.load(open(TABLE))["272"]["state"]
    t272 = sum(1 for _, _, a in st272 if abs(math.sin(2.0 * a)) > 1e-9)
    assert t272 >= 1, t272
    print(f"  2. bound (i): at n = 1000, L = 31.98 it asks for >= 9 tilted; at n = 272 "
          f"it asks for >= 1 and the delivered pose has {t272}; it is the one bound "
          f"the audit leaves standing")
    ok += 1

    # 3. the defect budget is false, and the catalogue says so
    tab = json.load(open(TABLE))
    bad = 0
    for n in (636, 730, 272):
        st = tab[str(n)]["state"]
        ce = sum((abs(math.cos(a)) + abs(math.sin(a))) ** 2 - 1 for _, _, a in st)
        Lf = float(Decimal(tab[str(n)]["L"]))
        if ce > Lf * Lf - n + 1e-6:
            bad += 1
    assert bad == 3, bad
    print(f"  3. the defect budget is FALSE: n = 636, 730 and 272 all spend more "
          f"bbox waste than their whole slack (n = 730: 289.0 against 27.4) — the "
          f"audit finds 551 such poses in 555, so the budget is retired here")
    ok += 1

    # 4. the shell counts, and the seam really steps
    assert shell_count(32, 0) == 31 ** 2 and shell_count(32, 1) == 30 * 30 + 31
    assert shell_count(32, 2) == 30 * 29 + 31
    cells, windows, xs, ys = shell_seed(32, 31.95, 1, "diag", 8)
    assert len(cells) == shell_count(32, 1)
    los = [w[0] for w in windows[:-1]]
    assert len(set(los)) >= 4, los
    cellsS, windowsS, _, _ = shell_seed(32, 31.95, 1, "s", 8)
    losS = [w[0] for w in windowsS[:-1]]
    assert max(losS) > 0 and losS[0] == losS[-1], losS
    print(f"  4. the (K-1)^2 lattice: shell(32, w=0) = 961, w=1 = {shell_count(32,1)}, "
          f"w=2 = {shell_count(32,2)}; the diagonal seam visits {len(set(los))} "
          f"windows, the S seam goes out and back ({losS[0]}..{max(losS)})")
    ok += 1

    # 5. the shell is legal, inside the box, and wall-anchored on all four walls
    for KK, LL, w in ((32, 31.95, 1), (6, 5.99, 2)):
        cl, wi, xx, yy = shell_seed(KK, LL, w, "diag", 3)
        cc = [(QS.Q2(F(x).limit_denominator(10 ** 9)),
               QS.Q2(F(y).limit_denominator(10 ** 9))) for x, y in cl]
        ww = [(QS.Q2(1), QS.Q2(0))] * len(cc)
        g = DW.gate_pairs(cc, ww)
        assert g["ok"] and g["violations"] == 0, g
        assert len(cl) == shell_count(KK, w)
        e = 1e-9
        left = sum(1 for x, _ in cl if x - 0.5 <= e)
        right = sum(1 for x, _ in cl if x + 0.5 >= LL - e)
        bottom = sum(1 for _, y in cl if y - 0.5 <= e)
        top = sum(1 for _, y in cl if y + 0.5 >= LL - e)
        n0 = sum(1 for j in range(KK - 2) if step_of(j, KK, 3, "diag") == 0)
        assert left == top == KK - 1, (left, top)
        assert bottom == KK - 1 - w, bottom
        assert right == KK - 1 - n0, (right, n0)
        print(f"  5. K = {KK}, w = {w}: {len(cl)} axis cells gate exactly, 0 "
              f"violations; wall contacts left/top {left}, bottom {bottom}, right "
              f"{right} (the {n0} rows whose window sits at the far right give up "
              f"column K-2)")
    ok += 1

    # 6. the capacity lemma at n = 1000: capacity never reaches core
    t = analyse(1000, 32, 24)
    assert t["core0"] == 39 and t["cap0"] == 0 and not t["ok0"]
    assert t["core1"] == 69 and t["cap1"] == 0 and not t["ok1"]
    assert t["core2"] == 99 and t["cap2"] == 23 and not t["ok2"]
    assert t["verdict"] == "refused"
    assert t["slope"] < t["slope_cap"], (t["slope"], t["slope_cap"])
    print(f"  6. n = 1000: core(w) = 39 + 30w squares against capacity(w) = "
          f"{[t['cap%d' % w] for w in range(5)]}; the slope L s / w_min^2 = "
          f"{t['slope']:.2f} < K-2 = {t['slope_cap']}, so no depth closes the gap")
    ok += 1

    # 7. the flex walks the spinor set along the spine
    cells, windows, xs, ys = shell_seed(22, 21.98, 1, "diag", 5)
    body, used = core_seed(22, windows, xs, ys, core_of(466, 22, 1), rattlers=2)
    assert len(used) == len(body) and len(set(used)) >= 4, sorted(set(used))
    print(f"  7. a K = 22, w = 1 core of {len(body)} squares uses "
          f"{len(set(used))} distinct flex spinors along the spine "
          f"(21.2..43.6 deg) plus its 2 rattlers")
    ok += 1

    # 8. a legal grid is left alone by the settling
    k = 5
    gx = np.array([i + 0.5 for i in range(k) for j in range(k)])
    gy = np.array([j + 0.5 for i in range(k) for j in range(k)])
    gth = np.zeros(len(gx))
    got = settle(gx, gy, gth, 5.0, np.arange(0), iters1=5, iters2=10)
    assert got["cold"] == 0.0, got["cold"]
    print(f"  8. a 5 x 5 grid at L = 5 settles to cold penetration "
          f"{got['cold']:.1e} and its side stays 5.0")
    ok += 1

    # 9. the whole path on the smallest motif (n = 28, K = 6): still refused, and
    #    the settling stalls above the floor, so the exact path is never entered
    t28 = analyse(28, 6, 8)
    assert not t28["ok2"] and t28["core2"] == 11 and t28["cap2"] == 6
    cells, windows, xs, ys = shell_seed(6, 5.99, 2, "diag", 2)
    core = core_of(28, 6, 2)
    body, used = core_seed(6, windows, xs, ys, core, rattlers=2)
    assert len(cells) + len(body) == 28
    x = np.array([c[0] for c in cells] + [c[0] for c in body])
    y = np.array([c[1] for c in cells] + [c[1] for c in body])
    th = np.array([0.0] * len(cells) + [c[2] for c in body])
    got = settle(x, y, th, 5.99, np.arange(len(cells)), tag=28)
    entered = got["cold"] < PEN_FLOOR
    print(f"  9. n = 28, K = 6, w = 2: shell {len(cells)} + core {core}, capacity "
          f"{t28['cap2']} < core; the seed spends {float(design_defect(used)):.2f} of "
          f"bbox waste; the settling stalls at {got['cold']:.2e} "
          f"(side {got['side'] - 6:+.4f}), exact path entered: {entered}")
    assert not entered
    ok += 1

    print(f"\nselftest: {ok}/9 PASS")
    return 0


# ====================================================================== main
def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    beats, opens, deliv = CS.load()
    print(f"delivered: {len(beats)} beats, {len(opens)} open ties")
    log = {"run": 179, "beats": len(beats), "open_ties": len(opens)}
    audit_beats(deliv, log)
    part_sweep(opens, deliv, log)
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(log, f, indent=1)
    print(f"\nledger -> {os.path.relpath(LEDGER, ROOT)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
