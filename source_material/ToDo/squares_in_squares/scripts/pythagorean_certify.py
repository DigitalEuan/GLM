#!/usr/bin/env python3
r"""pythagorean_certify.py — construct in the rational-spinor subfamily, then certify exactly.

The §8.3 claim fails as a necessity (doc 120), but its constructive half is usable: a pose whose
orientations are rational spinors — (cos, sin) = ((1-t^2)/(1+t^2), 2t/(1+t^2)) with t = p/q, a primitive
Pythagorean direction — has an EXACT legality test, because every corner is rational and SAT is a finite
rational computation.  This snaps the delivered table into that subfamily at two denominator caps and asks
the float-free gate whether the pose still fits the row's side.

Reported per row: legal at the row's own side (exact), and the exact side the snapped pose needs if not.
"""
from __future__ import annotations
import json, os, sys
from decimal import Decimal, localcontext
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE); sys.path.insert(0, HERE)
import snap_certify as SC

SAMPLES = [5, 10, 25, 50, 100, 127, 132, 200, 269, 400, 600, 800, 1000]


def dec(q):
    with localcontext() as ctx:
        ctx.prec = 60
        return Decimal(q.numerator) / Decimal(q.denominator)


def cells_of(n):
    out = []
    with open(os.path.join(ROOT, "workspace/submission/submission.csv")) as f:
        names = [h.strip() for h in f.readline().split(",")]
        ix = {h: i for i, h in enumerate(names)}
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < len(names) or int(p[ix["n"]]) != n:
                continue
            out.append({"x": p[ix["x"]], "y": p[ix["y"]], "a": p[ix["angle"]]})
    return {"cells": out}


def main() -> int:
    tab = json.load(open(os.path.join(ROOT, "workspace/submission/table.json")))
    L = {int(k): F(str(v["L"])) for k, v in tab.items() if k.isdigit()}
    print(f"{'n':>5} {'qmax':>6} {'legal':>6} {'side-L':>11}  note")
    tot = {100: 0, 1000: 0}
    for n in SAMPLES:
        for qmax in (100, 1000):
            cells, words = SC.snap_pose(cells_of(n), qmax=qmax, dens=10 ** 10)
            g = SC.QS.gate(cells, words, F)
            side = g["L"]
            tot[qmax] += 1 if g["ok"] and side <= L[n] else 0
            print(f"{n:5d} {qmax:6d} {str(g['ok'] and side <= L[n]):>6} "
                  f"{float(side - L[n]):11.3e}  {g['violations']} violations")
    print(f"\nrows legal in the subfamily at their own side: q<=100 {tot[100]}/{len(SAMPLES)}; "
          f"q<=1000 {tot[1000]}/{len(SAMPLES)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
