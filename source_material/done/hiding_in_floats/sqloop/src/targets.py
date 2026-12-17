"""Rank rectangles worth attacking from a loop run's library.txt and need.txt.

    python3 -I src/targets.py RUNDIR OUT.txt [--limit 200] [--max-area 200] [--gap 0.06]
"""
import argparse
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gaps import read

ap = argparse.ArgumentParser()
ap.add_argument("run")
ap.add_argument("out")
ap.add_argument("--limit", type=int, default=200)
ap.add_argument("--max-area", type=int, default=200)
ap.add_argument("--gap", type=float, default=0.06)
ap.add_argument("--min-gap", type=float, default=0.002)
ap.add_argument("--min-area", type=int, default=20)
ap.add_argument("--slack", type=float, default=0.035, help="lattice search starts this far above the known bloat")
a = ap.parse_args()
best, need = read(a.run)
rows = []
for k, (u, c) in need.items():
    if k in best and k[0] >= 2 and a.min_area <= k[0] * k[1] <= a.max_area:
        gap = best[k][0] - u
        if a.min_gap <= gap <= a.gap:
            rows.append(((gap + 0.003) * (k[0] * k[1]) / c, k, u, c, best[k][0] + a.slack))
rows.sort()
with open(a.out, "w") as fh:
    for _, k, u, c, have in rows[:a.limit]:
        fh.write("%d %d %d %.12f %d %.12f\n" % (k + (u, c, have)))
print(len(rows[:a.limit]), "targets of", len(rows))
