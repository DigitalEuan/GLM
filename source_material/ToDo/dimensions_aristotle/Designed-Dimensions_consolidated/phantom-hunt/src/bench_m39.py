#!/usr/bin/env python3
"""bench_m39.py -- cost calibration for sortie-3 degree ladder.

Times the exact engine's heavy primitives at the top of the planned degree
range (m = 39, d = 23 scale, alpha = 21/2) so the sortie's run matrix can be
sized before launch: Laguerre basis, dual transform, quotient, Sturm counts.
"""
import os, sys, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc

t0 = time.time()
d = 23
alpha = F(d, 2) - 1                      # 21/2
m = 39
basis = pc.laguerre_basis(m - 2, alpha)  # G-side degree m-2 = 37
t_basis = time.time() - t0
print(f"laguerre basis deg {m-2}: {t_basis:.1f}s")

# random-ish G with positive lc
import random
random.seed(7)
G = [F(random.randint(-2**20, 2**20), 2**20) for _ in range(m - 2)] + [F(3, 2)]
Tp = F(2441314, 100000)
sq = pc.pmul([F(-Tp), F(1)], [F(-Tp), F(1)])
U = pc.pmul(pc.pneg(sq), G)

t0 = time.time()
a = pc.to_laguerre(U, alpha)
V = pc.from_laguerre([((-1) ** j) * a[j] for j in range(len(a))], alpha)
t_dual = time.time() - t0
print(f"dual transform (to+from laguerre, deg {m}): {t_dual:.1f}s")

om = F(3705, 100)
t0 = time.time()
W, rem = pc.pdivmod(V, pc.pmul([F(-om), F(1)], [F(-om), F(1)]))
t_div = time.time() - t0
print(f"divide by (t-omega)^2 (deg {m} -> {len(W)-1}): {t_div:.2f}s, rem zero: {not pc._trim(rem)}")

t0 = time.time()
ok, info = pc.certify_positive_halfline(G, Tp)
t_sturmG = time.time() - t0
print(f"Sturm certify_positive_halfline (deg {m-2}): {t_sturmG:.1f}s -> {ok}")

t0 = time.time()
n = pc.count_roots_open(W, F(0))
t_sturmW = time.time() - t0
print(f"Sturm count_roots_open W (deg {len(W)-1}): {t_sturmW:.1f}s -> roots={n}")
print(f"TOTAL: {time.time()-t0 - t_dual + t_basis + t_dual + t_div + t_sturmG + t_sturmW:.1f}s of primitives (one certificate ~= few multiples of these)")
