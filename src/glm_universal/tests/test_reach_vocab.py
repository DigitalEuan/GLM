"""Focused tests for the vocabulary reach classes (Phase 467, REACH_VOCAB_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import reach_vocab as RP
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RP.QUESTIONS) == 12
        assert RP.CLASS_ORDER == (
            "gcd-lcm-space-wordings", "field-for-wordings",
            "relative-mass-wordings")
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
                ("gcd of 12 and 18", "gcd(12, 18) = 6"),
                ("what is gcd 12 18", "gcd 12 18"),
                ("symbol of gold", "symbol of au = au"),
                ("melting point of iron", "melting_point_k of fe = 1811/1"),
                ("boiling point of water",
                 "boiling_point_k of water = 7463/20"),
                ("atomic number of gold", "z of au = 79"),
                ("what is the molecular mass of water",
                 "molar_mass_u of water = 3603/200"),
                ("molar mass of water", "molar_mass_u of water = 3603/200"),
                ("what is 100 C to F",
                 "100 degrees celsius = 212 degrees fahrenheit"),
                ("what is the atomic weight of water",
                 "atomic weight applies to atoms")):
            solution = router.ask_routed(session, text)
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
        assert data["split"] == {"answers": 12, "derive": 9, "table": 3,
                                 "address": 0, "no plan": 0, "recall": 3}
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py",
                     "evaluation/reach_vocab.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
