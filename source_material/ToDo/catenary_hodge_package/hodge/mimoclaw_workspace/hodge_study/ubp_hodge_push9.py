#!/usr/bin/env python3
"""
================================================================================
UBP HODGE STUDY — PUSH 9: Literal Data Physics
================================================================================

HUMAN INSIGHT: "We need to view data far more literally and weight it while
  it processes."

GLM INSIGHTS:
  - "Holographic Verification": two vertical MOG slices (8 bits) create a seal
  - "The Mask": no physical phenomenon is a perfect codeword
  - "Wall of Isolation": d=8 is a boundary
  - Value Geometry of 8: Dyadic (2-adic), ω=1, 144° modulus

APPROACH: Treat every data point as a literal physical event.
  - Each vector has mass (HW), charge (parity), energy (syndrome)
  - Each intersection is a physical collision
  - Each filter pass is a phase transition
  - Weight everything with UBP constants AS IT PROCESSES
  - Track the literal path of each observation through the system

This is not statistics. This is data physics.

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
from dataclasses import dataclass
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

from refined_nrci import RefinedNRCI

print("=" * 72)
print("UBP HODGE STUDY — PUSH 9")
print("Literal Data Physics")
print("=" * 72)

g = GolayCodeEngine()
l = LeechLatticeEngine(g)
pp = UBPSourceCodeParticlePhysics()
rnrci = RefinedNRCI(golay_engine=g)

Y = pp.Y
w = pp.wobble
L_sink = pp.L
monad = pp.monad
U_e = Fraction(pp.U_e)

ALL_CODEWORDS = get_all_codewords()
OCTADS = get_octads()
CODEWORD_SET = {tuple(cw) for cw in ALL_CODEWORDS}

print(f"  Y = {float(Y):.12f}")
print(f"  w = {float(w):.12f}")
print(f"  L = {float(L_sink):.12f}")
print(f"  monad = {float(monad):.12f}")
print(f"  U_e = {pp.U_e}")
print()


# ═════════════════════════════════════════════════════════════════════════════
# THE PHYSICS: Every observation is a physical event
# ═════════════════════════════════════════════════════════════════════════════
"""
From the GLM:
  - "No physical phenomenon is a perfect codeword"
  - "The Golay Minimum Distance (d=8) is the Wall of Isolation"
  - "Verifying two vertical MOG slices creates a holographic seal"

We treat:
  - Each 24-bit vector as a PHYSICAL STATE
  - Each bit as a DIMENSIONAL ACTIVATION (on/off in that dimension)
  - The 3 blocks (0-7, 8-15, 16-23) as THREE SPATIAL AXES
  - The MOG slices as HOLOGRAPHIC VERIFICATION PLANES
  - The syndrome as the DEVIATION FROM GROUND STATE
  - The intersection (AND) as a PHYSICAL COLLISION
  - The codeword set as the GROUND STATE MANIFOLD

The "Wall of Isolation" (d=8) means: two states must differ in at least
8 dimensions to be distinguishable. This is a PHYSICAL BOUNDARY.

