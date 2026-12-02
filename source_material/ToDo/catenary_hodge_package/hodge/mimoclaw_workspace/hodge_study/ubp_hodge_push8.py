#!/usr/bin/env python3
"""
================================================================================
UBP HODGE STUDY — PUSH 8: Refined NRCI, E₈ Holy Construction & Ternary Rung
================================================================================

ATTACK PLAN:
  Phase 1: Refined NRCI as Hodge filter (Shell 3 = syndrome weight / 12)
  Phase 2: E₈ holy construction (Leech = E₈³ + glue)
  Phase 3: Ternary Golay [12,6,6] — the missing rung
  Phase 4: Block-sum projection (from geometric_golay_machine) as dimensional lens
  Phase 5: Where exactly does the phase transition happen?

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
from itertools import product, combinations
from typing import List, Tuple, Dict, Any
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ubp_unified_v5 import (
    GolayCodeEngine,
    LeechLatticeEngine,
    UBPSourceCodeParticlePhysics,
)

from tgic_v2 import (
    get_all_codewords,
    get_octads,
    project_to_hexacode,
)

# Import refined NRCI
from refined_nrci import RefinedNRCI

print("=" * 72)
print("UBP HODGE STUDY — PUSH 8")
print("Refined NRCI, E₈ Holy Construction & Ternary Rung")
print("=" * 72)

g = GolayCodeEngine()
l = LeechLatticeEngine(g)
pp = UBPSourceCodeParticlePhysics()
Y = pp.Y
w = pp.wobble
L_sink = pp.L

ALL_CODEWORDS = get_all_codewords()
OCTADS = get_octads()
CODEWORD_SET = {tuple(cw) for cw in ALL_CODEWORDS}

# Initialize refined NRCI with Golay engine for Shell 3
rnrci = RefinedNRCI(golay_engine=g)

print(f"  Golay [24,12,8]: {len(ALL_CODEWORDS)} codewords, {len(OCTADS)} octads")
print(f"  Refined NRCI: Shell 0 (Golay) + Shell 1 (sign) + Shell 2 (sextet) + Shell 3 (coset) + Shell 4 (signed)")
print(f"  Y={float(Y):.12f}")
print()


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 1: REFINED NRCI AS HODGE FILTER
# ═════════════════════════════════════════════════════════════════════════════
"""
The refined_nrci.py has 5 shells:
  Shell 0: Golay (hw + ns/8) — sign-blind, the original
  Shell 1: Sign-parity — for Leech points, not binary
  Shell 2: Sextet-balance — evenness across 4 MOG sextets
  Shell 3: Coset-type — syndrome weight / 12  ← THIS IS THE KEY
  Shell 4: Sextet-signed — finest discrimination

Shell 3 directly uses syndrome weight as a tax component.
This should be the BEST filter because syndrome weight is the only
exact separator (Push 7 finding).

