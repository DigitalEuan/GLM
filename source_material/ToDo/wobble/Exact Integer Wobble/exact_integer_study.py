"""
Rigorous Number Theory Study — EXACT INTEGER WOBBLE
====================================================

The Delta-Sigma modulator on a rational target a/b is pure integer arithmetic:
  accumulated = 0
  for each step:
      accumulated += a        # integer addition
      if accumulated >= b:     # integer comparison
          bit = 1
          accumulated -= b    # integer subtraction
      else:
          bit = 0

This is because the accumulator is always (n*a mod b) / b, which lives in
Z/bZ — no Fraction GCD overhead, no growing denominators.

For a 1301-bit denominator and 500 steps: 500 * 1301-bit integer additions.
That's ~650,000 bit operations — milliseconds, not minutes.

For irrationals (pi, e, sqrt(2), phi): we use the generator's rational
approximation as a/b, where a and b are big integers. The modulator runs
on these exact integers. No floats, no Fraction GCD, just big-int arithmetic.

The wobble signature is EXACT — it's the true wobble of the exact rational
a/b, not the wobble of a float approximation.

For the binary expansion: we compute it directly from the integer pair (a, b)
using the same integer arithmetic (multiply a by 2, compare to b, etc.).
"""
import os
import sys
import json
import math
import time
from typing import List, Tuple, Dict, Any
import numpy as np

sys.set_int_max_str_digits(100000)
sys.path.insert(0, "/home/z/my-project/scripts")

OUT_DIR = "/home/z/my-project/research/exact_wobble_results"
os.makedirs(OUT_DIR, exist_ok=True)

from phase1_convergence import (
    sqrt_babylonian, pi_machin_generator, e_taylor_generator,
)


# ============================================================================
# EXACT Integer Delta-Sigma Modulator
# ============================================================================
def exact_integer_modulator(a: int, b: int, n_steps: int) -> List[int]:
    """Delta-Sigma modulator using PURE INTEGER arithmetic.

    Target = a/b (a rational). The accumulator is (n*a mod b), computed by
    integer addition and comparison only. No Fraction, no GCD, no floats.

    This is the EXACT wobble of the rational a/b.
    """
    bits = []
    accumulated = 0
    for _ in range(n_steps):
        accumulated += a  # integer addition
        if accumulated >= b:  # integer comparison
            bits.append(1)
            accumulated -= b  # integer subtraction
        else:
            bits.append(0)
    return bits


# ============================================================================
# EXACT binary expansion (integer arithmetic)
# ============================================================================
def exact_binary_expansion_int(a: int, b: int, n_bits: int = 60) -> str:
    """Compute the EXACT binary expansion of a/b's fractional part.
    Uses integer arithmetic: multiply a by 2, compare to b, etc.
    """
    # Work with the fractional part: a mod b
    r = a % b
    bits = []
    for _ in range(n_bits):
        r *= 2  # integer multiply
        if r >= b:
            bits.append('1')
            r -= b
        else:
            bits.append('0')
    return ''.join(bits)


# ============================================================================
# EXACT binary period (multiplicative order of 2 mod d)
# ============================================================================
def exact_binary_period_int(denominator: int, max_period: int = 100000) -> int:
    """Compute the binary period of 1/denominator.
    This is the multiplicative order of 2 mod denominator (for odd d).
    Returns -1 for terminating expansions (d is a power of 2).
    Caps at max_period for tractability.
    """
    if denominator == 0:
        return -1
    d = denominator
    # Remove factors of 2
    while d % 2 == 0:
        d //= 2
    if d == 1:
        return -1  # terminating
    # Multiplicative order of 2 mod d
    order = 1
    power = 2 % d
    while power != 1:
        power = (power * 2) % d
        order += 1
        if order > max_period:
            return -2  # too large, capped
    return order


# ============================================================================
# Shannon entropy and run-length stats
# ============================================================================
def shannon_entropy(bits: List[int]) -> float:
    n = len(bits)
    if n == 0:
        return 0.0
    n_ones = sum(bits)
    n_zeros = n - n_ones
    h = 0.0
    if n_ones > 0:
        p = n_ones / n
        h -= p * math.log2(p)
    if n_zeros > 0:
        p = n_zeros / n
        h -= p * math.log2(p)
    return h


