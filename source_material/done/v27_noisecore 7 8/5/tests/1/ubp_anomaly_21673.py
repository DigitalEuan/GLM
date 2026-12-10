import time
from fractions import Fraction as F
from typing import List

# Import the hardened v5.0 kernel
from ubp_unified_v5 import GOLAY_ENGINE, LEECH_ENGINE, NoiseALU

def to_gray_code(n: int, bits: int = 24) -> List[int]:
    n_clean = abs(int(n)) & ((1 << bits) - 1)
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(bits - 1, -1, -1)]

def investigate_boundary():
    print("=" * 80)
    print("UBP FRONTIER: INVESTIGATING PRIME MIGRATION ANOMALY (N = 21,673)")
    print("=" * 80)
    
    alu = NoiseALU()
    golay = GOLAY_ENGINE
    
    # We will look at primes just before, exactly at, and just after the boundary
    test_primes = [21661, 21673, 21683, 21701, 25013, 30011]
    
    print(f"{'Prime':<8} | {'Binary Length':<15} | {'Gray HW':<10} | {'Snapped Weight':<15} | {'Lattice'}")
    print("-" * 80)
    
    for p in test_primes:
        # 1. Get the binary representation length
        bin_len = len(bin(p)) - 2
        
        # 2. Get the 24-bit Gray code
        gray_vec = to_gray_code(p)
        gray_hw = sum(gray_vec)
        
        # 3. Snap to the Golay Codeword
        snapped, meta = golay.snap_to_codeword(gray_vec)
        snapped_hw = sum(snapped)
        
        # 4. Classify
        lattice = "Octad" if snapped_hw == 8 else "Dodecad" if snapped_hw == 12 else "Hexadecad" if snapped_hw == 16 else str(snapped_hw)
        
        marker = "⚠️ MIGRATION" if snapped_hw >= 16 else ""
        
        print(f"{p:<8} | {bin_len:<15} | {gray_hw:<10} | {snapped_hw:<15} | {lattice} {marker}")

if __name__ == "__main__":
    investigate_boundary()