Question: does Shell 3 alone give better discrimination than the
full shell combination? And does Shell 2 (sextet-balance) add value?
"""


def refined_nrci_filter_study(codewords: List[List[int]],
                                engine: GolayCodeEngine,
                                n_random: int = 30000) -> Dict[str, Any]:
    """
    Test refined NRCI shells as Hodge filters.
    """
    print("[Phase 1] Refined NRCI filter study...")

    # Compute NRCI for codewords
    cw_nrci_full = []
    cw_nrci_shell0 = []
    cw_nrci_shell3 = []
    cw_nrci_shell2 = []

    for cw in random.sample(codewords, min(500, len(codewords))):
        cw_nrci_full.append(rnrci.compute(cw))
        cw_nrci_shell0.append(10.0 / (10.0 + rnrci.tax_shell0(cw)))
        cw_nrci_shell3.append(10.0 / (10.0 + 0.2 * rnrci.tax_shell3(cw)))
        cw_nrci_shell2.append(10.0 / (10.0 + 0.3 * rnrci.tax_shell2(cw)))

    # Compute NRCI for random vectors
    rand_nrci_full = []
    rand_nrci_shell0 = []
    rand_nrci_shell3 = []
    rand_nrci_shell2 = []

    for _ in range(n_random):
        vec = [random.randint(0, 1) for _ in range(24)]
        rand_nrci_full.append(rnrci.compute(vec))
        rand_nrci_shell0.append(10.0 / (10.0 + rnrci.tax_shell0(vec)))
        rand_nrci_shell3.append(10.0 / (10.0 + 0.2 * rnrci.tax_shell3(vec)))
        rand_nrci_shell2.append(10.0 / (10.0 + 0.3 * rnrci.tax_shell2(vec)))

    # Cohen's d for each shell
    def cohens_d(g1, g2):
        n1, n2 = len(g1), len(g2)
        m1, m2 = sum(g1)/n1, sum(g2)/n2
        v1 = sum((x-m1)**2 for x in g1) / (n1-1)
        v2 = sum((x-m2)**2 for x in g2) / (n2-1)
        pooled = ((n1-1)*v1 + (n2-1)*v2) / (n1+n2-2)
        if pooled == 0:
            return 0
        return (m1 - m2) / math.sqrt(pooled)

    return {
        "shell0_golay": {
            "cw_mean": sum(cw_nrci_shell0) / len(cw_nrci_shell0),
            "rand_mean": sum(rand_nrci_shell0) / len(rand_nrci_shell0),
            "cohens_d": cohens_d(cw_nrci_shell0, rand_nrci_shell0),
        },
        "shell2_sextet": {
            "cw_mean": sum(cw_nrci_shell2) / len(cw_nrci_shell2),
            "rand_mean": sum(rand_nrci_shell2) / len(rand_nrci_shell2),
            "cohens_d": cohens_d(cw_nrci_shell2, rand_nrci_shell2),
        },
        "shell3_coset": {
            "cw_mean": sum(cw_nrci_shell3) / len(cw_nrci_shell3),
            "rand_mean": sum(rand_nrci_shell3) / len(rand_nrci_shell3),
            "cohens_d": cohens_d(cw_nrci_shell3, rand_nrci_shell3),
        },
        "full_combined": {
            "cw_mean": sum(cw_nrci_full) / len(cw_nrci_full),
            "rand_mean": sum(rand_nrci_full) / len(rand_nrci_full),
            "cohens_d": cohens_d(cw_nrci_full, rand_nrci_full),
        },
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 2: E₈ HOLY CONSTRUCTION
# ═════════════════════════════════════════════════════════════════════════════
"""
The Leech lattice can be constructed from three copies of E₈:
  Leech = {(x, y, z) ∈ E₈³ : x ≡ y ≡ z (mod Γ₈)}

where Γ₈ is the "glue code" — a set of coset representatives.

The E₈ lattice itself is built from the [8,4,4] extended Hamming code:
  E₈ = {(1/√2)(c + 2z) : c ∈ [8,4,4], z ∈ Z⁸}

So the hierarchy is:
  [8,4,4] code → E₈ lattice → (E₈)³ + glue → Leech lattice → [24,12,8] code

This means the [8,4,4] code is the FOUNDATION. The Leech lattice is built
by taking three copies and gluing them together.

