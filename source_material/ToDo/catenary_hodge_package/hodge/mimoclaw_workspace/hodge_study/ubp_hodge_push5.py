#!/usr/bin/env python3
"""
================================================================================
UBP HODGE STUDY — PUSH 5: Graded NRCI, Intersection Product & Hodge Filtration
================================================================================

PURPOSE: Attack the three most productive development leads from Push 2b's
  finding that DHC converse fails (NOISE=0 catches ~63K vectors vs 4096 codewords).

  SCP-03 (HIGH): Hodge Filtration — define a graded filtration that is strictly
    weaker than codeword membership. Vectors with syndrome weight ≤ k model
    "Hodge-like but possibly transcendental" classes.

  SCP-04 (HIGH): Intersection Product — formalize AND as cup product on the
    Golay code space. Study ring-theoretic properties (associative? commutative?
    unital? Does it respect the code structure?).

  SCP-07 (HIGH): Graded NRCI — replace scalar NRCI with a 3×3 matrix NRCI^{p,q}
    using the 3-block structure (bits 0-7, 8-15, 16-23). This preserves the
    grading information essential to Hodge theory.

APPROACH: Each filter is tested independently and in combination. We measure:
  - Precision: what fraction of filtered vectors are actual codewords?
  - Recall: what fraction of codewords pass the filter?
  - Gap reduction: how much does the filter reduce the 63K → 4096 gap?

DEPENDENCIES: Python 3.8+ stdlib only.  Imports from tgic_v2.py and ubp_unified_v5.py.
DATE: 2026-07-21
STATUS: Push 5 — Active Investigation
================================================================================
"""

from __future__ import annotations
import sys
import os
import json
import random
import math
import hashlib
from fractions import Fraction
from itertools import combinations, product
from typing import List, Tuple, Dict, Optional, Set, FrozenSet, Any
from dataclasses import dataclass, field
from collections import defaultdict

# ── Import UBP core ──────────────────────────────────────────────────────────
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from ubp_unified_v5 import (
    GolayCodeEngine,
    LeechLatticeEngine,
    UBPSourceCodeParticlePhysics,
    TriadActivationEngine,
    BarnesWallEngine,
    MonsterGroup,
)

from tgic_v2 import (
    get_all_codewords,
    get_octads,
    apply_mog_permutation,
    set_mog_key,
    auto_hunt_mog_key,
    project_to_hexacode,
    holomorphic_balance,
    xor,
    _GF4_ADD,
    _gf4_add,
)

# ── Initialise UBP engines ───────────────────────────────────────────────────
print("=" * 72)
print("UBP HODGE STUDY — PUSH 5")
print("Graded NRCI × Intersection Product × Hodge Filtration")
print("=" * 72)

g = GolayCodeEngine()
l = LeechLatticeEngine(g)
pp = UBPSourceCodeParticlePhysics()
bw = BarnesWallEngine(256)

print(f"  Golay engine   : [24,12,8] code, {len(g.get_all_codewords())} codewords")
print(f"  Leech engine   : dim={l.DIM}, kissing={l.KISSING}")
print(f"  UBP Y          : {float(pp.Y):.12f}")
print(f"  UBP wobble     : {float(pp.wobble):.12f}")
print(f"  UBP L (D-Sink) : {float(pp.L):.12f}")
print()

# ── Gather all codewords and octads ──────────────────────────────────────────
print("[Phase 0] Building code tables...")
ALL_CODEWORDS = get_all_codewords()  # 4096 codewords
OCTADS = get_octads()                # 759 weight-8 codewords
CODEWORD_SET = {tuple(cw) for cw in ALL_CODEWORDS}
print(f"  Codewords: {len(ALL_CODEWORDS)}")
print(f"  Octads   : {len(OCTADS)}")
print()

# ── Weight distribution ──────────────────────────────────────────────────────
weight_dist = defaultdict(int)
for cw in ALL_CODEWORDS:
    weight_dist[sum(cw)] += 1
