"""Tests for the leechlean engine folder audit (Phase 432)."""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path

from glm_universal import tools as T
from glm_universal.reasoning import exactness
from glm_universal.reasoning import leech_engine_audit as A
from glm_universal.runtime import toolbox as tb


class TestLeechEngineAudit(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = A.audit()

    def test_marks_declared_before_the_figures(self):
        report = self.report
        assert A.MARKS == ("M1", "M2", "M3", "M4", "M5", "M6")
        assert A.STUDY_MARKS == (
            "H1", "H2", "H3", "H4", "H5", "H6", "H7", "H8")
        assert report["marks"]["declared"] == list(A.MARKS)
        assert report["marks"]["count"] == 6
        assert report["marks"]["met_count"] == 6
        assert report["marks"]["missed"] == []
        sm = report["study_marks"]
        assert sm["declared"] == list(A.STUDY_MARKS)
        assert sm["met_count"] == 6
        assert sm["missed"] == ["H5", "H6"]
        assert [m["mark"] for m in report["preregistration_mismatches"]] == [
            "H5", "H6"]

    def test_folder_snapshot_and_source_scan(self):
        report = self.report
        f = report["folder"]
        assert f["files"] == 14
        assert f["bytes"] == 125648
        assert f["kinds"] == {"Python": 14}
        assert f["sha256"] == (
            "d9543bd6f3ff399e229f7aa90f510cee4faf17fa895e32495d8fce98be9e93bd")
        assert f["matches_recorded"] is True
        assert f["no_cache"] is True and f["all_parse"] is True
        assert f["parse_errors"] == []
        src = report["source"]
        assert src["python_files"] == 14
        assert src["totals"] == {
            "float_literals": 52, "float_calls": 21, "math_calls": 5,
            "math_pi": 0, "hash_calls": 1, "random_calls": 24,
            "write_calls": 1, "clock_calls": 0, "hardcoded_home": 0,
            "lines": 3095}
        assert src["engine_float_free"] is False
        assert len(src["float_files"]) == 10
        assert len(src["numpy_files"]) == 11
        assert src["scipy_files"] == ["correction.py", "embed.py"]
        assert src["math_files"] == ["addressing.py", "parts_stats.py"]
        assert src["hash_files"] == ["embed.py"]
        assert len(src["random_files"]) == 6
        assert src["write_files"] == ["library.py"]
        assert report["self_static"]["float_sites"] == 0
        assert report["self_static"]["inexact_imports"] == []
        path = Path(A.__file__)
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()

    def test_codebook_and_summary(self):
        cb = self.report["codebook"]
        check = cb["check"]
        assert check["entries"] == 39992
        assert check["distinct_addresses"] == 39992
        assert check["all_length_24"] is True
        assert check["all_integers"] is True
        assert check["all_in_leech"] is True
        assert check["not_in_leech"] == 0
        assert check["energy_mismatches"] == 0
        assert check["energy_ok"] is True
        assert check["granularity_counts"] == {
            "token": 29422, "bigram": 10421, "frame": 63, "tactic": 86}
        assert cb["token_count_total"] == 1487625
        assert check["displaced"] == 3659
        assert cb["top5"] == [
            {"part": "ws: ", "count": 526563},
            {"part": "ws:\n", "count": 59596},
            {"part": "sym:(", "count": 59039},
            {"part": "sym:)", "count": 59039},
            {"part": "sym:,", "count": 49218}]
        assert cb["top50_matches"] is True
        assert cb["coverage_calc"] == {
            "10": "0.4008", "100": "0.6212",
            "1000": "0.8191", "10000": "0.9618"}
        assert cb["coverage_match"] is True
        assert cb["landmarks_match"] is True
        assert cb["shell_histogram_match"] is True
        assert cb["integer_fields_match"] is True
        assert all(cb["summary_matches"].values())

    def test_coset_counts_and_minimum_distance(self):
        co = self.report["coset"]
        assert co["parts"] == 39992
        assert co["occupied_classes"] == 39390
        assert co["occupancy_histogram"] == {
            "1": 38801, "2": 577, "3": 11, "4": 1}
        assert co["occupancy_matches"] is True
        assert co["class_types_of_codebook"] == {
            "2": 414, "3": 19617, "4": 19359}
        assert co["types_match"] is True
        assert co["granularity_matches"] is True
        pair = co["min_distance_pair"]
        assert pair["part_a"] == "b:ident:Bool.and_eq_true|sym:]"
        assert pair["part_b"] == "b:ident:rcases|ident:List.mem_append.1"
        assert pair["norm2"] == 32
        assert co["min_distance2"] == 32
        assert co["min_distance2_exact_32"] is True
        assert co["stored_min_dist2"] == "32.00000000000001"
        assert co["stored_min_dist2_is_float_artifact"] is True
        assert co["stored_packing_radius"] == "2.8284271247461903"
        assert co["packing_radius_squared_exact"] == 8
        assert co["parts_over_occupied"] == "39992/39390"
        assert co["parts_per_class_mean_reduced"] == "19996/19695"
        assert co["stored_parts_per_class_mean"] == "1.0152830667682153"
        assert len(co["stored_floats_refused"]) == 3

    def test_experiments_and_sample_stream(self):
        ex = self.report["experiments"]
        codec = ex["codec"]
        assert codec["files"] == 442
        assert codec["exact_round_trips"] == 442
        assert codec["n_failures"] == 0
        assert codec["n_tokens"] == 1487625
        assert codec["raw_bytes"] == 4830283
        assert codec["address_stream_bytes_int8"] == 35703000
        assert codec["stream_bytes_match"] is True
        assert codec["expansion_factor_exact"] == "35703000/4830283"
        assert codec["expansion_factor_3dp"] == "7.391"
        dyn = ex["dynamics"]
        assert dyn["token_total"] == 1487625
        assert dyn["weighted_energy"] == 38601590
        assert dyn["stored_total_energy"] == "38601590.0"
        assert dyn["total_energy_exact_match"] is True
        assert dyn["mean_energy_per_tick"] == "7720318/297525"
        lib = ex["library"]
        assert lib["parts"] == 29422
        assert lib["parts_equal_token_parts"] is True
        assert lib["edges"] == 80375
        assert lib["edges_unique"] is True
        assert lib["contexts"] == 55269
        assert lib["edge_count_total"] == 1487183
        assert lib["edge_count_total_is_tokens_minus_files"] is True
        assert lib["stored_library_match"] is True
        st = lib["stitch"]
        assert st["ticks"] == 1746
        assert st["join_seq_len"] == 1745
        assert st["tick_counts"] == {"c": 1741, "n": 5}
        assert st["join_counts"] == {"k": 1736, "n": 9}
        assert st["new_parts"] == 4
        assert st["new_parts_count_sum"] == 5
        assert st["new_addresses_valid"] is True
        assert st["new_addresses_distinct"] is True
        assert st["new_addresses_clear_codebook"] is True
        assert st["ctx_examples"] == 8
        assert st["ctx_examples_match"] is True
        assert st["stored_stitch_matches"] is True
        smp = ex["sample"]
        assert smp["file"] == "RequestProject/GLM/Golay/Code.lean"
        assert smp["file_matches"] is True
        assert smp["ticks"] == 120
        assert smp["tree_tokens"] == 1686
        assert smp["sample_ok"] is True

    def test_graph_correction_and_shared_joins(self):
        gr = self.report["graph"]
        sub = gr["file_subgraph"]
        assert sub["nodes"] == 137
        assert sub["edges"] == 415
        assert sub["node_address_matches"] == 137
        assert sub["node_energy_matches"] == 137
        assert sub["node_constituent_matches"] == 137
        assert sub["edges_nodes_ok"] is True
        assert sub["edges_norm_matches"] == 415
        assert sub["edges_type_matches"] == 415
        assert sub["exact"] is True
        eg = gr["exp_graph"]
        assert eg["n_parts"] == 20458
        assert eg["structural_parts"] == 20458
        assert eg["n_parts_matches"] is True
        assert eg["constituent_census"] == {
            "number": 1757, "string": 326, "symbol": 131, "word": 18244}
        assert eg["constituent_census_matches"] is True
        sh = gr["shared_joins"]
        assert sh["total"] == 25
        assert sh["matched"] == 5
        assert sh["refused"] == 20
        assert sh["all_match"] is False
        assert len(sh["matched_pairs"]) == 5
        corr = self.report["correction"]
        ci = corr["internal"]
        assert ci["n_tokens"] == 2800
        assert ci["n_files"] == 14
        assert ci["conditions"] == 12
        assert ci["sieve_sums"] == [1500]
        assert ci["sieve_total"] == 1500
        assert ci["issues"] == []
        assert ci["internal_identities_ok"] is True
        assert ci["models"] == ["burst", "flip_k", "jitter", "slip"]
        assert corr["stored_rate_fields_refused"] == 48
        assert corr["sampled_run_refused"] is True

    def test_perturbations_and_refusals(self):
        pert = self.report["perturbations"]
        assert pert == {
            "wrong_energy_refused": True,
            "address_off_lattice_refused": True,
            "duplicate_address_refused": True,
            "token_total_off_by_one_refused": True,
            "truncated_stitch_refused": True,
            "wrong_class_type_refused": True,
            "all_refused": True}
        ref = self.report["refusals"]
        assert ref["held_checks_run"] is False
        assert ref["lean_verified"] is False
        refused = [k for k, v in ref.items()
                   if k not in ("held_checks_run", "lean_verified")]
        assert len(refused) == 12
        assert all(ref[k] is True for k in refused)

    def test_tool_routes_and_command_line(self):
        tool = next(t for t in tb.TOOLS if t.name == "leech engine")
        assert tool.module == "reasoning.leech_engine_audit"
        assert tool.study == "studies/LEECH_ENGINE_STUDY.md"
        routes = {
            "what is the leechlean engine": "tool leech engine",
            "show the leechlean engine codebook":
                "tool leech engine codebook",
            "what are the leechlean engine coset counts":
                "tool leech engine cosets",
            "what are the leechlean engine stored experiments":
                "tool leech engine experiments",
            "what does the leechlean engine graph show":
                "tool leech engine graph",
            "what do the leechlean engine correction records show":
                "tool leech engine correction",
            "what does the leechlean engine refuse":
                "tool leech engine refusals",
        }
        for question, expected in routes.items():
            assert tb.phrase_tool(question) == expected, question
        got = tb.run_tool("tool leech engine")
        assert got.ok, got.text
        assert "leech engine: marks 6/6 met" in got.text
        assert "study H 6/8 met" in got.text
        assert "14 Python files" in got.text
        assert "39992 distinct Leech addresses" in got.text
        assert "5 of 25 match" in got.text
        assert got.figures["perturbations refused"] is True
        got_graph = tb.run_tool("tool leech engine graph")
        assert got_graph.ok, got_graph.text
        assert "5 of 25 match library core counts" in got_graph.text
        refused = tb.run_tool("tool leech engine bogus")
        assert refused.ok is False
        assert "is not one of engine" in refused.text

        class Args:
            what = "cosets"
            json = False

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert T._leech_engine(Args()) == 0
        assert "39390 occupied" in out.getvalue()
        out_json = io.StringIO()
        args_json = Args()
        args_json.json = True
        with contextlib.redirect_stdout(out_json):
            assert T._leech_engine(args_json) == 0
        assert '"occupied_classes": 39390' in out_json.getvalue()
        parsed = T._parser().parse_args(["leech-engine", "graph", "--json"])
        assert parsed.what == "graph" and parsed.json is True
        assert parsed.handler is T._leech_engine


if __name__ == "__main__":
    unittest.main()
