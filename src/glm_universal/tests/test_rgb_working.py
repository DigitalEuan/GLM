"""Tests for the supplied rgb_study/working folder stored-record audit.

The marks W1-W8 and the controls are declared in
``studies/RGB_WORKING_STUDY.md`` before the audit module exists: the 116-file
snapshot, static census, exact stored-record verification of all 112 JSON
artifacts, the portable rewire of all 237 ``/home/ubuntu`` references, the
repaired four-state certificate, document and script-count repairs, refused
timing/benchmark claims, no float site, unchanged supplied bytes and
``tool rgb working`` with its English routes and CLI.

*Created 21 December 2026 (Phase 428).*
*Last altered 21 December 2026 (Phase 430: stored-result topic answers).*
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



def _has_float(value):
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_has_float(item) for item in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(item) for item in value)
    return False


def test_content_answers_exact_topics_no_float_and_refusal():
    report = _report()
    assert set(report["content"]) == set(W.TOPICS)
    assert _has_float(report["content"]) is False
    for topic in W.TOPICS:
        answer = W.content_answer(topic)
        assert answer["known"] is True
        assert answer["refused"] is False
        assert answer["topic"] == topic
        assert _has_float(answer["answer"]) is False
        assert W.content_text(topic, answer["answer"])
    unknown = W.content_answer("bogus")
    assert unknown["known"] is False
    assert unknown["refused"] is True
    assert "unknown rgb working topic" in unknown["message"]
    assert report["folder"]["matches_recorded"] is True
    assert report["folder"]["unchanged_after"] is True


def test_step41_to_step44_content_values():
    step41 = W.content_answer("step41")["answer"]
    audio = step41["domains"]["audio_pcm16"]
    assert audio["metadata"] == {"channels": 2, "sample_rate": 44100,
                               "frames_used": 300000}
    assert audio["mapping_roundtrip"] is True
    absolute = audio["views"]["absolute_sample_address"]
    delta = audio["views"]["temporal_delta_address"]
    assert absolute["relation_hits"] == {"numerator": 826, "denominator": 75000}
    assert delta["relation_hits"] == {"numerator": 23062, "denominator": 75000}
    assert absolute["relation_bitmap_payload_bytes"] == 232724
    assert delta["relation_bitmap_payload_bytes"] == 188252
    puzzle = step41["domains"]["integer_puzzle_codebook"]
    assert puzzle["rows_count"] == 1000
    ordinal = puzzle["views"]["ordinal_value_address"]
    gap = puzzle["views"]["row_local_gap_address"]
    assert ordinal["relation_hits"] == {"numerator": 0, "denominator": 4284}
    assert gap["relation_hits"] == {"numerator": 0, "denominator": 4284}
    assert ordinal["relation_context_coverage"] == {"numerator": 1, "denominator": 4284}
    assert gap["relation_context_coverage"] == {"numerator": 2, "denominator": 4284}
    assert step41["all_mapping_roundtrips_pass"] is True
    assert step41["all_checks_pass"] is True

    step42 = W.content_answer("step42")["answer"]
    assert step42["audio"] == {"channels": 2, "sample_rate": 44100,
                             "frames_used": 300000}
    assert step42["view_count"] == 14
    assert step42["all_exact_roundtrips_pass"] is True
    assert step42["all_rejection_tests_pass"] is True
    assert step42["final_checkpoints"]["absolute_pcm16"]["aggregate"]["hit_rate"] == {
        "numerator": 826, "denominator": 75000}
    assert step42["final_checkpoints"]["temporal_delta_pcm16"]["aggregate"]["total_persisted_bytes"] == 2698232

    step43 = W.content_answer("step43")["answer"]
    assert step43["view_count"] == 16
    assert step43["horizons"] == [1, 2, 4, 7]
    assert step43["perspective_counts"] == {"absolute_pcm16": 8,
                                            "temporal_delta_pcm16": 8}
    assert step43["all_exact_roundtrips_pass"] is True

    step44 = W.content_answer("step44")["answer"]
    assert step44["view_count"] == 4
    assert step44["main_model_bytes_saved"] == {"absolute_pcm16": 329718,
                                               "temporal_delta_pcm16": 231183}
    assert step44["compact_model_bytes_charged"] == {"absolute_pcm16": 326234,
                                                     "temporal_delta_pcm16": 227687}
    assert all(value is True for value in step44["main_flags"].values())
    assert all(value is True for value in step44["pilot_flags"].values())
    checks = step44["schema_review_checks"]
    assert all(value is True for key, value in checks.items()
               if key != "arithmetic_domain")
    assert "integer" in checks["arithmetic_domain"].lower()


def test_topk_memory_adaptive_review_content_values():
    topk = W.content_answer("topk")["answer"]
    assert topk["files"] == 15
    assert topk["file_cases"] == 15
    assert topk["file_comparisons"] == 62
    assert topk["pilot_cases"] == 6
    assert topk["pilot_comparisons"] == 30
    assert topk["cases"] == 21
    assert topk["comparisons"] == 92
    assert topk["all_cases_pass"] is True
    assert topk["all_comparisons_equal"] is True
    ref = topk["dpisha_reference"]
    assert ref["test_pixels"] == 22016
    assert ref["rank_records"] == 4155
    assert ref["literal_records"] == 17861
    assert ref["queries"] == 15056
    assert ref["certified_queries"] == 15056

    memory = W.content_answer("memory")["answer"]
    assert memory["memory_benchmarks"] == 22
    assert memory["decision"].startswith("retain tuple-backed 32768 cache")
    assert len(memory["runs"]) == 5
    assert [run["storage"] for run in memory["runs"]] == [
        "tuple", "array_u32", "bytes_u32", "tuple", "tuple"]
    assert [run["max_values"] for run in memory["runs"]] == [
        None, None, None, 256, 512]

    adaptive = W.content_answer("adaptive")["answer"]
    assert adaptive["experiment_files"] == 26
    assert adaptive["all_exact"] is True
    assert adaptive["all_relation_paths_equal"] is True
    labels = adaptive["labels"]
    assert set(labels) == {"additional", "bv2", "dpisha", "masai_mara", "otob"}
    assert all(row["relation_record_equal"] is True for row in labels.values())
    assert all(row["adaptive_rank_records_delta"] == 0
               and row["adaptive_literal_records_delta"] == 0
               for row in labels.values())
    assert labels["additional"]["adaptive_sparse_selected"] == 191133
    assert labels["otob"]["adaptive_sparse_selected"] == 3655

    review = W.content_answer("review")["answer"]
    assert review["evidence_file_count"] == 8
    assert len(review["questions"]) == 8
    assert [item["status"] for item in review["questions"]] == [
        "partially_answered", "answered_for_tested_rule",
        "answered_for_tested_representations", "partially_answered",
        "open", "answered_for_tested_rules", "open", "open"]
    assert all(item["answer"] for item in review["questions"])
    assert set(review["capacity_winners"]) == {
        "low_colour_structured", "medium_colour", "photographic"}


def test_steps32_40_certificate_rewire_documents_content_values():
    steps = W.content_answer("steps32_40")["answer"]
    assert steps["step32_methods"] == 23
    assert steps["step32_domains"] == 7
    assert steps["step33_domains"] == 7
    assert steps["step34_domains"] == 7
    assert steps["step35_blocks"] == 6635
    assert steps["step35_domains"] == 7
    assert steps["step36_methods"] == 98
    assert steps["step36_domains"] == 7
    assert steps["step37_rows"] == 70
    assert steps["step37_domains"] == 10
    assert steps["step38_rows"] == 560
    assert steps["step38_domains"] == 10
    assert steps["step39_totals"] == {
        "strict_rows_tested": 98, "strict_rows_eligible": 10,
        "pooled_rows_tested": 98, "pooled_rows_positive_for_diagnostic": 10}
    assert steps["step40_totals"] == {
        "strict_frozen_rows_tested": 98, "strict_bitmap_eligible_rows": 11,
        "pooled_bitmap_positive_diagnostic_rows": 11}
    assert steps["step38_all_checks_pass"] is True
    assert steps["step39_all_source_checks_pass"] is True
    assert steps["step40_all_source_checks_pass"] is True

    certificate = W.content_answer("certificate")["answer"]
    assert certificate["fixture_states"] == {
        "certified_complete": 7, "certified_tie_complete": 43,
        "exact_exhaustive": 72, "inconclusive": 6}
    assert certificate["all_four_reachable"] is True
    assert certificate["non_inconclusive_oracle_matches"] == 122
    assert certificate["supplied_unreachable_states"] == [
        "certified_complete", "inconclusive"]

    rewire = W.content_answer("rewire")["answer"]
    assert rewire["references"] == 237
    assert rewire["files"] == 105
    assert rewire["resolved_references"] == 35
    assert rewire["unresolved_references"] == 202
    assert rewire["all_rewired"] is True

    documents = W.content_answer("documents")["answer"]
    assert documents["readme_matching"] == 13
    assert documents["readme_claims"] == 14
    assert documents["whiteboard_matching"] == 19
    assert documents["whiteboard_claims"] == 20
    assert len(documents["hash_mismatches"]) == 2
    assert documents["missing_working_count"] == 17
    assert documents["missing_script_count"] == 10
    assert documents["script_count_defect_repaired"] is True
    assert documents["actual_scripts"] == 32


def test_topic_routes_cli_and_previous_questions():
    routes = {
        "what does rgb working say about reversible read perspectives": "tool rgb working step41",
        "what are the rgb working step 41 results": "tool rgb working step41",
        "what are the rgb working step 42 results": "tool rgb working step42",
        "what are the rgb working step 43 results": "tool rgb working step43",
        "what are the rgb working step 44 results": "tool rgb working step44",
        "what are the rgb working top-k comparison results": "tool rgb working topk",
        "what does rgb working say about memory": "tool rgb working memory",
        "what does rgb working say about adaptive comparison": "tool rgb working adaptive",
        "what is the rgb working open review": "tool rgb working review",
        "what are the rgb working steps 32 to 40 results": "tool rgb working steps32_40",
        "what certificate states does rgb working reach": "tool rgb working certificate",
        "what paths does rgb working rewire": "tool rgb working rewire",
        "what document defects does rgb working record": "tool rgb working documents",
        "which rgb certificate states are unreachable": "tool rgb scripts",
    }
    for question, expected in routes.items():
        assert tb.phrase_tool(question) == expected, question

    got = tb.run_tool("tool rgb working step41")
    assert got.ok, got.text
    assert "826/75000 absolute and 23062/75000 temporal" in got.text
    assert "300000 frames at 44100 Hz" in got.text
    assert got.figures["topic"] == "step41"
    assert got.figures["content"]["domains"]["audio_pcm16"]["rows_count"] is None
    refused = tb.run_tool("tool rgb working bogus")
    assert refused.ok is False
    assert "unknown rgb working topic" in refused.text

    class TopicArgs:
        topic = "step41"
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(TopicArgs()) == 0
    assert "826/75000 absolute and 23062/75000 temporal" in out.getvalue()

    class TopicJsonArgs:
        topic = "topk"
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(TopicJsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["topic"] == "topk"
    assert payload["answer"]["comparisons"] == 92
    assert payload["answer"]["dpisha_reference"]["certified_queries"] == 15056

    class BadArgs:
        topic = "bogus"
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._rgb_working(BadArgs()) == 1
    assert "unknown rgb working topic" in out.getvalue()
    study = (ROOT / "studies" / "RGB_WORKING_USE_STUDY.md").read_text(
        encoding="utf-8")
    assert "A1" in study and "A6" in study


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
