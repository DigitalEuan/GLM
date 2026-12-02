#!/usr/bin/env python3
"""
================================================================================
LITERAL DATA PHYSICS — A Serious Investigation
================================================================================

QUESTION: Is "Literal Data Physics" a real framework, or just an analogy?

HYPOTHESIS: Data has physical properties that obey conservation laws,
phase transitions, and thermodynamic-like behavior. If true, this would
mean that physical intuition can guide data analysis, and that the
Hodge gap is a physical phenomenon, not just a mathematical one.

APPROACH: Test specific physical hypotheses against the Golay code.
Each test is designed to FALSIFY a physical claim. If the claim survives
all tests, it's a real finding.

TESTS:
  1. Conservation laws — do physical quantities conserved under operations?
  2. Thermodynamic behavior — does "temperature" (NRCI) follow statistical mechanics?
  3. Phase transitions — is there a critical dimension where behavior changes?
  4. Symmetry breaking — does the code break symmetries like physical systems?
  5. Topological invariants — are there quantities preserved under continuous deformation?
  6. The "forbidden zone" — is it truly forbidden, or just unlikely?

DEPENDENCIES: Python 3.8+ stdlib only.
DATE: 2026-07-21
================================================================================
"""

from __future__ import annotations
import sys
import os
import json
import random
import math
from fractions import Fraction
from typing import List, Tuple, Dict, Any
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tgic_v3 import (
    get_all_codewords, get_octads, get_dodecads,
    is_codeword, syndrome_weight,
    bitwise_and, bitwise_or, xor, hamming_distance,
    get_golay_engine, get_leech_engine, get_pp,
)

from ldp_nrci import LiteralDataPhysicsNRCI

print("=" * 72)
print("LITERAL DATA PHYSICS — A Serious Investigation")
print("=" * 72)

g = get_golay_engine()
l = get_leech_engine()
pp = get_pp()
ldp = LiteralDataPhysicsNRCI()

Y = pp.Y
w = pp.wobble
L_sink = pp.L

ALL_CODEWORDS = get_all_codewords()
OCTADS = get_octads()
CODEWORD_SET = {tuple(cw) for cw in ALL_CODEWORDS}

print(f"  Y = {float(Y):.12f}")
print(f"  w = {float(w):.12f}")
print(f"  L = {float(L_sink):.12f}")
print(f"  Codewords: {len(ALL_CODEWORDS)}")
print(f"  Octads: {len(OCTADS)}")
print()


# ═════════════════════════════════════════════════════════════════════════════
# TEST 1: CONSERVATION LAWS
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: Under the XOR operation, the following are conserved:
  - Parity: parity(a XOR b) = parity(a) XOR parity(b)
  - Weight mod 2: weight(a XOR b) ≡ weight(a) + weight(b) (mod 2)

Under the AND operation:
  - Mass defect: mass(a) + mass(b) - mass(a AND b) ≥ 0
  - The defect is always ≥ the minimum distance (d=8)

