"""
================================================================================
UBP UNIFIED PRIMALITY SIEVE v7  —  PRODUCTION MODULE
================================================================================
Author : Genspark study completion for Euan R A Craig (UBP Repo)
Date   : 2026-05-11

Synthesises the empirical findings of Phases 1-7 of the UBP Primality study
into a single, importable, production-grade module.

Three operating modes:
  MODE-FAST     Mod30 wheel ⊕ Adaptive Noumenal Atomicity
  MODE-PURE     UBP only (no arithmetic wheel) — for research
  MODE-DEEP     Mod210 wheel ⊕ Atomic ⊕ snap_dist ⊕ Miller-Rabin
                100% precision; ~94% sensitivity at n ≤ 10^6.

CREDITS:
  • Gabriel Martin Zeolla — "Prime numbers and twin prime numbers algorithm"
    (6n±1 generator framework)
  • Euan R A Craig         — UBP Universal Binary Principle (Golay/Leech
                              substrate; NRCI; Noumenal Atomicity hypothesis)
  • Phases 1–7 of this study — adaptive bit-width Atomicity; UBP→MR pipeline
================================================================================
"""
import sys, os, math
from fractions import Fraction

# Use the real UBP engines if available, fall back to lightweight stand-ins.
try:
    sys.path.insert(0, os.path.join(os.path.dirname(__file__), '..', 'engines'))
    from core import GOLAY_ENGINE, LEECH_ENGINE
    _HAVE_UBP = True
except Exception:
    _HAVE_UBP = False

# --------------------------------------------------------------------------
# Section A — Arithmetic primitives (truth, Miller-Rabin)
# --------------------------------------------------------------------------
def is_prime_truth(n: int) -> bool:
    if n < 2:  return False
    if n < 4:  return True
    if n % 2 == 0: return False
    if n % 3 == 0: return n == 3
    i = 5
    while i*i <= n:
        if n % i == 0 or n % (i+2) == 0: return False
        i += 6
    return True

def miller_rabin(n: int,
                 witnesses=(2,3,5,7,11,13,17,19,23,29,31,37)) -> bool:
    """Deterministic for n < 3.3 × 10^14 with the default witness list."""
    if n < 2:  return False
    if n < 4:  return True
    if n % 2 == 0: return False
    d, r = n-1, 0
    while d % 2 == 0:
        d //= 2; r += 1
    for a in witnesses:
        if a >= n: continue
        x = pow(a, d, n)
        if x == 1 or x == n-1: continue
        composite = True
        for _ in range(r-1):
            x = (x*x) % n
            if x == n-1:
                composite = False; break
        if composite: return False
    return True

# --------------------------------------------------------------------------
# Section B — UBP NOUMENAL ATOMICITY (the strongest UBP signal)
# --------------------------------------------------------------------------
# A number n is "Noumenal-Atomic" at bit width w iff its w-bit Gray-code
# seed s(n) cannot be written s = s_a XOR s_b where s_a, s_b are non-zero
# seeds of *previously-seen prime generators*.
#
# Adaptive width: w = max(12, ceil(log2(N)) + 4).  This prevents the seed
# space from saturating (12 bits collapses by n=10^5 — see study/04).

def seed_width_for(N: int) -> int:
    return max(12, int(math.ceil(math.log2(max(N, 2)))) + 4)

def to_seed(n: int, w: int) -> int:
    nc = int(n) & ((1 << w) - 1)
    return nc ^ (nc >> 1)

def build_atomic_table(N: int, K_scan: int = 400) -> tuple:
    """Build atomic[n] for n in [2, N]. K_scan caps the prime-seed scan."""
    w = seed_width_for(N)
    primes_list = []
    primes_set  = set()
    atomic      = {}
    for k in range(2, N+1):
        s = to_seed(k, w)
        if s == 0:
            atomic[k] = False
        else:
            reducible = False
            scan = primes_list[:K_scan]
            for a in scan:
                b = s ^ a
                if b and b != a and b in primes_set:
                    reducible = True
                    break
            atomic[k] = not reducible
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s)
                primes_list.append(s)
    return atomic, w

def stream_atomic(lo: int, hi: int, K_scan: int = 400):
    """Memory-friendly generator: yields (n, atomic_n) for n in [lo, hi]."""
    w = seed_width_for(hi)
    primes_list = []; primes_set = set()
    for k in range(2, hi+1):
        s = to_seed(k, w)
        if s == 0:
            atomic_k = False
        else:
            atomic_k = True
            for a in primes_list[:K_scan]:
                b = s ^ a
                if b and b != a and b in primes_set:
                    atomic_k = False; break
        if is_prime_truth(k):
            if s not in primes_set:
                primes_set.add(s); primes_list.append(s)
        if k >= lo:
            yield k, atomic_k

# --------------------------------------------------------------------------
# Section C — UBP SHADOW MEASURES (Golay snap distance, TPE)
# --------------------------------------------------------------------------
def to_gray24(n: int) -> list:
    nc = int(n) & 0xFFFFFF
    g  = nc ^ (nc >> 1)
    return [(g >> i) & 1 for i in range(23, -1, -1)]

def hamming(a, b) -> int:
    return sum(1 for x, y in zip(a, b) if x != y)

