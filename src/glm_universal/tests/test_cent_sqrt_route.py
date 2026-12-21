"""Tests for the Phase 420 audit of the cent compiler's sqrt route and handoff.

*Created 21 December 2026 (Phase 420).*

The pre-registered marks are Q1, Q2, Q3, Q4, R1, R2, R3, R4, A1 and I1 in
``studies/CENT_SQRT_ROUTE_STUDY.md``.  This file checks the eight module marks
Q1-R4, exactness, the supplied item snapshot, the side-by-side comparison,
the three-stage exact boundary summary, the tool, its English routes and the
CLI.
"""
from __future__ import annotations

import contextlib
import copy
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import cent_sqrt_route as route
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_the_eight_module_marks_are_met():
    report = route.report()
    assert report["marks"] == {
        "marks": 8,
        "met": ["Q1", "Q2", "Q3", "Q4", "R1", "R2", "R3", "R4"],
        "missed": [],
    }
    assert report["study"] == "CENT_SQRT_ROUTE_STUDY"


def test_the_sqrt_contract_is_settled_in_operation_target_and_registry():
    c = route.report()["contract"]
    assert c["all_checks"] is True
    assert sorted(c["checks"]) == [
        "operation_id_name", "operation_reference", "operation_semantics",
        "operation_signature", "operation_test", "operation_tolerance",
        "registry_interface", "registry_notes", "registry_status_kind",
        "target_declares_sqrt", "target_inputs", "target_law",
        "target_outputs",
    ]
    assert c["operation"] == {
        "id": "sqrt",
        "name": "square root",
        "input_x": "nonnegative rational",
        "output_root": "nonnegative rational or certified enclosure",
        "semantics": "root is the nonnegative value whose square is x.",
        "reference_kind": "exact-interval",
        "reference_expression": "sqrt_q(x)",
        "reference_path": "cent_compiler/interval.py",
        "tolerance": "1/10000",
        "test_id": "sqrt-four",
        "test_input_x": "4",
        "test_expected": "2",
        "test_tolerance": "0",
    }
    assert c["target_interface"]["declares_sqrt"] is True
    assert c["target_interface"]["operations_count"] == 10
    assert c["target_interface"]["input_x"] == "positive exact rational"
    assert c["target_interface"]["input_precision"] == "integer in 1..64"
    assert c["target_interface"]["input_tolerance"] == "positive exact rational"
    assert c["target_interface"]["output_root"] == "certified rational enclosure"
    assert c["target_interface"]["output_checker"] == (
        "independent sqrt_q enclosure")
    assert c["target_interface"]["output_passed"] == (
        "boolean for overlap and declared width")
    assert c["target_interface"]["law"] == "root = exp((1/2) * log(x))"
    assert c["registry"] == {
        "status": "implemented_tested",
        "kind": "composite",
        "tier": "composite",
        "domain": "x >= 0",
        "inputs": "numeric",
        "output": "interval",
        "params": "precision: int = 64",
        "notes": "exact point interval for rational roots, otherwise certified",
    }


def test_direct_sqrt_transfer_passes_3_of_3_via_log_domain_sqrt():
    t = route.report()["transfer"]
    auto, named = t["auto"], t["named"]
    assert auto["status"] == "pass" and auto["ok"] is True
    assert auto["vectors"] == 3 and auto["passed"] == 3
    assert auto["mechanism"] == "log-domain-sqrt"
    assert auto["candidate_id"] == (
        "sqrt-to-glm-reference-via-log-domain-sqrt")
    assert auto["candidate_mechanism"] == "log-domain-sqrt"
    assert auto["candidate_status"] == "validated"
    assert auto["adapter"] == (
        "cent_compiler/targets/glm.py:log_domain_sqrt")
    assert auto["entrypoint"] == "log_domain_sqrt"
    assert auto["operation_kind"] == "certified_enclosure"
    assert auto["checks_total"] == 9 and auto["checks_passed"] == 9
    assert auto["certificate_status"] == "partial"
    assert named["status"] == "pass"
    assert named["vectors"] == 3 and named["passed"] == 3
    assert named["mechanism"] == "log-domain-sqrt"
    assert named["candidate_id"] == auto["candidate_id"]
    assert named["adapter"] == auto["adapter"]
    assert named["checks_total"] == 9 and named["checks_passed"] == 9
    rows = auto["fixed_vectors"]
    assert [(row["id"], row["input"], row["tolerance"], row["passed"],
             row["exact"]) for row in rows] == [
        ("sqrt-two", "2/1", "1/10000", True, True),
        ("sqrt-half", "1/2", "1/10000", True, True),
        ("sqrt-nine", "9/1", "1/10000", True, True),
    ]
    assert all(row["overlap"] and row["brackets_sqrt"] for row in rows)
    assert all(row["target"]["width"] == row["source"]["width"] for row in rows)
    assert t["all_checks"] is True and t["result_all_checks"] is True


