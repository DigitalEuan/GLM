"""The exact comparison of two written reals (the floats round).

Created 10 December 2026.  The marks are those of
``studies/EXACT_COMPARE_STUDY.md`` §2, declared before the module was written.
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.reasoning import exact_compare as ec
from glm_universal.runtime.toolbox import run_tool


class TestTheComparison:
    def test_the_witness_pairs_are_answered_exactly(self):
        #  Each pair is one where a binary64 answers "equal" and the truth is
        #  not equal.
        for left, right, order in (
            ("1/3 + 2^-60", "1/3", "above"),
            ("10000000000000001", "10000000000000000", "above"),
            ("1 + 2^-53", "1", "above"),
            ("1/3", "1/3 + 2^-60", "below"),
        ):
            answer = ec.compare_notation(left, right)
            assert answer["order"] == order
            assert answer["rounded"] == "equal"
            assert answer["rounded"] != answer["order"]

    def test_the_certificate_separates_the_two(self):
        #  A process against a rational: the certificate is the two
        #  enclosures and the slack, at the precision it took.
        answer = ec.compare_notation("sqrt(2)", "1.4142135623730951")
        certificate = answer["certificate"]
        assert (abs(certificate["left_at"] - certificate["right_at"])
                > certificate["slack"])
        assert certificate["slack"] == Fraction(2) ** (-answer["decided_at"])

    def test_the_budget_is_spent_before_a_refusal(self):
        near_pi = str(ec.er.pi().at(40))
        small = ec.compare_notation(near_pi, "pi", budget=40)
        assert small["order"] == "undecided"
        assert small["budget"] == 40
        assert "not separated within 40 bits" in small["reason"]
        large = ec.compare_notation(near_pi, "pi", budget=96)
        assert large["order"] == "above"

    def test_two_exact_rationals_are_decided_at_no_budget(self):
        #  The repair of the study's §6a: 0.1 + 0.2 and 0.3 are both 3/10,
        #  and the process comparison would have called that "undecided".
        answer = ec.compare_notation("0.1 + 0.2", "0.3")
        assert answer["order"] == "equal"
        assert answer["exact_rationals"] is True
        assert answer["certificate"]["left_at"] == Fraction(3, 10)
        assert ec.compare_notation("0.1 + 0.2", "0.31")["order"] == "below"

    def test_a_process_against_itself_is_never_decided(self):
        answer = ec.compare_notation("pi", "pi", budget=96)
        assert answer["order"] == "undecided"
        assert answer["enclosures"]["left_at"] == answer["enclosures"]["right_at"]

    def test_binary64_is_exact_rational_rounding(self):
        assert ec.binary64(Fraction(1, 3)) == Fraction(6004799503160661, 18014398509481984)
        assert ec.binary64(Fraction(1)) == Fraction(1)
        assert ec.binary64(Fraction(0)) == Fraction(0)
        #  Ties go to even: 1 + 2**-53 is exactly between 1 and 1 + 2**-52,
        #  and the even one is 1.
        assert ec.binary64(Fraction(1) + Fraction(2) ** -53) == Fraction(1)
        #  One ulp above 1 is held exactly.
        assert ec.binary64(Fraction(1) + Fraction(2) ** -52) == Fraction(1) + Fraction(2) ** -52

    def test_a_notation_it_does_not_read_is_refused(self):
        with pytest.raises(ValueError) as error:
            ec.compare_notation("banana", "1")
        assert "sqrt(" in str(error.value)


class TestTheTool:
    def test_the_router_answers_the_witness_pair(self):
        result = run_tool("tool compare 1/3 + 2^-60, 1/3")
        assert result.ok
        assert "is above" in result.text
        assert "A binary64 would answer equal" in result.text
        assert result.figures["order"] == "above"

    def test_the_router_refuses_a_notation_it_does_not_read(self):
        result = run_tool("tool compare banana, 1")
        assert not result.ok
        assert "refused" in result.text
        assert "sqrt(" in result.text

    def test_the_router_refuses_one_side(self):
        result = run_tool("tool compare 1/3")
        assert not result.ok
        assert "two written reals" in result.text

    def test_the_router_reports_an_undecided_pair(self):
        near_pi = str(ec.er.pi().at(40))
        result = run_tool(f"tool compare {near_pi}, pi")
        #  The default budget is 96, so this one is decided; the refusal is
        #  reached through the module's own budget.
        assert result.ok
        assert "is above" in result.text

    def test_the_router_answers_an_equal_pair_without_a_budget(self):
        result = run_tool("tool compare 0.1 + 0.2, 0.3")
        assert result.ok
        assert "is equal to 0.3" in result.text
        assert "needs no budget" in result.text
        assert "A binary64 would answer equal" in result.text

    def test_the_sentence_router_reaches_the_tool(self):
        from glm_universal.runtime.toolbox import phrase_tool
        assert phrase_tool("is 1/3 + 2^-60 below 1/3") == "tool compare 1/3 + 2^-60, 1/3"
        assert phrase_tool("compare pi with 3") == "tool compare pi, 3"

    def test_the_report_holds_all_five_marks(self):
        report = ec.compare_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 5
