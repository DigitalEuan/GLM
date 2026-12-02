#!/usr/bin/env python3
r"""jam_escape_gate.py — the Item 4 near-miss stop-gate (bounded, 90 s).

Question: can the jammed n = 127 near-miss (181 overlapping pairs) leave its
local contact graph under a SMALL batch of collective moves, and then legalize
inside the delivered box?

Moves (10 deterministic trials, fixed seed):
  * cluster rotation  — rigidly rotate the cells incident to the deepest pairs
    about their centroid by +/-0.02, 0.05, 0.10 rad;
  * cluster translation — shift that cluster by (0.005, 0.005);
  * selective angular relief — add +/-0.03 rad to the upper member of each of
    the ten deepest pairs (the pair's relative angle opens by 0.06).

After each move: the no-growth anchor SLP at the DELIVERED side (not at the
pose's own extent), then the exact rational snap, the exact gate and the C1
side test.  A trial counts only if the snapped pose is exactly legal and its
exact extent is below the delivered side minus 1e-9.

This is a STOP-GATE, not a new search instrument: it is capped at 90 s, makes
no files, and prints REFUSED when no trial passes (the documented negative).

    python3 scripts/jam_escape_gate.py
"""
from __future__ import annotations

import json
import math
import os
import sys
import time

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import regularize as R      # noqa: E402

ROOT = os.path.dirname(HERE)
POSE = os.path.join(ROOT, "workspace/push/solver_state_163b_127.json")
N = 127
TARGET = 11.8007937288      # delivered side, the side a beat must go below
BUDGET = 90.0
ITERS = 25
SEED = 173


def load():
    z = json.load(open(POSE))[str(N)]["z"]
    cells = [(z[3 * k], z[3 * k + 1], z[3 * k + 2]) for k in range(N)]
    base, words = R.snap(cells)
    return R.rebase(base, words), words


def arrays(cells, words):
    x = np.array([float(c[0]) for c in cells])
    y = np.array([float(c[1]) for c in cells])
    th = np.array([math.atan2(float(s), float(c)) for c, s in words])
    return x, y, th


def rotate(x, y, th, mask, ang):
    """Rigid rotation of `mask` about its centroid; angles gain `ang`."""
    x, y, th = x.copy(), y.copy(), th.copy()
    cx, cy = x[mask].mean(), y[mask].mean()
    ca, sa = math.cos(ang), math.sin(ang)
    dx, dy = x[mask] - cx, y[mask] - cy
    x[mask] = cx + ca * dx - sa * dy
    y[mask] = cy + sa * dx + ca * dy
    th[mask] = th[mask] + ang
    return x, y, th


def main():
    t0 = time.time()
    cells, words = load()
    x, y, th = arrays(cells, words)
    P = R._pairs(x, y, th)
    order = np.argsort(P["g"])
    top10 = order[:10]
    top20 = order[:20]
    mask10 = np.zeros(N, bool)
    mask10[P["i"][top10]] = True
    mask10[P["j"][top10]] = True
    mask20 = np.zeros(N, bool)
    mask20[P["i"][top20]] = True
    mask20[P["j"][top20]] = True

    trials = []
    for ang in (0.02, 0.05, 0.10):
        trials.append((f"cluster10 rot +{ang}", "rot", mask10, ang))
        trials.append((f"cluster10 rot -{ang}", "rot", mask10, -ang))
    trials.append(("cluster20 rot +0.05", "rot", mask20, 0.05))
    trials.append(("cluster20 rot -0.05", "rot", mask20, -0.05))
    trials.append(("cluster10 shift +0.005,+0.005", "shift", mask10, (0.005, 0.005)))
    trials.append(("cluster20 shift -0.005,+0.005", "shift", mask20, (-0.005, 0.005)))
    trials.append(("relief top10 +0.03", "relief", top10, 0.03))
    trials.append(("relief top10 -0.03", "relief", top10, -0.03))

    print(f"n = {N}  target {TARGET:.9f}  pairs {int((P['g'] < 0).sum())}  "
          f"top gaps {P['g'][top10].min():.3e}..{P['g'][top10].max():.3e}")
    best = None
    for name, kind, arg, val in trials:
        if time.time() - t0 > BUDGET - 5.0:
            print(f"  [budget] stopped before {name}")
            break
        if kind == "rot":
            xn, yn, tn = rotate(x, y, th, arg, val)
        elif kind == "shift":
            xn, yn, tn = x.copy(), y.copy(), th.copy()
            xn[arg] += val[0]
            yn[arg] += val[1]
        else:  # relief: open every deep pair by rotating its upper member
            xn, yn, tn = x.copy(), y.copy(), th.copy()
            for p in arg:
                j = P["j"][p]
                tn[j] += val
        ta = time.time()
        xa, ya, ta2, La, v, hist = R.trust_region(xn, yn, tn, TARGET,
                                                  iters=ITERS, grow=False)
        dt = time.time() - ta
        rec = {"trial": name, "slp_v": float(v), "iters": len(hist) - 1,
               "sec": round(dt, 2), "gate": False, "L": None}
        if v <= 1e-9:
            cc, ww = R.snap([(xa[k], ya[k], ta2[k]) for k in range(N)])
            cc = R.rebase(cc, ww)
            g = R.gate(cc, ww)
            L = float(R.extent(cc, ww))
            rec.update(gate=bool(g["ok"]), L=L,
                       pen=float(g.get("worst_pen", 0.0)),
                       gain=(TARGET - L) if g["ok"] else None)
            if g["ok"] and L < TARGET - 1e-9:
                rec["candidate"] = cc, ww
                if best is None or L < best["L"]:
                    best = rec
        print(f"  {name:32s} v={rec['slp_v']:.3e} it={rec['iters']:2d} "
              f"{dt:5.1f}s gate={rec['gate']} L={rec['L']}")
    print(f"elapsed {time.time() - t0:.1f}s / {BUDGET:.0f}s")
    if best is None:
        print("STOP-GATE: REFUSED — no trial legalized inside the delivered box")
        print("VERDICT: Item 4 near-miss repair channel is a documented negative.")
        return 0
    L = best["L"]
    print(f"STOP-GATE: CANDIDATE at L = {L:.12f}  gain {TARGET - L:.3e}")
    print("C1 exact gate:", best["gate"], " C2 margin:", TARGET - L > 1e-9)
    print("promotion requires C1-C4; this script only reports the gate")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
