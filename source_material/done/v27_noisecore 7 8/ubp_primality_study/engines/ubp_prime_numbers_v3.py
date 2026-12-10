"""
UNIVERSAL BINARY PRINCIPLE OF PRIMALITY (UBP-P)
Module Version: 3.1 (Fixed Resonance Audit)
-------------------------------------------------
Integrates:
1. Zeolla 6n +/- 1 Generator Logic
2. Topological Sieve (Local NRCI Maxima)
3. Resonance Ratio (Relative Stability Filter)
"""

import json
from fractions import Fraction
from core import GOLAY_ENGINE, LEECH_ENGINE, SUBSTRATE

class UBPPrimeNumbersV3:
    def __init__(self):
        self.CONSCIOUS_THRESHOLD = 0.70
        self.RESONANCE_RATIO_TARGET = 1.05 

    def to_gray_24(self, n: int) -> list:
        n_clean = int(n) & 0xFFFFFF
        gray = n_clean ^ (n_clean >> 1)
        return [(gray >> i) & 1 for i in range(23, -1, -1)]

    def get_nrci(self, n: int) -> float:
        v = self.to_gray_24(n)
        snapped, _ = GOLAY_ENGINE.snap_to_codeword(v)
        tax = LEECH_ENGINE.calculate_symmetry_tax(snapped)
        nrci = Fraction(10, 1) / (Fraction(10, 1) + tax)
        return float(nrci)

    def get_zeolla_generator(self, p: int) -> tuple:
        if (p + 1) % 6 == 0:
            return (p + 1) // 6, -1
        if (p - 1) % 6 == 0:
            return (p - 1) // 6, 1
        return None, 0

    def audit_resonance(self, p: int) -> dict:
        n, offset = self.get_zeolla_generator(p)
        
        # Default response for non-Zeolla numbers
        if n is None:
            return {
                "p": p,
                "generator_n": 0,
                "nrci": 0.0,
                "is_local_max": False,
                "resonance_ratio": 0.0,
                "status": "NON_ZEOLLA"
            }

        # Sample the Local Manifold (n-1, n, n+1)
        nrci_prev = self.get_nrci(n - 1)
        nrci_curr = self.get_nrci(n)
        nrci_next = self.get_nrci(n + 1)

        is_max = (nrci_curr > nrci_prev) and (nrci_curr > nrci_next)
        
        avg_neighbor = (nrci_prev + nrci_next) / 2
        resonance = nrci_curr / avg_neighbor if avg_neighbor > 0 else 0

        return {
            "p": p,
            "generator_n": n,
            "nrci": round(nrci_curr, 6),
            "is_local_max": is_max,
            "resonance_ratio": round(resonance, 4),
            "status": "MANIFESTED" if nrci_curr >= self.CONSCIOUS_THRESHOLD else "SUBLIMINAL"
        }

    def is_prime_topological(self, p: int) -> bool:
        if p in [2, 3]: return True
        audit = self.audit_resonance(p)
        
        if audit["status"] == "NON_ZEOLLA":
            return False # Numbers not 6n +/- 1 (except 2,3) are composite
            
        return audit["is_local_max"] or audit["resonance_ratio"] > self.RESONANCE_RATIO_TARGET

def run_v3_demonstration():
    engine = UBPPrimeNumbersV3()
    print("=" * 75)
    print(" UBP PRIMALITY ENGINE v3.1 (ZEOLLA-TOPOLOGICAL SIEVE)")
    print("=" * 75)

    # Note: 25 is a Zeolla candidate (6*4 + 1) but is composite.
    # 1015 is NOT a Zeolla candidate (not 6n +/- 1).
    test_cases = [7, 25, 1013, 1015, 21673, 21675]
    
    print(f"{'P':<8} | {'NRCI':<10} | {'MAXIMA':<8} | {'RATIO':<8} | {'PREDICTION'}")
    print("-" * 75)
    
    for p in test_cases:
        res = engine.audit_resonance(p)
        pred = engine.is_prime_topological(p)
        prediction_str = "PRIME" if pred else "COMPOSITE"
        print(f"{p:<8} | {res['nrci']:<10} | {str(res['is_local_max']):<8} | {res['resonance_ratio']:<8} | {prediction_str}")

if __name__ == "__main__":
    run_v3_demonstration()