"""Tests for the pre-registered leechlean representation diagnostic (Phase 434).

*Created 21 December 2026 (Phase 434).*
*Altered 31 December 2026 (Phase 544): the corpus is the 444-file Lean tree after
`Attention.lean` and `HiddenMemory.lean` are added; the split and all prediction
counts are updated to the live report.*
"""

from __future__ import annotations

import contextlib
import io
import unittest
from pathlib import Path

from glm_universal import tools as T
from glm_universal.reasoning import exactness
from glm_universal.reasoning import leech_ablation as la
from glm_universal.runtime import toolbox as tb


class TestLeechAblation(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = la.report()

    def test_marks_declared_before_the_figures(self):
        report = self.report
        assert la.MARKS == (
            "B1", "B2", "B3", "B4", "B5", "B6", "B7", "B8")
        assert report["marks"]["declared"] == list(la.MARKS)
        assert report["marks"]["count"] == 8
        assert report["marks"]["met_count"] == 8
        assert report["marks"]["missed"] == []
        assert report["application_gain_claimed"] is False
        assert "plain text 95931" in report["verdict"]

    def test_split_training_and_hygiene(self):
        sp = self.report["split"]
        assert sp["files"] == 444
        assert sp["train_count"] == 370
        assert sp["test_count"] == 74
        assert sp["disjoint"] is True and sp["complete"] is True
        tr = self.report["training"]
        assert tr["transitions"] == 1290706
        assert tr["lex_exact"] == 370
        assert tr["train_files"] == 370
        ct = self.report["context"]
        assert ct["size"] == 1024
        assert ct["K"] == 5
        assert ct["all_in_codebook"] is True
        assert ct["parts_with_features"] == 1024
        hy = self.report["hygiene"]
        assert hy["source_files_unchanged"] is True
        assert hy["codebook_unchanged"] is True
        assert hy["no_cache"] is True
        assert hy["item_unchanged"] is True
        assert hy["cache_before"] == [] and hy["cache_after"] == []
        assert self.report["evaluation"]["test_lex_exact"] == 74

    def test_raw_features_are_exact_and_training_only(self):
        fe = self.report["features"]
        assert fe["dimensions"] == 24
        assert len(fe["roles"]) == 8
        assert len(fe["landmarks"]) == 16
        assert len(fe["landmark_counts"]) == 16
        assert fe["window"] == 40
        assert fe["input_files_are_training"] is True
        assert fe["test_files_used"] == 0
        assert fe["all_integers"] is True
        assert fe["all_24"] is True
        assert fe["structural_tokens"] == 730273
        assert len(fe["feature_digest"]) == 64

    def test_codebook_and_class_controls(self):
        cb = self.report["codebook"]
        assert cb["parts"] == 39992
        assert cb["distinct_addresses"] == 39992
        assert cb["all_in_leech"] is True
        assert cb["energies_ok"] is True
        ca = self.report["class_assignments"]
        assert ca["current_words"] == 39992
        assert ca["current_distinct"] == 39390
        assert ca["occupied_classes"] == 39390
        assert ca["occupancy"] == {
            "1": 38801, "2": 577, "3": 11, "4": 1}
        assert ca["unique_distinct"] == 39992
        assert ca["unique_keeps_first"] is True
        assert ca["changed_from_current"] == 602
        assert ca["random_same_multiset"] is True
        assert ca["random_differs"] is True

    def test_exact_prediction_counts_and_rates(self):
        ev = self.report["evaluation"]
        assert ev["total"] == 232995
        assert ev["hits"] == {
            "plain_text": 95931,
            "raw_features": 79327,
            "current_codebook": 78872,
            "current_class": 73231,
            "unique_class": 73231,
            "random_class": 76510,
        }
        assert ev["schemes"]["plain_text"]["rate"] == "31977/77665"
        assert ev["schemes"]["plain_text"]["percent_1dp"] == "41.2"
        assert ev["schemes"]["raw_features"]["percent_1dp"] == "34.0"
        assert ev["schemes"]["current_codebook"]["percent_1dp"] == "33.9"
        assert ev["schemes"]["current_class"]["percent_1dp"] == "31.4"
        assert ev["schemes"]["unique_class"]["percent_1dp"] == "31.4"
        assert ev["schemes"]["random_class"]["percent_1dp"] == "32.8"
        d = ev["differences"]
        assert d["raw_features_minus_plain_text"] == -16604
        assert d["current_codebook_minus_plain_text"] == -17059
        assert d["current_class_minus_plain_text"] == -22700
        assert d["unique_class_minus_plain_text"] == -22700
        assert d["random_class_minus_plain_text"] == -19421
        assert d["unique_class_minus_current_class"] == 0
        assert d["random_class_minus_unique_class"] == 3279
        assert d["best"] == "plain_text"

    def test_perturbations_refusals_and_exactness(self):
        pe = self.report["perturbations"]
        assert pe == {
            "wrong_transition_count_refused": True,
            "duplicate_unique_class_refused": True,
            "same_random_assignment_refused": True,
            "all_refused": True,
        }
        ref = self.report["refusals"]
        assert ref["held_checks_run"] is False
        assert ref["lean_verified"] is False
        assert ref["stored_measurement_not_retaken"] is True
        assert ref["stored_move_models_not_read"] is True
        st = self.report["self_static"]
        assert st["float_sites"] == {}
        assert st["certain_float_divisions"] == ()
        assert st["imports_supplied"] is False
        assert st["inexact_imports"] == []
        path = Path(la.__file__)
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()

    def test_tool_routes_and_command_line(self):
        tool = next(t for t in tb.TOOLS if t.name == "leech ablation")
        assert tool.module == "reasoning.leech_ablation"
        assert tool.study == "studies/LEECH_ABLATION_STUDY.md"
        routes = {
            "what is the leechlean diagnostic": "tool leech ablation",
            "what does the leechlean diagnostic compare":
                "tool leech ablation schemes",
            "what is the leechlean diagnostic result":
                "tool leech ablation result",
            "what does the leechlean diagnostic refuse":
                "tool leech ablation refusals",
        }
        for question, expected in routes.items():
            assert tb.phrase_tool(question) == expected, question
        got = tb.run_tool("tool leech ablation result")
        assert got.ok, got.text
        assert "leech ablation: marks 8/8 met" in got.text
        assert "plain_text 95931/232995 (41.2%)" in got.text
        assert "random_class 76510/232995 (32.8%)" in got.text
        assert got.figures["best"] == "plain_text"
        refused = tb.run_tool("tool leech ablation bogus")
        assert refused.ok is False
        assert "is not one of diagnostic" in refused.text

        class Args:
            what = "result"
            json = False

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert T._leech_ablation(Args()) == 0
        assert "plain_text" in out.getvalue()
        args_json = Args()
        args_json.json = True
        out_json = io.StringIO()
        with contextlib.redirect_stdout(out_json):
            assert T._leech_ablation(args_json) == 0
        assert '"plain_text": 95931' in out_json.getvalue()
        parsed = T._parser().parse_args(
            ["leech-ablation", "schemes", "--json"])
        assert parsed.what == "schemes" and parsed.json is True
        assert parsed.handler is T._leech_ablation

    def test_tool_topics_and_bad_arguments_refused(self):
        for topic, needle in (
                ("schemes", "K=5 nearest other context parts"),
                ("diagnostic", "split 370 train / 74 test files"),
                ("refusals", "three perturbations refused True")):
            got = tb.run_tool(f"tool leech ablation {topic}")
            assert got.ok, got.text
            assert needle in got.text, (topic, got.text)
        missing = tb.run_tool("tool leech ablation")
        assert missing.ok is True
        assert "classes" in missing.text
        assert "plain text 95931" in missing.text

        class BadArgs:
            what = "bogus"
            json = False

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert T._leech_ablation(BadArgs()) == 1
        assert "not one of diagnostic" in out.getvalue()
        bad_json = BadArgs()
        bad_json.json = True
        out_json = io.StringIO()
        with contextlib.redirect_stdout(out_json):
            assert T._leech_ablation(bad_json) == 1
        assert "not one of diagnostic" in out_json.getvalue()

        class ResultArgs:
            what = "result"
            json = False

        out_r = io.StringIO()
        with contextlib.redirect_stdout(out_r):
            assert T._leech_ablation(ResultArgs()) == 0
        assert "verdict" in out_r.getvalue()
        assert "random_class" in out_r.getvalue()

        parsed = T._parser().parse_args(["leech-ablation"])
        assert parsed.what == "" and parsed.json is False


if __name__ == "__main__":
    unittest.main()
