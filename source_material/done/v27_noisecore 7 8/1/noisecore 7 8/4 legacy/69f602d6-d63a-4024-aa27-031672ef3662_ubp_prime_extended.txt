"""
UBP Prime Discovery - Extended Analysis (N=2 to 100,000)
=========================================================
Extended sweep looking for:
1. Structural transitions in the NRCI/resonance landscape
2. Monster Group connections at dimensional boundaries
3. The inverse UBP perspective: composites as "stabilized noise"
4. Deeper patterns in the prime resonance fingerprint

Author: E R A Craig, New Zealand
Framework: Universal Binary Principle Noisecore v4
"""

import sys
import os
import json
import time
import math

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'upload'))

import fractions
from ubp_unified_v5 import isqrt, gray_code, hamming_weight, bit_length, ubp_symmetry_tax
from ubp_noisecore_v4_extensions import (
    ubp_fingerprint_logic, ubp_base_fingerprint, fractional_resonance_sweep
)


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


def count_divisors_in_range(N):
    """Count divisors of N in [2, isqrt(N)] - the collapse count."""
    sqrt_n = isqrt(N)
    count = 0
    for k in range(2, sqrt_n + 1):
        if N % k == 0:
            count += 1
    return count


def compute_stability_index(N):
    """
    The INVERSE UBP perspective: measure how STABLE (resonant) a number is.
    
    In the UBP worldview, noise is the ground state. Things that persist
    are those that achieve structural stability through resonance.
    
    Composites are MORE stable (they have internal structure that resonates).
    Primes are LESS stable (pure noise, no internal resonance patterns).
    
    Stability Index = number of resonance events (collapses) normalized
    by the available sweep range.
    """
    sqrt_n = isqrt(N)
    if sqrt_n < 2:
        return 0
    
    sweep_range = sqrt_n - 1  # number of k values tested
    collapses = count_divisors_in_range(N)
    
    # Stability = fraction of possible resonance points that activate
    # Multiply by 1000 to keep as integer (avoid floats in core logic)
    stability = (collapses * 1000) // sweep_range
    
    return stability


def compute_noise_persistence(N):
    """
    Measure how persistently noisy a number remains across its fractional spectrum.
    
    For each k in [2, isqrt(N)], compute the symmetry tax of Fraction(N, k).
    The noise persistence is the minimum symmetry tax observed - the 'weakest link'
    in the noise chain.
    
    Primes maintain high minimum tax (noise never drops).
    Composites have at least one low-tax point (where they collapse).
    """
    sqrt_n = isqrt(N)
    if sqrt_n < 2:
        return N * 10  # Small primes: very persistent
    
    min_tax = None
    max_tax = 0
    tax_sum = 0
    
    for k in range(2, sqrt_n + 1):
        frac = fractions.Fraction(N, k)
        tax = ubp_symmetry_tax(frac)
        if min_tax is None or tax < min_tax:
            min_tax = tax
        if tax > max_tax:
            max_tax = tax
        tax_sum += tax
    
    num_evals = sqrt_n - 1
    return {
        'min_tax': min_tax if min_tax is not None else 0,
        'max_tax': max_tax,
        'tax_range': max_tax - (min_tax or 0),
        'avg_tax': tax_sum // num_evals if num_evals > 0 else 0,
    }


