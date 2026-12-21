"""Focused tests for the Task 3 widened reach classes and their report.

Created 21 December 2026 (Phase 441, ``studies/REACH_WIDEN_STUDY.md``).
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path

from glm_universal.evaluation import reach_widen as RW
from glm_universal.reasoning import exactness
from glm_universal.runtime import router
from glm_universal.runtime import semantic_plan as SP
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[2] / "glm_universal"


class TestTheDeclaredSet:

    def test_sizes_and_classes(self):
        assert len(RW.QUESTIONS) == 30
        assert RW.CLASS_ORDER == (
            "temperature-conversion", "compound-feet-inches",
            "measured-quantity-compare", "median", "rational-square-root",
            "isotope-atomic-mass", "nuclide-half-life")
        assert sum(1 for q in RW.QUESTIONS if q.expect is not None) == 28
        assert sum(1 for q in RW.QUESTIONS if q.expect is None) == 2
        for cls in RW.CLASS_ORDER:
            assert sum(1 for q in RW.QUESTIONS if q.cls == cls
                       and q.expect is not None) == 4
        keys = [q.key for q in RW.QUESTIONS]
        assert len(keys) == len(set(keys))
        assert len({q.group for q in RW.QUESTIONS if q.group}) == 7

    def test_pass_mark_is_the_one_declared_before_measurement(self):
        assert RW.PASS_MARK == {
            "correct_at_least": 28, "wrong_at_most": 0,
            "refused_at_most": 0, "groups_stable_of": 7, "of": 28}

    def test_world_label_correction_is_honest(self):
        # 5 km = 5000 m, 3 miles = 3 * 1609.344 = 4828.032 m.
        assert Fraction(1609344, 1000) * 3 < 5000
        assert any(q.key == "w-meas-4" and q.expect == ("5 kilometres",)
                   for q in RW.QUESTIONS)


class TestTheExactComputations:

    def test_temperature_is_exact(self):
        assert SP._compute_temperature(Fraction(100), "C", "F")[0] == "212/1"
        assert SP._compute_temperature(Fraction(0), "C", "F")[0] == "32/1"
        assert SP._compute_temperature(Fraction(212), "F", "C")[0] == "100/1"
        assert SP._compute_temperature(Fraction(300), "K", "C")[0] == \
            "537/20"

    def test_compound_feet_and_median_and_sqrt(self):
        metre = SP.unit_named("metres")
        assert metre is not None
        assert SP._compute_compound_feet(Fraction(3), metre)[0] == \
            "9 feet 10.11 inches"
        assert SP._compute_compound_feet(Fraction(30), SP.unit_named("inches"))[0] \
            == "2 feet 6 inches"
        assert SP._compute_median(Fraction(3), Fraction(9), Fraction(7))[0] \
            == "7/1"
        assert SP._compute_median(Fraction(2), Fraction(4), Fraction(6),
                                  Fraction(8))[0] == "5/1"
        assert SP._compute_sqrt(Fraction(9))[0] == "3"
        assert SP._compute_sqrt(Fraction(9, 16))[0] == "3/4"

    def test_sqrt_refusals_name_the_domain(self):
        for value in (Fraction(-9), Fraction(2)):
            try:
                SP._compute_sqrt(value)
            except SP.Refusal as why:
                assert "no rational square root" in str(why)
                assert "wrong-domain" in str(why)
            else:                                  # pragma: no cover
                raise AssertionError("square root refusal expected")

    def test_isotope_mass_is_derived_and_half_life_is_recalled(self):
        value, answer = SP._compute_isotope_mass(6, 14)
        assert "14.003" in answer and "AME2020" in answer
        assert "CODATA 2018" in answer
        value, answer = SP._compute_nuclide_half_life(6, 14)
        assert value == "5.70 ky" and "NUBASE2020" in answer
        value, answer = SP._compute_nuclide_stability(6, 12)
        assert value == "stable" and "stbl" in answer


class TestTheLiveClasses:

    def test_all_thirty_questions_verdicts_and_split(self, subtests):
        session = GeometricSession()
        derive_classes = {
            "temperature-conversion", "compound-feet-inches",
            "measured-quantity-compare", "median", "rational-square-root",
            "isotope-atomic-mass"}
        for item in RW.QUESTIONS:
            with subtests.test(key=item.key):
                solution = router.ask_routed(session, item.question)
                if item.expect is None:
                    assert not solution.ok
                    assert "no rational square root" in (solution.error or "")
                    continue
                assert solution.ok, solution.error
                low = solution.answer.lower()
                assert any(f in low for f in item.expect), solution.answer
                expected_faculty = ("derive" if item.cls in derive_classes
                                    else "table")
                assert solution.expected.get("faculty") == expected_faculty
                assert solution.expected.get("plan")

    def test_named_reach_fixes_are_live(self):
        session = GeometricSession()
        checks = {
            "what is the atomic weight of carbon dioxide?": "44.0",
            "what is velocity the integral of?": "acceleration",
            "how many rungs does the norm family ladder have?": "25",
            "what is the square root of -1 as a rational number?": "",
        }
        for question, fragment in checks.items():
            solution = router.ask_routed(session, question)
            if fragment:
                assert solution.ok and fragment in solution.answer.lower()
            else:
                assert not solution.ok
                assert "no rational square root" in (solution.error or "")


class TestTheStoredReport:

    def test_stored_report_is_the_declared_measurement(self):
        path = RW.store_path()
        assert path.exists(), "run `python -m glm_universal.evaluation.reach_widen --store`"
        data = json.loads(path.read_text(encoding="utf-8"))
        assert data["taken"] == "2026-12-21"
        assert data["questions"] == 30 and data["answerable"] == 28
        assert data["verdicts"] == {"correct": 28, "wrong": 0, "refused": 0,
                                    "correct-refusal": 2}
        assert data["rates"]["confident-wrong"]["fraction"] == "0/30"
        assert data["rates"]["refusal-reason-calibration"]["fraction"] == "2/2"
        assert data["rates"]["paraphrase-stability"]["fraction"] == "7/7"
        assert data["split"] == {"answers": 28, "derive": 24, "table": 4,
                                 "address": 0, "no plan": 0, "recall": 4}
        assert data["passed"] is True and data["mismatches"] == []

    def test_changed_modules_build_no_float(self):
        for name in ("runtime/semantic_plan.py", "evaluation/reach_widen.py",
                     "evaluation/scored_sets.py"):
            path = PACKAGE / name
            assert exactness.module_float_sites(path) == {}
            assert exactness.module_certain_float_divisions(path) == ()
