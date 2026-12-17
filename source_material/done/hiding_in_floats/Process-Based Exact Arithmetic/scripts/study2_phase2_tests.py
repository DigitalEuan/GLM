#!/usr/bin/env python3
"""Phase 2 (L4-L5) Verification Suite (Positive + Negative Controls).
100% UBP-compliant: zero floats, zero float(), zero round(), zero random.
"""
from fractions import Fraction
from proc_geom_core import QuadFieldProc, Verdict
from proc_geom_phase2 import (
    MultiRadicalProc, NestedSqrtProc, denest_quad_sqrt, recognize_quad_surd
)

# 1. L4: Multi-Radical Ring & Prime-Conjugate Division
one = MultiRadicalProc.from_rational(Fraction(1, 1))
s2 = MultiRadicalProc({2: Fraction(1, 1)})
s3 = MultiRadicalProc({3: Fraction(1, 1)})
s5 = MultiRadicalProc({5: Fraction(1, 1)})

# (1 + sqrt(2) + sqrt(3)) * (1 + sqrt(2) - sqrt(3)) = 2*sqrt(2)
x = one + s2 + s3
y = one + s2 - s3
prod = x * y
assert prod.compare(MultiRadicalProc({2: Fraction(2, 1)})).verdict == Verdict.EQUAL

# Multiplicative inverse in Q(sqrt(2), sqrt(3)) and Q(sqrt(2), sqrt(3), sqrt(5))
inv_x = one / x
assert (x * inv_x).compare(one).verdict == Verdict.EQUAL

z = s2 + s3 + s5
inv_z = one / z
assert (z * inv_z).compare(one).verdict == Verdict.EQUAL

# Besicovitch linear independence without refinement
w = s5 + MultiRadicalProc({6: Fraction(1, 1)})
cmp_indep = (s2 + s3).compare(w)
assert cmp_indep.verdict == Verdict.DIFFERENT and cmp_indep.reason == "besicovitch_linear_independence"

# 2. L4: Ramanujan Denesting & Nested Constructible Tower
# sqrt(3 + 2*sqrt(2)) == 1 + sqrt(2)
denested = NestedSqrtProc.build(QuadFieldProc(Fraction(3, 1), Fraction(2, 1), 2))
assert isinstance(denested, MultiRadicalProc)
assert denested.compare(one + s2).verdict == Verdict.EQUAL

# sqrt(2 + sqrt(2)) cannot denest (Delta = 4 - 2 = 2) -> stays NestedSqrtProc
nested_2 = NestedSqrtProc.build(QuadFieldProc(Fraction(2, 1), Fraction(1, 1), 2))
assert isinstance(nested_2, NestedSqrtProc)
br = nested_2.refine(6)
assert br.width <= Fraction(1, 10**6)
# Check (br)^2 straddles 2 + sqrt(2)
br_sq_lo = br.lo * br.lo
br_sq_hi = br.hi * br.hi
inner_br = QuadFieldProc(Fraction(2, 1), Fraction(1, 1), 2).refine(10)
assert br_sq_lo <= inner_br.hi and inner_br.lo <= br_sq_hi

# 3. L5: Pure-Integer 3D LLL Exact Recognizer (Positive + Negative Controls)
q_phi2 = Fraction("2.414213562373095")
v1, cand1, r1 = recognize_quad_surd(q_phi2, Fraction(1, 10**12))
assert v1 == Verdict.EQUAL and cand1.compare(QuadFieldProc(Fraction(1), Fraction(1), 2)).verdict == Verdict.EQUAL

q_1p5 = Fraction("3.23606797749979")
v2, cand2, r2 = recognize_quad_surd(q_1p5, Fraction(1, 10**12))
assert v2 == Verdict.EQUAL and cand2.compare(QuadFieldProc(Fraction(1), Fraction(1), 5)).verdict == Verdict.EQUAL

# Negative control: coarse tolerance 10^-1 with ambiguous candidates -> UNDETERMINED
v_neg, cand_neg, r_neg = recognize_quad_surd(Fraction("2.41"), Fraction(1, 10))
assert v_neg == Verdict.UNDETERMINED and cand_neg is None

print("PHASE2_L4_L5_VERIFIED=True")

