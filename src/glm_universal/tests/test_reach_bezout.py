"""Focused tests for the Bezout reach classes (Phase 459, BEZOUT_REACH_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import reach_bezout as RB
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RB.QUESTIONS) == 12
        assert RB.CLASS_ORDER == (
            "bezout-coefficients", "bezout-identity", "extended-euclidean")
        assert sum(1 for q in RB.QUESTIONS if q.expect is not None) == 12
        for cls in RB.CLASS_ORDER:
            assert sum(1 for q in RB.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in RB.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert len({q.group for q in RB.QUESTIONS}) == 3

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RB.PASS_MARK == {
            "correct_at_least": 12, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 3, "of": 12}


class TestTheBezoutWordings:

    def test_twelve_wordings_answer_with_the_exact_certificate(self):
        session = GeometricSession()
        for item in RB.QUESTIONS:
            solution = SP.ask_planned(session, item.question)
            assert solution.ok, (item.question, solution.error)
            low = solution.answer.lower()
            assert any(f in low for f in item.expect), solution.answer
            assert "certificate" in low
            assert solution.expected.get("plan") == "bezout"

    def test_the_old_bare_bezout_answers_do_not_move(self):
        session = GeometricSession()
        for text, fragment in (
                ("the bezout coefficients of 12 and 18",
                 "gcd(12, 18) = 6 = 12*(-1) + 18*1"),
                ("bezout coefficients of 0 and 0", "gcd(0, 0) = 0"),
                ("the bezout identity of 7 and 0", "7 = 7*1 + 0*0"),
                ("bezout coefficients of -12 and 18", "6 = -12*1 + 18*1")):
            solution = SP.ask_planned(session, text)
            assert solution.ok, (text, solution.error)
            assert fragment in solution.answer, solution.answer

    def test_the_extended_gcd_still_answers_plain_gcd(self):
        session = GeometricSession()
        solution = SP.ask_planned(session, "the extended gcd of 12 and 18")
        assert solution.ok
        assert solution.answer.strip() == "gcd(12, 18) = 6", solution.answer
        assert solution.expected.get("plan") == "gcd"

    def test_an_algorithm_question_is_not_read_as_a_number(self):
        session = GeometricSession()
        p = SP.plan_question(session, "the extended euclidean algorithm of "
                                      "12 and 18")
        assert p.verdict != "answered" or p.chosen.plan.compute != "bezout"


class TestEveryClassAnswersLive:

    def test_every_question_answers_correctly_live(self, subtests):
        session = GeometricSession()
        for item in RB.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RB.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.reach_bezout --store`"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 12 and data["answerable"] == 12
        assert data["verdicts"] == {"correct": 12, "wrong": 0, "refused": 0,
                                    "correct-refusal": 0}
        assert data["rates"]["confident-wrong"]["fraction"] == "0/12"
        assert data["rates"]["paraphrase-stability"]["fraction"] == "3/3"
        assert data["split"] == {"answers": 12, "derive": 12, "table": 0,
                                 "address": 0, "no plan": 0, "recall": 0}
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py",
                     "evaluation/reach_bezout.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