def test_the_compile_sqrt_stage_is_a_gap_and_boundaries_are_unresolved():
    v = route.report()["compile"]
    assert v["formula"] == route.VELOCITY_FORMULA
    assert v["compile_transfer_status"] == "partial"
    assert v["output_certificate_status"] == "partial"
    assert v["failed_checks"] == [
        "validated transfer handoff", "stage boundary contracts"]
    assert v["stages_order"] == ["scale", "div", "sqrt"]
    assert v["stages_statuses"] == ["gap", "pass", "gap"]
    assert v["stages_total"] == 3 and v["stages_passed"] == 1
    assert v["stage_scale"]["index"] == 1
    assert v["stage_scale"]["inputs"] == ["energy"]
    assert v["stage_scale"]["output"] == "_scale1"
    assert v["stage_scale"]["factor"] == "2/1"
    assert v["stage_scale"]["status"] == "gap"
    assert v["stage_scale"]["operation"] is None
    assert v["stage_scale"]["interface"] is None
    assert v["stage_scale"]["reason"] == (
        "no declared log-domain transfer adapter for primitive 'scale'")
    assert v["stage_div"]["index"] == 2
    assert v["stage_div"]["inputs"] == ["_scale1", "mass"]
    assert v["stage_div"]["output"] == "_div2"
    assert v["stage_div"]["status"] == "pass"
    assert v["stage_div"]["operation"] == "div"
    assert v["stage_div"]["mechanism"] == "log-domain-arithmetic"
    assert v["stage_div"]["vectors"] == 3
    assert v["stage_div"]["passed"] == 3
    assert v["stage_div"]["interface"]["operation"] == "div"
    assert v["stage_sqrt"] == {
        "index": 3,
        "primitive": "sqrt",
        "inputs": ["_div2"],
        "output": "velocity",
        "interface": None,
        "status": "gap",
        "operation": None,
        "mechanism": None,
        "reason": "no declared log-domain transfer adapter for primitive 'sqrt'",
        "vectors": 0,
        "passed": 0,
        "certificate_status": None,
    }
    assert v["boundaries"] == [
        {"from_stage": 1, "to_stage": 2, "wire": "_scale1",
         "status": "unresolved", "reason": "no declared stage interface for scale"},
        {"from_stage": 2, "to_stage": 3, "wire": "_div2",
         "status": "unresolved", "reason": "no declared stage interface for sqrt"},
    ]
    assert v["boundaries_total"] == 2
    assert v["boundaries_unresolved"] == 2
    assert v["boundaries_compatible"] == 0
    assert v["boundaries_incompatible"] == 0
    assert v["composition_validated"] is False
    assert v["composition_reason"] == (
        "1/3 stage(s) have validated handoffs; composition is not certified")
    assert v["all_checks"] is True and v["result_all_checks"] is True


