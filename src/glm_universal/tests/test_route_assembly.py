"""The item's exact route layer, held where it stands (§11 of CENT_WHEELS).

`assembly.py` builds a checked route from typed component contracts, runs it on
exact rationals, audits its topology and lowers it to a typed graph.  This file
holds the two routes this tree can carry -- the first-order delta-sigma loop and
the log-domain square root -- and the five marks declared in §11 before the
take.  Created 13 December 2026 (Phase 265).
"""

import argparse
from fractions import Fraction

from glm_universal.reasoning import route_assembly as ra
from glm_universal import tools


def test_the_loop_tracks_its_input_and_a_short_limit_fails_the_run():
    """AB1: four inputs track within one quantum; a tight limit reports failure."""
    got = ra.check()
    assert got["marks"]["AB1"] is True
    for x, mean, error, peak, passed in got["tracked"]:
        assert passed, (x, mean, error, peak)
        assert abs(error) <= Fraction(1)
        assert peak <= 8
    range_ok, peak, passed = got["tight"]
    assert range_ok is False and passed is False
    assert peak > Fraction(1, 4)


def test_every_declared_topoology_defect_is_named_and_both_routes_are_clean():
    """AB2: six defect classes caught by their own name; the real routes pass."""
    got = ra.check()
    assert got["marks"]["AB2"] is True
    assert set(got["defects"]) == {"duplicate-role", "arity", "parameter",
                                   "unproduced", "missing-output",
                                   "two-producers"}
    assert "unique component roles" in got["defects"]["duplicate-role"]
    assert "contract port coverage" in got["defects"]["arity"]
    assert "contract parameter coverage" in got["defects"]["parameter"]
    assert "instruction wires" in got["defects"]["unproduced"]
    assert "output wires" in got["defects"]["missing-output"]
    assert "single producer per wire" in got["defects"]["two-producers"]
    assert ra.audit(ra.delta_sigma_route())["status"] == "pass"
    assert ra.audit(ra.sqrt_route())["status"] == "pass"


def test_the_graph_has_one_edge_per_binding_and_one_feedback_edge():
    """AB3: bindings and edges agree; only the loop is stateful."""
    got = ra.check()
    assert got["marks"]["AB3"] is True
    assert got["loop"] == {"nodes": 6, "component_nodes": 3, "glue_nodes": 3,
                           "edges": 12, "feedback_edges": 1,
                           "loop": "stateful"}
    assert got["root"]["nodes"] == 3 and got["root"]["edges"] == 6
    assert got["root"]["loop"] == "none" and got["root"]["passed"] is True
    assert got["root"]["width"] < Fraction(1, 1000)
    graph = ra.typed_graph(ra.delta_sigma_route())
    inner = [edge for edge in graph["edges"]
             if not edge["to"].startswith("output:")]
    assert len(inner) == graph["bindings"]


def test_the_physical_ingredients_are_the_declared_three_and_glue_is_glue():
    """AB4: accum, quantize and delay are physical; neg, sum and sat are not."""
    got = ra.check()
    assert got["marks"]["AB4"] is True
    loop = ra.delta_sigma_route()
    assert {c.op for c in loop.components} == {"accum", "quantize", "delay"}
    for op in ra.GLUE_OPS:
        assert op not in ra.CONTRACTS
    for component in loop.components:
        assert component.contract.law and component.contract.material
    graph = ra.typed_graph(loop)
    glue = [node for node in graph["nodes"]
            if node["lowering"]["kind"] == "exact-core"]
    assert {node["op"] for node in glue} == {"neg", "sum", "sat"}
    assert all(node["lowering"]["material"] is None for node in glue)


def test_the_audit_and_graph_are_general_and_the_root_enclosure_holds():
    """AB5: the square-root route passes the same audit; a coarse grade fails."""
    got = ra.check()
    assert got["marks"]["AB5"] is True
    fine = ra.sqrt_route(precision=64, tolerance=Fraction(1, 1000))
    coarse = ra.sqrt_route(precision=8, tolerance=Fraction(1, 10 ** 12))
    assert ra._root_run(fine)["passed"] is True
    assert ra._root_run(coarse)["passed"] is False
    assert ra._root_run(fine)["width"] < ra._root_run(coarse)["width"]


def test_the_guards_refuse_rather_than_weaken_the_target():
    """Inputs and parameters outside their declared range are refused."""
    for kwargs in ({"quantum": 0}, {"full_scale": -1}, {"quantum": 2},
                   {"quantum": Fraction(2, 3)}, {"integrator_limit": 0}):
        try:
            ra.delta_sigma_route(**kwargs)
        except ra.RouteError:
            continue
        raise AssertionError(f"{kwargs} was accepted")
    try:
        ra.sqrt_route(precision=65)
    except ra.RouteError:
        pass
    else:
        raise AssertionError("precision 65 was accepted")
    loop = ra.delta_sigma_route()
    for bad in (Fraction(-1, 2), Fraction(2)):
        try:
            ra.run_route(loop, bad, 4)
        except ra.RouteError:
            continue
        raise AssertionError(f"input {bad} was accepted")
    try:
        ra.run_route(loop, Fraction(1, 2), 0)
    except ra.RouteError:
        pass
    else:
        raise AssertionError("zero samples was accepted")


def test_the_bitstream_is_a_bitstream_only_for_a_one_bit_route():
    """The 1-bit route gives 0/1 codes; three levels do not pretend to."""
    bit = ra.run_route(ra.delta_sigma_route(), Fraction(5, 8), 16)
    assert set(bit.bitstream) <= {0, 1} and len(bit.bitstream) == 16
    three = ra.run_route(ra.delta_sigma_route(quantum=Fraction(1, 3)), Fraction(1, 2), 8)
    assert three.bitstream in ((), (0, 1, 2, 3))


def test_the_tool_reports_the_marks_before_its_figures():
    """The front door: `tools route-assembly` reads the marks and exits 0."""
    assert tools._route_assembly(argparse.Namespace(json=False)) == 0
