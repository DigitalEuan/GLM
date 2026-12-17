#!/usr/bin/env python3
r"""shear_seam.py — D2: coupled (x, y, theta) physical relaxation of the
n = 111/112 defect, with a sliding-plate (tectonic) seed and a shrinking box.

WHY THIS EXISTS.  Run 170's two probes froze every angle: the insert relaxation
kept 8.35e-2 and the staircase kept 2.17e-3 at L = 10.99.  A packing that must
compress a full axis row has to let the cells *rotate* out of the collision, so
this instrument gives every square three degrees of freedom and a rigid-body
response:

    penetration p_ij  =  min over the four SAT axes of (ext_i + ext_j - |proj|)
    impulse            along the minimum-penetration axis, split between i and j
    torque             from the impulse acting at the contact midpoint
    box                 each square's rotated bbox clamped inside [0, L]^2

The box shrinks in steps (the "plates slide inward"); the run records the
smallest L whose state relaxes to zero penetration and the residual at the first
L that does not.  That residual is the physical clearance gap of the seed.

SEEDS
  tectonic   two 5x10 axis plates (50 + 50) and 11 diamonds at the rational
             spinor t = 1/2, (c, s) = (3/5, 4/5), laid along the diagonal seam;
             the plates start offset and the box is 11.6 wide, then compressed.
  staircase  the exact 11x11-minus-10-cell staircase (111 axis cells) at 11.0;
             the compression asks the full axis rows to break.
  insert     the delivered n = 110 beat (10.996783398) plus one square dropped
             into its best void (the angle scan's 2-degree slot, half-side
             0.327); the state starts with a 0.173 overlap.

This is a DISCOVERY instrument: floats propose, the exact gate decides.  It
writes no table, no submission and no certificate.  A converged state is
rendered at 10 dp and sent to `true_geom` by the caller.

USAGE
  python3 scripts/shear_seam.py insert --iters 2500
  python3 scripts/shear_seam.py tectonic --iters 2500 --shrink 0.002
  python3 scripts/shear_seam.py staircase --iters 2500
  python3 scripts/shear_seam.py --scan workspace/push/shear_probe_poses/staircase_10997.json

The `--scan` mode renders a pose dump at 10 dp (12 dp for the angle) and checks
every pair against all four separating axes in exact Fraction arithmetic, i.e.
the same scan that produced the minimum gaps in doc 123.  It prints the
full-pair minimum and its pair, then the gate's first refusal (H.verify stops at
the first negative pair, so it is not the minimum).
"""
from __future__ import annotations

import json
import math
import os
import sys
import time

import numpy as np

TAB = "workspace/submission/table.json"
T_SPIN = 3.0 / 5.0, 4.0 / 5.0          # t = 1/2 rational spinor


def pair_data(n):
    i, j = np.triu_indices(n, 1)
    return i, j


def half_bbox(th):
    c, s = np.abs(np.cos(th)), np.abs(np.sin(th))
    return (c + s) * 0.5


def clamp_box(xy, th, side):
    h = half_bbox(th)[:, None]
    xy[:, 0] = np.clip(xy[:, 0], h[:, 0], side - h[:, 0])
    xy[:, 1] = np.clip(xy[:, 1], h[:, 0], side - h[:, 0])
    return xy


def penetrations(xy, th, i, j):
    """Minimum-penetration axis for every pair.  -> (pen, ux, uy, gap_sign)."""
    c, s = np.cos(th), np.sin(th)
    d = xy[j] - xy[i]
    axes = ((c[i], s[i]), (-s[i], c[i]), (c[j], s[j]), (-s[j], c[j]))
    pen, ux, uy = None, None, None
    for ax, ay in axes:
        ei = (np.abs(ax * c[i] + ay * s[i]) + np.abs(ax * -s[i] + ay * c[i])) * 0.5
        ej = (np.abs(ax * c[j] + ay * s[j]) + np.abs(ax * -s[j] + ay * c[j])) * 0.5
        ov = ei + ej - np.abs(d[:, 0] * ax + d[:, 1] * ay)
        if pen is None:
            pen, ux, uy = ov.copy(), ax.copy(), ay.copy()
        else:
            take = ov < pen
            pen[take] = ov[take]
            ux = np.where(take, ax, ux)
            uy = np.where(take, ay, uy)
    return pen, ux, uy, d