def test_scale_side_by_side_is_settled_refused_and_derived_exactly():
    side = route.report()["side_by_side"]
    scale = side["scale"]
    assert scale["rule"] == "scale(x, k) = mult(x, k)"
    assert scale["declaration_files"] == 6
    assert scale["declarations_all_checks"] is True
    assert scale["registry_status"] == "implemented_tested"
    assert scale["transfer_refused"] is True
    assert "unknown operation contract 'scale'" in scale["transfer_reason"]
    assert scale["known_transfer_count"] == 10
    assert scale["has_adapter"] is False
    assert scale["fixed_vectors"] == 5
    assert scale["fixed_vectors_passed"] == 5
    assert scale["all_exact"] is True
    assert scale["negative_zero_fraction_covered"] is True
    assert scale["velocity_sample"]["result"] == "3/2"
    sqrt = side["sqrt"]
    assert sqrt["contract_settled"] is True
    assert sqrt["operation_domain"] == "nonnegative rational"
    assert sqrt["target_input"] == "positive exact rational"
    assert sqrt["tolerance"] == "1/10000"
    assert sqrt["transfer_status"] == "pass"
    assert sqrt["fixed_vectors"] == 3 and sqrt["fixed_vectors_passed"] == 3
    assert sqrt["mechanism"] == "log-domain-sqrt"
    assert sqrt["adapter"] == (
        "cent_compiler/targets/glm.py:log_domain_sqrt")
    assert sqrt["checks_passed"] == 9 and sqrt["checks_total"] == 9
    assert sqrt["certificate_status"] == "partial"
    assert sqrt["compile_stage_status"] == "gap"
    assert sqrt["boundary_status"] == "unresolved"
    assert sqrt["boundary_reason"] == "no declared stage interface for sqrt"
    assert len(side["barriers"]) == 2
    assert "scale: meaning settled in 6 declarations" in side["barriers"][0]
    assert "sqrt: operation contract and log-domain-sqrt adapter" in side["barriers"][1]
    assert side["all_checks"] is True


def test_the_three_stage_exact_boundary_summary_has_the_exact_chain():
    b = route.report()["boundaries"]
    assert [(row["stage"], row["index"], row["status"], row["output"],
             row["vectors"], row["passed"]) for row in b["stages"]] == [
        ("scale", 1, "gap", "_scale1", 0, 0),
        ("div", 2, "pass", "_div2", 3, 3),
        ("sqrt", 3, "gap", "velocity", 0, 0),
    ]
    assert [row["exact_sample"] for row in b["stages"]] == [
        "3/4 * 2/1 = 3/2",
        "3/2 / 3/8 = 4/1",
        "sqrt(4/1) = 2/1",
    ]
    assert b["sample"] == {
        "energy": "3/4",
        "mass": "3/8",
        "scale_factor": "2/1",
        "scale_route": "scale(x, k) = mult(x, k)",
        "after_scale": "3/2",
        "after_scale_expected": "3/2",
        "div_operation": "scale_value / mass",
        "after_div": "4/1",
        "after_div_expected": "4/1",
        "sqrt_operation": "exact rational square root of after_div",
        "after_sqrt": "2/1",
        "after_sqrt_expected": "2/1",
        "note": "exact rational boundary sample, not a composed compiler execution",
    }
    handoff = b["handoff"]
    assert handoff["owner"]["commands"] == [
        "scripts/rebuild_lean.sh",
        "intake confirm-build cent_compiler_v12",
    ]
    assert handoff["compiler_wiring"]["optional"] is True
    assert len(handoff["compiler_wiring"]["tasks"]) == 3
    assert "stage interface for scale at boundary 1 -> 2" in (
        handoff["compiler_wiring"]["tasks"][0])
    assert "sqrt-to-glm-reference-via-log-domain-sqrt" in (
        handoff["compiler_wiring"]["tasks"][1])
    assert "cent_compiler/targets/glm.py:log_domain_sqrt" in (
        handoff["compiler_wiring"]["tasks"][1])
    assert "scale(x, k) = mult(x, k)" in (
        handoff["compiler_wiring"]["tasks"][2])
    assert handoff["supplied_edit"] is False
    assert handoff["new_lean_obligations"] == 0
    assert handoff["item_stage"] == "lean_written"
    assert b["all_checks"] is True and b["result_all_checks"] is True


