"""Tests for the supplied leechlean folder 3_leech_bridge audit.

The marks F1-F8 and the controls are declared in
``studies/LEECH_BRIDGE_STUDY.md`` before the audit module exists: the folder
snapshot, the 39,992-part codebook, the 442-file move corpus and summary, the
class map and rank, the class-type census, the exact move statistics, the
refused float/SVD/KD-tree/random claims, and ``tool leech bridge`` with its
English routes and CLI.

*Created 21 December 2026 (Phase 422).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.substrate import leech_bridge as L


def _report():
    return L.audit()


def test_folder_snapshot_is_exact_and_unchanged():
    snap = _report()["folder"]
    assert snap["files"] == 17
    assert snap["bytes"] == 24944533
    assert snap["python"] == 14
    assert snap["json"] == 3
    assert snap["other"] == 0
    assert snap["sha256"] == (
        "e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727")
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []


def test_codebook_is_equal_to_the_data_codebook_and_in_the_lattice():
    cb = _report()["codebook"]
    assert cb["entries"] == 39992
    assert cb["data_entries"] == 39992
    assert cb["distinct_addresses"] == 39992
    assert cb["keys_equal_data"] is True
    assert cb["shared_keys"] == 39992
    assert cb["shared_addresses_match_data"] is True
    assert cb["all_length_24"] is True
    assert cb["all_integers"] is True
    assert cb["wrong_length"] == 0
    assert cb["not_in_leech"] == 0
    assert cb["all_in_leech"] is True
    assert cb["norm2_divisible_by_8"] == 39992


def test_move_corpus_and_summary_are_exact():
    got = _report()["corpus"]
    assert got["schema"] == "cent-move-corpus/1"
    assert got["schema_ok"] is True
    assert got["provenance_mentions_442"] is True
    assert got["moves"] == 80361
    assert got["sequences"] == 442
    assert got["total_occurrences"] == 1487183
    assert got["distinct_vectors"] == 80361
    assert got["referenced_ids"] == 80361
    assert got["missing_references"] == 0
    assert got["first_id"] == "m00000"
    assert got["last_id"] == "m80360"
    assert got["ids_contiguous"] is True
    assert got["all_length_24"] is True
    assert got["all_integers"] is True
    assert got["all_in_leech"] is True
    assert got["not_in_leech"] == 0
    assert got["corpus_bytes"] == 19911027
    assert got["summary_matches"] is True
    assert got["source_tokens_is_total_plus_files"] is True
    assert got["elapsed_seconds_refused"] is True
    assert got["stored_summary"]["elapsed_seconds"] == "20.4"


def test_class_map_census_rank_zero_class_and_homomorphism():
    got = _report()["class_map"]
    assert got["distinct_moves"] == 80361
    assert got["distinct_class_words"] == 63257
    assert got["f2_rank"] == 24
    assert got["zero_class_distinct"] == 1
    assert got["zero_class_is_zero_vector"] is True
    assert got["zero_class_occurrences"] == 8824
    assert got["homomorphism_sequences"] == 442
    assert got["homomorphism_failures"] == 0


def test_class_type_census_and_quadratic_form():
    got = _report()["class_types"]
    assert got["type2_classes"] == 98280
    assert got["distinct_census"] == {0: 1, 2: 526, 3: 39992, 4: 39842}
    assert got["weighted_census"] == {
        0: 8824, 2: 17787, 3: 800401, 4: 660171}
    assert got["q_mismatches"] == 0
    assert got["distinct_total"] == 80361
    assert got["weighted_total"] == 1487183
    assert got["sequences_total"] == 442


def test_exact_move_statistics_match_the_rounded_demo_figures():
    got = _report()["stats"]
    assert got["distinct_moves"] == 80361
    assert got["mean_norm2"] == "17509696/26787"
    assert got["mean_norm2_rounded"] == 654
    assert got["median_norm2"] == "592"
    assert got["median_norm2_rounded"] == 592
    assert got["weighted_mean_norm2"] == "426420496/1487183"
    assert got["top50_occurrences"] == 581288
    assert got["top50_share"] == "581288/1487183"
    assert got["top50_percent_rounded"] == 39
    assert got["matches_demo"] is True
    assert [item["count"] for item in got["top5"]] == [
        50931, 47193, 40012, 36325, 34112]
    assert [item["type"] for item in got["top5"]] == [3, 3, 3, 3, 4]
    assert [item["norm2"] for item in got["top5"]] == [
        176, 144, 208, 208, 128]


def test_supplied_static_scan_and_refusals():
    report = _report()
    static = report["static"]
    assert static["python_files"] == 14
    assert static["parse_errors"] == []
    assert static["all_parse"] is True
    assert "leechlean/addressing.py" in static["svd_files"]
    assert "leechlean/embed.py" in static["svd_files"]
    assert "leechlean/correction.py" in static["kdtree_files"]
    assert "leechlean/correction.py" in static["scipy_files"]
    assert "leechlean/moves.py" in static["random_files"]
    assert static["float_literals"] > 0 and static["float_calls"] > 0
    refusals = report["refusals"]
    for key in ("svd_embedding_refused", "kdtree_correction_refused",
                "random_corruption_refused", "closure_null_refused",
                "elapsed_seconds_refused", "old_442_file_snapshot_refused",
                "demo_percentages_refused"):
        assert refusals[key] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False


def test_the_whole_report_is_exact_and_all_marks_hold():
    report = _report()
    assert report["marks"]["count"] == 8
    assert report["marks"]["met_count"] == 8
    assert report["marks"]["missed"] == []
    assert report["marks"]["met"] == [f"F{i}" for i in range(1, 9)]
    assert exactness.module_float_sites(Path(L.__file__)) == {}
    assert exactness.module_certain_float_divisions(Path(L.__file__)) == ()

    def walk(value):
        assert not isinstance(value, float), value
        if isinstance(value, dict):
            for key, item in value.items():
                walk(key)
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)

    walk(report)


def test_tool_and_english_routes_answer_with_marks_first():
    assert tb.phrase_tool("what is in leech bridge") == "tool leech bridge"
    assert tb.phrase_tool("show the leech bridge audit") == "tool leech bridge"
    assert tb.phrase_tool("read the leech bridge report") == "tool leech bridge"
    assert tb.tool_named("leech bridge") is not None
    got = tb.run_tool("tool leech bridge")
    assert got.ok, got.text
    assert got.text.startswith("leech bridge: marks 8/8 met"), got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["missed"] == []
    assert got.figures["files"] == 17
    assert got.figures["codebook entries"] == 39992
    assert got.figures["corpus moves"] == 80361
    assert got.figures["total moves"] == 1487183
    assert got.figures["class words"] == 63257
    assert got.figures["F2 rank"] == 24
    assert got.figures["zero class occurrences"] == 8824
    assert got.figures["type 2 distinct"] == 526
    assert got.figures["type 3 distinct"] == 39992
    assert got.figures["type 4 distinct"] == 39842
    assert got.figures["q mismatches"] == 0
    assert got.figures["mean norm2"] == "17509696/26787"
    assert got.figures["median norm2"] == "592"
    assert got.figures["top 50 share"] == "581288/1487183"
    assert got.figures["demo match"] is True


def test_cli_marks_first_json_and_unchanged_snapshot():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._leech_bridge(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           17 files, 24944533 bytes" in text
    assert "codebook         39992 entries, 39992 distinct" in text
    assert "move corpus      80361 distinct moves over 1487183 ticks" in text
    assert "class map        63257 class words, F2 rank 24" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._leech_bridge(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == (
        "e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727")
    assert payload["corpus"]["moves"] == 80361
    assert payload["class_map"]["distinct_class_words"] == 63257
    assert L.folder_snapshot()["sha256"] == (
        "e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727")


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
