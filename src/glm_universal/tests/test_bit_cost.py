"""Tests for the wobble study's I3 instrument (``reasoning/bit_cost``).

The marks are the three declared questions and three check values of
``WOBBLE_BIT_REVERSIBILITY_STUDY`` §3, fixed before the instrument was built:
the positional mean over ``2^k`` steps is ``2 - 2^(1-k)``, the Gray ordering
costs one flip per step, and the random-pair null on 24-bit words is ``12``.

*Created 15 December 2026 (Phase 292; ``BUILD_ORDER.md`` ordered task 4 -- the
wobble item's I3 instrument).*
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.reasoning import bit_cost as bc
from glm_universal.reasoning import reversible as rv
from glm_universal.runtime import toolbox as tb


class TestClosedForms(unittest.TestCase):

    def test_positional_mean_is_the_declared_closed_form(self):
        for width in range(1, 9):
            counts = rv.transition_counts(
                rv.counting_sequence(width, "binary"))
            self.assertEqual(Fraction(sum(counts), len(counts)),
                             bc.positional_mean(width))
        self.assertEqual(bc.positional_mean(24), Fraction(16777215, 8388608))
        self.assertEqual(bc.positional_mean(24),
                         2 - Fraction(1, 1 << 23))

    def test_gray_cost_is_one_bit_at_every_step(self):
        for width in range(1, 9):
            counts = rv.transition_counts(rv.counting_sequence(width, "gray"))
            self.assertEqual(Fraction(sum(counts), len(counts)),
                             bc.gray_mean(width))
            self.assertEqual(max(counts), bc.gray_largest(width))
        self.assertEqual(bc.gray_mean(24), Fraction(1))
        self.assertEqual(bc.gray_largest(24), 1)

    def test_the_random_pair_null_is_twelve_on_24_bits(self):
        self.assertEqual(bc.random_pair_mean(24), Fraction(12))
        self.assertEqual(bc.random_pair_mean(24), Fraction(24, 2))

    def test_the_random_pair_null_agrees_with_an_enumeration(self):
        total = 0
        for a in range(16):
            for b in range(16):
                total += bc.step_size(a, b, 4)
        self.assertEqual(Fraction(total, 16 * 16),
                         bc.random_pair_mean(4))


class TestDeclaredQuestions(unittest.TestCase):

    def test_three_declared_questions_are_answered(self):
        report = bc.bit_cost_report()
        self.assertEqual(report["asked"], 3)
        self.assertEqual(report["answered"], 3)
        self.assertEqual(len(report["questions"]), 3)
        self.assertTrue(report["bar_met"])
        self.assertEqual(report["without"], 0)

    def test_the_check_values_hold(self):
        report = bc.bit_cost_report()
        self.assertTrue(report["checks_hold"])
        self.assertEqual(report["checks"]["positional_mean"],
                         "16777215/8388608")
        self.assertEqual(report["checks"]["positional_mean_formula"],
                         "2 - 2^(1-24)")
        self.assertEqual(report["checks"]["gray"], "1")
        self.assertEqual(report["checks"]["random_pair_null"], "12")

    def test_protocol_one_reproduces_the_item(self):
        proto = bc.protocol_one(10000, 24)
        self.assertEqual(proto["binary_mean"], "3999/2000")
        self.assertEqual(proto["binary_largest"], 14)
        self.assertEqual(proto["gray_mean"], "1")
        self.assertEqual(proto["gray_largest"], 1)

    def test_an_ordering_is_measured_in_exact_integers(self):
        got = bc.ordering_cost([0, 1, 2, 3], width=2)
        self.assertEqual(got["flips"], 4)
        self.assertEqual(got["mean"], Fraction(4, 3))
        self.assertEqual(got["largest"], 2)

    def test_an_ordering_of_one_address_is_refused(self):
        with self.assertRaises(ValueError):
            bc.ordering_cost([0], width=2)

    def test_a_sample_wraps_at_the_width(self):
        got = bc.sample_cost("binary", 4, width=2)
        self.assertEqual(got["steps"], 4)
        self.assertEqual(got["flips"], 6)
        self.assertEqual(got["mean"], Fraction(3, 2))


class TestTheTool(unittest.TestCase):

    def test_the_tool_answers_the_report(self):
        result = tb.run_tool("tool bit cost")
        self.assertTrue(result.ok)
        self.assertIn("16777215/8388608", result.text)
        self.assertIn("Gray ordering 1", result.text)
        self.assertIn("random-pair null 12", result.text)
        self.assertIn("checks hold True", result.text)

    def test_a_question_reaches_the_tool(self):
        self.assertEqual(
            "tool bit cost",
            tb.phrase_tool("what is the bit cost of the 24-bit binary counter"))


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
