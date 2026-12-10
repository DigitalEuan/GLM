"""Tests for the typed physical operators the formula-wheel item's Priority 5 asks for.

*Created 9 December 2026 (the formula-wheel round, Priority 5).*
"""

from __future__ import annotations

import unittest
from fractions import Fraction

from glm_universal.engineering import operators as ops
from glm_universal.engineering.smith import GaussQ


def g(re, im=0) -> GaussQ:
    return GaussQ(Fraction(re), Fraction(im))


class ConjugationAndProjectionTest(unittest.TestCase):
    def test_conj_twice_is_the_identity(self) -> None:
        self.assertEqual(ops.conjugate(ops.conjugate(g(3, 4))), g(3, 4))

    def test_the_projections_are_the_parts(self) -> None:
        self.assertEqual(ops.real_part(g(3, -4)), 3)
        self.assertEqual(ops.imaginary_part(g(3, -4)), -4)

    def test_magnitude_is_exact_where_it_can_be(self) -> None:
        self.assertEqual(ops.magnitude(g(3, 4)), 5)
        self.assertEqual(ops.magnitude(g(0, -2)), 2)

    def test_an_irrational_magnitude_refuses_rather_than_returning_a_float(self) -> None:
        with self.assertRaises(ops.OperatorError):
            ops.magnitude(g(1, 1))
        self.assertEqual(ops.magnitude_squared(g(1, 1)), 2)

    def test_phase_is_quarter_turns_on_the_axes_and_refused_off_them(self) -> None:
        self.assertEqual([ops.quarter_turn_phase(g(1)), ops.quarter_turn_phase(g(0, 1)),
                          ops.quarter_turn_phase(g(-1)), ops.quarter_turn_phase(g(0, -1))],
                         [0, 1, 2, 3])
        with self.assertRaises(ops.OperatorError):
            ops.quarter_turn_phase(g(1, 1))


class PowerTest(unittest.TestCase):
    def test_integer_powers_are_exact(self) -> None:
        self.assertEqual(ops.power(g(1, 1), 2), g(0, 2))
        self.assertEqual(ops.power(g(1, 1), 0), g(1))
        self.assertEqual(ops.power(g(1, 1), 4), g(-4))

    def test_a_negative_power_is_the_reciprocal_power(self) -> None:
        self.assertEqual(ops.power(g(1, 1), -1), g(Fraction(1, 2), Fraction(-1, 2)))
        self.assertEqual(ops.power(g(0, 1), -1), g(0, -1))

    def test_a_rational_root_is_exact_where_it_exists(self) -> None:
        """sqrt(3 + 4j) = 2 + j, exactly: (2 + j)^2 = 3 + 4j."""
        self.assertEqual(ops.rational_power(g(3, 4), 1, 2), g(2, 1))

    def test_a_rational_root_refuses_where_it_does_not(self) -> None:
        with self.assertRaises(ops.OperatorError):
            ops.rational_power(g(1, 1), 1, 2)

    def test_a_non_integer_exponent_needs_the_rational_operator(self) -> None:
        with self.assertRaises(ops.OperatorError):
            ops.power(g(1, 1), Fraction(1, 2))


class ProductsTest(unittest.TestCase):
    def test_the_real_dot_product_is_exact(self) -> None:
        self.assertEqual(ops.dot([1, 2, 3], [4, 5, 6]), 32)

    def test_a_complex_vector_has_no_real_dot_product(self) -> None:
        with self.assertRaises(ops.OperatorError):
            ops.dot([g(1, 1)], [g(1)])

    def test_the_inner_product_conjugates_the_first_side(self) -> None:
        self.assertEqual(ops.inner_product([g(0, 1)], [g(1)]), g(0, -1))

    def test_the_cross_product_follows_the_right_hand_rule(self) -> None:
        self.assertEqual(ops.cross([1, 0, 0], [0, 1, 0]), (0, 0, 1))
        self.assertEqual(ops.cross([1, 0, 0], [1, 0, 0]), (0, 0, 0))

    def test_the_cross_product_is_defined_on_three_vectors_only(self) -> None:
        with self.assertRaises(ops.OperatorError):
            ops.cross([1, 0], [0, 1])

    def test_a_matrix_times_a_vector_contracts(self) -> None:
        self.assertEqual(ops.matvec([[1, 2], [3, 4]], [1, 1]), [3, 7])


class ComplexPowerNeedsTheConjugationTest(unittest.TestCase):
    """The item's W2 defect: ordinary multiplication is not complex power."""

    def test_apparent_power_conjugates_the_current(self) -> None:
        self.assertEqual(ops.apparent_power(g(1), g(0, 1)), g(0, -1))

    def test_plain_multiplication_gives_the_other_sign(self) -> None:
        self.assertEqual(ops.plain_product(g(1), g(0, 1)), g(0, 1))

    def test_the_reactive_power_carries_the_sign_the_conjugation_gives(self) -> None:
        self.assertEqual(ops.reactive_power(g(1), g(0, 1)), -1)
        self.assertEqual(ops.active_power(g(1), g(0, 1)), 0)

    def test_the_two_products_differ_for_every_pure_reactive_load(self) -> None:
        for current in (g(0, 1), g(0, -1), g(0, 3)):
            self.assertNotEqual(ops.apparent_power(g(1), current),
                                ops.plain_product(g(1), current))


class TheChecksTest(unittest.TestCase):
    def test_every_declared_check_holds(self) -> None:
        checks = ops.operator_checks()
        failures = [name for name, ok in checks if not ok]
        self.assertEqual(failures, [])
        self.assertEqual(len(checks), 17)


if __name__ == "__main__":
    unittest.main()
