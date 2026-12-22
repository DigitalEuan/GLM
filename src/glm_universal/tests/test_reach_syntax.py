"""Focused tests for the syntax reach classes (Phase 461, REACH_SYNTAX_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import reach_syntax as RS
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RS.QUESTIONS) == 12
        assert RS.CLASS_ORDER == (
            "prime-or-composite", "compact-nuclide", "gcd-lcm-call")
        assert sum(1 for q in RS.QUESTIONS if q.expect is not None) == 12
        for cls in RS.CLASS_ORDER:
            assert sum(1 for q in RS.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in RS.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert len({q.group for q in RS.QUESTIONS}) == 3

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RS.PASS_MARK == {
            "correct_at_least": 12, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 3, "of": 12}


class TestTheWordingReaders:

    def test_twelve_wordings_answer_live(self):
        session = GeometricSession()
        for item in RS.QUESTIONS:
            solution = SP.ask_planned(session, item.question)
            assert solution.ok, (item.question, solution.error)
            low = solution.answer.lower()
            assert any(f in low for f in item.expect), solution.answer

    def test_the_old_wordings_do_not_move(self):
        session = GeometricSession()
        for text, fragment in (
                ("is 17 a prime number?", "17 is prime"),
                ("is 21 a prime number?", "21 is not prime"),
                ("what is the half-life of carbon-14?", "5.70 ky"),
                ("what is the atomic mass of carbon-14?", "14.003242 u"),
                ("what is the atomic mass of C-14?", "14.003242 u"),
                ("what is the gcd of 12 and 18?", "gcd(12, 18) = 6"),
                ("lcm of 10 and 15", "lcm(10, 15) = 30")):
            solution = SP.ask_planned(session, text)
            assert solution.ok, (text, solution.error)
            assert fragment in solution.answer.lower(), solution.answer

    def test_a_composite_answer_names_a_factor(self):
        session = GeometricSession()
        solution = SP.ask_planned(session, "is 21 a prime or composite number?")
        assert solution.ok
        low = solution.answer.lower()
        assert "21 is not prime" in low and "3 x 7" in low

    def test_an_out_of_scope_wording_stays_refused(self):
        session = GeometricSession()
        p = SP.plan_question(session, "what is 0.5 as a fraction?")
        assert p.verdict != "answered"


class TestEveryClassAnswersLive:

    def test_every_question_answers_correctly_live(self, subtests):
        session = GeometricSession()
        for item in RS.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RS.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.reach_syntax --store`"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 12 and data["answerable"] == 12
        assert data["verdicts"] == {"correct": 12, "wrong": 0, "refused": 0,
                                    "correct-refusal": 0}
        assert data["rates"]["confident-wrong"]["fraction"] == "0/12"
        assert data["rates"]["paraphrase-stability"]["fraction"] == "3/3"
        assert data["split"] == {"answers": 12, "derive": 10, "table": 2,
                                 "address": 0, "no plan": 0, "recall": 2}
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py",
                     "evaluation/reach_syntax.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