print(f"  Weight distribution: {dict(weight_dist)}")
print()


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 1: GRADED NRCI (SCP-07)
# ═════════════════════════════════════════════════════════════════════════════
"""
Hodge structure is a GRADED decomposition H^k = ⊕ H^{p,q}.
Scalar NRCI loses this grading. We define a 3×3 NRCI matrix using the
natural 3-block structure of 24-bit vectors:

  Block 0: bits 0-7   (X-block)
  Block 1: bits 8-15  (Y-block)
  Block 2: bits 16-23 (Z-block)

For each pair (i,j) of blocks, define:
  NRCI^{i,j} = 10 / (10 + tax_ij)

where tax_ij measures the interaction cost between blocks i and j.

This gives a symmetric 3×3 matrix. The diagonal entries NRCI^{i,i}
measure intra-block coherence. The off-diagonal entries measure
inter-block coherence (analogous to mixed Hodge pieces H^{p,q} with p≠q).

Key hypothesis: codewords should have a characteristic NRCI profile
that distinguishes them from random vectors, even when scalar NRCI doesn't.
"""


def extract_blocks(vec: List[int]) -> Tuple[List[int], List[int], List[int]]:
    """Split 24-bit vector into three 8-bit blocks."""
    return vec[0:8], vec[8:16], vec[16:24]


def block_tax(block_a: List[int], block_b: List[int]) -> Fraction:
    """
    Compute the interaction tax between two 8-bit blocks.
    This measures how much 'information' flows between blocks.

    For two binary blocks a, b:
      tax(a,b) = HW(a XOR b) * Y + Norm²(a XOR b) / 8

    When a == b, tax = 0 (perfect coherence).
    When a and b are maximally different, tax is maximal.
    """
    Y = pp.Y
    diff = [a ^ b for a, b in zip(block_a, block_b)]
    hw = sum(diff)
    norm_sq = sum(d * d for d in diff)  # same as HW for binary
    return Fraction(hw) * Y + Fraction(norm_sq, 8)


def graded_nrci_matrix(vec: List[int]) -> List[List[Fraction]]:
    """
    Compute the 3×3 graded NRCI matrix for a 24-bit vector.

    Returns a 3×3 matrix of Fraction values.
    Diagonal: NRCI^{i,i} = 10 / (10 + tax(block_i, block_i))
      (tax(block, block) = 0 for binary vectors, so diagonal = 1.0)
    Off-diagonal: NRCI^{i,j} = 10 / (10 + tax(block_i, block_j))
    """
    blocks = extract_blocks(vec)
    matrix = [[Fraction(0)] * 3 for _ in range(3)]

    for i in range(3):
        for j in range(3):
            t = block_tax(blocks[i], blocks[j])
            matrix[i][j] = Fraction(10, 1) / (Fraction(10, 1) + t)

    return matrix


def graded_nrci_summary(matrix: List[List[Fraction]]) -> Dict[str, Any]:
    """
    Extract summary statistics from the graded NRCI matrix.

    Returns:
      - off_diag_mean: mean of off-diagonal entries (mixed Hodge coherence)
      - off_diag_min: minimum off-diagonal entry (weakest mixed coherence)
      - diagonal_mean: should be 1.0 for binary vectors
      - is_diagonal: True if off-diagonal entries are all close to 1.0
        (meaning blocks are identical — maximum coherence)
    """
    off_diag = []
    diag = []
    for i in range(3):
        for j in range(3):
            val = float(matrix[i][j])
            if i == j:
                diag.append(val)
            else:
                off_diag.append(val)

    return {
        "off_diag_mean": sum(off_diag) / len(off_diag) if off_diag else 0.0,
        "off_diag_min": min(off_diag) if off_diag else 0.0,
        "off_diag_max": max(off_diag) if off_diag else 0.0,
        "diagonal_mean": sum(diag) / len(diag) if diag else 0.0,
        "is_diagonal": all(abs(v - 1.0) < 1e-10 for v in diag),
    }


def graded_nrci_signature(vec: List[int]) -> Tuple[Fraction, ...]:
    """
    Compute a hashable signature from the graded NRCI matrix.
    Uses the upper triangle (including diagonal) as a flat tuple.
    """
    matrix = graded_nrci_matrix(vec)
    sig = []
    for i in range(3):
        for j in range(i, 3):
            sig.append(matrix[i][j])
    return tuple(sig)


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 2: INTERSECTION PRODUCT (SCP-04)
# ═════════════════════════════════════════════════════════════════════════════
"""
Algebraic cycles intersect (cup product in cohomology). The Hodge Conjecture
requires that the ring structure of algebraic cycles maps onto the ring
structure of Hodge classes.

UBP candidate: AND operation on 24-bit vectors models intersection.
If v, w are codewords, is v AND w also a codeword? Is it close?

We study:
  1. Closure: is AND(codeword, codeword) always a codeword?
  2. Identity: is there a codeword e such that AND(e, v) = v for all v?
  3. Annihilator: is there a codeword z such that AND(z, v) = 0 for all v?
  4. Associativity: AND(AND(a,b),c) = AND(a,AND(b,c)) — trivially true for AND
  5. Commutativity: AND(a,b) = AND(b,a) — trivially true for AND
  6. Distribution over XOR: AND(a, XOR(b,c)) = XOR(AND(a,b), AND(a,c))
     This would make (GF(2)^24, XOR, AND) a ring. Is the code an ideal?

Also test: does AND preserve the Hodge filtration (syndrome weight)?
"""


