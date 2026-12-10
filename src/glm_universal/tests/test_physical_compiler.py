"""Tests for the cent compiler on the answering path.

*Created 10 December 2026 (the cent round: `reasoning/physical_compiler` and
`tool compile`, with the bar of `studies/CENT_COMPILER_STUDY.md` §2 declared
before the measurement).*
"""
from __future__ import annotations

import json

import pytest

from glm_universal.reasoning import physical_compiler as pc

FORMULA = "velocity = (2 * energy / mass)^(1/2)"


@pytest.fixture(scope="module")
def answer():
    return pc.explain(FORMULA)


def test_the_steps_end_at_the_target(answer):
    assert answer["target"] == "velocity"
    assert answer["steps"].rstrip().endswith("-> velocity")
    assert answer["step_count"] == 3
    assert answer["atomic"] + answer["composite"] == answer["step_count"]


def test_the_implementations_are_counted_and_ranked(answer):
    assert answer["implementations"] >= 1
    assert answer["delta_sigma"] <= answer["implementations"]
    assert answer["top"]["rank"] == 1
    assert answer["top"]["cost"] is not None


def test_the_netlist_is_real(answer):
    net = answer["netlist"]
    assert net["lines"] > 0
    assert net["elements"] > 0
    assert net["ends_with_end"] is True
    assert ".END" in net["text"]


def test_the_certificate_travels_with_its_gaps(answer):
    certificate = answer["certificate"]
    assert certificate["checks"]
    assert set(certificate["gaps"]) == {
        name for name, status in certificate["checks"] if status != "pass"}


def test_the_boundary_is_stated(answer):
    assert answer["boundary"]["status"] == "not-fabricated"
    assert "declared" in answer["boundary"]["claim"]


def test_an_unknown_quantity_is_refused_by_the_guard():
    with pytest.raises(pc.CompilerRefusal) as refusal:
        pc.explain("velocity = (2 * energy / nonsense)^(1/2)")
    assert "not a quantity the GLM knows" in str(refusal.value)
    assert pc.unknown_symbols("force = mass * made_up_thing") == ("made_up_thing",)
    assert pc.unknown_symbols("y = sqrt(5)") == ()


def test_a_malformed_formula_is_refused_with_the_compilers_reason():
    with pytest.raises(pc.CompilerRefusal) as refusal:
        pc.explain("not a formula")
    assert "parse" in str(refusal.value)


def test_the_report_holds_its_marks_and_is_json_clean():
    report = pc.compile_report()
    assert report["compiled"] == len(report["formulas"])
    assert report["ends_at_target"] == len(report["formulas"])
    assert report["cheapest_first"] == len(report["formulas"])
    assert report["netlist_real"] == len(report["formulas"])
    assert report["deterministic"] == 1
    assert report["guarded"] == 2
    assert report["gaps_carried"] == len(report["formulas"])
    #  C4 is the mark the compiler cannot meet here: its own certificate is
    #  partial on the square-root formula, and the study records that.
    assert report["marks"]["C4"] is False
    assert report["certificate_clean"] == len(report["formulas"]) - 1
    text = json.dumps(report, default=str)
    assert isinstance(json.loads(text), dict)


def test_the_tool_answers_refuses_and_routes():
    from glm_universal.runtime import toolbox
    answer = toolbox.run_tool(f"tool compile {FORMULA}")
    assert answer.ok and "the steps are" in answer.text
    assert answer.figures["target"] == "velocity"
    assert answer.figures["netlist_elements"] > 0
    census = toolbox.run_tool("tool compile")
    assert census.ok and "declared formulas compiled" in census.text
    refused = toolbox.run_tool("tool compile velocity = (2 * energy / nonsense)^(1/2)")
    assert not refused.ok and "not a quantity the GLM knows" in refused.text
    assert toolbox.phrase_tool(f"compile {FORMULA}") == f"tool compile {FORMULA}"
