"""Tests for the supplied dimensions_aristotle design-track folder audit.

The marks F1-F8 and the controls are declared in
``studies/DESIGN_TRACK_STUDY.md`` before the audit module exists: the folder
snapshot, the cyclic Golay code, the 4,096 cosets and 1,771 sextets, the
stored CSV joins, Lemma EIO and the clarification arms, the v1/v2 Arm-A
protocols, the stored checks and M24 erratum, the refused stored geometry
and wall-clock claims, and ``tool design track`` with its English routes and
CLI.

*Created 21 December 2026 (Phase 423).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.substrate import design_track as D


def _report():
    return D.audit()


def test_folder_snapshot_is_exact_and_unchanged():
    snap = _report()["folder"]
    assert snap["files"] == 23
    assert snap["bytes"] == 879674
    assert snap["python"] == 4
    assert snap["json"] == 5
    assert snap["csv"] == 6
    assert snap["markdown"] == 3
    assert snap["text"] == 4
    assert snap["html"] == 1
    assert snap["other"] == 0
    assert snap["sha256"] == (
        "701f78bd8e9fdac17b5bcbba62f1ae2476a10b147117e87f3a3fa5daaec4e15d")
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []


def test_cyclic_golay_code_properties_and_tree_enumerator():
    got = _report()["golay"]
    assert got["generator"] == "x^11+x^9+x^7+x^6+x^5+x+1"
    assert got["divides_x23_plus_1"] is True
    assert got["codewords_distinct"] == 4096
    assert got["weight_enumerator"] == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert got["octads"] == 759
    assert got["basis_spans_code"] is True
    assert got["self_dual_basis_pairs"] == 0
    assert got["self_dual_basis_checks"] == 144
    assert got["self_dual_all_words"] is True
    assert got["syndrome_annihilates_code"] is True
    assert got["minimum_distance"] == 8
    assert got["punctured_minimum_distance"] == 7
    assert got["perfect_terms"] == 2048
    assert got["perfect_identity"] is True
    assert got["perfect_identity_value"] == 8388608
    assert got["tree_enumerator_matches"] is True
    assert got["tree_code_set_equal_cyclic"] is False
    assert got["syndromes_hit"] == 4096
    assert got["weight_le_4_patterns"] == 12951
    assert got["min_weight_histogram"] == {
        0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}
    assert got["weight4_cosets"] == 1771
    assert got["leaders_per_weight4"] == {6: 1771}


def test_coset_catalog_matches_the_derived_leaders():
    got = _report()["cosets"]
    assert got["catalog_rows"] == 4096
    assert got["catalog_columns"] == [
        "syndrome_hex", "min_leader_weight", "num_leaders", "sextet_id",
        "leader_masks_hex"]
    assert got["syndrome_rows_distinct"] == 4096
    assert got["all_syndromes_present"] is True
    assert got["catalog_mismatches"] == 0
    assert got["catalog_matches_derived"] is True
    assert got["catalog_sextet_ids_contiguous"] is True
    assert got["catalog_sextet_id_failures"] == 0
    assert got["weight4_cosets"] == 1771
    assert got["weight4_leaders"] == 10626
    assert got["tetrads_distinct"] == 10626
    assert got["sextets_size_histogram"] == {6: 1771}


def test_sextets_mirror_profiles_orbits_and_weight_atlas():
    got = _report()["sextets"]
    assert got["mirror_rows"] == 1771
    assert got["leaders_match_derived"] is True
    assert got["ranks_match_derived"] is True
    assert got["sextet_ids_contiguous"] is True
    assert got["sextet_ids_match_catalog"] is True
    assert got["profiles_match_stored"] is True
    assert got["profile_row_counts"] == {"15/360/384": 1771}
    assert got["disjoint_failures"] == 0
    assert got["cover_failures"] == 0
    assert got["octad_union_failures"] == 0
    assert got["xor_all_failures"] == 0
    assert got["sextet_algebra_all"] is True
    assert got["octads_total"] == 759
    assert got["canonical_sextet_syndrome"] == 8
    assert got["canonical_profile"] == {
        "(4,4)": 15, "(3,1,1,1,1,1)": 384,
        "(2,2,2,2)": 360, "other": 0}
    assert got["canonical_profile_ok"] is True
    assert got["orbits_derived"] == 77
    assert got["orbit_size_histogram"] == {23: 77}
    assert got["orbit_rotation_failures"] == 0
    assert got["orbit_partition_matches_stored"] is True
    negative = got["mirror_negative_space"]
    assert negative["ambiguous_cosets"] == 1771
    assert negative["total_cosets"] == 4096
    assert negative["words_in_mirror_region"] == 7254016
    assert negative["computed_words"] == 7254016
    assert negative["words_match"] is True
    assert negative["fraction_exact"] == "1771/4096"
    assert negative["ambiguous_fraction"] == "43.2373%"
    assert negative["unique_fraction"] == "56.7626%"
    assert negative["unique_fraction_match"] is True
    assert negative["unique_plus_ambiguous"] is True
    assert got["weight_atlas"]["matches"] is True
    assert got["weight_atlas"]["sum"] == 4096
    assert got["weight_atlas"]["computed"] == {
        "w4": 6, "w6": 64, "w8": 360, "w10": 960, "w12": 1316,
        "w14": 960, "w16": 360, "w18": 64, "w20": 6}
    structure = got["stored_structure_layer"]
    assert structure["counts_ok"] is True
    assert structure["profile_census_ok"] is True
    assert structure["orbit_census_ok"] is True
    assert got["stored_checks"]["checks_pass"] == 22
    assert got["stored_checks"]["checks_total"] == 22
    assert got["stored_checks"]["all_pass"] is True


def test_clarification_eio_arms_and_stored_costs():
    got = _report()["clarification"]
    assert got["sextets"] == 1771
    assert got["hypotheses"] == 6
    assert got["hypothesis_cases"] == 10626
    assert got["information_floor_bits"] == 3
    assert got["eio_cases"] == 10626
    assert got["eio_unions_per_case"] == 63
    assert got["eio_parity_checks"] == 669438
    assert got["eio_parity_failures"] == 0
    assert got["eio_holds"] is True
    arm_a = got["arm_A"]
    assert arm_a["labels"] == [1, 2, 3, 4, 5, 6]
    assert arm_a["excluded_codes"] == [0, 7]
    assert arm_a["observations"] == 3
    assert arm_a["answer_bits"] == 3
    assert arm_a["rounds"] == 1
    assert arm_a["coordinate_touches"] == 9
    assert arm_a["selection_ok"] == 10626
    assert arm_a["selection_total"] == 10626
    assert arm_a["all_incidences_nine"] is True
    assert arm_a["all_coords_six"] is True
    assert got["arm_B"] == {"worst": 5, "best": 1, "floor": 5}
    assert got["arm_C"] == {"observations": 0, "transmitted_bits": 3}
    assert got["csv_rows"] == 1771
    assert got["csv_constants_ok"] is True
    assert got["csv_leaders_match"] is True
    assert got["csv_sextet_ids_match"] is True
    assert got["json_agrees"] is True


def test_head_to_head_v1_defect_and_v2_correction():
    got = _report()["headtohead"]
    v1 = got["v1"]
    assert v1["label_codes"] == [0, 1, 2, 3, 4, 5]
    assert v1["excluded_codes"] == [6, 7]
    assert v1["mask_incidences"] == 7
    assert v1["distinct_sensor_coords"] == 5
    assert v1["documented_touches"] == 9
    assert v1["defect_documented_vs_implemented"] is True
    assert v1["selection_ok"] == 10626
    assert v1["single_flip_detected"] == 7084
    assert v1["single_flip_total"] == 31878
    assert v1["single_flip_fraction"] == "22.2222%"
    assert v1["per_branch_detection"] == [
        0, 0, 1771, 1771, 1771, 1771]
    assert v1["matches_stored"] is True
    v2 = got["v2"]
    assert v2["label_codes"] == [1, 2, 3, 4, 5, 6]
    assert v2["excluded_codes"] == [0, 7]
    assert v2["mask_incidences"] == 9
    assert v2["distinct_sensor_coords"] == 6
    assert v2["selection_ok"] == 10626
    assert v2["single_flip_detected"] == 10626
    assert v2["single_flip_fraction"] == "33.3333%"
    assert v2["double_flip_detected"] == 10626
    assert v2["double_flip_fraction"] == "33.3333%"
    assert v2["triple_flip_detected"] == 0
    assert v2["triple_swap_indices"] == [5, 4, 3, 2, 1, 0]
    assert v2["triple_swap_is_antipodal"] is True
    assert "j -> 5-j" in v2["triple_flip_silent_swap"]
    assert v2["matches_stored"] is True
    assert got["v1_matches_stored"] is True
    assert got["v2_matches_stored"] is True
    assert got["stored_checks"]["checks_pass"] == 22
    assert got["stored_checks"]["checks_total"] == 22
    assert got["stored_checks"]["all_pass"] is True


def test_stored_records_hole_join_and_m24_erratum():
    got = _report()["records"]
    checks = got["stored_checks"]
    assert [(checks[key]["total"], checks[key]["passed"]) for key in (
        "design_anchors", "headtohead_checks", "mirror_checks",
        "void_checks", "census23_checks")] == [
        (26, 26), (22, 22), (22, 22), (43, 43), (3, 3)]
    assert got["all_stored_checks_pass"] is True
    assert got["csv_rows"] == {
        "claims.csv": 80,
        "clarification_costs.csv": 1771,
        "coset_catalog.csv": 4096,
        "mirror_sextets.csv": 1771,
        "void_hole_candidates.csv": 16,
        "census23/census23_candidates.csv": 16,
    }
    assert got["csv_counts_ok"] is True
    holes = got["hole_records"]
    assert holes["old_rows"] == 16
    assert holes["new_rows"] == 16
    assert holes["void_json_rows"] == 16
    assert holes["class_lists_equal"] is True
    assert holes["old_matches_void_json"] is True
    assert holes["new_all_corrected"] is True
    assert holes["new_matches_census_audit"] is True
    assert holes["changed_classes"] == [
        "AB", "AC", "BB0", "BB1", "BB2", "BB3", "BB4", "BB5", "BB6",
        "BB7", "BB8", "CBout", "CC2", "CC4"]
    assert holes["unchanged_classes"] == ["AA", "CC0"]
    assert holes["erratum_classes_match"] is True
    assert holes["delivered_mismatches"] == 98304
    assert holes["corrected_mismatches"] == 0
    assert holes["mismatches_ok"] is True
    m24 = got["m24_order"]
    assert m24["corrected"] == 244823040
    assert m24["old_wrong"] == 311351040
    assert m24["factorization"] == "2^10 * 3^3 * 5 * 7 * 11 * 23"
    assert m24["factorization_ok"] is True
    assert m24["void_group_order"] == 244823040
    assert m24["erratum_record_ok"] is True
    assert m24["protocols_have_erratum_and_old_anchor"] is True
    for name in ("Void-Complex_Protocol_v1.md",
                 "census23/Void-Complex_Protocol_v1.md"):
        assert m24["protocols"][name]["body_old_anchor"] is True
    assert got["geometry_rederived"] is False


def test_static_scan_refusals_exactness_and_all_marks():
    report = _report()
    static = report["static"]
    assert static["python_files"] == 4
    assert static["parse_errors"] == []
    assert static["all_parse"] is True
    assert static["float_literals"] == 0
    assert static["float_calls"] == 0
    assert static["numpy_files"] == []
    assert static["random_files"] == []
    assert static["time_files"] == ["void_complex.py"]
    self_static = report["self_static"]
    assert self_static["float_sites"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] is False
    refusals = report["refusals"]
    for key in ("void_geometry_refused", "census23_geometry_refused",
                "wall_clock_time_s_refused", "op_latency_counters_refused",
                "protocol_v1_old_m24_anchor_refused",
                "supplied_scripts_not_run"):
        assert refusals[key] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False
    marks = report["marks"]
    assert marks["count"] == 8
    assert marks["met_count"] == 8
    assert marks["missed"] == []
    assert marks["met"] == [f"F{i}" for i in range(1, 9)]
    assert exactness.module_float_sites(Path(D.__file__)) == {}
    assert exactness.module_certain_float_divisions(Path(D.__file__)) == ()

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
    assert tb.phrase_tool("what is in design track") == "tool design track"
    assert tb.phrase_tool("show the design track audit") == "tool design track"
    assert tb.phrase_tool("read the design track report") == "tool design track"
    assert tb.tool_named("design track") is not None
    got = tb.run_tool("tool design track")
    assert got.ok, got.text
    assert got.text.startswith("design track: marks 8/8 met"), got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["missed"] == []
    assert got.figures["files"] == 23
    assert got.figures["bytes"] == 879674
    assert got.figures["Golay codewords"] == 4096
    assert got.figures["Golay enumerator"] == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert got.figures["cosets"] == 4096
    assert got.figures["weight 4 cosets"] == 1771
    assert got.figures["tetrads"] == 10626
    assert got.figures["sextets"] == 1771
    assert got.figures["orbits"] == 77
    assert got.figures["orbit size"] == 23
    assert got.figures["octad profile 44"] == 15
    assert got.figures["octad profile 311111"] == 384
    assert got.figures["octad profile 2222"] == 360
    assert got.figures["EIO cases"] == 10626
    assert got.figures["EIO failures"] == 0
    assert got.figures["Arm A selection"] == 10626
    assert got.figures["Arm B worst"] == 5
    assert got.figures["Arm C bits"] == 3
    assert got.figures["v1 incidences"] == 7
    assert got.figures["v1 single detected"] == 7084
    assert got.figures["v2 incidences"] == 9
    assert got.figures["v2 single detected"] == 10626
    assert got.figures["v2 double detected"] == 10626
    assert got.figures["v2 triple detected"] == 0
    assert got.figures["changed classes"] == 14
    assert got.figures["corrected mismatches"] == 0
    assert got.figures["M24 order"] == 244823040


def test_cli_marks_first_json_and_unchanged_snapshot():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._design_track(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           23 files, 879674 bytes" in text
    assert "cyclic Golay     4096 codewords" in text
    assert "head-to-head     v1 7 incidences" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._design_track(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == (
        "701f78bd8e9fdac17b5bcbba62f1ae2476a10b147117e87f3a3fa5daaec4e15d")
    assert payload["golay"]["codewords_distinct"] == 4096
    assert payload["clarification"]["arm_A"]["selection_ok"] == 10626
    assert payload["headtohead"]["v2"]["mask_incidences"] == 9
    assert payload["records"]["hole_records"]["changed_classes"] == [
        "AB", "AC", "BB0", "BB1", "BB2", "BB3", "BB4", "BB5", "BB6",
        "BB7", "BB8", "CBout", "CC2", "CC4"]
    assert D.folder_snapshot()["sha256"] == (
        "701f78bd8e9fdac17b5bcbba62f1ae2476a10b147117e87f3a3fa5daaec4e15d")


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