def bitwise_and(a: List[int], b: List[int]) -> List[int]:
    """Bitwise AND of two 24-bit vectors."""
    return [x & y for x, y in zip(a, b)]


def bitwise_xor(a: List[int], b: List[int]) -> List[int]:
    """Bitwise XOR of two 24-bit vectors."""
    return [x ^ y for x, y in zip(a, b)]


def intersection_product_study(codewords: List[List[int]],
                                sample_size: int = 500) -> Dict[str, Any]:
    """
    Study the intersection product (AND) on the Golay code.

    Tests:
      1. Closure: AND(octad, octad) ∈ code?
      2. Identity: AND(all_ones, v) = v?
      3. Annihilator: AND(all_zeros, v) = 0?
      4. Distribution: AND(a, XOR(b,c)) = XOR(AND(a,b), AND(a,c))?
      5. Hodge filtration preservation: does AND preserve syndrome weight?
    """
    cw_set = {tuple(cw) for cw in codewords}
    octads = [cw for cw in codewords if sum(cw) == 8]
    weight_12 = [cw for cw in codewords if sum(cw) == 12]

    results = {}

    # 1. Closure: AND(octad, octad)
    print("    Testing AND closure on octads...")
    closure_pass = 0
    closure_total = 0
    closure_hw_dist = defaultdict(int)
    sample_octads = random.sample(octads, min(sample_size, len(octads)))

    for i, oa in enumerate(sample_octads):
        for j, ob in enumerate(sample_octads):
            if j <= i:
                continue
            intersection = bitwise_and(oa, ob)
            hw = sum(intersection)
            closure_hw_dist[hw] += 1
            closure_total += 1
            if tuple(intersection) in cw_set:
                closure_pass += 1

    results["and_closure_octads"] = {
        "pass": closure_pass,
        "total": closure_total,
        "rate": Fraction(closure_pass, closure_total) if closure_total else Fraction(0),
        "hw_distribution": dict(closure_hw_dist),
    }

    # 2. Closure: AND(weight-12, weight-12)
    print("    Testing AND closure on weight-12 codewords...")
    w12_closure_pass = 0
    w12_closure_total = 0
    w12_closure_hw_dist = defaultdict(int)
    sample_w12 = random.sample(weight_12, min(200, len(weight_12)))

    for i, wa in enumerate(sample_w12):
        for j, wb in enumerate(sample_w12):
            if j <= i:
                continue
            intersection = bitwise_and(wa, wb)
            hw = sum(intersection)
            w12_closure_hw_dist[hw] += 1
            w12_closure_total += 1
            if tuple(intersection) in cw_set:
                w12_closure_pass += 1

    results["and_closure_w12"] = {
        "pass": w12_closure_pass,
        "total": w12_closure_total,
        "rate": Fraction(w12_closure_pass, w12_closure_total) if w12_closure_total else Fraction(0),
        "hw_distribution": dict(w12_closure_hw_dist),
    }

    # 3. Identity: AND(all_ones, v) = v?
    all_ones = [1] * 24
    identity_ok = all(bitwise_and(all_ones, cw) == cw for cw in codewords[:100])
    results["identity_all_ones"] = identity_ok

    # 4. Annihilator: AND(all_zeros, v) = 0?
    all_zeros = [0] * 24
    annihilator_ok = all(
        bitwise_and(all_zeros, cw) == [0] * 24
        for cw in codewords[:100]
    )
    results["annihilator_all_zeros"] = annihilator_ok

    # 5. Distribution: AND(a, XOR(b,c)) = XOR(AND(a,b), AND(a,c))?
    print("    Testing distributivity...")
    dist_ok = 0
    dist_total = 0
    sample_cw = random.sample(codewords, min(100, len(codewords)))
    for a in sample_cw[:30]:
        for b in sample_cw[:30]:
            for c in sample_cw[:30]:
                lhs = bitwise_and(a, bitwise_xor(b, c))
                rhs = bitwise_xor(bitwise_and(a, b), bitwise_and(a, c))
                dist_total += 1
                if lhs == rhs:
                    dist_ok += 1

    results["distributivity"] = {
        "pass": dist_ok,
        "total": dist_total,
        "rate": Fraction(dist_ok, dist_total) if dist_total else Fraction(0),
    }

    # 6. Hodge filtration preservation
    print("    Testing Hodge filtration preservation under AND...")
    g_engine = GolayCodeEngine()
    filt_preserve = 0
    filt_total = 0
    filt_delta_dist = defaultdict(int)

    for a in sample_octads[:100]:
        for b in sample_octads[:100]:
            intersection = bitwise_and(a, b)
            syn_w = sum(g_engine.syndrome(intersection))
            filt_total += 1
            filt_delta_dist[syn_w] += 1
            if syn_w == 0:
                filt_preserve += 1

    results["hodge_preservation"] = {
        "codeword_intersection": filt_preserve,
        "total": filt_total,
        "rate": Fraction(filt_preserve, filt_total) if filt_total else Fraction(0),
        "syndrome_weight_distribution": dict(filt_delta_dist),
    }

    return results


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 3: HODGE FILTRATION (SCP-03)
# ═════════════════════════════════════════════════════════════════════════════
"""
The key finding from Push 2b: NOISE=0 catches ~63K vectors vs 4096 codewords.
This is the discrete analog of the Hodge/rational-algebraic gap.

We define a Hodge filtration: for threshold k, a vector is "Hodge_k" iff
its syndrome weight ≤ k. This creates a spectrum:

  k=0: exactly the codewords (algebraic cycles)
  k=1: codewords + 1-error vectors (Hodge + infinitesimal transcendental)
  k=2: codewords + up to 2 errors
  ...
  k=12: everything (maximal Hodge condition)

The DHC gap is the difference between k=0 and whatever geometric condition
we can define. We test how graded NRCI and intersection product help
refine the filtration.

Key metric: for each k, report:
  - |Hodge_k|: number of vectors with syndrome weight ≤ k
  - |Hodge_k ∩ Codewords|: should be 4096 (all codewords)
  - Precision: |Codewords| / |Hodge_k|
  - The "gap": |Hodge_k| - |Codewords|
"""


