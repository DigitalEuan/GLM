#!/usr/bin/env python3
"""Phase 4 (L9): Dual-Track Epistemic Bench.
Runs Track A (Exact Process Engine L0-L8) side-by-side against Track B (Simulated Float32/Float64 Ruler).
"""
import math, struct
from fractions import Fraction
from proc_geom_core import QuadFieldProc, RationalProc, Verdict
from proc_geom_phase2 import MultiRadicalProc, NestedSqrtProc
from proc_geom_phase3 import ApproxInputProc

def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]

results = []

# 1. Thales Intercept Round-Trip: (1 / 3) * 3 == 1 at 48 deg
p_thales = RationalProc(Fraction(1, 3)).as_quad() * RationalProc(Fraction(3, 1)).as_quad()
v1 = p_thales.compare(RationalProc(Fraction(1, 1)))
# Float32 pixel projection at 48 deg
c48_32 = f32(math.cos(math.radians(48.0)))
x_proj = f32(f32(1.0 / 3.0) * c48_32)
x_back = f32(f32(x_proj / c48_32) * 3.0)
results.append(("1. Thales (1/3)*3 == 1 @ 48deg", v1.verdict, v1.reason, f"f32={x_back!r} (err={x_back-1.0:.2e}, ==1? {x_back==1.0})"))

# 2. Compass Transfer Round-Trip: (1/3 + 1/7) - 1/7 == 1/3
q_1_3 = RationalProc(Fraction(1, 3)).as_quad()
q_1_7 = RationalProc(Fraction(1, 7)).as_quad()
v2 = ((q_1_3 + q_1_7) - q_1_7).compare(q_1_3)
r32 = f32(f32(f32(1.0/3.0) + f32(1.0/7.0)) - f32(1.0/7.0))
r64 = (1.0/3.0 + 1.0/7.0) - 1.0/7.0
results.append(("2. Compass (1/3+1/7)-1/7 == 1/3", v2.verdict, v2.reason, f"f32 err={r32-f32(1/3):.2e} | f64 err={r64-1/3:.2e}"))

# 3. Euclid VI.13 Surd Identity: (sqrt(8))^2 == 8
s8 = QuadFieldProc.from_sqrt(Fraction(8, 1))
v3 = (s8 * s8).compare(RationalProc(Fraction(8, 1)))
sq64 = math.sqrt(8.0) ** 2
results.append(("3. Surd (sqrt(8))^2 == 8", v3.verdict, v3.reason, f"f64={sq64!r} (==8.0? {sq64==8.0})"))

# 4. Ramanujan Denesting: sqrt(3 + 2*sqrt(2)) == 1 + sqrt(2)
den = NestedSqrtProc.build(QuadFieldProc(Fraction(3), Fraction(2), 2))
one_s2 = MultiRadicalProc({1: Fraction(1), 2: Fraction(1)})
v4 = den.compare(one_s2)
lhs64 = math.sqrt(3.0 + 2.0 * math.sqrt(2.0))
rhs64 = 1.0 + math.sqrt(2.0)
results.append(("4. Denest sqrt(3+2*sqrt(2)) == 1+sqrt(2)", v4.verdict, v4.reason, f"f64 diff={lhs64-rhs64:.2e} (==? {lhs64==rhs64})"))

# 5. Multi-Radical Conjugate Inverse: (1+s2+s3) * 1/(1+s2+s3) == 1
mr = MultiRadicalProc({1: Fraction(1), 2: Fraction(1), 3: Fraction(1)})
v5 = (mr * mr.inverse()).compare(MultiRadicalProc.from_rational(Fraction(1)))
mr32 = f32(f32(1.0 + f32(math.sqrt(2.0))) + f32(math.sqrt(3.0)))
inv32 = f32(mr32 * f32(1.0 / mr32))
results.append(("5. MultiRadical (1+s2+s3)*inv == 1", v5.verdict, v5.reason, f"f32={inv32!r} (==1? {inv32==1.0})"))

# 6. ApproximateInput [1.41, 1.42] vs sqrt(2)
drag = ApproxInputProc(Fraction(141, 100), Fraction(142, 100), "canvas_drag_1px")
v6 = drag.compare(QuadFieldProc.from_sqrt(Fraction(2, 1)))
results.append(("6. ApproxInput [1.41,1.42] vs sqrt(2)", v6.verdict, v6.reason, f"naive midpoint 1.415==sqrt(2)? {1.415 == math.sqrt(2.0)}"))

for name, verd, reason, track_b in results:
    print(f"{name}\n  Track A (Process): {verd} ({reason})\n  Track B (Float)  : {track_b}")