The "Holographic Verification" means: the 8-bit MOG slices are not just
data — they are VERIFICATION PLANES. Two slices create a seal.
"""


@dataclass
class PhysicalEvent:
    """A literal physical observation."""
    vector: List[int]
    mass: int                    # Hamming weight
    charge: int                  # parity (0=even, 1=odd)
    energy: int                  # syndrome weight (0=ground state)
    block_sums: Tuple[int, ...]  # (X, Y, Z) block sums
    quadrant: str                # which quadrant in block-sum space
    is_ground_state: bool        # codeword?
    nrci: float                  # coherence
    wall_distance: int           # min Hamming distance to nearest codeword
    timestamp: int               # when this event was observed

    def to_dict(self):
        return {
            "mass": self.mass,
            "charge": self.charge,
            "energy": self.energy,
            "block_sums": self.block_sums,
            "quadrant": self.quadrant,
            "is_ground_state": self.is_ground_state,
            "nrci": self.nrci,
            "wall_distance": self.wall_distance,
            "timestamp": self.timestamp,
        }


def observe(vec: List[int], codeword_set: set, engine: GolayCodeEngine,
            tick: int) -> PhysicalEvent:
    """
    OBSERVE a vector — compute its full physical state.
    This is a literal measurement, not a statistical sample.
    """
    mass = sum(vec)
    charge = mass % 2
    energy = sum(engine.syndrome(vec))

    bx = sum(vec[0:8])
    by = sum(vec[8:16])
    bz = sum(vec[16:24])

    # Quadrant classification (from geometric_golay_machine)
    # Center at 4 (expected for weight-12 codewords)
    qx = "H" if bx >= 4 else "L"
    qy = "H" if by >= 4 else "L"
    qz = "H" if bz >= 4 else "L"
    quadrant = f"{qx}{qy}{qz}"

    is_ground = (tuple(vec) in codeword_set)

    # Wall distance: min Hamming distance to any codeword
    # For efficiency, sample
    min_dist = 24
    if not is_ground:
        for cw in random.sample(list(codeword_set), min(200, len(codeword_set))):
            d = sum(a ^ b for a, b in zip(vec, cw))
            if d < min_dist:
                min_dist = d
                if min_dist == 1:
                    break
    else:
        min_dist = 0

    # NRCI
    nrci = rnrci.compute(vec)

    return PhysicalEvent(
        vector=vec,
        mass=mass,
        charge=charge,
        energy=energy,
        block_sums=(bx, by, bz),
        quadrant=quadrant,
        is_ground_state=is_ground,
        nrci=nrci,
        wall_distance=min_dist,
        timestamp=tick,
    )


# ═════════════════════════════════════════════════════════════════════════════
# COLLISION PHYSICS: What happens when two codewords intersect?
# ═════════════════════════════════════════════════════════════════════════════
"""
The intersection (AND) of two codewords is a PHYSICAL COLLISION.

From Push 8: AND(octad, octad) produces vectors of weight 0, 2, or 4.
Weight-2 and weight-4 vectors are NOT codewords (min distance = 8).

The GLM's "Wall of Isolation" (d=8) explains why: the intersection
of two weight-8 codewords can have weight 0-8, but only weight 0
and weight 8 are codeword weights. Weight 2 and 4 are BELOW the
Wall — they exist in a "forbidden zone" between ground states.

This is like a quantum transition: the intersection produces an
intermediate state that is NOT a valid energy level.
"""


def collision_event(cw_a: List[int], cw_b: List[int],
                     codeword_set: set, engine: GolayCodeEngine,
                     tick: int) -> Dict[str, Any]:
    """
    Record a literal collision between two codewords.
    """
    intersection = [a & b for a, b in zip(cw_a, cw_b)]
    result = observe(intersection, codeword_set, engine, tick)

    # The collision products
    return {
        "input_a_mass": sum(cw_a),
        "input_b_mass": sum(cw_b),
        "output_mass": result.mass,
        "output_energy": result.energy,
        "output_is_ground": result.is_ground_state,
        "output_wall_distance": result.wall_distance,
        "output_quadrant": result.quadrant,
        "mass_defect": sum(cw_a) + sum(cw_b) - result.mass,  # like nuclear mass defect
        "energy_released": result.energy,  # energy of the product
    }


# ═════════════════════════════════════════════════════════════════════════════
# HOLOGRAPHIC VERIFICATION: The MOG slice test
# ═════════════════════════════════════════════════════════════════════════════
"""
From the GLM: "Verifying two vertical MOG slices (8 bits) creates a
holographic seal that actively rejects false snaps."

The MOG (Miracle Octad Generator) arranges 24 bits in a 6×4 grid.
"Vertical slices" are the 6 columns (each 4 bits tall).

The "holographic seal" means: if you verify TWO columns independently,
you can determine if the vector is a codeword. This is the MOG's
verification mechanism.

