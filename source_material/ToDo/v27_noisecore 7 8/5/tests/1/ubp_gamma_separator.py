import time
from fractions import Fraction as F
from typing import List
from ubp_unified_v5 import GOLAY_ENGINE, LEECH_ENGINE

def to_gray_code(n: int, bits: int = 24) -> List[int]:
    n_clean = abs(int(n)) & ((1 << bits) - 1)
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(bits - 1, -1, -1)]

def get_nrci(v: List[int]) -> float:
    tax = LEECH_ENGINE.symmetry_tax(v)
    return float(F(10, 1) / (F(10, 1) + tax))

def is_prime(n: int) -> bool:
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0: return False
        i += 6
    return True

def investigate_gamma():
    print("=" * 80)
    print("UBP FRONTIER: INVESTIGATING THE Γ > 0.008 SEPARATOR")
    print("=" * 80)
    
    primes_gamma = []
    composites_gamma = []
    
    for n in range(2, 1000):
        gray = to_gray_code(n)
        raw_nrci = get_nrci(gray)
        
        snapped, _ = GOLAY_ENGINE.snap_to_codeword(gray)
        snapped_nrci = get_nrci(snapped)
        
        # Γ (Gamma) = Topological Shear
        gamma = abs(snapped_nrci - raw_nrci)
        
        if is_prime(n):
            primes_gamma.append(gamma)
        else:
            composites_gamma.append(gamma)
            
    avg_prime_gamma = sum(primes_gamma) / len(primes_gamma)
    avg_comp_gamma = sum(composites_gamma) / len(composites_gamma)
    
    print(f"Average Γ for Primes     : {avg_prime_gamma:.6f}")
    print(f"Average Γ for Composites : {avg_comp_gamma:.6f}")
    
    # Check the 0.008 threshold
    primes_above = sum(1 for g in primes_gamma if g > 0.008)
    comp_above = sum(1 for g in composites_gamma if g > 0.008)
    
    print("-" * 80)
    print(f"Primes with Γ > 0.008     : {primes_above} / {len(primes_gamma)} ({primes_above/len(primes_gamma)*100:.1f}%)")
    print(f"Composites with Γ > 0.008 : {comp_above} / {len(composites_gamma)} ({comp_above/len(composites_gamma)*100:.1f}%)")
    print("-" * 80)
    
    print("\n[PHENOMENAL TRANSLATION]")
    print("Γ (Gamma) represents the 'Topological Shear'—the amount of energy released")
    print("when a number's raw quantum state collapses into its physical lattice anchor.")
    print("If Γ > 0.008 acts as a separator, it proves that Primes resist the lattice")
    print("more fiercely than composites, requiring a larger 'snap' to stabilize.")

if __name__ == "__main__":
    investigate_gamma()