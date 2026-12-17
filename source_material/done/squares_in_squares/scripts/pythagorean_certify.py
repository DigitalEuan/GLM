#!/usr/bin/env python3
r"""pythagorean_certify.py — certify the delivered table in the rational-spinor subfamily, all 1000 rows.

A pose whose orientations are rational spinors — (cos, sin) = ((1-t^2)/(1+t^2), 2t/(1+t^2)) with t = p/q —
has every corner rational, so its legality is a finite exact computation.  This snaps each delivered row
into that subfamily at two denominator caps and asks the float-free gate whether the pose still fits the
row's own side.  A row that passes has an exact construction; a row that fails cannot be certified by
snapping alone.

Speed: the certified gate's prune loop is O(n^2) field comparisons even though only near pairs matter.
`fast_gate` selects a *superset* of the non-pruned pairs with numpy floats (|dx| <= 2.5 and |dy| <= 2.5;
float error is ~1e-12 at these magnitudes, so no pair with |dx| < 2 exactly is missed) and runs the
certified `QS.pair_axes` on those.  `--validate` checks it returns exactly the same verdict as `QS.gate`.
"""
from __future__ import annotations
import csv, json, os, sys, time
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import numpy as np
import snap_certify as SC
import qsqrt2 as QS

CAPS = (100, 1000)
CUT = F(5, 2)          # candidate window: 2.5 > 2 + float error, so it contains every exact near pair


def load_rows():
    rows = {}
    with open(os.path.join(ROOT, "workspace/submission/submission.csv")) as f:
        rd = csv.DictReader(f)
        for r in rd:
            rows.setdefault(int(r["n"]), []).append({"x": r["x"], "y": r["y"], "a": r["angle"]})
    return rows


def fast_gate(cells, words) -> dict:
    """QS.gate's verdict, computed only on pairs the numpy filter cannot prove separated."""
    n = len(cells)
    L = QS.side(cells, words, F)
    if n == 0:
        return {"ok": True, "L": L, "violations": 0}
    xs = np.array([float(F(str(c[0]))) for c in cells])
    ys = np.array([float(F(str(c[1]))) for c in cells])
    # each square's axis-aligned half-extent is (|cos|+|sin|)/2: disjoint bounding boxes prove disjoint
    # squares, so only pairs whose boxes can meet need the exact test.  +1e-6 absorbs float error only.
    h = np.array([(abs(float(wc)) + abs(float(ws))) / 2.0 for (wc, ws) in words])
    dx = np.abs(xs[:, None] - xs[None, :])
    dy = np.abs(ys[:, None] - ys[None, :])
    reach = h[:, None] + h[None, :] + 1e-6
    cand = (dx < reach) & (dy < reach)
    cand = np.triu(cand, 1)
    ok, viol = True, 0
    for i, j in zip(*np.nonzero(cand)):
        axes = QS.pair_axes(cells, words, int(i), int(j), F)
        if max(a[1] for a in axes) < 0:
            ok, viol = False, viol + 1
    return {"ok": ok, "L": L, "violations": viol}


def validate(rows, tab) -> int:
    bad = 0
    for n in (5, 127, 132, 600, 1000):
        cells, w = SC.snap_pose({"cells": rows[n]}, qmax=100, dens=10 ** 10)
        a, b = QS.gate(cells, w, F), fast_gate(cells, w)
        same = (a["ok"] == b["ok"] and a["violations"] == b["violations"] and a["L"] == b["L"])
        print(f"  n={n:4d} certified={a['ok']}/{a['violations']} fast={b['ok']}/{b['violations']} "
              f"identical={same}")
        bad += not same
    return bad


def main() -> int:
    rows = load_rows()
    tab = json.load(open(os.path.join(ROOT, "workspace/submission/table.json")))
    L = {int(k): F(str(v["L"])) for k, v in tab.items() if k.isdigit()}
    print("validating the fast gate against the certified gate:")
    if validate(rows, tab):
        print("  MISMATCH — refusing to run"); return 1
    caps = CAPS if "--cap" not in sys.argv else (int(sys.argv[sys.argv.index("--cap") + 1]),)
    dens = int(sys.argv[sys.argv.index("--dens") + 1]) if "--dens" in sys.argv else 10 ** 12
    out = {}
    for qmax in caps:
        legal, illegal, t0 = [], [], time.time()
        for n in sorted(rows):
            if n % 100 == 0:
                print(f"  … {n:4d}  {time.time() - t0:5.0f}s", flush=True)
            cells, w = SC.snap_pose({"cells": rows[n]}, qmax=qmax, dens=dens)
            g = fast_gate(cells, w)
            axis = all(F(str(c["a"])) == 0 for c in rows[n])
            ok = g["ok"] and g["L"] <= L[n]
            (legal if ok else illegal).append(n)
            out.setdefault(str(qmax), {})[str(n)] = {"legal": ok, "axis": axis,
                                                     "viol": 0 if ok else g["violations"],
                                                     "excess": "0" if ok else str(g["L"] - L[n])}
        ax_ok = sum(1 for n in legal if out[str(qmax)][str(n)]["axis"])
        ax_bad = sum(1 for n in illegal if out[str(qmax)][str(n)]["axis"])
        print(f"\nq <= {qmax} (centres exact at 1e-{len(str(dens)) - 1}): legal {len(legal)}/1000, "
              f"illegal {len(illegal)}, {time.time() - t0:.0f}s")
        print(f"  axis-aligned rows: legal {ax_ok}/{ax_ok + ax_bad}   "
              f"tilted rows: legal {len(legal) - ax_ok}/{len(legal) - ax_ok + len(illegal) - ax_bad}")
        print(f"  axis-aligned failures: {[n for n in illegal if out[str(qmax)][str(n)]['axis']][:10]}")
    path = os.path.join(ROOT, "workspace/push/pythagorean_certify.json")
    old = json.load(open(path)) if os.path.exists(path) else {}
    old.update(out)
    with open(path, "w") as f:
        json.dump(old, f, indent=1)
    print("\nwrote workspace/push/pythagorean_certify.json")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