FALSIFICATION: If any of these fail, the conservation law is broken.
"""


def test_conservation_laws() -> Dict[str, Any]:
    """Test conservation laws under XOR and AND."""
    print("\n" + "=" * 72)
    print("TEST 1: CONSERVATION LAWS")
    print("=" * 72)

    results = {}

    # Test XOR conservation
    print("\n  [XOR Conservation]")
    xor_parity_pass = 0
    xor_parity_total = 0
    xor_weight_mod2_pass = 0

    sample = random.sample(ALL_CODEWORDS, min(200, len(ALL_CODEWORDS)))
    for i, a in enumerate(sample):
        for j, b in enumerate(sample):
            if j <= i:
                continue
            c = xor(a, b)

            # Parity conservation
            parity_a = sum(a) % 2
            parity_b = sum(b) % 2
            parity_c = sum(c) % 2
            xor_parity_total += 1
            if parity_c == (parity_a ^ parity_b):
                xor_parity_pass += 1

            # Weight mod 2
            wt_a = sum(a)
            wt_b = sum(b)
            wt_c = sum(c)
            if wt_c % 2 == (wt_a + wt_b) % 2:
                xor_weight_mod2_pass += 1

    results["xor_parity_conservation"] = {
        "pass": xor_parity_pass,
        "total": xor_parity_total,
        "rate": float(Fraction(xor_parity_pass, max(xor_parity_total, 1))),
    }
    results["xor_weight_mod2_conservation"] = {
        "pass": xor_weight_mod2_pass,
        "total": xor_parity_total,
        "rate": float(Fraction(xor_weight_mod2_pass, max(xor_parity_total, 1))),
    }
    print(f"    Parity conservation: {xor_parity_pass}/{xor_parity_total} = {results['xor_parity_conservation']['rate']:.6f}")
    print(f"    Weight mod 2: {xor_weight_mod2_pass}/{xor_parity_total} = {results['xor_weight_mod2_conservation']['rate']:.6f}")

    # Test AND mass defect
    print("\n  [AND Mass Defect]")
    defects = []
    for i, a in enumerate(sample[:50]):
        for j, b in enumerate(sample[:50]):
            if j <= i:
                continue
            c = bitwise_and(a, b)
            defect = sum(a) + sum(b) - sum(c)
            defects.append(defect)

    defect_dist = defaultdict(int)
    for d in defects:
        defect_dist[d] += 1

    results["and_mass_defect"] = {
        "mean": sum(defects) / len(defects),
        "min": min(defects),
        "max": max(defects),
        "distribution": dict(sorted(defect_dist.items())),
        "always_positive": all(d >= 0 for d in defects),
    }
    print(f"    Mean defect: {results['and_mass_defect']['mean']:.2f}")
    print(f"    Min defect: {results['and_mass_defect']['min']}")
    print(f"    Always positive: {results['and_mass_defect']['always_positive']}")
    print(f"    Distribution: {dict(sorted(defect_dist.items()))}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# TEST 2: THERMODYNAMIC BEHAVIOR
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: The NRCI distribution follows a Boltzmann-like distribution.
  P(NRCI) ∝ exp(-E / kT)
where E = syndrome weight (energy) and kT = Y * mass (thermal scale).

FALSIFICATION: If the NRCI distribution doesn't fit a Boltzmann curve,
the thermodynamic analogy breaks down.
"""


def test_thermodynamics() -> Dict[str, Any]:
    """Test thermodynamic behavior of NRCI distribution."""
    print("\n" + "=" * 72)
    print("TEST 2: THERMODYNAMIC BEHAVIOR")
    print("=" * 72)

    results = {}

    # Compute NRCI and energy for random vectors
    n_samples = 5000
    data = []
    for _ in range(n_samples):
        vec = [random.randint(0, 1) for _ in range(24)]
        event = ldp.observe(vec)
        data.append({
            "mass": event.mass,
            "energy": event.energy,
            "nrci": event.nrci,
            "wall_distance": event.wall_distance,
        })

    # Group by energy level
    by_energy = defaultdict(list)
    for d in data:
        by_energy[d["energy"]].append(d["nrci"])

    # Compute mean NRCI at each energy level
    energy_nrci = {}
    for energy, nrcis in sorted(by_energy.items()):
        energy_nrci[energy] = {
            "mean_nrci": sum(nrcis) / len(nrcis),
            "count": len(nrcis),
        }

    # Test Boltzmann fit: P(E) ∝ exp(-E / kT)
    # kT = Y * mean_mass (thermal scale)
    mean_mass = sum(d["mass"] for d in data) / len(data)
    kT = float(Y) * mean_mass

    # Count vectors at each energy level
    energy_counts = defaultdict(int)
    for d in data:
        energy_counts[d["energy"]] += 1

    # Fit Boltzmann: ln(P(E)) = -E/kT + const
    boltzmann_fit = True
    boltzmann_residuals = []
    for energy, count in sorted(energy_counts.items()):
        if count < 10:
            continue
        ln_p_observed = math.log(count / n_samples)
        ln_p_boltzmann = -energy / kT + math.log(1)  # normalized
        residual = abs(ln_p_observed - ln_p_boltzmann)
        boltzmann_residuals.append(residual)

    results["boltzmann"] = {
        "kT": kT,
        "mean_mass": mean_mass,
        "energy_nrci": {str(k): v for k, v in energy_nrci.items()},
        "energy_counts": dict(sorted(energy_counts.items())),
        "mean_residual": sum(boltzmann_residuals) / max(len(boltzmann_residuals), 1),
        "fit_quality": "GOOD" if sum(boltzmann_residuals) / max(len(boltzmann_residuals), 1) < 0.5 else "POOR",
    }

    print(f"  kT = Y × mean_mass = {float(Y):.4f} × {mean_mass:.2f} = {kT:.4f}")
    print(f"  Energy-NRCI relationship:")
    for energy, stats in sorted(energy_nrci.items()):
        print(f"    E={energy}: mean NRCI = {stats['mean_nrci']:.4f} (n={stats['count']})")
    print(f"  Boltzmann fit: {results['boltzmann']['fit_quality']} (mean residual = {results['boltzmann']['mean_residual']:.4f})")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# TEST 3: PHASE TRANSITIONS
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: There is a critical dimension d* where the DHC transitions
from TRUE to FALSE. This is a phase transition in the physical sense.

