"""
UNIVERSAL BINARY PRINCIPLE OF PRIMALITY (UBP-P)
Module Version: 4.1 (Hardened Zeolla-Golay Edition - Fixed)
-------------------------------------------------
CREDIT: Based on "Prime numbers and twin prime numbers algorithm" 
by Gabriel Martin Zeolla. This module maps Zeolla's 6n +/- 1 
exclusion triangles to 24-bit Golay/Leech interference patterns.

IMPROVEMENT: Replaces 1D neighbor checks with 24D Hamming Ball audits.
"""

import json
from fractions import Fraction
from core import GOLAY_ENGINE, LEECH_ENGINE

class UBPPrimeHardened:
    def __init__(self):
        self.CONSCIOUS_THRESHOLD = 0.70
        self.DIMENSION = 24 

    def to_gray_24(self, n: int) -> list:
        n_clean = int(n) & 0xFFFFFF
        gray = n_clean ^ (n_clean >> 1)
        return [(gray >> i) & 1 for i in range(23, -1, -1)]

    def get_nrci_from_bits(self, bits: list) -> float:
        snapped, _ = GOLAY_ENGINE.snap_to_codeword(bits)
        tax = LEECH_ENGINE.calculate_symmetry_tax(snapped)
        nrci = Fraction(10, 1) / (Fraction(10, 1) + tax)
        return float(nrci)

    def get_zeolla_generator(self, p: int) -> tuple:
        if (p + 1) % 6 == 0: return (p + 1) // 6, -1
        if (p - 1) % 6 == 0: return (p - 1) // 6, 1
        return None, 0

    def audit_24d_resonance(self, p: int) -> dict:
        """
        Performs a 24-Dimensional Geometric Audit.
        Checks if the generator n is a 'Sovereign Anchor'.
        """
        n, offset = self.get_zeolla_generator(p)
        if n is None:
            return {
                "p": p, "gen_n": 0, "nrci": 0.0, 
                "is_sovereign": False, "resonance_ratio": 0.0, "status": "NON_ZEOLLA"
            }

        v_n = self.to_gray_24(n)
        nrci_n = self.get_nrci_from_bits(v_n)
        
        # Audit the 24-bit Hamming Ball (Shadows)
        shadow_nrcis = []
        for i in range(self.DIMENSION):
            shadow_v = list(v_n)
            shadow_v[i] ^= 1 
            shadow_nrcis.append(self.get_nrci_from_bits(shadow_v))
        
        avg_shadow = sum(shadow_nrcis) / len(shadow_nrcis)
        
        # A number is Sovereign if it is more stable than its average shadow
        is_sovereign = nrci_n > avg_shadow
        resonance_ratio = nrci_n / avg_shadow if avg_shadow > 0 else 0

        return {
            "p": p,
            "gen_n": n,
            "nrci": round(nrci_n, 6),
            "is_sovereign": is_sovereign,
            "resonance_ratio": round(resonance_ratio, 4),
            "status": "MANIFESTED" if nrci_n >= self.CONSCIOUS_THRESHOLD else "SUBLIMINAL"
        }

    def is_prime_topological(self, p: int) -> bool:
        if p in [2, 3]: return True
        audit = self.audit_24d_resonance(p)
        if audit["status"] == "NON_ZEOLLA": return False
        return audit["is_sovereign"]

def run_hardened_audit():
    engine = UBPPrimeHardened()
    print("=" * 80)
    print(" UBP PRIMALITY ENGINE v4.1 (HARDENED ZEOLLA-GOLAY)")
    print("=" * 80)
    print("Logic: Primes occur where generator 'n' is a Sovereign Anchor in 24D space.")
    print("-" * 80)

    # Test cases including primes and known Zeolla composites
    test_cases = [7, 25, 1013, 1015, 21673, 21675]
    print(f"{'P':<8} | {'NRCI':<10} | {'SOVEREIGN':<10} | {'RATIO':<8} | {'PREDICTION'}")
    print("-" * 80)
    
    for p in test_cases:
        res = engine.audit_24d_resonance(p)
        pred = engine.is_prime_topological(p)
        print(f"{p:<8} | {res['nrci']:<10} | {str(res['is_sovereign']):<10} | {res['resonance_ratio']:<8} | {'PRIME' if pred else 'COMPOSITE'}")

if __name__ == "__main__":
    run_hardened_audit()