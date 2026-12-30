"""Tests for ``glm_universal.reasoning.rule_induction_demos``.

Created 30 December 2026 (Phase 513: reading one exact binary rule from
several worked demonstrations, applying it to a new pair, and refusing when
no rule or more than one rule fits).
"""

from fractions import Fraction

from glm_universal.reasoning import rule_induction_demos as rid


class TestReadingOneRule:
    def test_three_demonstrations_give_multiply(self):
        got = rid.work_out(["2, 3 -> 6", "4, 5 -> 20", "-1, 7 -> -7"], "3, 5")
        assert got["ok"]
        assert got["rule"] == "multiply"
        assert got["answer"] == "15"

    def test_two_demonstrations_give_add(self):
        got = rid.work_out(["1, 2 -> 3", "5, 4 -> 9"], "7, 8")
        assert got["ok"]
        assert got["rule"] == "add"
        assert got["answer"] == "15"

    def test_two_demonstrations_give_divide_with_an_exact_fraction(self):
        got = rid.work_out(["1, 4 -> 1/4", "2, 8 -> 1/4"], "3, 9")
        assert got["ok"]
        assert got["rule"] == "divide"
        assert got["answer"] == "1/3"
        assert got["value"] == "1/3"

    def test_two_demonstrations_give_reverse_subtract(self):
        got = rid.work_out(["2, 7 -> 5", "1, 4 -> 3"], "10, 3")
        assert got["ok"]
        assert got["rule"] == "reverse subtract"
        assert got["answer"] == "-7"

    def test_a_decimal_worked_answer_is_read_exactly(self):
        got = rid.work_out(["2, 4 -> 0.5", "6, 12 -> 0.5"], "5, 20")
        assert got["ok"]
        assert got["rule"] == "divide"
        assert got["answer"] == "1/4"

    def test_the_worked_operation_is_described(self):
        got = rid.work_out(["1, 2 -> 3", "5, 4 -> 9"], "7, 8")
        assert got["described"] == "7 + 8"
        assert got["text"] == "7 + 8 = 15"


class TestRefusals:
    def test_no_demonstration_is_a_data_refusal(self):
        got = rid.work_out([], "1, 2")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert "no demonstration" in got["text"]

    def test_a_hole_in_a_demonstration_is_a_data_refusal(self):
        got = rid.work_out(["2, hole -> 6"], "1, 2")
        assert not got["ok"]
        assert got["precondition"] == "data"

    def test_a_word_that_is_not_a_number_is_a_data_refusal(self):
        got = rid.work_out(["2, three -> 6"], "1, 2")
        assert not got["ok"]
        assert got["precondition"] == "data"

    def test_no_fitting_rule_is_a_law_refusal(self):
        got = rid.work_out(["2, 3 -> 100"], "1, 2")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "no declared operation" in got["text"]

    def test_one_demonstration_ties_add_and_multiply(self):
        got = rid.work_out(["2, 2 -> 4"], "3, 3")
        assert not got["ok"]
        assert got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        assert "add" in got["text"] and "multiply" in got["text"]

    def test_a_zero_divisor_in_the_new_input_is_a_data_refusal(self):
        got = rid.work_out(["6, 2 -> 3", "9, 3 -> 3"], "5, 0")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert got["rule"] == "divide"
        assert "zero" in got["text"]

    def test_a_malformed_new_input_is_a_data_refusal(self):
        got = rid.work_out(["2, 3 -> 6"], "1")
        assert not got["ok"]
        assert got["precondition"] == "data"
        assert got["rule"] == "multiply"

    def test_a_single_demonstration_no_operation_fits_is_not_guessed(self):
        got = rid.induce_rule(["1, 1 -> 3"])
        assert not got["ok"]
        assert got["precondition"] == "law"


class TestHelpers:
    def test_parse_demonstration_and_inputs(self):
        assert rid.parse_demonstration("2, 3 -> 6") == (
            Fraction(2), Fraction(3), Fraction(6))
        assert rid.parse_demonstration("2, 3") is None
        assert rid.parse_demonstration("2, 3 -> hole") is None
        assert rid.parse_inputs("3, 5") == (Fraction(3), Fraction(5))
        assert rid.parse_inputs("3, 5, 7") is None

    def test_apply_rule_refuses_a_zero_divisor(self):
        assert rid.apply_rule("divide", Fraction(1), Fraction(0)) is None
        assert rid.apply_rule("add", Fraction(1), Fraction(2)) == Fraction(3)
        assert rid.apply_rule("average", Fraction(1), Fraction(2)) == Fraction(3, 2)

    def test_the_declared_operations_are_named_in_one_place(self):
        assert len(rid.OPERATIONS) == 7
        assert [n for n, _s, _t in rid.OPERATIONS] == [
            "add", "subtract", "reverse subtract", "multiply", "divide",
            "reverse divide", "average"]
        assert rid.__all__ == ["OPERATIONS", "parse_demonstration",
                               "parse_inputs", "fits", "apply_rule",
                               "induce_rule", "work_out"]