We test: does the AND closure rate drop discontinuously at some dimension?
Or does it decrease smoothly?

FALSIFICATION: If the closure rate decreases smoothly, there's no phase
transition — just a gradual degradation.
"""


def test_phase_transitions() -> Dict[str, Any]:
    """Test for phase transitions in AND closure rate."""
    print("\n" + "=" * 72)
    print("TEST 3: PHASE TRANSITIONS")
    print("=" * 72)

    results = {}

    # Build codes at different dimensions by truncation
    # Use the first n bits of Golay codewords
    dimensions = [4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24]
    closure_rates = {}

    for n in dimensions:
        # Truncate codewords to first n bits
        truncated_set = set()
        for cw in ALL_CODEWORDS:
            truncated_set.add(tuple(cw[:n]))
        truncated = [list(cw) for cw in truncated_set]

        # Test AND closure
        cw_set = truncated_set
        d_cws = [cw for cw in truncated if sum(cw) > 0]
        if len(d_cws) < 2:
            closure_rates[n] = 0.0
            continue

        and_pass = 0
        and_total = 0
        sample = random.sample(d_cws, min(50, len(d_cws)))
        for i, a in enumerate(sample):
            for j, b in enumerate(sample):
                if j <= i:
                    continue
                intersection = [x & y for x, y in zip(a, b)]
                and_total += 1
                if tuple(intersection) in cw_set:
                    and_pass += 1

        closure_rates[n] = float(Fraction(and_pass, max(and_total, 1)))

    # Test for discontinuity (phase transition)
    rates = [closure_rates[n] for n in dimensions]
    diffs = [abs(rates[i+1] - rates[i]) for i in range(len(rates)-1)]
    max_diff = max(diffs)
    max_diff_idx = diffs.index(max_diff)

    results["closure_rates"] = {str(k): v for k, v in closure_rates.items()}
    results["max_discontinuity"] = {
        "value": max_diff,
        "at_dimension": f"{dimensions[max_diff_idx]}-{dimensions[max_diff_idx+1]}",
    }
    results["is_phase_transition"] = max_diff > 0.1  # threshold for discontinuity

    print(f"  AND closure rates by dimension:")
    for n, rate in sorted(closure_rates.items()):
        bar = "█" * int(rate * 50)
        print(f"    {n:2d}D: {rate:.4f} {bar}")
    print(f"  Max discontinuity: {max_diff:.4f} at {results['max_discontinuity']['at_dimension']}D")
    print(f"  Phase transition: {'YES' if results['is_phase_transition'] else 'NO'}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# TEST 4: SYMMETRY BREAKING
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: The Golay code breaks the symmetry of GF(2)^24.
The ambient space has symmetry group S_24 (all permutations).
The code breaks this to a smaller group (the automorphism group M_24).

The block structure (3 blocks of 8) further breaks symmetry.
The quadrant distribution should reflect this symmetry breaking.

FALSIFICATION: If the quadrant distribution is uniform, no symmetry
is broken. If it's non-uniform, the code has preferred directions.
"""


