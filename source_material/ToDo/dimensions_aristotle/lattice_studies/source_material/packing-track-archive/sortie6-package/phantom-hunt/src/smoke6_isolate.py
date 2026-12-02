#!/usr/bin/env python3
"""smoke6_isolate.py -- validation of the VAS topological root isolator.

Every check is exact (Sturm cross-counts, direct evaluation).  No floats.
"""
import os, sys, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ph_core import padd, pmul, pscale, pdivmod, peval, count_roots_open
from ph_isolate import (isolate, vas_cuts, twin_report, to_int_poly,
                        itaylor_shift, mobius_apply)

def lin(r):
    return [F(-r), F(1)]

def prod(facs):
    p = [F(1)]
    for f in facs:
        p = pmul(p, f)
    return p

def in_iv(iv, x):
    a, b = iv
    if b is None:
        return a <= x
    return a <= x <= b

ok_all = True

def check(name, cond, detail=""):
    global ok_all
    print(("PASS " if cond else "FAIL ") + name + ("  " + detail if detail else ""))
    if not cond:
        ok_all = False

# ---------------------------------------------------------------- 1. spread
p1 = prod([lin(1), lin(2), lin(3)])
ivs = isolate(p1, F(0), None)
check("1a three simple roots isolated", len(ivs) == 3, str(ivs))
for r in (1, 2, 3):
    cnt = sum(1 for iv in ivs if in_iv(iv, F(r)))
    check(f"1b root {r} in exactly one interval", cnt == 1)
    inside = [iv for iv in ivs if in_iv(iv, F(r))]
    if inside:
        a, b = inside[0]
        if a == b:
            check(f"1c root {r} exact box", peval(p1, a) == 0)
        else:
            aa = a if peval(p1, a) != 0 else a + (b - a) / 64
            st = count_roots_open(p1, aa, b) if b is not None else \
                count_roots_open(p1, aa)
            check(f"1c Sturm count in interval of {r} == 1", st == 1)

# ------------------------------------------------------------- 2. twin pair
r1 = F(100)
r2 = F(100) + F(1, 2 ** 20)          # separation ~ 9.5e-7
p2 = prod([lin(r1), lin(r2)])
ivs2 = isolate(p2, F(0), None)
check("2a twin pair: two intervals", len(ivs2) == 2, str(ivs2))
if len(ivs2) == 2:
    (a1, b1), (a2, b2) = ivs2
    check("2b twin intervals disjoint",
          b1 is not None and b1 <= a2,
          f"sep = {float(a2 - b1):.3e}" if b1 is not None else "")
    n1 = 1 if (a1 == b1 and peval(p2, a1) == 0) else count_roots_open(p2, a1, b1)
    n2 = 1 if (a2 == b2 and peval(p2, a2) == 0) else count_roots_open(p2, a2, b2)
    check("2c each twin interval holds exactly one root", n1 == 1 and n2 == 1,
          f"{n1}, {n2}")
# the old ladder on the same polynomial: 1100 rungs over [0, 120]
pts = [F(120) * F(k, 1100) for k in range(1101)]
signs = [(1 if peval(p2, x) > 0 else (-1 if peval(p2, x) < 0 else 0)) for x in pts]
changes = sum(1 for k in range(1100) if signs[k] * signs[k + 1] < 0)
check("2d dyadic ladder (1100 rungs) MISSES the twin pair", changes == 0,
      f"{changes} sign changes seen by the ladder")

# --------------------------------------------------- 3. clustered + spread
r = [F(1, 1000), F(1, 500), F(5), F(7), F(1000) + F(1, 2), F(1000) + F(9, 10)]
p3 = prod([lin(x) for x in r])
ivs3 = isolate(p3, F(0), None)
check("3a six roots (two close pairs + spread) all isolated", len(ivs3) == 6)
tr = twin_report(p3, F(0), None, F(1, 10))
# pairs with certified separation < 0.1: {0.001, 0.002} only (1000.5 -> 1000.9
# is a 0.4 gap; the report gives the exact separation LOWER bound 2.2e-4)
check("3b twin_report finds the tight pair", len(tr) == 1 and
      all(t["sep"] < F(1, 10) for t in tr),
      "; ".join(f"sep={float(t['sep']):.2e}" for t in tr))
for t in tr:
    a1, b1 = t["i1"]; a2, b2 = t["i2"]
    check("3c tight pair intervals disjoint", b1 <= a2)

# ------------------------------------------------- 4. exact rational endpoint
p4 = prod([lin(F(3, 7)), lin(11)])
ivs4 = isolate(p4, F(3, 7), F(50))
check("4a endpoint root reported exactly", (F(3, 7), F(3, 7)) in ivs4, str(ivs4))
check("4b other root also present", len(ivs4) == 2)

# ------------------------------------------- 5. Taylor shift / mobius checks
p5 = [F(1), F(2), F(3)]              # 1 + 2t + 3t^2
pi5 = to_int_poly(p5)
sh = itaylor_shift(pi5, 2)           # p(t+2) = 17 + 16t + 3t^2
check("5a taylor shift exact", sh == [17, 14, 3], str(sh))
mb = mobius_apply(pi5, (1, 0, 1, 1))  # (t+1)^2 p(t/(t+1)) = (t+1)^2 + 2t(t+1) + 3t^2
check("5b mobius(bernstein) exact", mb == [1, 4, 6], str(mb))

# ------------------------- 6. a real pipeline polynomial: d=8 m=11 W-quotient
# V-side from a certified sortie-5 construction is expensive; instead take the
# g-polynomial shape: G(t) = prod(t - omega_i^pub) with the d=8 published omegas
oms8 = [F(z, 100) for z in (1257, 1887, 5050, 6408, 7903, 9937)]
p6 = prod([lin(o) for o in oms8])
t0 = time.time()
ivs6 = isolate(p6, F(0), None)
dt = time.time() - t0
check("6a d=8 published omega set isolated (6 roots)", len(ivs6) == 6,
      f"{dt:.2f}s")
t0 = time.time()
cuts = vas_cuts(p6, F(0), None)
dt = time.time() - t0
check("6b vas_cuts returns 6 midpoints", len(cuts) == 6, f"{dt:.2f}s")
# every cut sits inside an isolating interval (by construction) and near a root
for c, (a, b) in zip(cuts, ivs6):
    check("6c cut inside its interval", a <= c <= (b if b is not None else c + 1))

# ------------------- 7. determinism: same input twice -> identical intervals
i_a = isolate(p3, F(0), None)
i_b = isolate(p3, F(0), None)
check("7a deterministic repeat", i_a == i_b)

# ------------------------------------------------- 8. irrational root, tight
p8 = padd([F(-2)], [F(0), F(0), F(1)])        # t^2 - 2, root sqrt(2)
ivs8 = isolate(p8, F(0), None)
check("8a sqrt(2) isolated in one interval", len(ivs8) == 1, str(ivs8))
a, b = ivs8[0]
check("8b interval tight (width <= 2^-19)", b is not None and b - a <= F(1, 2 ** 19),
      f"width = {float(b - a):.3e}" if b is not None else "unbounded")
check("8c sqrt(2) inside and 2 outside",
      F(1) < a and b < F(3, 2))

print("SMOKE6_ISOLATE:", "ALL PASS" if ok_all else "FAILURES PRESENT")
sys.exit(0 if ok_all else 1)
