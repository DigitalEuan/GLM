"""Tests for the supplied rgb_study/scripts folder audit.

The marks F1-F8 and the controls are declared in
``studies/RGB_SCRIPTS_STUDY.md`` before the audit module exists: the 32-file
snapshot, static census without running supplied scripts, exact RGB geometry,
top-256 oracle and certificate states (two unreachable), query variants and
sparse index invariants, Step 38/40/42/44 byte equations, Step 39 gate and
Step 44 compact model schema, six finite defects, refused PIL/runtime claims,
no float site, unchanged supplied bytes and ``tool rgb scripts`` with its
English routes and CLI.

*Created 21 December 2026 (Phase 427).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import rgb_scripts as R
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
SHA = "5b1a828f0db34656662b1faaf7b028f1de09dadb5523170d6536164aef527958"


def _report():
    return R.audit()


def test_folder_snapshot_is_exact_with_no_cache_or_edit():
    snap = _report()["folder"]
    assert snap["files"] == 32
    assert snap["python"] == 32
    assert snap["other"] == 0
    assert snap["bytes"] == 329106
    assert snap["sha256"] == SHA
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []
    assert snap["matches_recorded"] is True
    assert snap["unchanged_after"] is True
    assert snap["no_supplied_edit"] is True


def test_supplied_static_facts_without_running_scripts():
    got = _report()["static"]
    assert got["python_files"] == 32
    assert got["all_parse"] is True
    assert got["parse_errors"] == []
    assert got["totals"] == {
        "lines": 6232,
        "float_literals": 0,
        "float_calls": 0,
        "path_joins": 22,
        "numeric_divisions": 13,
    }
    assert got["image_scaling_divisions"] == 10
    assert got["timing_metric_divisions"] == 3
    assert got["PIL_files"] == 10
    assert got["time_files"] == 10
    assert got["resource_files"] == 8
    assert got["unresolved_local_imports"] == []
    assert got["home_refs"] == 20
    assert len(got["home_files"]) == 9
    assert got["exact_audit_files_zero"] is True
    assert got["static_matches_recorded"] is True
    for name in R.EXACT_AUDIT_FILES:
        info = got["files"][name]
        assert info["float_literals"] == 0
        assert info["float_calls"] == 0
        assert info["path_joins"] == 0
        assert info["numeric_divisions"] == []
    numeric_files = {row["file"] for row in got["numeric_division_list"]}
    assert len(got["numeric_division_list"]) == 13
    assert len(numeric_files) == 12


def test_exact_rgb_geometry_oracle_and_unreachable_certificate_states():
    got = _report()["geometry"]
    assert got["ok"] is True
    assert got["identity_ok"] is True
    assert got["shell_ok"] is True
    assert got["shell_total"] == 63 ** 3 == 250047
    assert got["shell_first_counts"] == [1, 26, 98, 218]
    assert got["constants_ok"] is True
    assert got["declared_constants_ok"] is True
    assert got["big_palette"] == 512
    assert got["big_queries"] == 32
    assert got["big_non_palette_queries"] == 16
    assert got["big_lists_ok"] is True
    assert got["big_states_ok"] is True
    assert got["small_palette"] == 64
    assert got["small_queries"] == 8
    assert got["small_ok"] is True
    assert got["tie_ok"] is True
    assert got["bound_bin_checks"] == 16384
    assert got["bound_bin_failures"] == 0
    assert got["bound_unvisited_checks"] == 1944
    assert got["bound_unvisited_failures"] == 0
    assert got["emitted_states"] == ["certified_tie_complete", "exact_exhaustive"]
    assert got["unreachable_states"] == ["certified_complete", "inconclusive"]
    assert got["unreachable_ok"] is True
    assert got["max_radius_bound_none_all_centres"] is True
    assert got["centres_checked"] == 64 ** 3 == 262144
    assert got["certified_complete_definition_only"] is True
    assert got["big_state_counts"] == {
        "certified_tie_complete": 29, "exact_exhaustive": 3}


def test_variants_and_sparse_index_invariants():
    report = _report()
    var = report["variants"]
    assert var["ok"] is True
    assert var["variant_names"] == list(R.VARIANT_NAMES)
    assert var["storage_modes"] == list(R.STORAGE_MODES)
    assert var["admissions"] == list(R.ADMISSIONS)
    assert var["capacities"] == ["None", "8"]
    assert var["configurations"] == 100
    assert var["queries"] == 24
    assert var["lists_compared"] == 2400
    assert var["mismatches"] == 0
    assert var["storage_roundtrip_failures"] == 0
    sparse = report["sparse"]
    assert sparse["ok"] is True
    assert sparse["palette"] == 64
    assert sparse["queries"] == 8
    assert sparse["mismatches"] == 0
    assert sparse["identities_ok"] is True
    assert sparse["order"] == "manhattan_chebyshev_site_id_value"
    assert sparse["shell_total"] == 250047


def test_byte_equations_gate_and_compact_schema():
    got = _report()["bytes"]
    assert got["ok"] is True
    assert got["constants_ok"] is True
    assert got["step38_ok"] is True
    assert got["raw_bytes"] == 111
    assert got["minimum_payload"] == 71
    assert got["explicit_payload"] == 88
    assert got["ceil_div_checks"] == 4097
    assert got["ceil_div_ok"] is True
    assert got["bitmap_bytes"] == 5
    assert got["bitmap_payload"] == 76
    assert got["payload_header_bytes"] == 25
    assert got["wrapped_size"] == 133
    assert got["payload_ok"] is True
    assert got["compact_contexts"] == 3
    assert got["compact_candidates"] == 7
    assert got["compact_model_bytes"] == 58
    assert got["compact_size_ok"] is True
    assert got["schema_roundtrip_ok"] is True
    assert got["schema_rejections"] == 5
    assert got["schema_rejections_ok"] is True
    assert got["gate_valid_accepted"] is True
    assert got["gate_single_failures_rejected"] == 8
    assert got["gate_ok"] is True
    assert got["audit_scope_ok"] is True
    compact = R.compact_model_bytes({5: [1, 2], 9: [], 12: [3, 4, 5, 6, 7]})
    assert len(compact) == 58
    assert compact[:6] == b"C3M44\x01"
    parsed = R.parse_compact_model(compact)
    assert parsed["relation"] == {5: [1, 2], 9: [], 12: [3, 4, 5, 6, 7]}
    assert R.unvisited_rgb_lower_bound((0, 0, 0), (0, 0, 0), 63) is None
    assert R.rgb_tuple(0x123456) == (0x12, 0x34, 0x56)
    assert R.rgb_bin_id(0x123456) == (4, 13, 21)


def test_documents_defects_and_refusals():
    report = _report()
    docs = report["documents"]
    assert docs["intake_says_27_scripts"] is False
    assert docs["intake_says_32_scripts"] is True
    assert docs["script_count_defect_repaired"] is True
    assert docs["actual_scripts"] == 32
    assert docs["referenced_script_count"] == 27
    assert len(docs["missing_script_references"]) == 10
    assert docs["missing_script_references"] == sorted(R.EXPECTED_MISSING_REFS)
    assert docs["data_path_exists"] is False
    assert docs["data_directory_exists"] is False
    assert docs["whiteboard_mentions_inconclusive"] is True
    assert docs["intake_mentions_inconclusive"] is True
    assert docs["emitted_states"] == ["certified_tie_complete", "exact_exhaustive"]
    assert docs["unreachable_states"] == ["certified_complete", "inconclusive"]
    assert docs["defects"] == {
        "intake_says_27_vs_32": True,
        "ten_absent_script_references": True,
        "certificate_declares_four_emits_two": True,
        "inconclusive_documented_not_emitted": True,
        "thirteen_numeric_true_divisions": True,
        "external_paths_and_missing_data": True,
    }
    assert docs["all_defects_recorded"] is True
    refusals = report["refusals"]
    assert refusals["supplied_scripts_not_run_or_imported"] is True
    assert refusals["pil_images_refused"] is True
    assert refusals["audio_puzzle_refused"] is True
    assert refusals["stored_working_artifacts_not_audited"] is True
    assert refusals["wall_clock_rss_benchmark_refused"] is True
    assert refusals["readme_whiteboard_benchmark_numbers_refused"] is True
    assert refusals["full_audio_wire_codec_not_claimed"] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False
    assert report["marks"]["missed"] == []


def test_exact_helper_edges_and_compact_rejections():
    assert R._ceil_div(37, 8) == 5
    assert R._ceil_div(0, 8) == 0
    assert R.rgb_bin_lower_bound((0, 0, 0), (1, 0, 0)) == 16
    assert R.unvisited_rgb_lower_bound((0, 0, 0), (0, 0, 0), 0) == 16
    assert R.sparse_site_id(0xFFFFFF) == (127 << 14) | (127 << 7) | 127
    temporal = R.compact_model_bytes({}, "temporal_delta_pcm16", 1, 0)
    assert len(temporal) == 22
    parsed = R.parse_compact_model(temporal)
    assert parsed["perspective"] == "temporal_delta_pcm16"
    assert parsed["train_end"] == 0
    assert parsed["relation"] == {}
    for bad in (b"BADMAG" + temporal[6:], temporal[:-1], temporal + b"\x00"):
        try:
            R.parse_compact_model(bad)
        except ValueError:
            pass
        else:
            raise AssertionError("bad compact model accepted")


def test_new_module_is_exact_and_imports_no_supplied_module():
    self_static = _report()["self_static"]
    assert self_static["float_literals"] == 0
    assert self_static["float_calls"] == 0
    assert self_static["float_sites"] == 0
    assert self_static["float_site_scan"] == {}
    assert self_static["certain_float_divisions"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] == []
    path = ROOT / "src" / "glm_universal" / "reasoning" / "rgb_scripts.py"
    assert exactness.module_float_sites(path) == {}
    assert exactness.module_certain_float_divisions(path) == ()


def test_tool_routes_and_answer_start_with_marks():
    tool = next(t for t in tb.TOOLS if t.name == "rgb scripts")
    assert tool.module == "reasoning.rgb_scripts"
    assert tool.study == "studies/RGB_SCRIPTS_STUDY.md"
    for question in (
            "what is in rgb scripts",
            "what is in rgb study scripts",
            "show rgb scripts audit",
            "rgb scripts report"):
        assert tb.phrase_tool(question) == "tool rgb scripts"
    got = tb.run_tool("tool rgb scripts")
    assert got.ok, got.text
    assert "rgb scripts: marks 8/8 met" in got.text
    assert "32 Python files" in got.text
    assert "329106 bytes" in got.text
    assert "6232 lines" in got.text
    assert "13 numeric divisions" in got.text
    assert "512-colour palette" in got.text
    assert "2400 lists 0 mismatches" in got.text
    assert "compact model 58 bytes" in got.text
    assert "defects recorded True" in got.text
    assert "supplied scripts not run" in got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["files"] == 32
    assert got.figures["bytes"] == 329106
    assert got.figures["python files"] == 32
    assert got.figures["lines"] == 6232
    assert got.figures["float literals"] == 0
    assert got.figures["float calls"] == 0
    assert got.figures["numeric divisions"] == 13
    assert got.figures["path joins"] == 22
    assert got.figures["PIL files"] == 10
    assert got.figures["variant lists compared"] == 2400
    assert got.figures["variant mismatches"] == 0
    assert got.figures["sparse queries"] == 8
    assert got.figures["sparse mismatches"] == 0
    assert got.figures["compact model bytes"] == 58
    assert got.figures["wrapped size"] == 133
    assert got.figures["defects recorded"] is True
    assert got.figures["held checks"] is False
    assert got.figures["lean verified"] is False


def test_cli_marks_first_text_and_json_and_records():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_scripts(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           32 files, 329106 bytes" in text
    assert "static           6232 lines" in text
    assert "13 numeric divisions" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_scripts(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["documents"]["script_count_defect_repaired"] is True
    assert payload["folder"]["sha256"] == SHA
    assert payload["static"]["totals"]["lines"] == 6232
    assert payload["geometry"]["unreachable_states"] == [
        "certified_complete", "inconclusive"]
    assert payload["variants"]["mismatches"] == 0
    assert payload["bytes"]["wrapped_size"] == 133
    assert payload["documents"]["all_defects_recorded"] is True
    assert payload["refusals"]["held_checks_run"] is False
    assert payload["refusals"]["lean_verified"] is False
    study = (ROOT / "studies" / "RGB_SCRIPTS_STUDY.md").read_text(
        encoding="utf-8")
    assert "F1" in study and "F8" in study
    parent = (ROOT / "studies" / "RGB_STUDY.md").read_text(encoding="utf-8")
    row = next(line for line in parent.splitlines()
               if line.startswith("| `scripts/`"))
    assert row.endswith("| taken |")
    intake = (ROOT / "source_material" / "INTAKE.yaml").read_text(
        encoding="utf-8")
    assert "  - RGB_SCRIPTS_STUDY" in intake
    connected = (ROOT / "src" / "glm_universal" / "tests"
                 / "test_connected_machine.py").read_text(encoding="utf-8")
    assert '"rgb_scripts"' in connected


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
