"""Focused tests for the Stepwise Planner health check (Phase 472,
STEPWISE_HEALTH_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import stepwise_health as HP
from glm_universal.reasoning import exactness
from glm_universal.runtime import stepwise as sw
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_bands(self):
        assert len(HP.QUESTIONS) == 11
        assert sum(1 for q in HP.QUESTIONS if q.outcome == "answer") == 7
        assert sum(1 for q in HP.QUESTIONS if q.outcome == "refuse") == 4
        bands = {q.band.split(" ")[0] for q in HP.QUESTIONS}
        assert {"easy", "medium", "complex"} <= bands
        keys = [q.key for q in HP.QUESTIONS]
        assert len(keys) == len(set(keys))

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert HP.PASS_MARK == {
            "answerable_at_least": 7, "refusals_at_least": 4,
            "wrong_at_most": 0, "of": 11}


class TestTheOddStressQuestions:

    def test_the_easy_odd_question_skips_the_unreachable_branch(self):
        session = GeometricSession()
        a = sw.answer(
            session,
            "if 0xff is reachable from 0x0, the number of gate moves from "
            "0x0 to 0xff, otherwise the number of gate moves from 0x7 to "
            "0x3 plus 1")
        assert a.answered and a.value == "2"
        assert len(a.chain.steps) == 5
        assert [s.op for s in a.chain.steps] == [
            "planned", "planned", "literal", "add", "choose"]
        branch = a.chain.steps[-1].detail.get("branch")
        assert branch == "otherwise"
        tools = [s.detail.get("computation", "") for s in a.chain.steps
                 if str(s.detail.get("computation", "")).startswith("tool ")]
        assert tools == ["tool gates verdict", "tool gates"]

    def test_the_medium_odd_question_branches_on_a_tool_value_test(self):
        a = sw.answer(
            GeometricSession(),
            "if the number of gate moves from 0x7 to 0x3 is equal to 1, "
            "the atomic number of copper, otherwise -1")
        assert a.answered and a.value == "29"
        assert len(a.chain.steps) == 3
        assert a.chain.steps[-1].detail.get("branch") == "then"


class TestRecoveryAndLoops:

    def test_the_narrative_defers_and_recovers(self):
        a = sw.answer(
            GeometricSession(),
            "given voltage = 12 and resistance = 4, find the power, then "
            "the current")
        assert a.answered and a.value == "36"
        assert len(a.chain.steps) == 4
        axioms = [(s.label, s.origin) for s in a.chain.steps
                  if s.op == "axiom"]
        assert axioms == [("current", "moved earlier"),
                          ("power", "deferred")]

    def test_the_search_loop_counts_rounds_and_stops(self):
        a = sw.answer(
            GeometricSession(),
            "the first convergent of pi whose denominator is above 1000")
        assert a.answered and a.value == "103993/33102"
        assert len(a.chain.steps) == 13
        compares = [s for s in a.chain.steps if s.op == "compare"]
        assert [str(s.value) for s in compares] == [
            "False", "False", "False", "False", "True"]
        assert a.chain.steps[-1].op == "first"


class TestRefusals:

    def test_refusals_are_named_and_not_guessed(self):
        session = GeometricSession()
        cases = (
            ("if 0xff is reachable from 0x0, 1, otherwise the number of "
             "gate moves from 0x0 to 0xff", "UNKNOWN_STEP", "not reachable"),
            ("given voltage = 12, current = 2 and resistance = 4, what is "
             "the power", "INCONSISTENT_GIVENS", "w1"),
            ("the first convergent of 22/7 whose denominator is above 100",
             "UNKNOWN_STEP", "rational"),
        )
        for text, name, word in cases:
            a = sw.answer(session, text)
            assert a.verdict == "refused", text
            assert a.refusal == name, (text, a.refusal)
            assert word in a.reason.lower(), (text, a.reason)

    def test_a_single_question_stays_unread(self):
        a = sw.answer(GeometricSession(), "what is the atomic number of iron")
        assert a.verdict == "unread"


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = HP.store_path()
        assert path.exists(), (
            "run `python -m glm_universal.evaluation.stepwise_health "
            "--store`")
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 11
        assert data["answerable_correct"] == 7
        assert data["refusals_correct"] == 4
        assert data["wrong"] == 0
        assert data["chains_gated"] is True
        assert data["controls"] == {"single_question_unread": True}
        assert data["passed"] is True and data["mismatches"] == []
        rows = {r["key"]: r for r in data["rows"]}
        assert rows["E2"]["tools"] == {"gates": 2}
        assert rows["C1"]["step_count"] == 13
        assert rows["P1"]["step_count"] == 4

    def test_changed_module_builds_no_float(self):
        path = PACKAGE / "evaluation/stepwise_health.py"
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
