import math, struct
from decimal import Decimal, getcontext
from fractions import Fraction


def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]


print("================ CASE STUDY 11: DIFFERENTIAL PRIVACY (MIRONOV) ================")
# Demonstrate IEEE-754 float64 non-uniform spacing & zero-probability hole!
# In float64, adding a float64 Laplace sample Z to f(D)=0 vs f(D')=1:
# Near 0, float64 spacing is ~2^-53; near 1, float64 spacing is 2^-52 (2x coarser!),
# and near 2^20, spacing is 2^-32!
# Even more directly: take U = k * 2^-53 in (0, 1]. For f(D) = 0 and f(D') = 1,
# if y = 0 + Z_f64 is an odd multiple of 2^-53 near 0.5? No, near 1.0 + 2^-53:
# 1.0 + 2^-53 rounds to 1.0 in float64!
# So for f(D) = 0, y = 2^-53 is achievable (if Z = 2^-53).
# For f(D') = 1, y' = 1.0 + Z = 2^-53 requires Z = -1.0 + 2^-53, which IS representable,
# Wait: what about y = 1.0 + 2^-53? In float64, 1.0 + 2^-53 == 1.0!
# More dramatically: take y = 1000.0 + 2^-45 (representable? ulp(1000) = 2^-43!).
# For f(D) = 0, Z = 1000.0 + 2^-43? No, for f(D)=0, Z can be 0.0 + 2^-53 (fine),
# for f(D')=1000.0, 1000.0 + Z CANNOT hit any value with granularity finer than 2^-43!
# Let's check exact ULP at 0.5, 1.0, 1024.0, and check the discrete probability of hitting
# exact 1.0 + 2^-52 vs 1.0 + 2^-53!
u_vals = [1.0, 1.0 + 2**-52, 1.0 + 2**-53]
print("f64 1.0 + 2^-53 == 1.0?", (1.0 + 2**-53) == 1.0)
# Count distinct float64 values in [0, 1) vs [1, 2) vs [1024, 1025):
# In [1, 2): 2^52 floats. In [0.5, 1): 2^52 floats (2x denser!).
# In [0.25, 0.5): 2^52 floats (4x denser!).
# In [0, 1): ~ 1022 * 2^52 floats!
# So if f(D) = 0 and Z is in [0, 1), there are ~1022 * 2^52 possible outputs,
# whereas if f(D') = 1024, in [1024, 1025) there are ONLY 2^42 possible outputs!
# That means 99.9999999% of outputs in [1024, 1025) from f(D)=0 have ZERO probability under f(D')=1024!
# Let's verify with a concrete 1-line witness: y = 1024.0 + 2^-43? Wait: ulp(1024.0) = 2^-42!
print("ulp(1.0) =", math.ulp(1.0), "ulp(1024.0) =", math.ulp(1024.0))
y_witness = 1024.0 + 2**-43 # rounds to 1024.0!
# Wait: if f(D) = 0, Z = 1024.0 + 2^-43 is NOT representable either;
# What IS representable when f(D)=0.5 vs f(D')=0.0?
# For f(D) = 0.0, y = 0.5 + 2^-53 IS representable (ulp(0.5) = 2^-53)!
# For f(D') = 1.0, can 1.0 + Z EVER equal 0.5 + 2^-53?
# Yes, if Z = -0.5 + 2^-53 (representable!).
# Wait: what if f(D) = 0.0 and y = 2^-53, vs f(D') = 1.0?
# For f(D') = 1.0, 1.0 + Z = 2^-53 => Z = -1.0 + 2^-53 -> NOT representable! Because ulp(-1.0) = 2^-52 (or 2^-53 below 1.0: -1.0 + 2^-53 IS representable, -1.0 - 2^-53 is NOT!).
# AHA! For f(D') = 1.0, y = 2.0 + 2^-52? No: for f(D') = -1.0, -1.0 + Z = 2^-53 => Z = 1.0 + 2^-53 -> NOT representable!
print("Can 1.0 + 2^-53 exist as Z in f64?", (1.0 + 2**-53) != 1.0)
print("Can -1.0 + (1.0 + 2^-53) reach 2^-53? No, Z rounds to 1.0, so -1.0 + Z = 0.0!")
# Test exact integer Discrete Laplace (Snapping / Geometric ratio) check:
# Ratio P(k | D=0) / P(k | D'=1) = exp(-eps * |k|) / exp(-eps * |k-1|) <= exp(eps)


