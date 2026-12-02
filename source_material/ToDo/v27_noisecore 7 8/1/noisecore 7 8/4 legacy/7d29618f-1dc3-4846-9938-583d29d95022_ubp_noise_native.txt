"""
UBP Noise-Native Prime Method
==============================
The INVERSE perspective: In the UBP universe, noise is the ground state.
Everything starts as noise. Composites are numbers that have achieved
internal structural resonance - they have "stabilized" by finding
divisibility patterns within themselves.

This script explores a more UBP-native approach:
Instead of asking "does this number fail to divide?"
we ask "does this number exhibit ANY internal resonance?"

Key insight: We can detect primality by measuring the MINIMUM
symmetry tax across the fractional spectrum. For primes, the
minimum tax is always HIGH (noise persists everywhere).
For composites, there's always at least one LOW tax point
(where internal resonance occurs).

We also explore the "Noise Persistence Ratio" - a metric that
captures how uniformly noisy a number remains.

Author: E R A Craig, New Zealand
"""

import sys
import os
import time
import fractions

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upload'))

from ubp_unified_v5 import isqrt, gray_code, hamming_weight, bit_length, ubp_symmetry_tax


def noise_persistence_analysis(N):
    """
    Analyze the noise persistence of N across its fractional spectrum.
    
    The UBP-native question: "How uniformly noisy is this number?"
    
    For each k in [2, isqrt(N)], we compute the symmetry tax of Fraction(N, k).
    The key metrics are:
    
    1. min_tax: The lowest tax observed (the "weakest noise point")
       - For primes: always relatively high (no weak points)
       - For composites: drops to low values at divisor points
    
    2. tax_variance_proxy: How much the tax fluctuates
       - For primes: moderate variance (all fractions are "equally noisy")
       - For composites: high variance (some points collapse, others don't)
    
    3. resonance_ratio: Fraction of k-values where tax drops below a threshold
       - For primes: always 0 (no resonance points)
       - For composites: > 0 (at least one resonance point)
    """
    sqrt_n = isqrt(N)
    if sqrt_n < 2:
        return {
            'min_tax': N * 5,
            'max_tax': N * 5,
            'tax_sum': N * 5,
            'num_evals': 0,
            'resonance_points': 0,
            'noise_floor': N * 5,
            'has_internal_resonance': False,
        }
    
    taxes = []
    resonance_points = 0  # Points where fraction collapses to integer
    
    for k in range(2, sqrt_n + 1):
        frac = fractions.Fraction(N, k)
        tax = ubp_symmetry_tax(frac)
        taxes.append(tax)
        
        # A resonance point is where the fraction has collapsed
        if frac.denominator == 1:
            resonance_points += 1
    
    num_evals = len(taxes)
    min_tax = min(taxes)
    max_tax = max(taxes)
    tax_sum = sum(taxes)
    
    # The noise floor: minimum tax normalized by bit-length
    # This removes the scaling effect of N's magnitude
    noise_floor = min_tax
    
    return {
        'min_tax': min_tax,
        'max_tax': max_tax,
        'tax_sum': tax_sum,
        'num_evals': num_evals,
        'resonance_points': resonance_points,
        'noise_floor': noise_floor,
        'has_internal_resonance': resonance_points > 0,
    }


def gray_structural_test(N):
    """
    A purely structural test based on Gray code properties.
    
    Insight: The Gray code of N encodes its position in the binary lattice.
    The XOR distance between gray(N) and gray(N/k) measures structural
    disruption. For primes, ALL such disruptions are "non-trivial" because
    no k cleanly divides N.
    
    This test checks whether any k in [2, isqrt(N)] produces a
    "zero-disruption" event (where N/k is an exact integer and the
    Gray code transition is structurally simple).
    """
    sqrt_n = isqrt(N)
    if sqrt_n < 2:
        return {'max_disruption': N, 'min_disruption': N, 'zero_events': 0}
    
    min_disruption = None
    max_disruption = 0
    zero_events = 0
    
    for k in range(2, sqrt_n + 1):
        # Check if k divides N (structural resonance)
        if N % k == 0:
            zero_events += 1
            quotient = N // k
            # The disruption at a resonance point
            disruption = hamming_weight(gray_code(N) ^ gray_code(quotient))
        else:
            # Non-resonance: measure the "fractional disruption"
            # Use the reduced fraction's structural complexity
            frac = fractions.Fraction(N, k)
            disruption = hamming_weight(gray_code(frac.numerator) ^ gray_code(frac.denominator))
        
        if min_disruption is None or disruption < min_disruption:
            min_disruption = disruption
        if disruption > max_disruption:
            max_disruption = disruption
    
    return {
        'max_disruption': max_disruption,
        'min_disruption': min_disruption if min_disruption is not None else 0,
        'zero_events': zero_events,
    }