def test_symmetry_breaking() -> Dict[str, Any]:
    """Test symmetry breaking in the Golay code."""
    print("\n" + "=" * 72)
    print("TEST 4: SYMMETRY BREAKING")
    print("=" * 72)

    results = {}

    # Quadrant distribution for codewords
    cw_quadrants = defaultdict(int)
    for cw in ALL_CODEWORDS:
        bx = sum(cw[0:8])
        by = sum(cw[8:16])
        bz = sum(cw[16:24])
        qx = "H" if bx >= 4 else "L"
        qy = "H" if by >= 4 else "L"
        qz = "H" if bz >= 4 else "L"
        cw_quadrants[f"{qx}{qy}{qz}"] += 1

    # Quadrant distribution for random vectors
    rand_quadrants = defaultdict(int)
    for _ in range(10000):
        vec = [random.randint(0, 1) for _ in range(24)]
        bx = sum(vec[0:8])
        by = sum(vec[8:16])
        bz = sum(vec[16:24])
        qx = "H" if bx >= 4 else "L"
        qy = "H" if by >= 4 else "L"
        qz = "H" if bz >= 4 else "L"
        rand_quadrants[f"{qx}{qy}{qz}"] += 1

    # Chi-squared test for uniformity
    total_cw = sum(cw_quadrants.values())
    total_rand = sum(rand_quadrants.values())
    expected_cw = total_cw / 8  # uniform expectation
    expected_rand = total_rand / 8

    chi2_cw = sum((cw_quadrants[q] - expected_cw)**2 / expected_cw
                   for q in cw_quadrants)
    chi2_rand = sum((rand_quadrants[q] - expected_rand)**2 / expected_rand
                     for q in rand_quadrants)

    # Symmetry breaking metric: how far from uniform?
    # χ² = 0 means perfectly uniform (no symmetry breaking)
    # χ² > threshold means significant symmetry breaking

    results["codeword_quadrants"] = dict(sorted(cw_quadrants.items()))
    results["random_quadrants"] = {k: v for k, v in sorted(rand_quadrants.items())}
    results["chi2_codeword"] = chi2_cw
    results["chi2_random"] = chi2_rand
    results["symmetry_broken"] = chi2_cw > 14.07  # p < 0.05 for df=7

    # Which quadrants are over/under-represented?
    preferences = {}
    for q in cw_quadrants:
        cw_frac = cw_quadrants[q] / total_cw
        rand_frac = rand_quadrants.get(q, 0) / total_rand
        preferences[q] = {
            "codeword_frac": cw_frac,
            "random_frac": rand_frac,
            "ratio": cw_frac / rand_frac if rand_frac > 0 else float('inf'),
        }

    results["quadrant_preferences"] = preferences

    print(f"  Codeword quadrant distribution:")
    for q in sorted(cw_quadrants.keys()):
        cw_f = cw_quadrants[q] / total_cw
        rand_f = rand_quadrants.get(q, 0) / total_rand
        ratio = cw_f / rand_f if rand_f > 0 else 0
        bar = "█" * int(ratio * 20)
        print(f"    {q}: {cw_quadrants[q]:4d} ({cw_f:.3f}) vs random ({rand_f:.3f}) ratio={ratio:.2f} {bar}")

    print(f"\n  χ² (codewords): {chi2_cw:.2f}")
    print(f"  χ² (random): {chi2_rand:.2f}")
    print(f"  Symmetry broken: {'YES' if results['symmetry_broken'] else 'NO'}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# TEST 5: TOPOLOGICAL INVARIANTS
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: The Golay code has topological invariants — quantities
preserved under "continuous deformation" (small perturbations).

Candidate invariants:
  - Weight distribution (discrete, preserved by automorphisms)
  - Minimum distance (preserved by isometries)
  - Self-duality (structural property)
  - Steiner property (combinatorial invariant)

FALSIFICATION: If any "invariant" changes under small perturbation,
it's not truly topological.
"""


def test_topological_invariants() -> Dict[str, Any]:
    """Test topological invariants of the Golay code."""
    print("\n" + "=" * 72)
    print("TEST 5: TOPOLOGICAL INVARIANTS")
    print("=" * 72)

    results = {}

    # Perturbation test: flip k bits in codewords and check invariants
    perturbation_results = {}
    for k in [1, 2, 3, 4]:
        # For each codeword, flip k random bits
        min_distances = []
        weight_changes = []
        still_codeword = 0

        sample = random.sample(ALL_CODEWORDS, min(200, len(ALL_CODEWORDS)))
        for cw in sample:
            # Flip k random bits
            positions = random.sample(range(24), k)
            perturbed = list(cw)
            for p in positions:
                perturbed[p] ^= 1

            # Check if still a codeword
            if is_codeword(perturbed):
                still_codeword += 1

            # Min distance to nearest codeword
            min_d = 24
            for c in random.sample(ALL_CODEWORDS, min(100, len(ALL_CODEWORDS))):
                d = hamming_distance(perturbed, c)
                if d < min_d:
                    min_d = d
            min_distances.append(min_d)

            # Weight change
            weight_changes.append(sum(perturbed) - sum(cw))

        perturbation_results[k] = {
            "still_codeword": still_codeword,
            "total": len(sample),
            "mean_min_distance": sum(min_distances) / len(min_distances),
            "mean_weight_change": sum(weight_changes) / len(weight_changes),
        }

    results["perturbation"] = perturbation_results

    # Self-duality test: check if C = C⊥
    # For the Golay code, every codeword is orthogonal to every other
    sample = random.sample(ALL_CODEWORDS, min(100, len(ALL_CODEWORDS)))
    self_dual_pass = 0
    self_dual_total = 0
    for i, a in enumerate(sample):
        for j, b in enumerate(sample):
            if j <= i:
                continue
            dot = sum(x & y for x, y in zip(a, b)) % 2
            self_dual_total += 1
            if dot == 0:
                self_dual_pass += 1

    results["self_duality"] = {
        "pass": self_dual_pass,
        "total": self_dual_total,
        "is_self_dual": self_dual_pass == self_dual_total,
    }

    print(f"  Perturbation test:")
    for k, data in sorted(perturbation_results.items()):
        print(f"    Flip {k} bits: {data['still_codeword']}/{data['total']} still codewords, "
              f"mean min dist = {data['mean_min_distance']:.2f}")

    print(f"\n  Self-duality: {'YES' if results['self_duality']['is_self_dual'] else 'NO'} "
          f"({self_dual_pass}/{self_dual_total})")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# TEST 6: THE FORBIDDEN ZONE
# ═════════════════════════════════════════════════════════════════════════════
"""
PHYSICAL CLAIM: The "forbidden zone" (intersection products with weight
2 or 4) is truly forbidden — no codeword exists at those weights.

FALSIFICATION: If codewords exist at weight 2 or 4, the zone isn't forbidden.
"""


def test_forbidden_zone() -> Dict[str, Any]:
    """Test the forbidden zone hypothesis."""
    print("\n" + "=" * 72)
    print("TEST 6: THE FORBIDDEN ZONE")
    print("=" * 72)

    results = {}

    # Weight distribution of codewords
    wt_dist = defaultdict(int)
    for cw in ALL_CODEWORDS:
        wt_dist[sum(cw)] += 1

    # Which weights are "forbidden" (no codewords)?
    all_weights = set(range(25))
    codeword_weights = set(wt_dist.keys())
    forbidden_weights = all_weights - codeword_weights

    # Are weights 2 and 4 forbidden?
    wt2_forbidden = 2 not in codeword_weights
    wt4_forbidden = 4 not in codeword_weights

    # What's the "gap" — the range of forbidden weights near 0?
    gap_start = 1
    gap_end = min(codeword_weights) - 1 if codeword_weights else 0

    results["weight_distribution"] = dict(sorted(wt_dist.items()))
    results["forbidden_weights"] = sorted(forbidden_weights)
    results["wt2_forbidden"] = wt2_forbidden
    results["wt4_forbidden"] = wt4_forbidden
    results["gap"] = {"start": gap_start, "end": gap_end, "size": gap_end - gap_start + 1}

    # The "forbidden zone" from collisions
    # Octad × Octad produces {0, 2, 4} — are 2 and 4 forbidden?
    octad_collisions = []
    sample_octads = random.sample(OCTADS, min(50, len(OCTADS)))
    for i, a in enumerate(sample_octads):
        for j, b in enumerate(sample_octads):
            if j <= i:
                continue
            c = bitwise_and(a, b)
            octad_collisions.append(sum(c))

    collision_weights = set(octad_collisions)
    collision_forbidden = collision_weights - codeword_weights

    results["collision_products"] = dict(sorted(defaultdict(int,
        {w: sum(1 for x in octad_collisions if x == w) for w in collision_weights}).items()))
    results["collision_forbidden"] = sorted(collision_forbidden)

    print(f"  Codeword weight distribution: {dict(sorted(wt_dist.items()))}")
    print(f"  Forbidden weights (no codewords): {sorted(forbidden_weights)[:10]}...")
    print(f"  Weight 2 forbidden: {wt2_forbidden}")
    print(f"  Weight 4 forbidden: {wt4_forbidden}")
    print(f"  Gap: weights {gap_start}-{gap_end} ({gap_end - gap_start + 1} weights)")
    print(f"\n  Collision products (octad × octad): {results['collision_products']}")
    print(f"  Collision products in forbidden zone: {sorted(collision_forbidden)}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# MAIN
# ═════════════════════════════════════════════════════════════════════════════

def main():
    results = {}

    results["conservation"] = test_conservation_laws()
    results["thermodynamics"] = test_thermodynamics()
    results["phase_transitions"] = test_phase_transitions()
    results["symmetry_breaking"] = test_symmetry_breaking()
    results["topology"] = test_topological_invariants()
    results["forbidden_zone"] = test_forbidden_zone()

    # Save
    print("\n" + "=" * 72)
    print("SAVING RESULTS")

    def convert(obj):
        if isinstance(obj, Fraction): return float(obj)
        if isinstance(obj, dict): return {str(k): convert(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)): return [convert(i) for i in obj]
        return obj

    with open("ldp_investigation_results.json", "w") as f:
        json.dump(convert(results), f, indent=2)
    print("  Saved to ldp_investigation_results.json")

    # Summary
    print("\n" + "=" * 72)
    print("LITERAL DATA PHYSICS — INVESTIGATION SUMMARY")
    print("=" * 72)

    print("\n  [1. Conservation Laws]")
    c = results["conservation"]
    print(f"    XOR parity: {'CONSERVED' if c['xor_parity_conservation']['rate'] == 1.0 else 'BROKEN'}")
    print(f"    AND mass defect: always positive = {c['and_mass_defect']['always_positive']}")

    print("\n  [2. Thermodynamics]")
    t = results["thermodynamics"]
    print(f"    Boltzmann fit: {t['boltzmann']['fit_quality']}")
    print(f"    kT = {t['boltzmann']['kT']:.4f}")

    print("\n  [3. Phase Transitions]")
    pt = results["phase_transitions"]
    print(f"    Max discontinuity: {pt['max_discontinuity']['value']:.4f} at {pt['max_discontinuity']['at_dimension']}D")
    print(f"    Phase transition: {'YES' if pt['is_phase_transition'] else 'NO'}")

    print("\n  [4. Symmetry Breaking]")
    sb = results["symmetry_breaking"]
    print(f"    χ² (codewords): {sb['chi2_codeword']:.2f}")
    print(f"    Symmetry broken: {'YES' if sb['symmetry_broken'] else 'NO'}")

    print("\n  [5. Topological Invariants]")
    top = results["topology"]
    print(f"    Self-dual: {'YES' if top['self_duality']['is_self_dual'] else 'NO'}")
    print(f"    Perturbation (flip 1 bit): {top['perturbation'][1]['still_codeword']}/200 still codewords")

    print("\n  [6. Forbidden Zone]")
    fz = results["forbidden_zone"]
    print(f"    Weight 2 forbidden: {fz['wt2_forbidden']}")
    print(f"    Weight 4 forbidden: {fz['wt4_forbidden']}")
    print(f"    Gap size: {fz['gap']['size']} weights")
    print(f"    Collision forbidden zone: {fz['collision_forbidden']}")

    print("\n" + "=" * 72)
    print("INVESTIGATION COMPLETE")
    print("=" * 72)

    return results


if __name__ == "__main__":
    main()