def relax(xy, th, side, iters=2500, dt=0.05, damp=0.90, impulse=0.55,
          friction=0.25, seed=0, report=False):
    """Rigid-body relaxation of n squares inside [0, side]^2."""
    rng = np.random.default_rng(seed)
    n = len(xy)
    i, j = pair_data(n)
    v = np.zeros_like(xy)
    w = np.zeros(n)
    clamp_box(xy, th, side)
    pen_max = 0.0
    for it in range(iters):
        pen, ux, uy, d = penetrations(xy, th, i, j)
        active = pen > 0.0
        worst = float(pen.max()) if active.any() else 0.0
        pen_max = worst
        if worst < 1e-12:
            break
        # impulse magnitude on the active pairs
        p = np.where(active, pen, 0.0)
        sgn = np.sign(d[:, 0] * ux + d[:, 1] * uy)
        sgn[sgn == 0] = 1.0
        f = np.stack([p * sgn * ux, p * sgn * uy], 1) * impulse
        # count overlaps per square so a crowded cell does not explode
        cnt = np.ones(n)
        np.add.at(cnt, i, active)
        np.add.at(cnt, j, active)
        f /= np.maximum(cnt[i], cnt[j])[:, None]
        np.add.at(v, i, -f)
        np.add.at(v, j, +f)
        # torque about the contact midpoint
        contact = 0.5 * (xy[i] + xy[j])
        ri = contact - xy[i]
        rj = contact - xy[j]
        ti = ri[:, 0] * f[:, 1] - ri[:, 1] * f[:, 0]
        tj = rj[:, 0] * f[:, 1] - rj[:, 1] * f[:, 0]
        ii = np.ones(n)
        np.add.at(w, i, -ti * 6.0)
        np.add.at(w, j, +tj * 6.0)
        # integrate with damping and a little friction
        xy += v * dt
        th += w * dt
        v *= damp
        w *= damp * (1.0 - friction)
        xy += rng.normal(0.0, 1e-5, xy.shape)
        clamp_box(xy, th, side)
        if report and it % 500 == 0:
            print(f"    it {it:5d}  pen {worst:.3e}  |v| {np.abs(v).max():.2e}  "
                  f"|w| {np.abs(w).max():.2e}", flush=True)
    h = half_bbox(th)
    inside = ((xy[:, 0] >= h - 1e-9) & (xy[:, 0] <= side - h + 1e-9) &
              (xy[:, 1] >= h - 1e-9) & (xy[:, 1] <= side - h + 1e-9))
    return xy, th, pen_max, bool(inside.all())


def _pen_with(x, y, th, k, cx, cy, cth):
    """Penetrations of a candidate square k against every other square.

    cx, cy, cth are arrays over candidates (C,); the other squares are the
    current state.  -> (C, n-1) penetration, positive means overlap.
    """
    m = np.ones(len(x), bool)
    m[k] = False
    ox, oy, oth = x[m], y[m], th[m]
    cj, sj = np.cos(oth), np.sin(oth)
    ck, sk = np.cos(cth), np.sin(cth)
    dx = cx[:, None] - ox[None, :]
    dy = cy[:, None] - oy[None, :]
    axes = ((ck[:, None], sk[:, None]), (-sk[:, None], ck[:, None]),
            (cj[None, :], sj[None, :]), (-sj[None, :], cj[None, :]))
    pen = None
    for ax, ay in axes:
        ei = (np.abs(ax * ck[:, None] + ay * sk[:, None]) +
              np.abs(ax * -sk[:, None] + ay * ck[:, None])) * 0.5
        ej = (np.abs(ax * cj[None, :] + ay * sj[None, :]) +
              np.abs(ax * -sj[None, :] + ay * cj[None, :])) * 0.5
        ov = ei + ej - np.abs(dx * ax + dy * ay)
        pen = ov.copy() if pen is None else np.minimum(pen, ov)
    return pen


