"""Tests for the supplied Catenary-Hodge folder 01 audit.

The marks F1-F8 and the controls are declared in
``studies/CATENARY_FOLDER_ONE_STUDY.md`` before the audit module exists: the
folder snapshot, the exact ladder enumerators, the full closure counts and the
ternary wrong-field control, the Gray map and 117 block-sum projections, the
zero-syndrome energy and capstone, the ghost census cross-check, the sampled
or fitted claims refused, and ``tool catenary folder one`` with its English
routes and CLI.

*Created 21 December 2026 (Phase 421).*
"""
from __future__ import annotations

import contextlib
import io
import json
from fractions import Fraction
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.substrate import catenary_folder_one as C
from glm_universal.substrate import mog as M


def _report():
    return C.audit()


def test_folder_snapshot_is_exact_and_unchanged():
    snap = _report()["folder"]
    assert snap["files"] == 39
    assert snap["bytes"] == 1221823
    assert snap["python"] == 21
    assert snap["json"] == 7
    assert snap["png"] == 6
    assert snap["markdown"] == 2
    assert snap["ds_store"] == 3
    assert snap["sha256"] == (
        "7a29440f90b5aca0e96699d178a624b46552d2"
        "cab330f94286759e70095c97a5")
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []


def test_ladder_enumerators_and_the_truncated_rung():
    ladder = _report()["ladder"]
    assert ladder["4_2_2"]["weight_enumerator"] == {0: 1, 2: 2, 4: 1}
    assert ladder["8_4_4"]["weight_enumerator"] == {0: 1, 4: 14, 8: 1}
    assert ladder["12_6_6"]["weight_enumerator"] == {
        0: 1, 6: 264, 9: 440, 12: 24}
    assert ladder["12_6_6"]["d"] == 6
    assert ladder["12_6_6"]["matrix_matches_tree"] is True
    assert ladder["14_7"]["weight_enumerator"] == {
        0: 1, 2: 12, 3: 20, 4: 26, 5: 40, 6: 20, 7: 4, 8: 5}
    assert ladder["14_7"]["d"] == 2
    assert ladder["14_7"]["d"] != 4
    assert ladder["24_12_8"]["weight_enumerator"] == {
        0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
    assert ladder["stored_enumerators_match"] is True


def test_full_closure_counts_and_the_ternary_wrong_field_control():
    ladder = _report()["ladder"]
    assert (ladder["4_2_2"]["and_in_code"],
            ladder["4_2_2"]["and_total"]) == (16, 16)
    assert (ladder["8_4_4"]["and_in_code"],
            ladder["8_4_4"]["and_total"]) == (88, 256)
    assert ladder["8_4_4"]["and_rate"] == "11/32"
    assert (ladder["14_7"]["and_in_code"],
            ladder["14_7"]["and_total"]) == (5248, 16384)
    assert ladder["14_7"]["and_rate"] == "41/128"
    assert (ladder["24_12_8"]["and_in_code"],
            ladder["24_12_8"]["and_total"]) == (115648, 16777216)
    assert ladder["24_12_8"]["and_rate"] == "1807/262144"
    ternary = ladder["12_6_6"]
    assert ternary["add_in_code"] == ternary["add_total"] == 531441
    assert ternary["add_rate"] == "1"
    assert ternary["bitwise_xor_hits"] == 3769
    assert ternary["bitwise_xor_rate"] == "3769/531441"
    assert ternary["bitwise_and_hits"] == 32481
    assert ternary["bitwise_and_rate"] == "401/6561"
    stored = ladder["stored_rows"]["[12,6,6]"]
    assert stored["beta_xor"] == "0.004"
    assert stored["beta_and"] == "0.054"
    assert Fraction(stored["beta_xor"]) != Fraction(3769, 531441)
    assert Fraction(stored["beta_and"]) != Fraction(401, 6561)


def test_gray_map_is_a_bijection_and_a_lee_isometry():
    gray = _report()["gray_and_projection"]["gray"]
    assert gray["bijection"] is True
    assert gray["symbol_round_trip"] is True
    assert gray["lee_isometry"] is True
    assert gray["isometry_pairs"] == gray["isometry_total"] == 16
    assert gray["all_vectors_by_symbol_bijection"] is True
    assert gray["stored_round_trip_ok"] is True
    bad = ((0, 0), (0, 1), (1, 0), (1, 1))
    assert any(
        min((a - b) % 4, (b - a) % 4)
        != sum(x != y for x, y in zip(bad[a], bad[b]))
        for a in range(4) for b in range(4))


def test_block_sum_projections_and_stored_z4_verdict():
    got = _report()["gray_and_projection"]
    assert got["projections"]["unique_projections"] == 117
    assert got["projections"]["sum_counts"] == 4096
    assert got["projections"]["stored_matches"] is True
    assert got["stored"]["improvement_factor_min_over_and"] == "0.4"
    assert Fraction(got["stored"]["improvement_factor_min_over_and"]) == (
        Fraction(2, 5))
    assert got["stored"]["improvement_below_2"] is True
    assert got["stored"]["trace_zero"] is True
    assert got["stored"]["non_zero_curvature"] is False
    assert "negative result" in got["stored"]["verdict"]


def test_module2_cross_check_is_exact():
    module2 = _report()["module2"]
    assert module2["identity"]["noise_zero"] == 262144
    assert module2["identity"]["codewords"] == 128
    assert module2["identity"]["ghosts"] == 262016
    assert module2["tree"]["noise_zero"] == 262144
    assert module2["tree"]["codewords"] == 2048
    assert module2["tree"]["ghosts"] == 260096
    assert module2["stored_matches_identity"] is True
    assert module2["stored_lower_than_random"] is False
    assert module2["stored"]["perm_used"] == "identity"
    assert module2["stored"]["octad_verdict"] == "UNIFORM"
    assert module2["tree"]["octad_non_uniform_at_1pc"] is False
    assert Fraction(module2["tree"]["ghost_mean"]) == Fraction(436, 127)
    assert Fraction(module2["tree"]["random_mean"]) == Fraction(
        484837, 130048)
    assert Fraction(module2["stored"]["mean_ghost_radius"]) > Fraction(
        module2["stored"]["mean_random_radius"])


def test_energy_capstone_and_octad_intersections():
    energy = _report()["energy_and_capstone"]
    assert energy["codewords"] == 4096
    assert energy["zero_energy_codewords"] == 4096
    assert energy["nonzero_codewords_zero_energy"] == 4095
    assert energy["H_GT_zero_mod2"] is True
    assert energy["octad_intersection_weights"] == [0, 2, 4, 8]
    assert energy["octad_subset_of_0248"] is True
    assert M.GOLAY.syndrome_int(0) == 0
    assert energy["stored4"]["energy_matches"] is True
    stored = energy["stored_capstone"]
    assert stored["axis_1_form_degree"] == 4
    assert stored["axis_2_projection_kernels"] == 4
    assert stored["axis_3_substrate_hierarchy"] == 5
    assert stored["rosetta_entries"] == 5
    assert stored["total_3axis_cells"] == 80
    assert stored["H_GT_zero_mod2"] is True
    assert stored["all_codewords_zero_syndrome"] is True
    assert stored["steiner_intersection_subset_of_0248"] is True
    assert stored["d_squared_zero_axiom_holds"] is True


def test_sampled_fitted_and_refused_claims():
    fits = _report()["stored_fits"]
    assert fits["n_c"]["computed"] == {
        "from_d_over_n": "13",
        "from_beta_and": "6",
        "from_beta_proj": "13"}
    assert fits["n_c"]["all_match"] is True
    assert C._midpoint(
        [4, 8, 12, 14, 24],
        [Fraction(1, 2), Fraction(1, 2), Fraction(1, 2),
         Fraction(1, 7), Fraction(1, 3)]) == 13
    assert fits["z4"]["fails_2x"] is True
    assert fits["dispersion"]["falsified_below_0_95"] is True
    assert Fraction(fits["dispersion"]["r_squared_E2_vs_RHS"]) < (
        Fraction(95, 100))
    assert fits["bsc"]["below_d_over_2n"] is True
    assert Fraction(fits["bsc"]["T_c_decode_below_0p50"]) < Fraction(1, 6)
    leech = fits["leech"]
    assert leech["n_leech_points"] == 28936
    assert leech["full_kissing_shell"] == 196560
    assert leech["is_full_shell"] is False
    assert leech["top3_isotropic_stored"] is False
    assert leech["verdict_says_isotropic"] is True
    assert leech["verdict_contradiction"] is True
    assert leech["ternary_we_matches"] is True
    assert leech["binary_first12_matches_binomial"] is True
    assert leech["stored_ternary_binary_match"] is False
    assert leech["taken_as_physical"] is False
    assert fits["ubp"]["taken_as_physical"] is False


def test_marks_no_float_site_and_no_float_in_the_report():
    report = _report()
    assert report["marks"]["count"] == 8
    assert report["marks"]["met_count"] == 8
    assert report["marks"]["missed"] == []
    assert exactness.module_float_sites(Path(C.__file__)) == {}
    assert exactness.module_certain_float_divisions(Path(C.__file__)) == ()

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
    assert tb.phrase_tool("what is in catenary hodge folder 01") == (
        "tool catenary folder one")
    assert tb.phrase_tool("show the catenary folder one audit") == (
        "tool catenary folder one")
    assert tb.phrase_tool("read the catenary hodge folder one report") == (
        "tool catenary folder one")
    assert tb.tool_named("catenary folder one") is not None
    got = tb.run_tool("tool catenary folder one")
    assert got.ok, got.text
    assert got.text.startswith("catenary folder one: marks 8/8 met"), got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["missed"] == []
    assert got.figures["files"] == 39
    assert got.figures["Golay AND in code"] == 115648
    assert got.figures["tree truncated AND"] == 5248
    assert got.figures["Gray isometry pairs"] == 16
    assert got.figures["unique projections"] == 117
    assert got.figures["zero-energy codewords"] == 4096
    assert got.figures["module2 tree codewords"] == 2048
    assert got.figures["n_c from d/n"] == "13"
    assert got.figures["Leech points"] == 28936
    assert got.figures["Leech isotropic stored"] is False


def test_cli_marks_first_json_and_unchanged_snapshot():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._catenary_folder_one(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder 01        39 files, 1221823 bytes" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._catenary_folder_one(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == (
        "7a29440f90b5aca0e96699d178a624b46552d2"
        "cab330f94286759e70095c97a5")
    assert payload["ladder"]["12_6_6"]["weight_enumerator"] == {
        "0": 1, "6": 264, "9": 440, "12": 24}
    assert C.folder_snapshot()["sha256"] == (
        "7a29440f90b5aca0e96699d178a624b46552d2"
        "cab330f94286759e70095c97a5")


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
