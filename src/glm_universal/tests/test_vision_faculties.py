"""Tests for the three faculties ported from ``glm_vision_experiments_v14``."""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.capabilities import harness
from glm_universal.reasoning import vision_faculties as vf

TURN = (
    (((1, 2), (3, 4)), ((3, 1), (4, 2))),
    (((5, 6), (7, 8)), ((7, 5), (8, 6))),
)
FALL = (
    (((1, 0), (0, 0)), ((0, 0), (1, 0))),
    (((0, 2), (0, 0)), ((0, 0), (0, 2))),
)
RECOLOUR = ((((1, 0), (0, 1)), ((2, 0), (0, 2))),)


class UnderstandTest(unittest.TestCase):
    def test_the_turn_is_built_and_verified(self) -> None:
        built = vf.understand(TURN)
        good = tuple(c.name for c in built if vf.verify(c, TURN))
        self.assertIn("rotate_90", good)

    def test_the_fall_is_built_and_verified(self) -> None:
        good = tuple(c.name for c in vf.understand(FALL) if vf.verify(c, FALL))
        self.assertIn("gravity_down", good)

    def test_the_recolour_is_built_and_verified(self) -> None:
        good = tuple(c.name for c in vf.understand(RECOLOUR) if vf.verify(c, RECOLOUR))
        self.assertIn("recolour", good)

    def test_a_rule_that_does_not_hold_is_not_verified(self) -> None:
        wrong = vf.Candidate("rotate_180", vf.OPERATIONS["rotate_180"])
        self.assertFalse(vf.verify(wrong, TURN))


class FilterTest(unittest.TestCase):
    def test_the_right_rule_survives_the_look(self) -> None:
        kept, _ = vf.filter_candidates(TURN)
        self.assertIn("rotate_90", tuple(c.name for c, _ in kept))

    def test_the_filter_cuts_something(self) -> None:
        kept, cut = vf.filter_candidates(TURN)
        self.assertTrue(cut)
        self.assertEqual(len(kept) + len(cut), len(vf.understand(TURN)))

    def test_a_candidate_that_cannot_run_is_cut_with_a_reason(self) -> None:
        def boom(grid):
            raise ValueError("no")
        seen = vf.look(boom, TURN)
        self.assertFalse(seen.passes)
        self.assertIn("ValueError", seen.reasons[0])

    def test_the_density_test_is_exact(self) -> None:
        self.assertIsInstance(vf._density(((1, 0), (0, 0))), Fraction)
        self.assertEqual(vf._density(((1, 0), (0, 0))), Fraction(1, 4))
        self.assertEqual(vf.DENSITY_TOLERANCE, Fraction(1, 5))

    def test_the_look_has_eight_dimensions(self) -> None:
        seen = vf.look(vf.OPERATIONS["rotate_90"], TURN)
        self.assertEqual(seen.n_passes, 8)
        self.assertTrue(seen.passes)


class CrossDomainTest(unittest.TestCase):
    def test_every_operation_has_words(self) -> None:
        for name in vf.OPERATIONS:
            self.assertTrue(vf.words_for(name), name)

    def test_every_operation_parses_back(self) -> None:
        self.assertEqual(len(vf.round_trip()), len(vf.OPERATIONS))

    def test_an_unknown_phrase_names_nothing(self) -> None:
        self.assertEqual(vf.words_to_operation("make it louder"), "")


class ProbeTest(unittest.TestCase):
    def test_the_three_probes_hold(self) -> None:
        for name in ("vision_filter_cuts_before_verifying",
                     "vision_understand_builds_the_rule",
                     "vision_cross_domain_names_every_operation"):
            result = harness.run_probe(name)
            self.assertEqual(result["verdict"], "holds", result)
            self.assertFalse(result["surprise"], result)

    def test_the_report_names_the_three_faculties(self) -> None:
        text = vf.report()
        for word in ("understand", "filter", "verify", "cross-domain"):
            self.assertIn(word, text)


if __name__ == "__main__":
    unittest.main()
