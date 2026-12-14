"""The item's reference netlist and floorplan, held where it stands (§14).

`physical_plan.py` maps the exact design point onto a declared reference
topology, renders a SPICE-shaped deck from the exact values and lays the stages
out on a declared grid.  This file holds marks PC1 to PC3, declared in §14
before the take.  Created 14 December 2026 (Phase 268).
"""

import argparse
from fractions import Fraction

import pytest

from glm_universal.reasoning import physical_plan as pp
from glm_universal import tools


def test_the_parts_are_the_declared_rows_and_a_planted_part_is_named():
    """PC1: the parts are the declared rows; a planted one is named, not counted."""
    loop = pp.build_physical("delta-sigma")
    roots = pp.build_physical("sqrt-log")
    assert [part.ref for part in loop.parts] == [
        "VIN", "RIN", "CINT", "EINT", "VTH", "VOFF", "BQ", "VREF", "RFB", "BFB"]
    assert [part.ref for part in roots.parts] == [
        "VIN", "RIN", "BLOG", "EDIV", "BANTI", "ROUT"]
    assert len({part.ref for part in loop.parts}) == 10
    assert all(part.role in pp.STAGES["delta-sigma"] for part in loop.parts)
    assert all(part.role in pp.STAGES["sqrt-log"] for part in roots.parts)
    assert [block.stage for block in loop.layout.blocks] == [
        "input", "integrator", "quantizer", "feedback"]
    assert all(block.parts for block in loop.layout.blocks)
    # A part with no stage role is named, and the fault names it.
    planted = list(loop.parts) + [pp.Part("X1", "resistor", ("a", "b"),
                                         "nowhere", Fraction(1), "ohm")]
    assert pp.structure_gaps(planted, pp.STAGES["delta-sigma"]) == [
        "parts with no stage role: ['nowhere']"]
    assert pp.structure_gaps(loop.parts, pp.STAGES["delta-sigma"]) == []
    # A float, an undeclared kind and an undeclared route are refused by name.
    with pytest.raises(pp.PlanError):
        pp.Part("X2", "resistor", ("a", "b"), "integrator", 1.5, "ohm")
    with pytest.raises(pp.PlanError) as kind:
        pp.Part("X3", "inductor", ("a", "b"), "integrator", Fraction(1), "H")
    assert "inductor" in str(kind.value)
    with pytest.raises(pp.PlanError) as route:
        pp.build_physical("sqrt-feedback")
    assert "sqrt-feedback" in str(route.value)
    assert pp.check()["marks"]["PC1"] is True


def test_every_numeric_field_is_a_truncated_rendering_of_its_value():
    """PC2: the deck is a rendering, never a second source for a number."""
    loop = pp.build_physical("delta-sigma")
    roots = pp.build_physical("sqrt-log")
    rendered = 0
    for part in list(loop.parts) + list(roots.parts):
        if part.value is None:
            continue
        rendered += 1
        text = part.value_text
        assert "e" not in text.lower() and "/" not in text
        assert abs(Fraction(text) - part.value) < Fraction(1, 10 ** 15)
        assert text in part.spice_line()
    assert rendered == 12
    # The declared numbers reach the deck unchanged, in decimal.
    assert "RIN in sum 100000.000000000000000" in loop.spice
    assert "CINT sum int 0.000000001000000" in loop.spice
    assert "VTH thr 0 DC 0.500000000000000" in loop.spice
    assert "VIN in 0 DC 0.500000000000000" in loop.spice
    assert "BFB fb 0 V=IF(V(level)>0.5,V(ref),0)" in loop.spice
    assert loop.spice.rstrip().endswith(".END")
    assert roots.spice.rstrip().endswith(".END")
    # A value that is not an exact rational cannot reach a deck at all.
    with pytest.raises(pp.PlanError):
        pp.Part("X4", "capacitor", ("a", "b"), "integrator", 1.5, "F")
    assert pp.check()["marks"]["PC2"] is True


def test_the_runs_numbers_reach_the_parts_and_geometry_is_not_claimed():
    """PC3: the run maps onto the parts; fabrication stays a named gap."""
    loop = pp.build_physical("delta-sigma", input_value=Fraction(5, 8))
    roots = pp.build_physical("sqrt-log", input_value=Fraction(2))
    assert loop.metrics["V_int_peak"] == (
        pp.DEVICE["delta-sigma"]["V_ref"] * loop.metrics["peak"])
    assert loop.metrics["V_int_peak"] <= loop.metrics["V_int_limit"]
    assert loop.parts[0].value == Fraction(5, 8)  # VIN = V_ref * x
    lo, hi = roots.metrics["root_lo"], roots.metrics["root_hi"]
    assert lo * lo <= roots.metrics["input"] <= hi * hi
    assert roots.parts[0].value == Fraction(2)
    geometry = [row for row in loop.checks
                if row["name"] == "Fabrication geometry"]
    assert len(geometry) == 1 and geometry[0]["status"] == "gap"
    assert any("not millimetres" in gap for gap in loop.gaps)
    assert loop.status == "reference topology; gaps named"
    assert pp.check()["marks"]["PC3"] is True


def test_the_tool_reads_the_marks_and_emits_a_plan():
    """The front door: `tools physical-plan` measures and emits."""
    assert tools._physical_plan(argparse.Namespace(
        check=True, json=False, route="delta-sigma", input="1/2", samples=16,
        precision=16)) == 0
    assert tools._physical_plan(argparse.Namespace(
        check=False, json=False, route="sqrt-log", input="2", samples=16,
        precision=16)) == 0