def run_length_stats(bits: List[int]) -> Dict[str, float]:
    if not bits:
        return {"mean_run": 0, "max_run": 0, "n_runs": 0}
    runs = []
    current = bits[0]
    length = 1
    for b in bits[1:]:
        if b == current:
            length += 1
        else:
            runs.append(length)
            current = b
            length = 1
    runs.append(length)
    return {
        "mean_run": float(np.mean(runs)),
        "max_run": max(runs),
        "n_runs": len(runs),
    }


# ============================================================================
# EXACT substrate projection
# ============================================================================
def substrate_projection(binary_str: str) -> List[int]:
    """Project binary string to 24-coordinate F_2^24 vector."""
    padded = (binary_str + '0' * 48)[:48]
    vector = []
    for i in range(24):
        pair = padded[2*i:2*i+2]
        parity = (int(pair[0]) + int(pair[1])) % 2
        vector.append(parity)
    return vector


def hamming_weight(vec: List[int]) -> int:
    return sum(vec)


def hamming_distance(v1: List[int], v2: List[int]) -> int:
    return sum(1 for a, b in zip(v1, v2) if a != b)


# ============================================================================
# Full EXACT analysis of a number (given as integer pair a/b)
# ============================================================================
def analyze_exact(a: int, b: int, name: str, category: str,
                  n_wobble_steps: int = 500, n_binary_bits: int = 60) -> Dict[str, Any]:
    """Full analysis using EXACT integer arithmetic throughout.

    a/b is the target value (exact rational as integer pair).
    No floats, no Fraction objects, no GCD overhead.
    """
    # Take the fractional part: a/b -> (a mod b) / b
    # This is what the modulator needs (target must be in [0, 1))
    frac_a = a % b  # the fractional part's numerator

    # 1. EXACT wobble (on the fractional part)
    bits = exact_integer_modulator(frac_a, b, n_wobble_steps)
    entropy = shannon_entropy(bits)
    runs = run_length_stats(bits)

    # 2. EXACT binary expansion
    binary_exp = exact_binary_expansion_int(a, b, n_binary_bits)

    # 3. EXACT binary period
    period = exact_binary_period_int(b)

    # 4. EXACT substrate projection
    substrate_vec = substrate_projection(binary_exp)
    substrate_hw = hamming_weight(substrate_vec)

    # 5. Active bits
    active_bits = binary_exp[:52].count('1')

    return {
        "name": name,
        "category": category,
        "a": str(a),
        "b": str(b),
        "b_bit_length": b.bit_length(),
        "wobble_entropy": entropy,
        "wobble_mean_run": runs["mean_run"],
        "wobble_max_run": runs["max_run"],
        "n_ones": sum(bits),
        "n_zeros": n_wobble_steps - sum(bits),
        "binary_expansion_60": binary_exp,
        "active_bits_52": active_bits,
        "binary_period": period,
        "substrate_vector": substrate_vec,
        "substrate_hamming_weight": substrate_hw,
        "exact": True,
    }


# ============================================================================
# Number generation
# ============================================================================
def sieve_of_eratosthenes(n: int) -> List[int]:
    sieve = [True] * (n + 1)
    sieve[0] = sieve[1] = False
    for i in range(2, int(n**0.5) + 1):
        if sieve[i]:
            for j in range(i*i, n + 1, i):
                sieve[j] = False
    return [i for i in range(2, n + 1) if sieve[i]]


def find_twin_primes(primes: List[int]) -> List[Tuple[int, int]]:
    prime_set = set(primes)
    return [(p, p+2) for p in primes if p+2 in prime_set]


