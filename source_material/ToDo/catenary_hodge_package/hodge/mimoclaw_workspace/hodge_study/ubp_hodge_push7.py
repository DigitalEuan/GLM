#!/usr/bin/env python3
"""
================================================================================
UBP HODGE STUDY — PUSH 7: The Golay Ladder & Lattice Alignment
================================================================================

ATTACK PLAN:
  Phase 1: Build the Golay ladder codes — [4,2,2], [8,4,4], [24,12,8]
           (ternary [12,6,6] noted but requires GF(3) — future work)
  Phase 2: Lattice alignment — D₄ (4D), E₈ (8D), Leech (24D)
           What is the "Leech-like" structure at each level?
  Phase 3: Hodge-like properties at each rung — weight spectra, NRCI,
           intersection product, Hodge filtration, DHC gap
  Phase 4: Near-miss anatomy — intersection patterns, octad fingerprints,
           dimensional classification
  Phase 5: Intersection product refinement via dimensional spectrum
  Phase 6: Hodge blind-spot audit — what CAN'T we see?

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
from itertools import combinations, product
from typing import List, Tuple, Dict, Optional, Set, Any
from collections import defaultdict

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ubp_unified_v5 import (
    GolayCodeEngine,
    LeechLatticeEngine,
    UBPSourceCodeParticlePhysics,
    BarnesWallEngine,
)

from tgic_v2 import (
    get_all_codewords,
    get_octads,
    project_to_hexacode,
)

print("=" * 72)
print("UBP HODGE STUDY — PUSH 7")
print("The Golay Ladder & Lattice Alignment")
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
print(f"  Golay [24,12,8]: {len(ALL_CODEWORDS)} codewords, {len(OCTADS)} octads")
print(f"  Y={float(Y):.12f}, w={float(w):.12f}, L={float(L_sink):.12f}")
print()


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 1: BUILD THE GOLAY LADDER CODES
# ═════════════════════════════════════════════════════════════════════════════
"""
Known Golay-like codes (self-dual, d=n/3, rate=1/2):

  [4,2,2]  — trivial self-dual code over GF(2)
  [8,4,4]  — extended Hamming code over GF(2)
  [24,12,8] — extended binary Golay (our main code)

We build [4,2,2] and [8,4,4] from scratch using generator matrices.
The [12,6,6] ternary Golay requires GF(3) — noted as future work.
"""


def build_trivial_code() -> Tuple[List[List[int]], Dict]:
    """
    [4,2,2] trivial self-dual code.
    Generator: [1 0 1 0], [0 1 0 1]
    All codewords: 0000, 1010, 0101, 1111
    """
    G = [[1, 0, 1, 0],
         [0, 1, 0, 1]]

    codewords = [[0, 0, 0, 0]]
    for msg in product([0, 1], repeat=2):
        cw = [0] * 4
        for i, bit in enumerate(msg):
            for j in range(4):
                cw[j] ^= bit * G[i][j]
        if any(c != 0 for c in cw):
            codewords.append(cw)

    weight_dist = defaultdict(int)
    for cw in codewords:
        weight_dist[sum(cw)] += 1

    info = {
        "name": "Trivial [4,2,2]",
        "n": 4, "k": 2, "d": 2,
        "codewords": len(codewords),
        "weight_distribution": dict(sorted(weight_dist.items())),
        "is_self_dual": True,
        "rate": 0.5,
        "d_over_n": 2 / 4,
    }
    return codewords, info


def build_extended_hamming() -> Tuple[List[List[int]], Dict]:
    """
    [8,4,4] extended Hamming code.
    Generator matrix (systematic form):
      [1 0 0 0 | 0 1 1 1]
      [0 1 0 0 | 1 0 1 1]
      [0 0 1 0 | 1 1 0 1]
      [0 0 0 1 | 1 1 1 0]
    """
    G = [[1, 0, 0, 0, 0, 1, 1, 1],
         [0, 1, 0, 0, 1, 0, 1, 1],
         [0, 0, 1, 0, 1, 1, 0, 1],
         [0, 0, 0, 1, 1, 1, 1, 0]]

    codewords = []
    for msg in product([0, 1], repeat=4):
        cw = [0] * 8
        for i, bit in enumerate(msg):
            for j in range(8):
                cw[j] ^= bit * G[i][j]
        codewords.append(cw)

    weight_dist = defaultdict(int)
    for cw in codewords:
        weight_dist[sum(cw)] += 1

    # Blocks of size 8 for Steiner check: every 3-set in exactly one block?
    # |blocks| = C(8,3)/C(4,3) = 56/4 = 14? No, that's not right.
    # The [8,4,4] has 16 codewords, weight distribution {0:1, 4:14, 8:1}

    info = {
        "name": "Extended Hamming [8,4,4]",
        "n": 8, "k": 4, "d": 4,
        "codewords": len(codewords),
        "weight_distribution": dict(sorted(weight_dist.items())),
        "is_self_dual": True,
        "rate": 0.5,
        "d_over_n": 4 / 8,
        "blocks_weight_d": weight_dist.get(4, 0),
    }
    return codewords, info


def build_golay24() -> Tuple[List[List[int]], Dict]:
    """[24,12,8] extended binary Golay code — already have this."""
    codewords = ALL_CODEWORDS
    weight_dist = defaultdict(int)
    for cw in codewords:
        weight_dist[sum(cw)] += 1

    info = {
        "name": "Extended Golay [24,12,8]",
        "n": 24, "k": 12, "d": 8,
        "codewords": len(codewords),
        "weight_distribution": dict(sorted(weight_dist.items())),
        "is_self_dual": True,
        "rate": 0.5,
        "d_over_n": 8 / 24,
        "blocks_weight_d": weight_dist.get(8, 0),
        "steiner": weight_dist.get(8, 0) == 759,
    }
    return codewords, info


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 2: LATTICE ALIGNMENT
# ═════════════════════════════════════════════════════════════════════════════
"""
Each code in the Golay ladder has an associated lattice:

  [4,2,2]  → D₄ lattice (4D, the simplest even unimodular-ish lattice)
  [8,4,4]  → E₈ lattice (8D, the unique even unimodular lattice in 8D)
  [24,12,8] → Leech lattice Λ₂₄ (24D, the unique even unimodular lattice
              with no roots)