def syndrome_weight(vec: List[int], engine: GolayCodeEngine) -> int:
    """Compute syndrome weight of a vector."""
    return sum(engine.syndrome(vec))


def hodge_filtration_study(codewords: List[List[int]],
                            engine: GolayCodeEngine,
                            sample_size: int = 10000) -> Dict[str, Any]:
    """
    Study the Hodge filtration by syndrome weight.

    For each threshold k from 0 to 12, count how many random vectors
    have syndrome weight ≤ k. This gives us the size of the "Hodge_k" set.
    """
    print("    Generating random vectors for filtration study...")
    random_vectors = []
    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]
        random_vectors.append(vec)

    # Compute syndrome weights for random vectors
    syn_weights = [syndrome_weight(v, engine) for v in random_vectors]

    # Also compute for codewords (should all be 0)
    cw_syn_weights = [syndrome_weight(cw, engine) for cw in codewords[:1000]]

    results = {
        "sample_size": sample_size,
        "random_syndrome_weight_distribution": {},
        "codeword_syndrome_weight_distribution": {},
        "filtration_levels": {},
    }

    # Syndrome weight distribution for random vectors
    sw_dist = defaultdict(int)
    for sw in syn_weights:
        sw_dist[sw] += 1
    results["random_syndrome_weight_distribution"] = dict(sorted(sw_dist.items()))

    # Syndrome weight distribution for codewords
    cw_sw_dist = defaultdict(int)
    for sw in cw_syn_weights:
        cw_sw_dist[sw] += 1
    results["codeword_syndrome_weight_distribution"] = dict(sorted(cw_sw_dist.items()))

    # For each filtration level k
    total_space = 2 ** 24  # 16,777,216
    for k in range(13):
        # Count random vectors with syndrome weight ≤ k
        count_in_sample = sum(1 for sw in syn_weights if sw <= k)
        # Estimate total in space
        fraction = Fraction(count_in_sample, sample_size)
        estimated_total = int(fraction * total_space)

        results["filtration_levels"][k] = {
            "count_in_sample": count_in_sample,
            "fraction_of_space": float(fraction),
            "estimated_total_in_space": estimated_total,
            "includes_all_codewords": True,  # all codewords have sw=0
            "gap": max(0, estimated_total - 4096),
            "precision": float(Fraction(4096, max(estimated_total, 1))),
        }

    return results


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 4: COMBINED FILTER — DHC GAP CASCADE
# ═════════════════════════════════════════════════════════════════════════════
"""
The main event: test combinations of filters to see how much each
reduces the DHC gap. The cascade is:

  F0: All 2^24 vectors
  F1: NOISE=0 (MOG-aligned GF(4) projection has no NOISE)
  F2: F1 + Golay weight ∈ {0, 8, 12, 16, 24}
  F3: F2 + graded NRCI signature matches a codeword signature
  F4: F3 + intersection product closure
  F5: F4 + syndrome weight = 0 (exact codeword)

Each filter is tested on a large random sample to estimate sizes.
"""


