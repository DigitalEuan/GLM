#!/usr/bin/env python3
"""Phase 1 (L0-L3) Verification Suite (Positive + Negative Controls).
100% UBP-compliant: zero floats, zero float(), zero round(), zero random.
"""
from fractions import Fraction
from proc_geom_core import (
    Bracket, Header, QuadFieldProc, RationalProc, Verdict,
    compass_add, compass_sub, geom_mean, sqrt_bracket,
    square_free_decompose, thales_div, thales_mul,
)

# 1. L0-L1: RationalProc degenerate zero-width bracket
r = RationalProc(Fraction(5, 8))
for n in (1, 5, 20):
    br = r.refine(n)
    assert br.lo == Fraction(5, 8) and br.hi == Fraction(5, 8) and br.width == 0

# 2. L2: Canonical Surd Normalization (Positive & Negative Controls)
assert square_free_decompose(Fraction(8, 1)) == (Fraction(2, 1), 2)
assert square_free_decompose(Fraction(72, 1)) == (Fraction(6, 1), 2)
assert square_free_decompose(Fraction(9, 16)) == (Fraction(3, 4), 1)
assert square_free_decompose(Fraction(8, 9)) == (Fraction(2, 3), 2)

s_8 = QuadFieldProc.from_sqrt(Fraction(8, 1))
s_2 = QuadFieldProc.from_sqrt(Fraction(2, 1))
two_s2 = thales_mul(RationalProc(Fraction(2, 1)).as_quad(), s_2)
cmp_eq = s_8.compare(two_s2)
assert cmp_eq.verdict == Verdict.EQUAL and cmp_eq.reason == "canonical_quad_match"

# Negative control: perfect square rational collapses immediately
s_9_16 = geom_mean(Fraction(3, 4), Fraction(3, 4))
assert s_9_16.is_rational() and s_9_16.a == Fraction(3, 4)

# 3. L3: Q(sqrt(s)) Arithmetic, Conjugate Division & Rational Collapse
one = RationalProc(Fraction(1, 1)).as_quad()
phi_2 = compass_add(one, s_2) # 1 + sqrt(2)
conj_2 = compass_sub(one, s_2) # 1 - sqrt(2)
prod = thales_mul(phi_2, conj_2)
assert prod.is_rational() and prod.a == Fraction(-1, 1)

inv_phi = thales_div(one, phi_2) # 1 / (1 + sqrt(2)) = -1 + sqrt(2)
assert inv_phi.a == Fraction(-1, 1) and inv_phi.b == Fraction(1, 1) and inv_phi.s == 2
assert thales_mul(phi_2, inv_phi).compare(one).verdict == Verdict.EQUAL

# 4. Linear independence certificate: sqrt(8) vs sqrt(12)
s_12 = QuadFieldProc.from_sqrt(Fraction(12, 1))
cmp_diff = s_8.compare(s_12)
assert cmp_diff.verdict == Verdict.DIFFERENT and cmp_diff.reason == "square_free_linear_independence"

# 5. Bracket width guarantee: refine(n) <= 10^-n
for n in (2, 6, 12):
    br = phi_2.refine(n)
    assert br.width <= Fraction(1, 10**n)
    # Check certificate: (phi_2 - 1)^2 == 2 lies inside shifted bracket
    shifted_lo = br.lo - 1
    shifted_hi = br.hi - 1
    assert shifted_lo * shifted_lo <= 2 <= shifted_hi * shifted_hi

print("PHASE1_L0_L3_VERIFIED=True")

