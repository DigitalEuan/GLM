#!/usr/bin/env python3
r"""parametric_tiling.py — from-scratch exact-fraction parametric packings.

NO REPAIR.  Every layout here is constructed at exact rational coordinates from
axis-aligned blocks and tilted strips at primitive rational spinors

    (cos, sin) = ((q^2 - p^2)/(p^2 + q^2), 2pq/(p^2 + q^2)),   gcd(p, q) = 1, p < q <= 30,

and its bounding box is computed analytically in integer arithmetic with the
common denominator d = p^2 + q^2: a layout's side is L = L_num / d exactly.
The layouts are separated by construction (a strip is placed clear of a block's
edge; a stacked strip is placed above the block), and the exact SAT gate is run
on every emitted layout in the selftest and on every candidate.

FAMILIES (N squares, exact L):
  A  [block a x b][strip m right]       N = ab + m
     L = max(a + m c + s, b, m s + c)
  C  [block a x b] over [strip m]       N = ab + m
     L = max(a, m c + s, b + m s + c)
  D  [block a x b][strip m][block e x f]  N = ab + m + ef
     L = max(a + m c + s + e, b, f, m s + c)
  E  [block a x b] over [strip m] over [block e x f]
     L = max(a, m c + s, e, b + m s + c + f)
  O  [block a x a with the top-right cell removed] + one corner diamond at (a, a)
     N = a^2, L = a + (c + s)/2; exact checker decides the overlap.

The strip's bbox has (c + s) >= 1, so a strip cannot fit a sub-unit margin:
the sweep is expected to return L >= K for the open ties, and the report records
the exact margin rather than claiming a beat.  A construction with N squares at
L covers every row n <= N (downward removal closure); the sweep propagates that
closure by a suffix minimum over N.

    python3 scripts/parametric_tiling.py --selftest
    python3 scripts/parametric_tiling.py --sweep
"""
from __future__ import annotations

import json
import math
import os
import sys
from fractions import Fraction as Q

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import qsqrt2 as QS          # noqa: E402  (the exact SAT gate)

ROOT = os.path.dirname(HERE)
TABLE = os.path.join(ROOT, "workspace/submission/table.json")
QMAX = 30
KMAX = 32
NMAX = 1000


def spinor(p, q):
    d = p * p + q * q
    return Q(q * q - p * p, d), Q(2 * p * q, d)


def block(a, b):
    """a columns x b rows of axis squares, bottom-left at the origin."""
    return [(Q(2 * i + 1, 2), Q(2 * j + 1, 2), Q(1), Q(0))
            for j in range(b) for i in range(a)]


def strip_right(a, b, m, c, s):
    """m squares at angle (c, s), placed clear to the right of the block."""
    h = (c + s) / 2
    return [(Q(a) + h + i * c, h + i * s, c, s) for i in range(m)]


def strip_top(a, b, m, c, s):
    h = (c + s) / 2
    return [(h + i * c, Q(b) + h + i * s, c, s) for i in range(m)]


def rebase(cells):
    xs = [x for x, _, _, _ in cells]
    ys = [y for _, y, _, _ in cells]
    x0, y0 = min(xs), min(ys)
    return [(x - x0, y - y0, c, s) for x, y, c, s in cells]


def extent(cells):
    h = [(c + s) / 2 for _, _, c, s in cells]
    return max(max(x + hi for (x, _, _, _), hi in zip(cells, h))
               - min(x - hi for (x, _, _, _), hi in zip(cells, h)),
               max(y + hi for (_, y, _, _), hi in zip(cells, h))
               - min(y - hi for (_, y, _, _), hi in zip(cells, h)))


def exact_gate(cells):
    cells = rebase(cells)
    st = [(x, y) for x, y, _, _ in cells]
    wd = [(c, s) for _, _, c, s in cells]
    g = QS.gate(st, wd, Q)
    return {"ok": bool(g["ok"]), "L": extent(cells),
            "clearance": g["clearance"], "violations": g["violations"],
            "cells": cells}