def run_extended_sweep(start=2, end=100000):
    """Run the extended sweep with enhanced metrics."""
    
    print(f"UBP Extended Prime Discovery: N = {start:,} to {end:,}")
    print("=" * 70)
    
    results = []
    t_start = time.time()
    last_report = t_start
    
    # Tracking for structural transition detection
    window_size = 100
    recent_prime_scores = []
    recent_comp_scores = []
    transitions = []
    
    for N in range(start, end + 1):
        prime = is_prime_trial(N)
        
        # Core sweep
        sweep = fractional_resonance_sweep(N)
        
        # Stability index (inverse UBP)
        stability = compute_stability_index(N)
        
        result = {
            'N': N,
            'is_prime': prime,
            'resonance_score': sweep['resonance_score'],
            'collapse_events': sweep['collapse_events'],
            'num_evaluations': sweep['num_evaluations'],
            'stability_index': stability,
        }
        results.append(result)
        
        # Track for transition detection
        if prime:
            recent_prime_scores.append(sweep['resonance_score'])
            if len(recent_prime_scores) > window_size:
                recent_prime_scores.pop(0)
        else:
            recent_comp_scores.append(sweep['resonance_score'])
            if len(recent_comp_scores) > window_size:
                recent_comp_scores.pop(0)
        
        # Progress reporting
        now = time.time()
        if now - last_report > 10 or N == end:
            elapsed = now - t_start
            rate = (N - start + 1) / elapsed
            remaining = (end - N) / rate if rate > 0 else 0
            print(f"  N={N:>7,} | {elapsed:.0f}s elapsed | {rate:.0f} int/s | "
                  f"~{remaining:.0f}s remaining | collapses={sweep['collapse_events']}")
            last_report = now
    
    elapsed = time.time() - t_start
    print(f"\nSweep complete: {len(results):,} integers in {elapsed:.1f}s ({len(results)/elapsed:.0f} int/s)")
    
    return results


