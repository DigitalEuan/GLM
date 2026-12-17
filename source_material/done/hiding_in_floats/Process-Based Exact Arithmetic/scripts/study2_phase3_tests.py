#!/usr/bin/env python3
"""Phase 3 (L6-L8) Verification Suite (Positive + Negative Controls).
100% UBP-compliant: zero floats, zero float(), zero round(), zero random.
"""
from fractions import Fraction
from proc_geom_core import QuadFieldProc, RationalProc, Verdict
from proc_geom_phase3 import (
    ApproxInputProc, interval_add, interval_div, interval_mul, interval_sqrt,
    make_cos_deg_process, make_pi_process, make_sin_deg_process,
)

# 1. L6-L7: ApproxInputProc & Live UNDETERMINED Verdict
drag_1 = ApproxInputProc(Fraction(141, 100), Fraction(142, 100), "canvas_drag_1px")
s2 = QuadFieldProc.from_sqrt(Fraction(2, 1))
cmp_und = drag_1.compare(s2)
assert cmp_und.verdict == Verdict.UNDETERMINED and cmp_und.reason == "approximate_floor_overlaps_target"

# Negative control (L7 separation): disjoint bracket fires DIFFERENT
drag_2 = ApproxInputProc(Fraction(140, 100), Fraction(141, 100), "canvas_drag_1px")
cmp_diff = drag_2.compare(s2)
assert cmp_diff.verdict == Verdict.DIFFERENT and cmp_diff.reason == "approximate_floor_separated"

# Interval division straddling zero refuses rather than guessing
zero_straddle = ApproxInputProc(Fraction(-1, 100), Fraction(1, 100), "sensor_noise")
try:
    interval_div(drag_1, zero_straddle)
    assert False, "Should have raised ZeroDivisionError"
except ZeroDivisionError:
    pass

# Interval sqrt propagation
sq_int = interval_sqrt(ApproxInputProc(Fraction(4, 1), Fraction(9, 1), "box_area"), n=6)
assert sq_int.lo <= Fraction(2, 1) and sq_int.hi >= Fraction(3, 1)

# 2. L8: CauchyProcess for pi (Machin) & 48 deg Thales ray trig
pi_proc = make_pi_process()
br_pi = pi_proc.refine(10)
assert br_pi.width <= Fraction(1, 10**10)
assert Fraction(31415926535, 10**10) <= br_pi.hi and br_pi.lo <= Fraction(31415926536, 10**10)

# Live UNDETERMINED vs DIFFERENT across precision budgets (pi vs 355/113)
pi_9 = RationalProc(Fraction(314159265, 10**8))
assert pi_proc.compare(pi_9, max_n=4).verdict == Verdict.UNDETERMINED
assert pi_proc.compare(pi_9, max_n=12).verdict == Verdict.DIFFERENT

# 48 degree Thales ray cos/sin: verify cos^2 + sin^2 straddles 1
cos48 = make_cos_deg_process(48)
sin48 = make_sin_deg_process(48)
bc = cos48.refine(8)
bs = sin48.refine(8)
assert bc.width <= Fraction(1, 10**8) and bs.width <= Fraction(1, 10**8)
norm_lo = bc.lo * bc.lo + bs.lo * bs.lo
norm_hi = bc.hi * bc.hi + bs.hi * bs.hi
assert norm_lo <= Fraction(1, 1) <= norm_hi

print("PHASE3_L6_L8_VERIFIED=True")