def test_the_boundary_control_fails_on_a_wrong_stage_or_wire():
    report = route.report()
    bad_stage = copy.deepcopy(report["compile"])
    bad_stage["stage_sqrt"]["status"] = "pass"
    bad = route._boundaries_view(
        bad_stage, report["scale"], report["transfer"])
    assert bad["all_checks"] is False
    assert bad["checks"]["three_stage_rows"] is False
    bad_wire = copy.deepcopy(report["compile"])
    bad_wire["boundaries"][1]["wire"] = "_scale1"
    bad = route._boundaries_view(
        bad_wire, report["scale"], report["transfer"])
    assert bad["all_checks"] is False
    assert bad["checks"]["boundaries_link_stages"] is False


def test_the_limits_record_positive_target_domain_zero_gap_and_no_edit():
    r = route.report()
    limits = r["limits"]
    assert limits["supplied_unchanged"] is True
    assert limits["item_matches_expected"] is True
    assert limits["no_supplied_edit"] is True
    assert limits["compile_transfer_status"] == "partial"
    assert limits["compile_certificate_clean"] is False
    assert limits["sqrt_operation_domain"] == "nonnegative rational"
    assert limits["sqrt_target_input"] == "positive exact rational"
    assert limits["sqrt_positive_vs_nonnegative_gap"] is True
    assert limits["sqrt_tolerance"] == "1/10000"
    assert "certified rational enclosures" in limits["sqrt_irrational_roots"]
    assert limits["sqrt_output_certificate_status"] == "partial"
    assert limits["scale_still_refused"] is True
    assert limits["scale_derived_covers_negative_zero"] is True
    assert limits["no_new_lean_obligations"] == 0
    assert limits["lean_verification_claimed"] is False
    assert limits["held_check_run"] is False
    assert limits["measurement_retaken"] is False
    assert limits["item_stage"] == "lean_written"
    assert "scripts/rebuild_lean.sh" in limits["parked"]
    assert "intake confirm-build cent_compiler_v12" in limits["parked"]
    assert limits["all_checks"] is True


def test_no_float_reaches_the_report_and_the_module_has_no_float_site():
    assert exactness.module_float_sites(Path(route.__file__)) == {}
    assert exactness.module_certain_float_divisions(Path(route.__file__)) == ()
    report = route.report()

    def walk(value) -> None:
        assert not isinstance(value, float), value
        if isinstance(value, dict):
            for key, item in value.items():
                walk(key)
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)

    walk(report)


def test_the_supplied_item_is_unchanged():
    report = route.report()
    assert report["supplied_unchanged"] is True
    snap = route.item_snapshot()
    assert report["item"] == snap
    assert snap == route.EXPECTED_ITEM == {
        "files": 343,
        "bytes": 4824833,
        "sha256": (
            "71094ca3ba14a000c317bfef30bcb64f"
            "564692c22f13f7b706c294690e3414d2"),
    }


def test_the_tool_and_english_routes_answer_with_the_marks_first():
    assert phrase_tool("show the compiler sqrt route") == "tool compile sqrt"
    assert phrase_tool("how does the cent compiler handle sqrt") == (
        "tool compile sqrt")
    assert phrase_tool("how is sqrt handled in the cent compiler") == (
        "tool compile sqrt")
    assert phrase_tool("why is sqrt unwired in the compile certificate") == (
        "tool compile sqrt")
    assert tool_named("compile sqrt") is not None
    got = run_tool("tool compile sqrt")
    assert got.ok
    assert got.text.startswith("compile sqrt: marks 8/8 met.")
    assert got.figures["marks"]["missed"] == []
    assert "sqrt has a settled compiler operation contract" in got.text
    assert "3/3 fixed vectors" in got.text
    assert "log-domain-sqrt" in got.text
    assert "Handoff:" in got.text
    assert "no supplied edit or new Lean obligation" in got.text


def test_cli_prints_the_marks_first_and_the_json_parses():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_sqrt(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "Q1  met" in text and "R4  met" in text
    assert "compile velocity:" in text
    assert "exact boundaries: energy 3/4, mass 3/8 -> _scale1 3/2 -> " \
           "_div2 4/1 -> velocity 2/1" in text
    assert "marks met            8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_sqrt(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["figures"]["transfer"]["auto"]["passed"] == 3
    assert payload["figures"]["compile"]["stage_sqrt"]["status"] == "gap"
    assert payload["figures"]["boundaries"]["sample"]["after_sqrt"] == "2/1"


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