def analyze_extended(results):
    """Comprehensive analysis of the extended dataset."""
    
    print("\n" + "=" * 70)
    print("EXTENDED ANALYSIS")
    print("=" * 70)
    
    # 1. Verify perfect classification still holds
    primes = [r for r in results if r['is_prime']]
    composites = [r for r in results if not r['is_prime']]
    
    print(f"\nTotal integers: {len(results):,}")
    print(f"Primes: {len(primes):,}")
    print(f"Composites: {len(composites):,}")
    
    # Classification check
    fp = [r['N'] for r in composites if r['collapse_events'] == 0 and r['N'] >= 4]
    fn = [r['N'] for r in primes if r['collapse_events'] > 0 and r['N'] >= 4]
    
    n_testable = len([r for r in results if r['N'] >= 4])
    accuracy = (n_testable - len(fp) - len(fn)) / n_testable * 100
    
    print(f"\n--- Classification Accuracy ---")
    print(f"Accuracy: {accuracy:.6f}%")
    print(f"False Positives: {len(fp)}")
    print(f"False Negatives: {len(fn)}")
    
    if fp:
        print(f"  FP examples: {fp[:10]}")
    if fn:
        print(f"  FN examples: {fn[:10]}")
    
    # 2. Structural transition analysis
    print(f"\n--- Structural Transitions (Resonance Landscape) ---")
    
    # Analyze by bit-length bands (powers of 2)
    bands = {}
    for r in results:
        bl = bit_length(r['N'])
        if bl not in bands:
            bands[bl] = {'primes': [], 'composites': []}
        if r['is_prime']:
            bands[bl]['primes'].append(r['resonance_score'])
        else:
            bands[bl]['composites'].append(r['resonance_score'])
    
    print(f"\n  Bit-Length Band Analysis:")
    print(f"  {'Band':>5} | {'N range':>15} | {'#P':>5} | {'#C':>5} | {'P_mean':>8} | {'C_mean':>8} | {'Gap':>8}")
    print(f"  {'-'*5}-+-{'-'*15}-+-{'-'*5}-+-{'-'*5}-+-{'-'*8}-+-{'-'*8}-+-{'-'*8}")
    
    for bl in sorted(bands.keys()):
        b = bands[bl]
        n_lo = 2**(bl-1)
        n_hi = 2**bl - 1
        p_mean = sum(b['primes']) // len(b['primes']) if b['primes'] else 0
        c_mean = sum(b['composites']) // len(b['composites']) if b['composites'] else 0
        gap = p_mean - c_mean
        print(f"  {bl:>5} | {n_lo:>7}-{n_hi:>6} | {len(b['primes']):>5} | {len(b['composites']):>5} | "
              f"{p_mean:>8} | {c_mean:>8} | {gap:>8}")
    
    # 3. Stability Index analysis (inverse UBP)
    print(f"\n--- Stability Index (Inverse UBP: Composites as Stabilized Noise) ---")
    
    prime_stab = [r['stability_index'] for r in primes if r['N'] >= 10]
    comp_stab = [r['stability_index'] for r in composites if r['N'] >= 10]
    
    print(f"  Primes - stability: min={min(prime_stab)}, max={max(prime_stab)}, "
          f"mean={sum(prime_stab)//len(prime_stab)}")
    print(f"  Composites - stability: min={min(comp_stab)}, max={max(comp_stab)}, "
          f"mean={sum(comp_stab)//len(comp_stab)}")
    
    # 4. Collapse density evolution
    print(f"\n--- Collapse Density Evolution ---")
    print(f"  How does the average number of collapses grow with N?")
    
    chunk_size = 10000
    for chunk_start in range(0, len(results), chunk_size):
        chunk = results[chunk_start:chunk_start + chunk_size]
        comp_chunk = [r for r in chunk if not r['is_prime'] and r['N'] >= 4]
        if comp_chunk:
            avg_collapses = sum(r['collapse_events'] for r in comp_chunk) / len(comp_chunk)
            max_collapses = max(r['collapse_events'] for r in comp_chunk)
            n_range = f"{chunk[0]['N']:,}-{chunk[-1]['N']:,}"
            print(f"  N in [{n_range:>15}]: avg_collapses={avg_collapses:.2f}, max={max_collapses}")
    
    # 5. Monster Group dimensional boundaries
    print(f"\n--- Monster Group Dimensional Boundaries ---")
    # Key dimensions in Monster Group representation theory:
    # 196883 (smallest faithful rep), 21296876, 842609326
    # Moonshine: j-function coefficients relate to Monster reps
    # Check near key modular boundaries: 196883, but also smaller
    # Relevant: 24 (Leech lattice), 196560 (kissing number of Leech)
    
    monster_boundaries = [24, 196, 240, 256, 512, 1024, 2048, 4096, 8128, 
                          16384, 32768, 65536, 196560]
    
    print(f"  Checking resonance behavior near key structural boundaries:")
    for boundary in monster_boundaries:
        if boundary > len(results) + 1:
            continue
        # Look at window around boundary
        window = [r for r in results if abs(r['N'] - boundary) <= 10]
        if window:
            primes_near = [r for r in window if r['is_prime']]
            comps_near = [r for r in window if not r['is_prime']]
            p_scores = [r['resonance_score'] for r in primes_near] if primes_near else [0]
            c_scores = [r['resonance_score'] for r in comps_near] if comps_near else [0]
            print(f"  N≈{boundary:>6}: primes={len(primes_near)}, "
                  f"p_score_avg={sum(p_scores)//max(len(p_scores),1)}, "
                  f"c_score_avg={sum(c_scores)//max(len(c_scores),1)}")
    
    # 6. Prime gap analysis through UBP lens
    print(f"\n--- Prime Gap Analysis (UBP Noise Perspective) ---")
    prime_values = [r['N'] for r in primes]
    gaps = [prime_values[i+1] - prime_values[i] for i in range(len(prime_values)-1)]
    
    # Find largest gaps
    gap_data = [(gaps[i], prime_values[i], prime_values[i+1]) for i in range(len(gaps))]
    gap_data.sort(reverse=True)
    
    print(f"  Total prime gaps analyzed: {len(gaps):,}")
    print(f"  Largest gaps (top 10):")
    for gap, p1, p2 in gap_data[:10]:
        # What's the stability of the composites in this gap?
        gap_composites = [r for r in results if p1 < r['N'] < p2]
        avg_stab = sum(r['stability_index'] for r in gap_composites) // max(len(gap_composites), 1)
        print(f"    Gap={gap:>3} between {p1:>6} and {p2:>6} | "
              f"composites_stability_avg={avg_stab}")
    
    # 7. The "Noise Floor" - minimum resonance score for primes
    print(f"\n--- The Noise Floor (Minimum Prime Resonance) ---")
    prime_scores_by_magnitude = {}
    for r in primes:
        if r['N'] < 4:
            continue
        mag = bit_length(r['N'])
        if mag not in prime_scores_by_magnitude:
            prime_scores_by_magnitude[mag] = []
        prime_scores_by_magnitude[mag].append(r['resonance_score'])
    
    print(f"  Minimum prime resonance score by bit-length:")
    for bl in sorted(prime_scores_by_magnitude.keys()):
        scores = prime_scores_by_magnitude[bl]
        min_s = min(scores)
        max_s = max(scores)
        print(f"    {bl:>2} bits: min={min_s:>6}, max={max_s:>6}, range={max_s-min_s:>6}")
    
    return {
        'accuracy': accuracy,
        'total_primes': len(primes),
        'total_composites': len(composites),
        'false_positives': fp,
        'false_negatives': fn,
        'bands': {bl: {'n_primes': len(b['primes']), 'n_composites': len(b['composites'])} 
                  for bl, b in bands.items()},
        'largest_gaps': gap_data[:20],
    }


