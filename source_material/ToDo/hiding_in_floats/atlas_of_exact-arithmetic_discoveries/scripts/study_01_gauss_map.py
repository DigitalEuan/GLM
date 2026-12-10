import math, struct
from decimal import Decimal, getcontext
from fractions import Fraction


def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]


def fib(n):
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def gauss_exact(p, q):
    digits = []
    while p != 0:
        d = q // p
        digits.append(d)
        p, q = q % p, p
    return digits


def gauss_f64(x, max_steps=60):
    digits = []
    for _ in range(max_steps):
        if x == 0.0:
            break
        inv = 1.0 / x
        d = math.floor(inv)
        digits.append(d)
        x = inv - d
    return digits


def gauss_f32(x, max_steps=60):
    x = f32(x)
    digits = []
    for _ in range(max_steps):
        if x == 0.0:
            break
        inv = f32(1.0 / x)
        d = math.floor(inv)
        digits.append(d)
        x = f32(inv - f32(float(d)))
    return digits


def gauss_dec(p, q, prec, max_steps=60):
    getcontext().prec = prec
    x = Decimal(p) / Decimal(q)
    digits = []
    for _ in range(max_steps):
        if x == 0:
            break
        inv = Decimal(1) / x
        d = int(inv)
        digits.append(d)
        x = inv - Decimal(d)
    return digits


print("=== PRIMARY WITNESS: F_31 / F_32 ===")
p31, q32 = fib(31), fib(32)
print(f"F_31 = {p31}, F_32 = {q32}")
ex = gauss_exact(p31, q32)
print(f"Exact CF length={len(ex)}, all 1s except last 2? {ex == [1]*29 + [2]}")
print(f"Exact digits: {ex}")
f64_d = gauss_f64(p31 / q32, 45)
print(f"f64 (45 steps): {f64_d}")
f32_d = gauss_f32(p31 / q32, 25)
print(f"f32 (25 steps): {f32_d}")
d25_d = gauss_dec(p31, q32, 25, 45)
print(f"dec25 (45 steps): {d25_d} (len={len(d25_d)})")
d50_d = gauss_dec(p31, q32, 50, 45)
print(f"dec50 (45 steps): {d50_d} (len={len(d50_d)})")


print("\n=== DYADIC CONTROL: 5/8 ===")
print("Exact 5/8:", gauss_exact(5, 8))
print("f32 5/8:", gauss_f32(5/8, 20))
print("f64 5/8:", gauss_f64(5/8, 20))


print("\n=== SCALING LAW: F_n / F_{n+1} FOR n = 5..45 ===")
for name, fn in [
    ("f32", lambda p, q: gauss_f32(p/q, 100)),
    ("f64", lambda p, q: gauss_f64(p/q, 100)),
    ("dec25", lambda p, q: gauss_dec(p, q, 25, 100)),
    ("dec50", lambda p, q: gauss_dec(p, q, 50, 100)),
]:
    first_fail = None
    for n in range(4, 65):
        p, q = fib(n), fib(n+1)
        ex_n = gauss_exact(p, q)
        got = fn(p, q)
        if got != ex_n:
            first_fail = (n, p, q, len(ex_n), got[:len(ex_n)+3])
            break
    print(f"{name:6s} first fails at n={first_fail[0]} (F_{first_fail[0]}/F_{first_fail[0]+1} = {first_fail[1]}/{first_fail[2]}), exact len={first_fail[3]}, got prefix={first_fail[4][-5:]}")