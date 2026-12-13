"""Tests for the Construction Ladder's *rule*, read against the item's own table.

This is not the ladder's own test: ``tests/test_construction_ladder.py`` tests
``substrate/construction_ladder`` and ``substrate/golay_paley``, the rungs as
objects.  This file tests something else — the rule the supplied study
``HISTORY_RECORDED_NOW_V4_STUDY`` states ("the first rung with ambiguity ≤ 1
resolves the query") and the six rows that study reports, which the rule must
have produced and did not.

*Created 9 December 2026.*
"""

from __future__ import annotations

import unittest

from glm_universal.reasoning import nowmoment_ladder as ladder


class TheRuleTest(unittest.TestCase):
    def test_the_first_rung_at_or_below_one_resolves(self) -> None:
        self.assertEqual(ladder.first_resolving({"Z": 4096, "D": 40, "A": 8, "C": 1, "B": 0}), "C")
        self.assertEqual(ladder.first_resolving({"Z": 4096, "D": 40, "A": 8, "C": 3, "B": 0}), "B")

    def test_a_rung_with_no_number_cannot_resolve(self) -> None:
        self.assertEqual(ladder.first_resolving({"Z": 4096, "D": None, "A": None, "C": 5, "B": 5}), "")

    def test_the_five_rungs_are_in_order(self) -> None:
        self.assertEqual(ladder.RUNGS, ("Z", "D", "A", "C", "B"))

    def test_only_three_rungs_carry_a_number(self) -> None:
        numbered = tuple(rung for rung in ladder.RUNGS if ladder.AMBIGUITY[rung] is not None)
        self.assertEqual(numbered, ("Z", "C", "B"))


class TheItemTableTest(unittest.TestCase):
    def test_the_item_has_six_rows(self) -> None:
        self.assertEqual(len(ladder.QUERIES), 6)

    def test_three_rows_resolve_at_the_rung_the_item_calls_high(self) -> None:
        figures = ladder.audit()
        self.assertEqual(int(figures["resolved at Z"]), 3)

    def test_three_rows_are_impossible_under_the_rule(self) -> None:
        """Pinned: Z is 4,096 cosets, so a row resolved at Z cannot be the rule at work."""
        figures = ladder.audit()
        self.assertEqual(int(figures["impossible under the rule"]), 3)
        self.assertEqual(int(figures["consistent with the rule"]), 1)
        self.assertEqual(int(figures["unquantified rung"]), 2)

    def test_the_two_rates_are_not_the_same_number(self) -> None:
        figures = ladder.audit()
        self.assertEqual(figures["the item's rate"], "6/6")
        self.assertEqual(figures["the rule's own rate"], "1/6")

    def test_the_report_states_the_two_rates(self) -> None:
        text = ladder.report()
        self.assertIn("6/6", text)
        self.assertIn("1/6", text)


class TheMarksTest(unittest.TestCase):
    """The five marks `tool nowmoment-ladder` prints before its figures."""

    def test_five_marks_are_declared(self) -> None:
        self.assertEqual([name for name, _ in ladder.MARKS], ["N1", "N2", "N3", "N4", "N5"])
        self.assertEqual(len(ladder.marks()), 5)

    def test_every_mark_carries_its_declared_statement(self) -> None:
        declared = dict(ladder.MARKS)
        for name, statement, held in ladder.marks():
            self.assertEqual(statement, declared[name])
            self.assertIsInstance(held, bool)

    def test_the_three_mechanical_marks_hold(self) -> None:
        got = dict((name, held) for name, _, held in ladder.marks())
        self.assertTrue(got["N1"])
        self.assertTrue(got["N2"])
        self.assertTrue(got["N5"])

    def test_the_two_marks_the_item_fails_are_the_finding(self) -> None:
        self.assertEqual(ladder.marks_report()["missed"], ["N3", "N4"])
        self.assertEqual(int(ladder.marks_report()["met"]), 3)


if __name__ == "__main__":
    unittest.main()