def relax_max(xy, th, side, sweeps=400, seed=0, report=False):
    """Coupled (x, y, theta) descent on the *global* worst penetration.

    Translation pass: every overlapping pair is pushed apart by half its
    minimum penetration (a projection, not an impulse).  Angle pass: a square's
    rotation is accepted only if the global maximum penetration strictly falls,
    so the worst overlap is monotone; a stalled step re-heats and the step size
    decays.  This is the stable version of the physical relaxation: the plates
    slide (translations) and the cells torque (rotations), but no move is kept
    that makes the packing worse in the L-infinity sense.
    """
    rng = np.random.default_rng(seed)
    n = len(xy)
    i, j = pair_data(n)
    delta = 0.03
    stall = 0
    for sw in range(sweeps):
        clamp_box(xy, th, side)          # the box moved: project first
        # translation projection
        pen, ux, uy, d = penetrations(xy, th, i, j)
        p = np.maximum(pen, 0.0)
        cur = float(p.max())
        if cur > 1e-14:
            sgn = np.sign(d[:, 0] * ux + d[:, 1] * uy)
            sgn[sgn == 0] = 1.0
            push = np.stack([p * sgn * ux, p * sgn * uy], 1) * 0.40
            np.add.at(xy, i, -push * 0.5)
            np.add.at(xy, j, +push * 0.5)
            clamp_box(xy, th, side)
            cur = max_pen(xy, th)
        # angle pass: only the pairs involving k change, so keep the global
        # max of the rest and re-score ~n pairs per candidate, not all n(n-1)/2
        pen2, _, _, _ = penetrations(xy, th, i, j)
        pm = np.maximum(pen2, 0.0)
        other = np.zeros(n)
        for k in range(n):
            m = (i != k) & (j != k)
            other[k] = pm[m].max() if m.any() else 0.0
        moved = 0
        for k in rng.permutation(n):
            base = th[k]
            for cand in (base + delta, base - delta):
                th[k] = cand
                clamp_box(xy, th, side)
                pk = _pen_with(xy[:, 0], xy[:, 1], th, k,
                               xy[k, 0:k + 1], xy[k, 1:k + 2], th[k:k + 1])
                new = max(other[k], float(np.maximum(pk, 0.0).max()))
                if new < cur - 1e-13:
                    cur = new
                    moved += 1
                    break
                th[k] = base
        if moved == 0:
            stall += 1
            delta *= 0.7
            if stall >= 4:
                delta = max(delta, 0.02)
                stall = 0
        else:
            stall = 0
        if report and sw % 50 == 0:
            print(f"    sweep {sw:4d}  max pen {cur:.3e}  delta {delta:.2e}  "
                  f"torques {moved}", flush=True)
        if cur < 1e-9:
            break
    return xy, th, max_pen(xy, th), True


def relax_pbd(xy, th, side, sweeps=1200, seed=0, report=False):
    """Position-based coupled (x, y, theta) relaxation, annealed.

    Each square is visited in random order; six candidate moves (+-x, +-y,
    +-theta) are scored by the summed squared penetration of that square
    against all others plus a box penalty, and the best improving move is
    taken.  The step halves when a square is stuck and re-heats on a stall.
    """
    rng = np.random.default_rng(seed)
    n = len(xy)
    delta = 0.02
    stall = 0
    for sw in range(sweeps):
        order = rng.permutation(n)
        improved = 0
        for k in order:
            cand = np.array([
                [xy[k, 0] + delta, xy[k, 1], th[k]],
                [xy[k, 0] - delta, xy[k, 1], th[k]],
                [xy[k, 0], xy[k, 1] + delta, th[k]],
                [xy[k, 0], xy[k, 1] - delta, th[k]],
                [xy[k, 0], xy[k, 1], th[k] + delta],
                [xy[k, 0], xy[k, 1], th[k] - delta],
            ])
            pen = _pen_with(xy[:, 0], xy[:, 1], th, k,
                            cand[:, 0], cand[:, 1], cand[:, 2])
            e = np.sum(np.maximum(pen, 0.0) ** 2, axis=1)
            # box penalty: rotated bbox must stay inside [0, side]^2
            for q in range(len(cand)):
                c, s = math.cos(cand[q, 2]), math.sin(cand[q, 2])
                h = (abs(c) + abs(s)) * 0.5
                bx = max(0.0, h - cand[q, 0], cand[q, 0] - (side - h))
                by = max(0.0, h - cand[q, 1], cand[q, 1] - (side - h))
                e[q] += 10.0 * (bx * bx + by * by)
            # current energy (with a zero move)
            pen0 = _pen_with(xy[:, 0], xy[:, 1], th, k,
                             xy[k, 0:k + 1], xy[k, 1:k + 2], th[k:k + 1])
            e0 = float(np.sum(np.maximum(pen0, 0.0) ** 2))
            c, s = math.cos(th[k]), math.sin(th[k])
            h = (abs(c) + abs(s)) * 0.5
            bx = max(0.0, h - xy[k, 0], xy[k, 0] - (side - h))
            by = max(0.0, h - xy[k, 1], xy[k, 1] - (side - h))
            e0 += 10.0 * (bx * bx + by * by)
            q = int(np.argmin(e))
            if e[q] < e0 - 1e-14:
                xy[k, 0], xy[k, 1], th[k] = cand[q]
                improved += 1
        if improved == 0:
            stall += 1
            delta *= 0.6
            if stall >= 6:
                delta = max(delta, 0.01)      # re-heat once
                stall = 0
        else:
            stall = 0
        if report and sw % 200 == 0:
            mx = max_pen(xy, th)
            print(f"    sweep {sw:4d}  max pen {mx:.3e}  delta {delta:.2e}  "
                  f"moves {improved}", flush=True)
        if delta < 1e-5 and sw > 100:
            break
    return xy, th, max_pen(xy, th), True


