"""Tests for the Phase 416 audit of the cent compiler certificate gaps.

*Created 20 December 2026 (Phase 416).*

The pre-registered marks are K1-K6 in ``CENT_CERTIFICATE_GAPS_STUDY.md``.
This file checks the four module marks K1-K4, exactness, the supplied item
snapshot, the tool line, the English routes and the CLI.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

import pytest

from glm_universal import tools
from glm_universal.reasoning import cent_certificate_gaps as cg
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_the_five_formula_census_has_one_partial_certificate():
    report = cg.report()
    assert report["marks"] == {
        "marks": 4, "met": ["K1", "K2", "K3", "K4"], "missed": []}
    assert report["census"]["compiled"] == 5
    assert report["census"]["clean"] == 4
    assert report["census"]["partial"] == [cg.TARGET_FORMULA]
    assert report["target"]["failed_checks"] == [
        "validated transfer handoff", "stage boundary contracts"]
    assert report["target"]["certificate_clean"] is False


def test_the_square_root_stages_and_boundaries_are_unresolved():
    report = cg.report()
    target = report["target"]
    assert [s["primitive"] for s in target["stages"]] == [
        "scale", "div", "sqrt"]
    assert [s["status"] for s in target["stages"]] == ["gap", "pass", "gap"]
    assert target["transfer_status"] == "partial"
    assert target["transfer_metrics"] == {"stages": 3, "passed": 1}
    assert target["stages"][1]["passed"] == 3
    assert target["stages"][1]["vectors"] == 3
    assert target["stages"][1]["mechanism"] == "log-domain-arithmetic"
    assert report["stages"] == {
        "order": ["scale", "div", "sqrt"],
        "passed": ["div"],
        "gaps": ["scale", "sqrt"],
        "count": 3,
    }
    assert report["boundaries"]["count"] == 2
    assert report["boundaries"]["compatible"] == 0
    assert report["boundaries"]["unresolved"] == 2
    assert report["boundaries"]["incompatible"] == 0
    assert all("no declared stage interface" in reason
               for reason in report["boundaries"]["reasons"])
    assert target["composition"]["validated"] is False


def test_the_compiler_own_transfer_probes_separate_adapter_from_wiring():
    probes = cg.report()["probes"]
    assert probes["div"]["ok"] is True
    assert probes["div"]["mechanism"] == "log-domain-arithmetic"
    assert (probes["div"]["passed"], probes["div"]["vectors"]) == (3, 3)
    assert probes["sqrt_auto"]["ok"] is True
    assert probes["sqrt_auto"]["mechanism"] == "log-domain-sqrt"
    assert (probes["sqrt_auto"]["passed"], probes["sqrt_auto"]["vectors"]) == (3, 3)
    assert probes["sqrt_named"]["ok"] is True
    assert probes["sqrt_named"]["mechanism"] == "log-domain-sqrt"
    assert probes["sqrt_named"]["requested_mechanism"] == "log-domain-sqrt"
    assert (probes["sqrt_named"]["passed"], probes["sqrt_named"]["vectors"]) == (3, 3)
    assert probes["scale"]["status"] == "refused"
    assert "unknown operation contract" in probes["scale"]["reason"]


def test_the_clean_control_formula_has_no_gaps():
    report = cg.report()
    control = report["control"]
    assert control["formula"] == cg.CLEAN_CONTROL_FORMULA
    assert control["certificate_clean"] is True
    assert control["failed_checks"] == []
    assert control["transfer_status"] == "pass"
    assert control["boundary_count"] == 0
    direct = cg.formula_audit(cg.CLEAN_CONTROL_FORMULA)
    assert direct["certificate_clean"] is True
    assert direct["failed_checks"] == []


def test_an_unknown_symbol_or_empty_formula_is_refused():
    with pytest.raises(cg.CompilerGapRefusal):
        cg.formula_audit("velocity = (2 * energy / nonsense)^(1/2)")
    with pytest.raises(cg.CompilerGapRefusal):
        cg.formula_audit("   ")


def test_no_float_reaches_the_report_and_the_module_has_no_float_site():
    assert exactness.module_float_sites(Path(cg.__file__)) == {}
    report = cg.report()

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
    json.dumps(report, sort_keys=True)


def test_the_supplied_item_is_unchanged():
    report = cg.report()
    assert report["supplied_unchanged"] is True
    snap = cg.item_snapshot()
    assert report["item"] == snap
    assert snap["files"] > 0 and snap["bytes"] > 0
    assert len(str(snap["sha256"])) == 64


def test_tool_and_english_routes_answer_with_the_marks_first():
    assert phrase_tool("show the compile gaps") == "tool compile gaps"
    assert phrase_tool("why is the compile certificate partial") == (
        "tool compile gaps")
    assert phrase_tool("what are the compiler certificate gaps") == (
        "tool compile gaps")
    assert tool_named("compile gaps") is not None
    got = run_tool("tool compile gaps")
    assert got.ok
    assert got.text.startswith("compile gaps: marks 4/4 met.")
    assert "log-domain-sqrt" in got.text
    assert "scale refused" in got.text
    assert "partial" in got.text


def test_cli_prints_the_marks_first_and_the_json_parses():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_gaps(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "K1  met" in text
    assert "log-domain-sqrt" in text
    assert "marks met            4/4" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_gaps(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["figures"]["target"]["failed_checks"] == [
        "validated transfer handoff", "stage boundary contracts"]


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