# ============================================================================
# Run the study
# ============================================================================
def run_study():
    results = {"categories": {}, "methodology": "exact_integer_wobble"}

    print("=" * 90)
    print("EXACT Integer Number Theory Study — No Floats, No Fraction GCD")
    print("=" * 90)

    # --- Primes ---
    print("\n--- Primes (1/p for p = 2, 3, 5, ..., 97) ---")
    primes = sieve_of_eratosthenes(100)
    print(f"{'Name':<10} {'Entropy':<10} {'Period':<8} {'Active':<8} {'Hamming':<8} {'b_bits':<8}")
    print("-" * 60)

    prime_results = []
    for p in primes:
        r = analyze_exact(1, p, f"1/{p}", "prime")
        prime_results.append(r)
        print(f"1/{p:<8} {r['wobble_entropy']:<10.4f} {str(r['binary_period']):<8} {r['active_bits_52']:<8} {r['substrate_hamming_weight']:<8} {r['b_bit_length']:<8}")
    results["categories"]["primes"] = prime_results

    # --- Twin primes ---
    print("\n--- Twin Primes ---")
    twins = find_twin_primes(sieve_of_eratosthenes(200))[:12]
    print(f"{'Pair':<14} {'Ent diff':<10} {'Period diff':<12} {'Ham dist':<10}")
    print("-" * 50)

    twin_results = []
    for p1, p2 in twins:
        r1 = analyze_exact(1, p1, f"1/{p1}", "twin_first")
        r2 = analyze_exact(1, p2, f"1/{p2}", "twin_second")
        ent_diff = abs(r1["wobble_entropy"] - r2["wobble_entropy"])
        period_diff = abs(r1["binary_period"] - r2["binary_period"]) if r1["binary_period"] > 0 and r2["binary_period"] > 0 else None
        ham_diff = hamming_distance(r1["substrate_vector"], r2["substrate_vector"])
        twin_results.append({
            "pair": [p1, p2], "first": r1, "second": r2,
            "entropy_diff": ent_diff, "period_diff": period_diff, "hamming_distance": ham_diff,
        })
        print(f"({p1},{p2}){'':<5} {ent_diff:<10.6f} {str(period_diff):<12} {ham_diff:<10}")
    results["categories"]["twin_primes"] = twin_results

    # --- Composites ---
    print("\n--- Composites (1/n for n = 4, 6, 8, ..., 30) ---")
    prime_set = set(sieve_of_eratosthenes(100))
    composites = [c for c in range(4, 50) if c not in prime_set][:15]
    print(f"{'Name':<10} {'Entropy':<10} {'Period':<8} {'Active':<8} {'Hamming':<8}")
    print("-" * 50)

    composite_results = []
    for c in composites:
        r = analyze_exact(1, c, f"1/{c}", "composite")
        composite_results.append(r)
        print(f"1/{c:<8} {r['wobble_entropy']:<10.4f} {str(r['binary_period']):<8} {r['active_bits_52']:<8} {r['substrate_hamming_weight']:<8}")
    results["categories"]["composites"] = composite_results

    # --- Constants (EXACT rational approximations as integer pairs) ---
    print("\n--- Constants (EXACT rational approximations from generators) ---")
    print("  (sqrt(2) to 10 Babylonian steps, pi to 15 Machin terms, etc.)")
    print(f"{'Name':<15} {'Entropy':<10} {'Period':<8} {'Active':<8} {'Hamming':<8} {'b_bits':<8}")
    print("-" * 60)

    # Generate exact rational approximations
    sqrt2_val = sqrt_babylonian(2, 10)[-1]  # 10 Babylonian steps
    sqrt5_val = sqrt_babylonian(5, 10)[-1]
    phi_val = (1 + sqrt5_val) / 2
    pi_val = pi_machin_generator(15)[-1]  # 15 Machin terms
    e_val = e_taylor_generator(20)[-1]  # 20 Taylor terms

    constants = [
        ("sqrt(2)", "constant_alg", sqrt2_val),
        ("phi", "constant_alg", phi_val),
        ("pi", "constant_trans", pi_val),
        ("e", "constant_trans", e_val),
        ("1/3", "rational", None),  # special: use 1/3 directly
        ("1/7", "rational", None),
        ("1/137", "fine_struct", None),
    ]

    constant_results = []
    for name, cat, val in constants:
        if val is not None:
            a, b = val.numerator, val.denominator
        elif name == "1/3":
            a, b = 1, 3
        elif name == "1/7":
            a, b = 1, 7
        elif name == "1/137":
            a, b = 1, 137
        else:
            continue

        r = analyze_exact(a, b, name, cat)
        constant_results.append(r)
        print(f"{name:<15} {r['wobble_entropy']:<10.4f} {str(r['binary_period']):<8} {r['active_bits_52']:<8} {r['substrate_hamming_weight']:<8} {r['b_bit_length']:<8}")
    results["categories"]["constants_and_special"] = constant_results

    # --- Comparative statistics ---
    print(f"\n{'='*90}")
    print("Comparative Statistics")
    print(f"{'='*90}")

    prime_entropies = [r["wobble_entropy"] for r in prime_results]
    composite_entropies = [r["wobble_entropy"] for r in composite_results]
    prime_periods = [r["binary_period"] for r in prime_results if r["binary_period"] > 0]
    composite_periods = [r["binary_period"] for r in composite_results if r["binary_period"] > 0]
    prime_hamming = [r["substrate_hamming_weight"] for r in prime_results]
    composite_hamming = [r["substrate_hamming_weight"] for r in composite_results]

    constant_entropies = [r["wobble_entropy"] for r in constant_results if r["category"].startswith("constant")]
    rational_entropies = [r["wobble_entropy"] for r in constant_results if r["category"] in ("rational", "fine_struct")]

    results["comparative"] = {
        "primes_vs_composites": {
            "prime_entropy_mean": float(np.mean(prime_entropies)),
            "composite_entropy_mean": float(np.mean(composite_entropies)),
            "prime_entropy_std": float(np.std(prime_entropies)),
            "composite_entropy_std": float(np.std(composite_entropies)),
            "prime_period_mean": float(np.mean(prime_periods)) if prime_periods else 0,
            "composite_period_mean": float(np.mean(composite_periods)) if composite_periods else 0,
            "prime_hamming_mean": float(np.mean(prime_hamming)),
            "composite_hamming_mean": float(np.mean(composite_hamming)),
        },
        "twin_prime_analysis": {
            "mean_entropy_diff": float(np.mean([t["entropy_diff"] for t in twin_results])),
            "mean_hamming_diff": float(np.mean([t["hamming_distance"] for t in twin_results])),
        },
        "constants_vs_rationals": {
            "constant_entropy_mean": float(np.mean(constant_entropies)) if constant_entropies else 0,
            "rational_entropy_mean": float(np.mean(rational_entropies)) if rational_entropies else 0,
        },
    }

    pvc = results["comparative"]["primes_vs_composites"]
    print(f"  Prime entropy mean:       {pvc['prime_entropy_mean']:.4f}")
    print(f"  Composite entropy mean:    {pvc['composite_entropy_mean']:.4f}")
    print(f"  Prime period mean:        {pvc['prime_period_mean']:.2f}")
    print(f"  Composite period mean:     {pvc['composite_period_mean']:.2f}")
    print(f"  Prime Hamming mean:       {pvc['prime_hamming_mean']:.2f}")
    print(f"  Composite Hamming mean:   {pvc['composite_hamming_mean']:.2f}")
    print(f"  Twin entropy diff mean:   {results['comparative']['twin_prime_analysis']['mean_entropy_diff']:.6f}")
    print(f"  Twin Hamming diff mean:   {results['comparative']['twin_prime_analysis']['mean_hamming_diff']:.2f}")
    print(f"  Constant entropy mean:    {results['comparative']['constants_vs_rationals']['constant_entropy_mean']:.4f}")
    print(f"  Rational entropy mean:     {results['comparative']['constants_vs_rationals']['rational_entropy_mean']:.4f}")

    return results


