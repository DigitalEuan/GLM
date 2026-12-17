#!/usr/bin/env python3
r"""defect_relax.py — D2 discovery: can a defect pose be absorbed below side 11?

Two seeds, both for the n = 111 defect:

  staircase    the 11x11 grid minus the ten cells with i + j >= 19 (rows 11..8
               have 7, 8, 9, 10 squares; rows 1..7 have 11).  Legal at side 11.
  insert N     the delivered beat at row N (N = 110 gives side 10.99678) plus a
               unit square dropped into its largest empty axis-aligned square.
               This is the mixed-class sheared seed: the base pose already
               carries 43 tilted cells, so the word is c >= 2.

The dynamics are a minimum-translation separation projection with the container
clamp applied **before** the penetration is measured (the first version measured
the unclamped 11-side pose and falsely reported zero).  Angles are held fixed;
a staircase row of 11 axis squares cannot fit a 10.99 box, so the staircase seed
is expected to keep a residual — the number is the shortfall, not a result.
The insert seed can rotate nothing either, so a zero residual there is a strict
translation-only completion and is worth snapping.

Floats propose, the exact gate decides: this instrument writes no table, no
submission and no certificate.  A zero-penetration pose is rendered at 10 dp and
sent to `true_geom` / `sqscore` by the caller.
"""
from __future__ import annotations

import json
import math
import sys

import numpy as np

TAB = "workspace/submission/table.json"


def staircase(n_side=11):
    removed = {(i, j) for i in range(1, n_side + 1) for j in range(1, n_side + 1)
               if i + j >= 2 * n_side - 3}
    cells = [(i, j) for i in range(1, n_side + 1) for j in range(1, n_side + 1)
             if (i, j) not in removed]
    return (np.array([[i - 0.5, j - 0.5] for i, j in cells], float),
            np.zeros(len(cells)))


def largest_void(state, side, n_grid=400):
    """Largest empty axis-aligned square (half-side) in an axis-insert model."""
    xs = np.linspace(0.0, side, n_grid)
    X, Y = np.meshgrid(xs, xs)
    h = np.minimum(np.minimum(X, Y), np.minimum(side - X, side - Y))
    for xj, yj, a in state:
        c, s = math.cos(a), math.sin(a)
        best = None
        for ux, uy in ((1.0, 0.0), (0.0, 1.0), (c, s), (-s, c)):
            ext = (abs(ux * c + uy * s) + abs(ux * (-s) + uy * c)) / 2
            d = (np.abs((X - xj) * ux + (Y - yj) * uy) - ext) / (abs(ux) + abs(uy))
            best = d if best is None else np.maximum(best, d)
        h = np.minimum(h, best)
    i = np.unravel_index(h.argmax(), h.shape)
    return float(X[i]), float(Y[i]), float(h[i])


def insert_seed(n):
    tab = json.load(open(TAB))
    st = tab[str(n)]["state"]
    side = float(tab[str(n)]["L"])
    x, y, h = largest_void(st, side)
    xy = np.array([[a, b] for a, b, _ in st] + [[x, y]], float)
    th = np.array([a for _, _, a in st] + [0.0], float)
    return xy, th, side, (x, y, h)


def half_extents(th):
    return (np.abs(np.cos(th)) + np.abs(np.sin(th))) * 0.5


def relax(xy, th, side, iters=3000, step=0.6, seed=0, jitter=1e-5):
    rng = np.random.default_rng(seed)
    n = len(xy)
    i, j = np.triu_indices(n, 1)
    h = half_extents(th)
    xy[:, 0] = np.clip(xy[:, 0], h, side - h)
    xy[:, 1] = np.clip(xy[:, 1], h, side - h)
    best = (float("inf"), xy.copy())
    for it in range(iters):
        c, s = np.cos(th), np.sin(th)
        d = xy[j] - xy[i]
        pen, nrm = None, None
        for ux, uy in ((c[i], s[i]), (-s[i], c[i]), (c[j], s[j]), (-s[j], c[j])):
            exi = (np.abs(ux * c[i] + uy * s[i]) + np.abs(ux * (-s[i]) + uy * c[i])) / 2
            exj = (np.abs(ux * c[j] + uy * s[j]) + np.abs(ux * (-s[j]) + uy * c[j])) / 2
            overlap = exi + exj - np.abs(d[:, 0] * ux + d[:, 1] * uy)
            if pen is None:
                pen, nrm = overlap.copy(), (ux.copy(), uy.copy())
            else:
                take = overlap < pen
                pen[take] = overlap[take]
                nrm = (np.where(take, ux, nrm[0]), np.where(take, uy, nrm[1]))
        pen = np.maximum(pen, 0.0)
        worst = float(pen.max())
        if worst < best[0]:
            best = (worst, xy.copy())
        if worst < 1e-11:
            break
        sign = np.sign(d[:, 0] * nrm[0] + d[:, 1] * nrm[1])
        sign[sign == 0] = 1.0
        push = np.stack([pen * sign * nrm[0], pen * sign * nrm[1]], 1) * step
        np.add.at(xy, i, -push * 0.5)
        np.add.at(xy, j, +push * 0.5)
        xy[:, 0] = np.clip(xy[:, 0], h, side - h)
        xy[:, 1] = np.clip(xy[:, 1], h, side - h)
        xy += rng.normal(0.0, jitter, xy.shape)
        if it % 500 == 0:
            print(f"  it {it:5d}  worst {worst:.3e}  side {side:.9f}", flush=True)
    return best


def main() -> int:
    mode = sys.argv[1] if len(sys.argv) > 1 else "staircase"
    seed = int(sys.argv[2]) if len(sys.argv) > 2 else 0
    side = float(sys.argv[3]) if len(sys.argv) > 3 else 10.99
    if mode == "insert":
        xy, th, side_in, void = insert_seed(110)
        if len(sys.argv) > 3:
            side = float(sys.argv[3])                 # probe a larger side
        else:
            side = side_in
        print(f"insert seed: {len(xy)} squares at side {side:.9f}; largest void "
              f"half-side {void[2]:.6f} at ({void[0]:.4f}, {void[1]:.4f})")
    else:
        xy, th = staircase()
        print(f"staircase seed: {len(xy)} squares, side 11 -> {side}")
    worst, xy = relax(xy, th, side, seed=seed)
    print(f"{mode} seed {seed} side {side}: worst penetration {worst:.3e}")
    if worst < 1e-9:
        print("TRANSLATION-ONLY POSE FOUND; render and gate next")
    json.dump({"mode": mode, "seed": seed, "side": side, "worst_pen_f": worst},
              open(f"/tmp/defect_{mode}_{seed}.json", "w"), indent=1)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