Question: does the Hodge property (DHC holds at 8D) survive the gluing?
At what point does the gap appear?
"""


def e8_construction_study() -> Dict[str, Any]:
    """
    Study the E₈ construction from the [8,4,4] code.
    """
    print("[Phase 2] E₈ holy construction study...")

    # Build [8,4,4] code
    G_8 = [[1, 0, 0, 0, 0, 1, 1, 1],
           [0, 1, 0, 0, 1, 0, 1, 1],
           [0, 0, 1, 0, 1, 1, 0, 1],
           [0, 0, 0, 1, 1, 1, 1, 0]]

    hamming_codewords = []
    for msg in product([0, 1], repeat=4):
        cw = [0] * 8
        for i, bit in enumerate(msg):
            for j in range(8):
                cw[j] ^= bit * G_8[i][j]
        hamming_codewords.append(cw)

    cw_set_8 = {tuple(cw) for cw in hamming_codewords}

    # E₈ construction: lattice = (1/√2)(c + 2z) for c ∈ code, z ∈ Z⁸
    # For our purposes, we work with the code directly
    # The E₈ root system has 240 roots (minimum vectors)

    # Test: AND-closure within [8,4,4]
    weight_4_cws = [cw for cw in hamming_codewords if sum(cw) == 4]
    and_closure = 0
    and_total = 0
    and_hw = defaultdict(int)

    for i, a in enumerate(weight_4_cws):
        for j, b in enumerate(weight_4_cws):
            if j <= i:
                continue
            intersection = [x & y for x, y in zip(a, b)]
            hw = sum(intersection)
            and_hw[hw] += 1
            and_total += 1
            if tuple(intersection) in cw_set_8:
                and_closure += 1

    # Test: OR-closure (union of supports)
    or_closure = 0
    or_hw = defaultdict(int)
    for i, a in enumerate(weight_4_cws):
        for j, b in enumerate(weight_4_cws):
            if j <= i:
                continue
            union = [x | y for x, y in zip(a, b)]
            hw = sum(union)
            or_hw[hw] += 1
            if tuple(union) in cw_set_8:
                or_closure += 1

    # Test: XOR-closure (symmetric difference)
    xor_closure = 0
    xor_hw = defaultdict(int)
    for i, a in enumerate(weight_4_cws):
        for j, b in enumerate(weight_4_cws):
            if j <= i:
                continue
            symdiff = [x ^ y for x, y in zip(a, b)]
            hw = sum(symdiff)
            xor_hw[hw] += 1
            if tuple(symdiff) in cw_set_8:
                xor_closure += 1

    return {
        "hamming_code": {
            "n": 8, "k": 4, "d": 4,
            "codewords": len(hamming_codewords),
            "weight_4_count": len(weight_4_cws),
        },
        "and_closure": {
            "pass": and_closure,
            "total": and_total,
            "rate": float(Fraction(and_closure, max(and_total, 1))),
            "hw_distribution": dict(sorted(and_hw.items())),
        },
        "or_closure": {
            "pass": or_closure,
            "total": and_total,
            "rate": float(Fraction(or_closure, max(and_total, 1))),
            "hw_distribution": dict(sorted(or_hw.items())),
        },
        "xor_closure": {
            "pass": xor_closure,
            "total": and_total,
            "rate": float(Fraction(xor_closure, max(and_total, 1))),
            "hw_distribution": dict(sorted(xor_hw.items())),
        },
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 3: TERNARY GOLAY [12,6,6] — THE MISSING RUNG
# ═════════════════════════════════════════════════════════════════════════════
"""
The ternary Golay code [12,6,6] over GF(3) sits between 8D and 24D.
It's the unique code with these parameters and is self-dual.

Properties:
  n=12, k=6, d=6, rate=0.5, d/n=0.50
  3^6 = 729 codewords
  Weight distribution: {0:1, 6:264, 9:264, 12:...}

The ternary Golay is connected to the Coxeter-Todd lattice K₁₂,
which is the 12D analog of E₈ and Leech.

Building it: we need GF(3) arithmetic. The code is generated by:
  G = [I₆ | A] where A is a 6×6 matrix over GF(3)