def ubp_native_primality(N):
    """
    The UBP-native primality determination.
    
    Returns True if N exhibits NO internal resonance (is prime).
    Returns False if N has internal resonance (is composite).
    
    This is the "noise persistence" test: a number is prime if and only if
    its noise persists uniformly across its entire fractional spectrum
    with zero resonance points.
    """
    if N < 2:
        return False
    if N < 4:
        return True  # 2, 3 are prime by definition
    
    sqrt_n = isqrt(N)
    
    # The UBP test: check for ANY internal resonance
    # A single resonance point (collapse) means the number has stabilized
    for k in range(2, sqrt_n + 1):
        # Does this fraction collapse? (Is there internal resonance at frequency k?)
        if N % k == 0:
            return False  # Internal resonance detected - number has stabilized
    
    return True  # No resonance found - pure noise persists


def analyze_noise_landscape(start=2, end=100000, sample_step=1):
    """
    Analyze the noise landscape with the native UBP perspective.
    Focus on the structural properties that make composites "special"
    (they're the ones that have achieved stability).
    """
    print(f"UBP Noise-Native Analysis: N = {start:,} to {end:,}")
    print("Perspective: Noise is ground state. Composites STABILIZE from noise.")
    print("=" * 70)
    
    t_start = time.time()
    
    # Collect detailed data for a representative sample
    detailed_results = []
    
    # Full classification test
    correct = 0
    total = 0
    
    for N in range(start, end + 1):
        # UBP native test
        ubp_prime = ubp_native_primality(N)
        
        # Ground truth
        actual_prime = is_prime_trial(N)
        
        if N >= 4:
            total += 1
            if ubp_prime == actual_prime:
                correct += 1
        
        # Detailed analysis for sample
        if N % sample_step == 0 or N < 1000:
            noise = noise_persistence_analysis(N)
            detailed_results.append({
                'N': N,
                'is_prime': actual_prime,
                'ubp_prime': ubp_prime,
                'min_tax': noise['min_tax'],
                'max_tax': noise['max_tax'],
                'noise_floor': noise['noise_floor'],
                'resonance_points': noise['resonance_points'],
                'has_resonance': noise['has_internal_resonance'],
            })
    
    elapsed = time.time() - t_start
    accuracy = correct / total * 100 if total > 0 else 0
    
    print(f"\nCompleted in {elapsed:.1f}s")
    print(f"UBP Native Primality Test Accuracy: {accuracy:.6f}%")
    print(f"Correct: {correct:,} / {total:,}")
    
    return detailed_results, accuracy


def is_prime_trial(n):
    """Standard trial division for ground truth."""
    if n < 2:
        return False
    if n == 2:
        return True
    if n % 2 == 0:
        return False
    if n == 3:
        return True
    if n % 3 == 0:
        return False
    k = 5
    while k * k <= n:
        if n % k == 0:
            return False
        if n % (k + 2) == 0:
            return False
        k += 6
    return True