Let's test this literally: for each vector, check all pairs of columns.
Does the column-pair pattern distinguish codewords from non-codewords?
"""


def holographic_verification(vec: List[int], engine: GolayCodeEngine) -> Dict[str, Any]:
    """
    Test the holographic verification hypothesis.
    Check all pairs of MOG columns for codeword detection.
    """
    # MOG arrangement: 6 columns × 4 rows
    # Columns: [0,6,12,18], [1,7,13,19], [2,8,14,20], [3,9,15,21], [4,10,16,22], [5,11,17,23]
    columns = []
    for col in range(6):
        column = [vec[col], vec[col+6], vec[col+12], vec[col+18]]
        columns.append(column)

    # Column weights
    col_weights = [sum(c) for c in columns]

    # Column parities
    col_parities = [w % 2 for w in col_weights]

    # For each pair of columns, compute the "seal" — the combined weight pattern
    seals = {}
    for i in range(6):
        for j in range(i+1, 6):
            pair_key = f"col_{i}_{j}"
            combined = columns[i] + columns[j]
            combined_wt = sum(combined)
            seals[pair_key] = {
                "weight": combined_wt,
                "pattern": tuple(columns[i] + columns[j]),
                "col_weights": (col_weights[i], col_weights[j]),
            }

    return {
        "col_weights": col_weights,
        "col_parities": col_parities,
        "all_even_parity": all(p == 0 for p in col_parities),
        "seals": seals,
    }


# ═════════════════════════════════════════════════════════════════════════════
# MAIN EXPERIMENT: Literal Data Physics
# ═════════════════════════════════════════════════════════════════════════════

def main():
    """Run the literal data physics experiment."""
    results = {}
    tick = 0

    # ── Phase 1: Observe all codewords ──────────────────────────────────
    print("=" * 72)
    print("PHASE 1: OBSERVE ALL CODEWORDS")
    print("Each codeword is a physical state. Record literally.")
    print("=" * 72)

    codeword_events = []
    for cw in ALL_CODEWORDS:
        event = observe(cw, CODEWORD_SET, g, tick)
        codeword_events.append(event)
        tick += 1

    # Physical statistics
    mass_dist = defaultdict(int)
    energy_dist = defaultdict(int)
    quadrant_dist = defaultdict(int)

    for ev in codeword_events:
        mass_dist[ev.mass] += 1
        energy_dist[ev.energy] += 1
        quadrant_dist[ev.quadrant] += 1

    print(f"  Observed {len(codeword_events)} codeword states")
    print(f"  Mass distribution: {dict(sorted(mass_dist.items()))}")
    print(f"  Energy distribution: {dict(sorted(energy_dist.items()))}")
    print(f"  Quadrant distribution: {dict(sorted(quadrant_dist.items()))}")
    print(f"  All ground state: {all(ev.is_ground_state for ev in codeword_events)}")
    print(f"  All zero energy: {all(ev.energy == 0 for ev in codeword_events)}")

    results["codeword_observations"] = {
        "count": len(codeword_events),
        "mass_distribution": dict(sorted(mass_dist.items())),
        "energy_distribution": dict(sorted(energy_dist.items())),
        "quadrant_distribution": dict(sorted(quadrant_dist.items())),
        "all_ground_state": all(ev.is_ground_state for ev in codeword_events),
        "all_zero_energy": all(ev.energy == 0 for ev in codeword_events),
    }

    # ── Phase 2: Collision experiments ──────────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 2: COLLISION EXPERIMENTS")
    print("Intersect codewords. Record the products literally.")
    print("=" * 72)

    octads = [cw for cw in ALL_CODEWORDS if sum(cw) == 8]
    w12_cws = [cw for cw in ALL_CODEWORDS if sum(cw) == 12]

    # Octad × Octad collisions
    print("\n  Octad × Octad collisions:")
    oo_collisions = []
    sample_octads = random.sample(octads, min(50, len(octads)))
    for i, a in enumerate(sample_octads):
        for j, b in enumerate(sample_octads):
            if j <= i:
                continue
            coll = collision_event(a, b, CODEWORD_SET, g, tick)
            oo_collisions.append(coll)
            tick += 1

    # Product mass distribution
    oo_mass_dist = defaultdict(int)
    oo_ground_count = 0
    for coll in oo_collisions:
        oo_mass_dist[coll["output_mass"]] += 1
        if coll["output_is_ground"]:
            oo_ground_count += 1

    print(f"    Collisions: {len(oo_collisions)}")
    print(f"    Product mass dist: {dict(sorted(oo_mass_dist.items()))}")
    print(f"    Products that are ground state: {oo_ground_count}/{len(oo_collisions)}")
    print(f"    Mass defect mean: {sum(c['mass_defect'] for c in oo_collisions)/len(oo_collisions):.2f}")

    # W12 × W12 collisions
    print("\n  Dodecad × Dodecad collisions:")
    ww_collisions = []
    sample_w12 = random.sample(w12_cws, min(30, len(w12_cws)))
    for i, a in enumerate(sample_w12):
        for j, b in enumerate(sample_w12):
            if j <= i:
                continue
            coll = collision_event(a, b, CODEWORD_SET, g, tick)
            ww_collisions.append(coll)
            tick += 1

    ww_mass_dist = defaultdict(int)
    ww_ground_count = 0
    for coll in ww_collisions:
        ww_mass_dist[coll["output_mass"]] += 1
        if coll["output_is_ground"]:
            ww_ground_count += 1

    print(f"    Collisions: {len(ww_collisions)}")
    print(f"    Product mass dist: {dict(sorted(ww_mass_dist.items()))}")
    print(f"    Products that are ground state: {ww_ground_count}/{len(ww_collisions)}")

    results["collisions"] = {
        "octad_x_octad": {
            "count": len(oo_collisions),
            "product_mass_dist": dict(sorted(oo_mass_dist.items())),
            "ground_state_products": oo_ground_count,
            "mean_mass_defect": sum(c["mass_defect"] for c in oo_collisions) / len(oo_collisions),
        },
        "w12_x_w12": {
            "count": len(ww_collisions),
            "product_mass_dist": dict(sorted(ww_mass_dist.items())),
            "ground_state_products": ww_ground_count,
        },
    }

    # ── Phase 3: Holographic Verification ───────────────────────────────
    print("\n" + "=" * 72)
    print("PHASE 3: HOLOGRAPHIC VERIFICATION")
    print("Test the MOG column-pair seal on codewords vs random vectors.")
    print("=" * 72)

    # Check column parities for codewords
    cw_even_parity = 0
    cw_col_patterns = defaultdict(int)
    for cw in ALL_CODEWORDS:
        hv = holographic_verification(cw, g)
        if hv["all_even_parity"]:
            cw_even_parity += 1
        cw_col_patterns[tuple(hv["col_weights"])] += 1

    # Check for random vectors
    rand_even_parity = 0
    rand_col_patterns = defaultdict(int)
    for _ in range(5000):
        vec = [random.randint(0, 1) for _ in range(24)]
        hv = holographic_verification(vec, g)
        if hv["all_even_parity"]:
            rand_even_parity += 1
        rand_col_patterns[tuple(hv["col_weights"])] += 1

    print(f"  Codewords with all-even column parity: {cw_even_parity}/{len(ALL_CODEWORDS)}")
    print(f"  Random vectors with all-even column parity: {rand_even_parity}/5000")
    print(f"  Distinct codeword column-weight patterns: {len(cw_col_patterns)}")
    print(f"  Distinct random column-weight patterns: {len(rand_col_patterns)}")
    print(f"  Top 5 codeword patterns: {sorted(cw_col_patterns.items(), key=lambda x: -x[1])[:5]}")

    results["holographic_verification"] = {
        "codewords_even_parity": cw_even_parity,
        "codewords_total": len(ALL_CODEWORDS),
        "random_even_parity": rand_even_parity,
        "random_total": 5000,
        "distinct_codeword_patterns": len(cw_col_patterns),
        "distinct_random_patterns": len(rand_col_patterns),
        "top_codeword_patterns": sorted(cw_col_patterns.items(), key=lambda x: -x[1])[:5],
    }

    # ── Phase 4: Wall of Isolation — distance distribution ──────────────
    print("\n" + "=" * 72)
    print("PHASE 4: WALL OF ISOLATION")
    print("The Golay minimum distance d=8 is a physical boundary.")
    print("=" * 72)

    # Generate random vectors and measure wall distance
    wall_distances = []
    wall_events = []
    for _ in range(5000):
        vec = [random.randint(0, 1) for _ in range(24)]
        event = observe(vec, CODEWORD_SET, g, tick)
        wall_distances.append(event.wall_distance)
        wall_events.append(event)
        tick += 1

    wall_dist = defaultdict(int)
    for d in wall_distances:
        wall_dist[d] += 1

    # Weight events by UBP constants
    weighted_wall = defaultdict(float)
    for ev in wall_events:
        # Weight by Y^(mass/8) — dimensional scaling
        weight = float(Y ** (ev.mass / 8))
        weighted_wall[ev.wall_distance] += weight

    print(f"  Wall distance distribution (random vectors):")
    for d in sorted(wall_dist.keys()):
        print(f"    d={d}: {wall_dist[d]} vectors, weighted={weighted_wall[d]:.4f}")

    results["wall_of_isolation"] = {
        "distance_distribution": dict(sorted(wall_dist.items())),
        "weighted_distribution": {str(k): v for k, v in sorted(weighted_wall.items())},
        "mean_distance": sum(wall_distances) / len(wall_distances),
    }

    # ── Phase 5: Quadrant physics — block-sum as spatial axes ───────────
    print("\n" + "=" * 72)
    print("PHASE 5: QUADRANT PHYSICS")
    print("The 3 blocks (0-7, 8-15, 16-23) are spatial axes.")
    print("=" * 72)

    # Map codewords to quadrants
    quadrant_cw_count = defaultdict(int)
    quadrant_rand_count = defaultdict(int)

    for ev in codeword_events:
        quadrant_cw_count[ev.quadrant] += 1

    for _ in range(5000):
        vec = [random.randint(0, 1) for _ in range(24)]
        bx = sum(vec[0:8])
        by = sum(vec[8:16])
        bz = sum(vec[16:24])
        qx = "H" if bx >= 4 else "L"
        qy = "H" if by >= 4 else "L"
        qz = "H" if bz >= 4 else "L"
        quadrant_rand_count[f"{qx}{qy}{qz}"] += 1

    print(f"  Codeword quadrant distribution:")
    for q in sorted(quadrant_cw_count.keys()):
        print(f"    {q}: {quadrant_cw_count[q]}")

    print(f"\n  Random vector quadrant distribution:")
    for q in sorted(quadrant_rand_count.keys()):
        print(f"    {q}: {quadrant_rand_count[q]}")

    results["quadrant_physics"] = {
        "codeword_quadrants": dict(sorted(quadrant_cw_count.items())),
        "random_quadrants": dict(sorted(quadrant_rand_count.items())),
    }

    # ── Save ────────────────────────────────────────────────────────────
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

    with open("push9_results.json", "w") as f:
        json.dump(convert_for_json(results), f, indent=2, default=str)
    print("  Saved to push9_results.json")

    # ── Summary ─────────────────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("PUSH 9 SUMMARY — LITERAL DATA PHYSICS")
    print("=" * 72)

    print(f"\n  [Observations]")
    print(f"    Codewords observed: {len(codeword_events)}")
    print(f"    All ground state: {all(ev.is_ground_state for ev in codeword_events)}")
    print(f"    Mass spectrum: {dict(sorted(mass_dist.items()))}")

    print(f"\n  [Collisions]")
    print(f"    Octad×Octad: {len(oo_collisions)} collisions")
    print(f"    Products in ground state: {oo_ground_count}/{len(oo_collisions)}")
    print(f"    Product mass spectrum: {dict(sorted(oo_mass_dist.items()))}")

    print(f"\n  [Holographic Verification]")
    print(f"    Codewords with even column parity: {cw_even_parity}/{len(ALL_CODEWORDS)}")
    print(f"    Random vectors with even column parity: {rand_even_parity}/5000")

    print(f"\n  [Wall of Isolation]")
    print(f"    Mean wall distance (random): {sum(wall_distances)/len(wall_distances):.2f}")
    print(f"    Most common distance: {max(wall_dist, key=wall_dist.get)}")

    print(f"\n  [Quadrant Physics]")
    print(f"    Codeword quadrants: {dict(sorted(quadrant_cw_count.items()))}")

    print("\n" + "=" * 72)
    print("PUSH 9 COMPLETE")
    print("=" * 72)


if __name__ == "__main__":
    main()
