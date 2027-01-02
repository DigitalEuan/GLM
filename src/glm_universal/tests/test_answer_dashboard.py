"""The answer dashboard -- safety and coverage reported apart, pinned.

Created 10 December 2026 (the roadmap round, P2's dashboard).  Phase 440
(Task 2, SCORED_SETS_TWO_STUDY) fixed the lcm answer to carry `= 0`, so the
declared form miss is now an answered case: stress reads 40/47 with 0 wrong and
0 form miss, while the declared guard stays pinned and D7 holds.

*Last altered 28 December 2026 (T12: stress is now 47 of 47 safe -- 41
answered and 6 refused right -- so coverage prints 1/1).*  The sets are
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


@pytest.fixture(scope="module")
def stress():
    return ad.dashboard_report(["stress"])


class TestTheCensus:
    def test_the_seven_sets_and_their_declared_sizes(self):
        census = ad.census()
        assert list(census) == list(ad.SETS)
        assert [census[name] for name in ad.SETS] == list(ad.DECLARED_CASES)
        assert sum(census.values()) == 262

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

    def test_a_form_miss_is_its_own_verdict(self):
        assert "form miss" in ad.VERDICTS
        assert ad.VERDICTS[-1] == "form miss"

    def test_a_number_is_read_whole(self):
        #  ``10`` is one number, not ``1`` and ``0``: the guard's point, kept.
        assert ad._numbers("the answer is 10, not 1") == ("10", "1")
        assert ad._numbers("0") == ("0",)
        assert ad._numbers("2.5 or 5/2") == ("2.5", "5/2")

    def test_a_declared_form_miss_needs_the_value_in_the_answer(self):
        assert ad.form_miss("stress", "s-lcm-zero", "0")
        assert ad.form_miss("stress", "s-lcm-zero", "10") is None
        assert ad.form_miss("stress", "c-weight-iron", "0") is None
        assert ad.form_miss("compositions", "s-lcm-zero", "0") is None

    def test_a_form_miss_is_neither_coverage_nor_a_wrong_answer(self):
        rows = [{"key": "a", "verdict": "answered"},
                {"key": "b", "verdict": "form miss"},
                {"key": "c", "verdict": "wrong"}]
        counts = ad.tally(rows)
        assert (counts["form miss"], counts["wrong"]) == (1, 1)
        assert counts["safe"] == 1
        assert counts["coverage_text"] == "1/3"
        assert counts["wrong_keys"] == ["c"]
        assert counts["form_miss_keys"] == ["b"]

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
                + row["silent"] + row["wrong"]
                + row["form miss"]) == row["cases"]


class TestTheFormMissRun:
    """A declared form miss counted apart; after Task 2 the lcm answer is right."""

    def test_the_stress_set_has_no_wrong_answer_and_no_form_miss_now(
            self, stress):
        row = stress["sets_measured"]["stress"]
        assert (row["wrong"], row["form miss"]) == (0, 0)
        assert row["form_miss_keys"] == []
        assert stress["wrong"] == []
        assert [key for _, key, _ in stress["form_miss"]] == []
        #  The declared guard stays: 0 is a declared value, 10 is still not.
        assert ad.form_miss("stress", "s-lcm-zero", "0") is not None
        assert ad.form_miss("stress", "s-lcm-zero", "10") is None

    def test_the_coverage_does_not_count_it(self, stress):
        #  The lcm answer now carries `= 0`: 41 answered + 6 refused right.
        assert stress["sets_measured"]["stress"]["coverage_text"] == "1/1"

    def test_the_table_prints_the_two_apart(self, stress):
        text = ad.render(stress)
        assert "confidently wrong: none" in text
        assert "right value in the wrong form: none" in text
        assert text.splitlines()[0].split()[-2:] == ["safe", "coverage"]
        assert "form" in text.splitlines()[0]

    def test_mark_d7_holds(self, stress):
        marks = {m["mark"]: (m["held"], m["of"]) for m in stress["marks"]}
        assert marks["D7"] == (1, 1)


class TestTheTool:
    def test_one_set_is_answered_with_the_two_figures_apart(self):
        got = run_tool("tool dashboard compositions")
        assert got.ok
        assert "29/30" in got.text
        assert "1 confidently wrong" in got.text
        assert "0 right value(s) in the wrong form" in got.text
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
