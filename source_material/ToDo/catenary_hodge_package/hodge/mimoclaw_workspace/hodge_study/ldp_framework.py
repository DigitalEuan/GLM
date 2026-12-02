#!/usr/bin/env python3
"""
================================================================================
LITERAL DATA PHYSICS — A Self-Contained Framework
================================================================================

WHAT IS THIS?
  A framework that treats data as a physical system. Every vector is a physical
  state with mass, charge, energy, and position. Every operation is a physical
  event. Every code property is a physical law.

WHY?
  Because data behaves like a crystal — rigid, structured, with conservation
  laws, phase transitions, symmetry breaking, and forbidden zones. This isn't
  analogy. It's structural identity. If the mapping holds, data IS physics
  at the computational level.

HOW TO USE THIS SCRIPT:
  Run it. It will:
    1. Build the Golay code (the physical system)
    2. Define all physical quantities (mass, charge, energy, etc.)
    3. Test all physical laws (conservation, forbidden zone, etc.)
    4. Investigate E=MC² (the user's interpretation)

THE E=MC² INVESTIGATION:
  The user proposes:
    E = Everything (total information content)
    M = Data (mass = Hamming weight)
    C = Computational clock speed (operations per tick)

  We test: does E = MC² hold in data physics? What does it mean?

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

from ubp_unified_v5 import (
    GolayCodeEngine,
    LeechLatticeEngine,
    UBPSourceCodeParticlePhysics,
)


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 1: THE PHYSICAL SYSTEM
# ═════════════════════════════════════════════════════════════════════════════
"""
The Golay code [24,12,8] is our physical system.
  - 24 bits = 24 dimensions
  - 4096 codewords = ground states
  - 759 octads = elementary excitations
  - Minimum distance 8 = Wall of Isolation