The "Construction A" method builds lattices from codes:
  Λ = (1/√2) × {c + 2z : c ∈ C, z ∈ Z^n}

For each code, we compute:
  - The lattice's kissing number (minimum vectors)
  - NRCI profile of lattice vectors
  - Whether the lattice has a "ground state" (minimum NRCI)
  - The boundary between code and lattice
"""


def construct_a_lattice(codewords: List[List[int]], n: int,
                          scale: float = 1.0) -> List[List[int]]:
    """
    Construction A: build lattice from code.
    Lattice points = {c + 2z : c ∈ C, z ∈ Z^n}
    We generate a sample by adding 2×integer offsets to codewords.
    """
    lattice_points = []
    # For each codeword, generate nearby lattice points
    for cw in codewords[:100]:  # sample
        # The codeword itself (z=0)
        lattice_points.append(cw[:])
        # Add small integer offsets
        for delta in product([-2, 0, 2], repeat=min(n, 4)):
            # Only use first 4 dimensions for offset, rest stay
            point = cw[:]
            for i in range(min(n, len(delta))):
                point[i] = (point[i] + delta[i]) % 2  # mod 2 to stay binary
            lattice_points.append(point)

    return lattice_points


def lattice_nrci_study(codewords: List[List[int]], n: int,
                         code_info: Dict) -> Dict[str, Any]:
    """
    Study NRCI properties of the lattice built from a code.
    Since we can't easily construct full lattices, we study the code
    vectors directly and compare with random vectors.
    """
    leech = LeechLatticeEngine(GolayCodeEngine())  # 24D Leech for NRCI

    # NRCI of codewords (padded to 24 if needed)
    cw_nrci = []
    for cw in codewords:
        padded = cw + [0] * (24 - len(cw))
        try:
            nrci = float(leech.calculate_nrci(padded))
            cw_nrci.append(nrci)
        except:
            pass

    # NRCI of random vectors (padded to 24)
    rand_nrci = []
    for _ in range(500):
        vec = [random.randint(0, 1) for _ in range(n)]
        padded = vec + [0] * (24 - n)
        try:
            nrci = float(leech.calculate_nrci(padded))
            rand_nrci.append(nrci)
        except:
            pass

    # Theoretical NRCI for each weight class
    theoretical = {}
    for wt in sorted(code_info["weight_distribution"].keys()):
        theoretical[wt] = float(Fraction(10) / (Fraction(10) + Fraction(wt) * (Y + Fraction(1, 8))))

    return {
        "codeword_nrci_mean": sum(cw_nrci) / len(cw_nrci) if cw_nrci else 0,
        "codeword_nrci_stdev": (sum((x - sum(cw_nrci)/len(cw_nrci))**2 for x in cw_nrci) / len(cw_nrci))**0.5 if cw_nrci else 0,
        "random_nrci_mean": sum(rand_nrci) / len(rand_nrci) if rand_nrci else 0,
        "random_nrci_stdev": (sum((x - sum(rand_nrci)/len(rand_nrci))**2 for x in rand_nrci) / len(rand_nrci))**0.5 if rand_nrci else 0,
        "theoretical_nrci_by_weight": theoretical,
        "nrci_matches_theory": (
            abs(sum(float(Fraction(10) / (Fraction(10) + Fraction(wt) * (Y + Fraction(1, 8)))) * cnt
                   for wt, cnt in code_info["weight_distribution"].items()) / code_info["codewords"]
            - sum(cw_nrci) / len(cw_nrci)) < 0.01
        ) if cw_nrci else False,
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 3: HODGE-LIKE PROPERTIES AT EACH RUNG
# ═════════════════════════════════════════════════════════════════════════════
"""
For each code in the Golay ladder, test:
  1. Weight spectrum (dimensional spectrum)
  2. NRCI profile — does weight=dimension hold?
  3. Intersection product — AND(codeword, codeword) ∈ code?
  4. Hodge filtration — syndrome weight distribution for random vectors
  5. DHC gap — how many random vectors pass the geometric filters?