def combined_filter_study(codewords: List[List[int]],
                           engine: GolayCodeEngine,
                           sample_size: int = 50000) -> Dict[str, Any]:
    """
    Test combined filters on random vectors to estimate DHC gap reduction.
    """
    print(f"    Generating {sample_size} random vectors...")
    random_vectors = []
    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]
        random_vectors.append(vec)

    # Pre-compute codeword signatures for graded NRCI
    print("    Computing codeword graded NRCI signatures...")
    cw_signatures = set()
    for cw in codewords:
        sig = graded_nrci_signature(cw)
        cw_signatures.add(sig)

    # Pre-compute codeword AND-closure properties
    # A vector passes the intersection filter if AND(v, octad) has low syndrome
    # for some/all octads
    octads = [cw for cw in codewords if sum(cw) == 8]
    sample_octads = random.sample(octads, min(50, len(octads)))

    # Golay weight set
    valid_weights = {0, 8, 12, 16, 24}

    # Run cascade
    print("    Running filter cascade...")
    cascade = {
        "F0_all": sample_size,
        "F1_noise0": 0,
        "F2_weight": 0,
        "F3_graded_nrci": 0,
        "F4_intersection": 0,
        "F5_codeword": 0,
    }

    f1_vectors = []
    f2_vectors = []
    f3_vectors = []

    for i, vec in enumerate(random_vectors):
        if (i + 1) % 10000 == 0:
            print(f"      Progress: {i+1}/{sample_size}")

        # F1: NOISE=0
        hex_word = project_to_hexacode(vec)
        has_noise = "NOISE" in hex_word
        if has_noise:
            continue
        cascade["F1_noise0"] += 1
        f1_vectors.append(vec)

        # F2: Golay weight
        hw = sum(vec)
        if hw not in valid_weights:
            continue
        cascade["F2_weight"] += 1
        f2_vectors.append(vec)

        # F3: Graded NRCI signature matches a codeword
        sig = graded_nrci_signature(vec)
        if sig not in cw_signatures:
            continue
        cascade["F3_graded_nrci"] += 1
        f3_vectors.append(vec)

        # F4: Intersection product — AND with at least one octad is codeword-like
        # (This is a weaker condition than full closure)
        intersection_pass = False
        for octad in sample_octads[:10]:
            intersection = bitwise_and(vec, octad)
            syn_w = sum(engine.syndrome(intersection))
            if syn_w == 0:
                intersection_pass = True
                break
        if not intersection_pass:
            continue
        cascade["F4_intersection"] += 1

        # F5: Exact codeword
        if tuple(vec) in {tuple(cw) for cw in codewords}:
            cascade["F5_codeword"] += 1

    # Scale up estimates
    total_space = 2 ** 24
    scale = Fraction(total_space, sample_size)

    cascade_estimates = {}
    for key, count in cascade.items():
        cascade_estimates[key] = {
            "count_in_sample": count,
            "fraction_of_sample": float(Fraction(count, sample_size)),
            "estimated_total": int(count * scale),
            "gap_to_codewords": max(0, int(count * scale) - 4096),
        }

    return {
        "cascade": cascade_estimates,
        "sample_size": sample_size,
        "total_space": total_space,
        "f1_sample_vectors": len(f1_vectors),
        "f2_sample_vectors": len(f2_vectors),
        "f3_sample_vectors": len(f3_vectors),
    }


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 5: CODIFICATION — PHYSICAL DATA TREATMENT
# ═════════════════════════════════════════════════════════════════════════════
"""
Treat data as a literal physical "thing":
  - Every vector has mass (Hamming weight), charge (parity), spin (NRCI signature)
  - Every operation conserves or transforms these quantities
  - The Golay code is the "ground state" — minimum energy configuration
  - Random vectors are "excited states" — higher energy, less coherent

We compute a "physical state" for each vector:
  mass = HW
  charge = parity (even/odd)
  spin = graded NRCI matrix eigenvalues
  energy = syndrome weight (0 = ground state)
  coherence = scalar NRCI
"""


