import time
from fractions import Fraction as F
from typing import List
from ubp_unified_v5 import GOLAY_ENGINE, LEECH_ENGINE

# =============================================================================
# 1. THE MASTER GATE (PHASE-LOCK LOGIC)
# =============================================================================
def to_gray_code(n: int, bits: int = 24) -> List[int]:
    n_clean = abs(int(n)) & ((1 << bits) - 1)
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(bits - 1, -1, -1)]

def get_metrics(v: List[int]) -> dict:
    tax = LEECH_ENGINE.symmetry_tax(v)
    nrci = float(F(10, 1) / (F(10, 1) + tax))
    return {"nrci": nrci, "tax": float(tax)}

def calculate_gamma(n: int) -> float:
    gray = to_gray_code(n)
    raw_nrci = get_metrics(gray)["nrci"]
    snapped, _ = GOLAY_ENGINE.snap_to_codeword(gray)
    snapped_nrci = get_metrics(snapped)["nrci"]
    return abs(snapped_nrci - raw_nrci)

def get_lock_pressure(n: int) -> float:
    """Measures the pressure required to hold n against its nearest fold."""
    gray = to_gray_code(n)
    snapped_intent, _ = GOLAY_ENGINE.snap_to_codeword(gray)
    intent_nrci = get_metrics(snapped_intent)["nrci"]
    
    # Check neighbors (The Fold Search)
    max_neighbor_nrci = 0.0
    for offset in [-1, 1]:
        neighbor_gray = to_gray_code(n + offset)
        neighbor_snap, _ = GOLAY_ENGINE.snap_to_codeword(neighbor_gray)
        max_neighbor_nrci = max(max_neighbor_nrci, get_metrics(neighbor_snap)["nrci"])
    
    return max(0.0, max_neighbor_nrci - intent_nrci)

# =============================================================================
# 2. THE HUNT
# =============================================================================
def is_prime_ground_truth(n: int) -> bool:
    if n < 2: return False
    for i in range(2, int(n**0.5) + 1):
        if n % i == 0: return False
    return True

def hunt_ghosts(limit: int = 2000):
    print("=" * 90)
    print(f"UBP FRONTIER: HUNTING ODD-NUMBER GHOSTS (N < {limit})")
    print("=" * 90)
    print(f"{'Number':<10} | {'Type':<10} | {'Gamma (Γ)':<12} | {'NRCI':<10} | {'Lock Pressure'}")
    print("-" * 90)
    
    ghosts_found = 0
    
    for n in range(3, limit, 2): # Test odd numbers
        prime_status = is_prime_ground_truth(n)
        gamma = calculate_gamma(n)
        
        # A "Ghost" is a composite with Gamma > 0.008
        if not prime_status and gamma > 0.008:
            ghosts_found += 1
            metrics = get_metrics(to_gray_code(n))
            pressure = get_lock_pressure(n)
            
            print(f"{n:<10} | {'GHOST':<10} | {gamma:<12.6f} | {metrics['nrci']:<10.4f} | {pressure:.6f}")
            
        # Sample a true prime for comparison
        elif prime_status and n % 101 == 0: # Just to keep the output clean
             pressure = get_lock_pressure(n)
             print(f"{n:<10} | {'PRIME':<10} | {gamma:<12.6f} | {0.0:<10.4f} | {pressure:.6f} (Ref)")

    print("-" * 90)
    print(f"HUNT COMPLETE. Ghosts Detected: {ghosts_found}")
    if ghosts_found > 0:
        print("✅ ANALYSIS: Ghosts detected. Observe the Lock Pressure vs True Primes.")
    else:
        print("✅ ANALYSIS: No Ghosts found in this range. The manifold is currently clear.")

if __name__ == "__main__":
    hunt_ghosts(3000)