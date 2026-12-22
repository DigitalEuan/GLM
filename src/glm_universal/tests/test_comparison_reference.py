"""Focused tests for the comparison-reference set (Phase 471,
COMPARISON_REFERENCE_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from pathlib import Path

from glm_universal.evaluation import comparison_reference as CR
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(CR.QUESTIONS) == 12
        assert CR.CLASS_ORDER == (
            "row-comparison-clause", "measure-comparison-clause",
            "missing-reference-refusal")
        assert sum(1 for q in CR.QUESTIONS if q.outcome == "answered") == 8
        assert sum(1 for q in CR.QUESTIONS if q.outcome == "refused") == 4
        for cls in CR.CLASS_ORDER:
            assert sum(1 for q in CR.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in CR.QUESTIONS]
        assert len(keys) == len(set(keys))

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert CR.PASS_MARK == {
            "answered_with_clause_at_least": 8,
            "named_refusals_at_least": 4, "wrong_at_most": 0, "of": 12}


class TestTheReferenceClause:

    def test_row_comparison_names_quantity_scale_and_unit(self):
        session = GeometricSession()
        answer = router.ask_routed(
            session, "is gold heavier than carbon").answer
        assert "gold" in answer and "carbon" in answer
        assert "element:atomic_weight_u" in answer
        assert "mass scale" in answer and " u " in answer

    def test_cross_scale_comparison_names_quantity_and_conversions(self):
        session = GeometricSession()
        answer = router.ask_routed(
            session, "is water heavier than carbon").answer
        assert "mass scale" in answer and " u " in answer
        assert "element:atomic_weight_u" in answer
        assert "molecule:molar_mass_u" in answer

    def test_measure_comparison_names_quantity(self):
        session = GeometricSession()
        answer = router.ask_routed(
            session, "which is heavier: 1 kg or 900 g").answer
        assert "1 kg" in answer and "900 g" in answer
        assert "compared on the mass scale" in answer

    def test_comparative_names_quantity_and_unit(self):
        session = GeometricSession()
        answer = router.ask_routed(
            session, "is cold in stellar_surface hotter than hot in tea"
        ).answer
        assert "cold in stellar_surface" in answer
        assert "hot in tea" in answer
        assert "compared on the temperature scale in K" in answer

    def test_old_verdicts_do_not_move(self):
        session = GeometricSession()
        for text, fragment in (
                ("is gold heavier than carbon", "yes, gold is heavier"),
                ("is water heavier than carbon", "yes, water is heavier"),
                ("which is heavier: 1 kg or 900 g",
                 "1 kg is heavier than 900 g"),
                ("which is longer: 2 km or 1500 m",
                 "2 km is longer than 1500 m"),
                ("is cold in stellar_surface hotter than hot in tea",
                 "cold in stellar_surface is hotter than hot in tea is true"),
                ("order atomic_weight_u of carbon and molar_mass_u of water",
                 "atomic_weight_u of c")):
            solution = router.ask_routed(session, text)
            assert solution.ok, (text, solution.error)
            assert fragment in solution.answer.lower(), solution.answer


class TestTheNamedRefusals:

    def test_missing_side_names_side_and_quantity(self):
        session = GeometricSession()
        for text in ("which is heavier, gold or this box",
                     "is this box heavier than gold"):
            solution = router.ask_routed(session, text)
            assert not solution.ok
            low = (solution.error or solution.answer).lower()
            assert "box" in low and "mass" in low, low

    def test_bare_number_names_number_and_unit(self):
        session = GeometricSession()
        solution = router.ask_routed(session, "is 1 kg heavier than 900")
        assert not solution.ok
        low = (solution.error or solution.answer).lower()
        assert "900" in low and "unit" in low, low

    def test_wrong_quantity_names_both_quantities(self):
        session = GeometricSession()
        for text in ("is 2 hours longer than 90 minutes",
                     "which is shorter, 2 hours or 90 minutes?"):
            p = SP.plan_question(session, text)
            assert p.verdict != "answered"
            assert "length" in p.reason and "time" in p.reason, p.reason

    def test_existing_named_refusals_stay(self):
        session = GeometricSession()
        solution = router.ask_routed(session, "is gold heavy")
        assert not solution.ok
        low = (solution.error or solution.answer).lower()
        assert "judge word" in low and "comparison class" in low


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = CR.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.comparison_reference --store`"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-22"
        assert data["questions"] == 12
        assert data["answered_with_clause"] == 8
        assert data["named_refusals"] == 4
        assert data["verdicts"] == {"correct": 12, "wrong": 0, "refused": 0}
        assert data["rates"]["confident-wrong"]["fraction"] == "0/12"
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py",
                     "runtime/session.py",
                     "runtime/router.py",
                     "reasoning/coordinate_order.py",
                     "evaluation/comparison_reference.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