@dataclass
class PhysicalState:
    """Physical state of a 24-bit vector."""
    mass: int               # Hamming weight
    charge: int             # parity (0 or 1)
    energy: int             # syndrome weight
    coherence: Fraction     # scalar NRCI
    spin: Tuple[Fraction, ...]  # graded NRCI signature
    is_ground_state: bool   # codeword?
    layer_nrci: Dict[str, Fraction] = field(default_factory=dict)

    def to_dict(self) -> Dict:
        return {
            "mass": self.mass,
            "charge": self.charge,
            "energy": self.energy,
            "coherence": float(self.coherence),
            "spin": [float(s) for s in self.spin],
            "is_ground_state": self.is_ground_state,
            "layer_nrci": {k: float(v) for k, v in self.layer_nrci.items()},
        }


def compute_physical_state(vec: List[int],
                            engine: GolayCodeEngine,
                            leech: LeechLatticeEngine) -> PhysicalState:
    """Compute the full physical state of a 24-bit vector."""
    mass = sum(vec)
    charge = mass % 2
    energy = sum(engine.syndrome(vec))

    # Scalar NRCI via Leech engine
    try:
        coherence = leech.calculate_nrci(vec)
    except Exception:
        coherence = Fraction(0)

    # Graded NRCI signature
    spin = graded_nrci_signature(vec)

    # Layer NRCI (Reality, Information, Activation, Potential)
    try:
        health = leech.ontological_health(vec)
        layer_nrci = {}
        for layer_name, layer_data in health.items():
            if isinstance(layer_data, dict) and "nrci" in layer_data:
                layer_nrci[layer_name] = Fraction(layer_data["nrci"])
            elif isinstance(layer_data, (int, float, Fraction)):
                layer_nrci[layer_name] = Fraction(layer_data)
    except Exception:
        layer_nrci = {}

    is_ground = (energy == 0)

    return PhysicalState(
        mass=mass,
        charge=charge,
        energy=energy,
        coherence=coherence,
        spin=spin,
        is_ground_state=is_ground,
        layer_nrci=layer_nrci,
    )


def physical_state_study(codewords: List[List[int]],
                          engine: GolayCodeEngine,
                          leech: LeechLatticeEngine,
                          sample_size: int = 500) -> Dict[str, Any]:
    """
    Compare physical states of codewords vs random vectors.
    This tells us which physical quantities distinguish ground states.
    """
    print("    Computing physical states for codewords...")
    cw_states = []
    for cw in random.sample(codewords, min(sample_size, len(codewords))):
        cw_states.append(compute_physical_state(cw, engine, leech))

    print("    Computing physical states for random vectors...")
    random_states = []
    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]
        random_states.append(compute_physical_state(vec, engine, leech))

    # Statistics
    def stats(states: List[PhysicalState], field_name: str) -> Dict:
        values = [getattr(s, field_name) for s in states]
        if isinstance(values[0], Fraction):
            values = [float(v) for v in values]
        mean = sum(values) / len(values)
        variance = sum((v - mean) ** 2 for v in values) / len(values)
        return {
            "mean": mean,
            "stdev": math.sqrt(variance),
            "min": min(values),
            "max": max(values),
        }

    # Mass distribution
    cw_mass_dist = defaultdict(int)
    rand_mass_dist = defaultdict(int)
    for s in cw_states:
        cw_mass_dist[s.mass] += 1
    for s in random_states:
        rand_mass_dist[s.mass] += 1

    return {
        "codeword_states": {
            "mass": stats(cw_states, "mass"),
            "energy": stats(cw_states, "energy"),
            "coherence": stats(cw_states, "coherence"),
            "mass_distribution": dict(sorted(cw_mass_dist.items())),
        },
        "random_states": {
            "mass": stats(random_states, "mass"),
            "energy": stats(random_states, "energy"),
            "coherence": stats(random_states, "coherence"),
            "mass_distribution": dict(sorted(rand_mass_dist.items())),
        },
        "sample_size": sample_size,
    }


