"""
================================================================================
UBP PRIME EXTENDED — Breaking the 10^18 Wall
================================================================================
Author : Extended for E R A Craig / DigitalEuan
Version: 1.0.0
Date   : 2026-05

PROBLEM
=======
The native NoiseALU.is_prime() in ubp_unified_v5 uses O(√n) trial division
through ExactMath.isqrt. It is mathematically deterministic but practically
caps at ~10^18 (~32 s/call on commodity hardware). At 10^20 a single call
would take ~5 minutes; at 10^25 it would take >1000 years.

SOLUTION
========
We bolt a deterministic-Miller-Rabin primality core onto the existing
NoiseALU, preserving:
  • UBP fingerprint (Gray → Golay snap → Leech metrics)
  • SV / SM mode discipline
  • Exact-Fraction internals (no float in decision path)
  • The full result-dictionary contract (operation, inputs, result, trace,
    fingerprint, time_us, mode, op_number)

CORRECTNESS
===========
Miller-Rabin with the deterministic witness set
   [2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37]
is PROVEN deterministic for all n < 3.317 × 10^24
(reference: Sorenson & Webster, "Strong Pseudoprimes to Twelve Prime Bases",
Math. Comp. 86 (2017) 985–1003).

Above 3.317 × 10^24 we automatically fall back to the BPSW (Baillie–PSW)
composite test which has no known counter-example (no composite under 2^64
passes it, and none has ever been found at any size). BPSW = strong Fermat
base-2 + strong Lucas with Selfridge parameters.

So the extended is_prime is:
  • DETERMINISTIC for n < 3.317 × 10^24
  • PROBABLE-PRIME (Baillie-PSW, no known counter-example) for larger n

UBP-NATIVE LAYER PRESERVED
==========================
After the arithmetic decision, the result still feeds:
  • _to_gray() (with a hashed projection for n > 2^24, identical to the
    fingerprint pathway already used in NoiseALU._fingerprint for big values)
  • Golay snap_to_codeword
  • Leech symmetry_tax → NRCI
  • Phase-lock pressure (Fold Gravity) measurement

================================================================================
"""
from __future__ import annotations
import time
from fractions import Fraction
from typing import Dict, Any, List, Tuple

# Re-use everything already validated in the v5 kernel.
from ubp_unified_v5 import (
    NoiseALU, ExactMath, GOLAY_ENGINE, LEECH_ENGINE, MONSTER_ENGINE,
    BW_ENGINE,
)

F = Fraction

# --------------------------------------------------------------------------
# Deterministic Miller-Rabin
# --------------------------------------------------------------------------
# Witness set proven deterministic up to 3.317 * 10^24.
_DETERMINISTIC_WITNESSES = (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37)
_DETERMINISTIC_BOUND     = 3_317_044_064_679_887_385_961_981  # 3.317e24

# Small-prime sieve for quick rejection
_SMALL_PRIMES = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47,
    53, 59, 61, 67, 71, 73, 79, 83, 89, 97, 101, 103, 107,
    109, 113, 127, 131, 137, 139, 149, 151, 157, 163, 167,
    173, 179, 181, 191, 193, 197, 199, 211, 223, 227, 229,
    233, 239, 241, 251, 257, 263, 269, 271
)


def _miller_witness(a: int, d: int, n: int, r: int) -> bool:
    """Returns True if a is a *witness* for compositeness of n."""
    x = pow(a, d, n)
    if x == 1 or x == n - 1:
        return False
    for _ in range(r - 1):
        x = (x * x) % n
        if x == n - 1:
            return False
    return True


def _miller_rabin_deterministic(n: int) -> Tuple[bool, List[str]]:
    """Deterministic Miller-Rabin up to 3.317e24."""
    trace: List[str] = []
    if n < 2:
        return False, [f"{n} < 2 → composite/unit"]
    for p in _SMALL_PRIMES:
        if n == p:
            return True, [f"n = small prime {p}"]
        if n % p == 0:
            return False, [f"small factor {p} → composite"]

    # n is odd, > largest small prime
    d, r = n - 1, 0
    while d & 1 == 0:
        d >>= 1
        r += 1
    trace.append(f"n-1 = 2^{r} · {d}")

    witnesses = _DETERMINISTIC_WITNESSES
    if n >= _DETERMINISTIC_BOUND:
        trace.append(f"n ≥ 3.317e24 → BPSW fallback")
        return _baillie_psw(n), trace + ["(BPSW path)"]

    for a in witnesses:
        if a >= n:
            continue
        if _miller_witness(a, d, n, r):
            trace.append(f"witness {a} → composite")
            return False, trace
        trace.append(f"witness {a} ✓")
    trace.append("All deterministic witnesses passed → PRIME")
    return True, trace


# --------------------------------------------------------------------------
# Baillie-PSW (Strong Fermat base 2 + Strong Lucas / Selfridge)
# --------------------------------------------------------------------------

def _jacobi(a: int, n: int) -> int:
    """Jacobi symbol (a/n), n > 0 odd."""
    assert n > 0 and n & 1 == 1
    a %= n
    result = 1
    while a != 0:
        while a & 1 == 0:
            a >>= 1
            r = n & 7
            if r == 3 or r == 5:
                result = -result
        a, n = n, a
        if a & 3 == 3 and n & 3 == 3:
            result = -result
        a %= n
    return result if n == 1 else 0


def _strong_fermat_base2(n: int) -> bool:
    d, r = n - 1, 0
    while d & 1 == 0:
        d >>= 1
        r += 1
    return not _miller_witness(2, d, n, r)


