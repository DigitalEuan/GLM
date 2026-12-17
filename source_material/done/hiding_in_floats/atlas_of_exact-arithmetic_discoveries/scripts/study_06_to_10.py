import math, struct
from fractions import Fraction


def f32(x: float) -> float:
    return struct.unpack('!f', struct.pack('!f', x))[0]


print("================ CASE STUDY 6: SIMPLEX LP PIVOT ================")
for exp in [6, 7, 8, 9, 10]:
    rc_ex = (Fraction(10, 21) + Fraction(1, 10**exp)) - (Fraction(1, 3) + Fraction(1, 7))
    rc_f32 = f32(f32(float(Fraction(10, 21) + Fraction(1, 10**exp))) - f32(f32(1.0/3.0) + f32(1.0/7.0)))
    print(f"delta=+10^-{exp}: exact={rc_ex} (>0 OPTIMAL), f32={rc_f32:.3e} (<0 PIVOT? {rc_f32 < 0})")


print("\n================ CASE STUDY 7: PAGERANK ULP COLLAPSE ================")
def exact_pagerank(adj, alpha=Fraction(17, 20)):
    n = len(adj)
    out_deg = [sum(row) for row in adj]
    A = [[Fraction(0) for _ in range(n + 1)] for _ in range(n)]
    for i in range(n):
        A[i][i] = Fraction(1)
        A[i][n] = (1 - alpha) / n
        for j in range(n):
            if adj[j][i] > 0:
                A[i][j] -= alpha * Fraction(adj[j][i], out_deg[j])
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


for extra in [1, 5, 10, 20, 50]:
    adj = [
        [0, 0, 0, 10**8, 10**8, 10**8 + extra],
        [1, 0, 0, 0, 0, 0],
        [1, 0, 0, 0, 0, 0],
        [2, 1, 0, 0, 0, 0],
        [6, 1, 0, 0, 0, 0],
        [11, 0, 10, 0, 0, 0],
    ]
    pr = exact_pagerank(adj)
    out_d = [sum(r) for r in adj]
    pi = [f32(1.0/6)]*6
    for _ in range(200):
        nxt = [f32(0.15/6)]*6
        for j in range(6):
            for i in range(6):
                if adj[j][i] > 0:
                    w = f32(adj[j][i] / out_d[j])
                    nxt[i] = f32(nxt[i] + f32(f32(0.85) * f32(pi[j] * w)))
        pi = nxt
    print(f"extra={extra:2d}: exact(2-1)={float(pr[2]-pr[1]):.3e} | f32: 2>1? {pi[2]>pi[1]}, 2==1? {pi[2]==pi[1]} (diff={pi[2]-pi[1]:.3e})")


print("\n================ CASE STUDY 8: BRANCHING PROCESS R0=1 ================")
eps = Fraction(1, 10**17)
p0, p1, p2 = Fraction(1, 3) - eps, Fraction(1, 3), Fraction(1, 3) + eps
R0_ex = p1 + 2 * p2
q_star_ex = p0 / p2
surv_ex = 1 - q_star_ex
R0_f64 = float(p1) + 2.0 * float(p2)
surv_f64 = 1.0 - (float(p0) / float(p2))
print(f"Exact: R0={R0_ex}, q*={q_star_ex}, survival={surv_ex} (~{float(surv_ex):.3e})")
print(f"f64:   R0={R0_f64}, survival={surv_f64}")


print("\n================ CASE STUDY 9: ROTATION & AUDIO PHASE ================")
c32, s32 = f32(0.6), f32(0.8)
x32, y32 = f32(1.0), f32(0.0)
x64, y64 = 1.0, 0.0
for step in range(1, 1000001):
    x32, y32 = f32(f32(c32*x32) - f32(s32*y32)), f32(f32(s32*x32) + f32(c32*y32))
    x64, y64 = 0.6*x64 - 0.8*y64, 0.8*x64 + 0.6*y64
    if step in (1000, 10000, 100000, 1000000):
        print(f"Rot step {step:7d}: f32 norm^2={x32*x32+y32*y32:.6f} | f64 norm^2={x64*x64+y64*y64:.15f}")


step32 = f32(440.0 / 48000.0)
step64 = 440.0 / 48000.0
ph32, ph64 = f32(0.0), 0.0
for s in range(1, 1200001):
    ph32 = f32(ph32 + step32)
    if ph32 >= 1.0: ph32 = f32(ph32 - 1.0)
    ph64 = (ph64 + step64) % 1.0
    if s in (1200, 48000, 1200000):
        print(f"Audio sample {s:7d}: exact=0 | f32={ph32:.6f} | f64={ph64:.3e}")


print("\n================ CASE STUDY 10: CURRENCY & CENT TRUNCATION ================")
cents = 100_000_000 # $1,000,000.00
for trips in [1, 10, 100, 1000]:
    c = cents
    for _ in range(trips):
        c = (c * 100) // 109
        c = (c * 109) // 127
        c = (c * 127) // 100
    print(f"Trips={trips:4d}: exact={cents} cents | floor-trunc={c} cents (lost={cents - c} cents = ${(cents-c)/100:.2f})")