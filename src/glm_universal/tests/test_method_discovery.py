"""The item's discovery front end, held where it stands (§12 of CENT_WHEELS).

`method_discovery.py` reads a problem statement as goals, then offers candidates
from this tree's declared inventory only -- exact contracts, exact cores,
declared routes and wheel text -- with coverage and evidence kept apart.  This
file holds mark AC5, declared in §12 before the take.  Created 14 December 2026
(Phase 266).
"""

import argparse

from glm_universal.reasoning import method_discovery as md
from glm_universal import tools


def test_a_square_root_gets_the_core_the_route_and_a_named_material_gap():
    """AC5 (a): the evidence rows say what is shown and what is not."""
    payload = md.discover("compute a square root")
    assert payload["matched"] is True
    sqrt = next(method for method in payload["methods"]
                if method["primitive"] == "sqrt")
    rows = {row["kind"]: row for row in sqrt["evidence"]}
    assert rows["exact core"]["status"] == "pass"
    assert "sqrt_q" in rows["exact core"]["detail"]
    assert rows["route"]["status"] == "pass"
    assert rows["material"]["status"] == "gap"
    assert rows["fabrication"]["status"] == "gap"
    assert sqrt["role"] == "compute"
    assert sqrt["score"] > 0


def test_carrying_an_irrational_gets_a_loop_that_passes_its_own_run():
    """AC5 (b): the route row is the loop's own verdict, not a claim."""
    payload = md.discover("carry an irrational value with an analog method")
    loop = next(method for method in payload["methods"]
                if method["primitive"] == "delta_sigma_modulator")
    route = next(row for row in loop["evidence"] if row["kind"] == "route")
    assert route["status"] == "pass"
    assert "error -3/16" in route["detail"]
    assert loop["role"] == "carry"
    assert "analog/physical" in payload["problem"]["constraints"]


def test_an_unrecognised_problem_invents_nothing():
    """AC5 (c): no goal, no candidate, one named gap."""
    payload = md.discover("make me a sandwich")
    assert payload["matched"] is False
    assert payload["methods"] == []
    assert len(payload["gaps"]) == 1
    assert "compute a square root" in payload["gaps"][0]


def test_an_operation_this_tree_does_not_carry_is_refused_by_name():
    """AC5 (d): packing is named, refused, and gets no candidate."""
    payload = md.discover("pack the parts into a container without overlap")
    assert payload["matched"] is True
    assert payload["methods"] == []
    assert len(payload["gaps"]) == 1
    assert "packing is named and refused" in payload["gaps"][0]
    assert "not in this tree" in payload["gaps"][0]


def test_every_candidate_carries_its_material_and_fabrication_gaps():
    """AC5 (e): no candidate claims a device or a netlist it cannot show."""
    for text in ("compute a square root", "carry an irrational value",
                 "compute an exponential", "divide two lengths"):
        payload = md.discover(text)
        if not payload["matched"]:
            continue
        for method in payload["methods"]:
            kinds = {row["kind"]: row["status"] for row in method["evidence"]}
            assert kinds["fabrication"] == "gap", method["id"]
            assert kinds.get("material") in {"gap", "text only"}, method["id"]
            assert method["gaps"], method["id"]
    got = md.check()
    assert got["marks"]["AC5"] is True
    assert got["fabrication_gap_everywhere"] is True


def test_the_tool_reads_the_mark_and_answers_a_problem():
    """The front door: `tools discover-method` measures AC5 and reads a problem."""
    assert tools._discover_method(argparse.Namespace(
        check=True, json=False, text="", domain=None, limit=20)) == 0
    assert tools._discover_method(argparse.Namespace(
        check=False, json=False, text="compute a square root",
        domain=None, limit=20)) == 0
    assert tools._discover_method(argparse.Namespace(
        check=False, json=False, text="make me a sandwich",
        domain=None, limit=20)) == 1