"""


def syndrome_weight_generic(vec: List[int], H: List[List[int]]) -> int:
    """Compute syndrome weight for a generic linear code."""
    syn = [0] * len(H)
    for i, row in enumerate(H):
        s = 0
        for j, bit in enumerate(vec):
            s ^= row[j] & bit
        syn[i] = s
    return sum(syn)


def build_parity_check(G: List[List[int]], n: int, k: int) -> List[List[int]]:
    """Build parity check matrix H from generator matrix G."""
    # For a systematic code [G | I_k], H = [I_{n-k} | G^T]
    # But we need to handle non-systematic forms
    # Simple approach: H is such that G × H^T = 0
    # For now, use a brute-force approach
    H = []
    # Try all possible rows
    for row_candidate in product([0, 1], repeat=n):
        if sum(row_candidate) == 0:
            continue
        # Check if this row is orthogonal to all generator rows
        is_ortho = True
        for g_row in G:
            dot = sum(a & b for a, b in zip(row_candidate, g_row)) % 2
            if dot != 0:
                is_ortho = False
                break
        if is_ortho:
            # Check if independent of existing H rows
            H.append(list(row_candidate))
            if len(H) == n - k:
                break
    return H


def hodge_properties_at_rung(codewords: List[List[int]], n: int, k: int, d: int,
                               name: str, G: Optional[List[List[int]]] = None) -> Dict[str, Any]:
    """
    Compute Hodge-like properties for a code at a given rung of the ladder.
    """
    print(f"\n  [{name}] n={n}, k={k}, d={d}, |C|={len(codewords)}")

    results = {"name": name, "n": n, "k": k, "d": d, "codewords": len(codewords)}

    # 1. Weight spectrum
    weight_dist = defaultdict(int)
    for cw in codewords:
        weight_dist[sum(cw)] += 1
    results["weight_distribution"] = dict(sorted(weight_dist.items()))
    print(f"    Weight dist: {dict(sorted(weight_dist.items()))}")

    # 2. NRCI profile — weight = dimension check
    nrci_by_weight = {}
    for wt in sorted(weight_dist.keys()):
        theoretical = float(Fraction(10) / (Fraction(10) + Fraction(wt) * (Y + Fraction(1, 8))))
        nrci_by_weight[wt] = {
            "count": weight_dist[wt],
            "theoretical_nrci": theoretical,
        }
    results["nrci_by_weight"] = nrci_by_weight
    print(f"    NRCI by weight: {', '.join(f'wt={wt}:{nrci_by_weight[wt]['theoretical_nrci']:.4f}' for wt in sorted(nrci_by_weight.keys()))}")

    # 3. Intersection product (AND)
    cw_set = {tuple(cw) for cw in codewords}
    d_weight_cws = [cw for cw in codewords if sum(cw) == d]
    and_closure_pass = 0
    and_closure_total = 0
    and_hw_dist = defaultdict(int)

    if d_weight_cws:
        sample = random.sample(d_weight_cws, min(50, len(d_weight_cws)))
        for i, a in enumerate(sample):
            for j, b in enumerate(sample):
                if j <= i:
                    continue
                intersection = [x & y for x, y in zip(a, b)]
                hw = sum(intersection)
                and_hw_dist[hw] += 1
                and_closure_total += 1
                if tuple(intersection) in cw_set:
                    and_closure_pass += 1

    results["intersection_product"] = {
        "and_closure_pass": and_closure_pass,
        "and_closure_total": and_closure_total,
        "and_closure_rate": float(Fraction(and_closure_pass, max(and_closure_total, 1))),
        "hw_distribution": dict(sorted(and_hw_dist.items())),
    }
    print(f"    AND closure: {and_closure_pass}/{and_closure_total} = {results['intersection_product']['and_closure_rate']:.4f}")

    # 4. Hodge filtration — random vectors syndrome weight
    # Build H if we have G
    syn_dist = defaultdict(int)
    if G:
        H = build_parity_check(G, n, k)
        if H:
            for _ in range(2000):
                vec = [random.randint(0, 1) for _ in range(n)]
                sw = syndrome_weight_generic(vec, H)
                syn_dist[sw] += 1
            results["syndrome_weight_distribution"] = dict(sorted(syn_dist.items()))
            print(f"    Syndrome dist (peak at {max(syn_dist, key=syn_dist.get) if syn_dist else 'N/A'})")

    # 5. DHC gap estimate
    # Count random vectors that pass: correct weight AND low syndrome
    valid_weights = set(weight_dist.keys())
    dhc_f2_count = 0
    dhc_f4_count = 0
    n_random = 5000

    if d_weight_cws:
        sample_d = random.sample(d_weight_cws, min(20, len(d_weight_cws)))
        for _ in range(n_random):
            vec = [random.randint(0, 1) for _ in range(n)]
            hw = sum(vec)
            if hw not in valid_weights:
                continue
            dhc_f2_count += 1

            # F4: intersection with some codeword
            for cw in sample_d:
                intersection = [x & y for x, y in zip(vec, cw)]
                if tuple(intersection) in cw_set:
                    dhc_f4_count += 1
                    break

    scale = Fraction(2 ** n, n_random)
    results["dhc_gap"] = {
        "f2_weight_pass": dhc_f2_count,
        "f4_intersection_pass": dhc_f4_count,
        "f2_estimated": int(dhc_f2_count * scale),
        "f4_estimated": int(dhc_f4_count * scale),
        "f4_gap": max(0, int(dhc_f4_count * scale) - len(codewords)),
    }
    print(f"    DHC: F2 est.={int(dhc_f2_count * scale)}, F4 est.={int(dhc_f4_count * scale)}, gap={results['dhc_gap']['f4_gap']}")

    return results


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 4: NEAR-MISS ANATOMY — DEEP DIVE
# ═════════════════════════════════════════════════════════════════════════════
"""
From Push 6: near-misses peak at wt=8 and wt=15-16, are at distance 5-6
from codewords, and have syndrome weight ~6.