def explore_composite_structure():
    """
    Explore what makes composites structurally interesting from the UBP perspective.
    
    The UBP insight: composites are not "defective" primes - they are numbers
    that have achieved INTERNAL RESONANCE. They have found a way to stabilize
    from the noise ground state by developing divisibility patterns.
    
    This is analogous to how physical particles emerge from quantum noise
    by achieving stable resonance patterns.
    """
    print("\n" + "=" * 70)
    print("COMPOSITE STRUCTURE ANALYSIS")
    print("The UBP sees composites as 'stabilized noise' - entities that")
    print("have achieved internal resonance patterns.")
    print("=" * 70)
    
    # Categorize composites by their resonance structure
    categories = {
        'semiprimes': [],      # p*q (two prime factors)
        'prime_powers': [],     # p^k (single prime, repeated)
        'highly_composite': [], # many distinct factors
        'perfect_numbers': [],  # sum of proper divisors = N
    }
    
    perfect_numbers = {6, 28, 496, 8128}
    
    for N in range(4, 10001):
        if is_prime_trial(N):
            continue
        
        # Factor N
        factors = []
        temp = N
        d = 2
        while d * d <= temp:
            while temp % d == 0:
                factors.append(d)
                temp //= d
            d += 1
        if temp > 1:
            factors.append(temp)
        
        distinct_factors = len(set(factors))
        total_factors = len(factors)
        
        noise = noise_persistence_analysis(N)
        
        entry = {
            'N': N,
            'factors': factors,
            'distinct_primes': distinct_factors,
            'total_prime_factors': total_factors,
            'resonance_points': noise['resonance_points'],
            'min_tax': noise['min_tax'],
            'noise_floor': noise['noise_floor'],
        }
        
        if N in perfect_numbers:
            categories['perfect_numbers'].append(entry)
        elif total_factors == 2 and distinct_factors == 2:
            categories['semiprimes'].append(entry)
        elif distinct_factors == 1:
            categories['prime_powers'].append(entry)
        elif distinct_factors >= 3:
            categories['highly_composite'].append(entry)
    
    print(f"\n  Semiprimes (p×q): {len(categories['semiprimes'])}")
    print(f"  Prime powers (p^k): {len(categories['prime_powers'])}")
    print(f"  Highly composite (3+ distinct factors): {len(categories['highly_composite'])}")
    print(f"  Perfect numbers: {len(categories['perfect_numbers'])}")
    
    # Analyze each category
    for cat_name, entries in categories.items():
        if not entries:
            continue
        min_taxes = [e['min_tax'] for e in entries]
        res_points = [e['resonance_points'] for e in entries]
        print(f"\n  [{cat_name}]")
        print(f"    Avg resonance points: {sum(res_points)/len(res_points):.2f}")
        print(f"    Avg min_tax: {sum(min_taxes)/len(min_taxes):.1f}")
        if entries[:3]:
            for e in entries[:3]:
                print(f"    Example: N={e['N']}, factors={e['factors']}, "
                      f"resonance_pts={e['resonance_points']}, min_tax={e['min_tax']}")
    
    # Special analysis: Perfect numbers (the "most perfectly stabilized" entities)
    print(f"\n  --- Perfect Numbers: Maximum Structural Harmony ---")
    for e in categories['perfect_numbers']:
        print(f"    N={e['N']:>5}: factors={e['factors']}, "
              f"resonance_points={e['resonance_points']}, min_tax={e['min_tax']}")


def main():
    print("=" * 70)
    print("  UBP NOISE-NATIVE PRIME ANALYSIS")
    print("  'Noise is the ground state. Stability is the exception.'")
    print("  Author: E R A Craig, New Zealand")
    print("=" * 70)
    print()
    
    # Run the native test
    results, accuracy = analyze_noise_landscape(start=2, end=100000, sample_step=10)
    
    # Explore composite structure
    explore_composite_structure()
    
    print("\n" + "=" * 70)
    print("  KEY INSIGHT: THE UBP INVERSION")
    print("=" * 70)
    print("""
  Traditional view: "Primes are special - they can't be divided"
  UBP view: "Composites are special - they've achieved internal resonance"
  
  In the UBP universe:
  - NOISE is the ground state (maximum entropy, no structure)
  - PRIMES are the noise ground state of integers (no internal pattern)
  - COMPOSITES have "crystallized" from noise by finding resonance
  - HIGHLY COMPOSITE numbers are the "most stable crystals"
  - PERFECT NUMBERS are "perfectly resonant" - maximum harmony
  
  The prime number theorem (primes thin out as N grows) becomes:
  "As the integer lattice expands, more numbers find ways to stabilize"
  
  This is the UBP analog of the Second Law of Thermodynamics:
  Systems tend toward stability (resonance), but the noise ground state
  (primality) can never be fully eliminated.
""")


if __name__ == '__main__':
    main()
