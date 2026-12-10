import time
from typing import List
from ubp_unified_v5 import GOLAY_ENGINE

def to_gray_code(n: int, bits: int = 24) -> List[int]:
    n_clean = abs(int(n)) & ((1 << bits) - 1)
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(bits - 1, -1, -1)]

def is_prime(n: int) -> bool:
    if n < 2: return False
    if n in (2, 3): return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0: return False
        i += 6
    return True

def investigate_hidden_primes():
    print("=" * 80)
    print("UBP FRONTIER: HUNTING THE 'HIDDEN PRIMES' (Atomic12 = 0)")
    print("=" * 80)
    
    hidden_raw_msb = []
    hidden_snap_msb = []
    
    # We will test the first 10,000 primes to get a solid statistical base
    prime_count = 0
    n = 2
    
    while prime_count < 10000:
        if is_prime(n):
            prime_count += 1
            
            gray = to_gray_code(n)
            snapped, _ = GOLAY_ENGINE.snap_to_codeword(gray)
            
            # Check if the first 12 bits (Atomic12) are completely empty
            if sum(gray[:12]) == 0: 
                hidden_raw_msb.append(n)
            if sum(snapped[:12]) == 0: 
                hidden_snap_msb.append(n)
                
        n += 1
        
    print(f"Total Primes Tested : {prime_count}")
    print(f"Max Prime Reached   : {n-1}")
    print("-" * 80)
    
    raw_pct = (len(hidden_raw_msb) / prime_count) * 100
    snap_pct = (len(hidden_snap_msb) / prime_count) * 100
    
    print(f"Raw Gray Atomic12=0 : {len(hidden_raw_msb)} primes ({raw_pct:.1f}%)")
    print(f"Snapped Atomic12=0  : {len(hidden_snap_msb)} primes ({snap_pct:.1f}%)")
    print("-" * 80)
    
    print("\n[ANALYSIS OF THE HIDDEN PRIMES]")
    if len(hidden_raw_msb) > 0:
        max_raw = max(hidden_raw_msb)
        print(f"Largest prime with Raw Atomic12=0: {max_raw}")
        
    if len(hidden_snap_msb) > 0:
        max_snap = max(hidden_snap_msb)
        print(f"Largest prime with Snapped Atomic12=0: {max_snap}")
        
        # Let's see if any snapped primes are LARGER than 4095
        anomalies = [p for p in hidden_snap_msb if p > 4095]
        if anomalies:
            print(f"\n⚠️ HIGH-MAGNITUDE ERASURES DETECTED: {len(anomalies)} primes > 4095 had their upper bits erased by the lattice!")
            print(f"Sample: {anomalies[:5]}")
        else:
            print("\n✅ No high-magnitude erasures detected. The anomaly was a dataset illusion.")

if __name__ == "__main__":
    investigate_hidden_primes()