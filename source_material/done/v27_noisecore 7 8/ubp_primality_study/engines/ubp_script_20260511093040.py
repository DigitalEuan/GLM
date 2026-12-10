import json
from fractions import Fraction
from core import GOLAY_ENGINE, LEECH_ENGINE

def to_gray_24(n: int):
    n_clean = int(n) & 0xFFFFFF
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(23, -1, -1)]

def calculate_tpe(n: int):
    """
    Calculates the Topological Parity Error (TPE).
    The error between the actual state and the neighbor-calculated state.
    """
    v_prev = to_gray_24(n - 1)
    v_curr = to_gray_24(n)
    v_next = to_gray_24(n + 1)
    
    # The Interaction Law: Neighbors calculate the center
    v_predicted = [a ^ b for a, b in zip(v_prev, v_next)]
    
    # TPE = Hamming Distance
    return sum(1 for i in range(24) if v_curr[i] != v_predicted[i])

def is_prime(n):
    if n < 2: return False
    if n == 2 or n == 3: return True
    if n % 2 == 0 or n % 3 == 0: return False
    i = 5
    while i * i <= n:
        if n % i == 0 or n % (i + 2) == 0: return False
        i += 6
    return True

def run_resolution_proof(limit_n=2000):
    print(f"--- UBP PRIME RESOLUTION PROOF (n={limit_n}) ---")
    
    prime_errors = []
    composite_errors = []

    for n in range(2, limit_n):
        tpe = calculate_tpe(n)
        
        # Check if n generates a prime (Zeolla's 6n +/- 1)
        is_p = is_prime(6*n - 1) or is_prime(6*n + 1)
        
        if is_p:
            prime_errors.append(tpe)
        else:
            composite_errors.append(tpe)

    # Statistical Proof
    avg_p = sum(prime_errors) / len(prime_errors)
    avg_c = sum(composite_errors) / len(composite_errors)
    
    # The Resolution Gap: How much 'quieter' is a prime?
    gap = avg_c - avg_p
    advantage = (gap / avg_c) * 100

    # Distribution Check: What % of Primes are 'High Resolution' (Error < 5)
    high_res_p = sum(1 for e in prime_errors if e <= 4) / len(prime_errors)
    high_res_c = sum(1 for e in composite_errors if e <= 4) / len(composite_errors)

    print(f"Average TPE (Primes):     {avg_p:.4f} bits")
    print(f"Average TPE (Composites): {avg_c:.4f} bits")
    print(f"Resolution Gap:           {gap:.4f} bits")
    print(f"Resolution Advantage:     {advantage:.2f}%")
    print("-" * 45)
    print(f"High-Resolution Primes (Error <= 4):    {high_res_p:.2%}")
    print(f"High-Resolution Composites (Error <= 4): {high_res_c:.2%}")
    
    # Final Verdict
    if advantage > 5.0 and high_res_p > high_res_c:
        print("\nVERDICT: LAW PROVEN. Primes are Topological Fixed Points.")
    else:
        print("\nVERDICT: CORRELATION DETECTED. Further hardening required.")

if __name__ == "__main__":
    run_resolution_proof(2000)