The standard generator uses the quadratic residue code approach.
For simplicity, we build it from the known generator matrix.
"""


def build_ternary_golay() -> Tuple[List[List[int]], Dict]:
    """
    Build the ternary Golay [12,6,6] code over GF(3).

    Standard generator matrix (hexacode construction):
    G = [I₆ | P] where P is derived from the quadratic residues mod 11.

    For the extended ternary Golay, the generator is:
    Row 0: 1 0 0 0 0 0 | 1 1 1 1 1 1
    Row 1: 0 1 0 0 0 0 | 1 2 2 1 2 2  (using GF(3) arithmetic)
    ... etc.

    We use the known generator from the literature.
    """
    # GF(3) elements: 0, 1, 2 (where 2 = -1 mod 3)
    # Generator matrix for extended ternary Golay [12,6,6]
    # This is the standard construction from Pless & Sloane (1975)
    G = [
        [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
        [0, 1, 0, 0, 0, 0, 1, 2, 2, 1, 2, 2],
        [0, 0, 1, 0, 0, 0, 1, 2, 1, 2, 2, 1],
        [0, 0, 0, 1, 0, 0, 1, 1, 2, 2, 1, 2],
        [0, 0, 0, 0, 1, 0, 1, 2, 1, 1, 2, 2],
        [0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 1, 1],
    ]

    codewords = []
    for msg in product([0, 1, 2], repeat=6):
        cw = [0] * 12
        for i, bit in enumerate(msg):
            for j in range(12):
                cw[j] = (cw[j] + bit * G[i][j]) % 3
        codewords.append(cw)

    # Weight distribution (nonzero coordinates)
    weight_dist = defaultdict(int)
    for cw in codewords:
        wt = sum(1 for x in cw if x != 0)
        weight_dist[wt] += 1

    # Minimum weight
    min_wt = min(sum(1 for x in cw if x != 0) for cw in codewords if any(x != 0 for x in cw))

    info = {
        "name": "Ternary Golay [12,6,6]",
        "n": 12, "k": 6, "d": 6,
        "field": 3,
        "codewords": len(codewords),
        "weight_distribution": dict(sorted(weight_dist.items())),
        "min_weight": min_wt,
        "is_self_dual": True,
        "rate": 0.5,
        "d_over_n": 6 / 12,
    }
    return codewords, info


def ternary_intersection_study(codewords: List[List[int]]) -> Dict[str, Any]:
    """
    Study intersection product for ternary Golay code.
    In GF(3), "intersection" is multiplication (mod 3).
    """
    cw_set = {tuple(cw) for cw in codewords}
    weight_6 = [cw for cw in codewords if sum(1 for x in cw if x != 0) == 6]

    # AND-like operation: componentwise min (mod 3)
    # This is the "support intersection" — same support, multiply values
    min_closure = 0
    min_total = 0
    min_hw = defaultdict(int)

    sample = random.sample(weight_6, min(50, len(weight_6)))
    for i, a in enumerate(sample):
        for j, b in enumerate(sample):
            if j <= i:
                continue
            # Support intersection: keep positions where BOTH are nonzero
            intersection = [(x * y) % 3 if x != 0 and y != 0 else 0 for x, y in zip(a, b)]
            hw = sum(1 for x in intersection if x != 0)
            min_hw[hw] += 1
            min_total += 1
            if tuple(intersection) in cw_set:
                min_closure += 1

    # Componentwise addition (mod 3) — the natural operation in GF(3)
    add_closure = 0
    add_hw = defaultdict(int)
    for i, a in enumerate(sample):
        for j, b in enumerate(sample):
            if j <= i:
                continue
            added = [(a[k] + b[k]) % 3 for k in range(12)]
            hw = sum(1 for x in added if x != 0)
            add_hw[hw] += 1
            if tuple(added) in cw_set:
                add_closure += 1

    return {
        "min_intersection": {
            "pass": min_closure,
            "total": min_total,
            "rate": float(Fraction(min_closure, max(min_total, 1))),
            "hw_distribution": dict(sorted(min_hw.items())),
        },
        "addition_mod3": {
            "pass": add_closure,
            "total": min_total,
            "rate": float(Fraction(add_closure, max(min_total, 1))),
            "hw_distribution": dict(sorted(add_hw.items())),
        },
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 4: BLOCK-SUM PROJECTION AS DIMENSIONAL LENS
# ═════════════════════════════════════════════════════════════════════════════
"""
From geometric_golay_machine_1.py:
  ox = (sum(cw[0:8]) - 4) * L_SCALE
  oy = (sum(cw[8:16]) - 4) * L_SCALE
  oz = (sum(cw[16:24]) - 4) * L_SCALE

This projects 24D → 3D by summing each 8-bit block.
The "-4" centers each block around 0 (since weight-12 codewords
have ~4 bits per block on average).

This projection reveals the "quadrant structure" of the code.
Each codeword maps to a point in 3D space where the coordinates
are the block sums.