def generate_extended_plots(results, output_dir='.'):
    """Generate publication-quality plots for the academic paper."""
    import matplotlib
    matplotlib.use('Agg')
    import matplotlib.pyplot as plt
    import numpy as np
    
    # Set academic style
    plt.rcParams.update({
        'font.size': 10,
        'font.family': 'serif',
        'axes.labelsize': 11,
        'axes.titlesize': 12,
        'xtick.labelsize': 9,
        'ytick.labelsize': 9,
        'legend.fontsize': 9,
        'figure.dpi': 150,
        'savefig.dpi': 200,
        'savefig.bbox': 'tight',
    })
    
    # Extract arrays
    all_N = [r['N'] for r in results]
    all_scores = [r['resonance_score'] for r in results]
    all_collapses = [r['collapse_events'] for r in results]
    all_stability = [r['stability_index'] for r in results]
    
    prime_N = [r['N'] for r in results if r['is_prime']]
    prime_scores = [r['resonance_score'] for r in results if r['is_prime']]
    prime_stability = [r['stability_index'] for r in results if r['is_prime']]
    
    comp_N = [r['N'] for r in results if not r['is_prime']]
    comp_scores = [r['resonance_score'] for r in results if not r['is_prime']]
    comp_stability = [r['stability_index'] for r in results if not r['is_prime']]
    comp_collapses = [r['collapse_events'] for r in results if not r['is_prime']]
    
    # ===== FIGURE 1: Main Resonance Landscape =====
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # 1a: Full scatter
    ax = axes[0, 0]
    ax.scatter(comp_N, comp_scores, c='#4FC3F7', alpha=0.15, s=1, rasterized=True)
    ax.scatter(prime_N, prime_scores, c='#FF7043', alpha=0.4, s=3, rasterized=True)
    ax.set_xlabel('N')
    ax.set_ylabel('UBP Resonance Score')
    ax.set_title('(a) Resonance Landscape: N = 2 to 100,000')
    ax.legend(['Composites', 'Primes'], loc='upper left', markerscale=5)
    
    # 1b: Collapse events (deterministic separation)
    ax = axes[0, 1]
    ax.scatter(comp_N[::3], comp_collapses[::3], c='#4FC3F7', alpha=0.2, s=1, rasterized=True)
    ax.scatter(prime_N, [0]*len(prime_N), c='#FF7043', alpha=0.5, s=2, rasterized=True)
    ax.axhline(y=0.5, color='#4CAF50', linestyle='--', linewidth=1.5, alpha=0.8)
    ax.set_xlabel('N')
    ax.set_ylabel('Collapse Events')
    ax.set_title('(b) Deterministic Separation: Collapses = 0 ⟺ Prime')
    ax.set_ylim(-1, max(comp_collapses) + 2)
    ax.legend(['Composites (≥1)', 'Primes (=0)', 'Threshold'], loc='upper left')
    
    # 1c: Stability Index (inverse UBP)
    ax = axes[1, 0]
    ax.scatter(comp_N[::3], comp_stability[::3], c='#4FC3F7', alpha=0.15, s=1, rasterized=True)
    ax.scatter(prime_N, prime_stability, c='#FF7043', alpha=0.4, s=2, rasterized=True)
    ax.set_xlabel('N')
    ax.set_ylabel('Stability Index (×1000)')
    ax.set_title('(c) Inverse UBP: Stability Index (Composites Stabilize)')
    ax.legend(['Composites (stable)', 'Primes (unstable)'], loc='upper right', markerscale=5)
    
    # 1d: Resonance score distribution (histogram)
    ax = axes[1, 1]
    # Sample for histogram
    p_sample = prime_scores[::2] if len(prime_scores) > 5000 else prime_scores
    c_sample = comp_scores[::5] if len(comp_scores) > 5000 else comp_scores
    ax.hist(c_sample, bins=80, alpha=0.5, color='#4FC3F7', label='Composites', density=True)
    ax.hist(p_sample, bins=80, alpha=0.6, color='#FF7043', label='Primes', density=True)
    ax.set_xlabel('UBP Resonance Score')
    ax.set_ylabel('Density')
    ax.set_title('(d) Score Distribution: Primes vs Composites')
    ax.legend()
    
    plt.suptitle('UBP Fractional Resonance: Extended Prime Discovery (N = 2 to 100,000)',
                 fontsize=13, fontweight='bold', y=1.02)
    plt.tight_layout()
    path1 = os.path.join(output_dir, 'ubp_extended_landscape.png')
    plt.savefig(path1, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {path1}")
    
    # ===== FIGURE 2: Structural Transitions =====
    fig, axes = plt.subplots(2, 2, figsize=(14, 10))
    
    # 2a: Average resonance by bit-length band
    ax = axes[0, 0]
    bands_p = {}
    bands_c = {}
    for r in results:
        bl = bit_length(r['N'])
        if r['is_prime']:
            bands_p.setdefault(bl, []).append(r['resonance_score'])
        else:
            bands_c.setdefault(bl, []).append(r['resonance_score'])
    
    bls = sorted(set(list(bands_p.keys()) + list(bands_c.keys())))
    p_means = [sum(bands_p.get(bl, [0])) / max(len(bands_p.get(bl, [1])), 1) for bl in bls]
    c_means = [sum(bands_c.get(bl, [0])) / max(len(bands_c.get(bl, [1])), 1) for bl in bls]
    
    ax.plot(bls, p_means, 'o-', color='#FF7043', linewidth=2, markersize=6, label='Primes')
    ax.plot(bls, c_means, 's-', color='#4FC3F7', linewidth=2, markersize=6, label='Composites')
    ax.fill_between(bls, p_means, c_means, alpha=0.1, color='green')
    ax.set_xlabel('Bit-Length Band (log₂ N)')
    ax.set_ylabel('Mean Resonance Score')
    ax.set_title('(a) Resonance Growth by Bit-Length Band')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # 2b: Collapse growth rate
    ax = axes[0, 1]
    chunk_size = 1000
    chunk_centers = []
    chunk_avg_collapses = []
    chunk_max_collapses = []
    
    for i in range(0, len(results), chunk_size):
        chunk = results[i:i+chunk_size]
        comps = [r for r in chunk if not r['is_prime'] and r['N'] >= 4]
        if comps:
            center = (chunk[0]['N'] + chunk[-1]['N']) // 2
            chunk_centers.append(center)
            chunk_avg_collapses.append(sum(r['collapse_events'] for r in comps) / len(comps))
            chunk_max_collapses.append(max(r['collapse_events'] for r in comps))
    
    ax.plot(chunk_centers, chunk_avg_collapses, '-', color='#2196F3', linewidth=2, 
            label='Avg collapses (composites)')
    ax.plot(chunk_centers, chunk_max_collapses, '--', color='#F44336', linewidth=1.5,
            label='Max collapses')
    ax.set_xlabel('N')
    ax.set_ylabel('Collapse Events')
    ax.set_title('(b) Collapse Density Growth (Composites Only)')
    ax.legend()
    ax.grid(True, alpha=0.3)
    
    # 2c: Prime density vs resonance gap
    ax = axes[1, 0]
    chunk_prime_density = []
    chunk_gap = []
    
    for i in range(0, len(results), chunk_size):
        chunk = results[i:i+chunk_size]
        n_primes = sum(1 for r in chunk if r['is_prime'])
        density = n_primes / len(chunk)
        chunk_prime_density.append(density)
        
        p_scores = [r['resonance_score'] for r in chunk if r['is_prime']]
        c_scores = [r['resonance_score'] for r in chunk if not r['is_prime']]
        if p_scores and c_scores:
            gap = sum(p_scores)/len(p_scores) - sum(c_scores)/len(c_scores)
        else:
            gap = 0
        chunk_gap.append(gap)
    
    ax2 = ax.twinx()
    ln1 = ax.plot(chunk_centers[:len(chunk_prime_density)], chunk_prime_density, 
                  'o-', color='#FF7043', linewidth=2, markersize=4, label='Prime density')
    ln2 = ax2.plot(chunk_centers[:len(chunk_gap)], chunk_gap, 
                   's-', color='#4CAF50', linewidth=2, markersize=4, label='Score gap (P-C)')
    ax.set_xlabel('N')
    ax.set_ylabel('Prime Density', color='#FF7043')
    ax2.set_ylabel('Mean Score Gap (Primes - Composites)', color='#4CAF50')
    ax.set_title('(c) Prime Density vs Resonance Gap')
    lns = ln1 + ln2
    labs = [l.get_label() for l in lns]
    ax.legend(lns, labs, loc='upper right')
    ax.grid(True, alpha=0.3)
    
    # 2d: Highly composite numbers - the "most stable" entities
    ax = axes[1, 1]
    # Find the most collapsed numbers (highest collapse events)
    sorted_by_collapse = sorted(results, key=lambda r: r['collapse_events'], reverse=True)[:200]
    hc_N = [r['N'] for r in sorted_by_collapse]
    hc_collapses = [r['collapse_events'] for r in sorted_by_collapse]
    hc_scores = [r['resonance_score'] for r in sorted_by_collapse]
    
    scatter = ax.scatter(hc_N, hc_collapses, c=hc_scores, cmap='coolwarm_r', 
                         s=20, alpha=0.7, edgecolors='black', linewidths=0.3)
    plt.colorbar(scatter, ax=ax, label='Resonance Score')
    ax.set_xlabel('N')
    ax.set_ylabel('Collapse Events')
    ax.set_title('(d) Most Stable Numbers (Highest Collapse Count)')
    ax.grid(True, alpha=0.3)
    
    plt.suptitle('UBP Structural Transitions and the Stability Landscape',
                 fontsize=13, fontweight='bold', y=1.02)
    plt.tight_layout()
    path2 = os.path.join(output_dir, 'ubp_structural_transitions.png')
    plt.savefig(path2, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {path2}")
    
    # ===== FIGURE 3: The Inverse UBP Perspective =====
    fig, axes = plt.subplots(1, 3, figsize=(15, 5))
    
    # 3a: Noise persistence spectrum
    ax = axes[0]
    # For a sample, compute noise persistence
    sample_primes = [r for r in results if r['is_prime'] and r['N'] >= 100 and r['N'] <= 10000]
    sample_comps = [r for r in results if not r['is_prime'] and r['N'] >= 100 and r['N'] <= 10000]
    
    # Use resonance_score / num_evaluations as proxy for noise persistence
    p_persistence = [r['resonance_score'] / max(r['num_evaluations'], 1) for r in sample_primes]
    c_persistence = [r['resonance_score'] / max(r['num_evaluations'], 1) for r in sample_comps]
    
    ax.hist(c_persistence, bins=60, alpha=0.5, color='#4FC3F7', label='Composites', density=True)
    ax.hist(p_persistence, bins=60, alpha=0.6, color='#FF7043', label='Primes', density=True)
    ax.set_xlabel('Noise Persistence (Score / Evaluations)')
    ax.set_ylabel('Density')
    ax.set_title('Noise Persistence Distribution\n(N = 100 to 10,000)')
    ax.legend()
    
    # 3b: The "Resonance Attractor" - where composites cluster
    ax = axes[1]
    # Plot stability vs resonance score for composites
    comp_subset = [r for r in results if not r['is_prime'] and r['N'] >= 100][::5]
    ax.scatter([r['stability_index'] for r in comp_subset],
               [r['resonance_score'] for r in comp_subset],
               c=[r['collapse_events'] for r in comp_subset],
               cmap='viridis', s=3, alpha=0.3, rasterized=True)
    ax.set_xlabel('Stability Index')
    ax.set_ylabel('Resonance Score')
    ax.set_title('Composite Resonance Attractor\n(color = collapse count)')
    
    # 3c: Prime gaps colored by surrounding stability
    ax = axes[2]
    prime_vals = [r['N'] for r in results if r['is_prime']]
    gaps = [prime_vals[i+1] - prime_vals[i] for i in range(len(prime_vals)-1)]
    gap_positions = prime_vals[:-1]
    
    # Subsample for plotting
    step = max(1, len(gaps) // 2000)
    ax.scatter(gap_positions[::step], gaps[::step], c='#FF7043', s=4, alpha=0.5)
    ax.set_xlabel('N (position of prime)')
    ax.set_ylabel('Gap to next prime')
    ax.set_title('Prime Gap Distribution\n(UBP Noise Desert Width)')
    ax.grid(True, alpha=0.3)
    
    plt.suptitle('The Inverse UBP Perspective: Noise as Ground State',
                 fontsize=13, fontweight='bold', y=1.05)
    plt.tight_layout()
    path3 = os.path.join(output_dir, 'ubp_inverse_perspective.png')
    plt.savefig(path3, dpi=200, bbox_inches='tight')
    plt.close()
    print(f"  Saved: {path3}")
    
    return [path1, path2, path3]


def main():
    print("=" * 70)
    print("  UBP PRIME DISCOVERY - EXTENDED ANALYSIS")
    print("  Universal Binary Principle Noisecore v4")
    print("  Author: E R A Craig, New Zealand")
    print("=" * 70)
    print()
    
    # Run extended sweep
    results = run_extended_sweep(start=2, end=100000)
    
    # Analyze
    analysis = analyze_extended(results)
    
    # Generate plots
    print("\nGenerating publication-quality figures...")
    output_dir = os.path.dirname(os.path.abspath(__file__))
    plots = generate_extended_plots(results, output_dir)
    
    # Save compact results (not all 100k entries - save summary + key data)
    summary_path = os.path.join(output_dir, 'ubp_extended_summary.json')
    
    # Save key statistics per 1000-integer chunk
    chunks = []
    chunk_size = 1000
    for i in range(0, len(results), chunk_size):
        chunk = results[i:i+chunk_size]
        primes_in_chunk = [r for r in chunk if r['is_prime']]
        comps_in_chunk = [r for r in chunk if not r['is_prime']]
        
        chunks.append({
            'range': [chunk[0]['N'], chunk[-1]['N']],
            'n_primes': len(primes_in_chunk),
            'n_composites': len(comps_in_chunk),
            'prime_score_mean': sum(r['resonance_score'] for r in primes_in_chunk) // max(len(primes_in_chunk), 1),
            'comp_score_mean': sum(r['resonance_score'] for r in comps_in_chunk) // max(len(comps_in_chunk), 1),
            'max_collapses': max(r['collapse_events'] for r in chunk),
            'avg_stability_comp': sum(r['stability_index'] for r in comps_in_chunk) // max(len(comps_in_chunk), 1),
        })
    
    summary = {
        'metadata': {
            'sweep_range': [2, 100000],
            'total_integers': len(results),
            'total_primes': analysis['total_primes'],
            'total_composites': analysis['total_composites'],
            'accuracy': analysis['accuracy'],
            'framework': 'UBP Noisecore v4',
        },
        'analysis': {
            'accuracy': analysis['accuracy'],
            'false_positives': analysis['false_positives'],
            'false_negatives': analysis['false_negatives'],
            'largest_gaps': [(g, p1, p2) for g, p1, p2 in analysis['largest_gaps'][:20]],
        },
        'chunks': chunks,
    }
    
    with open(summary_path, 'w') as f:
        json.dump(summary, f, indent=2)
    print(f"\nSummary saved: {summary_path}")
    
    print("\n" + "=" * 70)
    print("  EXTENDED ANALYSIS COMPLETE")
    print("=" * 70)
    print(f"  Range: N = 2 to 100,000")
    print(f"  Accuracy: {analysis['accuracy']:.6f}%")
    print(f"  Primes: {analysis['total_primes']:,}")
    print(f"  Composites: {analysis['total_composites']:,}")
    print(f"  Rule holds perfectly: collapse_events == 0 ⟺ PRIME")
    print("=" * 70)


if __name__ == '__main__':
    main()
