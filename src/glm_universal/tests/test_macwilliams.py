"""Tests for the MacWilliams fixed points (``substrate/mog.py``).

The marks R1-R6 and the controls are declared in ``CATENARY_DIMENSION_STUDY``
§3-§4 before the code: the Golay [24,12,8] and GF(4) hexacode [6,3,4] weight
enumerators, the binary and quaternary MacWilliams fixed points checked
coefficient-wise, the item's failed binary call on the hexacode, the weight
scaling on the tree's own MOG alignment, and ``tool macwilliams`` with its
English route.

*Created 20 December 2026 (Phase 404).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.substrate import mog as M


class TestEnumerators(unittest.TestCase):

    def test_golay_weight_enumerator_is_computed(self):
        self.assertEqual(len(M.GOLAY_MASKS), 4096)
        self.assertEqual(M.GOLAY.weight_enumerator(),
                         {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1})
        self.assertTrue(M.GOLAY.census()["matches_expected"])

    def test_hexacode_weight_enumerator_is_computed(self):
        self.assertEqual(len(M.HEXACODE.words), 64)
        self.assertEqual(M.HEXACODE.weight_enumerator(),
                         {0: 1, 4: 45, 6: 18})
        self.assertEqual(M.HEXACODE.min_distance(), 4)


class TestMacWilliams(unittest.TestCase):

    def test_binary_golay_fixed_point_holds_coefficient_wise(self):
        we = M.GOLAY.weight_enumerator()
        full = {d: Fraction(we.get(d, 0)) for d in range(25)}
        got = M.macwilliams_transform(we, 24, 12, 2)
        self.assertEqual(got, full)
        self.assertEqual(sum(got.values()), Fraction(4096))
        self.assertTrue(all(v.denominator == 1 and v >= 0
                            for v in got.values()))

    def test_gf4_hexacode_fixed_point_and_the_binary_call_fails(self):
        we = M.HEXACODE.weight_enumerator()
        full = {d: Fraction(we.get(d, 0)) for d in range(7)}
        self.assertEqual(M.macwilliams_transform(we, 6, 3, 4), full)
        wrong = M.macwilliams_transform(we, 6, 3, 2)
        self.assertNotEqual(wrong, full)
        self.assertEqual(sum(wrong.values()), Fraction(8))
        self.assertEqual(sum(we.values()), 64)

    def test_non_self_dual_code_transforms_to_its_dual(self):
        repetition = {0: 1, 3: 1}
        got = M.macwilliams_transform(repetition, 3, 1, 2)
        nonzero = {d: v for d, v in got.items() if v}
        self.assertEqual(nonzero, {0: Fraction(1), 2: Fraction(3)})
        self.assertNotEqual(nonzero, {0: Fraction(1), 3: Fraction(1)})

    def test_perturbed_golay_count_breaks_the_fixed_point(self):
        we = dict(M.GOLAY.weight_enumerator())
        we[8] = we[8] - 1
        full = {d: Fraction(we.get(d, 0)) for d in range(25)}
        self.assertNotEqual(M.macwilliams_transform(we, 24, 12, 2), full)


class TestAlignmentAndScaling(unittest.TestCase):

    def test_all_codewords_cast_a_hexacode_word(self):
        shadows = {}
        for mask in M.GOLAY_MASKS:
            shadow = M.hexacode_shadow(mask)
            self.assertIn(shadow, M.HEXACODE)
            w = sum(1 for x in shadow if x)
            shadows[w] = shadows.get(w, 0) + 1
        self.assertEqual(shadows, {0: 64, 4: 2880, 6: 1152})

    def test_weight_scaling_holds_on_columns_zero_or_two(self):
        held = 0
        failed = 0
        weight8_shadow0 = 0
        for mask in M.GOLAY_MASKS:
            grid = M.frame(mask)
            columns = [sum(grid[r][c] for r in range(4)) for c in range(6)]
            shadow = M.hexacode_shadow(mask)
            sw = sum(1 for x in shadow if x)
            gw = M.popcount(mask)
            if gw == 8 and sw == 0:
                weight8_shadow0 += 1
            if all(w in (0, 2) for w in columns):
                self.assertEqual(gw, 2 * sw)
                held += 1
            elif gw != 2 * sw:
                failed += 1
        self.assertEqual(held, 937)
        self.assertEqual(failed, 2529)
        self.assertEqual(weight8_shadow0, 21)


class TestReportAndTool(unittest.TestCase):

    def test_report_marks_and_no_float_site(self):
        report = M.macwilliams_report()
        self.assertEqual(report["marks"]["met_count"], 5)
        self.assertEqual(report["marks"]["missed"], [])
        self.assertTrue(report["golay"]["fixed"])
        self.assertTrue(report["hexacode"]["fixed"])
        self.assertFalse(report["item_binary_on_hexacode"]["fixed"])
        self.assertEqual(report["scaling"]["columns_0_or_2"], 937)
        self.assertEqual(report["scaling"]["failures"], 2529)
        path = Path(M.__file__)
        self.assertEqual(exactness.module_float_sites(path), {})

    def test_tool_and_english_route(self):
        got = tb.run_tool("tool macwilliams")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("macwilliams: marks 5/5 met"),
                        got.text)
        self.assertEqual(got.figures["columns 0 or 2"], 937)
        self.assertEqual(got.figures["scaling failures"], 2529)
        self.assertEqual(tb.phrase_tool(
            "what is the macwilliams identity of the golay code"),
            "tool macwilliams")
        self.assertEqual(tb.phrase_tool(
            "what is the macwilliams transform of the hexacode"),
            "tool macwilliams")
        route = tb.phrase_tool(
            "what is the macwilliams transform of the hexacode")
        phrased = tb.run_tool(route)
        self.assertTrue(phrased.ok, phrased.text)


if __name__ == "__main__":
    unittest.main()