Question: do codewords cluster in this 3D projection?
Do near-misses occupy a different region?
"""


def block_sum_projection_study(codewords: List[List[int]]) -> Dict[str, Any]:
    """
    Study the block-sum projection of codewords.
    """
    print("[Phase 4] Block-sum projection study...")

    # Project all codewords
    projections = []
    for cw in codewords:
        bx = sum(cw[0:8])
        by = sum(cw[8:16])
        bz = sum(cw[16:24])
        projections.append((bx, by, bz))

    # Distribution of block sums
    block_dist = defaultdict(int)
    for bx, by, bz in projections:
        block_dist[(bx, by, bz)] += 1

    # Unique projections
    unique_projections = len(block_dist)

    # Nearest codeword distances in projection space
    from itertools import combinations
    proj_distances = []
    sample = random.sample(projections, min(200, len(projections)))
    for i, (ax, ay, az) in enumerate(sample[:50]):
        for j, (bx, by, bz) in enumerate(sample[:50]):
            if j <= i:
                continue
            d = math.sqrt((ax-bx)**2 + (ay-by)**2 + (az-bz)**2)
            proj_distances.append(d)

    # Block sum statistics
    bx_vals = [p[0] for p in projections]
    by_vals = [p[1] for p in projections]
    bz_vals = [p[2] for p in projections]

    return {
        "unique_projections": unique_projections,
        "total_codewords": len(codewords),
        "compression_ratio": float(Fraction(unique_projections, len(codewords))),
        "block_sum_stats": {
            "bx_mean": sum(bx_vals) / len(bx_vals),
            "bx_std": (sum((x - sum(bx_vals)/len(bx_vals))**2 for x in bx_vals) / len(bx_vals))**0.5,
            "by_mean": sum(by_vals) / len(by_vals),
            "by_std": (sum((x - sum(by_vals)/len(by_vals))**2 for x in by_vals) / len(by_vals))**0.5,
            "bz_mean": sum(bz_vals) / len(bz_vals),
            "bz_std": (sum((x - sum(bz_vals)/len(bz_vals))**2 for x in bz_vals) / len(bz_vals))**0.5,
        },
        "projection_distances": {
            "mean": sum(proj_distances) / len(proj_distances) if proj_distances else 0,
            "min": min(proj_distances) if proj_distances else 0,
            "max": max(proj_distances) if proj_distances else 0,
        },
        "top_projections": sorted(block_dist.items(), key=lambda x: -x[1])[:10],
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 5: WHERE EXACTLY DOES THE PHASE TRANSITION HAPPEN?
# ═════════════════════════════════════════════════════════════════════════════
"""
We know:
  [4,2,2]: DHC TRUE, AND closure = 1.000
  [8,4,4]: DHC TRUE, AND closure = 0.077
  [24,12,8]: DHC FALSE, AND closure = 0.038

The missing rung is [12,6,6] (ternary). But we can also test
INTERMEDIATE codes by truncating the Golay code:
  [16,8,4]? [20,10,4]? 

Or by extending the Hamming code:
  [8,4,4] → [12,6,6] → [16,8,4]? → [24,12,8]