if __name__ == "__main__":
    results = run_study()

    out_path = os.path.join(OUT_DIR, "exact_integer_number_theory.json")
    with open(out_path, "w") as f:
        json.dump(results, f, indent=2, default=str)
    print(f"\nResults saved to {out_path}")

    print(f"\n{'='*90}")
    print("METHODOLOGY NOTE")
    print(f"{'='*90}")
    print("""
This study uses EXACT INTEGER arithmetic throughout.
  - The Delta-Sigma modulator operates on integer pairs (a, b) representing a/b.
  - The accumulator is (n*a mod b), computed by integer addition and comparison.
  - No Fraction objects, no GCD overhead, no floats.
  - The wobble signature is the TRUE wobble of the exact rational a/b.

For irrationals (pi, e, sqrt(2), phi): we use the generator's exact rational
approximation (e.g., "pi to 15 Machin terms"). This is an exact rational,
not a float. The wobble is the true wobble of that rational.

For rationals (1/p): a=1, b=p. The modulator runs on exact integers.

The binary expansion is computed by integer arithmetic (multiply by 2, compare).
The binary period is the multiplicative order of 2 mod b (capped at 100000).
The substrate projection uses the exact binary expansion bits.

This is the RIGOROUS wobble — uncontaminated by any floating-point arithmetic.
""")