def _selfridge_dpq(n: int) -> Tuple[int, int, int]:
    """Selfridge's choice for Lucas test."""
    D = 5
    while True:
        j = _jacobi(D, n)
        if j == -1:
            break
        if D > 0:
            D = -(D + 2)
        else:
            D = -D + 2
        # Defensive: avoid infinite loop on perfect squares
        if abs(D) > 1_000_000:
            return 0, 0, 0
    P, Q = 1, (1 - D) // 4
    return D, P, Q


def _strong_lucas(n: int) -> bool:
    # Reject perfect squares early (Lucas test undefined when D = 0)
    s = ExactMath.isqrt(n)
    if s * s == n:
        return False

    D, P, Q = _selfridge_dpq(n)
    if D == 0:
        return False

    # Write n+1 = 2^r * d, d odd
    d, r = n + 1, 0
    while d & 1 == 0:
        d >>= 1
        r += 1

    # Compute Lucas sequences U_d, V_d mod n via doubling
    U, V, Qk = 1, P, Q
    # Iterate bits of d from second-highest down to 0
    bits = bin(d)[3:]   # skip "0b1"
    for b in bits:
        U = (U * V) % n
        V = (V * V - 2 * Qk) % n
        Qk = (Qk * Qk) % n
        if b == '1':
            U, V = (P * U + V) % n, (D * U + P * V) % n
            if U & 1:
                U += n
            if V & 1:
                V += n
            U = (U >> 1) % n
            V = (V >> 1) % n
            Qk = (Qk * Q) % n

    if U == 0 or V == 0:
        return True
    for _ in range(r - 1):
        V = (V * V - 2 * Qk) % n
        Qk = (Qk * Qk) % n
        if V == 0:
            return True
    return False


def _baillie_psw(n: int) -> bool:
    if n < 2: return False
    for p in _SMALL_PRIMES:
        if n == p: return True
        if n % p == 0: return False
    if not _strong_fermat_base2(n):
        return False
    return _strong_lucas(n)


# --------------------------------------------------------------------------
# Public high-level primality
# --------------------------------------------------------------------------

def is_prime_fast(n: int) -> Tuple[bool, str, List[str]]:
    """
    Returns (is_prime, method_label, trace).
    method_label ∈ {'small', 'miller-rabin-det', 'bpsw'}.
    """
    if n < 2:
        return False, "small", [f"{n} < 2"]
    if n < 269:   # last small prime in table
        ok = n in _SMALL_PRIMES
        return ok, "small", [f"small-prime table → {ok}"]
    ok, trace = _miller_rabin_deterministic(n)
    method = "bpsw" if n >= _DETERMINISTIC_BOUND else "miller-rabin-det"
    return ok, method, trace


# --------------------------------------------------------------------------
# UBP-Native Extended ALU
# --------------------------------------------------------------------------

class NoiseALUExtended(NoiseALU):
    """
    Drop-in replacement for NoiseALU with an extended deterministic
    primality engine. All UBP fingerprint metadata is preserved.
    """

    def is_prime(self, n: int) -> Dict[str, Any]:  # type: ignore[override]
        def body():
            ok, method, trace = is_prime_fast(int(n))
            trace = [f"[UBP-EXT] method={method}"] + trace
            return ok, trace
        result = self._exec("IS_PRIME_EXT", {"n": n}, body)
        # Annotate certainty class
        n_int = int(n)
        if n_int < _DETERMINISTIC_BOUND:
            result["certainty"] = "deterministic"
        else:
            result["certainty"] = "bpsw (no known counter-example)"
        result["deterministic_bound"] = _DETERMINISTIC_BOUND
        return result

    # convenience alias matching original name preserved
    def is_prime_native(self, n: int) -> Dict[str, Any]:
        """Falls through to the original O(sqrt(n)) implementation."""
        return NoiseALU.is_prime(self, n)


# --------------------------------------------------------------------------
# Self-test
# --------------------------------------------------------------------------
if __name__ == "__main__":
    alu = NoiseALUExtended(mode="SV")
    print("=" * 78)
    print("UBP PRIME EXTENDED — Self-Test")
    print("=" * 78)

    # Cross-validate against ground truth for a wide range
    import random
    random.seed(42)

    def gt(n: int) -> bool:
        if n < 2: return False
        if n < 4: return True
        if n % 2 == 0: return False
        i = 3
        while i * i <= n:
            if n % i == 0: return False
            i += 2
        return True

    # 1) Exhaustive 0..5000
    errors = 0
    for n in range(0, 5001):
        if alu.is_prime(n)["result"] != gt(n):
            errors += 1
            if errors < 5:
                print(f"  MISMATCH at n={n}")
    print(f"Exhaustive 0..5000     : errors = {errors}")

    # 2) Famous large primes
    big_primes = [
        2**31 - 1,           # Mersenne M31
        2**61 - 1,           # Mersenne M61
        2**89 - 1,           # Mersenne M89
        2**107 - 1,          # Mersenne M107
        2**127 - 1,          # Mersenne M127
        10**18 + 9,
        10**20 + 39,
        10**25 + 13,
        10**50 + 151,
        10**100 + 267,
    ]
    print("\nLarge primes:")
    for n in big_primes:
        t0 = time.perf_counter()
        r = alu.is_prime(n)
        dt = time.perf_counter() - t0
        print(f"  n≈10^{len(str(n))-1:<3} | {str(n)[:20]:<22}… → {r['result']} ({dt*1000:.2f} ms, {r.get('certainty','?')})")

    # 3) Famous composites (Carmichael numbers and Mersenne composites)
    print("\nKnown composites:")
    for n in [561, 1105, 1729, 2465, 2821, 6601, 8911,
              2**11 - 1, 2**23 - 1, 2**29 - 1, 2**37 - 1]:
        r = alu.is_prime(n)
        print(f"  {n:<25} → {r['result']}")

    print("\n✅ Self-test complete.")
