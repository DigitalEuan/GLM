"""Focused tests for the cue reach classes (Phase 466, REACH_CUES_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import reach_cues as RP
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RP.QUESTIONS) == 12
        assert RP.CLASS_ORDER == (
            "compound-feet-action-wordings", "factorise-wordings",
            "mean-median-value-wordings")
        assert sum(1 for q in RP.QUESTIONS if q.expect is not None) == 12
        for cls in RP.CLASS_ORDER:
            assert sum(1 for q in RP.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in RP.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert len({q.group for q in RP.QUESTIONS}) == 3

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RP.PASS_MARK == {
            "correct_at_least": 12, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 3, "of": 12}


class TestTheWordingReaders:

    def test_twelve_wordings_answer_live(self):
        session = GeometricSession()
        for item in RP.QUESTIONS:
            solution = SP.ask_planned(session, item.question)
            assert solution.ok, (item.question, solution.error)
            low = solution.answer.lower()
            assert any(f in low for f in item.expect), solution.answer

    def test_the_old_wordings_do_not_move(self):
        session = GeometricSession()
        for text, fragment in (
                ("subtract 4 from 10", "10 - 4 = 6"),
                ("what is 100 C to F",
                 "100 degrees celsius = 212 degrees fahrenheit"),
                ("gcd of 12 and 18", "gcd(12, 18) = 6"),
                ("what is the difference of 10 and 4", "10 - 4 = 6"),
                ("what is 180 cm in feet and inches",
                 "180 centimetres = 5 feet 10.87 inches"),
                ("how many feet and inches are there in 2 metres",
                 "2 metres = 6 feet 6.74 inches"),
                ("factorise 36", "36 = 2^2 * 3^2"),
                ("write 45 as a product of its prime factors",
                 "45 = 3^2 * 5"),
                ("what is the median of 1, 2, 3",
                 "median of 1, 2, 3 = 2"),
                ("what is the mean of 2, 4, 6",
                 "mean of 2, 4, 6 = 4"),
                ("what is the atomic mass of carbon-14?",
                 "atomic mass of 14c = 14.003242 u"),
                ("what is the atomic weight of water",
                 "atomic weight applies to atoms")):
            solution = SP.ask_planned(session, text)
            assert solution.ok, (text, solution.error)
            assert fragment in solution.answer.lower(), solution.answer

    def test_a_domain_mismatch_stays_refused(self):
        session = GeometricSession()
        p = SP.plan_question(session, "which is shorter, 2 hours or 90 minutes?")
        assert p.verdict != "answered"

    def test_an_out_of_scope_wording_stays_refused(self):
        session = GeometricSession()
        p = SP.plan_question(session, "what is 0.5 as a fraction?")
        assert p.verdict != "answered"


class TestEveryClassAnswersLive:

    def test_every_question_answers_correctly_live(self, subtests):
        session = GeometricSession()
        for item in RP.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RP.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.reach_cues --store`"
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
                     "evaluation/reach_cues.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
