"""The item's machine template, held where it stands (§13 of CENT_WHEELS).

`machine_composition.py` wraps one exact route in the item's whole-machine
template: nine required roles, the route's own roles executed, the rest declared
with a named gap, and the core grade chosen by the tree's own enclosure widths.
This file holds marks MB1 and MB2, declared in §13 before the take.  Created
14 December 2026 (Phase 267).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import machine_composition as mc
from glm_universal import tools


def test_a_route_machine_declares_every_role_and_executes_only_its_own():
    """MB1: nine roles, two executed, the rest named; a planted one is named."""
    got = mc.build_route_machine("delta-sigma")
    cover = got["coverage"]
    assert cover["total"] == 9 and cover["complete"] is True
    assert cover["present_roles"] == cover["required_roles"]
    assert cover["executed_roles"] == ["route primitive", "route output"]
    assert cover["executed"] == 2 and cover["declared"] == 7
    assert got["ok"] is True and got["status"] == "executable-route-core"
    assert len(got["gaps"]) >= 3
    assert any("declared, not simulated" in gap for gap in got["gaps"])
    # The load boundary is the only part the domain moves.
    mechanical = mc.build_route_machine("delta-sigma", load_domain="mechanical")
    assert mechanical["coverage"]["required_roles"] != cover["required_roles"]
    assert mechanical["coverage"]["required_roles"][-2:] == [
        "load transducer", "mechanical load / actuator"]
    # A dropped role is named missing, not counted.
    dropped = [mc.Stage(role, kind, "declared")
               for role, kind in mc.required_roles("analog")
               if role != "master clock"]
    planted = mc.coverage(dropped, mc.required_roles("analog"))
    assert planted["missing_roles"] == ["master clock"]
    assert planted["complete"] is False
    duplicated = mc.coverage(
        dropped + [mc.Stage("master clock", "timing", "declared"),
                   mc.Stage("source", "source", "declared")],
        mc.required_roles("analog"))
    assert duplicated["duplicate_roles"] == ["source"]
    assert duplicated["complete"] is False
    assert mc.check()["marks"]["MB1"] is True


def test_a_fluid_load_is_not_read_as_mechanical():
    """FL1: the load domain is data; fluid keeps its name, roles and transducers."""
    fluid = mc.build_route_machine("delta-sigma", load_domain="fluid")
    mechanical = mc.build_route_machine("delta-sigma", load_domain="mechanical")
    assert fluid["load_requested"] == "fluid"
    assert fluid["load_domain"] == "fluidics"
    assert fluid["coverage"]["required_roles"][-2:] == [
        "load transducer", "fluidics load / actuator"]
    assert (fluid["coverage"]["required_roles"]
            != mechanical["coverage"]["required_roles"])
    assert fluid["load_boundary"]["transducers"] == (
        "Electro-Hydrodynamic (Piezoresistive & Peristaltic Pump)",
        "Paynter effort-flow (impedance convention)")
    assert mechanical["load_domain"] == "mechanical"
    assert any("fluidics load boundary" in gap for gap in fluid["gaps"])
    # Every declared domain is a row; an undeclared one is refused by name.
    assert set(mc.LOAD_DOMAINS) == {"electrical", "mechanical", "fluidics",
                                    "audio"}
    for alias, domain in mc.LOAD_ALIASES.items():
        assert mc.load_boundary(alias)["domain"] == domain
    try:
        mc.required_roles("pneumatic")
    except ValueError as exc:
        assert "pneumatic" in str(exc) and "fluidics" in str(exc)
    else:  # pragma: no cover - the refusal is the point
        raise AssertionError("an undeclared load domain was accepted")
    assert mc.check()["marks"]["FL1"] is True
    assert mc.check()["met"] == 3


def test_the_core_grade_is_chosen_by_the_trees_own_widths():
    """MB2: the smallest grade that meets the tolerance, or a named refusal."""
    loose = mc.select_grade(Fraction(1, 10))
    assert loose["selected"] == 8 and loose["refused"] is False
    strict = mc.select_grade(Fraction(1, 10 ** 40))
    assert strict["refused"] is True and strict["selected"] is None
    assert "no declared grade" in strict["reason"]
    # The widths are the exact boxes, not a float estimate.
    widths = dict(loose["widths"])
    assert widths[8] == Fraction(1, 256) and widths[64] == Fraction(1, 2 ** 64)
    assert all(widths[later] < widths[earlier]
               for earlier, later in zip(mc.GRADES, mc.GRADES[1:]))
    roots = mc.build_route_machine("sqrt-log", tolerance=Fraction(1, 10 ** 7))
    assert roots["precision"] == 32 and roots["ok"] is True
    assert roots["selection"]["selected"] == 32
    tight = mc.build_route_machine("sqrt-log", tolerance=Fraction(1, 10 ** 40))
    assert tight["precision"] is None and tight["ok"] is False
    assert any("no declared grade" in gap for gap in tight["gaps"])
    assert mc.check()["marks"]["MB2"] is True


def test_the_tool_reads_the_marks_and_builds_a_machine():
    """The front door: `tools machine-compose` measures and builds."""
    assert tools._machine_compose(argparse.Namespace(
        check=True, json=False, route="delta-sigma", load_domain="analog",
        tolerance="1/1000")) == 0
    assert tools._machine_compose(argparse.Namespace(
        check=False, json=False, route="sqrt-log", load_domain="analog",
        tolerance="1/1000")) == 0
    assert tools._machine_compose(argparse.Namespace(
        check=False, json=False, route="sqrt-log", load_domain="analog",
        tolerance="1/100000000000000000000000")) == 1
