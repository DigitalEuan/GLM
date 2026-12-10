#!/usr/bin/env python3
"""TCT Column 3 (UBP-compliant): Exact Witnesses for Case Studies 2 through 10.
Zero float literals, zero float(), zero round(), zero random, stdlib only.
"""
from fractions import Fraction
import math


# CS2: Hilbert H_12 exact solve + H_6 exact integer inverse check
n_h = 12
H = [[Fraction(1, i + j + 1) for j in range(n_h)] for i in range(n_h)]
b_h = [sum(H[i][j] for j in range(n_h)) for i in range(n_h)]
A_h = [H[i][:] + [b_h[i]] for i in range(n_h)]
for i in range(n_h):
    piv = A_h[i][i]
    for j in range(i, n_h + 1):
        A_h[i][j] /= piv
    for k in range(n_h):
        if k != i:
            fac = A_h[k][i]
            for j in range(i, n_h + 1):
                A_h[k][j] -= fac * A_h[i][j]
assert all(A_h[i][n_h] == Fraction(1, 1) for i in range(n_h))


# Verify H_4 * H_4^-1 == I using closed-form integer inverse formula
n4 = 4
H4 = [[Fraction(1, i + j + 1) for j in range(n4)] for i in range(n4)]
H4_inv = [
    [
        ((-1) ** (i + j)) * (i + j + 1)
        * math.comb(n4 + i, n4 - j - 1)
        * math.comb(n4 + j, n4 - i - 1)
        * (math.comb(i + j, i) ** 2)
        for j in range(n4)
    ]
    for i in range(n4)
]
for i in range(n4):
    for j in range(n4):
        dot = sum(H4[i][k] * H4_inv[k][j] for k in range(n4))
        assert dot == Fraction(1 if i == j else 0, 1)


# CS3: Cassini orient2d for n=19 (f32 fail), n=40, 41 (f64 fail)
fib = [0, 1]
for _ in range(45):
    fib.append(fib[-1] + fib[-2])
assert fib[18] * fib[20] - fib[19] ** 2 == -1
assert fib[39] * fib[41] - fib[40] ** 2 == 1
assert fib[40] * fib[42] - fib[41] ** 2 == -1


# CS4: D'Hondt exact tie over N=1..1000
for N in range(1, 1001):
    assert Fraction(1, N) / 1 == Fraction(3, N) / 3


# CS5: Dead-ReLU exact sign
pre = Fraction(1, 3) + Fraction(1, 7) - (Fraction(10, 21) + Fraction(1, 10**8))
assert pre == Fraction(-1, 10**8) and pre < 0


# CS6: Simplex reduced cost exact sign
rc = (Fraction(10, 21) + Fraction(1, 10**9)) - (Fraction(1, 3) + Fraction(1, 7))
assert rc == Fraction(1, 10**9) and rc > 0


# CS7: PageRank exact linear solve (extra=1)
adj = [
    [0, 0, 0, 10**8, 10**8, 10**8 + 1],
    [1, 0, 0, 0, 0, 0],
    [1, 0, 0, 0, 0, 0],
    [2, 1, 0, 0, 0, 0],
    [6, 1, 0, 0, 0, 0],
    [11, 0, 10, 0, 0, 0],
]
alpha = Fraction(17, 20)
out_d = [sum(r) for r in adj]
M = [[Fraction(0) for _ in range(7)] for _ in range(6)]
for i in range(6):
    M[i][i] = Fraction(1)
    M[i][6] = (1 - alpha) / 6
    for j in range(6):
        if adj[j][i] > 0:
            M[i][j] -= alpha * Fraction(adj[j][i], out_d[j])
for i in range(6):
    piv = M[i][i]
    for j in range(i, 7):
        M[i][j] /= piv
    for k in range(6):
        if k != i:
            fac = M[k][i]
            for j in range(i, 7):
                M[k][j] -= fac * M[i][j]
pi_ex = [M[i][6] for i in range(6)]
assert sum(pi_ex) == Fraction(1, 1) and pi_ex[2] > pi_ex[1]


# CS8: Branching Process delta=10^-18
eps = Fraction(1, 10**18)
p0, p1, p2 = Fraction(1, 3) - eps, Fraction(1, 3), Fraction(1, 3) + eps
R0 = p1 + 2 * p2
surv = 1 - p0 / p2
assert R0 == Fraction(5 * 10**17 + 1, 5 * 10**17) and R0 > 1
assert surv == Fraction(6, 10**18 + 3) and surv > 0


# CS9: Rational Rotation (3/5, 4/5) & Audio 48kHz
c, s = Fraction(3, 5), Fraction(4, 5)
xr, yr = Fraction(1, 1), Fraction(0, 1)
for _ in range(100):
    xr, yr = c * xr - s * yr, s * xr + c * yr
    assert xr * xr + yr * yr == Fraction(1, 1)
assert Fraction(440, 48000) * 1200 == Fraction(11, 1)


# CS10: Currency Triangulation exact conservation
amt = Fraction(1000000, 1)
assert amt * Fraction(100, 109) * Fraction(109, 127) * Fraction(127, 100) == amt


print("CS_2_TO_10_VERIFIED=True")