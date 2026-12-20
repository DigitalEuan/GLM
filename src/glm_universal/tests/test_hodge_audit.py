"""Tests for the Hodge folder audit (``substrate/ghost_census.py``).

The marks H1-H8 and the controls are declared in ``CATENARY_HODGE_STUDY``
§3-§4 before the audit code: the exact XOR/AND ring and octad pairs, the
balanced MOG pattern's non-codewords, the covering radius 4, the DHC
alignment convention, the ladder and truncation controls, the item's ternary
control, the zero syndrome energy of every codeword, and ``tool hodge audit``
with its English route.

*Created 20 December 2026 (Phase 405).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from itertools import product
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.substrate import ghost_census as G
from glm_universal.substrate import mog as M


class TestRingAndOctads(unittest.TestCase):

    def test_exact_ring_and_octad_counts(self):
        report = G.hodge_audit()
        ring = report["ring"]
        self.assertTrue(ring["xor_closed"])
        self.assertEqual(ring["and_in_code"], 115648)
        self.assertEqual(ring["and_total"], 16777216)
        self.assertEqual(Fraction(ring["and_rate"]), Fraction(1807, 262144))
        self.assertEqual(ring["octad_pairs"], 287661)
        self.assertEqual(ring["octad_intersections"],
                         {0: 11385, 2: 170016, 4: 106260})
        self.assertEqual(ring["octad_and_in_code"], 11385)
        self.assertEqual(Fraction(ring["octad_and_rate"]), Fraction(15, 379))
        self.assertEqual(ring["octad_mass_defect"],
                         {12: 106260, 14: 170016, 16: 11385})
        self.assertEqual(ring["min_defect_distinct_nonzero"], 12)
        self.assertEqual(ring["min_defect_with_zero_or_equal"], 8)

    def test_zero_and_equal_pairs_are_the_defect_8_control(self):
        zero = 0
        octad = next(m for m in M.GOLAY_MASKS if M.popcount(m) == 8)
        self.assertEqual(M.popcount(zero) + M.popcount(octad)
                         - M.popcount(zero & octad), 8)
        self.assertEqual(M.popcount(octad) + M.popcount(octad)
                         - M.popcount(octad & octad), 8)


class TestBalancedPattern(unittest.TestCase):

    def test_balanced_pattern_has_46080_non_codewords(self):
        report = G.hodge_audit()
        balanced = report["balanced"]
        self.assertEqual(balanced["total"], 6 ** 6)
        self.assertEqual(balanced["codewords"], 576)
        self.assertEqual(balanced["non_codewords"], 46080)
        self.assertFalse(balanced["only_codewords"])

    def test_an_explicit_balanced_non_codeword_exists(self):
        # Choose two cells in each of the six MOG columns.
        cols = []
        for col in range(6):
            cols.append([M.ALIGNED_BITS[6 * r + col] for r in range(4)])
        found = None
        for choice in product(*[[(a, b) for i, a in enumerate(c) for b in c[i + 1:]]
                                for c in cols]):
            mask = 0
            for a, b in choice:
                mask |= (1 << a) | (1 << b)
            if all(M.popcount(mask & M.column_mask(c)) == 2 for c in range(6)):
                if mask not in M.GOLAY_SET:
                    found = mask
                    break
        self.assertIsNotNone(found)


class TestCoveringRadius(unittest.TestCase):

    def test_exact_radius_and_mean(self):
        report = G.hodge_audit()
        covering = report["covering"]
        self.assertEqual(covering["radius"], 4)
        self.assertEqual(Fraction(covering["mean"]), Fraction(3433, 1024))
        self.assertEqual(covering["leader_weights"],
                         {0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771})
        self.assertEqual(covering["vector_distances"],
                         {0: 4096, 1: 98304, 2: 1130496,
                          3: 8290304, 4: 7254016})
        self.assertEqual(sum(covering["vector_distances"].values()), 2 ** 24)


class TestDHCAlignment(unittest.TestCase):

    def test_parity_patterns_and_top_row_flip(self):
        report = G.hodge_audit()
        dhc = report["dhc"]
        self.assertEqual(dhc["parity_patterns"],
                         {"000000": 2048, "111111": 2048})
        self.assertEqual(dhc["plain_aligned"], 2048)
        self.assertEqual(dhc["top_row_flip_normalized"], 4096)
        self.assertEqual(dhc["most_any_frame"], 2048)

    def test_top_row_flip_turns_all_odd_into_all_even(self):
        odd = next(m for m in M.GOLAY_MASKS
                   if all(M.popcount(m & c) % 2 == 1 for c in M.COLUMNS))
        top_row = 0
        for col in range(6):
            top_row |= 1 << M.ALIGNED_BITS[col]
        flipped = odd ^ top_row
        self.assertTrue(all(M.popcount(flipped & c) % 2 == 0
                            for c in M.COLUMNS))


class TestLadderAndTruncation(unittest.TestCase):

    def test_ladder_and_information_set_control(self):
        report = G.hodge_audit()
        ladder = report["ladder"]
        self.assertEqual(ladder["4_2_2"]["and_in_code"], 16)
        self.assertEqual(ladder["4_2_2"]["and_total"], 16)
        self.assertEqual(ladder["8_4_4"]["and_in_code"], 88)
        self.assertEqual(ladder["8_4_4"]["and_total"], 256)
        self.assertEqual(ladder["24_12_8"]["and_in_code"], 115648)
        self.assertEqual(ladder["24_12_8"]["and_total"], 16777216)
        self.assertEqual(ladder["truncation_12_info"]["images"], 4096)
        self.assertEqual(ladder["truncation_12_info"]["rate"], "1")
        self.assertEqual(ladder["truncation_12_dependent"]["images"], 2048)
        self.assertEqual(ladder["truncation_12_dependent"]["rate"], "65/128")
        self.assertEqual(ladder["truncation_14"]["images"], 4096)
        self.assertEqual(ladder["truncation_14"]["rate"], "1057/4096")

    def test_item_ternary_generator_is_not_the_ternary_golay_code(self):
        matrix = (
            [1, 0, 0, 0, 0, 0, 1, 1, 1, 1, 1, 1],
            [0, 1, 0, 0, 0, 0, 1, 2, 2, 1, 2, 2],
            [0, 0, 1, 0, 0, 0, 1, 2, 1, 2, 2, 1],
            [0, 0, 0, 1, 0, 0, 1, 1, 2, 2, 1, 2],
            [0, 0, 0, 0, 1, 0, 1, 2, 1, 1, 2, 2],
            [0, 0, 0, 0, 0, 1, 1, 2, 2, 2, 1, 1],
        )
        weights = {}
        for message in product((0, 1, 2), repeat=6):
            word = [0] * 12
            for i, coefficient in enumerate(message):
                for j in range(12):
                    word[j] = (word[j] + coefficient * matrix[i][j]) % 3
            weight = sum(1 for x in word if x)
            weights[weight] = weights.get(weight, 0) + 1
        self.assertEqual(sum(weights.values()), 729)
        self.assertEqual(weights, {0: 1, 3: 2, 4: 14, 5: 34, 6: 54,
                                   7: 164, 8: 196, 9: 128, 10: 92,
                                   11: 40, 12: 4})
        self.assertEqual(min(w for w in weights if w), 3)
        self.assertNotEqual(weights, {0: 1, 6: 264, 9: 440, 12: 24})


class TestEnergyAndTool(unittest.TestCase):

    def test_every_codeword_has_zero_syndrome_energy(self):
        report = G.hodge_audit()
        self.assertEqual(report["emc2"]["zero_energy_codewords"], 4096)
        self.assertEqual(report["emc2"]["nonzero_codewords_zero_energy"], 4095)
        self.assertEqual(M.GOLAY.syndrome_int(0), 0)

    def test_marks_no_float_site(self):
        report = G.hodge_audit()
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])
        self.assertEqual(exactness.module_float_sites(Path(G.__file__)), {})

    def test_tool_and_english_route(self):
        got = tb.run_tool("tool hodge audit")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("hodge audit: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["AND in code"], 115648)
        self.assertEqual(got.figures["balanced non-codewords"], 46080)
        self.assertEqual(got.figures["covering radius"], 4)
        self.assertEqual(got.figures["zero-energy codewords"], 4096)
        self.assertEqual(tb.phrase_tool(
            "what is the hodge audit of the golay code"), "tool hodge audit")
        self.assertEqual(tb.phrase_tool(
            "is the golay code closed under and"), "tool hodge audit")
        route = tb.phrase_tool("what is the hodge audit of the golay code")
        phrased = tb.run_tool(route)
        self.assertTrue(phrased.ok, phrased.text)


if __name__ == "__main__":
    unittest.main()