print("\n================ CASE STUDY 12: QUANTUM GATE FIDELITY (Q[i]) ================")
# Unitary U = (1/5) * [[3, 4i], [4i, 3]] -> U^dagger U = I identically!
# Apply U^n then (U^dagger)^n for n = 100000 in float32 vs exact Q[i]
# Initial state |psi> = (1, 0)
a32, b32 = (f32(1.0), f32(0.0)), (f32(0.0), f32(0.0)) # (re, im)
c32, s32 = f32(3.0 / 5.0), f32(4.0 / 5.0)
for _ in range(10000):
    # U * (a, b): a' = c*a + i*s*b = (c*a_re - s*b_im, c*a_im + s*b_re)
    na_re = f32(f32(c32 * a32[0]) - f32(s32 * b32[1]))
    na_im = f32(f32(c32 * a32[1]) + f32(s32 * b32[0]))
    nb_re = f32(f32(c32 * b32[0]) - f32(s32 * a32[1]))
    nb_im = f32(f32(c32 * b32[1]) + f32(s32 * a32[0]))
    a32, b32 = (na_re, na_im), (nb_re, nb_im)
norm_sq_f32 = a32[0]**2 + a32[1]**2 + b32[0]**2 + b32[1]**2
print(f"Quantum U^10000 in f32: norm^2 = {norm_sq_f32:.6f} (exact = 1)")


# Also check destructive interference: apply U then U^dagger 1000 times
# Even simpler: H_rot^4 = I? No, U * U^dagger = I!


print("\n================ CASE STUDY 13: RATIONAL POLYGON BILLIARD ================")
# Unit square [0, 1]^2, start (x0, y0) = (1/7, 2/7), velocity (vx, vy) = (5, 3) (slope 3/5)
# Unfolded time T = 1.0 -> x = (1/7 + 5) = 36/7 -> folded (mod 2: 36/7 mod 2 = 8/7 -> 2 - 8/7 = 6/7)
# Period on torus [0, 2]^2 is T = 2 (since vx=5, vy=3 are integers, at t=2, dx=10, dy=6, both even!)
# Let's simulate 1000 periods (t = 2000) in float32 vs float64 vs exact!
def billiard_fold(u):
    u = u % 2.0
    return u if u <= 1.0 else 2.0 - u


# Step-by-step wall collision in f32 vs f64
x64, y64 = 1.0/7.0, 2.0/7.0
vx64, vy64 = 5.0/7.0, 3.0/7.0 # 1/7th unit time step -> exact period = 14 steps!
for step in range(14 * 1000): # 1000 exact periods
    x64 = x64 + vx64
    while x64 > 1.0 or x64 < 0.0:
        if x64 > 1.0: x64 = 2.0 - x64; vx64 = -vx64
        if x64 < 0.0: x64 = -x64; vx64 = -vx64
    y64 = y64 + vy64
    while y64 > 1.0 or y64 < 0.0:
        if y64 > 1.0: y64 = 2.0 - y64; vy64 = -vy64
        if y64 < 0.0: y64 = -y64; vy64 = -vy64
err_b64 = math.hypot(x64 - 1.0/7.0, y64 - 2.0/7.0)
print(f"Billiard after 1,000 exact periods (14,000 steps): exact err=0, f64 err={err_b64:.3e}")


x32, y32 = f32(1.0/7.0), f32(2.0/7.0)
vx32, vy32 = f32(5.0/7.0), f32(3.0/7.0)
for step in range(14 * 1000):
    x32 = f32(x32 + vx32)
    while x32 > 1.0 or x32 < 0.0:
        if x32 > 1.0: x32 = f32(2.0 - x32); vx32 = f32(-vx32)
        if x32 < 0.0: x32 = f32(-x32); vx32 = f32(-vx32)
    y32 = f32(y32 + vy32)
    while y32 > 1.0 or y32 < 0.0:
        if y32 > 1.0: y32 = f32(2.0 - y32); vy32 = f32(-vy32)
        if y32 < 0.0: y32 = f32(-y32); vy32 = f32(-vy32)
