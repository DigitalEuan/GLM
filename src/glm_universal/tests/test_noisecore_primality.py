"""Tests for the item's primality rule, measured against the tree's own."""

from __future__ import annotations

import unittest

from glm_universal.reasoning import noisecore_primality as np_


class TheRuleTest(unittest.TestCase):
    def test_a_prime_has_no_collapse_event(self) -> None:
        for prime in (2, 3, 5, 7, 11, 97, 9973):
            self.assertEqual(np_.spectrum(prime), (), prime)
            self.assertEqual(np_.classify(prime), "no collapse")

    def test_a_composite_has_its_divisors(self) -> None:
        self.assertEqual(np_.spectrum(12), (2, 3))
        self.assertEqual(np_.spectrum(49), (7,))
        self.assertEqual(np_.classify(12), "resonant")

    def test_a_square_root_is_included(self) -> None:
        """The item's range runs to isqrt(n) inclusive, so 49 resonates at 7."""
        self.assertIn(7, np_.spectrum(49))

    def test_four_resonates_at_two(self) -> None:
        self.assertEqual(np_.spectrum(4), (2,))


class TheComparisonTest(unittest.TestCase):
    def test_the_two_routes_agree_over_a_thousand(self) -> None:
        figures = np_.compare(1000)
        self.assertEqual(int(figures["disagree"]), 0)
        self.assertEqual(figures["first disagreement"], "none")

    def test_the_sweep_counts_what_it_should(self) -> None:
        figures = np_.compare(100)
        self.assertEqual(int(figures["integers swept"]), 99)
        self.assertEqual(int(figures["primes"]), 25)      # primes below 100
        self.assertEqual(int(figures["composites"]), 74)

    def test_the_report_states_the_two_counts(self) -> None:
        text = np_.report(200)
        self.assertIn("agree", text)
        self.assertIn("disagree", text)


if __name__ == "__main__":
    unittest.main()
