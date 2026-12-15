"""The exact multi-radical equality added from the supplied
``Process-Based Exact Arithmetic`` package (Phase 297).

The cases are the item's own exact controls: a rational square root
normalized, a perfect square collapsing to a rational, a quadratic field
inverse, a multi-radical inverse and a Ramanujan denesting, plus the two
negative controls (distinct multi-radicals and a non-denestable nested
square root).
"""

from pathlib import Path

import pytest

from glm_universal.reasoning import exact_compare, exact_surd, exactness


def test_square_root_normalizes_and_squares_to_rational():
    assert exact_surd.parse_surd("sqrt(8)") == exact_surd.parse_surd("2*sqrt(2)")
    answer = exact_compare.compare_notation("sqrt(8)*sqrt(8)", "8")
    assert answer["order"] == "equal"
    assert answer["decided_at"] == 0
    assert answer["exact_surds"] is True


def test_rational_perfect_square_collapses():
    assert exact_compare.compare_notation("sqrt(9/4)", "3/2")["order"] == "equal"


def test_quadratic_inverse_equals_one():
    answer = exact_compare.compare_notation(
        "(1 + sqrt(2)) * (sqrt(2) - 1)", "1")
    assert answer["order"] == "equal"
    assert answer["exact_surds"] is True


def test_multi_radical_inverse_equals_one():
    answer = exact_compare.compare_notation(
        "(sqrt(2) + sqrt(3) + sqrt(5)) / (sqrt(2) + sqrt(3) + sqrt(5))", "1")
    assert answer["order"] == "equal"


def test_ramanujan_denesting_is_exact():
    assert exact_surd.parse_surd("sqrt(3 + 2*sqrt(2))") == \
        exact_surd.parse_surd("1 + sqrt(2)")
    assert exact_compare.compare_notation(
        "sqrt(3 + 2*sqrt(2))", "1 + sqrt(2)")["order"] == "equal"


def test_power_of_a_difference_is_exact():
    assert exact_compare.compare_notation(
        "(sqrt(3) - 1)^2", "4 - 2*sqrt(3)")["order"] == "equal"


def test_distinct_multi_radicals_are_not_equal():
    assert exact_compare.compare_notation("sqrt(2)", "sqrt(3)")["order"] != "equal"
    assert exact_compare.compare_notation(
        "1 + sqrt(2) + sqrt(3)", "1 + sqrt(2) - sqrt(3)")["order"] != "equal"
    assert exact_surd.surd_equality("sqrt(2)", "sqrt(3)") is False


def test_non_denestable_nested_root_stays_outside_the_algebra():
    assert exact_surd.surd_equality(
        "sqrt(2 + sqrt(2))", "sqrt(2 + sqrt(2))") is None
    #  The process comparison remains the fallback, and still refuses.
    assert exact_compare.compare_notation(
        "sqrt(2 + sqrt(2))", "sqrt(2 + sqrt(2))")["order"] == "undecided"


def test_pi_against_itself_stays_undecided():
    assert exact_compare.compare_notation("pi", "pi")["order"] == "undecided"


def test_tool_compare_answers_surd_equality():
    from glm_universal.runtime import toolbox
    result = toolbox.run_tool("tool compare sqrt(8)*sqrt(8), 8")
    assert result.ok and "equal" in result.text


def test_a_power_binds_tighter_than_a_leading_minus():
    """``-sqrt(4)^2`` is ``-(sqrt(4)^2)``, and brackets keep the other reading."""
    assert exact_surd.parse_surd("-sqrt(4)^2") == exact_surd.parse_surd("-4")
    assert exact_surd.parse_surd("(-sqrt(4))^2") == exact_surd.parse_surd("4")
    assert exact_compare.compare_notation(
        "-sqrt(2)^2", "-2")["order"] == "equal"


def test_exact_surd_module_has_no_float_sites():
    path = Path(exact_surd.__file__)
    assert exactness.module_float_sites(path) == {}