def layouts():
    """Yield (family, params, N, L_num, den) with L = L_num/den exactly.

    A side below K forces every axis block to be smaller than K, so the sweep
    enumerates the sub-K block sizes a, b in {K-4 .. K-1} (clamped) for each
    open tie N = K^2 - r and each family; m is then fixed by N.  Wider blocks
    cannot be part of an L < K layout (their own side already exceeds K).
    """
    for p in range(1, QMAX):
        for q in range(p + 1, QMAX + 1):
            if math.gcd(p, q) != 1:
                continue
            den = p * p + q * q
            cn = q * q - p * p
            sn = 2 * p * q
            for K in range(1, KMAX + 1):
                for r in range(5, 27):
                    n = K * K - r
                    if n < 1 or n > NMAX:
                        continue
                    lo = max(1, K - 4)
                    for a in range(lo, K):
                        for b in range(lo, K):
                            ab = a * b
                            m = n - ab
                            if m < 1 or m > 2 * K + 4:
                                continue
                            # A: strip right
                            yield ("A", (p, q, a, b, m), n,
                                   max(a * den + m * cn + sn, b * den, m * sn + cn), den)
                            # C: strip on top
                            yield ("C", (p, q, a, b, m), n,
                                   max(a * den, m * cn + sn, b * den + m * sn + cn), den)
                            for e in (1, 2, 3):
                                m2 = n - ab - e * e
                                if m2 < 1 or m2 > 2 * K + 4:
                                    continue
                                # D: block + strip + block right
                                yield ("D", (p, q, a, b, m2, e), n,
                                       max(a * den + m2 * cn + sn + e * den, b * den,
                                           e * den, m2 * sn + cn), den)
                                # E: block over strip over block
                                yield ("E", (p, q, a, b, m2, e), n,
                                       max(a * den, m2 * cn + sn, e * den,
                                           b * den + m2 * sn + cn + e * den), den)
                                # G: diagonal chain A + ribbon + B
                                yield ("G", (p, q, a, b, m2, e), n,
                                       max(a * den + m2 * cn + sn + e * den,
                                           b * den + m2 * sn + cn + e * den), den)
                            # H: true two-zone L-channel, rectangular far block
                            for e in (1, 2, 3):
                                for f in (1, 2, 3):
                                    mh = n - ab - e * f
                                    if mh < 1 or mh > 2 * K + 4:
                                        continue
                                    yield ("H", (p, q, a, b, mh, e, f), n,
                                           max(a * den + mh * cn + sn + e * den,
                                               b * den + mh * sn + cn + f * den), den)
    # I: corner-notched block + corridor + far block
    for p in range(1, QMAX):
        for q in range(p + 1, QMAX + 1):
            if math.gcd(p, q) != 1:
                continue
            den, cn, sn = p * p + q * q, q * q - p * p, 2 * p * q
            for K in range(5, KMAX + 1):
                for r in range(5, 27):
                    n = K * K - r
                    if n < 1 or n > NMAX:
                        continue
                    a = K - 1
                    for k in (1, 2, 3):
                        if a - k < 1:
                            continue
                        A = a * a - k * k
                        for e in (1, 2, 3):
                            m = n - A - e * e
                            if m < 1 or m > 2 * K + 4:
                                continue
                            yield ("I", (p, q, a, k, m, e), n,
                                   max(a * den,
                                       (a - k) * den + m * cn + sn + e * den,
                                       (a - k) * den + m * sn + cn + e * den), den)
    # O: the corner diamond (a x a block with the top-right cell removed + 1)
    for p in range(1, QMAX):
        for q in range(p + 1, QMAX + 1):
            if math.gcd(p, q) != 1:
                continue
            den = p * p + q * q
            cn, sn = q * q - p * p, 2 * p * q
            for a in range(2, min(KMAX, math.isqrt(NMAX)) + 1):
                yield ("O", (p, q, a), a * a,
                       a * den + (cn + sn) // 2 if (cn + sn) % 2 == 0
                       else 2 * a * den + cn + sn, den * (1 if (cn + sn) % 2 == 0 else 2))


