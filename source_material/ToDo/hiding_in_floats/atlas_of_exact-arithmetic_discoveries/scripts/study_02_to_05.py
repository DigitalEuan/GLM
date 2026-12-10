import math, struct
from decimal import Decimal, getcontext
from fractions import Fraction


def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]


print("================ CASE STUDY 2: HILBERT MATRIX ================")
def solve_hilbert_f64(n):
    A = [[1.0 / (i + j + 1) for j in range(n)] + [sum(1.0 / (i + j + 1) for j in range(n))] for i in range(n)]
    for i in range(n):
        piv = A[i][i]
        for j in range(i, n + 1):
            A[i][j] /= piv
        for k in range(n):
            if k != i:
                fac = A[k][i]
                for j in range(i, n + 1):
                    A[k][j] -= fac * A[i][j]
    return [A[i][n] for i in range(n)]


def solve_hilbert_f32(n):
    A = [[f32(1.0 / (i + j + 1)) for j in range(n)] for i in range(n)]
    for i in range(n):
        s = f32(0.0)
        for j in range(n):
            s = f32(s + A[i][j])
        A[i].append(s)
    for i in range(n):
        piv = A[i][i]
        for j in range(i, n + 1):
            A[i][j] = f32(A[i][j] / piv)
        for k in range(n):
            if k != i:
                fac = A[k][i]
                for j in range(i, n + 1):
                    A[k][j] = f32(A[k][j] - f32(fac * A[i][j]))
    return [A[i][n] for i in range(n)]


for n in [4, 6, 8, 10, 12, 14]:
    x64 = solve_hilbert_f64(n)
    err64 = max(abs(v - 1.0) for v in x64)
    x32 = solve_hilbert_f32(n)
    err32 = max(abs(v - 1.0) for v in x32)
    print(f"n={n:2d}: f32 max_err={err32:.3e} | f64 max_err={err64:.3e} (range [{min(x64):.3f}, {max(x64):.3f}])")


# Max integer entry in H_n^-1
for n in [4, 6, 12]:
    max_inv = 0
    for i in range(1, n + 1):
        for j in range(1, n + 1):
            val = (i + j - 1) * math.comb(n + i - 1, n - j) * math.comb(n + j - 1, n - i) * (math.comb(i + j - 2, i - 1) ** 2)
            if val > max_inv:
                max_inv = val
    print(f"n={n:2d}: max |H_n^-1[i,j]| = {max_inv:,}")


print("\n================ CASE STUDY 3: ORIENT2D CASSINI ================")
fib = [0, 1]
for _ in range(55):
    fib.append(fib[-1] + fib[-2])


first_f32_zero = None
first_f64_zero = None
for n in range(10, 50):
    a, b, c = fib[n-1], fib[n], fib[n+1]
    ex = a * c - b * b
    d32 = f32(f32(f32(float(a)) * f32(float(c))) - f32(f32(float(b)) * f32(float(b))))
    d64 = float(a) * float(c) - float(b) * float(b)
    if first_f32_zero is None and d32 != float(ex):
        first_f32_zero = (n, a, b, c, ex, d32)
    if first_f64_zero is None and d64 != float(ex):
        first_f64_zero = (n, a, b, c, ex, d64)
print("f32 first fails at:", first_f32_zero)
print("f64 first fails at:", first_f64_zero)


print("\n================ CASE STUDY 4: D'HONDT TIE-BREAK ================")
for prec_name, div_fn in [
    ("f32", lambda a, b: f32(float(a) / float(b))),
    ("f64", lambda a, b: float(a) / float(b)),
]:
    a_wins, b_wins, ties = 0, 0, 0
    for N in range(1, 1001):
        q1 = div_fn(1, N)
        s3 = div_fn(3, N)
        q3 = div_fn(s3, 3) if prec_name == "f32" else (s3 / 3.0)
        if q1 > q3: a_wins += 1
        elif q3 > q1: b_wins += 1
        else: ties += 1
    print(f"{prec_name} over N=1..1000: ties={ties}, A_wins={a_wins}, B_wins={b_wins}, broken={(a_wins+b_wins)}/1000 ({(a_wins+b_wins)/10:.1f}%)")


print("\n================ CASE STUDY 5: DEAD-ReLU & SOFTMAX ================")
for exp in [6, 7, 8, 9, 10]:
    w = [Fraction(1, 3), Fraction(1, 7), Fraction(-10, 21) - Fraction(1, 10**exp)]
    ex = sum(w)
    v32 = f32(f32(f32(float(w[0])) + f32(float(w[1]))) + f32(float(w[2])))
    print(f"f32 delta=-10^-{exp}: exact={ex} (DEAD), f32={v32:.3e} (ALIVE? {v32 > 0})")


for exp in [15, 16, 17, 18]:
    w = [Fraction(1, 3), Fraction(1, 7), Fraction(-10, 21) - Fraction(1, 10**exp)]
    ex = sum(w)
    v64 = (float(w[0]) + float(w[1])) + float(w[2])
    print(f"f64 delta=-10^-{exp}: exact={ex} (DEAD), f64={v64:.3e} (ALIVE? {v64 > 0})")


# Softmax underflow
for M in [80, 100, 104, 105]:
    val = f32(math.exp(-M))
    print(f"f32 exp(-{M}) = {val}")
for M in [700, 740, 745, 746]:
    val = math.exp(-M)
    print(f"f64 exp(-{M}) = {val}")