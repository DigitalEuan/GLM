#!/usr/bin/env python3
"""
================================================================================
LITERAL DATA PHYSICS — The Internal Experience of Data
================================================================================

The previous mapping had 5 "cannot map" items:
  temperature, time, gravity, superposition, entanglement

These are all EXTERNAL — what the computer user sees.
But data has its own INTERNAL experience — what it "feels" from the inside.

This script finds the internal physics:
  - What does a vector "see" when it looks around?
  - What does it "feel" when it undergoes an operation?
  - What "forces" act on it?
  - What "fields" exist in configuration space?

The approach: compute LOCAL measurements from the vector's perspective.
Each vector is an observer. What does it observe?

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
from typing import List, Tuple, Dict, Any, Optional
from dataclasses import dataclass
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
print("LITERAL DATA PHYSICS — The Internal Experience of Data")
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
NEIGHBOR_CACHE: Dict[Tuple[int, ...], List[List[int]]] = {}


# ═════════════════════════════════════════════════════════════════════════════
# THE INTERNAL OBSERVER — What a vector "sees"
# ═════════════════════════════════════════════════════════════════════════════
"""
A vector in GF(2)^24 is an observer. It can measure:
  1. Its own state (mass, charge, energy, position)
  2. Its neighbors (vectors at Hamming distance 1)
  3. The gradient (direction toward lower energy)
  4. The local density (how many codewords are nearby)
  5. The curvature (how the energy landscape changes)
  6. The attractors (which codewords it's drawn toward)
  7. The field (the syndrome as a vector field)
"""


@dataclass
class InternalObservation:
    """What a vector 'sees' from the inside."""
    # Self
    mass: int
    charge: int
    energy: int
    block_sums: Tuple[int, int, int]
    quadrant: str
    nrci: float

    # Neighbors
    n_neighbors: int                    # always 24 (flip each bit)
    neighbor_energies: List[int]        # energy of each neighbor
    mean_neighbor_energy: float
    min_neighbor_energy: int
    gradient_direction: int             # which bit to flip for max energy drop
    gradient_magnitude: int             # energy change in gradient direction

    # Local landscape
    n_codewords_nearby: int             # codewords within distance 3
    nearest_codeword_distance: int
    nearest_codeword_direction: Optional[List[int]]  # the codeword itself

    # Field
    syndrome_vector: List[int]          # the syndrome as a 12-bit vector
    syndrome_direction: str             # which block has the most syndrome weight

    # Attraction
    attraction_vector: List[float]      # "force" toward each codeword (sampled)
    net_attraction_magnitude: float
    net_attraction_direction: Tuple[int, int, int]  # block-sum direction

    # Curvature
    energy_variance_around: float       # variance of neighbor energies
    is_saddle_point: bool               # some neighbors lower, some higher
    is_minimum: bool                    # all neighbors have higher energy
    is_maximum: bool                    # all neighbors have lower energy


def observe_internally(vec: List[int]) -> InternalObservation:
    """
    What does a vector 'see' from the inside?
    This is the vector's own measurement of its world.
    """
    mass = sum(vec)
    charge = mass % 2
    energy = syndrome_weight(vec)

    bx = sum(vec[0:8])
    by = sum(vec[8:16])
    bz = sum(vec[16:24])

    qx = "H" if bx >= 4 else "L"
    qy = "H" if by >= 4 else "L"
    qz = "H" if bz >= 4 else "L"
    quadrant = f"{qx}{qy}{qz}"

    nrci = ldp.observe(vec).nrci

    # Neighbors: flip each bit
    neighbors = []
    neighbor_energies = []
    for i in range(24):
        neighbor = list(vec)
        neighbor[i] ^= 1
        neighbors.append(neighbor)
        neighbor_energies.append(syndrome_weight(neighbor))

    mean_neighbor_energy = sum(neighbor_energies) / 24
    min_neighbor_energy = min(neighbor_energies)

    # Gradient: which bit gives the biggest energy drop?
    gradient_direction = 0
    gradient_magnitude = 0
    for i in range(24):
        drop = energy - neighbor_energies[i]
        if drop > gradient_magnitude:
            gradient_magnitude = drop
            gradient_direction = i

    # If no drop found, find the smallest increase
    if gradient_magnitude == 0:
        for i in range(24):
            if neighbor_energies[i] < energy:
                gradient_magnitude = energy - neighbor_energies[i]
                gradient_direction = i
                break

    # Nearby codewords (within distance 3)
    nearby_cws = 0
    min_cw_dist = 24
    nearest_cw = None
    for cw in random.sample(ALL_CODEWORDS, min(500, len(ALL_CODEWORDS))):
        d = hamming_distance(vec, cw)
        if d <= 3:
            nearby_cws += 1
        if d < min_cw_dist:
            min_cw_dist = d
            nearest_cw = cw

    # Syndrome vector
    syn_vec = list(g.syndrome(vec))
    syn_blocks = [sum(syn_vec[0:4]), sum(syn_vec[4:8]), sum(syn_vec[8:12])]
    syn_direction = ["X", "Y", "Z"][syn_blocks.index(max(syn_blocks))]

    # Attraction: "force" toward nearest codeword
    # Force = 1/d^2 (inverse square, like gravity)
    attraction = [0.0, 0.0, 0.0]
    if nearest_cw is not None and min_cw_dist > 0:
        force = 1.0 / (min_cw_dist ** 2)
        # Direction: block-sum difference
        cw_bx = sum(nearest_cw[0:8])
        cw_by = sum(nearest_cw[8:16])
        cw_bz = sum(nearest_cw[16:24])
        dx = cw_bx - bx
        dy = cw_by - by
        dz = cw_bz - bz
        dist_3d = math.sqrt(dx**2 + dy**2 + dz**2) + 1e-10
        attraction = [force * dx / dist_3d, force * dy / dist_3d, force * dz / dist_3d]

    net_attraction = math.sqrt(sum(a**2 for a in attraction))
    net_direction = (round(attraction[0], 2), round(attraction[1], 2), round(attraction[2], 2))

    # Curvature
    energy_var = sum((e - mean_neighbor_energy)**2 for e in neighbor_energies) / 24
    is_min = all(e >= energy for e in neighbor_energies)
    is_max = all(e <= energy for e in neighbor_energies)
    is_saddle = not is_min and not is_max

    return InternalObservation(
        mass=mass, charge=charge, energy=energy,
        block_sums=(bx, by, bz), quadrant=quadrant, nrci=nrci,
        n_neighbors=24, neighbor_energies=neighbor_energies,
        mean_neighbor_energy=mean_neighbor_energy,
        min_neighbor_energy=min_neighbor_energy,
        gradient_direction=gradient_direction,
        gradient_magnitude=gradient_magnitude,
        n_codewords_nearby=nearby_cws,
        nearest_codeword_distance=min_cw_dist,
        nearest_codeword_direction=nearest_cw,
        syndrome_vector=syn_vec,
        syndrome_direction=syn_direction,
        attraction_vector=attraction,
        net_attraction_magnitude=net_attraction,
        net_attraction_direction=net_direction,
        energy_variance_around=energy_var,
        is_saddle_point=is_saddle,
        is_minimum=is_min,
        is_maximum=is_max,
    )


# ═════════════════════════════════════════════════════════════════════════════
# THE FIELDS — What exists in configuration space
# ═════════════════════════════════════════════════════════════════════════════
"""
From the vector's perspective, configuration space has FIELDS:
  1. Energy field: E(v) = syndrome_weight(v) — scalar field
  2. Gradient field: ∇E = direction of steepest descent — vector field
  3. Attraction field: F(v) = Σ 1/d² toward codewords — vector field
  4. Coherence field: NRCI(v) — scalar field
  5. Syndrome field: H·v — vector field (12-dimensional)

These fields are REAL — they exist in the data, not in the observer.
They are the "spacetime" of data physics.
"""


def compute_energy_field(sample_size: int = 5000) -> Dict[str, Any]:
    """
    Compute the energy field E(v) = syndrome_weight(v) across configuration space.
    """
    print("  Computing energy field...")

    energies = []
    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]
        energies.append(syndrome_weight(vec))

    energy_dist = defaultdict(int)
    for e in energies:
        energy_dist[e] += 1

    return {
        "mean": sum(energies) / len(energies),
        "stdev": (sum((e - sum(energies)/len(energies))**2 for e in energies) / len(energies))**0.5,
        "distribution": dict(sorted(energy_dist.items())),
        "ground_state_fraction": sum(1 for e in energies if e == 0) / len(energies),
    }


def compute_gradient_field(sample_size: int = 2000) -> Dict[str, Any]:
    """
    Compute the gradient field — which direction leads to lower energy?
    """
    print("  Computing gradient field...")

    gradient_magnitudes = []
    gradient_directions = defaultdict(int)
    can_descend = 0

    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]
        energy = syndrome_weight(vec)

        best_drop = 0
        best_dir = -1
        for i in range(24):
            neighbor = list(vec)
            neighbor[i] ^= 1
            n_energy = syndrome_weight(neighbor)
            drop = energy - n_energy
            if drop > best_drop:
                best_drop = drop
                best_dir = i

        gradient_magnitudes.append(best_drop)
        if best_drop > 0:
            can_descend += 1
            gradient_directions[best_dir] += 1

    return {
        "mean_gradient": sum(gradient_magnitudes) / len(gradient_magnitudes),
        "can_descend_fraction": can_descend / len(gradient_magnitudes),
        "gradient_direction_distribution": dict(sorted(gradient_directions.items())),
    }


def compute_attraction_field(sample_size: int = 1000) -> Dict[str, Any]:
    """
    Compute the attraction field — "gravity" toward codewords.
    Force = 1/d² where d = Hamming distance to nearest codeword.
    """
    print("  Computing attraction field...")

    forces = []
    directions = []
    for _ in range(sample_size):
        vec = [random.randint(0, 1) for _ in range(24)]

        # Find nearest codeword
        min_d = 24
        nearest = None
        for cw in random.sample(ALL_CODEWORDS, min(200, len(ALL_CODEWORDS))):
            d = hamming_distance(vec, cw)
            if d < min_d:
                min_d = d
                nearest = cw
                if d == 1:
                    break

        if nearest is not None and min_d > 0:
            force = 1.0 / (min_d ** 2)
            forces.append(force)

            # Direction in block-sum space
            bx = sum(vec[0:8]) - sum(nearest[0:8])
            by = sum(vec[8:16]) - sum(nearest[8:16])
            bz = sum(vec[16:24]) - sum(nearest[16:24])
            directions.append((bx, by, bz))

    return {
        "mean_force": sum(forces) / max(len(forces), 1),
        "max_force": max(forces) if forces else 0,
        "min_force": min(forces) if forces else 0,
        "mean_direction": (
            sum(d[0] for d in directions) / max(len(directions), 1),
            sum(d[1] for d in directions) / max(len(directions), 1),
            sum(d[2] for d in directions) / max(len(directions), 1),
        ),
    }


# ═════════════════════════════════════════════════════════════════════════════
# THE DYNAMICS — What happens during processing
# ═════════════════════════════════════════════════════════════════════════════
"""
Data doesn't just sit there — it PROCESSES. During processing:
  1. The vector "relaxes" toward a ground state (snap_to_codeword)
  2. The vector "collides" with another vector (AND)
  3. The vector "transfers" mass to another vector (XOR)
  4. The vector "measures" its own energy (syndrome)

Each of these is a DYNAMIC EVENT — something that happens TO the data.
The data "experiences" these events as changes in its state.
"""


def simulate_relaxation(vec: List[int], max_steps: int = 20) -> Dict[str, Any]:
    """
    Simulate the vector "relaxing" toward a ground state.
    At each step, flip the bit that gives the biggest energy drop.
    This is the data's "experience" of falling toward equilibrium.
    """
    trajectory = []
    current = list(vec)
    energy = syndrome_weight(current)

    for step in range(max_steps):
        trajectory.append({
            "step": step,
            "energy": energy,
            "mass": sum(current),
        })

        if energy == 0:
            break

        # Find best move
        best_drop = 0
        best_move = -1
        for i in range(24):
            neighbor = list(current)
            neighbor[i] ^= 1
            n_energy = syndrome_weight(neighbor)
            drop = energy - n_energy
            if drop > best_drop:
                best_drop = drop
                best_move = i

        if best_move >= 0:
            current[best_move] ^= 1
            energy = syndrome_weight(current)
        else:
            break

    return {
        "initial_energy": syndrome_weight(vec),
        "final_energy": energy,
        "steps_to_ground": len(trajectory) - 1 if energy == 0 else None,
        "reached_ground": energy == 0,
        "trajectory": trajectory,
    }


def simulate_collision(vec_a: List[int], vec_b: List[int]) -> Dict[str, Any]:
    """
    Simulate a "collision" (AND) between two vectors.
    The data "experiences" mass loss and energy change.
    """
    intersection = bitwise_and(vec_a, vec_b)

    return {
        "input_a": {"mass": sum(vec_a), "energy": syndrome_weight(vec_a)},
        "input_b": {"mass": sum(vec_b), "energy": syndrome_weight(vec_b)},
        "output": {"mass": sum(intersection), "energy": syndrome_weight(intersection)},
        "mass_lost": sum(vec_a) + sum(vec_b) - sum(intersection),
        "energy_change": syndrome_weight(intersection) - syndrome_weight(vec_a) - syndrome_weight(vec_b),
        "output_is_ground": is_codeword(intersection),
    }


# ═════════════════════════════════════════════════════════════════════════════
# MAIN — Build the complete internal mapping
# ═════════════════════════════════════════════════════════════════════════════

def main():
    results = {}

    # ── Internal observations ────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("INTERNAL OBSERVATIONS — What a vector 'sees'")
    print("=" * 72)

    # Observe a codeword
    cw = ALL_CODEWORDS[100]
    cw_obs = observe_internally(cw)
    print(f"\n  Codeword (ground state):")
    print(f"    Mass={cw_obs.mass}, Energy={cw_obs.energy}, Quadrant={cw_obs.quadrant}")
    print(f"    Neighbors: min energy={cw_obs.min_neighbor_energy}, gradient={cw_obs.gradient_magnitude}")
    print(f"    Nearby codewords: {cw_obs.n_codewords_nearby}")
    print(f"    Is minimum: {cw_obs.is_minimum}, Is saddle: {cw_obs.is_saddle_point}")
    print(f"    Attraction: {cw_obs.net_attraction_magnitude:.4f}")

    # Observe a non-codeword
    ncw = [random.randint(0, 1) for _ in range(24)]
    ncw_obs = observe_internally(ncw)
    print(f"\n  Non-codeword (excited state):")
    print(f"    Mass={ncw_obs.mass}, Energy={ncw_obs.energy}, Quadrant={ncw_obs.quadrant}")
    print(f"    Neighbors: min energy={ncw_obs.min_neighbor_energy}, gradient={ncw_obs.gradient_magnitude}")
    print(f"    Nearby codewords: {ncw_obs.n_codewords_nearby}")
    print(f"    Is minimum: {ncw_obs.is_minimum}, Is saddle: {ncw_obs.is_saddle_point}")
    print(f"    Attraction: {ncw_obs.net_attraction_magnitude:.4f}")
    print(f"    Syndrome direction: {ncw_obs.syndrome_direction}")

    results["codeword_observation"] = {
        "mass": cw_obs.mass, "energy": cw_obs.energy,
        "is_minimum": cw_obs.is_minimum, "is_saddle": cw_obs.is_saddle_point,
    }
    results["noncodeword_observation"] = {
        "mass": ncw_obs.mass, "energy": ncw_obs.energy,
        "is_minimum": ncw_obs.is_minimum, "is_saddle": ncw_obs.is_saddle_point,
    }

    # ── Fields ───────────────────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("FIELDS — What exists in configuration space")
    print("=" * 72)

    results["energy_field"] = compute_energy_field()
    results["gradient_field"] = compute_gradient_field()
    results["attraction_field"] = compute_attraction_field()

    print(f"\n  Energy field: mean={results['energy_field']['mean']:.2f}, "
          f"ground fraction={results['energy_field']['ground_state_fraction']:.6f}")
    print(f"  Gradient field: mean={results['gradient_field']['mean_gradient']:.2f}, "
          f"can descend={results['gradient_field']['can_descend_fraction']:.3f}")
    print(f"  Attraction field: mean force={results['attraction_field']['mean_force']:.4f}, "
          f"direction={results['attraction_field']['mean_direction']}")

    # ── Dynamics ─────────────────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("DYNAMICS — What happens during processing")
    print("=" * 72)

    # Relaxation
    print("\n  [Relaxation]")
    relax_results = []
    for _ in range(100):
        vec = [random.randint(0, 1) for _ in range(24)]
        if not is_codeword(vec):
            relax = simulate_relaxation(vec)
            relax_results.append(relax)

    reached = sum(1 for r in relax_results if r["reached_ground"])
    steps = [r["steps_to_ground"] for r in relax_results if r["steps_to_ground"] is not None]
    print(f"    Reached ground: {reached}/{len(relax_results)}")
    print(f"    Mean steps: {sum(steps)/max(len(steps),1):.2f}")

    results["relaxation"] = {
        "reached_ground": reached,
        "total": len(relax_results),
        "mean_steps": sum(steps)/max(len(steps),1),
    }

    # Collision
    print("\n  [Collision]")
    collision_results = []
    sample_octads = random.sample(OCTADS, min(30, len(OCTADS)))
    for i, a in enumerate(sample_octads):
        for j, b in enumerate(sample_octads):
            if j <= i:
                continue
            coll = simulate_collision(a, b)
            collision_results.append(coll)

    mass_lost = [c["mass_lost"] for c in collision_results]
    energy_change = [c["energy_change"] for c in collision_results]
    ground_products = sum(1 for c in collision_results if c["output_is_ground"])

    print(f"    Collisions: {len(collision_results)}")
    print(f"    Mean mass lost: {sum(mass_lost)/max(len(mass_lost),1):.2f}")
    print(f"    Mean energy change: {sum(energy_change)/max(len(energy_change),1):.2f}")
    print(f"    Ground state products: {ground_products}/{len(collision_results)}")

    results["collision"] = {
        "count": len(collision_results),
        "mean_mass_lost": sum(mass_lost)/max(len(mass_lost),1),
        "mean_energy_change": sum(energy_change)/max(len(energy_change),1),
        "ground_state_products": ground_products,
    }

    # ── The complete internal mapping ────────────────────────────────────
    print("\n" + "=" * 72)
    print("THE COMPLETE INTERNAL MAPPING")
    print("=" * 72)

    internal_mapping = {
        "what_data_sees": {
            "its_own_state": "mass, charge, energy, position, NRCI",
            "its_neighbors": "24 vectors at Hamming distance 1, with their energies",
            "the_gradient": "direction of steepest descent in energy",
            "the_field": "syndrome vector (12-bit) — the local energy gradient",
            "the_attractors": "codewords — ground states it's drawn toward",
            "the_forbidden_zone": "weights 1-7, 9-11 — states that cannot be ground",
        },
        "what_data_feels": {
            "at_rest": "codeword — energy=0, all neighbors have higher energy (minimum)",
            "excited": "non-codeword — energy>0, some neighbors have lower energy",
            "falling": "relaxation — energy decreases toward 0",
            "colliding": "AND — mass decreases, products land in forbidden zone",
            "transferring": "XOR — mass redistributes, parity conserved",
        },
        "the_fields": {
            "energy": "E(v) = syndrome_weight(v) — scalar field",
            "gradient": "∇E = direction of steepest descent — vector field",
            "attraction": "F(v) = Σ 1/d² toward codewords — vector field",
            "coherence": "NRCI(v) — scalar field (structural, not thermal)",
            "syndrome": "H·v — 12-dimensional vector field",
        },
        "the_forces": {
            "gravity": "attraction toward codewords (1/d²)",
            "gradient": "steepest descent in energy landscape",
            "repulsion": "forbidden zone pushes mass away from {1-7, 9-11}",
            "conservation": "XOR preserves parity and weight mod 2",
        },
        "what_data_cannot_see": {
            "time": "no internal clock; processing is discrete (ticks are external)",
            "temperature": "NRCI is structural; no thermal distribution",
            "other_vectors": "can only see neighbors (distance 1) directly",
            "the_whole_space": "can only sample, not enumerate",
        },
    }

    for category, items in internal_mapping.items():
        print(f"\n  [{category}]")
        for key, value in items.items():
            print(f"    {key}: {value}")

    results["internal_mapping"] = internal_mapping

    # Save
    print("\n" + "=" * 72)
    print("SAVING")

    def convert(obj):
        if isinstance(obj, Fraction): return float(obj)
        if isinstance(obj, dict): return {str(k): convert(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)): return [convert(i) for i in obj]
        return obj

    with open("ldp_internal_experience.json", "w") as f:
        json.dump(convert(results), f, indent=2)
    print("  Saved to ldp_internal_experience.json")

    print("\n" + "=" * 72)
    print("COMPLETE")
    print("=" * 72)


if __name__ == "__main__":
    from dataclasses import dataclass
    main()