err_b32 = math.hypot(x32 - 1.0/7.0, y32 - 2.0/7.0)
print(f"Billiard after 1,000 exact periods (14,000 steps): f32 err={err_b32:.3e} (pos=({x32:.4f}, {y32:.4f}) vs exact (0.1429, 0.2857))")


print("\n================ CASE STUDY 14: LORENZ-63 RATIONAL RK4 ================")
# sigma=10, rho=28, beta=8/3, h=1/100, IC=(1, 1, 1)
# Compare exact Fraction RK4 for 6 steps (check denominator bit-length growth!)
# and compare f32 vs f64 wing-sign flip (x > 0 vs x < 0) over 2,000 steps!
def lorenz_rhs(s, sigma, rho, beta):
    x, y, z = s
    return (sigma * (y - x), x * (rho - z) - y, x * y - beta * z)


def rk4_step(s, h, sigma, rho, beta):
    k1 = lorenz_rhs(s, sigma, rho, beta)
    k2 = lorenz_rhs(tuple(s[i] + h * k1[i] / 2 for i in range(3)), sigma, rho, beta)
    k3 = lorenz_rhs(tuple(s[i] + h * k2[i] / 2 for i in range(3)), sigma, rho, beta)
    k4 = lorenz_rhs(tuple(s[i] + h * k3[i] for i in range(3)), sigma, rho, beta)
    return tuple(s[i] + (h / 6) * (k1[i] + 2*k2[i] + 2*k3[i] + k4[i]) for i in range(3))


s_ex = (Fraction(1), Fraction(1), Fraction(1))
h_ex = Fraction(1, 100)
sig_ex, rho_ex, bet_ex = Fraction(10), Fraction(28), Fraction(8, 3)
bits = []
for step in range(1, 6):
    s_ex = rk4_step(s_ex, h_ex, sig_ex, rho_ex, bet_ex)
    bits.append(s_ex[0].denominator.bit_length())
print(f"Lorenz-63 exact RK4 denominator bit-lengths (steps 1..5): {bits}")


# Compare f32 vs f64 vs dec50 over 2000 steps for wing flip!
s64 = (1.0, 1.0, 1.0)
s32 = (f32(1.0), f32(1.0), f32(1.0))
getcontext().prec = 50
s50 = (Decimal(1), Decimal(1), Decimal(1))
h50, sig50, rho50, bet50 = Decimal(1)/Decimal(100), Decimal(10), Decimal(28), Decimal(8)/Decimal(3)


first_wing_flip_32_64 = None
first_wing_flip_64_50 = None
for step in range(1, 2501):
    s64 = rk4_step(s64, 0.01, 10.0, 28.0, 8.0/3.0)
    # f32
    def l32(s):
        x, y, z = s
        return (f32(10.0*f32(y-x)), f32(f32(x*f32(28.0-z))-y), f32(f32(x*y)-f32(f32(8.0/3.0)*z)))
    k1 = l32(s32)
    k2 = l32(tuple(f32(s32[i] + f32(0.005*k1[i])) for i in range(3)))
    k3 = l32(tuple(f32(s32[i] + f32(0.005*k2[i])) for i in range(3)))
    k4 = l32(tuple(f32(s32[i] + f32(0.01*k3[i])) for i in range(3)))
    s32 = tuple(f32(s32[i] + f32(f32(0.01/6.0)*f32(k1[i] + f32(2.0*k2[i]) + f32(2.0*k3[i]) + k4[i]))) for i in range(3))
    s50 = rk4_step(s50, h50, sig50, rho50, bet50)
    if first_wing_flip_32_64 is None and (s32[0] > 0) != (s64[0] > 0):
        first_wing_flip_32_64 = (step, s32[0], s64[0])
    if first_wing_flip_64_50 is None and (s64[0] > 0) != (s50[0] > 0):
        first_wing_flip_64_50 = (step, s64[0], float(s50[0]))


print(f"Lorenz-63 first wing flip (f32 vs f64): {first_wing_flip_32_64}")
print(f"Lorenz-63 first wing flip (f64 vs dec50): {first_wing_flip_64_50}")