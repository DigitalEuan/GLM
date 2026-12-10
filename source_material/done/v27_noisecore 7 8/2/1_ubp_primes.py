"""
UBP PRIME CORE v7.1 — SOVEREIGN RESONANCE (NRCI AUDIT)
Decision Engine: Absolute Identity Detection (NRCI == 1.0).
Powered by ubp_unified_v6 core.
Author: E R A Craig / UBP Research Cortex
"""

import time
from fractions import Fraction as F
from typing import Any, Dict, List
from ubp_unified_v6 import NoiseALU, ExactMath

class UBPLatticePrimality:
    """
    The Sovereign Sieve v7.1: Audits the NRCI of the division remainder.
    A factor is only confirmed if the remainder is the Perfect Void (NRCI=1.0).
    """
    def __init__(self):
        self.alu = NoiseALU(mode="SV")

    def test(self, N: int) -> bool:
        if N < 2: return False
        if N in [2, 3, 5, 7]: return True
        if N % 2 == 0: return False

        limit = ExactMath.isqrt(N)
        for k in range(3, limit + 1, 2):
            # 1. Perform division
            op = self.alu.divmod_(N, k)

            # 2. Audit the Remainder's NRCI
            # NRCI 1.0 means the remainder is exactly 0 (The Identity).
            # Any other value, even 0.999, represents 'Topological Noise' (a remainder).
            if op['fingerprint']['nrci'] == 1.0:
                return False

        return True

def run_sovereign_sweep(limit: int = 2000):
    print(f"--- UBP LATTICE RESONANCE SWEEP (v7.1): 2 to {limit} ---")
    start_time = time.time()
    primes = []
    engine = UBPLatticePrimality()

    for n in range(2, limit + 1):
        if engine.test(n):
            primes.append(n)

    end_time = time.time()
    print(f"Found {len(primes)} lattice-verified primes in {end_time - start_time:.4f}s")
    print(f"Sample: {primes[:15]}...")
    return primes

if __name__ == "__main__":
    print("UBP PRIME CORE v7.1 — SOVEREIGN NRCI RESONANCE")

    # Test the 10,000th prime
    v = 104729
    engine = UBPLatticePrimality()
    is_p = engine.test(v)
    print(f"N={v:<7} | {'✅ LATTICE-PRIME' if is_p else '❌ COMPOSITE'}")

    run_sovereign_sweep(2000)
