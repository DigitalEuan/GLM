"""Focused tests for the reach-gaps round (Phase 456, REACH_GAPS_STUDY).

Created 22 December 2026.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from glm_universal.data_objects import fixed_points as FP
from glm_universal.data_objects import substance_points as SPTS
from glm_universal.evaluation import reach_gaps as RG
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RG.QUESTIONS) == 20
        assert RG.CLASS_ORDER == (
            "sourced-boiling-point", "gcd-lcm", "primality", "mean",
            "dimension-identity")
        assert sum(1 for q in RG.QUESTIONS if q.expect is not None) == 20
        for cls in RG.CLASS_ORDER:
            assert sum(1 for q in RG.QUESTIONS if q.cls == cls) == 4
        keys = [q.key for q in RG.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert "s-boiling-water" in keys and "s-verify-two" in keys
        assert len({q.group for q in RG.QUESTIONS if q.group}) == 5

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RG.PASS_MARK == {
            "correct_at_least": 20, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 5, "of": 20}


class TestTheSourcedWaterRow:

    def test_the_row_carries_its_value_pressure_and_source(self):
        rows = SPTS.substance_point_rows()
        assert list(rows) == ["water"]
        row = rows["water"]
        assert row["boiling_point_K"] == Fraction(37315, 100)
        assert row["pressure_kPa"] == Fraction(101325, 1000)
        assert "NIST" in str(row["source"])

    def test_the_fixed_point_register_is_unchanged(self):
        assert len(FP.load_fixed_point_register()) == 14
        surface = GeometricSession().field_surface
        assert "water" not in surface.table_by_name("fixed_point").aliases()
        table = surface.table_by_name("substance_point")
        assert "water" in table.aliases()
        assert table.kind == "source"

    def test_the_water_question_answers_with_the_same_value_as_all_paraphrases(
            self):
        session = GeometricSession()
        answers = []
        for item in RG.QUESTIONS:
            if item.cls != "sourced-boiling-point":
                continue
            solution = router.ask_routed(session, item.question)
            assert solution.ok, solution.error
            assert "373.15" in solution.answer
            answers.append(solution.expected.get("value"))
        assert len(set(answers)) == 1


class TestTheSIDimensionRule:

    def test_energy_and_torque_answer_true_and_name_the_extended_difference(
            self):
        session = GeometricSession()
        solution = SP.ask_planned(
            session, "does energy have the same dimensions as torque?")
        assert solution.ok
        assert solution.expected["holds"] == "True"
        assert solution.expected["layer"] == "dimension_si7"
        assert solution.answer.startswith("True in SI dimensions")
        assert "plane angle" in solution.answer
        assert "A^-1" in solution.answer

    def test_a_pair_with_different_si_dimensions_answers_false(self):
        session = GeometricSession()
        solution = SP.ask_planned(
            session, "does force have the same dimensions as mass?")
        assert solution.ok and solution.expected["holds"] == "False"

    def test_the_three_term_verify_branch_is_unchanged(self):
        session = GeometricSession()
        solution = SP.ask_planned(
            session, "is force equal to mass times acceleration "
                     "dimensionally?")
        assert solution.ok and "force = mass * acceleration" in solution.answer


class TestTheMeanAndNewClasses:

    def test_mean_is_exact(self):
        assert SP._compute_mean(Fraction(2), Fraction(4), Fraction(6),
                                Fraction(8))[0] == "5/1"
        assert SP._compute_mean(Fraction(1), Fraction(2), Fraction(3),
                                Fraction(4))[0] == "5/2"
        answer = SP._compute_mean(Fraction(1), Fraction(2), Fraction(3),
                                  Fraction(4))[1]
        assert "5/2" in answer and "sum 10 divided by the count 4" in answer

    def test_every_question_answers_correctly_live(self, subtests):
        session = GeometricSession()
        for item in RG.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer
                expected_faculty = ("table"
                                    if item.cls == "sourced-boiling-point"
                                    else "derive")
                assert solution.expected.get("faculty") == expected_faculty
                assert solution.expected.get("plan")


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RG.store_path()
        assert path.exists(), \
            "run `python -m glm_universal.evaluation.reach_gaps --store`"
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
        for name in ("runtime/semantic_plan.py", "runtime/fields.py",
                     "data_objects/substance_points.py",
                     "evaluation/reach_gaps.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
