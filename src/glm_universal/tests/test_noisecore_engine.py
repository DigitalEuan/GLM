"""Tests for the item's noise-core engine, digested against the tree's own."""

from __future__ import annotations

import unittest

from glm_universal.reasoning import noisecore_engine as ne


class TheTreeSideTest(unittest.TestCase):
    def test_the_tree_holds_the_three_figures(self) -> None:
        figures = ne.tree_figures()
        self.assertEqual(figures["codewords"], 4096)
        self.assertEqual(figures["octads"], 759)
        self.assertEqual(figures["weights"], [0, 8, 12, 16, 24])
        self.assertEqual(figures["kissing"], 196560)
        self.assertEqual(figures["dimension"], 24)


class TheItemSideTest(unittest.TestCase):
    def setUp(self) -> None:
        self.folder = ne.item_folder()
        if self.folder is None:
            self.skipTest("the item's engine folder is not in this copy of the intake")

    def test_the_engine_runs_and_reports_its_figures(self) -> None:
        figures = ne.item_figures()
        self.assertTrue(figures["available"])
        self.assertEqual(figures["codewords"], 4096)
        self.assertEqual(figures["octads"], 759)
        self.assertEqual(figures["weights"], [0, 8, 12, 16, 24])

    def test_the_two_sides_agree_on_every_figure(self) -> None:
        figures = ne.compare()
        self.assertTrue(figures["available"])
        self.assertEqual(figures["disagreements"], [])

    def test_the_report_names_the_two_sides(self) -> None:
        text = ne.report()
        self.assertIn("disagreements: none", text)


if __name__ == "__main__":
    unittest.main()
