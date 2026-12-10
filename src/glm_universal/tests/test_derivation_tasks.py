"""Tests for the 30 pre-registered derivation tasks (roadmap P3)."""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.reasoning import derivation_tasks as dt


class TheSetTest(unittest.TestCase):
    def test_thirty_tasks_six_of_each_kind(self) -> None:
        self.assertEqual(len(dt.TASKS), 30)
        for kind in dt.KINDS:
            self.assertEqual(len(dt.tasks_of(kind)), 6, kind)

    def test_the_set_keeps_every_rule(self) -> None:
        self.assertEqual(dt.check(), ())

    def test_ids_are_unique(self) -> None:
        ids = [task.id for task in dt.TASKS]
        self.assertEqual(len(set(ids)), len(ids))

    def test_every_control_names_the_first_unmet_precondition(self) -> None:
        for task in dt.TASKS:
            if task.is_control:
                self.assertTrue(task.first_unmet, task.id)
                self.assertTrue(task.expected.startswith("refuse: "), task.id)

    def test_every_solvable_task_states_an_answer(self) -> None:
        for task in dt.tasks_of("solvable"):
            self.assertTrue(task.expected, task.id)
            self.assertEqual(task.first_unmet, "", task.id)

    def test_the_five_kinds_are_the_declared_five(self) -> None:
        self.assertEqual(dt.KINDS, ("solvable", "underdetermined", "missing-data",
                                    "wrong-unit", "wrong-law"))


class TheAnswerKeyTest(unittest.TestCase):
    def test_the_solvable_answers_are_exact(self) -> None:
        """Each answer is a whole number, a fraction, or a unit with one of them."""
        for task in dt.tasks_of("solvable"):
            value = task.expected.split(" ")[0]
            self.assertIsInstance(Fraction(value), Fraction, task.id)

    def test_the_speed_answer_is_six(self) -> None:
        task = next(t for t in dt.TASKS if t.id == "S1")
        self.assertEqual(Fraction(task.expected.split(" ")[0]), Fraction(6))

    def test_the_mass_fraction_is_eight_ninths(self) -> None:
        task = next(t for t in dt.TASKS if t.id == "S6")
        self.assertEqual(Fraction(task.expected), Fraction(8, 9))

    def test_the_greatest_height_is_one_point_six_metres(self) -> None:
        task = next(t for t in dt.TASKS if t.id == "S4")
        self.assertEqual(task.expected, "1.6 m")

    def test_no_premise_value_is_a_float(self) -> None:
        """Every numeric premise is an exact rational written as text."""
        for task in dt.TASKS:
            for _, value, unit, _ in task.premises:
                if value in ("?", "hole") or unit in ("formula", "element"):
                    continue
                self.assertIsInstance(Fraction(value), Fraction, (task.id, value))


class TheReportTest(unittest.TestCase):
    def test_the_report_names_every_kind_and_holds(self) -> None:
        text = dt.report()
        for kind in dt.KINDS:
            self.assertIn(kind, text)
        self.assertIn("the set holds", text)


if __name__ == "__main__":
    unittest.main()