def max_pen(xy, th):
    n = len(xy)
    i, j = pair_data(n)
    pen, _, _, _ = penetrations(xy, th, i, j)
    return float(np.maximum(pen, 0.0).max())


def staircase_seed(n_side=11, removed=None):
    if removed is None:
        removed = {(a, b) for a in range(1, n_side + 1) for b in range(1, n_side + 1)
                   if a + b >= 2 * n_side - 3}
    cells = [(a, b) for a in range(1, n_side + 1) for b in range(1, n_side + 1)
             if (a, b) not in removed]
    xy = np.array([[a - 0.5, b - 0.5] for a, b in cells], float)
    return xy, np.zeros(len(cells))


def plate_seed(extra=0):
    """Two 5x10 axis plates + (11 + extra) diamonds along the seam.

    extra = 0 gives n = 111 (the 10-cell defect); extra = 1 gives n = 112 (the
    9-cell defect).  The extra diamond is appended at the top of the seam.
    """
    xs, ys = [], []
    for a in range(5):
        for b in range(10):
            xs.append(a + 0.5); ys.append(b + 0.5)
    for a in range(5):
        for b in range(10):
            xs.append(5.9 + a + 0.5); ys.append(0.9 + b + 0.5)
    xy = np.array(list(zip(xs, ys)), float)
    th = np.zeros(len(xy))
    c, s = T_SPIN
    ang = math.atan2(s, c)
    # 11 diamonds along the seam, evenly spaced from the bottom to the top
    for k in range(11 + extra):
        t = k / 10.0
        xy = np.vstack([xy, [5.55, 0.9 + 9.2 * t]])
        th = np.append(th, ang)
    return xy, th


def insert_seed(n=110):
    tab = json.load(open(TAB))
    st = tab[str(n)]["state"]
    side = float(tab[str(n)]["L"])
    xy = np.array([[x, y] for x, y, _ in st] + [[1.364, 10.656]], float)
    th = np.array([a for _, _, a in st] + [math.radians(2.0)], float)
    return xy, th, side


