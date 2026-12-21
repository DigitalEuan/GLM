"""Tests for the supplied rgb_study/working folder stored-record audit.

The marks W1-W8 and the controls are declared in
``studies/RGB_WORKING_STUDY.md`` before the audit module exists: the 116-file
snapshot, static census, exact stored-record verification of all 112 JSON
artifacts, the portable rewire of all 237 ``/home/ubuntu`` references, the
repaired four-state certificate, document and script-count repairs, refused
timing/benchmark claims, no float site, unchanged supplied bytes and
``tool rgb working`` with its English routes and CLI.

*Created 21 December 2026 (Phase 428).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import rgb_working as W
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
SHA = "fd6146c974fc2c802dad87801809089f2d7f65130cdcdc0719bf0336419ea8b7"


def _report():
    return W.audit()


def test_folder_snapshot_is_exact_with_no_cache_or_edit():
    report = _report()
    snap = report["folder"]
    assert snap["files"] == 116
    assert snap["json"] == 112
    assert snap["python"] == 2
    assert snap["markdown"] == 2
    assert snap["other"] == 0
    assert snap["bytes"] == 52934766
    assert snap["sha256"] == SHA
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []
    assert snap["matches_recorded"] is True
    assert snap["unchanged_after"] is True
    assert report["marks"]["W1"] is True


def test_static_census_of_working_files():
    st = _report()["static"]
    assert st["json_files"] == 112
    assert st["format_families"] == 32
    assert st["formats_match_recorded"] is True
    assert len(st["python_files"]) == 2
    assert st["python_lines"] == 103
    assert st["python_float_calls"] == 1
    assert st["python_float_literals"] == 0
    assert st["python_slash_operators"] == 0
    assert len(st["markdown_files"]) == 2
    assert st["markdown_home_refs"] == 1
    assert st["markdown_missing_scripts"] == [
        "tct_phase5_rgb_shell_topk_experiment.py"]


def test_all_112_stored_json_artifacts_verify_with_zero_failures():
    sv = _report()["stored"]
    assert sv["verified_json_files"] == 112
    assert sv["format_families"] == 32
    assert sv["all_stored_checks_pass"] is True
    assert sv["invariant_failure_count"] == 0
    assert sv["invariant_failures"] == []
    counts = sv["counts"]
    assert counts["adaptive_experiments"] == 26
    assert counts["adaptive_comparison_rows"] == 5
    assert counts["production_files"] == 8
    assert counts["multi_rows"] == 5
    assert counts["cold_rows"] == 5
    assert counts["policy_rows"] == 10
    assert counts["capacity_sweeps"] == 1
    assert counts["admission_comparison_rows"] == 5
    assert counts["admission_regression_rows"] == 5
    assert counts["bin_refs_rows"] == 5
    assert counts["palette_rows"] == 5
    assert counts["memory_benchmarks"] == 22
    assert counts["memory_decision_links"] == 5
    assert counts["pilot_links"] == 6
    assert counts["open_review"] == 1
    assert counts["open_review_evidence"] == 8
    assert counts["open_review_questions"] == 8
    assert counts["topk_cases"] == 21
    assert counts["topk_comparisons"] == 92
    assert counts["step32_methods"] == 23
    assert counts["step32_domains"] == 7
    assert counts["step33_domains"] == 7
    assert counts["step34_domains"] == 7
    assert counts["step35_blocks"] == 6635
    assert counts["step35_domains"] == 7
    assert counts["step36_methods"] == 98
    assert counts["step36_domains"] == 7
    assert counts["step37_rows"] == 70
    assert counts["step37_domains"] == 10
    assert counts["step38_rows"] == 560
    assert counts["step38_domains"] == 10
    assert counts["step39_domains"] == 10
    assert counts["step40_domains"] == 10
    assert counts["step41_stream_metrics"] == 14504
    assert counts["step41_domains"] == 4
    assert counts["step42_views"] == 28
    assert counts["step43_views"] == 32
    assert counts["step44_views"] == 4
    assert counts["step44_review"] == 1
    assert counts["replay_source_hashes"] == 7


def test_repaired_certificate_reaches_all_four_states():
    cert = _report()["certificate"]
    assert cert["fixture_palette_size"] == 343
    assert cert["fixture_queries"] == 128
    assert cert["fixture_states"] == {
        "certified_complete": 7,
        "certified_tie_complete": 43,
        "exact_exhaustive": 72,
        "inconclusive": 6,
    }
    assert cert["all_four_reachable"] is True
    assert cert["repaired_states"] == list(W.DECLARED_STATES)
    assert cert["non_inconclusive_checked"] == 122
    assert cert["non_inconclusive_oracle_matches"] == 122
    assert cert["inconclusive_oracle_matches"] == 4
    assert cert["big_palette_states"] == {
        "certified_tie_complete": 29, "exact_exhaustive": 3}
    assert cert["big_palette_oracle_matches"] == 32
    assert cert["small_palette_states"] == {"exact_exhaustive": 8}
    assert cert["small_palette_oracle_matches"] == 8
    assert cert["supplied_declared_states"] == list(W.DECLARED_STATES)
    assert cert["supplied_emitted_states"] == [
        "certified_tie_complete", "exact_exhaustive"]
    assert cert["supplied_unreachable_states"] == [
        "certified_complete", "inconclusive"]
    assert cert["supplied_still_emits_two"] is True
    assert _report()["marks"]["W3"] is True


def test_rewire_is_portable_and_counts_existing_and_absent_targets():
    rw = _report()["rewire"]
    assert rw["references"] == 237
    assert rw["files"] == 105
    assert rw["unique_paths"] == 24
    assert rw["json_files"] == 103
    assert rw["json_references"] == 233
    assert rw["python_files"] == 2
    assert rw["python_references"] == 4
    assert rw["resolved_references"] == 35
    assert rw["resolved_unique_paths"] == 14
    assert rw["unresolved_references"] == 202
    assert rw["unresolved_unique_paths"] == 10
    assert rw["all_rewired"] is True
    assert rw["resolved_paths"] == sorted(rw["resolved_paths"])
    assert all(not item["rewired"].startswith("/home/ubuntu")
               for item in rw["table"])
    assert all(item["exists"] is False for item in rw["unresolved_targets"])
    assert W.rewire_path("/home/ubuntu/glm_rgb_upload/source_material/ToDo/hiding_in_floats/elf/puzzles.csv") == (
        "source_material/done/hiding_in_floats/elf/puzzles.csv")
    assert W.rewire_path(
        "/home/ubuntu/glm_rgb_upload/source_material/ToDo/rgb_study/working/"
        "phase5_step38_model_persistence_reuse.json"
    ).endswith("working/phase5_step38_model_persistence_reuse.json")
    assert W.rewire_path("/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg") == (
        "source_material/ToDo/rgb_study/data/dpishaB8rzyn.jpg")
    assert W.rewire_path("/home/ubuntu/tct_color_codec/rain_london.wav") == (
        "source_material/ToDo/rgb_study/data/rain_london.wav")
    assert _report()["marks"]["W5"] is True


def test_document_defects_and_repairs_are_exact():
    docs = _report()["documents"]
    assert docs["readme_claims"] == 14
    assert docs["readme_matching"] == 13
    assert docs["whiteboard_claims"] == 20
    assert docs["whiteboard_matching"] == 19
    assert len(docs["hash_mismatches"]) == 2
    assert {item["path"] for item in docs["hash_mismatches"]} == {
        "working/phase5_step41_reversible_read_perspectives.json"}
    assert docs["hash_corrections"][
        "working/phase5_step41_reversible_read_perspectives.json"]["actual_matches_file"] is True
    assert docs["missing_working_count"] == 17
    assert docs["missing_working_files"] == 15
    assert docs["missing_working_directories"] == 2
    assert docs["missing_script_count"] == 10
    assert docs["missing_script_references"] == sorted(W.EXPECTED_MISSING_SCRIPTS)
    assert docs["actual_scripts"] == 32
    assert docs["intake_says_32_scripts"] is True
    assert docs["intake_says_27_scripts"] is False
    assert docs["script_count_defect_repaired"] is True
    assert docs["supplied_documents_edited"] is False
    assert docs["supplied_hash_typo_remains_in_supplied_docs"] is True
    assert _report()["marks"]["W4"] is True


def test_refusals_and_exact_module():
    report = _report()
    refusals = report["refusals"]
    assert refusals["supplied_scripts_not_run_or_imported"] is True
    assert refusals["working_scripts_not_run_or_imported"] is True
    assert refusals["stored_measurements_not_retaken_or_edited"] is True
    assert refusals["supplied_bytes_not_edited"] is True
    assert refusals["timing_rss_throughput_latency_refused"] is True
    assert refusals["pil_image_audio_puzzle_replay_refused"] is True
    assert refusals["benchmark_claims_refused"] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False
    self_static = report["self_static"]
    assert self_static["float_literals"] == 0
    assert self_static["float_calls"] == 0
    assert self_static["float_sites"] == 0
    assert self_static["float_site_scan"] == {}
    assert self_static["certain_float_divisions"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] == []
    path = ROOT / "src" / "glm_universal" / "reasoning" / "rgb_working.py"
    assert exactness.module_float_sites(path) == {}
    assert exactness.module_certain_float_divisions(path) == ()
    assert report["marks"]["missed"] == []
    assert report["marks"]["met"] == ["W1", "W2", "W3", "W4", "W5", "W6", "W7", "W8"]


def test_tool_routes_and_answer_start_with_marks():
    tool = next(t for t in tb.TOOLS if t.name == "rgb working")
    assert tool.module == "reasoning.rgb_working"
    assert tool.study == "studies/RGB_WORKING_STUDY.md"
    for question in (
            "what is in rgb working",
            "what is in rgb study working",
            "show rgb working audit",
            "rgb working report"):
        assert tb.phrase_tool(question) == "tool rgb working"
    got = tb.run_tool("tool rgb working")
    assert got.ok, got.text
    assert "rgb working: marks 8/8 met" in got.text
    assert "116 files" in got.text
    assert "52934766 bytes" in got.text
    assert "112 JSON files" in got.text
    assert "0 invariant failures" in got.text
    assert "237 /home/ubuntu references" in got.text
    assert "7 complete, 43 tie-complete, 72 exhaustive, 6 inconclusive" in got.text
    assert "README 13/14" in got.text
    assert "Whiteboard 19/20" in got.text
    assert "script count 27 to 32 repaired True" in got.text
    assert "supplied scripts and working Python not run" in got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["files"] == 116
    assert got.figures["json files"] == 112
    assert got.figures["bytes"] == 52934766
    assert got.figures["invariant failures"] == 0
    assert got.figures["rewire references"] == 237
    assert got.figures["certificate fixture states"] == {
        "certified_complete": 7,
        "certified_tie_complete": 43,
        "exact_exhaustive": 72,
        "inconclusive": 6,
    }
    assert got.figures["missing working references"] == 17
    assert got.figures["missing script references"] == 10
    assert got.figures["script count repaired"] is True
    assert got.figures["held checks"] is False
    assert got.figures["lean verified"] is False


def test_cli_marks_first_text_and_json_and_records():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "W1-W8  8/8 met" in text
    assert "folder           116 files (112 JSON, 2 Python, 2 markdown)" in text
    assert "stored JSON      112 files in 32 families, 0 failures" in text
    assert "rewire           237 references in 105 files, 24 unique paths" in text
    assert "certificate      repaired states 7/43/72/6" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == SHA
    assert payload["stored"]["invariant_failure_count"] == 0
    assert payload["stored"]["counts"]["step41_stream_metrics"] == 14504
    assert payload["certificate"]["fixture_states"]["certified_complete"] == 7
    assert payload["rewire"]["references"] == 237
    assert payload["documents"]["script_count_defect_repaired"] is True
    assert payload["refusals"]["held_checks_run"] is False
    assert payload["refusals"]["lean_verified"] is False
    study = (ROOT / "studies" / "RGB_WORKING_STUDY.md").read_text(
        encoding="utf-8")
    assert "W1" in study and "W8" in study
    parent = (ROOT / "studies" / "RGB_STUDY.md").read_text(encoding="utf-8")
    row = next(line for line in parent.splitlines()
               if line.startswith("| `working/`"))
    assert row.endswith("| taken |")
    intake = (ROOT / "source_material" / "INTAKE.yaml").read_text(
        encoding="utf-8")
    assert "  - RGB_WORKING_STUDY" in intake
    assert "32 scripts in scripts/" in intake
    assert "27 scripts in scripts/" not in intake
    connected = (ROOT / "src" / "glm_universal" / "tests"
                 / "test_connected_machine.py").read_text(encoding="utf-8")
    assert '"rgb_working"' in connected


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
