"""Tests for the capped comparison from ``pirg_lattice`` (Phase 315).

*Created 17 December 2026 (Phase 315; declared in
``studies/EXACT_COMPARE_STUDY.md`` §11 before code).*
"""

from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exact_compare as ec
from glm_universal.reasoning import exactness
from glm_universal.reasoning import pirg_decide as pd
from glm_universal.runtime import toolbox


class PirgDecisionTest(unittest.TestCase):
    def test_battery_and_all_six_marks(self) -> None:
        report = pd.capped_report()
        self.assertTrue(report["holds"])
        self.assertEqual((report["held"], report["of"]), (6, 6))
        self.assertEqual([m["mark"] for m in report["marks"]], list(pd.MARKS))
        self.assertTrue(all(row["passed"] for row in report["battery"]))
        self.assertEqual(len(report["battery"]), 5)

    def test_bracket_contract_and_refusals(self) -> None:
        bracket = pd.stern_brocot_bracket(Fraction(1, 3), 100)
        self.assertEqual(bracket, (0, 1, 1, 3))
        self.assertEqual(pd.farey_det(bracket), 1)
        self.assertTrue(pd.bracket_contains(bracket, Fraction(1, 3)))
        verdict, witness = pd.decide(Fraction(1, 3), Fraction(1, 2), 100)
        self.assertEqual(verdict, "cert_event")
        self.assertEqual(witness, bracket)
        with self.assertRaises(pd.PirgDecisionError):
            pd.decide(Fraction(-1), Fraction(1, 2), 100)
        with self.assertRaises(pd.PirgDecisionError):
            pd.stern_brocot_bracket(Fraction(1, 3), 0)
        with self.assertRaises(pd.PirgDecisionError):
            pd.compare_capped("pi", "1/2", 100)

    def test_cap_is_the_capability(self) -> None:
        coarse = pd.compare_capped("9/20", "2/5", 3)
        self.assertEqual(coarse["verdict"], "inconclusive")
        self.assertEqual(coarse["witness"], "[1/3, 1/2]")
        self.assertEqual(coarse["exact_order"], "above")
        fine = pd.compare_capped("9/20", "2/5", 20)
        self.assertEqual(fine["verdict"], "cert_not_event")
        self.assertEqual(fine["witness"], "[4/9, 9/20]")
        self.assertEqual(fine["determinant"], 1)

    def test_declared_grid_is_sound(self) -> None:
        grid = pd.capped_report()["grid"]
        self.assertEqual(grid, {"x_values": 16, "boundaries": 20,
                                "caps": 20, "checked": 6400,
                                "wrong": 0, "bad_witness": 0})

    def test_tool_and_two_english_routes(self) -> None:
        self.assertEqual(pd.PHASE, 315)
        self.assertEqual(toolbox.phrase_tool("is 9/20 below 2/5 at cap 3"),
                         "tool compare capped 3 9/20, 2/5")
        self.assertEqual(toolbox.phrase_tool("compare 1/3 and 1/2 at cap 100"),
                         "tool compare capped 100 1/3, 1/2")
        hit = toolbox.run_tool("tool compare capped 100 1/3, 1/2")
        self.assertTrue(hit.ok)
        self.assertIn("cert_event", hit.text)
        self.assertIn("witness [0/1, 1/3]", hit.text)
        self.assertEqual(hit.figures.get("verdict"), "cert_event")
        miss = toolbox.run_tool("tool compare capped 3 9/20, 2/5")
        self.assertTrue(miss.ok)
        self.assertIn("inconclusive", miss.text)
        self.assertEqual(miss.figures.get("status"), "inconclusive")

    def test_inconclusive_figures_do_not_carry_the_order(self) -> None:
        hit = toolbox.run_tool("tool compare capped 100 1/3, 1/2")
        self.assertEqual(hit.figures.get("exact_order"), "below")
        miss = toolbox.run_tool("tool compare capped 3 9/20, 2/5")
        self.assertTrue(miss.ok)
        self.assertEqual(miss.figures.get("status"), "inconclusive")
        self.assertNotIn("exact_order", miss.figures)
        self.assertNotIn("above", miss.text.lower())
        self.assertNotIn("below", miss.text.lower())

    def test_tool_refusals_are_named(self) -> None:
        for arg, fragment in (
                ("0", "cap"), ("-1", "cap"), ("abc", "cap"),
                ("1/3, 1/2", "cap"), ("100 pi, 1/2", "exact rational"),
                ("100 -1, 1/2", "non-negative")):
            with self.subTest(arg=arg):
                result = toolbox.run_tool(f"tool compare capped {arg}")
                self.assertFalse(result.ok)
                self.assertIn("refused", result.text)
                self.assertIn(fragment, result.text)
        missing_pair = toolbox.run_tool("tool compare capped 10 1/3")
        self.assertFalse(missing_pair.ok)
        self.assertIn("two exact rationals", missing_pair.text)

    def test_no_float_site_or_certain_float_division(self) -> None:
        path = Path(pd.__file__)
        self.assertEqual(exactness.module_float_sites(path), {})
        self.assertEqual(exactness.module_certain_float_divisions(path), ())

    def test_ordinary_comparison_is_unchanged(self) -> None:
        report = ec.compare_report()
        self.assertTrue(report["holds"])
        self.assertEqual((report["held"], report["of"]), (5, 5))
        result = toolbox.run_tool("tool compare 1/3 + 2^-60, 1/3")
        self.assertTrue(result.ok)
        self.assertIn("is above", result.text)
        self.assertEqual(toolbox.phrase_tool("is 1/3 below 1/2"),
                         "tool compare 1/3, 1/2")


if __name__ == "__main__":
    unittest.main()