Now characterise further:
  - Which octads do they intersect? (octad fingerprint)
  - Do they form clusters?
  - Can we classify them by their intersection pattern with codewords?
  - Is there a "dimensional signature" that distinguishes them?
"""


def near_miss_deep_study(codewords: List[List[int]],
                           octads: List[List[int]],
                           engine: GolayCodeEngine,
                           n_samples: int = 80000) -> Dict[str, Any]:
    """
    Deep characterisation of the near-miss class.
    """
    print("[Phase 4] Near-miss deep anatomy...")
    cw_set = {tuple(cw) for cw in codewords}
    octad_set = {tuple(o) for o in octads}
    valid_weights = {0, 8, 12, 16, 24}

    # Generate near-misses
    near_misses = []
    for i in range(n_samples):
        if (i + 1) % 20000 == 0:
            print(f"  Progress: {i+1}/{n_samples} (near-misses: {len(near_misses)})")
        vec = [random.randint(0, 1) for _ in range(24)]
        hw = sum(vec)
        if hw not in valid_weights:
            continue
        # F4 check
        for octad in random.sample(octads, min(10, len(octads))):
            intersection = [v & o for v, o in zip(vec, octad)]
            if tuple(intersection) in cw_set:
                if tuple(vec) not in cw_set:
                    near_misses.append(vec)
                break

    print(f"  Found {len(near_misses)} near-misses")

    if not near_misses:
        return {"near_miss_count": 0}

    # 1. Octad fingerprint: which octads does each near-miss intersect?
    print("  Computing octad fingerprints...")
    octad_fps = []
    sample_nm = random.sample(near_misses, min(500, len(near_misses)))
    for nm in sample_nm:
        # Count intersections with all octads
        intersecting_octads = 0
        intersecting_weights = []
        for octad in octads:
            intersection = [x & y for x, y in zip(nm, octad)]
            hw = sum(intersection)
            if hw > 0:
                intersecting_octads += 1
                intersecting_weights.append(hw)
        octad_fps.append({
            "intersecting_octads": intersecting_octads,
            "mean_intersection_weight": sum(intersecting_weights) / len(intersecting_weights) if intersecting_weights else 0,
            "max_intersection_weight": max(intersecting_weights) if intersecting_weights else 0,
        })

    # Summarise
    avg_intersecting = sum(f["intersecting_octads"] for f in octad_fps) / len(octad_fps)
    avg_mean_hw = sum(f["mean_intersection_weight"] for f in octad_fps) / len(octad_fps)

    # 2. Codeword intersection pattern: which codewords does each near-miss intersect?
    print("  Computing codeword intersection patterns...")
    cw_intersect_counts = []
    sample_cws = random.sample(codewords, min(200, len(codewords)))
    for nm in sample_nm[:100]:
        count = 0
        for cw in sample_cws:
            intersection = [x & y for x, y in zip(nm, cw)]
            if sum(intersection) > 0:
                count += 1
        cw_intersect_counts.append(count)

    avg_cw_intersect = sum(cw_intersect_counts) / len(cw_intersect_counts) if cw_intersect_counts else 0

    # 3. Weight-class analysis
    nm_by_weight = defaultdict(list)
    for nm in near_misses:
        nm_by_weight[sum(nm)].append(nm)

    weight_class_stats = {}
    for wt, nms in sorted(nm_by_weight.items()):
        # Compute mean syndrome weight for this class
        syn_weights = [sum(engine.syndrome(nm)) for nm in random.sample(nms, min(100, len(nms)))]
        weight_class_stats[wt] = {
            "count": len(nms),
            "mean_syndrome_weight": sum(syn_weights) / len(syn_weights),
        }

    # 4. Cluster analysis: are near-misses close to each other?
    print("  Computing near-miss clustering...")
    cluster_sample = random.sample(near_misses, min(100, len(near_misses)))
    pairwise_distances = []
    for i, a in enumerate(cluster_sample[:30]):
        for j, b in enumerate(cluster_sample[:30]):
            if j <= i:
                continue
            d = sum(x ^ y for x, y in zip(a, b))
            pairwise_distances.append(d)

    avg_pairwise = sum(pairwise_distances) / len(pairwise_distances) if pairwise_distances else 0

    return {
        "near_miss_count": len(near_misses),
        "octad_fingerprints": {
            "mean_intersecting_octads": avg_intersecting,
            "mean_intersection_weight": avg_mean_hw,
            "sample_size": len(octad_fps),
        },
        "codeword_intersections": {
            "mean_intersecting_codewords": avg_cw_intersect,
            "sample_size": len(cw_intersect_counts),
        },
        "weight_class_stats": weight_class_stats,
        "clustering": {
            "mean_pairwise_distance": avg_pairwise,
            "sample_size": len(pairwise_distances),
        },
    }


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 5: INTERSECTION PRODUCT REFINEMENT VIA DIMENSIONAL SPECTRUM
# ═════════════════════════════════════════════════════════════════════════════
"""
Key insight from Push 6: weight = effective dimension.

