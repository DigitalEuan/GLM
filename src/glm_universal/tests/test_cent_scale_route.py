"""Tests for the Phase 419 audit of the cent compiler's derived scale route.

*Created 21 December 2026 (Phase 419).*

The pre-registered marks are S1, S2, S3, S4, A1 and I1 in
``studies/CENT_SCALE_ROUTE_STUDY.md``.  This file checks the four module
marks S1-S4, exactness, the supplied item snapshot, the tool, its English
routes and the CLI.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

import pytest

from glm_universal import tools
from glm_universal.reasoning import cent_scale_route as route
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_the_four_module_marks_are_met():
    report = route.report()
    assert report["marks"] == {
        "marks": 4, "met": ["S1", "S2", "S3", "S4"], "missed": []}
    assert report["rule"] == "scale(x, k) = mult(x, k)"


def test_the_compiler_declarations_settle_scale_in_six_files():
    d = route.report()["declarations"]
    assert d["files_checked"] == 6
    assert d["all_checks"] is True
    assert sorted(d["checks"]) == [
        "capability_status",
        "discovery_basis",
        "evaluator_multiply",
        "grammar_constant_divide",
        "grammar_constant_multiply",
        "material_interface",
        "program_arity",
        "program_parameter",
        "vocabulary_contract",
    ]
    assert d["scale_contract"] == {
        "status": "implemented_tested",
        "kind": "atomic",
        "tier": "classical",
        "inputs": "numeric",
        "output": "numeric",
        "params": "factor: rational",
        "domain": "explicit rational factor (no implied 1/2)",
    }


def test_the_gap_is_a_lookup_adapter_omission_not_a_meaning_gap():
    t = route.report()["transfer"]
    assert t["scale_refused"] is True
    assert "unknown operation contract 'scale'" in t["scale_reason"]
    assert t["known_transfer_count"] == 10
    assert t["known_transfer_operations"] == [
        "difference", "div", "exp", "log", "mult", "quantized_carry",
        "reciprocal", "sign", "sqrt", "sum"]
    assert t["registry_scale_status"] == "implemented_tested"
    assert t["target_has_scale_adapter"] is False
    assert t["mult_status"] == "pass"
    assert t["mult_vectors"] == 3 and t["mult_passed"] == 3
    assert t["mult_mechanism"] == "log-domain-arithmetic"
    assert t["mult_candidate"] == (
        "mult-to-glm-reference-via-log-domain-arithmetic")
    assert t["mult_adapter"] == "cent_compiler/targets/glm.py:log_domain_mult"
    assert t["mult_checks"] == 9 and t["mult_checks_passed"] == 9
    assert t["mult_target_positive_only"] is True
    assert t["mult_target_inputs"]["a"] == "positive exact rational"
    assert t["mult_target_inputs"]["b"] == "positive exact rational"
    assert [(row["id"], row["product"], row["passed"])
            for row in t["mult_fixed_vectors"]] == [
        ("mult-three-quarters-two-thirds", "1/2", True),
        ("mult-half-third", "1/6", True),
        ("mult-two-half", "1/1", True),
    ]
    assert t["all_checks"] is True


def test_the_velocity_formula_has_the_scale_gap_with_factor_two():
    v = route.report()["transfer"]["velocity"]
    assert v["formula"] == "velocity = (2 * energy / mass)^(1/2)"
    assert v["compile_transfer_status"] == "partial"
    assert v["stages_total"] == 3 and v["stages_passed"] == 1
    assert v["scale_stage"] == {
        "index": 1,
        "input": "energy",
        "output": "_scale1",
        "factor": "2/1",
        "status": "gap",
        "operation": None,
        "reason": "no declared log-domain transfer adapter for primitive 'scale'",
    }
    assert v["div_vectors"] == 3 and v["div_passed"] == 3
    assert v["sqrt_status"] == "gap"


def test_the_derived_route_is_exact_fixed_factor_multiplication():
    r = route.report()["route"]
    assert r["rule"] == "scale(x, k) = mult(x, k)"
    assert r["all_exact"] is True
    assert len(r["vectors"]) == 5
    assert all(row["passed"] for row in r["vectors"])
    assert [(row["x"], row["k"], row["got"]) for row in r["vectors"]] == [
        ("3/4", "2/1", "3/2"),
        ("3/4", "-2/1", "-3/2"),
        ("5/3", "2/5", "2/3"),
        ("7/5", "0/1", "0/1"),
        ("-4/7", "1/1", "-4/7"),
    ]
    assert r["velocity_sample"] == {
        "input": "3/4",
        "factor": "2/1",
        "result": "3/2",
        "derived_operation": "mult",
        "derived_inputs": ["energy", "const:2"],
    }
    assert r["wrong_factor_control"]["fails_as_required"] is True
    assert r["wrong_factor_control"]["got"] == "9/4"
    assert r["checks"]["mult_fixed_vectors_agree"] is True
    assert r["all_checks"] is True


def test_the_limits_are_recorded_without_a_manual_contract_or_edit():
    limits = route.report()["limits"]
    assert limits["manual_contract_added"] is False
    assert limits["supplied_unchanged"] is True
    assert limits["scale_still_refused"] is True
    assert limits["compile_transfer_status"] == "partial"
    assert limits["compile_certificate_clean"] is False
    assert limits["mult_positive_only"] is True
    assert limits["mult_positive_tolerance"] == "1/10000"
    assert limits["exact_route_covers_negative_zero"] is True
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
    assert snap == {
        "files": 343,
        "bytes": 4824833,
        "sha256": (
            "71094ca3ba14a000c317bfef30bcb64f"
            "564692c22f13f7b706c294690e3414d2"),
    }


def test_the_tool_and_english_routes_answer_with_the_marks_first():
    assert phrase_tool("show the compiler scale route") == "tool compile scale"
    assert phrase_tool("how does the cent compiler handle scale") == (
        "tool compile scale")
    assert phrase_tool("how is scale handled in the cent compiler") == (
        "tool compile scale")
    assert phrase_tool("why does the compiler need a manual scale contract") == (
        "tool compile scale")
    assert tool_named("compile scale") is not None
    got = run_tool("tool compile scale")
    assert got.ok
    assert got.text.startswith("compile scale: marks 4/4 met.")
    assert got.figures["marks"]["missed"] == []
    assert "scale is settled" in got.text
    assert "5/5 exact fixed vectors" in got.text
    assert "positive-only" in got.text


def test_cli_prints_the_marks_first_and_the_json_parses():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_scale(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "S1  met" in text
    assert "route: scale(x, k) = mult(x, k)" in text
    assert "marks met            4/4" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_scale(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["figures"]["route"]["all_exact"] is True
    assert payload["figures"]["transfer"]["mult_passed"] == 3


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