def build(fam, prm, n):
    p, q = prm[0], prm[1]
    c, s = spinor(p, q)
    if fam == "A":
        a, b, m = prm[2], prm[3], prm[4]
        cells = block(a, b) + strip_right(a, b, m, c, s)
    elif fam == "C":
        a, b, m = prm[2], prm[3], prm[4]
        cells = block(a, b) + strip_top(a, b, m, c, s)
    elif fam == "D":
        a, b, m, e = prm[2], prm[3], prm[4], prm[5]
        h = (c + s) / 2
        base = block(a, b) + strip_right(a, b, m, c, s)
        x0 = Q(a) + m * c + s
        base += [(x0 + Q(2 * i + 1, 2), Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(e) for i in range(e)]
        cells = base
    elif fam == "E":
        a, b, m, e = prm[2], prm[3], prm[4], prm[5]
        base = block(a, b) + strip_top(a, b, m, c, s)
        y0 = Q(b) + m * s + c
        base += [(Q(2 * i + 1, 2), y0 + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(e) for i in range(e)]
        cells = base
    elif fam == "H":
        a, b, m, e, f = prm[2], prm[3], prm[4], prm[5], prm[6]
        h = (c + s) / 2
        base = block(a, b)
        base += [(Q(a) + h + i * c, Q(b) + h + i * s, c, s) for i in range(m)]
        x0, y0 = Q(a) + m * c + s, Q(b) + m * s + c
        base += [(x0 + Q(2 * i + 1, 2), y0 + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(f) for i in range(e)]
        cells = base
    elif fam == "I":
        a, k, m, e = prm[2], prm[3], prm[4], prm[5]
        h = (c + s) / 2
        base = [q0 for q0 in block(a, a)
                if not (q0[0] >= Q(2 * (a - k) + 1, 2) and q0[1] >= Q(2 * (a - k) + 1, 2))]
        x0, y0 = Q(a - k), Q(a - k)
        base += [(x0 + h + i * c, y0 + h + i * s, c, s) for i in range(m)]
        xe, ye = x0 + m * c + s, y0 + m * s + c
        base += [(xe + Q(2 * i + 1, 2), ye + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(e) for i in range(e)]
        cells = base
    elif fam == "G":
        a, b, m, e = prm[2], prm[3], prm[4], prm[5]
        h = (c + s) / 2
        base = block(a, b)
        base += [(Q(a) + h + i * c, Q(b) + h + i * s, c, s) for i in range(m)]
        x0, y0 = Q(a) + m * c + s, Q(b) + m * s + c
        base += [(x0 + Q(2 * i + 1, 2), y0 + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(e) for i in range(e)]
        cells = base
    elif fam == "F":
        a, b1, m1, b2, m2, b3 = prm[2], prm[3], prm[4], prm[5], prm[6], prm[7]
        base = block(a, b1) + strip_top(a, b1, m1, c, s)
        y = Q(b1) + m1 * s + c
        base += [(Q(2 * i + 1, 2), y + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(b2) for i in range(a)]
        y2 = y + b2 + m2 * s + c
        base += [(h + i * c, y + b2 + h + i * s, c, s) for i in range(m2)]
        base += [(Q(2 * i + 1, 2), y2 + Q(2 * j + 1, 2), Q(1), Q(0))
                 for j in range(b3) for i in range(a)]
        cells = base
    elif fam == "O":
        a = prm[2]
        cells = [c0 for c0 in block(a, a)
                 if not (c0[0] == Q(2 * a - 1, 2) and c0[1] == Q(2 * a - 1, 2))]
        cells.append((Q(a), Q(a), c, s))
    else:
        raise ValueError(fam)
    # removal closure: keep the first n cells; exact extent is <= the full L
    return cells[:n]


def load_table():
    t = json.load(open(TABLE))
    return {n: Q(t[str(n)]["L"]) for n in range(1, NMAX + 1)}


def staggered(qmax=12):
    """Bounded F family: three stacked blocks, two tilted strips, q <= qmax."""
    best = [None] * (NMAX + 1)
    cnt = 0
    for p in range(1, qmax):
        for q in range(p + 1, qmax + 1):
            if math.gcd(p, q) != 1:
                continue
            den, cn, sn = p * p + q * q, q * q - p * p, 2 * p * q
            for K in range(5, KMAX + 1):
                for r in range(5, 27):
                    n = K * K - r
                    if n < 1 or n > NMAX:
                        continue
                    a = K - 1
                    for b1 in (1, K // 2, K - 1):
                        for b2 in (1, K // 2, K - 1):
                            for b3 in (1, K // 2, K - 1):
                                ab = a * (b1 + b2 + b3)
                                for m1 in range(1, 2 * K):
                                    m2 = n - ab - m1
                                    if m2 < 1 or m2 > 2 * K:
                                        continue
                                    cnt += 1
                                    ln = max(a * den, m1 * cn + sn, m2 * cn + sn,
                                             (b1 + b2 + b3) * den + (m1 + m2) * sn + 2 * cn)
                                    if best[n] is None or ln * best[n][1] < best[n][0] * den:
                                        best[n] = (ln, den, "F", (p, q, a, b1, m1, b2, m2, b3))
    tab = load_table()
    grid = {n: Q(math.isqrt(n) if math.isqrt(n) ** 2 == n else math.isqrt(n) + 1)
            for n in range(1, NMAX + 1)}
    hits = [(n, Q(best[n][0], best[n][1]), best[n][2], best[n][3])
            for n in range(1, NMAX + 1)
            if best[n] is not None and Q(best[n][0], best[n][1]) < grid[n] - Q(1, 10 ** 9)]
    beats = [(n, Q(best[n][0], best[n][1]), tab[n], best[n][2], best[n][3])
             for n in range(1, NMAX + 1)
             if best[n] is not None and Q(best[n][0], best[n][1]) < tab[n] - Q(1, 10 ** 9)]
    print(f"staggered F: {cnt} constructions; grid beats {len(hits)}; delivered beats {len(beats)}")
    for n, L, d, fam, prm in beats[:10]:
        print(f"  n={n} L={float(L):.9f} delivered={float(d):.9f} {fam}{prm}")
    return beats


def sweep():
    best = [None] * (NMAX + 1)       # N -> (L_num, den, fam, params)
    cnt = 0
    for fam, prm, n, ln, den in layouts():
        cnt += 1
        if best[n] is None or ln * best[n][1] < best[n][0] * den:
            best[n] = (ln, den, fam, prm)
    # removal closure: N squares at L cover every row n <= N
    rows = [None] * (NMAX + 1)
    cur = None
    for n in range(NMAX, 0, -1):
        if best[n] is not None:
            if cur is None or best[n][0] * cur[1] < cur[0] * best[n][1]:
                cur = best[n]
        rows[n] = cur
    tab = load_table()
    grid = {n: Q(math.isqrt(n) if math.isqrt(n) ** 2 == n else math.isqrt(n) + 1)
            for n in range(1, NMAX + 1)}
    print(f"layouts enumerated: {cnt}")
    hits = []
    min_margin = None
    for n in range(1, NMAX + 1):
        if rows[n] is None:
            continue
        ln, den, fam, prm = rows[n]
        L = Q(ln, den)
        if L < grid[n] - Q(1, 10 ** 9):
            hits.append((n, L, fam, prm))
        m = L - grid[n]
        if min_margin is None or m < min_margin[0]:
            min_margin = (m, n, L, fam, prm)
    print(f"grid-beating rows (L < K - 1e-9): {len(hits)}")
    for n, L, fam, prm in hits[:20]:
        print(f"  n={n} L={float(L):.9f} K={float(grid[n]):.0f} {fam}{prm}")
    print(f"closest margin: n={min_margin[1]} L={float(min_margin[2]):.9f} K={float(grid[min_margin[1]])} "
          f"margin={float(min_margin[0]):+.3e} {min_margin[3]}{min_margin[4]}")
    # open ties r = 5..26: report the exact best and whether it beats the delivered side
    print("\nopen ties r = K^2 - n in 5..26:")
    better = []
    for K in range(1, KMAX + 1):
        for r in range(5, 27):
            n = K * K - r
            if n < 1 or n > NMAX or grid[n] != K:
                continue
            if rows[n] is None:
                continue
            L = Q(rows[n][0], rows[n][1])
            d = tab[n]
            flag = ""
            if L < d - Q(1, 10 ** 9):
                flag = " <-- beats delivered"
                better.append((n, L, d, rows[n][2], rows[n][3]))
            print(f"  n={n:4d} r={r:2d} K={K:2d} best_param={float(L):.9f} "
                  f"delivered={float(d):.9f} marginK={float(L - K):+.3e}{flag}")
    print(f"\nrows beating the delivered side: {len(better)}")
    return better


def selftest():
    ok = 0
    # 1. every family's emitted layout is exactly non-overlapping
    cases = [("A", (1, 2, 2, 2, 1)), ("C", (1, 2, 2, 2, 1)),
             ("D", (1, 2, 2, 2, 1, 2)), ("E", (1, 2, 2, 2, 1, 2)),
             ("G", (1, 2, 2, 2, 1, 2)), ("H", (1, 2, 2, 2, 1, 2, 3)),
             ("I", (1, 2, 3, 1, 1, 1)), ("O", (1, 2, 2))]
    for fam, prm in cases:
        n = {"A": 5, "C": 5, "D": 8, "E": 8, "G": 8, "H": 7, "I": 8, "O": 4}[fam]
        cells = build(fam, prm, n)
        g = exact_gate(cells)
        print(f"  {fam} {prm}: N={len(cells)} L={float(g['L']):.9f} "
              f"ok={g['ok']} viol={g['violations']}")
        assert g["ok"], (fam, prm, g)
        ok += 1
    # 2. the gate bites: duplicate a cell
    cells = build("A", (1, 2, 2, 2, 1), 5)
    bad = cells + [cells[0]]
    gb = exact_gate(bad)
    print(f"  duplicate control: ok={gb['ok']} viol={gb['violations']} (expected False)")
    assert not gb["ok"]
    ok += 1
    # 3. known small multi-angle benchmarks from the delivered table
    t = json.load(open(TABLE))
    for n in (5, 10):
        st = t[str(n)]["state"]
        cells = [(Q(str(p[0])), Q(str(p[1])), Q(1), Q(0)) for p in st]
        # the delivered rows are not necessarily axis-only; use angle words
        cells = []
        for p in st:
            from decimal import Decimal
            import snap_certify as SC
            tt = SC.snap_t(Decimal(str(p[2])))
            c, s = SC.spinor(tt)
            cells.append((Q(str(p[0])), Q(str(p[1])), Q(c), Q(s)))
        g = exact_gate(cells)
        print(f"  delivered n={n}: L={float(g['L']):.9f} ok={g['ok']} "
              f"(<3={g['L'] < 3}, <4={g['L'] < 4})")
        assert g["ok"] and g["L"] < (3 if n == 5 else 4)
        ok += 1
    print(f"selftest: {ok}/11 PASS")


def main():
    if "--selftest" in sys.argv:
        selftest()
    elif "--staggered" in sys.argv:
        staggered()
    elif "--sweep" in sys.argv:
        better = sweep()
        if better:
            print("\nPROMOTION CANDIDATES (need exact gate + C1-C4):")
            for n, L, d, fam, prm in better:
                cells = build(fam, prm, n)
                g = exact_gate(cells)
                print(f"  n={n} L={float(g['L']):.12f} gate={g['ok']} "
                      f"delivered={float(d):.9f}")
    else:
        print(__doc__)


if __name__ == "__main__":
    main()
