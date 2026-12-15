"""The item's declared fabrication geometry, held where it stands (§14).

`fabrication_plan.py` derives generic land patterns, a four-layer stackup, a
fixed escape/bus router, lumped parasitics and a single-node thermal model from
a reference plan, then re-measures the geometry against declared rules.  This
file holds marks PC4 and PC5, declared in §14 before the take.  Created
14 December 2026 (Phase 268).
"""

import argparse
from fractions import Fraction

import pytest

from glm_universal import constants as C
from glm_universal.reasoning import fabrication_plan as fp
from glm_universal.reasoning import physical_plan as pp
from glm_universal import tools


def _loop():
    return fp.build_fabrication(pp.build_physical("delta-sigma"))


def test_every_multi_pin_net_is_routed_and_a_dropped_one_is_caught():
    """PC4: one routed net per multi-pin net; a single-pin net is named."""
    loop = _loop()
    roots = fp.build_fabrication(pp.build_physical("sqrt-log"))
    assert loop.passed and roots.passed
    assert loop.status == "drc-pass"
    routed = [item for item in loop.checks if item.name == "Net routability"]
    assert routed and routed[0].status == "pass"
    assert "ref" in loop.unrouted
    assert len(loop.parasitics) == len({t.net for t in loop.traces})
    # Dropping one net's copper fails the routability rule, so the check can fail.
    dropped = tuple(t for t in loop.traces if t.net != loop.parasitics[0].net)
    broken = fp.drc(loop.physical, loop.footprints, dropped, loop.vias,
                    loop.unrouted, loop.width, loop.height, loop.rules)
    assert next(item.status for item in broken
                if item.name == "Net routability") == "gap"
    assert fp.check()["marks"]["PC4"] is True


def test_the_design_rules_are_independent_and_can_fail():
    """PC5: exact values against declared rules; a planted rule fails by name."""
    loop = _loop()
    roots = fp.build_fabrication(pp.build_physical("sqrt-log"))
    assert all(item.passed for item in loop.checks)
    assert all(item.passed for item in roots.checks)
    tight = fp.build_fabrication(pp.build_physical("delta-sigma"),
                                 fp.Rules(min_clearance=Fraction(100)))
    clearance = next(item for item in tight.checks
                     if item.name == "Copper clearance")
    assert clearance.status == "gap" and clearance.value < clearance.limit
    hot = fp.build_fabrication(pp.build_physical("delta-sigma"),
                               fp.Rules(ambient_temperature=Fraction(398)))
    junction = next(item for item in hot.checks
                    if item.name == "Junction temperature")
    assert junction.status == "gap"
    # The lumped formulas are the declared ones, computed exactly.
    net = loop.parasitics[0]
    assert net.resistance == (
        C.COPPER_RESISTIVITY * net.length
        / (loop.rules.trace_width * C.COPPER_THICKNESS_MM))
    assert net.capacitance == (
        C.EPSILON_0 * C.FR4_RELATIVE_PERMITTIVITY * loop.rules.trace_width
        * net.length / (1000 * C.DIELECTRIC_THICKNESS_MM))
    assert net.inductance == C.INDUCTANCE_PER_MM * net.length
    assert all(via.annular_ring == Fraction(3, 20) for via in loop.vias)
    assert loop.stackup.total_thickness == 4 * C.COPPER_THICKNESS_MM + 3 * C.DIELECTRIC_THICKNESS_MM
    # A rule that contradicts another is refused, not used.
    with pytest.raises(fp.FabricationError):
        fp.Rules(trace_width=Fraction(1, 10))
    with pytest.raises(fp.FabricationError):
        fp.Rules(drill=Fraction(3, 5))
    assert fp.check()["marks"]["PC5"] is True
    assert fp.check()["met"] == 2


def test_the_tool_reads_the_marks_and_derives_the_geometry():
    """The front door: `tools fabrication-plan` measures and derives."""
    assert tools._fabrication_plan(argparse.Namespace(
        check=True, json=False, route="delta-sigma", input="1/2")) == 0
    assert tools._fabrication_plan(argparse.Namespace(
        check=False, json=False, route="sqrt-log", input="2")) == 0