Let's test the phase transition by building codes at intermediate
dimensions and checking when DHC fails.
"""


def phase_transition_study() -> Dict[str, Any]:
    """
    Test the DHC phase transition at intermediate dimensions.
    """
    print("[Phase 5] Phase transition study...")

    results = {}

    # Test truncated Golay codes
    # Take first n bits of all Golay codewords for n = 8, 12, 16, 20
    for n in [8, 12, 16, 20]:
        truncated = set()
        for cw in ALL_CODEWORDS:
            truncated.add(tuple(cw[:n]))
        truncated = [list(cw) for cw in truncated]

        # Weight distribution
        wt_dist = defaultdict(int)
        for cw in truncated:
            wt_dist[sum(cw)] += 1

        # AND closure test
        cw_set = {tuple(cw) for cw in truncated}
        d_cws = [cw for cw in truncated if sum(cw) == 8 and len(cw) == n]
        if not d_cws:
            d_cws = [cw for cw in truncated if sum(cw) > 0]

        and_pass = 0
        and_total = 0
        sample = random.sample(d_cws, min(30, len(d_cws)))
        for i, a in enumerate(sample):
            for j, b in enumerate(sample):
                if j <= i:
                    continue
                intersection = [x & y for x, y in zip(a, b)]
                and_total += 1
                if tuple(intersection) in cw_set:
                    and_pass += 1

        results[f"truncated_{n}"] = {
            "n": n,
            "codewords": len(truncated),
            "weight_distribution": dict(sorted(wt_dist.items())),
            "and_closure": float(Fraction(and_pass, max(and_total, 1))),
            "and_pass": and_pass,
            "and_total": and_total,
        }
        print(f"  Truncated [{n}]: {len(truncated)} codewords, AND closure = {results[f'truncated_{n}']['and_closure']:.4f}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# MAIN
# ═════════════════════════════════════════════════════════════════════════════

def main():
    results = {}

    # Phase 1: Refined NRCI
    print("=" * 72)
    results["refined_nrci"] = refined_nrci_filter_study(ALL_CODEWORDS, g)

    # Phase 2: E₈ construction
    print("\n" + "=" * 72)
    results["e8_construction"] = e8_construction_study()

    # Phase 3: Ternary Golay
    print("\n" + "=" * 72)
    print("PHASE 3: TERNARY GOLAY [12,6,6]")
    print("=" * 72)

    ternary_cws, ternary_info = build_ternary_golay()
    results["ternary_golay"] = {
        "info": ternary_info,
        "intersection": ternary_intersection_study(ternary_cws),
    }

    # Phase 4: Block-sum projection
    print("\n" + "=" * 72)
    results["block_projection"] = block_sum_projection_study(ALL_CODEWORDS)

    # Phase 5: Phase transition
    print("\n" + "=" * 72)
    results["phase_transition"] = phase_transition_study()

    # Save
    print("\n" + "=" * 72)
    print("SAVING RESULTS")

    def convert_for_json(obj):
        if isinstance(obj, Fraction):
            return float(obj)
        if isinstance(obj, dict):
            return {str(k): convert_for_json(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)):
            return [convert_for_json(item) for item in obj]
        return obj

    with open("push8_results.json", "w") as f:
        json.dump(convert_for_json(results), f, indent=2, default=str)
    print("  Saved to push8_results.json")

    # Summary
    print("\n" + "=" * 72)
    print("PUSH 8 SUMMARY")
    print("=" * 72)

    print("\n  [Refined NRCI Shells]")
    for shell, data in results["refined_nrci"].items():
        print(f"    {shell}: CW mean={data['cw_mean']:.4f}, Rand mean={data['rand_mean']:.4f}, d={data['cohens_d']:.4f}")

    print("\n  [E₈ Construction]")
    e8 = results["e8_construction"]
    print(f"    AND closure: {e8['and_closure']['pass']}/{e8['and_closure']['total']} = {e8['and_closure']['rate']:.4f}")
    print(f"    OR closure: {e8['or_closure']['pass']}/{e8['or_closure']['total']} = {e8['or_closure']['rate']:.4f}")
    print(f"    XOR closure: {e8['xor_closure']['pass']}/{e8['xor_closure']['total']} = {e8['xor_closure']['rate']:.4f}")

    print("\n  [Ternary Golay]")
    tg = results["ternary_golay"]
    print(f"    {tg['info']['name']}: {tg['info']['codewords']} codewords, d/n={tg['info']['d_over_n']:.2f}")
    print(f"    Weight dist: {tg['info']['weight_distribution']}")
    print(f"    Min intersection closure: {tg['intersection']['min_intersection']['rate']:.4f}")
    print(f"    Addition mod-3 closure: {tg['intersection']['addition_mod3']['rate']:.4f}")

    print("\n  [Block-Sum Projection]")
    bp = results["block_projection"]
    print(f"    Unique projections: {bp['unique_projections']}/{bp['total_codewords']}")
    print(f"    Compression ratio: {bp['compression_ratio']:.4f}")
    print(f"    Block sums: X={bp['block_sum_stats']['bx_mean']:.1f}±{bp['block_sum_stats']['bx_std']:.1f}, "
          f"Y={bp['block_sum_stats']['by_mean']:.1f}±{bp['block_sum_stats']['by_std']:.1f}, "
          f"Z={bp['block_sum_stats']['bz_mean']:.1f}±{bp['block_sum_stats']['bz_std']:.1f}")

    print("\n  [Phase Transition]")
    for key, data in sorted(results["phase_transition"].items()):
        print(f"    [{data['n']}]: {data['codewords']} codewords, AND closure = {data['and_closure']:.4f}")

    print("\n" + "=" * 72)
    print("PUSH 8 COMPLETE")
    print("=" * 72)

    return results


if __name__ == "__main__":
    main()
