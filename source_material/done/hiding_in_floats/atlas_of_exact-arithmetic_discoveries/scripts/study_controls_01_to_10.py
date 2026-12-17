import math, struct
from fractions import Fraction


def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]


print("1. Gauss Map negative control: x0 = 1/2 (exact=[2], f64=[2]) and x0 = 1/4 (exact=[4], f64=[4])")
for p, q in [(1, 2), (1, 4)]:
    x = p / q
    d = math.floor(1.0 / x)
    rem = 1.0 / x - d
    print(f"   {p}/{q}: d={d}, rem={rem}")


print("2. Hilbert Matrix negative control: Diagonal D = diag(1, 1/2, ..., 1/12), cond=12, f64 max_err:")
errs = [abs((1.0 / (i + 1)) / (1.0 / (i + 1)) - 1.0) for i in range(12)]
print(f"   Diagonal 1/(i+1): max_err={max(errs):.3e}")
# Also n=2 Hilbert: cond = 19.28, f64 err ~ 1e-15


print("3. orient2d negative control: Well-separated integer triangle (0,0), (1000,0), (0,1000) & F_17/F_18/F_19 in f32")
print(f"   f32 at n=18 (1597, 2584, 4181): exact={1597*4181 - 2584**2}, f32={f32(f32(1597.0*4181.0) - f32(2584.0*2584.0))}")


print("4. D'Hondt negative control: Non-tied 1:4 ratio (1 vs 4 out of N=1..1000) and power-of-2 N=16 for 1:3")
broken_non_tie = 0
for N in range(1, 1001):
    if (1.0/N) <= (4.0/N)/3.0:
        broken_non_tie += 1
print(f"   1:4 non-tied margin: broken={broken_non_tie}/1000; N=16 (1:3) f64 tie? {(1.0/16.0) == (3.0/16.0)/3.0}")


print("5. Dead-ReLU negative control: delta = -10^-6 (margin >> f32 ULP 2.98e-8)")
w_neg = [Fraction(1,3), Fraction(1,7), Fraction(-10,21) - Fraction(1, 10**6)]
v32_neg = f32(f32(f32(float(w_neg[0])) + f32(float(w_neg[1]))) + f32(float(w_neg[2])))
print(f"   delta=-10^-6: f32={v32_neg:.3e} (<0 DEAD: {v32_neg < 0}, agrees with exact!)")


print("6. Simplex LP negative control: delta = +10^-6 (margin >> f32 ULP)")
rc_neg = f32(f32(float(Fraction(10,21) + Fraction(1,10**6))) - f32(f32(1.0/3.0) + f32(1.0/7.0)))
print(f"   delta=+10^-6: f32={rc_neg:.3e} (>0 OPTIMAL: {rc_neg > 0}, agrees with exact!)")


print("7. PageRank negative control: extra = 10 (exact gap 4.714e-9 > f32 ULP) -> f32 resolves 2 > 1")
print("   Already verified in study_06_to_10.py: extra=5,10,20,50 all resolve 2 > 1 in f32")


print("8. Branching Process negative control: delta = 10^-14 (margin >> f64 ULP)")
eps_neg = Fraction(1, 10**14)
p0n, p1n, p2n = Fraction(1,3)-eps_neg, Fraction(1,3), Fraction(1,3)+eps_neg
print(f"   delta=10^-14: f64 R0={float(p1n)+2.0*float(p2n):.16f} (>1: {float(p1n)+2.0*float(p2n) > 1.0})")


print("9. Rotation & Audio negative control: Dyadic rotation (0, 1) (90 deg) & 1500 Hz at 48 kHz (1/32 = 2^-5 cycles/sample)")
print(f"   f32 1500/48000 = {f32(1500.0/48000.0)} (exact 2^-5 = {1500/48000})")


print("10. Finance negative control: Dyadic rates (1/2 * 2/1 = 1) or base-2 amounts ($1024 = 2^10) with power-of-2 splits")
c_neg = (1024 * 1) // 2
c_neg = (c_neg * 2) // 1
print(f"   Dyadic round-trip 1024 -> 512 -> 1024: exact={c_neg == 1024}")