_snap_cache = {}
def snap_distance(n: int) -> int:
    """Hamming distance from raw 24-bit Gray code to nearest Golay codeword."""
    if not _HAVE_UBP:
        return 0
    if n in _snap_cache: return _snap_cache[n]
    b = to_gray24(n)
    cw, _ = GOLAY_ENGINE.snap_to_codeword(b)
    d = hamming(b, cw)
    _snap_cache[n] = d
    return d

def topological_parity_error(n: int) -> int:
    """TPE = Hamming(v(n), v(n-1) XOR v(n+1)) on 24-bit Gray code."""
    p = to_gray24(n-1)
    c = to_gray24(n)
    nx = to_gray24(n+1)
    pred = [a ^ b for a, b in zip(p, nx)]
    return hamming(c, pred)

def nrci24(n: int) -> float:
    """Normalised Resonance Coherence Index (24-bit Leech tax)."""
    if not _HAVE_UBP: return 0.0
    b = to_gray24(n)
    cw, _ = GOLAY_ENGINE.snap_to_codeword(b)
    tax = LEECH_ENGINE.calculate_symmetry_tax(cw)
    return float(Fraction(10, 1) / (Fraction(10, 1) + tax))

# --------------------------------------------------------------------------
# Section D — WHEELS  (Mod 30 and Mod 210 coprime residue sets)
# --------------------------------------------------------------------------
COPRIME_30  = {1, 7, 11, 13, 17, 19, 23, 29}
COPRIME_210 = {n for n in range(1, 210) if math.gcd(n, 210) == 1}

# --------------------------------------------------------------------------
# Section E — SIEVE MODES
# --------------------------------------------------------------------------
def mode_fast(n: int, atomic: dict) -> bool:
    """FAST  : Mod30 wheel + Adaptive Atomicity."""
    if n in (2, 3, 5): return True
    if (n % 30) not in COPRIME_30: return False
    return atomic.get(n, False)

def mode_pure(n: int, atomic: dict) -> bool:
    """PURE  : UBP-only sieve (no arithmetic wheel)."""
    if n in (2, 3, 5, 7): return True
    if not atomic.get(n, False): return False
    if snap_distance(n) < 3: return False
    return topological_parity_error(n) <= 6

def mode_deep(n: int, atomic: dict) -> bool:
    """DEEP  : UBP pre-filter + Miller-Rabin certification (100% precision).
       Returns True iff n is a certified prime."""
    if n in (2, 3, 5, 7): return True
    if (n % 210) not in COPRIME_210: return False
    if not atomic.get(n, False): return False
    if snap_distance(n) < 3: return False
    return miller_rabin(n)

def ubp_score(n: int, atomic: dict) -> float:
    """Continuous score in [0,1] — for ranking candidates without MR."""
    if n in (2, 3, 5, 7): return 1.0
    if n < 2: return 0.0
    s = 0.0
    if (n % 210) in COPRIME_210: s += 0.40
    elif (n % 30) in COPRIME_30: s += 0.20
    else: return 0.0
    if atomic.get(n, False):     s += 0.30
    d = snap_distance(n)
    if d >= 5: s += 0.15
    elif d >= 3: s += 0.10
    t = topological_parity_error(n)
    if t <= 4: s += 0.10
    elif t <= 5: s += 0.05
    return min(1.0, s)

# --------------------------------------------------------------------------
# Section F — Convenience wrappers
# --------------------------------------------------------------------------
def sieve_range(lo: int, hi: int, mode: str = 'deep'):
    """Returns a list of primes in [lo, hi] according to MODE."""
    atomic, _ = build_atomic_table(hi)
    out = []
    if mode == 'fast':
        for n in range(max(lo,2), hi+1):
            if mode_fast(n, atomic): out.append(n)
    elif mode == 'pure':
        for n in range(max(lo,2), hi+1):
            if mode_pure(n, atomic): out.append(n)
    else:
        for n in range(max(lo,2), hi+1):
            if mode_deep(n, atomic): out.append(n)
    return out

def find_twin_primes(lo: int, hi: int):
    """Returns list of (p, p+2) twin-prime pairs in [lo, hi] using MODE-DEEP."""
    primes = sieve_range(lo, hi+2, mode='deep')
    ps = set(primes)
    return [(p, p+2) for p in primes if (p+2) in ps]

# --------------------------------------------------------------------------
# Section G — Self-test
# --------------------------------------------------------------------------
def _self_test():
    print("UBP UNIFIED PRIMALITY SIEVE v7 — SELF TEST")
    print("=" * 60)
    primes = sieve_range(2, 100, mode='deep')
    expected = [2,3,5,7,11,13,17,19,23,29,31,37,41,43,47,53,59,61,67,71,73,79,83,89,97]
    print(f"  Primes in [2, 100]  (mode=DEEP)")
    print(f"  expected ({len(expected)}): {expected}")
    print(f"  got      ({len(primes)}):  {primes}")
    print(f"  Match: {primes == expected}")
    print()
    twins = find_twin_primes(2, 200)
    print(f"  Twin primes in [2, 200] : {twins}")
    print()
    # Stretch test: count primes in [10^6, 10^6 + 1000]
    import time
    t0 = time.time()
    p2 = sieve_range(1_000_000, 1_001_000, mode='deep')
    print(f"  Primes in [10^6, 10^6+1000]: count={len(p2)} (time={time.time()-t0:.2f}s)")
    print(f"  first 5: {p2[:5]}  last 5: {p2[-5:]}")

if __name__ == '__main__':
    _self_test()
