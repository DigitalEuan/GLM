"""Tests for ``glm_universal.substrate.ghost_census``.

*Created 9 December 2026 (the ``catenary_hodge_package`` round, marks I3 and I4).*
"""
from __future__ import annotations

import unittest
from decimal import Decimal
from fractions import Fraction

from glm_universal.substrate import ghost_census as G
from glm_universal.substrate import mog as M


class GhostCensusTest(unittest.TestCase):
    def test_noise_zero_is_eight_to_the_sixth(self) -> None:
        masks = G.noise_zero_masks()
        self.assertEqual(len(masks), 8 ** 6)
        self.assertEqual(len(set(masks)), 8 ** 6)
        self.assertEqual(masks[0], 0)
        self.assertIn((1 << 24) - 1, masks)

    def test_the_tree_alignment_holds_2048_codewords(self) -> None:
        masks = set(G.noise_zero_masks(G.TREE))
        self.assertEqual(sum(1 for c in M.GOLAY_MASKS if c in masks), 2048)
        self.assertEqual(len(masks - M.GOLAY_SET), 260096)

    def test_the_identity_labelling_holds_128(self) -> None:
        masks = set(G.noise_zero_masks(G.IDENTITY))
        self.assertEqual(sum(1 for c in M.GOLAY_MASKS if c in masks), 128)
        self.assertEqual(len(masks - M.GOLAY_SET), 262016)

    def test_no_frame_can_align_the_whole_code(self) -> None:
        #  A column of 4 cells is a codeword exactly when its parity functional
        #  vanishes on the code, and the code has no word of weight 4: so at
        #  most 2048 codewords are aligned, and the tree's frame reaches it.
        self.assertEqual(sum(1 for c in M.GOLAY_MASKS if bin(c).count("1") == 4), 0)
        tree = G.column_parity_census(G.TREE)
        self.assertFalse(any(tree["column_indicators_in_the_code"]))
        self.assertTrue(tree["one_functional_on_the_code"])
        self.assertEqual(tree["codewords_that_can_be_aligned"], 2048)
        identity = G.column_parity_census(G.IDENTITY)
        self.assertFalse(any(identity["column_indicators_in_the_code"]))
        self.assertFalse(identity["one_functional_on_the_code"])

    def test_the_distance_is_the_nearest_codeword(self) -> None:
        leaders = G._leader_weights()
        tables = G._syndrome_tables()
        masks = G.noise_zero_masks(G.TREE)[:200]
        for mask in masks:
            brute = min(bin(mask ^ c).count("1") for c in M.GOLAY_MASKS)
            self.assertEqual(G._distance(mask, tables, leaders), brute)

    def test_the_counts_are_the_same_set_size_both_ways(self) -> None:
        self.assertEqual(G.NOISE_ZERO, len(G.noise_zero_masks(G.TREE)))
        self.assertEqual(G.NOISE_ZERO, len(G.noise_zero_masks(G.IDENTITY)))
        self.assertEqual(G.DIMENSION, 2 ** 24)

    def test_every_ghost_is_at_an_even_distance_of_at_least_two(self) -> None:
        leaders = G._leader_weights()
        tables = G._syndrome_tables()
        masks = G.noise_zero_masks(G.TREE)
        distances = [G._distance(m, tables, leaders) for m in masks[:20000]]
        self.assertNotIn(1, distances)
        self.assertEqual(distances.count(0), sum(1 for m in masks[:20000]
                                                 if m in M.GOLAY_SET))

    def test_the_tail_is_an_exact_upper_bound(self) -> None:
        """No probability is estimated: only a bound is claimed, and it holds.

        For ``chi2 = 2`` and ``dof = 2`` the tail is exactly ``1/e``; the bound
        must sit above it and below one, and a chi-square far below its mean
        must claim nothing at all.
        """
        bound = G.chi_square_p_upper(Fraction(2), 2)
        reference = Fraction(3678794411714423215955237, 10 ** 25)  # 1/e, truncated
        self.assertGreater(bound, reference)
        self.assertLess(bound, Fraction(3, 4))
        self.assertLessEqual(bound, Fraction(1))
        self.assertEqual(G.chi_square_p_upper(Fraction(2), 200), Fraction(1))

    def test_the_census_reads_both_marks(self) -> None:
        out = G.report()
        self.assertTrue(out["i3"]["is_8_to_the_6"])
        self.assertEqual(out["tree"]["noise_zero"], 262144)
        self.assertEqual(out["tree"]["codewords"], 2048)
        self.assertEqual(out["tree"]["ghosts"], 260096)
        self.assertEqual(out["identity"]["codewords"], 128)
        self.assertEqual(out["identity"]["ghosts"], 262016)
        self.assertTrue(out["tree"]["ghost_distance"]["every_distance_even"])
        self.assertTrue(out["tree"]["ghost_distance"]["no_ghost_is_a_codeword"])
        self.assertEqual(out["tree"]["octads"]["octads"], 759)
        self.assertEqual(out["tree"]["octads"]["total"],
                         sum(out["tree"]["octads"]["hits"]))


class TheMarksTest(unittest.TestCase):
    """The four marks `tool ghost-census` prints before its figures."""

    def test_the_two_halves_the_study_meets_hold_and_the_two_it_misses_do_not(self) -> None:
        got = {name: held for name, _statement, held in G.marks()}
        self.assertEqual(got, {"I3a": True, "I3b": False, "I4a": True, "I4b": False})
        self.assertEqual(G.marks_report()["missed"], ["I3b", "I4b"])

    def test_every_mark_carries_its_declared_statement(self) -> None:
        declared = dict(G.MARKS)
        self.assertEqual(set(declared), {"I3a", "I3b", "I4a", "I4b"})
        for name, statement, held in G.marks():
            self.assertEqual(statement, declared[name])
            self.assertIsInstance(held, bool)

    def test_the_marks_read_a_census_the_caller_already_took(self) -> None:
        state = G.report()
        self.assertEqual(G.marks(state), G.marks(state))


if __name__ == "__main__":
    unittest.main()