# ═════════════════════════════════════════════════════════════════════════════
# MODULE 6: NULL MODEL — STATISTICAL SIGNIFICANCE
# ═════════════════════════════════════════════════════════════════════════════
"""
Null model: if we randomly generated "Hodge-like" vectors, how often
would we hit a codeword by chance?

This tests whether our filters are actually doing geometric work
vs just restricting the search space by brute force.
"""


def null_model_study(codewords: List[List[int]],
                      engine: GolayCodeEngine,
                      trials: int = 50000) -> Dict[str, Any]:
    """
    Null model: generate random vectors that pass each filter independently.
    Measure what fraction are codewords.
    """
    cw_set = {tuple(cw) for cw in codewords}
    valid_weights = {0, 8, 12, 16, 24}

    results = {}

    # Filter 1: Random vectors with Golay weight ∈ {0,8,12,16,24}
    print("    Null model: Golay weight filter...")
    wt_hits = 0
    wt_total = 0
    for _ in range(trials):
        vec = [random.randint(0, 1) for _ in range(24)]
        if sum(vec) in valid_weights:
            wt_total += 1
            if tuple(vec) in cw_set:
                wt_hits += 1

    results["golay_weight_filter"] = {
        "trials": trials,
        "passing": wt_total,
        "codewords": wt_hits,
        "precision": float(Fraction(wt_hits, max(wt_total, 1))),
    }

    # Filter 2: Random vectors with even parity
    print("    Null model: even parity filter...")
    par_hits = 0
    par_total = 0
    for _ in range(trials):
        vec = [random.randint(0, 1) for _ in range(24)]
        if sum(vec) % 2 == 0:
            par_total += 1
            if tuple(vec) in cw_set:
                par_hits += 1

    results["even_parity_filter"] = {
        "trials": trials,
        "passing": par_total,
        "codewords": par_hits,
        "precision": float(Fraction(par_hits, max(par_total, 1))),
    }

    # Filter 3: Random vectors with syndrome weight ≤ 2
    print("    Null model: syndrome weight ≤ 2 filter...")
    syn_hits = 0
    syn_total = 0
    for _ in range(trials):
        vec = [random.randint(0, 1) for _ in range(24)]
        sw = sum(engine.syndrome(vec))
        if sw <= 2:
            syn_total += 1
            if tuple(vec) in cw_set:
                syn_hits += 1

    results["syndrome_le_2_filter"] = {
        "trials": trials,
        "passing": syn_total,
        "codewords": syn_hits,
        "precision": float(Fraction(syn_hits, max(syn_total, 1))),
    }

    return results


# ═════════════════════════════════════════════════════════════════════════════
# MAIN EXECUTION
# ═════════════════════════════════════════════════════════════════════════════

