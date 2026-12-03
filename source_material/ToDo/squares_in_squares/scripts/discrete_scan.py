#!/usr/bin/env python3
r"""discrete_scan.py — rational-spinor template scan on the open grid ties.

Target: the highest-leverage open ties in r = 5..12 (n = 111, 112, 134, 135,
159, 160; r = K^2 - n = 10, 9, 10, 9, 10, 9).  Every one sits at the grid side
K; a beat is any exactly legal pose with L < K - 1e-8.

Templates (all angles are rational spinors theta = 2 atan(t), t = p/q):
  T1 axis      — the delivered state itself, all cells free (the baseline);
  T2 strip     — a contiguous w-column band rotated rigidly by theta;
  T3 two-zone  — a left block / right block split, the right block rotated by
                 theta about its own centroid (a two-domain seam);
  T4 diagonal  — a diagonal band |x-y| <= w/2 rotated by theta.

For each template and parameter tuple the centres are translated by the fast
fixed-angle LP `declp.solve` at L = K - 1e-6 (HiGHS, 1e-10 feasibility).  An LP
feasible point is a candidate only after `declp.gate` (12-dp state, exact SAT,
canonical side) says `ok` and L < K - 1e-8; the exact rational snap/gate is run
on every such candidate before it is reported.  Nothing here promotes.

    python3 scripts/discrete_scan.py --rows 111 112 134
    python3 scripts/discrete_scan.py --all
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import declp as D          # noqa: E402
import regularize as R     # noqa: E402

ROOT = os.path.dirname(HERE)
TABLE = os.path.join(ROOT, "workspace/submission/table.json")
ROWS = (111, 112, 134, 135, 159, 160)
#: rational spinors t = p/q  (theta = 2 atan(t))
SPINORS = ((1, 8), (1, 6), (1, 5), (1, 4), (1, 3), (3, 8), (1, 2))
FIT = 1e-8                  # LP is asked for K - FIT (a beat needs only 1e-8)
MARGIN = 1e-8               # a beat must be below K by at least this


def load(n):
    r = json.load(open(TABLE))[str(n)]
    st = r["state"]
    xy = np.array([[float(p[0]), float(p[1])] for p in st])
    th = np.array([float(p[2]) for p in st])
    return xy, th


def spinor(t):
    p, q = t
    c = (q * q - p * p) / (q * q + p * p)
    s = 2 * p * q / (q * q + p * p)
    return 2.0 * math.atan2(s, c)


def rigid(xy, th, mask, ang, shift=(0.0, 0.0)):
    xy, th = xy.copy(), th.copy()
    c = xy[mask].mean(axis=0)
    ca, sa = math.cos(ang), math.sin(ang)
    d = xy[mask] - c
    xy[mask, 0] = c[0] + ca * d[:, 0] - sa * d[:, 1] + shift[0]
    xy[mask, 1] = c[1] + sa * d[:, 0] + ca * d[:, 1] + shift[1]
    th[mask] += ang
    return xy, th


def templates(n, xy, th):
    """Yield (name, move) where move(xy, th) -> (xy, th) or None."""
    K = int(math.ceil(math.sqrt(n)))
    rank_x = np.argsort(xy[:, 0] + 1e-9 * xy[:, 1])
    rank_d = np.argsort(xy[:, 0] - xy[:, 1] + 1e-9 * xy[:, 1])
    yield "axis", None, ((0.0, 0.0),)
    for w in (1, 2, 3):
        mask = np.zeros(n, bool)
        mask[rank_x[-w:]] = True
        yield f"strip{w}", mask, ((0.0, 0.0), (0.0, 0.005), (0.005, 0.0))
        mask2 = np.zeros(n, bool)
        mask2[rank_d[-w:]] = True
        yield f"diag{w}", mask2, ((0.0, 0.0), (0.005, 0.0), (0.0, 0.005))
    for cut in (K // 3, K // 2, 2 * K // 3):
        order = np.argsort(xy[:, 0])
        mask = np.zeros(n, bool)
        mask[order[cut:]] = True
        yield f"zone{cut}", mask, ((0.0, 0.0), (0.01, 0.0), (0.0, 0.01))


def run(n, budget_trials=0, loose=0.01):
    xy, th = load(n)
    K = int(math.ceil(math.sqrt(n)))
    L0 = K - FIT
    if loose:
        # start from a uniformly loose copy of the delivered state: the LP's
        # translation space can close a gap, never a rigid contact graph
        s = (K + loose) / K
        c = 0.5 * (xy.min(axis=0) + xy.max(axis=0))
        xy = (xy - c) * s + c
    print(f"\nn={n} K={K} r={K*K-n} delivered L={K:.9f}")
    tries = 0
    hits = []
    for tname, mask, shifts in templates(n, xy, th):
        for t in ([None] if mask is None else SPINORS):
            for sh in ([None] if mask is None else shifts):
                if budget_trials and tries >= budget_trials:
                    break
                if t is None:
                    x2, t2 = xy.copy(), th.copy()
                    label = tname
                else:
                    ang = spinor(t)
                    x2, t2 = rigid(xy, th, mask, ang, sh)
                    label = f"{tname} t={t[0]}/{t[1]} sh={sh}"
                tries += 1
                new = D.solve(x2, t2, L0)
                if new is None:
                    continue
                g = D.gate(n, new, t2, K - FIT)
                print(f"  {label:30s} lp=ok  gate={g['ok']}  L={g['L']:.9f} "
                      f"pen={g['worst_pen']:+.2e}")
                if g["ok"] and g["L"] < K - MARGIN:
                    # exact rational snap + gate on the candidate
                    cc, ww = R.snap([(p[0], p[1], a) for p, a in zip(new, t2)])
                    cc = R.rebase(cc, ww)
                    eg = R.gate(cc, ww)
                    L = float(R.extent(cc, ww))
                    ok = bool(eg["ok"]) and L < K - MARGIN
                    print(f"    EXACT gate={eg['ok']} L={L:.12f} -> {'CANDIDATE' if ok else 'refused'}")
                    if ok:
                        hits.append({"n": n, "label": label, "L": L,
                                     "cells": cc, "words": ww})
        if budget_trials and tries >= budget_trials:
            break
    print(f"  trials {tries}  candidates {len(hits)}")
    return hits


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rows", type=int, nargs="*", default=list(ROWS))
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--budget", type=int, default=0, help="LP trials per row")
    ap.add_argument("--loose", type=float, default=0.01)
    a = ap.parse_args()
    rows = ROWS if a.all else tuple(a.rows)
    hits = []
    for n in rows:
        hits += run(n, a.budget, a.loose)
    print(f"\nSCAN: {len(hits)} candidate(s)")
    for h in hits:
        print(f"  n={h['n']} {h['label']} L={h['L']:.12f}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