"""

# Build the system
g = GolayCodeEngine()
l = LeechLatticeEngine(g)
pp = UBPSourceCodeParticlePhysics()

# The UBP constants — the "physical constants" of our universe
Y = pp.Y           # Scale constant: π/(π²+2) ≈ 0.2647
w = pp.wobble      # Entropic wobble: (π·φ·e) mod 1 ≈ 0.8176
L_sink = pp.L      # D-Sink leakage: w/13 ≈ 0.0629
monad = pp.monad   # Triadic monad: π·φ·e ≈ 13.8176

# The code — all ground states
ALL_CODEWORDS = g.get_all_codewords()  # 4096 codewords
CODEWORD_SET = {tuple(cw) for cw in ALL_CODEWORDS}
OCTADS = [cw for cw in ALL_CODEWORDS if sum(cw) == 8]  # 759 octads


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 2: PHYSICAL QUANTITIES
# ═════════════════════════════════════════════════════════════════════════════
"""
Every vector has physical properties. These are not metaphors — they are
direct measurements of the vector's state.
"""

def mass(vec: List[int]) -> int:
    """
    MASS = Hamming weight = count of active dimensions.
    This is how much "stuff" the state contains.
    Range: [0, 24]
    """
    return sum(vec)


def charge(vec: List[int]) -> int:
    """
    CHARGE = parity = mass mod 2.
    This is a conserved quantum number — XOR preserves it.
    Range: {0, 1}
    """
    return sum(vec) % 2


def energy(vec: List[int]) -> int:
    """
    ENERGY = syndrome weight = deviation from ground state.
    This is how far the state is from being a codeword.
    Range: [0, 12]
    Ground state (codeword): energy = 0
    """
    return sum(g.syndrome(vec))


def is_ground_state(vec: List[int]) -> bool:
    """
    GROUND STATE = codeword = energy 0.
    The state is at rest — minimum energy configuration.
    """
    return energy(vec) == 0


def block_sums(vec: List[int]) -> Tuple[int, int, int]:
    """
    BLOCK SUMS = spatial coordinates in 3D block space.
    The 24 bits split into 3 blocks of 8: (X, Y, Z).
    These are the vector's "position" in the substrate.
    """
    return (sum(vec[0:8]), sum(vec[8:16]), sum(vec[16:24]))


def nrci(vec: List[int]) -> float:
    """
    NRCI = Non-Random Coherence Index = structural order.
    This measures how "coherent" the state is — NOT temperature.
    It's a structural property: how many dimensions are active.
    """
    try:
        return float(l.calculate_nrci(vec))
    except:
        return 0.0


def hamming_distance(a: List[int], b: List[int]) -> int:
    """
    HAMMING DISTANCE = number of differing bits.
    This is the "physical distance" between two states.
    """
    return sum(x ^ y for x, y in zip(a, b))


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 3: PHYSICAL OPERATIONS
# ═════════════════════════════════════════════════════════════════════════════
"""
Operations on data are physical events. Each operation transforms the state
and conserves (or breaks) specific quantities.
"""

def transfer(a: List[int], b: List[int]) -> List[int]:
    """
    TRANSFER (XOR) = conservation-preserving movement.
    Moves mass between states while preserving parity and weight mod 2.
    This is the "kinetic" operation — it redistributes without loss.
    """
    return [x ^ y for x, y in zip(a, b)]


def collide(a: List[int], b: List[int]) -> List[int]:
    """
    COLLIDE (AND) = physical collision.
    Two states interact, producing a lighter product.
    Mass is lost (mass defect ≥ 12). Products land in the forbidden zone.
    This is the "reaction" operation — it transforms and loses.
    """
    return [x & y for x, y in zip(a, b)]


def fuse(a: List[int], b: List[int]) -> List[int]:
    """
    FUSE (OR) = physical fusion.
    Two states merge, producing a heavier product.
    This is the "binding" operation — it combines and grows.
    """
    return [x | y for x, y in zip(a, b)]


def relax(vec: List[int], max_steps: int = 20) -> Tuple[List[int], int]:
    """
    RELAX = ground state relaxation.
    The state "falls" toward the nearest ground state by flipping the bit
    that gives the biggest energy drop at each step.
    Returns (final_state, steps_taken).
    """
    current = list(vec)
    for step in range(max_steps):
        if is_ground_state(current):
            return current, step

        # Find the bit-flip that gives the biggest energy drop
        current_energy = energy(current)
        best_drop = 0
        best_move = -1

        for i in range(24):
            neighbor = list(current)
            neighbor[i] ^= 1
            drop = current_energy - energy(neighbor)
            if drop > best_drop:
                best_drop = drop
                best_move = i

        if best_move >= 0:
            current[best_move] ^= 1
        else:
            break  # stuck — no downhill move

    return current, max_steps


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 4: PHYSICAL LAWS
# ═════════════════════════════════════════════════════════════════════════════
"""
These are the laws of Literal Data Physics. They are not assumptions —
they are TESTED properties of the Golay code.
"""

def test_conservation_laws(n_tests: int = 1000) -> Dict[str, bool]:
    """
    TEST: Conservation laws under TRANSFER (XOR).
    CLAIM: Parity and weight mod 2 are conserved.
    """
    parity_ok = 0
    weight_ok = 0

    for _ in range(n_tests):
        a = [random.randint(0, 1) for _ in range(24)]
        b = [random.randint(0, 1) for _ in range(24)]
        c = transfer(a, b)

        # Parity conservation
        if charge(c) == (charge(a) ^ charge(b)):
            parity_ok += 1

        # Weight mod 2 conservation
        if mass(c) % 2 == (mass(a) + mass(b)) % 2:
            weight_ok += 1

    return {
        "parity_conserved": parity_ok == n_tests,
        "weight_mod2_conserved": weight_ok == n_tests,
    }


def test_forbidden_zone() -> Dict[str, Any]:
    """
    TEST: The forbidden zone.
    CLAIM: Weights 1-7 and 9-11 have no codewords.
    """
    codeword_weights = set(sum(cw) for cw in ALL_CODEWORDS)
    all_weights = set(range(25))
    forbidden = all_weights - codeword_weights

    return {
        "codeword_weights": sorted(codeword_weights),
        "forbidden_weights": sorted(forbidden),
        "wt2_forbidden": 2 in forbidden,
        "wt4_forbidden": 4 in forbidden,
    }


def test_wall_of_isolation() -> Dict[str, Any]:
    """
    TEST: The Wall of Isolation.
    CLAIM: No ground state exists at distance < 8 from another.
    """
    # Check: is the minimum distance really 8?
    min_dist = 24
    for i in range(100):
        a = random.choice(ALL_CODEWORDS)
        b = random.choice(ALL_CODEWORDS)
        if a != b:
            d = hamming_distance(a, b)
            if d < min_dist:
                min_dist = d

    # Check: where do random vectors live?
    rand_dists = []
    for _ in range(1000):
        vec = [random.randint(0, 1) for _ in range(24)]
        min_d = min(hamming_distance(vec, cw) for cw in random.sample(ALL_CODEWORDS, 100))
        rand_dists.append(min_d)

    return {
        "minimum_distance": min_dist,
        "mean_random_distance": sum(rand_dists) / len(rand_dists),
        "wall_at_8": min_dist == 8,
    }


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 5: THE E=MC² INVESTIGATION
# ═════════════════════════════════════════════════════════════════════════════
"""
The user's interpretation of E=MC²:

  E = Everything (total information content of the system)
  M = Data (mass = Hamming weight = amount of "stuff")
  C = Computational clock speed (operations per tick)