def main():
    """Run all Push 5 experiments."""
    results = {}
    g_engine = GolayCodeEngine()

    # ── Phase 1: Graded NRCI ─────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 1: GRADED NRCI (SCP-07)")
    print("=" * 72)

    print("\n  Computing graded NRCI for sample codewords...")
    sample_cw = random.sample(ALL_CODEWORDS, min(200, len(ALL_CODEWORDS)))
    cw_signatures = set()
    cw_matrices = []
    for cw in sample_cw:
        matrix = graded_nrci_matrix(cw)
        summary = graded_nrci_summary(matrix)
        sig = graded_nrci_signature(cw)
        cw_signatures.add(sig)
        cw_matrices.append({"matrix": matrix, "summary": summary, "hw": sum(cw)})

    print(f"  Distinct codeword signatures: {len(cw_signatures)}")
    print(f"  Sample signature: {[float(s) for s in list(cw_signatures)[0]]}")

    # Check: do all codewords share the same signature?
    all_sigs = set()
    for cw in ALL_CODEWORDS:
        all_sigs.add(graded_nrci_signature(cw))
    print(f"  Total distinct signatures across all codewords: {len(all_sigs)}")

    # Compare with random vectors
    print("\n  Computing graded NRCI for random vectors...")
    random_sigs = set()
    random_match_cw = 0
    for _ in range(10000):
        vec = [random.randint(0, 1) for _ in range(24)]
        sig = graded_nrci_signature(vec)
        random_sigs.add(sig)
        if sig in cw_signatures:
            random_match_cw += 1

    print(f"  Distinct random signatures: {len(random_sigs)}")
    print(f"  Random vectors matching a codeword signature: {random_match_cw}/10000")

    results["graded_nrci"] = {
        "codeword_signatures": len(all_sigs),
        "random_signatures": len(random_sigs),
        "random_matching_codeword_sig": random_match_cw,
        "random_matching_rate": float(Fraction(random_match_cw, 10000)),
        "sample_codeword_matrices": [
            {
                "hw": m["hw"],
                "off_diag_mean": float(m["summary"]["off_diag_mean"]),
                "off_diag_min": float(m["summary"]["off_diag_min"]),
            }
            for m in cw_matrices[:5]
        ],
    }

    # ── Phase 2: Intersection Product ────────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 2: INTERSECTION PRODUCT (SCP-04)")
    print("=" * 72)

    results["intersection_product"] = intersection_product_study(ALL_CODEWORDS)

    # ── Phase 3: Hodge Filtration ────────────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 3: HODGE FILTRATION (SCP-03)")
    print("=" * 72)

    results["hodge_filtration"] = hodge_filtration_study(ALL_CODEWORDS, g_engine)

    # ── Phase 4: Combined Filter Cascade ─────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 4: COMBINED FILTER CASCADE")
    print("=" * 72)

    results["combined_filter"] = combined_filter_study(ALL_CODEWORDS, g_engine)

    # ── Phase 5: Physical State Study ────────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 5: PHYSICAL STATE STUDY")
    print("=" * 72)

    results["physical_state"] = physical_state_study(ALL_CODEWORDS, g_engine, l)

    # ── Phase 6: Null Model ──────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 6: NULL MODEL")
    print("=" * 72)

    results["null_model"] = null_model_study(ALL_CODEWORDS, g_engine)

    # ── Save results ─────────────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("SAVING RESULTS")
    print("=" * 72)

    # Convert Fractions to floats for JSON
    def convert_for_json(obj):
        if isinstance(obj, Fraction):
            return float(obj)
        if isinstance(obj, dict):
            return {str(k): convert_for_json(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)):
            return [convert_for_json(item) for item in obj]
        return obj

    results_json = convert_for_json(results)

    with open("push5_results.json", "w") as f:
        json.dump(results_json, f, indent=2, default=str)
    print("  Results saved to push5_results.json")

    # ── Print summary ────────────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("PUSH 5 SUMMARY")
    print("=" * 72)

    print("\n  [Graded NRCI]")
    gr = results["graded_nrci"]
    print(f"    Codeword signatures: {gr['codeword_signatures']}")
    print(f"    Random matching rate: {gr['random_matching_rate']:.4f}")

    print("\n  [Intersection Product]")
    ip = results["intersection_product"]
    if "and_closure_octads" in ip:
        rate = ip["and_closure_octads"]["rate"]
        print(f"    AND(octad, octad) closure: {ip['and_closure_octads']['pass']}/{ip['and_closure_octads']['total']} = {float(rate):.4f}")
    if "distributivity" in ip:
        dr = ip["distributivity"]["rate"]
        print(f"    Distributivity: {ip['distributivity']['pass']}/{ip['distributivity']['total']} = {float(dr):.4f}")

    print("\n  [Hodge Filtration]")
    hf = results["hodge_filtration"]
    for k in [0, 1, 2, 4, 8, 12]:
        if k in hf["filtration_levels"]:
            fl = hf["filtration_levels"][k]
            print(f"    k={k:2d}: estimated {fl['estimated_total_in_space']:>12,} vectors, precision={fl['precision']:.6f}")

    print("\n  [Combined Filter Cascade]")
    cf = results["combined_filter"]["cascade"]
    for stage, data in cf.items():
        print(f"    {stage:20s}: {data['count_in_sample']:>6} in sample, est. {data['estimated_total']:>12,} total, gap={data['gap_to_codewords']:>12,}")

    print("\n  [Null Model]")
    nm = results["null_model"]
    for filter_name, data in nm.items():
        print(f"    {filter_name:30s}: {data['codewords']}/{data['passing']} = {data['precision']:.6f}")

    print("\n" + "=" * 72)
    print("PUSH 5 COMPLETE")
    print("=" * 72)

    return results


if __name__ == "__main__":
    main()
