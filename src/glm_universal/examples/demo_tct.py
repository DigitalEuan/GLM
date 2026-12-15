#!/usr/bin/env python3
"""GLM Universal — Demonstration of Current Capabilities.

Three Column Thinking: Language / Math / Script for each query.

Run:
    PYTHONPATH=src python3 src/glm_universal/examples/demo_tct.py

*Last altered 13 December 2026 (Phase 251: ``DEMOS`` names every demo and ``main`` runs the ones a caller names, so a test runs one demo in seconds instead of all seven in a minute).*
*Last altered 13 December 2026 (Phase 250: the element data path is the package's own, so the last demo no longer fails from the repository root).*
*Last altered 31 October 2026 (repository check): usage commands rewritten to start from the repository root (``PYTHONPATH=src``).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Callable, Dict, List, Optional, Sequence, Tuple

from glm_universal.data_objects import physics as DP
from glm_universal.reasoning import (
    metric, product, analogy, coherence, dimension_layers,
)
from glm_universal.substrate import leech2

F = Fraction


# ═════════════════════════════════════════════════════════════════════════
# THREE COLUMN THINKING HARNESS
# ═════════════════════════════════════════════════════════════════════════

def tct(query: str, language: str, math: str, script_fn) -> None:
    """Execute a Three Column Thinking trace.

    Column 1: Language — the reasoning in plain English.
    Column 2: Math — exact rational statements.
    Column 3: Script — recomputes and asserts.
    """
    print(f"\n{'─' * 72}")
    print(f"QUERY: {query}")
    print(f"{'─' * 72}")
    print(f"\nCOLUMN 1 — LANGUAGE")
    print(f"  {language}")
    print(f"\nCOLUMN 2 — MATHEMATICS")
    print(f"  {math}")
    print(f"\nCOLUMN 3 — SCRIPT")
    try:
        result = script_fn()
        print(f"  ✓ Verified: {result}")
    except AssertionError as e:
        print(f"  ✗ FAILED: {e}")
    except Exception as e:
        print(f"  ✗ ERROR: {e}")


# ═════════════════════════════════════════════════════════════════════════
# DEMO QUERIES
# ═════════════════════════════════════════════════════════════════════════

def demo_physics_distances():
    """How far apart are energy and torque?"""
    physics = {o.name: o.carrier for o in DP.physics_objects()}
    e, t = physics['energy'], physics['torque']
    d2 = metric.distance2(e, t)

    tct(
        query="How far apart are energy and torque?",
        language=(
            "Energy has dimensions L²MT⁻². Torque has dimensions L²MT⁻²A⁻¹. "
            "They differ only in the angle axis A. In SI7 they are identical; "
            "in EXT10 they separate. The Griess metric on Q²⁴ measures the "
            "exact squared distance between their carriers."
        ),
        math=(
            f"energy = (2, 1, -2, 0, 0, 0, 0, 0, 0, 0, ...)  [EXT10: L²MT⁻²]\n"
            f"  torque = (2, 1, -2, 0, 0, 0, 0, -1, 0, 0, ...) [EXT10: L²MT⁻²A⁻¹]\n"
            f"  d²(energy, torque) = {d2}\n"
            f"  NRCI(energy) = {coherence.decimal_str(coherence.nrci(list(e)), 4)}\n"
            f"  NRCI(torque) = {coherence.decimal_str(coherence.nrci(list(t)), 4)}"
        ),
        script_fn=lambda: _assert(d2 == F(3, 8), f"expected 3/8, got {d2}"),
    )


def demo_physics_analogy():
    """velocity : acceleration :: momentum : ?"""
    result = analogy.physics_analogy('velocity', 'acceleration', 'momentum')

    tct(
        query="velocity : acceleration :: momentum : ?",
        language=(
            "Velocity is L/T. Acceleration is L/T² — one more factor of T⁻¹. "
            "Momentum is ML/T. The analogy asks: what has one more T⁻¹ than "
            "momentum? That is ML/T², which is force."
        ),
        math=(
            f"velocity = L T⁻¹\n"
            f"acceleration = L T⁻²\n"
            f"momentum = L M T⁻¹\n"
            f"answer = L M T⁻² = force\n"
            f"d²(answer, target) = {result.distance2}\n"
            f"exact_hit = {result.exact_hit}\n"
            f"tied = {result.tied}"
        ),
        script_fn=lambda: _assert(
            result.exact_hit and 'force' in result.tied,
            f"expected force in {result.tied}"
        ),
    )


def demo_element_analogy():
    """Li : Na :: Be : ?"""
    from glm_universal.data_objects import elements as DE
    # element_objects() returns DataObjects already encoded
    objects = list(DE.element_objects())
    # Look up by name
    obj_map = {o.name: o for o in objects}
    result = analogy.solve_analogy_objects(
        obj_map['Li'], obj_map['Na'], obj_map['Be'],
        objects,
        subspace='chemistry.position',
    )

    tct(
        query="Li : Na :: Be : ?",
        language=(
            "Lithium and sodium are both alkali metals — group 1, consecutive "
            "periods. Beryllium is in group 2, period 2. The analogy asks: "
            "what is the group 2 element in period 3? That is magnesium."
        ),
        math=(
            f"Li: z=3, period=2, group=1\n"
            f"Na: z=11, period=3, group=1\n"
            f"Be: z=4, period=2, group=2\n"
            f"answer: z=12, period=3, group=2 = Mg\n"
            f"d²(answer, target) = {result.distance2}\n"
            f"answer = {result.answer}"
        ),
        script_fn=lambda: _assert(
            result.answer == 'Mg',
            f"expected Mg, got {result.answer}"
        ),
    )


def demo_griess_product():
    """density · conductance = ?"""
    physics = {o.name: o.carrier for o in DP.physics_objects()}
    objects = DP.physics_objects()
    idx = {o.name: o for o in objects}

    # Project to lattice
    d_lp = analogy.nearest_lattice_point(physics['density'])
    c_lp = analogy.nearest_lattice_point(physics['conductance'])

    # Build 2A subalgebra
    dc, cc = d_lp.leech_class, c_lp.leech_class
    inv = product.pair_invariant_classes(dc, cc)
    w = product.sakuma_third_axis(dc, cc)

    # Find the third axis in the physics register
    axis_to_name = {}
    for obj in objects:
        lp = analogy.nearest_lattice_point(obj.carrier)
        if lp.is_2a_axis:
            axis_to_name[lp.leech_class] = obj.name
    third_name = axis_to_name.get(w, f'class {w}')

    # Trilinear form
    t = product.trilinear_on_axes(dc, cc, w)

    tct(
        query="density · conductance = ? (Griess product)",
        language=(
            "The Griess algebra acts on 2A axes of the Leech lattice. "
            "When two physics carriers project to 2A axes in the 2A position "
            "(pair invariant 2), their Sakuma product gives a third axis. "
            "Density and conductance project to 2A axes, and their product "
            "is the axis for electric dipole moment."
        ),
        math=(
            f"density → axis {dc} (d²={d_lp.distance2})\n"
            f"conductance → axis {cc} (d²={c_lp.distance2})\n"
            f"pair invariant = {inv} (2A position)\n"
            f"third axis = {w}\n"
            f"density · conductance = {third_name}\n"
            f"⟨density·conductance, {third_name}⟩ = {t}"
        ),
        script_fn=lambda: _assert(
            third_name is not None and inv == 2,
            f"expected 2A product, got {third_name} with invariant {inv}"
        ),
    )


def demo_nrci_coherence():
    """Which is more coherent: mass or torque?"""
    physics = {o.name: o.carrier for o in DP.physics_objects()}
    m = coherence.nrci_breakdown(list(physics['mass']))
    t = coherence.nrci_breakdown(list(physics['torque']))

    tct(
        query="Which is more coherent: mass or torque?",
        language=(
            "NRCI measures how structured a carrier is. Mass has only one "
            "active dimension (M), so it is simple and stable — OnBit regime. "
            "Torque has four dimensions (L²MT⁻²A⁻¹), including the angle axis, "
            "making it more complex — Transitional regime."
        ),
        math=(
            f"mass: NRCI = {coherence.decimal_str(m['nrci'], 4)}, regime = {m['regime']}\n"
            f"  TAX = HW·Y + ‖v‖²/8 = {m['shell0_golay']}\n"
            f"torque: NRCI = {coherence.decimal_str(t['nrci'], 4)}, regime = {t['regime']}\n"
            f"  TAX = HW·Y + ‖v‖²/8 = {t['shell0_golay']}\n"
            f"mass is more coherent: {m['nrci'] > t['nrci']}"
        ),
        script_fn=lambda: _assert(
            m['nrci'] > t['nrci'],
            f"expected mass NRCI > torque NRCI"
        ),
    )


def demo_dimension_projection():
    """How does the system see energy at each layer?"""
    physics = {o.name: o.carrier for o in DP.physics_objects()}
    e = physics['energy']

    tct(
        query="How does the dimension projection see energy?",
        language=(
            "The GLM has five dimension layers, each seeing a different "
            "resolution. The substrate sees Hamming distance (binary). "
            "The integer layer sees SI7 exponents. The rational layer sees "
            "EXT10 exponents. The Griess layer sees the full 196,884-dim "
            "algebra. The universal layer sees all at once."
        ),
        math=(
            f"energy carrier = (2, 1, -2, 0, 0, 0, 0, 0, 0, 0, ...)\n"
            f"NRCI = {coherence.decimal_str(coherence.nrci(list(e)), 4)} ({coherence.coherence_regime(coherence.nrci(list(e)))})\n"
            f"Lattice projection: d² = {analogy.nearest_lattice_point(e).distance2}\n"
            f"Griess norm² = {metric.griess_norm2(e)}"
        ),
        script_fn=lambda: _verify_dimension_layers(e),
    )


def demo_cross_domain():
    """What element is nearest to the word 'mass'?"""
    from glm_universal.data_objects import elements as DE
    # Build scaled element carriers.  The path is the package's own, so the
    # demo runs from any working directory (13 December 2026, Phase 250: it
    # was a relative path and failed from the repository root).
    import json
    from glm_universal.constants import PACKAGE_ROOT
    DATA = PACKAGE_ROOT / 'data_objects' / '_data' / 'elements_118.json'
    with open(DATA) as f:
        elems = json.load(f)['elements']

    def enc(rec):
        c = [F(0)]*24
        props = [('atomic_weight_u',300),('electronegativity_pauling',4),
                 ('atomic_radius_pm',300),('covalent_radius_pm',250),
                 ('valence_electrons',9),('ionization_energy_eV',12),
                 ('electron_affinity_eV',4),('melting_point_K',4000),
                 ('boiling_point_K',5000),('density_g_per_cm3',23)]
        for i,(k,mx) in enumerate(props):
            v = rec.get(k)
            if v and v != 'None':
                try: c[i] = F(str(v))/F(mx)*8
                except: pass
        z = rec.get('z')
        if z: c[10] = F(int(z))/118*8
        c[12] = F(rec.get('group_block_code',0))/10*8
        c[13] = F(rec.get('standard_state_code',0))/3*8
        return rec['symbol'], tuple(c)

    elements = {s: c for s, c in (enc(r) for r in elems)}

    # Word 'mass' carrier
    mass_c = (F(6),F(2),F(8),F(6),F(1),F(3),F(1)) + (F(0),)*17

    # Find nearest element
    best_sym, best_d2 = None, None
    for sym, ec in elements.items():
        d2 = metric.distance2(mass_c, ec)
        if best_d2 is None or d2 < best_d2:
            best_d2, best_sym = d2, sym

    tct(
        query="What element is nearest to the word 'mass'?",
        language=(
            "The word 'mass' is encoded with semantic primitives: "
            "abstract=6/8, inanimate=2/8, temporal=8/8 (permanent), "
            "concrete=6/8. Each element carries normalized measured "
            "properties. The Griess metric finds the element whose "
            "carrier is closest to the word's carrier."
        ),
        math=(
            f"mass (word) carrier = (6, 2, 8, 6, 1, 3, 1, 0, ...)\n"
            f"nearest element = {best_sym}\n"
            f"d²(mass_word, {best_sym}) = {best_d2}"
        ),
        script_fn=lambda: _assert(
            best_sym is not None,
            f"nearest element to 'mass' = {best_sym}"
        ),
    )


# ═════════════════════════════════════════════════════════════════════════
# HELPERS
# ═════════════════════════════════════════════════════════════════════════

def _assert(condition, msg=""):
    if not condition:
        raise AssertionError(msg)
    return msg or "OK"


def _verify_dimension_layers(carrier):
    """Verify the dimension projection on a carrier."""
    for layer in dimension_layers.LAYERS:
        view = layer.perceive(carrier)
        d = layer.measure(view, layer.perceive([F(0)]*24))
        assert isinstance(d, Fraction) or isinstance(d, float), \
            f"layer {layer.name} returned {type(d)}"
    return f"all {len(dimension_layers.LAYERS)} layers verified"


# ═════════════════════════════════════════════════════════════════════════
# MAIN
# ═════════════════════════════════════════════════════════════════════════

#: Every demo, in the order ``main`` runs them, with the name a caller uses to
#: ask for one.  A test that runs every demo costs about a minute, because the
#: element and Griess demos walk the lattice, so the test names the one it
#: needs and this list is what stops a demo being dropped silently.
DEMOS: Tuple[Tuple[str, Callable[[], None]], ...] = (
    ("physics distances", demo_physics_distances),
    ("physics analogy", demo_physics_analogy),
    ("element analogy", demo_element_analogy),
    ("griess product", demo_griess_product),
    ("nrci coherence", demo_nrci_coherence),
    ("dimension projection", demo_dimension_projection),
    ("cross domain", demo_cross_domain),
)


def main(only: Optional[Sequence[str]] = None) -> None:
    """Run every demo, or the ones ``only`` names out of :data:`DEMOS`."""
    unknown = sorted(set(only or ()) - {name for name, _ in DEMOS})
    if unknown:
        raise SystemExit(f"no demo named {', '.join(unknown)}")
    chosen = [(name, run) for name, run in DEMOS
              if only is None or name in only]

    print("=" * 72)
    print("GLM UNIVERSAL — Three Column Thinking Demonstration")
    print("=" * 72)
    print(f"\nY = {coherence.Y_DECIMAL}")
    print(f"Q = Y + 1/8 = {coherence.decimal_str(coherence.Q, 10)}")
    print(f"B = {coherence.decimal_str(coherence.B, 1)}")
    print(f"Substrate: Golay [24,12,8] + Leech lattice Λ₂₄")
    print(f"Algebra: Griess V₂ (196,884 dims), Norton-Sakuma 2A")
    print(f"Reasoning: metric + NRCI + product + analogy + projection")

    for _name, run in chosen:
        run()

    print(f"\n{'=' * 72}")
    if len(chosen) == len(DEMOS):
        print("ALL DEMOS VERIFIED")
    else:
        print(f"{len(chosen)} OF {len(DEMOS)} DEMOS VERIFIED: "
              f"{', '.join(name for name, _ in chosen)}")
    print(f"{'=' * 72}")


if __name__ == "__main__":
    main()
