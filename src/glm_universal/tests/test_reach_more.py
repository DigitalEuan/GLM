"""Focused tests for the further reach classes (Phase 457, REACH_MORE_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import reach_more as RM
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RM.QUESTIONS) == 20
        assert RM.CLASS_ORDER == (
            "dimension-of-quantity", "molecule-molar-mass",
            "fraction-arithmetic", "linear-equation",
            "prime-factorisation")
        assert sum(1 for q in RM.QUESTIONS if q.expect is not None) == 20
        for cls in RM.CLASS_ORDER:
            assert sum(1 for q in RM.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in RM.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert len({q.group for q in RM.QUESTIONS}) == 5

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RM.PASS_MARK == {
            "correct_at_least": 20, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 5, "of": 20}


class TestThePrimeFactorisationWordings:

    def test_four_wordings_answer_with_the_exact_certificate(self):
        session = GeometricSession()
        for item in RM.QUESTIONS:
            if item.cls != "prime-factorisation":
                continue
            solution = SP.ask_planned(session, item.question)
            assert solution.ok, (item.question, solution.error)
            low = solution.answer.lower()
            assert any(f in low for f in item.expect), solution.answer
            assert "certificate" in low
            assert solution.expected.get("plan") == "factorise"

    def test_the_old_factorise_answer_does_not_move(self):
        session = GeometricSession()
        solution = SP.ask_planned(session, "factorise 360")
        assert solution.ok
        assert "360 = 2^3 * 3^2 * 5" in solution.answer

    def test_composite_with_a_leading_wording_is_still_factorised(self):
        session = GeometricSession()
        solution = SP.ask_planned(
            session, "what is the prime factorization of 2310?")
        assert solution.ok and "2 * 3 * 5 * 7 * 11" in solution.answer


class TestEveryClassAnswersLive:

    def test_every_question_answers_correctly_live(self, subtests):
        session = GeometricSession()
        for item in RM.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RM.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.reach_more --store`"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 20 and data["answerable"] == 20
        assert data["verdicts"] == {"correct": 20, "wrong": 0, "refused": 0,
                                    "correct-refusal": 0}
        assert data["rates"]["confident-wrong"]["fraction"] == "0/20"
        assert data["rates"]["paraphrase-stability"]["fraction"] == "5/5"
        assert data["split"] == {"answers": 20, "derive": 16, "table": 4,
                                 "address": 0, "no plan": 0, "recall": 4}
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py",
                     "evaluation/reach_more.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
