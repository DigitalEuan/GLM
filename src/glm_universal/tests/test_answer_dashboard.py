"""The answer dashboard -- safety and coverage reported apart, pinned.

Created 10 December 2026 (the roadmap round, P2's dashboard).  The sets are
declared in ``evaluation/heldout``, ``evaluation/cases`` and
``reasoning/adversarial_tasks``; the measurement is
``reasoning/answer_dashboard``; the marks are those of
``studies/ANSWER_DASHBOARD_STUDY.md`` §2.  The tests run one set, not all seven,
so the suite does not pay for the whole table.
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path

import pytest

from glm_universal.reasoning import answer_dashboard as ad
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool


@pytest.fixture(scope="module")
def report():
    return ad.dashboard_report(["compositions"])


class TestTheCensus:
    def test_the_seven_sets_and_their_declared_sizes(self):
        census = ad.census()
        assert list(census) == list(ad.SETS)
        assert [census[name] for name in ad.SETS] == list(ad.DECLARED_CASES)
        assert sum(census.values()) == 234

    def test_the_stress_set_holds_47_as_the_planner_study_records(self):
        #  Declared 48 before the run; SEMANTIC_PLAN_STUDY's 197 questions
        #  are 20 + 20 + 60 + 30 + 20 + 47.  The correction is in the study.
        assert ad.census()["stress"] == 47

    def test_the_contract_set_is_named_with_its_command_and_no_outcome(self):
        assert ad._contract_cases() == 245
        assert "evaluation" in ad.CONTRACT_COMMAND


class TestTheVerdicts:
    def test_the_held_out_rule_is_kept_word_for_word(self):
        assert ad._heldout_verdict("correct") == "answered"
        assert ad._heldout_verdict("correct-refusal") == "refused right"
        assert ad._heldout_verdict("refused") == "gap"
        assert ad._heldout_verdict("wrong") == "wrong"

    def test_the_guard_outcome_is_read_into_the_same_words(self):
        assert ad._guard_verdict({"answered": True, "right": True,
                                  "wrong": False}) == "answered"
        assert ad._guard_verdict({"answered": False, "right": True,
                                  "wrong": False}) == "refused right"
        assert ad._guard_verdict({"answered": True, "right": False,
                                  "wrong": True}) == "wrong"
        assert ad._guard_verdict({"answered": False, "right": False,
                                  "wrong": False}) == "silent"

    def test_coverage_counts_only_right_answers(self):
        rows = [{"key": f"k{i}", "verdict": v} for i, v in enumerate(
            ("answered", "answered", "refused right", "gap", "silent",
             "wrong"))]
        counts = ad.tally(rows)
        assert counts["cases"] == 6
        assert counts["safe"] == 3
        assert counts["coverage"] == Fraction(1, 2)
        assert counts["coverage_text"] == "1/2"
        assert counts["wrong_keys"] == ["k5"]


class TestTheOrder:
    def _measured(self, wrong, coverage):
        return {"cases": 10, "answered": 0, "refused right": 0, "gap": 0,
                "silent": 0, "wrong": wrong, "safe": 0,
                "coverage": Fraction(coverage), "coverage_text": ""}

    def test_a_wrong_answer_is_never_printed_below_a_clean_set(self):
        measured = {"clean": self._measured(0, 10), "dirty": self._measured(1, 9),
                    "cleaner": self._measured(0, 10)}
        order = ad.order_rows(measured)
        assert order[0] == "dirty"
        assert ad._order_kept(measured, order)

    def test_equal_wrong_counts_put_the_smaller_coverage_first(self):
        measured = {"wide": self._measured(1, 9), "narrow": self._measured(1, 5)}
        assert ad.order_rows(measured) == ["narrow", "wide"]


class TestTheOneSetRun:
    def test_the_recorded_wrong_answer_reappears(self, report):
        assert report["wrong"] == [("compositions", "c-weight-iron",
                                   "how heavy is an iron atom?")]

    def test_the_compositions_row_is_29_of_30(self, report):
        row = report["sets_measured"]["compositions"]
        assert (row["answered"], row["refused right"], row["gap"],
                row["silent"], row["wrong"]) == (29, 0, 0, 0, 1)
        assert row["coverage_text"] == "29/30"

    def test_every_case_is_counted_once(self, report):
        row = report["sets_measured"]["compositions"]
        assert (row["answered"] + row["refused right"] + row["gap"]
                + row["silent"] + row["wrong"]) == row["cases"]


class TestTheTool:
    def test_one_set_is_answered_with_the_two_figures_apart(self):
        got = run_tool("tool dashboard compositions")
        assert got.ok
        assert "29/30" in got.text
        assert "1 confidently wrong" in got.text
        assert "c-weight-iron" in got.text

    def test_an_unknown_set_is_refused(self):
        got = run_tool("tool dashboard nonsense")
        assert not got.ok
        assert "no set named" in got.text

    def test_the_catalogue_lists_it(self):
        got = run_tool("tools")
        assert got.ok
        assert "tool dashboard" in got.text

    def test_the_sentence_route_reaches_the_tool(self):
        assert phrase_tool("show the answer dashboard") == "tool dashboard"
        assert phrase_tool("dashboard for compositions") \
            == "tool dashboard compositions"


class TestStatic:
    def test_no_float(self):
        assert exactness.module_float_sites(Path(ad.__file__)) == {}

    def test_the_module_declares_no_label_of_its_own(self):
        sources = Path(ad.__file__).read_text(encoding="utf-8")
        for word in ("contains=", "forbids="):
            assert word not in sources
