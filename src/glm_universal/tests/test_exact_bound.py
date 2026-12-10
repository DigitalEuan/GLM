"""A named real to k bits, with its bound (the floats round, second part).

Created 10 December 2026.  The marks are those of
``studies/EXACT_BOUND_STUDY.md`` §2, declared before the module was written.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.reasoning import exact_bound as eb
from glm_universal.reasoning import exact_real as er
from glm_universal.runtime.toolbox import phrase_tool, run_tool


class TestTheBound:
    def test_the_bound_is_the_contract(self):
        answer = eb.bound_notation("pi", 12)
        assert answer["bound"] == Fraction(2) ** -12
        assert answer["bound"] == Fraction(1, 4096)
        assert answer["exact"] is False

    def test_the_rational_is_within_its_bound(self):
        answer = eb.bound_notation("pi", 12)
        truth = er.parse_real("pi").at(12 + 64)
        assert abs(answer["rational"] - truth) <= answer["bound"]

    def test_five_constants_at_four_depths(self):
        for name in ("pi", "e", "phi", "sqrt(2)", "cbrt(2)"):
            deeper = er.parse_real(name)
            for bits in (8, 16, 32, 64):
                answer = eb.bound_notation(name, bits)
                assert answer["bound"] == Fraction(2) ** -bits
                assert abs(answer["rational"] - deeper.at(bits + 64)) <= answer["bound"]

    def test_the_bound_shrinks_with_the_bits(self):
        for bits in (8, 16, 24, 32, 64, 128):
            assert eb.bound_notation("pi", bits)["bound"] == Fraction(2) ** -bits

    def test_an_exact_rational_has_no_bound(self):
        answer = eb.bound_notation("3/10", 16)
        assert answer["exact"] is True
        assert answer["bound"] == 0
        assert answer["rational"] == Fraction(3, 10)
        assert answer["interval"] == (Fraction(3, 10), Fraction(3, 10))

    def test_the_interval_is_the_rational_plus_or_minus_the_bound(self):
        answer = eb.bound_notation("e", 20)
        low, high = answer["interval"]
        assert low == answer["rational"] - answer["bound"]
        assert high == answer["rational"] + answer["bound"]

    def test_a_depth_past_the_cap_is_refused(self):
        with pytest.raises(ValueError) as error:
            eb.bound_notation("pi", eb.BIT_CAP + 1)
        assert str(eb.BIT_CAP) in str(error.value)

    def test_a_negative_depth_is_refused(self):
        with pytest.raises(ValueError):
            eb.bound_notation("pi", -1)

    def test_a_notation_it_does_not_read_is_refused(self):
        with pytest.raises(ValueError) as error:
            eb.bound_notation("banana", 16)
        assert "sqrt(" in str(error.value)


class TestTheDecimal:
    def test_a_third_to_five_places(self):
        assert eb.decimal_digits(Fraction(1, 3), 5) == "0.33333"

    def test_a_negative_value_keeps_its_sign(self):
        assert eb.decimal_digits(Fraction(-1, 2), 1) == "-0.5"

    def test_no_places_gives_the_whole_part(self):
        assert eb.decimal_digits(Fraction(7, 2), 0) == "3"

    def test_a_float_is_refused_as_input(self):
        with pytest.raises(TypeError):
            eb.decimal_digits(0.5, 2)


class TestTheTool:
    def test_the_router_answers_with_its_bound(self):
        result = run_tool("tool bound pi to 12 bits")
        assert result.ok
        assert "within 1/4096" in result.text
        assert result.figures["bound"] == Fraction(1, 4096)

    def test_the_router_refuses_a_depth_past_the_cap(self):
        result = run_tool("tool bound pi to 5000 bits")
        assert not result.ok
        assert "4096" in result.text

    def test_the_router_refuses_a_question_with_no_depth(self):
        result = run_tool("tool bound pi")
        assert not result.ok
        assert "to 12 bits" in result.text

    def test_the_sentence_routes_reach_the_tool(self):
        assert (phrase_tool("pi to 12 bits, with its bound")
                == "tool bound pi to 12 bits")
        assert (phrase_tool("what is the bound on sqrt(2) to 40 bits")
                == "tool bound sqrt(2) to 40 bits")
        assert phrase_tool("e to 8 bits") == "tool bound e to 8 bits"

    def test_the_report_holds_all_five_marks(self):
        report = eb.bound_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 5
