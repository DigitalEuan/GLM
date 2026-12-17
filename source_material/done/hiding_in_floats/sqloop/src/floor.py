"""What can actually be PROVEN about the lowest possible score for n = 1..N?

    python3 -I src/floor.py [--table TABLE.json]

Facts used, each a lower bound on s(n), the best side for n unit squares:
  * area: s(n) >= sqrt(n)                       (strict for non-squares)
  * monotonicity: s(n) >= s(n-1)
  * s(k^2 - 1) = k                              (arXiv 2609.37410, Corollary 1.2; preprint)
  * s(n) >= 1/2 + sqrt(n - floor(sqrt n) + 1/4)  for non-square n >= 8   (same, Corollary 6.2)
  * classical small cases s(2)=2, s(5)=2+1/sqrt2, s(6)=3, s(10)=3+1/sqrt2
The older, stronger statements of Nagamochi (2005), including s(k^2-2)=k, are NOT
used: the same preprint reports that the published proof is incomplete.
"""
import math

KNOWN = {2: 2.0, 5: 2 + math.sqrt(0.5), 6: 3.0, 10: 3 + math.sqrt(0.5)}


def lower(N):
    lb, prev = {}, 0.0
    for n in range(1, N + 1):
        r = math.isqrt(n)
        v = math.sqrt(n)
        if r * r != n and n >= 8:
            v = max(v, 0.5 + math.sqrt(n - r + 0.25))
        q = math.isqrt(n + 1)
        if q * q == n + 1 and q >= 2:
            v = max(v, float(q))
        v = max(v, KNOWN.get(n, 0.0), prev)
        lb[n] = prev = v
    return lb


if __name__ == "__main__":
    for N in (1000, 2000, 10000, 100000, 1000000):
        lb = lower(N)
        total = sum(lb[n] / math.sqrt(n) - 1 for n in range(1, N + 1))
        grid = sum(math.ceil(math.sqrt(n) - 1e-12) / math.sqrt(n) - 1 for n in range(1, N + 1))
        print("n = 1..%-8d proven floor %10.4f      plain grid %10.4f" % (N, total, grid))