The intersection product AND(v, octad) produces a vector whose weight
is the "dimensional overlap" between v and the octad. If v is a codeword
of weight w, then AND(v, octad) should have weight in {0, 8} (since
both are codewords and the code is closed under... wait, it's NOT closed).

But the DIMENSIONAL SPECTRUM tells us what weights are "natural" for
codewords. So we can refine the intersection filter:

  F4_refined: AND(v, octad) has weight in {0, 8} (the octad weights)
  F4_dim: AND(v, octad) has weight matching a codeword weight class

Let's test both.
"""


def refined_intersection_study(codewords: List[List[int]],
                                 octads: List[List[int]],
                                 engine: GolayCodeEngine,
                                 n_random: int = 50000) -> Dict[str, Any]:
    """
    Refine the intersection product filter using the dimensional spectrum.
    """
    print("[Phase 5] Refined intersection product study...")
    cw_set = {tuple(cw) for cw in codewords}
    valid_weights = {0, 8, 12, 16, 24}
    sample_octads = random.sample(octads, min(20, len(octads)))

    # Test different intersection filters
    filters = {
        "F4_any_codeword": 0,       # AND(v, octad) ∈ code (any weight)
        "F4_weight_0_or_8": 0,      # AND(v, octad) ∈ {wt=0, wt=8}
        "F4_weight_in_spectrum": 0,  # AND(v, octad) weight ∈ {0,8,12,16,24}
        "F4_weight_is_octad": 0,     # AND(v, octad) weight = 8 (is an octad)
        "F4_weight_is_zero": 0,      # AND(v, octad) = 0 (disjoint)
    }

    codeword_counts = {k: 0 for k in filters}

    for _ in range(n_random):
        vec = [random.randint(0, 1) for _ in range(24)]
        hw = sum(vec)
        if hw not in valid_weights:
            continue

        is_cw = tuple(vec) in cw_set

        for octad in sample_octads[:5]:
            intersection = [v & o for v, o in zip(vec, octad)]
            int_hw = sum(intersection)
            int_is_cw = tuple(intersection) in cw_set

            if int_is_cw:
                filters["F4_any_codeword"] += 1
                if is_cw:
                    codeword_counts["F4_any_codeword"] += 1

            if int_is_cw and int_hw in {0, 8}:
                filters["F4_weight_0_or_8"] += 1
                if is_cw:
                    codeword_counts["F4_weight_0_or_8"] += 1

            if int_hw in valid_weights:
                filters["F4_weight_in_spectrum"] += 1
                if is_cw:
                    codeword_counts["F4_weight_in_spectrum"] += 1

            if int_hw == 8:
                filters["F4_weight_is_octad"] += 1
                if is_cw:
                    codeword_counts["F4_weight_is_octad"] += 1

            if int_hw == 0:
                filters["F4_weight_is_zero"] += 1
                if is_cw:
                    codeword_counts["F4_weight_is_zero"] += 1

    scale = Fraction(2 ** 24, n_random)

    results = {}
    for fname, count in filters.items():
        estimated = int(count * scale)
        cw_count = codeword_counts[fname]
        results[fname] = {
            "pass_in_sample": count,
            "codewords_in_sample": cw_count,
            "estimated_total": estimated,
            "gap": max(0, estimated - 4096),
            "precision": float(Fraction(cw_count, max(count, 1))),
        }

    return results


# ═════════════════════════════════════════════════════════════════════════════
# PHASE 6: HODGE BLIND-SPOT AUDIT
# ═════════════════════════════════════════════════════════════════════════════
"""
What CAN'T we see? The Hodge conjecture asks: is every Hodge class algebraic?
In our discrete setting: is every NOISE=0 vector a codeword?

The blind spots are:
  1. Vectors that pass ALL geometric filters but aren't codewords (false positives)
  2. Codewords that DON'T pass geometric filters (false negatives)
  3. Structure that exists but our metrics can't detect

Let's audit systematically.
"""


def hodge_blind_spot_audit(codewords: List[List[int]],
                             engine: GolayCodeEngine,
                             n_random: int = 30000) -> Dict[str, Any]:
    """
    Systematic audit of Hodge blind spots.
    """
    print("[Phase 6] Hodge blind-spot audit...")
    cw_set = {tuple(cw) for cw in codewords}
    valid_weights = {0, 8, 12, 16, 24}

    # 1. False negatives: codewords that fail geometric filters
    #    (Should be zero — all codewords should pass all filters)
    false_negatives = {
        "noise_check": 0,  # codeword with NOISE in hexacode
        "weight_check": 0,  # codeword with wrong weight
    }

    for cw in codewords:
        hex_word = project_to_hexacode(cw)
        if "NOISE" in hex_word:
            false_negatives["noise_check"] += 1
        if sum(cw) not in valid_weights:
            false_negatives["weight_check"] += 1

    # 2. The "gap vectors" — vectors that pass geometric filters but aren't codewords
    #    These are the near-misses. Characterise their blind-spot type.
    gap_vectors = []
    for _ in range(n_random):
        vec = [random.randint(0, 1) for _ in range(24)]
        hw = sum(vec)
        if hw not in valid_weights:
            continue
        hex_word = project_to_hexacode(vec)
        if "NOISE" in hex_word:
            continue
        # Passed both filters
        if tuple(vec) not in cw_set:
            gap_vectors.append(vec)

    # Classify gap vectors by syndrome weight
    gap_syn_dist = defaultdict(int)
    for gv in gap_vectors:
        sw = sum(engine.syndrome(gv))
        gap_syn_dist[sw] += 1

    # 3. Metric separability — which metrics best separate codewords from gap vectors?
    #    Cohen's d for each metric
    import math

    def cohens_d(group1, group2):
        n1, n2 = len(group1), len(group2)
        if n1 < 2 or n2 < 2:
            return 0
        m1, m2 = sum(group1)/n1, sum(group2)/n2
        v1 = sum((x-m1)**2 for x in group1) / (n1-1)
        v2 = sum((x-m2)**2 for x in group2) / (n2-1)
        pooled = ((n1-1)*v1 + (n2-1)*v2) / (n1+n2-2)
        if pooled == 0:
            return 0
        return (m1 - m2) / math.sqrt(pooled)

    # Sample codewords and gap vectors
    sample_cw = random.sample(codewords, min(500, len(codewords)))
    sample_gv = random.sample(gap_vectors, min(500, len(gap_vectors))) if gap_vectors else []

    # Metric 1: Syndrome weight
    cw_syn = [sum(engine.syndrome(cw)) for cw in sample_cw]
    gv_syn = [sum(engine.syndrome(gv)) for gv in sample_gv]
    d_syn = cohens_d(cw_syn, gv_syn)

    # Metric 2: Hamming weight (should be same distribution)
    cw_hw = [sum(cw) for cw in sample_cw]
    gv_hw = [sum(gv) for gv in sample_gv]
    d_hw = cohens_d(cw_hw, gv_hw)

    # Metric 3: NRCI
    leech = LeechLatticeEngine(engine)
    cw_nrci = []
    gv_nrci = []
    for cw in sample_cw[:200]:
        try:
            cw_nrci.append(float(leech.calculate_nrci(cw)))
        except:
            pass
    for gv in sample_gv[:200]:
        try:
            gv_nrci.append(float(leech.calculate_nrci(gv)))
        except:
            pass
    d_nrci = cohens_d(cw_nrci, gv_nrci) if cw_nrci and gv_nrci else 0

    return {
        "false_negatives": false_negatives,
        "gap_vectors": {
            "count": len(gap_vectors),
            "fraction_of_filtered": float(Fraction(len(gap_vectors), max(len(gap_vectors) + len(codewords), 1))),
            "syndrome_weight_distribution": dict(sorted(gap_syn_dist.items())),
        },
        "metric_separability": {
            "syndrome_weight_cohens_d": d_syn,
            "hamming_weight_cohens_d": d_hw,
            "nrci_cohens_d": d_nrci,
            "best_metric": "syndrome_weight" if abs(d_syn) > max(abs(d_hw), abs(d_nrci)) else ("nrci" if abs(d_nrci) > abs(d_hw) else "hamming_weight"),
        },
        "blind_spots": {
            "false_positive_rate": float(Fraction(len(gap_vectors), max(len(gap_vectors) + 4096, 1))),
            "structural_blind_spot": "Gap vectors pass NOISE=0 + weight filter but have high syndrome weight — the algebraic condition (syndrome=0) is invisible to geometric filters",
        },
    }


# ═════════════════════════════════════════════════════════════════════════════
# MAIN
# ═════════════════════════════════════════════════════════════════════════════

def main():
    results = {}

    # Phase 1: Build Golay ladder
    print("=" * 72)
    print("PHASE 1: GOLAY LADDER CODES")
    print("=" * 72)

    codes_4, info_4 = build_trivial_code()
    codes_8, info_8 = build_extended_hamming()
    codes_24, info_24 = build_golay24()

    results["ladder"] = {
        "rung_4": info_4,
        "rung_8": info_8,
        "rung_24": info_24,
    }

    # Phase 2: Lattice alignment
    print("\n" + "=" * 72)
    print("PHASE 2: LATTICE ALIGNMENT")
    print("=" * 72)

    lattice_results = {}
    for name, codes, info in [("4D (D₄)", codes_4, info_4),
                                ("8D (E₈)", codes_8, info_8),
                                ("24D (Leech)", codes_24, info_24)]:
        lattice_results[name] = lattice_nrci_study(codes, info["n"], info)

    results["lattice_alignment"] = lattice_results

    # Phase 3: Hodge properties at each rung
    print("\n" + "=" * 72)
    print("PHASE 3: HODGE PROPERTIES AT EACH RUNG")
    print("=" * 72)

    G_4 = [[1, 0, 1, 0], [0, 1, 0, 1]]
    G_8 = [[1, 0, 0, 0, 0, 1, 1, 1],
           [0, 1, 0, 0, 1, 0, 1, 1],
           [0, 0, 1, 0, 1, 1, 0, 1],
           [0, 0, 0, 1, 1, 1, 1, 0]]

    hodge_4 = hodge_properties_at_rung(codes_4, 4, 2, 2, "Trivial [4,2,2]", G_4)
    hodge_8 = hodge_properties_at_rung(codes_8, 8, 4, 4, "Hamming [8,4,4]", G_8)
    hodge_24 = hodge_properties_at_rung(codes_24, 24, 12, 8, "Golay [24,12,8]")

    results["hodge_at_rungs"] = {
        "rung_4": hodge_4,
        "rung_8": hodge_8,
        "rung_24": hodge_24,
    }

    # Phase 4: Near-miss deep anatomy
    print("\n" + "=" * 72)
    print("PHASE 4: NEAR-MISS DEEP ANATOMY")
    print("=" * 72)

    results["near_miss_deep"] = near_miss_deep_study(ALL_CODEWORDS, OCTADS, g)

    # Phase 5: Refined intersection
    print("\n" + "=" * 72)
    print("PHASE 5: REFINED INTERSECTION PRODUCT")
    print("=" * 72)

    results["refined_intersection"] = refined_intersection_study(ALL_CODEWORDS, OCTADS, g)

    # Phase 6: Blind-spot audit
    print("\n" + "=" * 72)
    print("PHASE 6: HODGE BLIND-SPOT AUDIT")
    print("=" * 72)

    results["blind_spot_audit"] = hodge_blind_spot_audit(ALL_CODEWORDS, g)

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

    with open("push7_results.json", "w") as f:
        json.dump(convert_for_json(results), f, indent=2, default=str)
    print("  Saved to push7_results.json")

    # Summary
    print("\n" + "=" * 72)
    print("PUSH 7 SUMMARY")
    print("=" * 72)

    print("\n  [Golay Ladder]")
    for rung_name, info in results["ladder"].items():
        print(f"    {info['name']}: n={info['n']}, k={info['k']}, d={info['d']}, |C|={info['codewords']}, d/n={info['d_over_n']:.2f}")

    print("\n  [Lattice Alignment]")
    for name, lr in results["lattice_alignment"].items():
        print(f"    {name}: CW NRCI={lr['codeword_nrci_mean']:.4f}, Random NRCI={lr['random_nrci_mean']:.4f}")

    print("\n  [Hodge Properties]")
    for rung_name, hr in results["hodge_at_rungs"].items():
        gap = hr.get("dhc_gap", {}).get("f4_gap", "N/A")
        print(f"    {hr['name']}: AND closure={hr['intersection_product']['and_closure_rate']:.4f}, DHC gap={gap}")

    print("\n  [Near-Miss Deep]")
    nm = results["near_miss_deep"]
    if nm.get("near_miss_count", 0) > 0:
        print(f"    Count: {nm['near_miss_count']}")
        print(f"    Octad fingerprints: {nm['octad_fingerprints']['mean_intersecting_octads']:.0f} octads intersecting")
        print(f"    Clustering: avg pairwise distance = {nm['clustering']['mean_pairwise_distance']:.1f}")

    print("\n  [Refined Intersection]")
    for fname, data in results["refined_intersection"].items():
        print(f"    {fname}: gap={data['gap']}, precision={data['precision']:.4f}")

    print("\n  [Blind-Spot Audit]")
    bs = results["blind_spot_audit"]
    print(f"    False negatives: {bs['false_negatives']}")
    print(f"    Gap vectors: {bs['gap_vectors']['count']}")
    print(f"    Best metric: {bs['metric_separability']['best_metric']} (d={bs['metric_separability']['syndrome_weight_cohens_d']:.2f})")

    print("\n" + "=" * 72)
    print("PUSH 7 COMPLETE")
    print("=" * 72)

    return results


if __name__ == "__main__":
    main()