def exact_scan(path: str) -> int:
    """Full-pair exact scan of a pose dump; the numbers in doc 123 come from here.

    The dump is rendered exactly as the gate renders it (10 dp centres, 12 dp
    angle, `cos_dec`/`sin_dec`), then every pair is tested on all four
    separating axes in `Fraction`.  The minimum over the pairs is the physical
    clearance gap reported in doc 123; `import_house163.verify` is also run for
    its first-refusal verdict, but its value is *not* the minimum.
    """
    from decimal import Decimal as D
    from fractions import Fraction as F

    sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
    import import_house163 as H

    p = json.load(open(path))
    cells = [(f"{x:.10f}", f"{y:.10f}", f"{t:.12f}")
             for (x, y), t in zip(p["xy"], p["th"])]
    pose = [(F(a), F(b), H.cos_dec(D(c)), H.sin_dec(D(c)))
            for a, b, c in cells]
    n = len(pose)
    if n == 0:
        print(f"scan {path}: empty pose")
        return 2

    mn = None
    at = None
    for i in range(n):
        xi, yi, ci, si = pose[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj = pose[j]
            dx, dy = xi - xj, yi - yj
            best = None
            for ux, uy in ((ci, si), (-si, ci), (cj, sj), (-sj, cj)):
                gap = abs(dx * ux + dy * uy) - (
                    abs(ux * ci + uy * si) + abs(ux * -si + uy * ci)
                    + abs(ux * cj + uy * sj) + abs(ux * -sj + uy * cj)) / 2
                if best is None or gap > best:
                    best = gap
            if mn is None or best < mn:
                mn, at = best, (i, j)

    ok, first, ext, first_at = H.verify(pose)
    print(f"scan {path}")
    print(f"  n {n}  side {p['side']:.9f}")
    print(f"  full-pair exact min gap {float(mn):+.6e} at pair {at}")
    if ok:
        print(f"  gate passes; min slack {float(first):+.6e}")
    else:
        print(f"  gate refuses; first refused pair {first_at} "
              f"at {float(first):+.6e}")
        if ext is not None:
            print(f"  rendered extent {float(ext):.9f}")
    return 0 if ok else 1


def main() -> int:
    if "--scan" in sys.argv:
        k = sys.argv.index("--scan")
        path = sys.argv[k + 1] if k + 1 < len(sys.argv) else ""
        if not path:
            print("usage: shear_seam.py --scan <pose.json>")
            return 2
        return exact_scan(path)
    mode = sys.argv[1] if len(sys.argv) > 1 else "insert"
    iters = 2500
    shrink = 0.002
    seed = 0
    if "--iters" in sys.argv:
        iters = int(sys.argv[sys.argv.index("--iters") + 1])
    if "--shrink" in sys.argv:
        shrink = float(sys.argv[sys.argv.index("--shrink") + 1])
    if "--seed" in sys.argv:
        seed = int(sys.argv[sys.argv.index("--seed") + 1])

    t0 = time.time()
    side_override = None
    if "--side" in sys.argv:
        side_override = float(sys.argv[sys.argv.index("--side") + 1])
    extra = 0
    if "--extra" in sys.argv:
        extra = int(sys.argv[sys.argv.index("--extra") + 1])
    if mode == "tectonic":
        xy, th = plate_seed(extra)
        side = 11.6
        print(f"tectonic seed: {len(xy)} squares (2x 5x10 plates + "
              f"{11 + extra} diamonds, t = 1/2), start side {side}")
    elif mode == "staircase":
        xy, th = staircase_seed()
        side = 11.0
        print(f"staircase seed: {len(xy)} axis squares, start side {side}")
    else:
        xy, th, side = insert_seed(110)
        print(f"insert seed: {len(xy)} squares at side {side:.9f} "
              f"(n = 110 pose + one 2-degree square)")
    if side_override is not None:
        side = side_override
        print(f"side overridden to {side:.9f}")

    ladder = []
    best_side = None
    for step in range(26):
        xy, th, pen, inside = relax_max(xy, th, side,
                                       sweeps=max(120, iters // 3),
                                       seed=seed + step, report=(step == 0))
        ok = pen < 1e-6 and inside
        ladder.append({"side": round(side, 9), "pen": pen, "inside": inside,
                       "ok": bool(ok)})
        print(f"  side {side:.6f}: pen {pen:.3e}  inside {inside}  "
              f"{'CONVERGED' if ok else 'residual'}", flush=True)
        if not ok:
            break
        best_side = side
        side = round(side - shrink, 9)
    gap = None if best_side is None else best_side - 11.0
    if best_side is None:
        print(f"\nno converged side; seed side {ladder[0]['side']:.9f}: residual "
              f"{ladder[0]['pen']:.3e}")
    else:
        print(f"\nsmallest converged side {best_side:.9f}  (gap vs 11: {gap:+.3e})")
        if ladder and not ladder[-1]["ok"]:
            print(f"first refused side {ladder[-1]['side']:.9f}: residual "
                  f"{ladder[-1]['pen']:.3e}")
    out = {"mode": mode, "iters": iters, "shrink": shrink, "seed": seed,
           "best_side": best_side, "gap_vs_11": gap, "ladder": ladder,
           "seconds": round(time.time() - t0, 1)}
    json.dump(out, open(f"/tmp/shear_{mode}_{seed}.json", "w"), indent=1)
    json.dump({"mode": mode, "side": side, "xy": xy.tolist(),
               "th": th.tolist()},
              open(f"/tmp/shear_pose_{mode}.json", "w"), indent=1)
    print(f"seconds {out['seconds']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
