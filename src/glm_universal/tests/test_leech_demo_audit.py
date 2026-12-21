"""Tests for the leechlean demo folder audit (Phase 433).

*Created 21 December 2026 (Phase 433).*
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path

from glm_universal import tools as T
from glm_universal.reasoning import exactness
from glm_universal.reasoning import leech_demo_audit as A
from glm_universal.runtime import toolbox as tb


class TestLeechDemoAudit(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = A.audit()

    def test_marks_declared_before_the_figures(self):
        report = self.report
        assert A.MARKS == ("M1", "M2", "M3", "M4", "M5", "M6")
        assert A.STUDY_MARKS == (
            "G1", "G2", "G3", "G4", "G5", "G6", "G7", "G8")
        assert report["marks"]["declared"] == list(A.MARKS)
        assert report["marks"]["count"] == 6
        assert report["marks"]["met_count"] == 6
        assert report["marks"]["missed"] == []
        sm = report["study_marks"]
        assert sm["declared"] == list(A.STUDY_MARKS)
        assert sm["met_count"] == 8
        assert sm["missed"] == []
        assert report["preregistration_mismatches"] == []
        assert report["application_gain_claimed"] is False

    def test_folder_snapshot_and_source_scan(self):
        f = self.report["folder"]
        assert f["files"] == 10
        assert f["bytes"] == 36459
        assert f["kinds"] == {"Python": 4, ".txt": 4, ".lean": 2}
        assert f["sha256"] == (
            "cdea94f45eb64850f509eeaf12e820931550f4382d974db43cfdbc20a9042c24")
        assert f["matches_recorded"] is True and f["kinds_match"] is True
        assert f["no_cache"] is True and f["all_parse"] is True
        assert f["parse_errors"] == []
        assert f["home_path_counts"] == {"demo_output.txt": 1}
        assert f["old_home_paths"] == 1
        src = self.report["source"]
        assert src["python_files"] == 4
        assert src["totals"] == {
            "float_literals": 3, "float_calls": 3, "math_calls": 0,
            "math_pi": 0, "hash_calls": 0, "random_calls": 5,
            "write_calls": 1, "clock_calls": 0, "hardcoded_home": 0,
            "lines": 442}
        assert src["numpy_imports"] == 4
        assert src["leechlean_imports"] == 4
        assert src["demo_float_free"] is False
        assert src["write_files"] == ["demo_stitching.py"]
        assert self.report["self_static"]["float_sites"] == 0
        assert self.report["self_static"]["inexact_imports"] == []
        path = Path(A.__file__)
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()

    def test_sample_encode_decode_and_dynamics(self):
        smp = self.report["sample"]
        assert smp["file"] == "sample_Golay_Code.lean"
        assert smp["tree_file"] == "RequestProject/GLM/Golay/Code.lean"
        assert smp["tree_bytes_equal"] is True
        assert smp["tokens"] == 1686
        assert smp["missing_parts"] == 0
        assert smp["all_in_lattice"] is True
        assert smp["addresses_in_lattice"] == 1686
        assert smp["energy_matches"] is True
        assert smp["roundtrip_byte_exact"] is True
        assert smp["energy_total"] == 42200
        assert smp["bits"] == "10550"
        assert smp["path2"] == 450896
        assert smp["shuffled_path2_stored"] == 407056
        assert smp["shuffled_ratio_stored"] == "1.108"
        assert smp["shuffled_ratio_internal"] is True
        assert smp["shuffled_control_refused"] is True
        assert smp["old_home_z_path_recorded"] is True
        assert smp["work_integral"] == [
            -84, 230, 1602, 3370, 3716, 10050, 4010, 558, 5878, -1392,
            -2818, -3202, -3310, -1314, 1228, 430, -942, 1774, 908, 544,
            2254, 72, -166, -876]
        assert smp["work_on_lattice"] is True
        assert smp["work_matches_output"] is True
        assert smp["first6_match_output"] is True
        assert [x["energy"] for x in smp["first6"]] == [
            82, 20, 44, 8, 76, 30]
        assert all(x["output_match"] for x in smp["first6"])
        assert all(smp["output_lines"].values())
        assert smp["exact"] is True

    def test_correction_exact_arithmetic_and_refusal(self):
        co = self.report["correction"]
        assert co["ticks"] == 1686
        assert co["kw_theorem_class_type"] == 2
        assert co["class_type_is_2"] is True
        assert co["script_seed_7"] is True
        assert co["stored_sieve"] == {
            "parity": 0, "golay": 0, "sum": 0, "clean": 1686,
            "sampled": 1686}
        assert co["sieve_internal_arithmetic"] is True
        assert co["stored_syndrome"] == {
            "class_changing": 1686, "n": 1686, "error_type2": 1686}
        assert co["syndrome_internal_arithmetic"] is True
        assert co["stored_detection"] == {
            "detected": 1686, "corrupted": 1686, "false_alarms": 0}
        assert co["detection_internal_arithmetic"] is True
        sc = co["stored_correction"]
        assert sc["correct"] == 1670 and sc["total"] == 1686
        assert sc["fraction"] == "835/843"
        assert sc["percent_1dp"] == "99.1"
        assert sc["stored_class_lookup"] == 4
        assert co["correction_internal_arithmetic"] is True
        assert co["random_run_refused"] is True
        assert co["exact"] is True

    def test_stitching_transform_classification_and_projection(self):
        st = self.report["stitching"]
        assert st["transform_exact"] is True
        assert st["ticks"] == 1746
        assert st["structural_ticks"] == 1053
        assert st["tick_counts"] == {
            "context_verified": 1741, "part_known": 0, "new": 5}
        assert st["join_counts"] == {"known": 1736, "new": 9}
        assert st["tick_seq_match"] is True
        assert st["join_seq_match"] is True
        assert st["new_parts_count_sum"] == 5
        assert st["new_energies"] == [78, 90, 86, 88]
        assert st["new_address_prefixes"] == [
            [18, 0, 0, 0], [18, 0, 0, 0], [0, 0, 18, 0], [0, 0, 18, 2]]
        assert [x["count"] for x in st["new_parts"]] == [1, 1, 2, 1]
        assert [x["actual_count"] for x in st["new_parts"]] == [1, 1, 2, 1]
        assert all(x["address_valid"] for x in st["new_parts"])
        assert st["new_addresses_distinct"] is True
        assert st["new_addresses_clear_codebook"] is True
        assert st["new_parts_ok"] is True
        assert st["all_tokens_addressed"] is True
        assert st["all_on_lattice"] is True
        assert st["projection_byte_exact"] is True
        assert st["context_examples_match"] is True
        assert [x["library_count"] for x in st["contexts"]] == [
            324, 133, 109, 329, 24, 324]
        assert all(x["output_match"] for x in st["contexts"])
        assert st["output_matches"] is True
        assert st["sampled_query_refused"] is True
        assert st["exact"] is True

    def test_directed_moves_and_proof_journey(self):
        mv = self.report["moves"]
        assert mv["distinct_moves"] == 80361
        assert mv["total_moves"] == 1487183
        assert mv["mean_norm2"] == "17509696/26787"
        assert mv["mean_norm2_rounded"] == "654"
        assert mv["median_norm2"] == 592
        assert mv["top50_count"] == 581288
        assert mv["top50_share"] == "581288/1487183"
        assert mv["top50_percent_rounded"] == "39"
        assert mv["top6_matches_output"] is True
        assert [(x["count"], x["norm2"], x["class_type"], x["u"], x["v"])
                for x in mv["top6"]] == [
            (50931, 176, 3, "ws: ", "sym:("),
            (47193, 144, 3, "sym:,", "ws: "),
            (40012, 208, 3, "ws: ", "sym::"),
            (36325, 208, 3, "sym::", "ws: "),
            (34112, 128, 4, "sym:)", "ws: "),
            (22880, 160, 4, "ws:\n", "ws:  ")]
        assert mv["distinct_move_classes"] == 63257
        assert mv["moves_per_class_mean"] == "80361/63257"
        assert mv["moves_per_class_2dp"] == "1.27"
        assert mv["class_type_census"] == {
            "0": 1, "2": 526, "3": 39992, "4": 39842}
        assert mv["class_type_census_matches"] is True
        assert mv["class_law_top2"] is True
        assert mv["stored_null_norm2_mean"] == 954
        assert mv["random_pair_null_refused"] is True
        assert mv["class_pairing_sample_refused"] is True
        assert mv["output_matches"] is True
        assert mv["exact"] is True
        jr = self.report["journey"]
        assert jr["ticks"] == 216
        assert jr["statement_ticks"] == 39 and jr["proof_ticks"] == 177
        assert jr["energy_statement"] == "950/39"
        assert jr["energy_proof"] == "4282/177"
        assert jr["energy_statement_rounded"] == "24"
        assert jr["energy_proof_rounded"] == "24"
        assert jr["move_mean"] == "11344/43"
        assert jr["move_mean_rounded"] == "264"
        assert jr["class_types"] == {"2": 1, "3": 103, "4": 111}
        assert jr["net2"] == 368
        assert jr["tortuosity"] == "3545/23"
        assert jr["tortuosity_1dp"] == "154.1"
        assert [x["norm2"] for x in jr["first8"]] == [
            224, 176, 160, 336, 384, 480, 544, 160]
        assert jr["first8_all_known"] is True
        assert jr["output_matches"] is True
        assert jr["stored_corpus_median_1dp"] == "100.0"
        assert jr["stored_corpus_ctrl_1dp"] == "85.8"
        assert jr["stored_corpus_medians_refused"] is True
        assert [x["percent_1dp"] for x in jr["stored_models"]] == [
            "40.6", "45.8", "38.8", "42.1"]
        assert jr["stored_models_match_output"] is True
        assert jr["stored_move_models_refused"] is True
        assert jr["exact"] is True

    def test_perturbations_and_refusals(self):
        pert = self.report["perturbations"]
        assert pert == {
            "wrong_sample_energy_refused": True,
            "sample_address_off_lattice_refused": True,
            "wrong_stitched_transform_refused": True,
            "new_part_collision_refused": True,
            "wrong_journey_class_type_refused": True,
            "wrong_top_move_count_refused": True,
            "all_refused": True}
        ref = self.report["refusals"]
        assert ref["held_checks_run"] is False
        assert ref["lean_verified"] is False
        refused = [k for k, v in ref.items()
                   if k not in ("held_checks_run", "lean_verified")]
        assert len(refused) == 8
        assert all(ref[k] is True for k in refused)

    def test_tool_routes_and_command_line(self):
        tool = next(t for t in tb.TOOLS if t.name == "leech demo")
        assert tool.module == "reasoning.leech_demo_audit"
        assert tool.study == "studies/LEECH_DEMO_STUDY.md"
        routes = {
            "what is the leechlean demo": "tool leech demo",
            "show the leechlean demo folder": "tool leech demo folder",
            "show the leechlean demo sample": "tool leech demo sample",
            "what does the leechlean demo correction show":
                "tool leech demo correction",
            "what does the leechlean demo stitching show":
                "tool leech demo stitching",
            "what does the leechlean demo moves show":
                "tool leech demo moves",
            "what does the leechlean demo journey show":
                "tool leech demo journey",
            "what does the leechlean demo refuse":
                "tool leech demo refusals",
        }
        for question, expected in routes.items():
            assert tb.phrase_tool(question) == expected, question
        got = tb.run_tool("tool leech demo")
        assert got.ok, got.text
        assert "leech demo: marks 6/6 met" in got.text
        assert "study G 8/8 met" in got.text
        assert "10 files" in got.text
        assert "1686 tokens" in got.text
        assert "80361 over 1487183" in got.text
        assert "no new application gain" in got.text
        assert got.figures["perturbations refused"] is True
        assert got.figures["application gain claimed"] is False
        got_sample = tb.run_tool("tool leech demo sample")
        assert got_sample.ok, got_sample.text
        assert "byte-exact round trip True" in got_sample.text
        refused = tb.run_tool("tool leech demo bogus")
        assert refused.ok is False
        assert "is not one of demo" in refused.text

        class Args:
            what = "moves"
            json = False

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert T._leech_demo(Args()) == 0
        assert "80361 distinct directed moves" in out.getvalue()
        out_json = io.StringIO()
        args_json = Args()
        args_json.json = True
        with contextlib.redirect_stdout(out_json):
            assert T._leech_demo(args_json) == 0
        assert '"distinct_moves": 80361' in out_json.getvalue()
        parsed = T._parser().parse_args(["leech-demo", "journey", "--json"])
        assert parsed.what == "journey" and parsed.json is True
        assert parsed.handler is T._leech_demo


if __name__ == "__main__":
    unittest.main()
