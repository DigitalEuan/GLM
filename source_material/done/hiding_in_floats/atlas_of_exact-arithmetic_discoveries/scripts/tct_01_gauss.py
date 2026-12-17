#!/usr/bin/env python3
"""TCT Column 3 (UBP-compliant): Gauss Map Continued Fraction Termination.
Two independent derivation paths:
  Path A: Exact Fraction Gauss map T(x) = 1/x - floor(1/x)
  Path B: Pure integer Euclidean algorithm + backward convergent reconstruction
"""
from fractions import Fraction


def fib_pair(n: int):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a, b


# 1. Witness F_31 / F_32
p31, q32 = fib_pair(31)
assert p31 == 1346269 and q32 == 2178309


# Path A: Fraction Gauss map
x = Fraction(p31, q32)
cf_a = []
while x != 0:
    inv = Fraction(1, 1) / x
    d = inv.numerator // inv.denominator
    cf_a.append(d)
    x = inv - d


# Path B: Pure integer Euclidean algorithm
p, q = p31, q32
cf_b = []
while p != 0:
    cf_b.append(q // p)
    p, q = q % p, p


assert cf_a == cf_b
assert len(cf_a) == 30
assert cf_a == [1] * 29 + [2]


# Backward reconstruction check from cf_a
num, den = 1, cf_a[-1]
for d in reversed(cf_a[:-1]):
    num, den = den, d * den + num
assert Fraction(num, den) == Fraction(p31, q32)


# 2. Small witnesses: 3/4 -> [1, 3], 5/8 -> [1, 1, 1, 2]
for p0, q0, expected in [(3, 4, [1, 3]), (5, 8, [1, 1, 1, 2])]:
    xr = Fraction(p0, q0)
    got = []
    while xr != 0:
        inv = Fraction(1, 1) / xr
        d = inv.numerator // inv.denominator
        got.append(d)
        xr = inv - d
    assert got == expected


print(f"GAUSS_F31_F32_STEPS={len(cf_a)}")
print("GAUSS_VERIFIED=True")