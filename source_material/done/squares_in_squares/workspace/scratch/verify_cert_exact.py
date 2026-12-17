#!/usr/bin/env python3
"""Exact SAT check of a Squares-Project .cert file (rational centres + t = tan(theta/2)).

All coordinates are rational, and so are (c, s) = ((1-t^2)/(1+t^2), 2t/(1+t^2)),
so every separating-axis test is exact in Fraction.  No float on any decision path.
"""
import sys
from fractions import Fraction as F


def parse(path):
    n = None
    S = None
    st = []
    for line in open(path):
        line = line.strip()
        if not line or line.startswith("#"):
            continue
        p = line.split()
        if n is None:
            n = int(p[0]); S = F(p[1]); continue
        x, y, t = F(p[0]), F(p[1]), F(p[2])
        d = 1 + t * t
        c = (1 - t * t) / d
        s = (2 * t) / d
        assert c * c + s * s == 1, "spinor not on the unit circle"
        st.append((x, y, c, s))
    return n, S, st


def half_extent_along(sq, ax):
    (x, y, c, s) = sq
    ux, uy = c, s
    vx, vy = -s, c
    return (abs(ax[0] * ux + ax[1] * uy) + abs(ax[0] * vx + ax[1] * vy)) / 2


def check(path):
    n, S, st = parse(path)
    assert len(st) == n, (len(st), n)
    worst_wall = None
    for (x, y, c, s) in st:
        hx = (abs(c) + abs(s)) / 2
        lo = min(x - hx, y - hx)
        hi = max(x + hx, y + hx)
        if worst_wall is None or lo < worst_wall[0]:
            worst_wall = (lo, hi)
        if lo < 0 or hi > S:
            return dict(ok=False, why="wall", at=(str(lo), str(hi)), S=str(S))
    worst = None
    tight = 0
    for i in range(n):
        for j in range(i + 1, n):
            a, b = st[i], st[j]
            axes = [(a[2], a[3]), (-a[3], a[2]), (b[2], b[3]), (-b[3], b[2])]
            sep = False
            best = None
            for ax in axes:
                dx = a[0] - b[0]; dy = a[1] - b[1]
                proj = dx * ax[0] + dy * ax[1]
                h = half_extent_along(a, ax) + half_extent_along(b, ax)
                gap = abs(proj) - h
                if gap >= 0:
                    sep = True
                    if best is None or gap > best:
                        best = gap
                    break
                if best is None or gap > best:
                    best = gap
            if not sep:
                return dict(ok=False, why="overlap", pair=(i, j), slack=str(best))
            if worst is None or best < worst[0]:
                worst = (best, i, j)
            if best == 0:
                tight += 1
    return dict(ok=True, n=n, S=str(S), min_slack=str(worst[0]), at=(worst[1], worst[2]),
                exact_contacts=tight, extent=(str(worst_wall[0]), str(worst_wall[1])))


if __name__ == "__main__":
    for path in sys.argv[1:]:
        r = check(path)
        print(path)
        for k, v in r.items():
            print(f"   {k}: {v}")