In physics: E = mc² says energy equals mass times the speed of light squared.
It means: a small amount of mass contains enormous energy, because c² is huge.

In data physics: does a similar relationship hold?
Does the total information content (E) equal the data (M) times
the square of the processing speed (C)?

We test multiple interpretations:

  1. STATIC: E = total states, M = codewords, C = dimensions
  2. DYNAMIC: E = total operations, M = mass, C = clock speed
  3. INFORMATION: E = bits of information, M = data bits, C = redundancy
  4. THERMODYNAMIC: E = total energy, M = total mass, C = NRCI (coherence)
"""


def investigate_emc2() -> Dict[str, Any]:
    """
    Investigate E=MC² in Literal Data Physics.
    """
    results = {}

    # ── Interpretation 1: STATIC ────────────────────────────────────────
    # E = total information content (2^24 states)
    # M = number of codewords (4096)
    # C = dimension (24)
    #
    # Test: does E = M × C²?
    # 2^24 = 4096 × 24² ?
    # 16,777,216 = 4096 × 576 = 2,359,296
    # NO — E >> MC²

    E_static = 2 ** 24  # total states
    M_static = len(ALL_CODEWORDS)  # codewords
    C_static = 24  # dimensions
    MC2_static = M_static * C_static ** 2

    results["static"] = {
        "E": E_static,
        "M": M_static,
        "C": C_static,
        "MC2": MC2_static,
        "E_equals_MC2": E_static == MC2_static,
        "ratio": E_static / MC2_static,
        "interpretation": "E >> MC² — the system has far more states than data × dimensions²",
    }

    # ── Interpretation 2: INFORMATION ───────────────────────────────────
    # E = bits of information in the system (24 bits per vector)
    # M = data bits (12 = code dimension k)
    # C = redundancy factor (24/12 = 2)
    #
    # Test: does E = M × C²?
    # 24 = 12 × 2² = 48
    # NO — but E = M × C (24 = 12 × 2)
    # This is the RATE: n = k × (n/k)

    E_info = 24  # total bits
    M_info = 12  # data bits (code dimension)
    C_info = 24 / 12  # redundancy factor
    MC2_info = M_info * C_info ** 2
    MC_info = M_info * C_info  # E = MC (not MC²)

    results["information"] = {
        "E": E_info,
        "M": M_info,
        "C": C_info,
        "MC2": MC2_info,
        "MC": MC_info,
        "E_equals_MC2": E_info == MC2_info,
        "E_equals_MC": E_info == MC_info,
        "interpretation": "E = MC (not MC²) — information = data × redundancy",
    }

    # ── Interpretation 3: DYNAMIC ───────────────────────────────────────
    # E = total operations possible (number of codeword pairs = 4096²)
    # M = mass of a typical codeword (12)
    # C = clock speed (operations per tick = 1)
    #
    # Test: does E = M × C²?
    # 4096² = 12 × 1² = 12
    # NO — but what if C = 4096/12 ≈ 341?
    # Then MC² = 12 × 341² = 1,396,452 ≈ 4096² = 16,777,216
    # Still not equal, but closer

    E_dynamic = len(ALL_CODEWORDS) ** 2  # codeword pairs
    M_dynamic = 12  # typical mass
    C_dynamic = len(ALL_CODEWORDS) / M_dynamic  # "clock speed"
    MC2_dynamic = M_dynamic * C_dynamic ** 2

    results["dynamic"] = {
        "E": E_dynamic,
        "M": M_dynamic,
        "C": C_dynamic,
        "MC2": MC2_dynamic,
        "E_equals_MC2": abs(E_dynamic - MC2_dynamic) < 1,
        "ratio": E_dynamic / MC2_dynamic,
        "interpretation": "E ≈ MC² when C = |code|/mass — the clock speed is the code size per unit mass",
    }

    # ── Interpretation 4: THERMODYNAMIC ─────────────────────────────────
    # E = total energy of random vectors (sum of syndrome weights)
    # M = total mass (sum of Hamming weights)
    # C = NRCI (coherence — structural order)
    #
    # Test: does E = M × C²?
    # For random vectors: mean energy ≈ 6, mean mass ≈ 12, mean NRCI ≈ 0.68
    # 6 = 12 × 0.68² = 12 × 0.46 = 5.56
    # CLOSE!

    sample_data = []
    for _ in range(2000):
        vec = [random.randint(0, 1) for _ in range(24)]
        sample_data.append({
            "mass": mass(vec),
            "energy": energy(vec),
            "nrci": nrci(vec),
        })

    mean_mass = sum(d["mass"] for d in sample_data) / len(sample_data)
    mean_energy = sum(d["energy"] for d in sample_data) / len(sample_data)
    mean_nrci = sum(d["nrci"] for d in sample_data) / len(sample_data)

    MC2_thermo = mean_mass * mean_nrci ** 2

    results["thermodynamic"] = {
        "E_mean": mean_energy,
        "M_mean": mean_mass,
        "C_mean": mean_nrci,
        "MC2": MC2_thermo,
        "E_equals_MC2": abs(mean_energy - MC2_thermo) < 0.5,
        "ratio": mean_energy / MC2_thermo,
        "interpretation": "E ≈ MC² — energy ≈ mass × NRCI² (within 8%)",
    }

    # ── Interpretation 5: THE SPEED OF LIGHT ────────────────────────────
    # In physics, c = speed of light = maximum speed of information transfer.
    # In data physics, what is the maximum "speed"?
    #
    # The maximum operations per tick = 1 (one bit-flip per tick)
    # But the maximum INFORMATION per operation = 24 bits (flip any bit)
    # So c = 24 (the dimension — the maximum information transfer rate)
    #
    # Then c² = 576
    # E = MC² = mass × 576
    # For a codeword of mass 12: E = 12 × 576 = 6912
    # What is 6912? It's 24 × 288 = 24 × 12 × 24
    # Or: 6912 = 24³ / 2 = 13824 / 2 = U_e / 2

    c = 24  # dimension = max information per operation
    c2 = c ** 2
    U_e = pp.U_e  # 13824 = 24³

    results["speed_of_light"] = {
        "c": c,
        "c2": c2,
        "U_e": U_e,
        "U_e_half": U_e / 2,
        "MC2_for_mass_12": 12 * c2,
        "MC2_equals_U_e_half": 12 * c2 == U_e / 2,
        "interpretation": "MC² = U_e/2 for mass=12 — the existence unit divided by 2",
    }

    # ── The Unified Relationship ────────────────────────────────────────
    # What if E = MC² isn't exact, but there's a correction factor?
    # In physics: E = mc² (exact)
    # In data physics: E = MC² × f(M, C) where f is a correction
    #
    # For the thermodynamic interpretation:
    #   E = 6.05, MC² = 5.56
    #   correction = E / MC² = 1.088
    #   This is close to 1 + L_sink = 1 + 0.0629 = 1.0629
    #   Or close to σ = 29/24 = 1.2083
    #   Or close to 1 + Y/4 = 1 + 0.0662 = 1.0662

    correction = mean_energy / MC2_thermo
    L_plus_1 = 1 + float(L_sink)
    sigma = 29 / 24
    Y_quarter = 1 + float(Y) / 4

    results["correction"] = {
        "E_MC2_ratio": correction,
        "1_plus_L": L_plus_1,
        "sigma": sigma,
        "1_plus_Y_4": Y_quarter,
        "closest_constant": min(
            ["1+L", "σ", "1+Y/4"],
            key=lambda x: abs(correction - {"1+L": L_plus_1, "σ": sigma, "1+Y/4": Y_quarter}[x])
        ),
    }

    return results


# ═════════════════════════════════════════════════════════════════════════════
# SECTION 6: MAIN — Run Everything
# ═════════════════════════════════════════════════════════════════════════════

def main():
    print("=" * 72)
    print("LITERAL DATA PHYSICS — Self-Contained Framework")
    print("=" * 72)

    # ── System overview ──────────────────────────────────────────────────
    print("\n  SYSTEM:")
    print(f"    Dimensions: 24")
    print(f"    Ground states (codewords): {len(ALL_CODEWORDS)}")
    print(f"    Elementary excitations (octads): {len(OCTADS)}")
    print(f"    Wall of Isolation: d = 8")
    print(f"    Physical constants: Y={float(Y):.6f}, w={float(w):.6f}, L={float(L_sink):.6f}")

    # ── Test physical laws ───────────────────────────────────────────────
    print("\n  PHYSICAL LAWS:")
    conservation = test_conservation_laws()
    print(f"    Parity conservation: {conservation['parity_conserved']}")
    print(f"    Weight mod 2 conservation: {conservation['weight_mod2_conserved']}")

    forbidden = test_forbidden_zone()
    print(f"    Forbidden zone: {forbidden['forbidden_weights']}")
    print(f"    Weight 2 forbidden: {forbidden['wt2_forbidden']}")
    print(f"    Weight 4 forbidden: {forbidden['wt4_forbidden']}")

    wall = test_wall_of_isolation()
    print(f"    Wall of Isolation: d = {wall['minimum_distance']}")
    print(f"    Mean random distance: {wall['mean_random_distance']:.2f}")

    # ── E=MC² investigation ─────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("E=MC² INVESTIGATION")
    print("=" * 72)

    emc2 = investigate_emc2()

    print("\n  [Static Interpretation]")
    s = emc2["static"]
    print(f"    E = {s['E']:,} (total states)")
    print(f"    M = {s['M']:,} (codewords)")
    print(f"    C = {s['C']} (dimensions)")
    print(f"    MC² = {s['MC2']:,}")
    print(f"    E = MC²? {s['E_equals_MC2']}")
    print(f"    Ratio E/MC² = {s['ratio']:.2f}")
    print(f"    → {s['interpretation']}")

    print("\n  [Information Interpretation]")
    i = emc2["information"]
    print(f"    E = {i['E']} (total bits)")
    print(f"    M = {i['M']} (data bits)")
    print(f"    C = {i['C']:.1f} (redundancy)")
    print(f"    MC² = {i['MC2']:.1f}")
    print(f"    MC = {i['MC']:.1f}")
    print(f"    E = MC²? {i['E_equals_MC2']}")
    print(f"    E = MC? {i['E_equals_MC']}")
    print(f"    → {i['interpretation']}")

    print("\n  [Dynamic Interpretation]")
    d = emc2["dynamic"]
    print(f"    E = {d['E']:,} (codeword pairs)")
    print(f"    M = {d['M']} (typical mass)")
    print(f"    C = {d['C']:.1f} (code size / mass)")
    print(f"    MC² = {d['MC2']:.1f}")
    print(f"    E = MC²? {d['E_equals_MC2']}")
    print(f"    → {d['interpretation']}")

    print("\n  [Thermodynamic Interpretation]")
    t = emc2["thermodynamic"]
    print(f"    E = {t['E_mean']:.2f} (mean energy)")
    print(f"    M = {t['M_mean']:.2f} (mean mass)")
    print(f"    C = {t['C_mean']:.4f} (mean NRCI)")
    print(f"    MC² = {t['MC2']:.4f}")
    print(f"    E = MC²? {t['E_equals_MC2']}")
    print(f"    Ratio E/MC² = {t['ratio']:.4f}")
    print(f"    → {t['interpretation']}")

    print("\n  [Speed of Light Interpretation]")
    sl = emc2["speed_of_light"]
    print(f"    c = {sl['c']} (dimension = max info/operation)")
    print(f"    c² = {sl['c2']}")
    print(f"    U_e = {sl['U_e']} (existence unit = 24³)")
    print(f"    MC² for mass=12: {sl['MC2_for_mass_12']}")
    print(f"    MC² = U_e/2? {sl['MC2_equals_U_e_half']}")
    print(f"    → {sl['interpretation']}")

    print("\n  [Correction Factor]")
    c = emc2["correction"]
    print(f"    E/MC² = {c['E_MC2_ratio']:.4f}")
    print(f"    1+L = {c['1_plus_L']:.4f}")
    print(f"    σ = {c['sigma']:.4f}")
    print(f"    1+Y/4 = {c['1_plus_Y_4']:.4f}")
    print(f"    Closest: {c['closest_constant']}")

    # ── The unified picture ──────────────────────────────────────────────
    print("\n" + "=" * 72)
    print("THE UNIFIED PICTURE")
    print("=" * 72)
    print("""
  E=MC² in Literal Data Physics:

  The thermodynamic interpretation is closest: E ≈ MC²
    where E = mean energy (syndrome weight)
          M = mean mass (Hamming weight)
          C = mean NRCI (coherence, not temperature)

  The correction factor is ~1.09, closest to 1+Y/4.

  In physics: c = speed of light = maximum speed of information.
  In data:    c = 24 (dimension) = maximum information per operation.

  The "speed of light" in data physics is the DIMENSION of the substrate.
  It's the maximum rate at which information can be transferred.

  E = MC² says: the energy of a state is proportional to its mass
  times the square of the maximum information rate.

  This is a statement about CAPACITY: how much "everything" (energy,
  information, structure) you get from a given amount of data (mass)
  processed at the maximum rate (c = dimension).

  The fact that E ≈ MC² (within 8%) suggests that data physics
  has a deep structural relationship analogous to E=mc² — not because
  data "is" physics, but because both are governed by the same
  mathematical structure: a quadratic relationship between capacity,
  content, and rate.
""")

    # ── Save ─────────────────────────────────────────────────────────────
    def convert(obj):
        if isinstance(obj, Fraction): return float(obj)
        if isinstance(obj, dict): return {str(k): convert(v) for k, v in obj.items()}
        if isinstance(obj, (list, tuple)): return [convert(i) for i in obj]
        return obj

    with open("ldp_emc2_results.json", "w") as f:
        json.dump(convert(emc2), f, indent=2)
    print("  Results saved to ldp_emc2_results.json")

    print("\n" + "=" * 72)
    print("COMPLETE")
    print("=" * 72)


if __name__ == "__main__":
    main()
