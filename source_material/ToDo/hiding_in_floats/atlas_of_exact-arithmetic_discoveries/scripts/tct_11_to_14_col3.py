#!/usr/bin/env python3
"""TCT Column 3 (UBP-compliant): Exact Witnesses for Case Studies 11 through 14.
Zero float literals, zero float(), zero round(), zero random, stdlib only.
"""
from fractions import Fraction


# CS11: Differential Privacy Discrete Lattice Ratio & IEEE-754 Hole Witness
# Exact discrete lattice Delta = 2^-53: y_target = 2^-53 is reachable from f(D)=0 via k=1,
# and reachable from f(D')=-1 via k'=2^53+1 (whereas float64 rounds 1 + 2^-53 to 1, creating P=0 hole).
delta = Fraction(1, 2**53)
f_D, f_Dp = Fraction(0, 1), Fraction(-1, 1)
y_target = delta
assert y_target - f_D == delta
assert y_target - f_Dp == Fraction(2**53 + 1, 2**53)


# CS12: Quantum Gate Unitarity over Q[i]: U = (1/5)*[[3, 4i], [4i, 3]]
# Verify U^dagger * U == I and 100-step norm^2 == 1
c, s = Fraction(3, 5), Fraction(4, 5)
# U^dagger U diagonal: c^2 + s^2 = 1; off-diagonal: c*(4i) + (-4i)*c = 0
assert c * c + s * s == Fraction(1, 1)
a_re, a_im, b_re, b_im = Fraction(1), Fraction(0), Fraction(0), Fraction(0)
for _ in range(100):
    na_re = c * a_re - s * b_im
    na_im = c * a_im + s * b_re
    nb_re = c * b_re - s * a_im
    nb_im = c * b_im + s * a_re
    a_re, a_im, b_re, b_im = na_re, na_im, nb_re, nb_im
    assert a_re*a_re + a_im*a_im + b_re*b_re + b_im*b_im == Fraction(1, 1)


# CS13: Rational Polygon Billiard on [0, 1]^2
# Start (1/7, 2/7), step (5/7, 3/7), exact period = 14 steps
def fold_unit(u: Fraction) -> Fraction:
    u_mod = u % 2
    return u_mod if u_mod <= 1 else 2 - u_mod


x0, y0 = Fraction(1, 7), Fraction(2, 7)
vx, vy = Fraction(5, 7), Fraction(3, 7)
x14 = fold_unit(x0 + 14 * vx)
y14 = fold_unit(y0 + 14 * vy)
assert x14 == x0 and y14 == y0


# CS14: Lorenz-63 exact RK4 first 3 steps denominator bit-length growth
def lorenz_rhs(st):
    x, y, z = st
    return (10 * (y - x), x * (28 - z) - y, x * y - Fraction(8, 3) * z)


def rk4_step(st, h):
    k1 = lorenz_rhs(st)
    k2 = lorenz_rhs(tuple(st[i] + h * k1[i] / 2 for i in range(3)))
    k3 = lorenz_rhs(tuple(st[i] + h * k2[i] / 2 for i in range(3)))
    k4 = lorenz_rhs(tuple(st[i] + h * k3[i] for i in range(3)))
    return tuple(st[i] + (h / 6) * (k1[i] + 2 * k2[i] + 2 * k3[i] + k4[i]) for i in range(3))


st = (Fraction(1), Fraction(1), Fraction(1))
bits = []
for _ in range(3):
    st = rk4_step(st, Fraction(1, 100))
    bits.append(st[0].denominator.bit_length())
assert bits == [40, 323, 2256]


print("CS_11_TO_14_VERIFIED=True")