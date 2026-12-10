"""Tests for the formula-wheel instrument check and the rank instrument.

*Created 9 December 2026 (the formula-wheel round). Last altered 10 December 2026: the blind-score tests removed with the scores they tested.*
"""

from __future__ import annotations

import unittest

from glm_universal.reasoning import formula_wheel_ranking as fw


class TheTableTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rows = fw.load()

    def test_the_table_holds_its_3370_rows(self) -> None:
        self.assertEqual(len(self.rows), 3370)

    def test_no_glm_ranking_was_supplied(self) -> None:
        self.assertEqual(fw.instrument(self.rows)["glm_score supplied"], 0)

    def test_the_score_column_is_the_mean_reflection(self) -> None:
        figures = fw.instrument(self.rows)
        self.assertEqual(figures["smith_score equals mean_gamma"], 3370)

    def test_every_row_shares_its_key_with_another(self) -> None:
        """Pairs of near-identical candidates: a random split would leak."""
        figures = fw.instrument(self.rows)
        self.assertEqual(figures["rows sharing a key with another"], 3370)
        self.assertEqual(figures["key groups"], 1684)
        self.assertEqual(figures["REF rows with a partner"], figures["REF rows"])

    def test_the_table_holds_no_held_out_row(self) -> None:
        figures = fw.instrument(self.rows)
        self.assertEqual(figures["held-out rows"], 0)
        self.assertFalse(figures["load, band and frequency plan supplied"])


class TheRankInstrumentTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls) -> None:
        cls.rows = fw.load()

    def test_it_reproduces_the_records_own_spearman_figures(self) -> None:
        """§7.4 of the item's record: 0.3396 for raw distance, 0.9687 for mean."""
        figures = fw.calibration(self.rows)
        self.assertEqual(figures["raw_z_distance"], 3396)
        self.assertEqual(figures["mean_gamma"], 9687)

    def test_rho_is_an_integer_count_of_the_reported_scale(self) -> None:
        self.assertEqual(fw.rho([fw.Fraction(1), fw.Fraction(2), fw.Fraction(3)],
                                [fw.Fraction(1), fw.Fraction(2), fw.Fraction(3)]), 10000)
        self.assertEqual(fw.rho([fw.Fraction(1), fw.Fraction(2), fw.Fraction(3)],
                                [fw.Fraction(3), fw.Fraction(2), fw.Fraction(1)]), -10000)

    def test_ranks_share_ties_exactly(self) -> None:
        self.assertEqual(fw.ranks([fw.Fraction(1), fw.Fraction(1), fw.Fraction(3)]),
                         [fw.Fraction(3, 2), fw.Fraction(3, 2), fw.Fraction(3)])


class TheVerdictTest(unittest.TestCase):
    def test_the_table_cannot_carry_the_ranking_and_says_why(self) -> None:
        figures = fw.verdict()
        self.assertFalse(figures["can carry a blind ranking"])
        self.assertEqual(len(figures["reasons"]), 4)

    def test_the_report_states_the_calibration_and_the_verdict(self) -> None:
        text = fw.report()
        self.assertIn("0.3396", text)
        self.assertIn("can carry a blind ranking: False", text)


if __name__ == "__main__":
    unittest.main()
