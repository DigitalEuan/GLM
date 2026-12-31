"""Tests for ``glm_universal.reasoning.rule_induction_demos``.

Created 30 December 2026 (Phase 513: reading one exact binary rule from
several worked demonstrations, applying it to a new pair, and refusing when
no rule or more than one rule fits).

*Last altered 31 December 2026 (Phase 537): more English phrase openings and
question paths to the rule reader are tested in `TestPhrasePaths`: rule
openings with more verbs and nouns (`find`, `guess`, `induce`, `which rule
fits`, `examples`), the colour `tool induce` opening still taking grid
strings while arithmetic examples reach `tool rule demos`, `what is 3, 5 if
2, 3 -> 6 ; 4, 5 -> 20` and `given ... what is ...` question shapes, the
router reaching the rule reader, and `rule_demo_request` taking a raw
demonstration request.

*Last altered 30 December 2026 (Phase 536): near-miss ranking is tested in
`TestNearMiss`: a `law` refusal ranks the declared operations by agreement
count, names a single closest operation in `near_miss`, lists a tied top in
declared order, ranks unary operations on one-input demonstrations, lists
nothing when no operation agrees, and `rank_near_misses` exposes the ranking
directly; `tool rule demos` reports `near_miss`, `near_miss_agrees`,
`near_miss_disagrees` and `near_misses`.*

*Last altered 30 December 2026 (Phase 535): the unary operation family is
tested in `TestUnaryFamily`: eight one-input operations (double, halve,
square, cube, negate, reciprocal, add one, subtract one) are applied exactly,
read from one-input demonstrations (`2 -> 4 ; 3 -> 9`), checked, contradicted,
refused for ambiguity or no fit, closed by the ask loop, and tested as named
hypotheses; `tool rule demos 2 -> 4 ; 3 -> 9 ? 5` and `hypothesis <unary
rule> : a -> answer ; ...` reach them.*

*Last altered 30 December 2026 (Phase 534): the named rule hypothesis test
is tested in `TestHypothesis`: a declared operation, a compound rule or an
affine rule `affine(p, q)` is tested against the demonstrations and answers
whether it holds, with the first demonstration it fails (`failure`), the
counts `checked`, `held` and `failed`, an undefined rule, rational
parameters, case and space, and `data` refusals; `tool rule demos hypothesis
<rule> : <demonstrations>` reports the answer, the counts and the failure
line.*

*Last altered 30 December 2026 (Phase 533): direct contradiction detection is
tested in `TestContradiction`: two complete demonstrations with the same input
pair and different stated answers give a `contradiction` refusal before any
rule is tried, naming the input, every answer and the demonstration lines in
`contradiction` and `contradictions`; repeated inputs with the same answer
are not contradictions, contradictions win over conflict diagnosis, and
`fit_affine`, the ask loop and `tool rule demos` report them.*

*Last altered 30 December 2026 (Phase 532): the rational-parameter affine rule
family `p * a + q * b` (`fit_affine`, rule name `affine(p, q)`) is tested:
two demonstrations with non-proportional inputs fix exact rational `p` and `q`,
a single operation or compound still takes priority, an affine rule is
applied, described, checked, solved for either operand and separated, and an
inconsistent or underdetermined affine system stays a `law` refusal; `tool
rule demos` reads, solves, checks and refuses an affine rule and reports `p`
and `q`.*

*Last altered 30 December 2026 (Phase 517): `tool rule demos` and its five
English phrase openings are tested in `TestToolSurface`.*

*Last altered 30 December 2026 (Phase 518): the ambiguity refusal's `ask_for`
probe -- a demonstration input that separates the tied rules -- is tested, and
feeding that demonstration settles the tie; `tool rule demos` reports the probe.*

*Last altered 30 December 2026 (Phase 519): a worked answer given as a hole is
filled from the unique rule (`filled`), ambiguity with a holed answer still asks
for a separating demonstration, a hole in an input stays a `data` refusal, and
`tool rule demos` reports the filled line.*

*Last altered 30 December 2026 (Phase 520): a new pair that names one missing
input operand and states an answer (`?, 5 -> 15` or `3, ? -> 15`) is solved for
the exact rational operand under the unique rule (`solve_for`, `missing`,
`relation`); a pair with no unique rational operand is a `data` refusal;
`tool rule demos` reports `missing` and `relation`.*

*Last altered 30 December 2026 (Phase 521): when no declared operation fits
every demonstration, a single demonstration whose removal leaves a unique
rule is named in `outlier` with that rule, while several possible conflicts
are listed in `outlier_candidates` and none is named; `tool rule demos`
reports `outlier`, `outlier_rule` and `outlier_candidates`.*

*Last altered 30 December 2026 (Phase 522): a demonstration with one missing
input operand and a rational answer is set aside while the unique rule is read
from the complete demonstrations, then filled from that rule (`filled`, with
`missing` and `solved`); an unfillable input hole stays a `data` refusal;
`tool rule demos` reports the filled input operand in `filled_missing`.*

*Last altered 30 December 2026 (Phase 523): a `law` refusal that names one
conflicting demonstration and the rule of the rest also fills the pending
holed demonstrations (missing answers and missing inputs) under that remaining
rule in `filled`; the refusal stays `law` and answers nothing, several or no
conflicts fill nothing, and a pending hole unfillable under that rule is a
`data` refusal that keeps the conflict; `tool rule demos` reports them.*

*Last altered 30 December 2026 (Phase 524): a new pair with two rational
operands and a stated answer is checked against the unique rule (`holds`,
`stated`, exact `answer`/`value`); `check_answer` is the public entry point
for one proposed worked demonstration; `tool rule demos` reports `holds` and
`stated`.*

*Last altered 30 December 2026 (Phase 525): several proposed worked answers
separated by `;` are checked against the same unique rule (`checks`, `checked`,
`held`, `failed`, top-level `holds`); a malformed, incomplete or dividing
proposal refuses; `tool rule demos` splits a request containing semicolons
from the demonstrations and reports the check list.*

*Last altered 30 December 2026 (Phase 526): a proposed answer that does not
hold names in `other_rules` every other declared operation that gives the
stated answer on those inputs, with its exact `relation`, or an empty list and
the words that none does; a held answer reports no other operation; each
failed record in a multi-answer check carries its own `other_rules`; `tool
rule demos` reports `other_rules` and `other_relations`.*

*Last altered 30 December 2026 (Phase 527): when a false answer fits another
declared operation, the reader asks in `separating` for a demonstration input
that separates the unique rule from that operation, with the exact answer
each rule gives on it; a held answer or no fitting alternative asks nothing;
each failed record in a multi-answer check carries its own `separating`; `tool
rule demos` reports `separating`.*

*Last altered 30 December 2026 (Phase 528): an eighth declared operation,
`harmonic mean` (`2 * a * b / (a + b)`, undefined when `a + b` is zero), is
read, applied, solved for either missing operand, checked, named in
`other_rules` with its exact relation, and given a separating demonstration
like the other declared operations; `tool rule demos` lists eight operations.

*Last altered 30 December 2026 (Phase 531): compound rules of two declared
operations (`COMPOUNDS`, 64 ordered pairs such as `multiply then add`) join the
reader when no single operation fits every demonstration; they are applied,
described, checked, named in ambiguity ties and trees and close the ask loop
like single operations, and solve for the first operand by composing two
inverse steps while refusing the second operand.

*Last altered 30 December 2026 (Phase 530): `decision_tree` builds the
minimal decision tree of separating demonstrations for any tie (shortest
worst-case depth, then fewest total questions), every ambiguous read carries
`tree`, `tree_depth` and `tree_questions`, and `tool rule demos` reports the
tree lines for a tie.

*Last altered 30 December 2026 (Phase 529): `ask_until_unique` closes the ask
loop -- on an ambiguous read it calls the caller's oracle for the answer on the
asked separating input, feeds that worked demonstration back in and reads again
until the rule is unique, the oracle declines, another refusal arises or the
budget runs out; the result carries `asked`, `rounds`, `budget`, `stopped`,
`budget_exhausted` and `fed`; `tool rule demos ... ! answers` closes the loop
with supplied answers as the budget.
"""

from fractions import Fraction

import pytest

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


    def test_harmonic_mean_is_read_from_demonstrations(self):
        got = rid.work_out(["1, 2 -> 4/3", "2, 3 -> 12/5"], "3, 5")
        assert got["ok"] and got["rule"] == "harmonic mean"
        assert got["says"] == "2ab / (a + b)"
        assert got["answer"] == "15/4"
        assert got["described"] == "2 * 3 * 5 / (3 + 5)"
        assert got["text"] == "2 * 3 * 5 / (3 + 5) = 15/4"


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
        got = rid.induce_rule(["1, 1 -> 100"])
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

    def test_an_ambiguous_read_asks_for_a_separating_demonstration(self):
        got = rid.work_out(["2, 2 -> 4"], "3, 3")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        ask = got["ask_for"]
        assert ask["input"] == "1, 1"
        assert ask["answers"] == {"add": "2", "multiply": "1"}
        assert "ask for a demonstration with input 1, 1" in got["text"]
        assert got["tied"] == ["add", "multiply"]

    def test_feeding_the_asked_demonstration_settles_the_tie(self):
        asked = rid.work_out(["2, 2 -> 4"], "3, 3")
        probe = asked["ask_for"]
        for name, value in probe["answers"].items():
            settled = rid.work_out(
                ["2, 2 -> 4", f"{probe['input']} -> {value}"], "3, 3")
            assert settled["ok"]
            assert settled["rule"] == name
            assert settled["ask_for"] == {}

    def test_a_clean_refusal_and_an_answer_carry_no_probe(self):
        assert rid.work_out(["2, 3 -> 100"], "1, 2")["ask_for"] == {}
        assert rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "3, 5")["ask_for"] == {}
        assert rid.work_out([], "1, 2")["ask_for"] == {}

    def test_a_missing_worked_answer_is_filled_from_the_unique_rule(self):
        got = rid.work_out(["2, 3 -> ?", "4, 5 -> 20"], "3, 5")
        assert got["ok"]
        assert got["rule"] == "multiply"
        assert got["answer"] == "15"
        assert got["filled"] == [{"demonstration": "2, 3 -> ?",
                                  "line": "2, 3 -> 6",
                                  "described": "2 * 3",
                                  "answer": "6",
                                  "rule": "multiply"}]
        assert "filled 2, 3 -> ? as 2, 3 -> 6 (2 * 3 = 6)" in got["text"]

    def test_a_missing_answer_may_be_written_as_hole_or_empty(self):
        for marker in ("hole", "", "x", "?"):
            got = rid.work_out([f"2, 3 -> {marker}", "4, 5 -> 20"], "3, 5")
            assert got["ok"] and got["filled"][0]["answer"] == "6"

    def test_ambiguity_with_a_holed_answer_still_asks_for_a_demonstration(self):
        got = rid.work_out(["2, 2 -> 4", "1, 1 -> ?"], "3, 3")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["ask_for"]["input"] == "1, 1"
        assert "filled" not in got

    def test_a_missing_answer_that_divides_by_zero_is_a_data_refusal(self):
        got = rid.work_out(["1, 2 -> 1/2", "2, 4 -> 1/2", "1, 0 -> ?"], "3, 9")
        assert got["rule"] == "divide"
        assert not got["ok"] and got["precondition"] == "data"
        assert "divides by zero" in got["text"]

    def test_no_complete_demonstration_is_a_data_refusal(self):
        got = rid.work_out(["2, 3 -> ?"], "1, 2")
        assert not got["ok"] and got["precondition"] == "data"
        assert "no complete demonstration" in got["text"]

    def test_apply_rule_refuses_a_zero_divisor(self):
        assert rid.apply_rule("divide", Fraction(1), Fraction(0)) is None
        assert rid.apply_rule("add", Fraction(1), Fraction(2)) == Fraction(3)
        assert rid.apply_rule("average", Fraction(1), Fraction(2)) == Fraction(3, 2)

    def test_harmonic_mean_is_exact_and_undefined_on_a_zero_sum(self):
        assert rid.apply_rule("harmonic mean", Fraction(1),
                              Fraction(2)) == Fraction(4, 3)
        assert rid.apply_rule("harmonic mean", Fraction(3),
                              Fraction(5)) == Fraction(15, 4)
        assert rid.apply_rule("harmonic mean", Fraction(1),
                              Fraction(-1)) is None
        assert rid.apply_rule("harmonic mean", Fraction(0),
                              Fraction(0)) is None

    def test_the_declared_operations_are_named_in_one_place(self):
        assert len(rid.OPERATIONS) == 8
        assert [n for n, _s, _t in rid.OPERATIONS] == [
            "add", "subtract", "reverse subtract", "multiply", "divide",
            "reverse divide", "average", "harmonic mean"]
        assert rid.__all__ == ["OPERATIONS", "COMPOUNDS", "AFFINE_FAMILY",
                               "fit_affine", "UNARY_OPERATIONS",
                               "parse_demonstration", "parse_inputs",
                               "parse_unary_demonstration",
                               "parse_unary_input", "fits", "apply_rule",
                               "solve_for", "check_answer",
                               "test_hypothesis", "induce_rule",
                               "work_out", "fits_unary", "apply_unary",
                               "induce_unary", "work_out_unary",
                               "ask_until_unique", "decision_tree",
                               "rank_near_misses"]


class TestMissingOperand:
    def test_solve_missing_first_operand_for_multiply(self):
        got = rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "?, 5 -> 15")
        assert got["ok"]
        assert got["rule"] == "multiply"
        assert got["answer"] == "3"
        assert got["value"] == "3"
        assert got["missing"] == "a"
        assert got["described"] == "3 * 5"
        assert got["relation"] == "3 * 5 = 15"
        assert got["text"] == "the missing first operand a is 3: 3 * 5 = 15"

    def test_solve_missing_second_operand_for_add(self):
        got = rid.work_out(["1, 2 -> 3", "5, 4 -> 9"], "7, ? -> 15")
        assert got["ok"] and got["rule"] == "add"
        assert got["answer"] == "8" and got["missing"] == "b"
        assert got["relation"] == "7 + 8 = 15"
        assert got["text"] == "the missing second operand b is 8: 7 + 8 = 15"

    def test_solve_a_fractional_operand(self):
        got = rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "?, 4 -> 3/2")
        assert got["ok"] and got["answer"] == "3/8"
        assert got["relation"] == "3/8 * 4 = 3/2"

    def test_solve_every_declared_operation_on_both_sides(self):
        for name, _says, _text in rid.OPERATIONS:
            target = rid.apply_rule(name, Fraction(3), Fraction(5))
            assert target is not None
            a = rid.solve_for(name, None, Fraction(5), target)
            b = rid.solve_for(name, Fraction(3), None, target)
            assert a == Fraction(3), name
            assert b == Fraction(5), name

    def test_solve_accepts_hole_words_and_a_filled_demonstration(self):
        for marker in ("hole", "x", "?"):
            got = rid.work_out([f"2, 3 -> {marker}", "4, 5 -> 20"],
                               f"{marker}, 5 -> 15")
            assert got["ok"] and got["answer"] == "3"
            assert got["filled"][0]["line"] == "2, 3 -> 6"
            assert f"filled 2, 3 -> {marker} as 2, 3 -> 6" in got["text"]

    def test_solve_has_no_rational_operand_when_a_zero_blocks_it(self):
        cases = [
            (["2, 3 -> 6", "4, 5 -> 20"], "?, 0 -> 5"),
            (["2, 3 -> 6", "4, 5 -> 20"], "?, 0 -> 0"),
            (["2, 4 -> 1/2", "6, 12 -> 1/2"], "?, 0 -> 2"),
            (["2, 4 -> 1/2", "6, 12 -> 1/2"], "6, ? -> 0"),
            (["2, 4 -> 1/2", "6, 12 -> 1/2"], "0, ? -> 0"),
            (["4, 2 -> 1/2", "6, 3 -> 1/2"], "?, 0 -> 1"),
            (["4, 2 -> 1/2", "6, 3 -> 1/2"], "?, 0 -> 0"),
            (["4, 2 -> 1/2", "6, 3 -> 1/2"], "0, ? -> 1"),
        ]
        for demos, new_pair in cases:
            got = rid.work_out(demos, new_pair)
            assert not got["ok"], new_pair
            assert got["precondition"] == "data", new_pair
            assert "no unique rational operand" in got["text"], new_pair
            assert got["ask_for"] == {}, new_pair

    def test_solve_reverse_divide_allows_a_zero_numerator(self):
        got = rid.work_out(["4, 2 -> 1/2", "6, 3 -> 1/2"], "4, ? -> 0")
        assert got["ok"] and got["rule"] == "reverse divide"
        assert got["answer"] == "0" and got["described"] == "0 / 4"

    def test_solve_requires_exactly_one_missing_operand_and_a_rational_answer(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        for new_pair in ("?, ? -> 15", "?, 5 -> abc",
                         "three, 5 -> 15", "?, 5 -> hole", "?, 5"):
            got = rid.work_out(demos, new_pair)
            assert not got["ok"], new_pair
            assert got["precondition"] == "data", new_pair
            assert got["rule"] == "multiply", new_pair

    def test_solve_for_refuses_both_or_neither_missing_and_unknown_rule(self):
        assert rid.solve_for("add", None, None, Fraction(3)) is None
        assert rid.solve_for("add", Fraction(1), Fraction(2),
                             Fraction(3)) is None
        with pytest.raises(ValueError):
            rid.solve_for("unknown", None, Fraction(2), Fraction(3))


    def test_solve_harmonic_mean_on_both_sides(self):
        demos = ["1, 2 -> 4/3", "2, 3 -> 12/5"]
        first = rid.work_out(demos, "?, 3 -> 12/5")
        assert first["ok"] and first["rule"] == "harmonic mean"
        assert first["answer"] == "2" and first["missing"] == "a"
        assert first["relation"] == "2 * 2 * 3 / (2 + 3) = 12/5"
        second = rid.work_out(demos, "3, ? -> 15/4")
        assert second["ok"] and second["rule"] == "harmonic mean"
        assert second["answer"] == "5" and second["missing"] == "b"
        assert second["relation"] == "2 * 3 * 5 / (3 + 5) = 15/4"

    def test_solve_harmonic_mean_has_no_unique_operand_at_double_the_known(self):
        demos = ["1, 2 -> 4/3", "2, 3 -> 12/5"]
        for new_pair in ("?, 5 -> 10", "5, ? -> 10", "0, ? -> 0"):
            got = rid.work_out(demos, new_pair)
            assert not got["ok"], new_pair
            assert got["precondition"] == "data", new_pair
            assert got["rule"] == "harmonic mean", new_pair
            assert "no unique rational operand" in got["text"], new_pair


class TestConflictDiagnosis:
    def test_one_conflicting_demonstration_is_named_with_the_rule_of_the_rest(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5"]
        got = rid.induce_rule(demos)
        assert not got["ok"] and got["precondition"] == "law"
        assert got["rule"] == "" and got["answer"] == ""
        assert got["outlier"] == {"demonstration": "2, 2 -> 5",
                                  "rule": "multiply", "says": "a * b"}
        assert got["outlier_candidates"] == [got["outlier"]]
        assert "no declared operation" in got["text"]
        assert "removing the demonstration '2, 2 -> 5' leaves multiply" in got["text"]
        assert got["ask_for"] == {}
        worked = rid.work_out(demos, "3, 5")
        assert not worked["ok"] and worked["precondition"] == "law"
        assert worked["outlier"]["demonstration"] == "2, 2 -> 5"
        assert worked["answer"] == ""

    def test_two_possible_conflicts_are_not_narrowed_to_one(self):
        demos = ["2, 3 -> 5", "2, 2 -> 4", "1, 1 -> 1"]
        got = rid.induce_rule(demos)
        assert not got["ok"] and got["precondition"] == "law"
        assert got["outlier"] == {}
        assert got["outlier_candidates"] == [
            {"demonstration": "2, 3 -> 5", "rule": "multiply",
             "says": "a * b"},
            {"demonstration": "1, 1 -> 1", "rule": "add",
             "says": "a + b"}]
        assert "more than one demonstration could be the conflict" in got["text"]
        assert "so none is named" in got["text"]

    def test_no_candidate_is_named_when_no_removal_leaves_a_unique_rule(self):
        for demos in (["1, 1 -> 100"], ["2, 3 -> 100", "4, 6 -> 200"]):
            got = rid.induce_rule(demos)
            assert not got["ok"] and got["precondition"] == "law"
            assert got["outlier"] == {}
            assert got["outlier_candidates"] == []
            assert "removing the demonstration" not in got["text"]
            assert "more than one demonstration" not in got["text"]

    def test_conflict_diagnosis_fills_holed_answers_under_the_remaining_rule(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5", "3, 3 -> ?"], "1, 2")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["answer"] == ""
        assert got["outlier"]["demonstration"] == "2, 2 -> 5"
        assert got["outlier"]["rule"] == "multiply"
        assert got["filled"] == [{
            "demonstration": "3, 3 -> ?",
            "line": "3, 3 -> 9",
            "described": "3 * 3",
            "answer": "9",
            "rule": "multiply"}]
        assert "under multiply; filled 3, 3 -> ? as 3, 3 -> 9 (3 * 3 = 9)" in got["text"]


class TestConflictWithFill:
    def test_conflict_diagnosis_fills_a_missing_input_under_the_remaining_rule(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5", "?, 5 -> 15"],
            "3, 5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["answer"] == ""
        assert got["outlier"]["demonstration"] == "2, 2 -> 5"
        assert got["filled"] == [{
            "demonstration": "?, 5 -> 15",
            "line": "3, 5 -> 15",
            "described": "3 * 5",
            "answer": "15",
            "rule": "multiply",
            "missing": "a",
            "solved": "3"}]
        assert "under multiply; filled ?, 5 -> 15 as 3, 5 -> 15 (3 * 5 = 15)" in got["text"]

    def test_conflict_diagnosis_fills_both_kinds_in_order(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5", "3, 3 -> ?",
             "?, 5 -> 15"], "3, 5")
        assert not got["ok"] and got["precondition"] == "law"
        assert [item["line"] for item in got["filled"]] == [
            "3, 3 -> 9", "3, 5 -> 15"]
        assert got["filled"][1]["missing"] == "a"
        assert got["filled"][1]["solved"] == "3"
        assert ("filled 3, 3 -> ? as 3, 3 -> 9 (3 * 3 = 9); "
                "?, 5 -> 15 as 3, 5 -> 15 (3 * 5 = 15)") in got["text"]

    def test_multiple_conflicts_fill_nothing(self):
        got = rid.work_out(
            ["2, 3 -> 5", "2, 2 -> 4", "1, 1 -> 1", "?, 5 -> 15"],
            "3, 5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["outlier"] == {}
        assert len(got["outlier_candidates"]) == 2
        assert "filled" not in got

    def test_no_conflict_named_fills_nothing(self):
        got = rid.work_out(["2, 3 -> 100", "?, 5 -> 15"], "3, 5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["outlier"] == {}
        assert got["outlier_candidates"] == []
        assert "filled" not in got

    def test_a_pending_hole_unfillable_under_the_conflict_rule_is_a_data_refusal(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5", "?, 0 -> 5"],
            "3, 5")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["rule"] == "multiply"
        assert got["outlier"]["demonstration"] == "2, 2 -> 5"
        assert len(got["outlier_candidates"]) == 1
        assert "no unique rational operand" in got["text"]
        assert ("the law refusal named '2, 2 -> 5' as the one conflict, "
                "leaving multiply") in got["text"]


class TestMissingInputDemonstration:
    def test_a_missing_input_operand_in_a_demonstration_is_filled(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "?, 5 -> 15"], "3, 5")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["answer"] == "15"
        assert got["filled"] == [{
            "demonstration": "?, 5 -> 15",
            "line": "3, 5 -> 15",
            "described": "3 * 5",
            "answer": "15",
            "rule": "multiply",
            "missing": "a",
            "solved": "3"}]
        assert "filled ?, 5 -> 15 as 3, 5 -> 15 (3 * 5 = 15)" in got["text"]

    def test_a_missing_second_input_operand_in_a_demonstration_is_filled(self):
        got = rid.work_out(
            ["1, 2 -> 3", "5, 4 -> 9", "7, ? -> 15"], "7, 8")
        assert got["ok"] and got["rule"] == "add" and got["answer"] == "15"
        assert got["filled"] == [{
            "demonstration": "7, ? -> 15",
            "line": "7, 8 -> 15",
            "described": "7 + 8",
            "answer": "15",
            "rule": "add",
            "missing": "b",
            "solved": "8"}]
        assert "filled 7, ? -> 15 as 7, 8 -> 15 (7 + 8 = 15)" in got["text"]

    def test_hole_words_are_accepted_for_a_missing_input_demonstration(self):
        for marker in ("hole", "x", "?"):
            first = rid.work_out(
                [f"{marker}, 5 -> 15", "2, 3 -> 6", "4, 5 -> 20"], "3, 5")
            assert first["ok"] and first["filled"][0]["missing"] == "a"
            assert first["filled"][0]["line"] == "3, 5 -> 15"
            second = rid.work_out(
                ["1, 2 -> 3", "5, 4 -> 9", f"7, {marker} -> 15"], "7, 8")
            assert second["ok"] and second["filled"][0]["missing"] == "b"
            assert second["filled"][0]["line"] == "7, 8 -> 15"

    def test_missing_input_fill_needs_a_unique_rational_operand(self):
        cases = [
            (["2, 3 -> 6", "4, 5 -> 20"], "?, 0 -> 5"),
            (["2, 3 -> 6", "4, 5 -> 20"], "?, 0 -> 0"),
            (["2, 4 -> 1/2", "6, 12 -> 1/2"], "?, 0 -> 2"),
            (["2, 4 -> 1/2", "6, 12 -> 1/2"], "7, ? -> 0"),
        ]
        for demos, line in cases:
            got = rid.work_out(demos + [line], "3, 5")
            assert not got["ok"], line
            assert got["precondition"] == "data", line
            assert "no unique rational operand" in got["text"], line
            assert "missing input" in got["text"], line

    def test_unfillable_holes_in_demonstrations_stay_data_refusals(self):
        cases = [
            (["2, 3 -> 6", "?, ? -> 15"], "two missing input operands"),
            (["2, 3 -> 6", "?, 5 -> ?"],
             "hole in a worked answer and in an input"),
            (["?, 5 -> 15"], "no complete demonstration"),
            (["2, 3 -> 6", "?, three -> 15"], "one rational input"),
            (["2, 3 -> 6", "?, 5 -> abc"], "one rational input"),
            (["2, 3 -> 6", "?, 5"],
             "not two rationals and a worked rational answer"),
        ]
        for demos, words in cases:
            got = rid.work_out(demos, "1, 2")
            assert not got["ok"], demos
            assert got["precondition"] == "data", demos
            assert words in got["text"], (demos, got["text"])

    def test_ambiguity_still_refuses_before_filling_a_missing_input(self):
        got = rid.work_out(["2, 2 -> 4", "?, 5 -> 15"], "3, 3")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["ask_for"]["input"] == "1, 1"
        assert "filled" not in got

    def test_missing_answer_and_missing_input_fill_together_in_order(self):
        got = rid.work_out(
            ["2, 3 -> ?", "?, 5 -> 15", "4, 5 -> 20"], "3, 5")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["answer"] == "15"
        assert [item["line"] for item in got["filled"]] == [
            "2, 3 -> 6", "3, 5 -> 15"]
        assert got["filled"][0]["answer"] == "6"
        assert got["filled"][1]["missing"] == "a"
        assert got["filled"][1]["solved"] == "3"
        assert ("filled 2, 3 -> ? as 2, 3 -> 6 (2 * 3 = 6); "
                "?, 5 -> 15 as 3, 5 -> 15 (3 * 5 = 15)") in got["text"]

    def test_missing_input_fill_and_missing_operand_solve_work_together(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "?, 5 -> 15"], "?, 4 -> 12")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["answer"] == "3" and got["missing"] == "a"
        assert got["relation"] == "3 * 4 = 12"
        assert got["filled"][0]["line"] == "3, 5 -> 15"
        assert "filled ?, 5 -> 15 as 3, 5 -> 15" in got["text"]


class TestCheckAnswer:
    def test_a_stated_answer_that_matches_holds(self):
        got = rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "3, 5 -> 15")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is True
        assert got["stated"] == "15"
        assert got["answer"] == "15" and got["value"] == "15"
        assert got["described"] == "3 * 5"
        assert got["relation"] == "3 * 5 = 15"
        assert "3 * 5 = 15 holds under multiply" in got["text"]
        assert "the stated worked answer 15 is correct" in got["text"]
        assert got["filled"] == []

    def test_a_stated_answer_that_disagrees_reports_the_rule_answer(self):
        got = rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "3, 5 -> 14")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is False
        assert got["stated"] == "14"
        assert got["answer"] == "15" and got["value"] == "15"
        assert got["relation"] == "3 * 5 = 15"
        assert "the stated worked answer 14 does not hold" in got["text"]
        assert "the rule gives 15" in got["text"]

    def test_check_works_with_exact_fraction_answers(self):
        demos = ["2, 4 -> 1/2", "6, 12 -> 1/2"]
        good = rid.work_out(demos, "3, 9 -> 1/3")
        assert good["ok"] and good["rule"] == "divide"
        assert good["holds"] is True and good["stated"] == "1/3"
        bad = rid.work_out(demos, "3, 9 -> 3/10")
        assert bad["ok"] and bad["holds"] is False
        assert bad["answer"] == "1/3" and bad["stated"] == "3/10"
        assert bad["relation"] == "3 / 9 = 1/3"

    def test_a_check_that_divides_by_zero_is_a_data_refusal(self):
        got = rid.work_out(["2, 4 -> 1/2", "6, 12 -> 1/2"], "5, 0 -> 0")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["rule"] == "divide"
        assert "divides by zero" in got["text"]

    def test_a_check_reports_filled_demonstrations_in_the_same_call(self):
        got = rid.work_out(["2, 3 -> ?", "4, 5 -> 20"], "3, 5 -> 15")
        assert got["ok"] and got["holds"] is True
        assert got["filled"][0]["line"] == "2, 3 -> 6"
        assert "filled 2, 3 -> ? as 2, 3 -> 6" in got["text"]

    def test_a_check_on_an_ambiguous_rule_refuses_ambiguity(self):
        got = rid.work_out(["2, 2 -> 4"], "3, 3 -> 9")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        assert "holds" not in got

    def test_check_answer_is_a_public_entry_point_for_one_proposal(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.check_answer(demos, "3, 5 -> 14")
        assert got["ok"] and got["holds"] is False
        assert got["answer"] == "15" and got["stated"] == "14"
        good = rid.check_answer(demos, "3, 5 -> 15")
        assert good["ok"] and good["holds"] is True
        incomplete = rid.check_answer(demos, "?, 5 -> 15")
        assert not incomplete["ok"]
        assert incomplete["precondition"] == "data"
        assert "proposed worked answer" in incomplete["text"]

    def test_a_bad_proposed_answer_is_a_data_refusal(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        for new_pair in ("3, 5 -> abc", "3, 5 -> hole", "three, 5 -> 15",
                         "?, ? -> 15"):
            got = rid.work_out(demos, new_pair)
            assert not got["ok"], new_pair
            assert got["precondition"] == "data", new_pair
            assert got["rule"] == "multiply", new_pair

    def test_a_false_answer_names_another_declared_operation(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "3, 5 -> 8")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is False
        assert got["answer"] == "15" and got["stated"] == "8"
        assert got["other_rules"] == [
            {"rule": "add", "says": "a + b", "relation": "3 + 5 = 8"}]
        assert ("another declared operation gives the stated answer: "
                "add gives 3 + 5 = 8") in got["text"]

    def test_a_false_answer_with_no_other_operation_says_none(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "3, 5 -> 14")
        assert got["ok"] and got["holds"] is False
        assert got["other_rules"] == []
        assert ("no other declared operation gives the stated answer for "
                "those inputs") in got["text"]

    def test_a_false_answer_can_fit_more_than_one_other_operation(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "2, 2 -> 1")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is False and got["answer"] == "4"
        assert [item["rule"] for item in got["other_rules"]] == [
            "divide", "reverse divide"]
        assert all(item["relation"] == "2 / 2 = 1"
                   for item in got["other_rules"])
        assert ("other declared operations give the stated answer: "
                "divide gives 2 / 2 = 1; reverse divide gives 2 / 2 = 1") in got["text"]

    def test_a_held_answer_reports_no_other_operations(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "2, 2 -> 4")
        assert got["ok"] and got["holds"] is True
        assert got["other_rules"] == []
        assert "another declared operation" not in got["text"]
        assert "no other declared operation" not in got["text"]

    def test_other_operations_that_divide_by_zero_are_skipped(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "2, 0 -> 2")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is False and got["answer"] == "0"
        assert [item["rule"] for item in got["other_rules"]] == [
            "add", "subtract"]
        assert "divide gives" not in got["text"]

    def test_public_check_answer_reports_other_operations(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.check_answer(demos, "3, 5 -> 8")
        assert got["ok"] and got["holds"] is False
        assert [item["rule"] for item in got["other_rules"]] == ["add"]

    def test_a_false_answer_asks_for_a_separating_demonstration(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "3, 5 -> 8")
        assert got["ok"] and got["holds"] is False
        assert got["separating"] == [
            {"rule": "add", "input": "1, 1",
             "answers": {"multiply": "1", "add": "2"}}]
        assert ("ask for a demonstration with input 1, 1 (multiply gives 1, "
                "add gives 2) to separate multiply from add") in got["text"]

    def test_each_other_operation_gets_its_own_separating_demonstration(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.work_out(demos, "2, 2 -> 1")
        assert got["ok"] and got["holds"] is False
        assert got["separating"] == [
            {"rule": "divide", "input": "1, 2",
             "answers": {"multiply": "2", "divide": "1/2"}},
            {"rule": "reverse divide", "input": "2, 1",
             "answers": {"multiply": "2", "reverse divide": "1/2"}}]
        assert ("ask for a demonstration with input 1, 2 (multiply gives 2, "
                "divide gives 1/2) to separate multiply from divide") \
            in got["text"]
        assert ("ask for a demonstration with input 2, 1 (multiply gives 2, "
                "reverse divide gives 1/2) to separate multiply from "
                "reverse divide") in got["text"]

    def test_no_other_operation_or_a_held_answer_asks_no_separating_probe(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        none = rid.work_out(demos, "3, 5 -> 14")
        assert none["ok"] and none["holds"] is False
        assert none["separating"] == []
        assert "ask for a demonstration" not in none["text"]
        held = rid.work_out(demos, "2, 2 -> 4")
        assert held["ok"] and held["holds"] is True
        assert held["separating"] == []
        assert "ask for a demonstration" not in held["text"]

    def test_public_check_answer_reports_the_separating_demonstration(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        got = rid.check_answer(demos, "3, 5 -> 8")
        assert got["ok"] and got["holds"] is False
        assert got["separating"] == [
            {"rule": "add", "input": "1, 1",
             "answers": {"multiply": "1", "add": "2"}}]


    def test_harmonic_mean_check_names_average_and_asks_for_separating(self):
        demos = ["1, 2 -> 4/3", "2, 3 -> 12/5"]
        got = rid.work_out(demos, "1, 2 -> 3/2")
        assert got["ok"] and got["rule"] == "harmonic mean"
        assert got["holds"] is False
        assert got["answer"] == "4/3" and got["stated"] == "3/2"
        assert got["other_rules"] == [
            {"rule": "average", "says": "(a + b) / 2",
             "relation": "(1 + 2) / 2 = 3/2"}]
        assert got["separating"] == [
            {"rule": "average", "input": "1, 2",
             "answers": {"harmonic mean": "4/3", "average": "3/2"}}]
        assert ("ask for a demonstration with input 1, 2 (harmonic mean "
                "gives 4/3, average gives 3/2) to separate harmonic mean "
                "from average") in got["text"]

    def test_harmonic_mean_check_holds_without_other_operations(self):
        demos = ["1, 2 -> 4/3", "2, 3 -> 12/5"]
        got = rid.work_out(demos, "2, 2 -> 2")
        assert got["ok"] and got["rule"] == "harmonic mean"
        assert got["holds"] is True
        assert got["answer"] == "2" and got["stated"] == "2"
        assert got["other_rules"] == [] and got["separating"] == []


class TestCheckSeveralAnswers:
    def test_several_proposals_against_one_rule(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20"],
            "3, 5 -> 15 ; 3, 6 -> 17 ; 4, 5 -> 20")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["holds"] is False
        assert got["checked"] == 3 and got["held"] == 2 and got["failed"] == 1
        assert got["checks"] == [
            {"proposed": "3, 5 -> 15", "holds": True, "stated": "15",
             "answer": "15", "value": "15", "described": "3 * 5",
             "relation": "3 * 5 = 15", "other_rules": [],
             "separating": []},
            {"proposed": "3, 6 -> 17", "holds": False, "stated": "17",
             "answer": "18", "value": "18", "described": "3 * 6",
             "relation": "3 * 6 = 18", "other_rules": [],
             "separating": []},
            {"proposed": "4, 5 -> 20", "holds": True, "stated": "20",
             "answer": "20", "value": "20", "described": "4 * 5",
             "relation": "4 * 5 = 20", "other_rules": [],
             "separating": []}]
        assert "under multiply, 2 of 3 proposed answers hold" in got["text"]
        assert "3, 5 -> 15 holds (3 * 5 = 15)" in got["text"]
        assert ("3, 6 -> 17 does not hold (3 * 6 = 18, the rule gives 18; "
                "stated 17; no other declared operation gives the stated "
                "answer for those inputs)") in got["text"]

    def test_several_checks_report_other_operations_for_each_failure(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20"],
            "3, 5 -> 8 ; 3, 5 -> 14 ; 3, 5 -> 15")
        assert got["ok"] and got["checked"] == 3
        assert got["held"] == 1 and got["failed"] == 2
        assert got["other_rules"] == []
        assert [item["holds"] for item in got["checks"]] == [
            False, False, True]
        assert [item["other_rules"] for item in got["checks"]] == [
            [{"rule": "add", "says": "a + b", "relation": "3 + 5 = 8"}],
            [], []]
        assert "add gives 3 + 5 = 8" in got["text"]
        assert ("no other declared operation gives the stated answer for "
                "those inputs") in got["text"]

    def test_several_checks_report_a_separating_probe_for_each_failure(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20"],
            "3, 5 -> 8 ; 3, 5 -> 14 ; 3, 5 -> 15")
        assert got["ok"] and got["checked"] == 3
        assert got["separating"] == []
        assert [item["separating"] for item in got["checks"]] == [
            [{"rule": "add", "input": "1, 1",
              "answers": {"multiply": "1", "add": "2"}}],
            [], []]
        assert got["text"].count(
            "ask for a demonstration with input 1, 1") == 1

    def test_all_proposals_hold(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20"], "3, 5 -> 15 ; 4, 5 -> 20")
        assert got["ok"] and got["holds"] is True
        assert got["checked"] == 2 and got["held"] == 2 and got["failed"] == 0
        assert "under multiply, 2 of 2 proposed answers hold" in got["text"]

    def test_several_checks_report_filled_demonstrations_once(self):
        got = rid.work_out(
            ["2, 3 -> ?", "4, 5 -> 20"], "3, 5 -> 15 ; 3, 6 -> 18")
        assert got["ok"] and got["holds"] is True
        assert got["checked"] == 2
        assert got["filled"][0]["line"] == "2, 3 -> 6"
        assert got["text"].count("filled 2, 3 -> ? as 2, 3 -> 6") == 1

    def test_several_checks_refuse_a_dividing_proposal(self):
        got = rid.work_out(
            ["2, 4 -> 1/2", "6, 12 -> 1/2"], "3, 9 -> 1/3 ; 5, 0 -> 0")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["rule"] == "divide"
        assert got["witness"] == "5, 0 -> 0"
        assert "divides by zero" in got["text"]
        assert "checks" not in got

    def test_several_checks_refuse_a_malformed_or_incomplete_proposal(self):
        demos = ["2, 3 -> 6", "4, 5 -> 20"]
        for new_pair in ("3, 5 -> 15 ; ?, 5 -> 20",
                         "3, 5 -> 15 ; 3, 6 -> abc"):
            got = rid.work_out(demos, new_pair)
            assert not got["ok"], new_pair
            assert got["precondition"] == "data", new_pair
            assert got["rule"] == "multiply", new_pair
            assert "proposed worked answer" in got["text"], new_pair

    def test_several_checks_on_an_ambiguous_rule_refuse_ambiguity(self):
        got = rid.work_out(["2, 2 -> 4"], "3, 3 -> 9 ; 4, 4 -> 16")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        assert "checks" not in got

    def test_several_checks_with_exact_fractions(self):
        got = rid.work_out(
            ["2, 4 -> 1/2", "6, 12 -> 1/2"], "3, 9 -> 1/3 ; 6, 12 -> 3/4")
        assert got["ok"] and got["rule"] == "divide"
        assert got["checked"] == 2 and got["held"] == 1 and got["failed"] == 1
        assert got["checks"][0]["holds"] is True
        assert got["checks"][1] == {
            "proposed": "6, 12 -> 3/4", "holds": False, "stated": "3/4",
            "answer": "1/2", "value": "1/2", "described": "6 / 12",
            "relation": "6 / 12 = 1/2", "other_rules": [],
            "separating": []}


class TestAskLoop:
    def test_ask_loop_settles_add_with_the_asked_answer(self):
        seen = []

        def oracle(probe):
            seen.append(probe)
            return probe["answers"]["add"]

        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3", oracle)
        assert got["ok"] and got["rule"] == "add" and got["answer"] == "6"
        assert seen == [{"input": "1, 1",
                         "answers": {"add": "2", "multiply": "1"}}]
        assert got["rounds"] == 1
        assert got["asked"] == [{"input": "1, 1",
                                 "tied": ["add", "multiply"],
                                 "answer": "2",
                                 "demonstration": "1, 1 -> 2"}]
        assert got["fed"] == ["1, 1 -> 2"]
        assert got["budget"] == 8 and got["stopped"] == "unique"
        assert got["budget_exhausted"] is False
        assert "asked 1, 1 -> 2 and read the unique rule add" in got["text"]

    def test_ask_loop_settles_multiply_with_the_other_answer(self):
        got = rid.ask_until_unique(
            ["2, 2 -> 4"], "3, 3",
            lambda probe: probe["answers"]["multiply"])
        assert got["ok"] and got["rule"] == "multiply"
        assert got["answer"] == "9"
        assert got["fed"] == ["1, 1 -> 1"]
        assert got["rounds"] == 1 and got["stopped"] == "unique"
        assert "asked 1, 1 -> 1 and read the unique rule multiply" in got["text"]

    def test_ask_loop_takes_two_rounds_to_reach_average(self):
        replies = iter(["1", "3/2"])
        probes = []

        def oracle(probe):
            probes.append(probe)
            return next(replies)

        got = rid.ask_until_unique(["0, 0 -> 0"], "5, 5", oracle)
        assert got["ok"] and got["rule"] == "average" and got["answer"] == "5"
        assert [probe["input"] for probe in probes] == ["1, 1", "1, 2"]
        assert probes[0]["answers"]["add"] == "2"
        assert probes[1]["answers"] == {"multiply": "2", "average": "3/2"}
        assert got["rounds"] == 2
        assert [item["tied"] for item in got["asked"]] == [
            ["add", "subtract", "reverse subtract", "multiply", "average"],
            ["multiply", "average"]]
        assert got["fed"] == ["1, 1 -> 1", "1, 2 -> 3/2"]
        assert ("asked 1, 1 -> 1; 1, 2 -> 3/2 and read the unique rule "
                "average") in got["text"]

    def test_ask_loop_with_zero_budget_asks_nothing(self):
        def oracle(_probe):
            raise AssertionError("oracle must not be called")

        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3", oracle,
                                   budget=0)
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        assert got["rounds"] == 0 and got["asked"] == [] and got["fed"] == []
        assert got["budget"] == 0 and got["stopped"] == "budget"
        assert got["budget_exhausted"] is True
        assert "budget of 0 runs out with the rule still not unique" in got["text"]

    def test_ask_loop_stops_when_the_budget_runs_out(self):
        got = rid.ask_until_unique(["0, 0 -> 0"], "5, 5",
                                   lambda _probe: "1", budget=1)
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["multiply", "average"]
        assert got["rounds"] == 1 and got["fed"] == ["1, 1 -> 1"]
        assert got["budget"] == 1 and got["stopped"] == "budget"
        assert got["budget_exhausted"] is True
        assert "budget of 1 runs out with the rule still not unique" in got["text"]
        assert "ask for a demonstration with input 1, 2" in got["text"]

    def test_ask_loop_stops_when_the_oracle_declines(self):
        calls = []

        def oracle(probe):
            calls.append(probe["input"])
            return None

        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3", oracle)
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        assert calls == ["1, 1"]
        assert got["rounds"] == 0 and got["stopped"] == "declined"
        assert got["budget_exhausted"] is False
        assert "the oracle gives no answer" in got["text"]

    def test_ask_loop_refuses_a_non_rational_oracle_answer(self):
        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3",
                                   lambda _probe: "abc")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["witness"] == "abc" and got["tied"] == ["add", "multiply"]
        assert got["rounds"] == 0 and got["stopped"] == "refused"
        assert "is not a rational" in got["text"]

    def test_ask_loop_refuses_a_bad_budget_or_oracle(self):
        for budget in (-1, "2", 1.5):
            got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3",
                                       lambda _probe: "2", budget=budget)
            assert not got["ok"] and got["precondition"] == "data", budget
            assert "non-negative whole number" in got["text"], budget
        not_callable = rid.ask_until_unique(["2, 2 -> 4"], "3, 3", "2")
        assert not not_callable["ok"]
        assert not_callable["precondition"] == "data"
        assert "not callable" in not_callable["text"]

    def test_ask_loop_returns_an_already_unique_rule_without_asking(self):
        def oracle(_probe):
            raise AssertionError("oracle must not be called")

        got = rid.ask_until_unique(["2, 3 -> 6", "4, 5 -> 20"], "3, 5",
                                   oracle)
        assert got["ok"] and got["rule"] == "multiply" and got["answer"] == "15"
        assert got["rounds"] == 0 and got["asked"] == [] and got["fed"] == []
        assert got["stopped"] == "unique"
        assert got["budget_exhausted"] is False
        assert got["text"] == "3 * 5 = 15"

    def test_ask_loop_stops_on_a_law_refusal(self):
        got = rid.ask_until_unique(["2, 3 -> 100"], "1, 2",
                                   lambda _probe: "1")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["rounds"] == 0 and got["asked"] == []
        assert got["stopped"] == "refused"

    def test_ask_loop_off_list_answer_ends_in_a_law_refusal(self):
        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3",
                                   lambda _probe: "5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["rule"] == "" and got["answer"] == ""
        assert got["rounds"] == 1 and got["fed"] == ["1, 1 -> 5"]
        assert got["stopped"] == "refused" and got["budget_exhausted"] is False
        assert "asked 1, 1 -> 5" in got["text"]

    def test_ask_loop_settles_harmonic_mean_against_average(self):
        probes = []

        def oracle(probe):
            probes.append(probe)
            return probe["answers"]["harmonic mean"]

        got = rid.ask_until_unique(["2, 2 -> 2"], "3, 5", oracle)
        assert got["ok"] and got["rule"] == "harmonic mean"
        assert got["answer"] == "15/4"
        assert probes == [{"input": "1, 2",
                           "answers": {"average": "3/2",
                                       "harmonic mean": "4/3"}}]
        assert got["fed"] == ["1, 2 -> 4/3"]
        assert got["rounds"] == 1 and got["stopped"] == "unique"

    def test_ask_loop_checks_a_new_pair_after_settling(self):
        got = rid.ask_until_unique(["2, 2 -> 4"], "3, 3 -> 6",
                                   lambda _probe: "2")
        assert got["ok"] and got["rule"] == "add"
        assert got["holds"] is True and got["stated"] == "6"
        assert got["answer"] == "6" and got["rounds"] == 1
        assert "asked 1, 1 -> 2 and read the unique rule add" in got["text"]

    def test_ask_loop_renders_a_fractional_oracle_answer(self):
        got = rid.ask_until_unique(
            ["0, 0 -> 0"], "5, 5",
            lambda probe: Fraction(3, 2) if probe["input"] == "1, 2" else 1)
        assert got["ok"] and got["rule"] == "average" and got["answer"] == "5"
        assert got["asked"][1]["answer"] == "3/2"
        assert got["fed"] == ["1, 1 -> 1", "1, 2 -> 3/2"]


class TestDecisionTree:
    def test_a_single_tied_rule_needs_no_question(self):
        got = rid.decision_tree(["add"])
        assert got["ok"] and got["depth"] == 0 and got["questions"] == 0
        assert got["leaves"] == 1
        assert got["tree"] == {"rule": "add", "rules": ["add"]}
        assert "already unique" in got["text"]

    def test_two_rules_are_separated_by_one_question(self):
        got = rid.decision_tree(["add", "multiply"])
        assert got["ok"] and got["depth"] == 1 and got["questions"] == 1
        assert got["leaves"] == 2
        tree = got["tree"]
        assert tree["input"] == "1, 1"
        assert tree["answers"] == {"add": "2", "multiply": "1"}
        assert tree["rules"] == ["add", "multiply"]
        assert tree["branches"] == {"2": {"rule": "add", "rules": ["add"]},
                                    "1": {"rule": "multiply",
                                          "rules": ["multiply"]}}
        assert "settles the tie in at most 1 demonstration (1 in all)" in got["text"]

    def test_the_tree_root_is_optimal_for_the_zero_tie(self):
        got = rid.decision_tree(["add", "subtract", "reverse subtract",
                                 "multiply", "average"])
        assert got["ok"] and got["depth"] == 1 and got["questions"] == 1
        assert got["leaves"] == 5
        tree = got["tree"]
        assert tree["input"] == "1, 2"
        assert tree["answers"] == {"add": "3", "subtract": "-1",
                                   "reverse subtract": "1", "multiply": "2",
                                   "average": "3/2"}
        assert sorted(tree["branches"]) == ["-1", "1", "2", "3", "3/2"]
        settled = rid.work_out(["0, 0 -> 0", "1, 2 -> 3/2"], "5, 5")
        assert settled["ok"] and settled["rule"] == "average"

    def test_harmonic_mean_tie_has_a_one_question_tree(self):
        got = rid.decision_tree(["average", "harmonic mean"])
        assert got["ok"] and got["depth"] == 1 and got["questions"] == 1
        assert got["tree"]["input"] == "1, 2"
        assert got["tree"]["answers"] == {"average": "3/2",
                                          "harmonic mean": "4/3"}

    def test_every_pair_of_declared_operations_separates_in_one_question(self):
        names = [name for name, _s, _t in rid.OPERATIONS]
        for i in range(len(names)):
            for j in range(i + 1, len(names)):
                got = rid.decision_tree([names[i], names[j]])
                assert got["ok"], (names[i], names[j])
                assert got["depth"] == 1, (names[i], names[j])
                assert got["questions"] == 1, (names[i], names[j])
                answers = got["tree"]["answers"]
                assert answers[names[i]] != answers[names[j]], (names[i],
                                                                names[j])

    def test_all_eight_operations_separate_in_one_question(self):
        got = rid.decision_tree([name for name, _s, _t in rid.OPERATIONS])
        assert got["ok"] and got["depth"] == 1 and got["questions"] == 1
        assert got["leaves"] == 8 and len(got["tree"]["answers"]) == 8
        assert len(set(got["tree"]["answers"].values())) == 8
        assert got["tree"]["input"] == "2, 3"

    def test_a_small_probe_limit_needs_a_deeper_minimal_tree(self):
        got = rid.decision_tree([name for name, _s, _t in rid.OPERATIONS],
                                limit=2)
        assert got["ok"] and got["depth"] == 2 and got["questions"] == 2
        tree = got["tree"]
        assert tree["input"] == "1, 2"
        branch = tree["branches"]["2"]
        assert branch["input"] == "2, 1"
        assert branch["rules"] == ["multiply", "reverse divide"]
        assert branch["answers"] == {"multiply": "2",
                                     "reverse divide": "1/2"}
        assert ("settles the tie in at most 2 demonstrations (2 in all)"
                in got["text"])

    def test_an_ambiguous_read_carries_its_minimal_tree(self):
        got = rid.work_out(["0, 0 -> 0"], "5, 5")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["ask_for"]["input"] == "1, 1"
        assert got["tree_depth"] == 1 and got["tree_questions"] == 1
        assert got["tree"]["input"] == "1, 2"
        assert got["tree"]["rules"] == ["add", "subtract",
                                         "reverse subtract", "multiply",
                                         "average"]
        assert ("a minimal decision tree settles the tie in at most 1 "
                "demonstration (1 in all)") in got["text"]
        harmonic = rid.work_out(["2, 2 -> 2"], "3, 5")
        assert harmonic["precondition"] == "ambiguity"
        assert harmonic["tree"]["input"] == "1, 2"
        assert harmonic["tree_depth"] == 1

    def test_a_clean_result_carries_no_tree(self):
        assert "tree" not in rid.work_out(["2, 3 -> 6", "4, 5 -> 20"],
                                           "3, 5")
        assert "tree" not in rid.work_out([], "1, 2")
        assert "tree" not in rid.work_out(["2, 3 -> 100"], "1, 2")
        assert "tree" not in rid.work_out(["2, 3 -> 6"], "1, 2")

    def test_decision_tree_refuses_bad_input_or_an_impossible_limit(self):
        for bad in ([], ["add", "add"], ["unknown"]):
            got = rid.decision_tree(bad)
            assert not got["ok"] and got["precondition"] == "data", bad
        for limit in (0, -1, "2", True):
            got = rid.decision_tree(["add", "multiply"], limit=limit)
            assert not got["ok"] and got["precondition"] == "data", limit
            assert "positive whole number" in got["text"], limit
        stuck = rid.decision_tree(["multiply", "divide"], limit=1)
        assert not stuck["ok"] and stuck["precondition"] == "data"
        assert "separates" in stuck["text"]
        single = rid.decision_tree(["add"], limit=1)
        assert single["ok"] and single["depth"] == 0


class TestCompoundRules:
    def test_compound_rules_are_declared_in_one_place(self):
        assert len(rid.COMPOUNDS) == 64
        assert len(set(rid.COMPOUND_NAMES)) == 64
        assert rid.COMPOUNDS[0] == ("add then add", "add", "add")
        assert ("multiply then add", "multiply", "add") in rid.COMPOUNDS
        assert rid.COMPOUNDS[-1][0] == "harmonic mean then harmonic mean"

    def test_multiply_then_add_is_read_and_applied(self):
        demos = ["2, 3 -> 9", "4, 5 -> 25"]
        got = rid.work_out(demos, "6, 7")
        assert got["ok"] and got["rule"] == "multiply then add"
        assert got["says"] == "(a * b) + b"
        assert got["answer"] == "49" and got["value"] == "49"
        assert got["described"] == "(6 * 7) + 7"
        assert got["text"] == "(6 * 7) + 7 = 49"

    def test_add_then_multiply_is_read_and_applied(self):
        got = rid.work_out(["2, 3 -> 15", "4, 5 -> 45"], "6, 7")
        assert got["ok"] and got["rule"] == "add then multiply"
        assert got["says"] == "(a + b) * b"
        assert got["answer"] == "91"
        assert got["described"] == "(6 + 7) * 7"

    def test_apply_rule_compound_is_exact_and_undefined_on_a_zero_divisor(self):
        assert rid.apply_rule("multiply then add", Fraction(2),
                              Fraction(3)) == Fraction(9)
        assert rid.apply_rule("add then multiply", Fraction(2),
                              Fraction(3)) == Fraction(15)
        assert rid.apply_rule("add then harmonic mean", Fraction(2),
                              Fraction(2)) == Fraction(8, 3)
        assert rid.apply_rule("subtract then add", Fraction(5),
                              Fraction(2)) == Fraction(5)
        assert rid.apply_rule("divide then add", Fraction(2),
                              Fraction(0)) is None
        assert rid.apply_rule("add then divide", Fraction(2),
                              Fraction(0)) is None
        with pytest.raises(ValueError):
            rid.apply_rule("unknown then add", Fraction(1), Fraction(2))

    def test_a_single_operation_still_wins_when_it_fits(self):
        got = rid.work_out(["2, 2 -> 4"], "3, 3")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add", "multiply"]
        unique = rid.work_out(["2, 3 -> 6", "4, 5 -> 20"], "3, 5")
        assert unique["ok"] and unique["rule"] == "multiply"

    def test_compound_rule_solves_the_first_operand(self):
        demos = ["2, 3 -> 9", "4, 5 -> 25"]
        got = rid.work_out(demos, "?, 3 -> 9")
        assert got["ok"] and got["rule"] == "multiply then add"
        assert got["answer"] == "2" and got["missing"] == "a"
        assert got["described"] == "(2 * 3) + 3"
        assert got["relation"] == "(2 * 3) + 3 = 9"
        filled = rid.work_out(demos + ["?, 3 -> 9"], "6, 7")
        assert filled["ok"] and filled["rule"] == "multiply then add"
        assert filled["filled"] == [{
            "demonstration": "?, 3 -> 9",
            "line": "2, 3 -> 9",
            "described": "(2 * 3) + 3",
            "answer": "9",
            "rule": "multiply then add",
            "missing": "a",
            "solved": "2"}]
        assert rid.solve_for("multiply then add", None, Fraction(3),
                             Fraction(9)) == Fraction(2)

    def test_compound_rule_refuses_the_second_operand(self):
        demos = ["2, 3 -> 9", "4, 5 -> 25"]
        got = rid.work_out(demos, "2, ? -> 9")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["rule"] == "multiply then add"
        assert "does not solve for the second operand" in got["text"]
        assert rid.solve_for("multiply then add", Fraction(2), None,
                             Fraction(9)) is None
        filled = rid.work_out(demos + ["2, ? -> 9"], "6, 7")
        assert not filled["ok"] and filled["precondition"] == "data"
        assert filled["rule"] == "multiply then add"
        assert "does not fill a missing second input operand" in filled["text"]

    def test_compound_check_holds_and_a_false_answer_names_another_rule(self):
        demos = ["2, 3 -> 9", "4, 5 -> 25"]
        held = rid.work_out(demos, "6, 7 -> 49")
        assert held["ok"] and held["holds"] is True
        assert held["stated"] == "49" and held["answer"] == "49"
        assert held["relation"] == "(6 * 7) + 7 = 49"
        false = rid.work_out(demos, "6, 7 -> 13")
        assert false["ok"] and false["holds"] is False
        assert false["answer"] == "49" and false["stated"] == "13"
        assert false["other_rules"] == [
            {"rule": "add", "says": "a + b", "relation": "6 + 7 = 13"}]
        assert false["separating"] == [
            {"rule": "add", "input": "1, 2",
             "answers": {"multiply then add": "4", "add": "3"}}]
        assert "separate multiply then add from add" in false["text"]

    def test_compound_ambiguity_is_named_with_its_tree(self):
        demos = ["2, 3 -> 3/5", "4, 5 -> 5/9"]
        got = rid.work_out(demos, "1, 2")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == ["add then reverse divide",
                               "harmonic mean then reverse subtract"]
        assert got["ask_for"] == {
            "input": "1, 1",
            "answers": {"add then reverse divide": "1/2",
                        "harmonic mean then reverse subtract": "0"}}
        assert got["tree_depth"] == 1 and got["tree_questions"] == 1
        assert got["tree"]["input"] == "1, 1"
        assert "more than one declared rule fits every demonstration" in got["text"]
        assert "minimal decision tree settles the tie in at most 1" in got["text"]

    def test_compound_ambiguity_closes_the_ask_loop(self):
        demos = ["2, 3 -> 3/5", "4, 5 -> 5/9"]
        got = rid.ask_until_unique(
            demos, "1, 2",
            lambda probe: probe["answers"]["harmonic mean then reverse subtract"])
        assert got["ok"] and got["rule"] == "harmonic mean then reverse subtract"
        assert got["answer"] == "2/3"
        assert got["described"] == "2 - (2 * 1 * 2 / (1 + 2))"
        assert got["rounds"] == 1 and got["fed"] == ["1, 1 -> 0"]
        assert "asked 1, 1 -> 0 and read the unique rule" in got["text"]

    def test_equivalent_compounds_cannot_be_separated(self):
        got = rid.work_out(["2, 3 -> 2", "4, 5 -> 4"], "6, 7")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["tied"] == [
            "add then subtract", "subtract then add",
            "reverse subtract then reverse subtract", "multiply then divide",
            "divide then multiply", "reverse divide then reverse divide"]
        assert got["ask_for"] == {}
        assert "tree" not in got
        assert "ask for a demonstration" not in got["text"]
        tree = rid.decision_tree(got["tied"])
        assert not tree["ok"] and tree["precondition"] == "data"
        assert "separates" in tree["text"]

    def test_public_fits_and_check_answer_accept_a_compound(self):
        parsed = [rid.parse_demonstration(line)
                  for line in ("2, 3 -> 9", "4, 5 -> 25")]
        assert rid.fits("multiply then add", parsed)
        assert not rid.fits("add", parsed)
        assert rid.check_answer(["2, 3 -> 9", "4, 5 -> 25"],
                                "6, 7 -> 49")["holds"] is True
        false = rid.check_answer(["2, 3 -> 9", "4, 5 -> 25"], "6, 7 -> 13")
        assert false["holds"] is False
        assert [item["rule"] for item in false["other_rules"]] == ["add"]


class TestAffineFamily:
    def test_affine_family_is_declared_and_read_from_two_demonstrations(self):
        assert rid.AFFINE_FAMILY == "p * a + q * b"
        got = rid.work_out(["2, 3 -> 7", "4, 5 -> 13"], "6, 7")
        assert got["ok"] and got["rule"] == "affine(2, 1)"
        assert got["says"] == "2 * a + 1 * b"
        assert got["p"] == "2" and got["q"] == "1"
        assert got["answer"] == "19" and got["value"] == "19"
        assert got["described"] == "2 * 6 + 1 * 7"
        assert got["text"] == "2 * 6 + 1 * 7 = 19"
        fit = rid.fit_affine(["2, 3 -> 7", "4, 5 -> 13"])
        assert fit["ok"] and fit["p"] == "2" and fit["q"] == "1"
        assert fit["rule"] == "affine(2, 1)"
        assert fit["says"] == "2 * a + 1 * b"
        assert fit["text"] == ("the affine rule is affine(2, 1): "
                               "2 * a + 1 * b")

    def test_affine_with_a_negative_and_a_rational_parameter(self):
        negative = rid.work_out(["2, 3 -> 3", "4, 5 -> 7"], "5, 2")
        assert negative["ok"] and negative["rule"] == "affine(3, -1)"
        assert negative["says"] == "3 * a - 1 * b"
        assert negative["answer"] == "13"
        assert negative["described"] == "3 * 5 - 1 * 2"
        rational = rid.work_out(["6, 3 -> 4", "4, 6 -> 4"], "2, 6")
        assert rational["ok"] and rational["rule"] == "affine(1/2, 1/3)"
        assert rational["says"] == "1/2 * a + 1/3 * b"
        assert rational["answer"] == "3"
        assert rational["described"] == "1/2 * 2 + 1/3 * 6"

    def test_affine_rule_solves_both_operands(self):
        demos = ["2, 3 -> 7", "4, 5 -> 13"]
        first = rid.work_out(demos, "?, 5 -> 17")
        assert first["ok"] and first["missing"] == "a"
        assert first["answer"] == "6"
        assert first["relation"] == "2 * 6 + 1 * 5 = 17"
        second = rid.work_out(demos, "2, ? -> 17")
        assert second["ok"] and second["missing"] == "b"
        assert second["answer"] == "13"
        assert second["relation"] == "2 * 2 + 1 * 13 = 17"
        assert rid.solve_for("affine(2, 1)", None, Fraction(5),
                             Fraction(17)) == Fraction(6)
        assert rid.solve_for("affine(2, 1)", Fraction(2), None,
                             Fraction(17)) == Fraction(13)

    def test_affine_rule_fills_a_missing_answer_and_a_missing_input(self):
        filled = rid.work_out(
            ["2, 3 -> 7", "4, 5 -> 13", "6, 7 -> ?"], "1, 2")
        assert filled["ok"] and filled["rule"] == "affine(2, 1)"
        assert filled["filled"] == [{
            "demonstration": "6, 7 -> ?",
            "line": "6, 7 -> 19",
            "described": "2 * 6 + 1 * 7",
            "answer": "19",
            "rule": "affine(2, 1)"}]
        input_filled = rid.work_out(
            ["2, 3 -> 7", "4, 5 -> 13", "?, 5 -> 17"], "1, 2")
        assert input_filled["ok"] and input_filled["rule"] == "affine(2, 1)"
        assert input_filled["filled"] == [{
            "demonstration": "?, 5 -> 17",
            "line": "6, 5 -> 17",
            "described": "2 * 6 + 1 * 5",
            "answer": "17",
            "rule": "affine(2, 1)",
            "missing": "a",
            "solved": "6"}]

    def test_affine_rule_checks_answers_and_names_another_operation(self):
        demos = ["2, 3 -> 7", "4, 5 -> 13"]
        held = rid.work_out(demos, "6, 7 -> 19")
        assert held["ok"] and held["holds"] is True
        assert held["stated"] == "19" and held["answer"] == "19"
        assert held["relation"] == "2 * 6 + 1 * 7 = 19"
        assert rid.check_answer(demos, "6, 7 -> 19")["holds"] is True
        parsed = [rid.parse_demonstration(line) for line in demos]
        assert rid.fits("affine(2, 1)", parsed)
        assert not rid.fits("affine(1, 1)", parsed)
        false = rid.work_out(demos, "6, 7 -> 13")
        assert false["ok"] and false["holds"] is False
        assert false["answer"] == "19" and false["stated"] == "13"
        assert false["other_rules"] == [
            {"rule": "add", "says": "a + b", "relation": "6 + 7 = 13"}]
        assert false["separating"] == [
            {"rule": "add", "input": "1, 1",
             "answers": {"affine(2, 1)": "3", "add": "2"}}]
        assert "separate affine(2, 1) from add" in false["text"]

    def test_a_single_operation_or_compound_takes_priority_over_affine(self):
        single = rid.work_out(["2, 3 -> 5", "4, 6 -> 10"], "3, 5")
        assert single["ok"] and single["rule"] == "add"
        compound = rid.work_out(["2, 3 -> 4", "4, 5 -> 8"], "6, 7")
        assert compound["ok"]
        assert compound["rule"] == "multiply then harmonic mean"

    def test_affine_rule_needs_two_non_proportional_demonstrations(self):
        law = rid.work_out(["2, 3 -> 20", "4, 6 -> 40"], "1, 2")
        assert not law["ok"] and law["precondition"] == "law"
        assert "not determined uniquely" in law["text"]
        assert "p * a + q * b" in law["text"]
        one = rid.induce_rule(["1, 1 -> 100"])
        assert not one["ok"] and one["precondition"] == "law"
        assert "not determined uniquely" in one["text"]
        zero = rid.work_out(["0, 0 -> 1"], "1, 2")
        assert not zero["ok"] and zero["precondition"] == "law"

    def test_no_affine_rule_fits_an_inconsistent_system(self):
        got = rid.fit_affine(["2, 3 -> 7", "4, 6 -> 15"])
        assert not got["ok"] and got["precondition"] == "law"
        assert "no affine rule p * a + q * b fits" in got["text"]
        assert got["p"] == "" and got["q"] == ""
        three = rid.fit_affine(["2, 3 -> 7", "4, 5 -> 13", "6, 7 -> 100"])
        assert not three["ok"] and three["precondition"] == "law"

    def test_fit_affine_refuses_empty_and_bad_demonstrations(self):
        empty = rid.fit_affine([])
        assert not empty["ok"] and empty["precondition"] == "data"
        assert "no demonstration" in empty["text"]
        bad = rid.fit_affine(["2, hole -> 7"])
        assert not bad["ok"] and bad["precondition"] == "data"
        assert bad["p"] == "" and bad["q"] == ""

    def test_affine_zero_parameter_and_refused_solve(self):
        only_b = rid.work_out(["2, 3 -> 6", "4, 5 -> 10"], "2, 7")
        assert only_b["ok"] and only_b["rule"] == "affine(0, 2)"
        assert only_b["says"] == "0 * a + 2 * b"
        assert only_b["answer"] == "14"
        assert rid.solve_for("affine(0, 2)", Fraction(2), None,
                             Fraction(14)) == Fraction(7)
        assert rid.solve_for("affine(0, 2)", None, Fraction(7),
                             Fraction(14)) is None
        refused = rid.work_out(["2, 3 -> 6", "4, 5 -> 10"], "?, 7 -> 14")
        assert not refused["ok"] and refused["precondition"] == "data"
        assert refused["rule"] == "affine(0, 2)"
        assert "no unique rational operand" in refused["text"]
        only_a = rid.work_out(["3, 2 -> 6", "5, 4 -> 10"], "7, 1")
        assert only_a["ok"] and only_a["rule"] == "affine(2, 0)"
        assert only_a["answer"] == "14"
        assert rid.solve_for("affine(2, 0)", Fraction(7), None,
                             Fraction(14)) is None
        refused_b = rid.work_out(["3, 2 -> 6", "5, 4 -> 10"],
                                 "7, ? -> 14")
        assert not refused_b["ok"] and refused_b["precondition"] == "data"
        assert "no unique rational operand" in refused_b["text"]

    def test_affine_rule_is_already_unique_for_the_ask_loop(self):
        def oracle(_probe):
            raise AssertionError("oracle must not be called")

        got = rid.ask_until_unique(["2, 3 -> 7", "4, 5 -> 13"], "6, 7",
                                   oracle)
        assert got["ok"] and got["rule"] == "affine(2, 1)"
        assert got["rounds"] == 0 and got["stopped"] == "unique"


class TestContradiction:
    def test_same_input_two_answers_is_a_contradiction_refusal(self):
        got = rid.work_out(["2, 3 -> 6", "2, 3 -> 7"], "1, 2")
        assert not got["ok"] and got["precondition"] == "contradiction"
        record = {
            "input": "2, 3",
            "answers": ["6", "7"],
            "demonstrations": ["2, 3 -> 6", "2, 3 -> 7"]}
        assert got["contradiction"] == record
        assert got["contradictions"] == [record]
        assert got["rule"] == "" and got["answer"] == ""
        assert got["says"] == "" and got["tied"] == []
        assert got["ask_for"] == {}
        assert "tree" not in got
        assert "the demonstrations contradict each other" in got["text"]
        assert "input 2, 3 has 2 different stated answers, 6, 7" in got["text"]
        assert "'2, 3 -> 6' and '2, 3 -> 7'" in got["text"]
        assert "so no rule is read" in got["text"]

    def test_contradiction_names_all_answers_for_one_input(self):
        demos = ["2, 3 -> 6", "2, 3 -> 7", "2, 3 -> 9"]
        got = rid.induce_rule(demos)
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["contradiction"] == {
            "input": "2, 3",
            "answers": ["6", "7", "9"],
            "demonstrations": demos}
        assert ("input 2, 3 has 3 different stated answers, 6, 7, 9"
                in got["text"])

    def test_repeated_identical_demonstration_is_not_a_contradiction(self):
        got = rid.work_out(["2, 3 -> 6", "2, 3 -> 6"], "3, 5")
        assert got["ok"] and got["rule"] == "multiply"
        assert got["answer"] == "15"
        same_value = rid.induce_rule(["2, 3 -> 6", "4/2, 3 -> 6"])
        assert same_value["ok"] and same_value["rule"] == "multiply"

    def test_contradictions_at_two_inputs_are_listed(self):
        demos = ["2, 3 -> 6", "2, 3 -> 7", "4, 5 -> 20", "4, 5 -> 21"]
        got = rid.induce_rule(demos)
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["contradictions"] == [
            {"input": "2, 3", "answers": ["6", "7"],
             "demonstrations": ["2, 3 -> 6", "2, 3 -> 7"]},
            {"input": "4, 5", "answers": ["20", "21"],
             "demonstrations": ["4, 5 -> 20", "4, 5 -> 21"]}]
        assert got["contradiction"] == got["contradictions"][0]
        assert got["witness"] == "2, 3, 4, 5"
        assert "contradict each other at 2 inputs" in got["text"]
        assert "input 2, 3" in got["text"] and "input 4, 5" in got["text"]

    def test_contradiction_uses_exact_rational_inputs(self):
        got = rid.induce_rule(["1/2, 3 -> 3/2", "2/4, 3 -> 5/2"])
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["contradiction"] == {
            "input": "1/2, 3",
            "answers": ["3/2", "5/2"],
            "demonstrations": ["1/2, 3 -> 3/2", "2/4, 3 -> 5/2"]}
        assert "input 1/2, 3 has 2 different stated answers, 3/2, 5/2" in got["text"]

    def test_contradiction_beats_a_conflict_diagnosis(self):
        got = rid.induce_rule(["2, 3 -> 6", "4, 5 -> 20", "2, 3 -> 7"])
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["contradiction"]["input"] == "2, 3"
        assert got["contradiction"]["answers"] == ["6", "7"]
        assert "outlier" not in got and "outlier_candidates" not in got
        assert "removing the demonstration" not in got["text"]

    def test_a_holed_demonstration_does_not_hide_or_join_a_contradiction(self):
        got = rid.work_out(
            ["2, 3 -> 6", "2, 3 -> 7", "3, 3 -> ?"], "1, 2")
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert "filled" not in got
        filled = rid.work_out(["2, 3 -> 6", "2, 3 -> ?"], "3, 5")
        assert filled["ok"] and filled["rule"] == "multiply"
        assert filled["filled"] == [{
            "demonstration": "2, 3 -> ?",
            "line": "2, 3 -> 6",
            "described": "2 * 3",
            "answer": "6",
            "rule": "multiply"}]

    def test_ask_loop_stops_on_a_contradiction_refusal(self):
        def oracle(_probe):
            raise AssertionError("oracle must not be called")

        got = rid.ask_until_unique(["2, 3 -> 6", "2, 3 -> 7"], "1, 2",
                                   oracle)
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["rounds"] == 0 and got["asked"] == []
        assert got["stopped"] == "refused"
        assert got["budget_exhausted"] is False
        assert "contradict each other" in got["text"]

    def test_fit_affine_reports_a_contradiction(self):
        got = rid.fit_affine(["2, 3 -> 7", "2, 3 -> 13"])
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["p"] == "" and got["q"] == ""
        assert got["contradiction"]["input"] == "2, 3"
        assert got["contradiction"]["answers"] == ["7", "13"]
        assert "contradict each other" in got["text"]


class TestHypothesis:
    def test_declared_operation_holds(self):
        got = rid.test_hypothesis(["2, 3 -> 6", "4, 5 -> 20"], "multiply")
        assert got["ok"] and got["holds"] is True
        assert got["hypothesis"] == "multiply" and got["rule"] == "multiply"
        assert got["says"] == "a * b"
        assert got["checked"] == 2 and got["held"] == 2
        assert got["failed"] == 0 and got["failure"] == {}
        assert got["p"] == "" and got["q"] == ""
        assert got["text"] == (
            "the hypothesis multiply (a * b) holds on every one of the 2 "
            "demonstrations")

    def test_declared_operation_fails_at_first_failure(self):
        got = rid.test_hypothesis(["2, 3 -> 6", "4, 5 -> 21"], "multiply")
        assert got["ok"] and got["holds"] is False
        assert got["hypothesis"] == "multiply" and got["rule"] == ""
        assert got["says"] == "a * b"
        assert got["checked"] == 2 and got["held"] == 1
        assert got["failed"] == 1
        assert got["failure"] == {
            "demonstration": "4, 5 -> 21", "stated": "21",
            "answer": "20", "described": "4 * 5",
            "relation": "4 * 5 = 20"}
        assert got["text"] == (
            "the hypothesis multiply (a * b) does not hold: it first fails "
            "on '4, 5 -> 21' (4 * 5 = 20, stated 21); it fails on 1 of 2 "
            "demonstrations")

    def test_only_the_first_failure_is_named(self):
        got = rid.test_hypothesis(
            ["2, 3 -> 6", "4, 5 -> 21", "6, 7 -> 43"], "multiply")
        assert got["holds"] is False
        assert got["checked"] == 3 and got["held"] == 1
        assert got["failed"] == 2
        assert got["failure"]["demonstration"] == "4, 5 -> 21"
        assert "it fails on 2 of 3 demonstrations" in got["text"]

    def test_compound_hypothesis_holds(self):
        got = rid.test_hypothesis(
            ["2, 3 -> 9", "4, 5 -> 25"], "multiply then add")
        assert got["ok"] and got["holds"] is True
        assert got["hypothesis"] == "multiply then add"
        assert got["says"] == "(a * b) + b"
        assert got["held"] == 2 and got["failure"] == {}

    def test_compound_hypothesis_fails(self):
        got = rid.test_hypothesis(
            ["2, 3 -> 9", "4, 5 -> 24"], "multiply then add")
        assert got["ok"] and got["holds"] is False
        assert got["rule"] == ""
        assert got["failure"] == {
            "demonstration": "4, 5 -> 24", "stated": "24",
            "answer": "25", "described": "(4 * 5) + 5",
            "relation": "(4 * 5) + 5 = 25"}
        assert "first fails on '4, 5 -> 24'" in got["text"]

    def test_affine_hypothesis_holds(self):
        got = rid.test_hypothesis(["2, 3 -> 7", "4, 5 -> 13"],
                                  "affine(2, 1)")
        assert got["ok"] and got["holds"] is True
        assert got["hypothesis"] == "affine(2, 1)"
        assert got["rule"] == "affine(2, 1)"
        assert got["says"] == "2 * a + 1 * b"
        assert got["p"] == "2" and got["q"] == "1"
        assert got["held"] == 2 and got["failure"] == {}

    def test_affine_hypothesis_fails(self):
        got = rid.test_hypothesis(["2, 3 -> 7", "4, 5 -> 14"],
                                  "affine(2, 1)")
        assert got["ok"] and got["holds"] is False
        assert got["rule"] == ""
        assert got["failure"] == {
            "demonstration": "4, 5 -> 14", "stated": "14",
            "answer": "13", "described": "2 * 4 + 1 * 5",
            "relation": "2 * 4 + 1 * 5 = 13"}
        assert got["failed"] == 1
        assert "2 * 4 + 1 * 5 = 13, stated 14" in got["text"]

    def test_affine_name_is_normalized_with_exact_rationals(self):
        got = rid.test_hypothesis(["6, 3 -> 4", "4, 6 -> 4"],
                                  "affine(2/4, 1/3)")
        assert got["ok"] and got["holds"] is True
        assert got["hypothesis"] == "affine(1/2, 1/3)"
        assert got["p"] == "1/2" and got["q"] == "1/3"
        assert got["says"] == "1/2 * a + 1/3 * b"
        failed = rid.test_hypothesis(["6, 3 -> 4", "4, 6 -> 5"],
                                     "affine(1/2, 1/3)")
        assert failed["holds"] is False
        assert failed["failure"]["answer"] == "4"
        assert failed["failure"]["relation"] == "1/2 * 4 + 1/3 * 6 = 4"

    def test_name_case_and_space_are_ignored(self):
        got = rid.test_hypothesis(["2, 3 -> 6", "4, 5 -> 20"],
                                  "  Multiply ")
        assert got["ok"] and got["holds"] is True
        assert got["hypothesis"] == "multiply"
        affine = rid.test_hypothesis(["2, 3 -> 7"], " Affine(2, 1) ")
        assert affine["ok"] and affine["holds"] is True
        assert affine["hypothesis"] == "affine(2, 1)"

    def test_unknown_hypothesis_is_a_data_refusal(self):
        for name in ("double it", "", "affine", "affine(1)",
                     "affine(a, b)", "add then"):
            got = rid.test_hypothesis(["2, 3 -> 6"], name)
            assert not got["ok"], name
            assert got["precondition"] == "data"
            assert got["hypothesis"] == name
            assert got["witness"] == name
            assert got["holds"] is None
            assert got["checked"] == 0 and got["failure"] == {}
            assert "is not a declared operation, a compound rule, an " \
                "affine rule or a unary operation" in got["text"]

    def test_unary_hypothesis_on_binary_demonstrations_is_a_data_refusal(self):
        got = rid.test_hypothesis(["2, 3 -> 6"], "square")
        assert not got["ok"] and got["precondition"] == "data"
        assert "is a unary operation" in got["text"]

    def test_no_demonstration_is_a_data_refusal(self):
        got = rid.test_hypothesis([], "multiply")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["holds"] is None and got["failure"] == {}
        assert "no demonstration is given" in got["text"]

    def test_malformed_demonstration_is_a_data_refusal(self):
        got = rid.test_hypothesis(["2, 3 -> 6", "four, five -> 20"],
                                  "multiply")
        assert not got["ok"] and got["precondition"] == "data"
        assert got["witness"] == "four, five -> 20"
        assert got["hypothesis"] == "multiply"
        assert "is not two rationals and a worked rational answer" in got["text"]

    def test_undefined_rule_fails_with_relation(self):
        got = rid.test_hypothesis(["2, 0 -> 0", "6, 2 -> 3"], "divide")
        assert got["ok"] and got["holds"] is False
        assert got["checked"] == 2 and got["held"] == 1
        assert got["failed"] == 1
        assert got["failure"] == {
            "demonstration": "2, 0 -> 0", "stated": "0", "answer": "",
            "described": "2 / 0", "relation": "2 / 0 is undefined"}
        assert "2 / 0 is undefined, stated 0" in got["text"]

    def test_contradicting_demonstrations_fail_at_the_disagreeing_one(self):
        got = rid.test_hypothesis(["2, 3 -> 6", "2, 3 -> 7"], "multiply")
        assert got["ok"] and got["holds"] is False
        assert got["failure"]["demonstration"] == "2, 3 -> 7"
        assert got["failure"]["answer"] == "6"
        assert got["failure"]["stated"] == "7"
        assert got["held"] == 1 and got["failed"] == 1

    def test_exact_rationals_are_checked(self):
        got = rid.test_hypothesis(["1/2, 3 -> 1/6"], "divide")
        assert got["ok"] and got["holds"] is True
        assert got["checked"] == 1 and got["held"] == 1
        assert got["text"] == (
            "the hypothesis divide (a / b) holds on every one of the 1 "
            "demonstration")
        adding = rid.test_hypothesis(["1/2, 1/3 -> 5/6"], "add")
        assert adding["ok"] and adding["holds"] is True


class TestUnaryFamily:
    def test_declared_unary_operations_are_named_in_one_place(self):
        assert len(rid.UNARY_OPERATIONS) == 8
        assert [n for n, _s, _t in rid.UNARY_OPERATIONS] == [
            "double", "halve", "square", "cube", "negate", "reciprocal",
            "add one", "subtract one"]

    def test_apply_unary_exactly(self):
        assert rid.apply_unary("double", Fraction(3)) == Fraction(6)
        assert rid.apply_unary("halve", Fraction(3)) == Fraction(3, 2)
        assert rid.apply_unary("square", Fraction(-2)) == Fraction(4)
        assert rid.apply_unary("cube", Fraction(1, 2)) == Fraction(1, 8)
        assert rid.apply_unary("negate", Fraction(3)) == Fraction(-3)
        assert rid.apply_unary("reciprocal", Fraction(2)) == Fraction(1, 2)
        assert rid.apply_unary("reciprocal", Fraction(0)) is None
        assert rid.apply_unary("add one", Fraction(2)) == Fraction(3)
        assert rid.apply_unary("subtract one", Fraction(2)) == Fraction(1)

    def test_parse_unary_demonstration_and_input(self):
        assert rid.parse_unary_demonstration("2 -> 4") == (
            Fraction(2), Fraction(4))
        assert rid.parse_unary_demonstration("2, 3 -> 6") is None
        assert rid.parse_unary_demonstration("2 -> ?") is None
        assert rid.parse_unary_demonstration("two -> four") is None
        assert rid.parse_unary_input("5") == Fraction(5)
        assert rid.parse_unary_input(" -3/2 ") == Fraction(-3, 2)
        assert rid.parse_unary_input("3, 5") is None
        assert rid.parse_unary_input("?") is None
        assert rid.parse_unary_input("3 -> 9") is None

    def test_read_and_apply_double(self):
        got = rid.work_out(["2 -> 4", "3 -> 6", "5 -> 10"], "7")
        assert got["ok"]
        assert got["rule"] == "double" and got["says"] == "2 * a"
        assert got["family"] == "unary"
        assert got["answer"] == "14" and got["value"] == "14"
        assert got["described"] == "2 * 7"
        assert got["text"] == "2 * 7 = 14"

    def test_read_and_apply_square_with_exact_fractions(self):
        got = rid.work_out(["2 -> 4", "3 -> 9", "4 -> 16"], "5")
        assert got["ok"] and got["rule"] == "square"
        assert got["says"] == "a * a"
        assert got["answer"] == "25"
        assert got["described"] == "5 * 5"
        fractions = rid.work_out(["1/2 -> 1/4", "3/4 -> 9/16"], "2/3")
        assert fractions["ok"] and fractions["rule"] == "square"
        assert fractions["answer"] == "4/9"
        assert fractions["described"] == "2/3 * 2/3"
        cube = rid.work_out(["2 -> 8", "-1 -> -1"], "3")
        assert cube["ok"] and cube["rule"] == "cube"
        assert cube["answer"] == "27"

    def test_read_reciprocal_and_refuse_zero_divisor(self):
        got = rid.work_out(["2 -> 1/2", "4 -> 1/4"], "3")
        assert got["ok"] and got["rule"] == "reciprocal"
        assert got["says"] == "1 / a" and got["answer"] == "1/3"
        zero = rid.work_out(["2 -> 1/2", "4 -> 1/4"], "0")
        assert not zero["ok"] and zero["precondition"] == "data"
        assert zero["rule"] == "reciprocal"
        assert "divides by zero" in zero["text"]

    def test_check_a_proposed_unary_answer(self):
        got = rid.work_out(["2 -> 4", "3 -> 9"], "4 -> 16")
        assert got["ok"] and got["holds"] is True
        assert got["stated"] == "16" and got["answer"] == "16"
        assert got["relation"] == "4 * 4 = 16"
        assert "holds under square" in got["text"]
        failed = rid.work_out(["2 -> 4", "3 -> 9"], "4 -> 17")
        assert failed["ok"] and failed["holds"] is False
        assert failed["stated"] == "17" and failed["answer"] == "16"
        assert "does not hold; the rule gives 16" in failed["text"]
        public = rid.check_answer(["2 -> 4", "3 -> 9"], "4 -> 17")
        assert public["ok"] and public["holds"] is False
        assert public["answer"] == "16"
        bad = rid.check_answer(["2 -> 4", "3 -> 9"], "4, 5 -> 20")
        assert not bad["ok"] and bad["precondition"] == "data"
        assert "not one rational and a worked rational answer" in bad["text"]

    def test_contradiction_and_repeated_inputs(self):
        got = rid.work_out(["2 -> 4", "2 -> 9"], "3")
        assert not got["ok"] and got["precondition"] == "contradiction"
        assert got["family"] == "unary"
        assert got["contradiction"]["input"] == "2"
        assert got["contradiction"]["answers"] == ["4", "9"]
        assert got["contradiction"]["demonstrations"] == [
            "2 -> 4", "2 -> 9"]
        assert "contradict each other" in got["text"]
        repeated = rid.work_out(["2 -> 8", "2 -> 8", "3 -> 27"], "4")
        assert repeated["ok"] and repeated["rule"] == "cube"
        assert repeated["answer"] == "64"

    def test_ambiguity_asks_for_a_separating_input(self):
        got = rid.work_out(["0 -> 0"], "3")
        assert not got["ok"] and got["precondition"] == "ambiguity"
        assert got["rule"] == "" and got["family"] == "unary"
        for name in ("double", "halve", "square", "cube", "negate"):
            assert name in got["tied"]
        assert got["ask_for"]["input"] == "1"
        assert got["ask_for"]["answers"]["double"] == "2"
        assert got["ask_for"]["answers"]["square"] == "1"
        assert "ask for a demonstration with input 1" in got["text"]
        settled = rid.work_out(["0 -> 0", "1 -> 2"], "5")
        assert settled["ok"] and settled["rule"] == "double"
        assert settled["answer"] == "10"

    def test_the_ask_loop_closes_unary_ties(self):
        answers = iter(["1", "8"])
        got = rid.ask_until_unique(["0 -> 0"], "5",
                                   lambda _probe: next(answers))
        assert got["ok"] and got["rule"] == "cube"
        assert got["answer"] == "125"
        assert got["rounds"] == 2 and got["stopped"] == "unique"
        assert got["fed"] == ["1 -> 1", "2 -> 8"]
        assert "read the unique rule cube" in got["text"]

    def test_no_fit_is_a_law_refusal_and_bad_data_is_data(self):
        law = rid.work_out(["2 -> 5", "3 -> 8"], "4")
        assert not law["ok"] and law["precondition"] == "law"
        assert law["rule"] == "" and law["family"] == "unary"
        assert "no declared unary operation fits" in law["text"]
        assert rid.induce_unary(["2 -> 4", "3 -> 9"])["rule"] == "square"
        assert rid.fits_unary("square", [(Fraction(2), Fraction(4))])
        assert not rid.fits_unary("double", [(Fraction(2), Fraction(4)),
                                             (Fraction(3), Fraction(9))])
        empty = rid.work_out([], "5")
        assert not empty["ok"] and empty["precondition"] == "data"
        assert "no demonstration is given" in empty["text"]
        bad = rid.work_out(["2 -> 4", "two -> four"], "5")
        assert not bad["ok"] and bad["precondition"] == "data"
        assert bad["witness"] == "two -> four"
        assert "not one rational and a worked rational answer" in bad["text"]
        pair = rid.work_out(["2 -> 4", "3 -> 9"], "4, 5")
        assert not pair["ok"] and pair["precondition"] == "data"
        assert "the new input '4, 5' is not one rational" in pair["text"]

    def test_unary_hypothesis_holds_and_fails(self):
        held = rid.test_hypothesis(["2 -> 4", "3 -> 9"], "square")
        assert held["ok"] and held["holds"] is True
        assert held["hypothesis"] == "square" and held["rule"] == "square"
        assert held["says"] == "a * a" and held["family"] == "unary"
        assert held["checked"] == 2 and held["held"] == 2
        assert held["failed"] == 0 and held["failure"] == {}
        failed = rid.test_hypothesis(["2 -> 4", "3 -> 10"], "square")
        assert failed["ok"] and failed["holds"] is False
        assert failed["rule"] == ""
        assert failed["failure"] == {
            "demonstration": "3 -> 10", "stated": "10",
            "answer": "9", "described": "3 * 3",
            "relation": "3 * 3 = 9"}
        assert "first fails on '3 -> 10'" in failed["text"]
        spaced = rid.test_hypothesis(["2 -> 4", "3 -> 6"], "  Double ")
        assert spaced["holds"] is True and spaced["hypothesis"] == "double"

    def test_unary_hypothesis_undefined_and_bad_demonstrations(self):
        undefined = rid.test_hypothesis(["0 -> 0", "2 -> 1/2"], "reciprocal")
        assert undefined["ok"] and undefined["holds"] is False
        assert undefined["checked"] == 2 and undefined["held"] == 1
        assert undefined["failure"] == {
            "demonstration": "0 -> 0", "stated": "0", "answer": "",
            "described": "1 / 0", "relation": "1 / 0 is undefined"}
        binary = rid.test_hypothesis(["2 -> 4"], "multiply")
        assert not binary["ok"] and binary["precondition"] == "data"
        assert "is a binary rule" in binary["text"]
        affine = rid.test_hypothesis(["2 -> 4"], "affine(2, 1)")
        assert not affine["ok"] and affine["precondition"] == "data"
        assert "is an affine binary rule" in affine["text"]
        bad = rid.test_hypothesis(["2 -> 4", "two -> four"], "square")
        assert not bad["ok"] and bad["precondition"] == "data"
        assert bad["witness"] == "two -> four"
        unknown = rid.test_hypothesis(["2 -> 4"], "square root")
        assert not unknown["ok"] and unknown["precondition"] == "data"
        assert "unary operation" in unknown["text"]


class TestNearMiss:
    def test_the_public_ranking_orders_by_agreement_count(self):
        got = rid.rank_near_misses(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5"])
        assert got["ok"] and got["total"] == 3
        assert got["near_misses"] == [{
            "rule": "multiply", "says": "a * b", "agrees": 2,
            "total": 3, "disagrees": ["2, 2 -> 5"]}]
        assert got["near_miss"] == got["near_misses"][0]
        assert got["text"] == (
            "near-miss ranking over 3 demonstrations; the closest declared "
            "operation is multiply: it agrees with 2 of 3 demonstrations and "
            "disagrees on '2, 2 -> 5'")

    def test_a_law_refusal_carries_the_ranking_and_single_closest(self):
        got = rid.work_out(
            ["2, 3 -> 6", "4, 5 -> 20", "2, 2 -> 5"], "3, 5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["answer"] == ""
        assert got["near_miss"] == {
            "rule": "multiply", "says": "a * b", "agrees": 2,
            "total": 3, "disagrees": ["2, 2 -> 5"]}
        assert got["near_misses"] == [got["near_miss"]]
        assert "the closest declared operation is multiply" in got["text"]
        assert "disagrees on '2, 2 -> 5'" in got["text"]
        assert "removing the demonstration" in got["text"]

    def test_a_top_tie_lists_the_operations_in_declared_order(self):
        got = rid.induce_rule(["2, 3 -> 5", "2, 2 -> 4", "1, 1 -> 1"])
        assert not got["ok"] and got["precondition"] == "law"
        assert got["near_miss"] == {}
        ranked = got["near_misses"]
        assert [item["rule"] for item in ranked] == [
            "add", "multiply", "divide", "reverse divide", "average",
            "harmonic mean"]
        assert [item["agrees"] for item in ranked] == [2, 2, 1, 1, 1, 1]
        assert ranked[0]["disagrees"] == ["1, 1 -> 1"]
        assert ranked[1]["disagrees"] == ["2, 3 -> 5"]
        assert ("the closest declared operations agree with 2 of 3 "
                "demonstrations: add, multiply") in got["text"]

    def test_no_agreement_lists_no_near_miss(self):
        for demos in (["1, 1 -> 100"], ["2, 3 -> 100", "4, 6 -> 200"]):
            got = rid.induce_rule(demos)
            assert not got["ok"] and got["precondition"] == "law"
            assert got["near_misses"] == [] and got["near_miss"] == {}
            assert "no declared operation agrees with any demonstration" \
                in got["text"]

    def test_rank_near_misses_on_demonstrations_a_rule_fits(self):
        got = rid.rank_near_misses(["2, 3 -> 6", "4, 5 -> 20"])
        assert got["ok"] and got["near_miss"]["rule"] == "multiply"
        assert got["near_miss"]["agrees"] == 2
        assert "agrees with all 2 demonstrations" in got["text"]
        tied = rid.rank_near_misses(["2, 2 -> 4"])
        assert tied["ok"] and tied["near_miss"] == {}
        assert [item["rule"] for item in tied["near_misses"]] == [
            "add", "multiply"]
        assert ("the closest declared operations agree with all 1 "
                "demonstrations: add, multiply") in tied["text"]

    def test_rank_near_misses_refuses_empty_bad_and_contradiction(self):
        empty = rid.rank_near_misses([])
        assert not empty["ok"] and empty["precondition"] == "data"
        assert empty["near_misses"] == [] and empty["near_miss"] == {}
        assert "no demonstration is given" in empty["text"]
        bad = rid.rank_near_misses(["2, three -> 6"])
        assert not bad["ok"] and bad["precondition"] == "data"
        assert bad["witness"] == "2, three -> 6"
        assert "not two rationals and a worked rational answer" in bad["text"]
        conflict = rid.rank_near_misses(["2, 3 -> 6", "2, 3 -> 7"])
        assert not conflict["ok"]
        assert conflict["precondition"] == "contradiction"
        assert conflict["near_misses"] == []
        assert "contradict each other" in conflict["text"]

    def test_unary_law_refusal_ranks_unary_operations(self):
        got = rid.work_out(["2 -> 4", "3 -> 9", "4 -> 15"], "5")
        assert not got["ok"] and got["precondition"] == "law"
        assert got["family"] == "unary"
        assert got["near_miss"] == {
            "rule": "square", "says": "a * a", "agrees": 2,
            "total": 3, "disagrees": ["4 -> 15"]}
        assert [(item["rule"], item["agrees"])
                for item in got["near_misses"]] == [
            ("square", 2), ("double", 1)]
        assert got["near_misses"][1]["disagrees"] == [
            "3 -> 9", "4 -> 15"]
        assert ("the closest declared unary operation is square: it agrees "
                "with 2 of 3 demonstrations and disagrees on '4 -> 15'") \
            in got["text"]

    def test_unary_top_tie_and_no_operation_agreeing(self):
        tied = rid.work_out(["2 -> 4", "3 -> 10"], "5")
        assert not tied["ok"] and tied["precondition"] == "law"
        assert tied["family"] == "unary" and tied["near_miss"] == {}
        assert [item["rule"] for item in tied["near_misses"]] == [
            "double", "square"]
        assert ("the closest declared unary operations agree with 1 of 2 "
                "demonstrations: double, square") in tied["text"]
        none = rid.induce_unary(["2 -> 5"])
        assert not none["ok"] and none["precondition"] == "law"
        assert none["near_misses"] == [] and none["near_miss"] == {}
        assert ("no declared unary operation agrees with any "
                "demonstration") in none["text"]

    def test_rank_near_misses_routes_unary_demonstrations(self):
        got = rid.rank_near_misses(["2 -> 4", "3 -> 9", "4 -> 15"])
        assert got["ok"] and got["family"] == "unary" and got["total"] == 3
        assert got["near_miss"]["rule"] == "square"
        assert got["text"].startswith(
            "near-miss ranking over 3 unary demonstrations")
        fits = rid.rank_near_misses(["2 -> 4", "3 -> 9"])
        assert fits["ok"] and fits["near_miss"]["rule"] == "square"
        assert "agrees with all 2 demonstrations" in fits["text"]
        conflict = rid.rank_near_misses(["2 -> 4", "2 -> 9"])
        assert not conflict["ok"]
        assert conflict["precondition"] == "contradiction"
        assert conflict["family"] == "unary"
        assert conflict["near_misses"] == []
        bad = rid.rank_near_misses(["two -> four"])
        assert not bad["ok"] and bad["precondition"] == "data"
        assert bad["family"] == "unary"
        assert bad["witness"] == "two -> four"

    def test_exact_rationals_are_ranked_exactly(self):
        got = rid.rank_near_misses(["1/2, 3 -> 1/6", "2, 3 -> 7"])
        assert got["ok"]
        assert got["near_miss"] == {
            "rule": "divide", "says": "a / b", "agrees": 1,
            "total": 2, "disagrees": ["2, 3 -> 7"]}
        assert ("the closest declared operation is divide: it agrees with 1 "
                "of 2 demonstrations and disagrees on '2, 3 -> 7'") \
            in got["text"]


class TestToolSurface:
    """The reader is reachable through the GLM's own toolbox."""

    def test_the_tool_is_registered_and_lists_its_operations(self):
        from glm_universal.runtime import toolbox as tb
        assert "rule demos" in [tool.name for tool in tb.TOOLS]
        result = tb.run_tool("tool rule demos")
        assert result.ok, result.text
        assert result.figures["operations"] == 8
        assert result.figures["operation_names"] == [
            "add", "subtract", "reverse subtract", "multiply", "divide",
            "reverse divide", "average", "harmonic mean"]

    def test_the_tool_reads_and_solves_harmonic_mean(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 1, 2 -> 4/3 ; 2, 3 -> 12/5 ? 3, 5")
        assert result.ok, result.text
        assert result.figures["rule"] == "harmonic mean"
        assert result.figures["says"] == "2ab / (a + b)"
        assert result.figures["answer"] == "15/4"
        assert "2 * 3 * 5 / (3 + 5) = 15/4" in result.text
        solved = tb.run_tool(
            "tool rule demos 1, 2 -> 4/3 ; 2, 3 -> 12/5 ? ?, 3 -> 12/5")
        assert solved.ok, solved.text
        assert solved.figures["rule"] == "harmonic mean"
        assert solved.figures["missing"] == "a"
        assert solved.figures["answer"] == "2"
        assert solved.figures["relation"] == "2 * 2 * 3 / (2 + 3) = 12/5"

    def test_the_tool_names_harmonic_mean_for_a_false_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 2, 2 -> 2")
        assert result.ok, result.text
        assert result.figures["holds"] is False
        assert result.figures["other_rules"] == ["average", "harmonic mean"]
        assert result.figures["other_relations"] == [
            "(2 + 2) / 2 = 2", "2 * 2 * 2 / (2 + 2) = 2"]
        assert result.figures["separating"] == [
            "average: 1, 2 (multiply gives 2, average gives 3/2)",
            "harmonic mean: 1, 2 (multiply gives 2, harmonic mean gives 4/3)"]

    def test_the_tool_reads_the_rule_and_answers_the_new_pair(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["answer"] == "15"
        assert result.figures["demonstrations"] == 2
        assert result.figures["tied"] == ["multiply"]
        assert isinstance(result.figures["answer"], str)

    def test_the_tool_refuses_ambiguity_and_names_every_tied_rule(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 2 -> 4 ? 3, 3")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert result.figures["tied"] == ["add", "multiply"]
        assert result.figures["answer"] == ""
        assert "add" in result.text and "multiply" in result.text

    def test_the_tool_refuses_no_fit_and_bad_arguments(self):
        from glm_universal.runtime import toolbox as tb
        law = tb.run_tool("tool rule demos 2, 3 -> 100 ? 1, 2")
        assert not law.ok and law.figures["precondition"] == "law"
        data = tb.run_tool("tool rule demos 2, hole -> 6 ? 1, 2")
        assert not data.ok and data.figures["precondition"] == "data"
        missing = tb.run_tool("tool rule demos 1, 2 -> 3")
        assert not missing.ok and missing.figures["precondition"] == "data"
        assert "refused" in missing.text

    def test_the_tool_fills_a_missing_worked_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 3 -> ? ; 4, 5 -> 20 ? 3, 5")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["answer"] == "15"
        assert result.figures["filled"] == ["2, 3 -> 6"]
        assert "filled 2, 3 -> ? as 2, 3 -> 6" in result.text

    def test_the_tool_reports_the_missing_demonstration_on_ambiguity(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 2 -> 4 ? 3, 3")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert result.figures["ask_for_input"] == "1, 1"
        assert result.figures["ask_for_answers"] == {"add": "2",
                                                      "multiply": "1"}
        assert "ask for a demonstration" in result.text

    def test_the_tool_solves_a_missing_input_operand(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? ?, 5 -> 15")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["missing"] == "a"
        assert result.figures["answer"] == "3"
        assert result.figures["value"] == "3"
        assert result.figures["relation"] == "3 * 5 = 15"
        assert "missing first operand a is 3: 3 * 5 = 15" in result.text

    def test_the_tool_refuses_a_missing_operand_with_no_rational_value(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? ?, 0 -> 5")
        assert not result.ok
        assert result.figures["precondition"] == "data"
        assert result.figures["rule"] == "multiply"
        assert result.figures["missing"] == ""
        assert "no unique rational operand" in result.text

    def test_english_opening_reaches_a_missing_operand_question(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 3 -> 6 ; 4, 5 -> 20 ? ?, 5 -> 15"
        assert tb.phrase_tool(
            f"read the rule from the worked demonstrations {arg}"
        ) == f"tool rule demos {arg}"

    def test_the_tool_names_one_conflicting_demonstration(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ; 2, 2 -> 5 ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["rule"] == ""
        assert result.figures["answer"] == ""
        assert result.figures["outlier"] == "2, 2 -> 5"
        assert result.figures["outlier_rule"] == "multiply"
        assert result.figures["outlier_candidates"] == [
            "2, 2 -> 5 (multiply)"]
        assert "removing the demonstration" in result.text
        assert "multiply" in result.text

    def test_the_tool_reports_two_possible_conflicts_without_naming_one(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 5 ; 2, 2 -> 4 ; 1, 1 -> 1 ? 4, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["outlier"] == ""
        assert result.figures["outlier_rule"] == ""
        assert result.figures["outlier_candidates"] == [
            "2, 3 -> 5 (multiply)", "1, 1 -> 1 (add)"]
        assert "more than one demonstration could be the conflict" in result.text

    def test_the_tool_fills_a_missing_input_operand_in_a_demonstration(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ; ?, 5 -> 15 ? 3, 5")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["answer"] == "15"
        assert result.figures["filled"] == ["3, 5 -> 15"]
        assert result.figures["filled_missing"] == ["?, 5 -> 15 (a = 3)"]
        assert "filled ?, 5 -> 15 as 3, 5 -> 15 (3 * 5 = 15)" in result.text

    def test_the_tool_refuses_an_unfillable_hole_in_a_demonstration(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; ?, 0 -> 5 ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "data"
        assert result.figures["rule"] == "multiply"
        assert "no unique rational operand" in result.text
        assert "missing input" in result.text
        two = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; ?, ? -> 15 ? 3, 5")
        assert not two.ok
        assert two.figures["precondition"] == "data"
        assert "two missing input operands" in two.text

    def test_the_tool_pairs_conflict_diagnosis_with_filled_answers(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ; 2, 2 -> 5 ; "
            "3, 3 -> ? ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["answer"] == ""
        assert result.figures["outlier"] == "2, 2 -> 5"
        assert result.figures["outlier_rule"] == "multiply"
        assert result.figures["filled"] == ["3, 3 -> 9"]
        assert "under multiply; filled 3, 3 -> ? as 3, 3 -> 9 (3 * 3 = 9)" in result.text

    def test_the_tool_pairs_conflict_diagnosis_with_filled_inputs(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ; 2, 2 -> 5 ; "
            "?, 5 -> 15 ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["outlier"] == "2, 2 -> 5"
        assert result.figures["outlier_rule"] == "multiply"
        assert result.figures["filled"] == ["3, 5 -> 15"]
        assert result.figures["filled_missing"] == ["?, 5 -> 15 (a = 3)"]
        assert ("under multiply; filled ?, 5 -> 15 as 3, 5 -> 15 "
                "(3 * 5 = 15)") in result.text

    def test_the_tool_fills_nothing_when_two_conflicts_are_possible(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 5 ; 2, 2 -> 4 ; 1, 1 -> 1 ; "
            "?, 5 -> 15 ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["outlier"] == ""
        assert result.figures["outlier_rule"] == ""
        assert len(result.figures["outlier_candidates"]) == 2
        assert result.figures["filled"] == []
        assert result.figures["filled_missing"] == []
        assert "more than one demonstration could be the conflict" in result.text

    def test_the_tool_checks_a_proposed_worked_answer(self):
        from glm_universal.runtime import toolbox as tb
        good = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 15")
        assert good.ok, good.text
        assert good.figures["rule"] == "multiply"
        assert good.figures["holds"] is True
        assert good.figures["stated"] == "15"
        assert good.figures["answer"] == "15"
        assert good.figures["relation"] == "3 * 5 = 15"
        assert "holds under multiply" in good.text
        bad = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 14")
        assert bad.ok, bad.text
        assert bad.figures["holds"] is False
        assert bad.figures["stated"] == "14"
        assert bad.figures["answer"] == "15"
        assert bad.figures["other_rules"] == []
        assert bad.figures["other_relations"] == []
        assert "does not hold" in bad.text
        assert "the rule gives 15" in bad.text
        assert ("no other declared operation gives the stated answer for "
                "those inputs") in bad.text

    def test_the_tool_names_other_operations_for_a_false_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 8")
        assert result.ok, result.text
        assert result.figures["holds"] is False
        assert result.figures["other_rules"] == ["add"]
        assert result.figures["other_relations"] == ["3 + 5 = 8"]
        assert "add gives 3 + 5 = 8" in result.text

    def test_the_tool_asks_for_a_separating_demonstration_for_a_false_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 8")
        assert result.ok, result.text
        assert result.figures["holds"] is False
        assert result.figures["separating"] == [
            "add: 1, 1 (multiply gives 1, add gives 2)"]
        assert ("ask for a demonstration with input 1, 1 (multiply gives 1, "
                "add gives 2) to separate multiply from add") in result.text

    def test_the_tool_reports_separating_probes_in_a_multi_check_call(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? "
            "3, 5 -> 8 ; 3, 5 -> 14 ; 3, 5 -> 15")
        assert result.ok, result.text
        assert result.figures["separating"] == []
        assert [item["separating"] for item in result.figures["checks"]] == [
            ["add: 1, 1 (multiply gives 1, add gives 2)"], [], []]
        assert result.text.count(
            "ask for a demonstration with input 1, 1") == 1

    def test_the_tool_has_no_separating_probe_when_no_other_fits(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 14")
        assert result.ok, result.text
        assert result.figures["holds"] is False
        assert result.figures["separating"] == []
        assert "ask for a demonstration" not in result.text

    def test_the_tool_reports_other_operations_in_a_multi_check_call(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? "
            "3, 5 -> 8 ; 3, 5 -> 14 ; 3, 5 -> 15")
        assert result.ok, result.text
        assert result.figures["checked"] == 3
        assert result.figures["failed"] == 2
        assert result.figures["other_rules"] == []
        assert [item["other_rules"] for item in result.figures["checks"]] == [
            ["add"], [], []]
        assert [item["other_relations"]
                for item in result.figures["checks"]] == [["3 + 5 = 8"], [], []]
        assert "add gives 3 + 5 = 8" in result.text

    def test_english_opening_reaches_a_check_question(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 15"
        assert tb.phrase_tool(
            f"read the rule from the worked demonstrations {arg}"
        ) == f"tool rule demos {arg}"

    def test_the_tool_checks_several_proposed_answers_in_one_call(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> ? ; 4, 5 -> 20 ? "
            "3, 5 -> 15 ; 3, 6 -> 17 ; 2, 3 -> 6")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["holds"] is False
        assert result.figures["checked"] == 3
        assert result.figures["held"] == 2
        assert result.figures["failed"] == 1
        assert result.figures["checks"] == [
            {"proposed": "3, 5 -> 15", "holds": True, "stated": "15",
             "answer": "15", "relation": "3 * 5 = 15",
             "other_rules": [], "other_relations": [],
             "separating": []},
            {"proposed": "3, 6 -> 17", "holds": False, "stated": "17",
             "answer": "18", "relation": "3 * 6 = 18",
             "other_rules": [], "other_relations": [],
             "separating": []},
            {"proposed": "2, 3 -> 6", "holds": True, "stated": "6",
             "answer": "6", "relation": "2 * 3 = 6",
             "other_rules": [], "other_relations": [],
             "separating": []}]
        assert result.figures["filled"] == ["2, 3 -> 6"]
        assert ("under multiply, 2 of 3 proposed answers hold") in result.text
        assert "does not hold" in result.text
        assert "filled 2, 3 -> ? as 2, 3 -> 6" in result.text

    def test_the_tool_reports_all_good_proposals_as_holding(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 15 ; 4, 5 -> 20")
        assert result.ok, result.text
        assert result.figures["holds"] is True
        assert result.figures["checked"] == 2
        assert result.figures["held"] == 2
        assert result.figures["failed"] == 0
        assert "under multiply, 2 of 2 proposed answers hold" in result.text

    def test_english_opening_reaches_several_check_questions(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5 -> 15 ; 4, 5 -> 20"
        assert tb.phrase_tool(
            f"read the rule from the worked demonstrations {arg}"
        ) == f"tool rule demos {arg}"

    def test_english_openings_reach_the_tool(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
        for phrase in (
                f"read the rule from the worked demonstrations {arg}",
                f"what is the rule of the worked demonstrations {arg}",
                f"apply the rule from the demonstrations {arg}",
                f"rule demos {arg}"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {arg}"

    def test_the_tool_closes_the_ask_loop_with_supplied_answers(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 2 -> 4 ? 3, 3 ! 1")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["answer"] == "9"
        assert result.figures["rounds"] == 1
        assert result.figures["asked"] == ["1, 1 -> 1"]
        assert result.figures["fed"] == ["1, 1 -> 1"]
        assert result.figures["budget"] == 1
        assert result.figures["stopped"] == "unique"
        assert result.figures["budget_exhausted"] is False
        assert "asked 1, 1 -> 1 and fed in" in result.text
        assert "(from 2 demonstrations)" in result.text

    def test_the_tool_closes_a_two_round_ask_loop(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 0, 0 -> 0 ? 5, 5 ! 1 ; 3/2")
        assert result.ok, result.text
        assert result.figures["rule"] == "average"
        assert result.figures["answer"] == "5"
        assert result.figures["rounds"] == 2
        assert result.figures["asked"] == ["1, 1 -> 1", "1, 2 -> 3/2"]
        assert result.figures["fed"] == ["1, 1 -> 1", "1, 2 -> 3/2"]
        assert result.figures["budget"] == 2
        assert result.figures["stopped"] == "unique"
        assert "asked 1, 1 -> 1; 1, 2 -> 3/2 and fed in" in result.text

    def test_the_tool_reports_an_exhausted_ask_budget(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 0, 0 -> 0 ? 5, 5 ! 1")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert result.figures["tied"] == ["multiply", "average"]
        assert result.figures["rounds"] == 1
        assert result.figures["asked"] == ["1, 1 -> 1"]
        assert result.figures["budget"] == 1
        assert result.figures["stopped"] == "budget"
        assert result.figures["budget_exhausted"] is True
        assert "budget of 1 runs out with the rule still not unique" in result.text
        assert "ask for a demonstration with input 1, 2" in result.text

    def test_english_opening_reaches_the_ask_loop(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 2 -> 4 ? 3, 3 ! 1"
        assert tb.phrase_tool(
            f"read the rule from the worked demonstrations {arg}"
        ) == f"tool rule demos {arg}"

    def test_the_tool_reports_a_minimal_tree_for_a_tie(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 0, 0 -> 0 ? 5, 5")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert result.figures["ask_for_input"] == "1, 1"
        assert result.figures["tree_depth"] == 1
        assert result.figures["tree_questions"] == 1
        assert result.figures["tree"] == [
            "1, 2: add gives 3, subtract gives -1, reverse subtract gives 1, "
            "multiply gives 2, average gives 3/2"]
        assert "a minimal decision tree settles the tie in at most 1" in result.text

    def test_the_tool_reports_the_tree_for_a_two_rule_tie(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 2 -> 4 ? 3, 3")
        assert not result.ok
        assert result.figures["tree_depth"] == 1
        assert result.figures["tree"] == ["1, 1: add gives 2, multiply gives 1"]

    def test_the_tool_reports_no_tree_when_the_rule_is_unique(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5")
        assert result.ok
        assert result.figures["tree_depth"] == 0
        assert result.figures["tree_questions"] == 0
        assert result.figures["tree"] == []

    def test_the_tool_reads_a_compound_rule(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 9 ; 4, 5 -> 25 ? 6, 7")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply then add"
        assert result.figures["says"] == "(a * b) + b"
        assert result.figures["answer"] == "49"
        assert "(6 * 7) + 7 = 49" in result.text

    def test_the_tool_checks_and_solves_a_compound_rule(self):
        from glm_universal.runtime import toolbox as tb
        checked = tb.run_tool(
            "tool rule demos 2, 3 -> 9 ; 4, 5 -> 25 ? 6, 7 -> 49")
        assert checked.ok, checked.text
        assert checked.figures["rule"] == "multiply then add"
        assert checked.figures["holds"] is True
        solved = tb.run_tool(
            "tool rule demos 2, 3 -> 9 ; 4, 5 -> 25 ? ?, 3 -> 9")
        assert solved.ok, solved.text
        assert solved.figures["missing"] == "a"
        assert solved.figures["answer"] == "2"
        assert solved.figures["relation"] == "(2 * 3) + 3 = 9"
        refused = tb.run_tool(
            "tool rule demos 2, 3 -> 9 ; 4, 5 -> 25 ? 2, ? -> 9")
        assert not refused.ok
        assert refused.figures["precondition"] == "data"
        assert refused.figures["rule"] == "multiply then add"
        assert "does not solve for the second operand" in refused.text

    def test_the_tool_reports_compound_ambiguity_and_its_tree(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 3/5 ; 4, 5 -> 5/9 ? 1, 2")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert result.figures["tied"] == [
            "add then reverse divide", "harmonic mean then reverse subtract"]
        assert result.figures["ask_for_input"] == "1, 1"
        assert result.figures["tree_depth"] == 1
        assert result.figures["tree"] == [
            "1, 1: add then reverse divide gives 1/2, "
            "harmonic mean then reverse subtract gives 0"]
        assert "more than one declared rule fits" in result.text

    def test_the_tool_names_other_operation_for_a_false_compound_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 9 ; 4, 5 -> 25 ? 6, 7 -> 13")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply then add"
        assert result.figures["holds"] is False
        assert result.figures["other_rules"] == ["add"]
        assert result.figures["separating"] == [
            "add: 1, 2 (multiply then add gives 4, add gives 3)"]
        assert "add gives 6 + 7 = 13" in result.text

    def test_the_tool_reads_an_affine_rule(self):
        from glm_universal.runtime import toolbox as tb
        usage = tb.run_tool("tool rule demos")
        assert usage.ok and "p * a + q * b" in usage.text
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 7 ; 4, 5 -> 13 ? 6, 7")
        assert result.ok, result.text
        assert result.figures["rule"] == "affine(2, 1)"
        assert result.figures["says"] == "2 * a + 1 * b"
        assert result.figures["p"] == "2" and result.figures["q"] == "1"
        assert result.figures["answer"] == "19"
        assert "2 * 6 + 1 * 7 = 19" in result.text

    def test_the_tool_solves_and_checks_an_affine_rule(self):
        from glm_universal.runtime import toolbox as tb
        checked = tb.run_tool(
            "tool rule demos 2, 3 -> 7 ; 4, 5 -> 13 ? 6, 7 -> 19")
        assert checked.ok, checked.text
        assert checked.figures["rule"] == "affine(2, 1)"
        assert checked.figures["holds"] is True
        solved = tb.run_tool(
            "tool rule demos 2, 3 -> 7 ; 4, 5 -> 13 ? ?, 5 -> 17")
        assert solved.ok, solved.text
        assert solved.figures["missing"] == "a"
        assert solved.figures["answer"] == "6"
        assert solved.figures["relation"] == "2 * 6 + 1 * 5 = 17"

    def test_the_tool_names_add_for_a_false_affine_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 7 ; 4, 5 -> 13 ? 6, 7 -> 13")
        assert result.ok, result.text
        assert result.figures["rule"] == "affine(2, 1)"
        assert result.figures["holds"] is False
        assert result.figures["other_rules"] == ["add"]
        assert result.figures["separating"] == [
            "add: 1, 1 (affine(2, 1) gives 3, add gives 2)"]

    def test_the_tool_refuses_an_undetermined_affine_rule(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 20 ; 4, 6 -> 40 ? 1, 2")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["p"] == "" and result.figures["q"] == ""
        assert "not determined uniquely" in result.text

    def test_the_tool_reports_a_contradiction(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 2, 3 -> 7 ? 1, 2")
        assert not result.ok
        assert result.figures["precondition"] == "contradiction"
        assert result.figures["rule"] == "" and result.figures["answer"] == ""
        assert result.figures["contradiction_input"] == "2, 3"
        assert result.figures["contradiction_answers"] == ["6", "7"]
        assert result.figures["contradictions"] == ["2, 3: 6, 7"]
        assert "contradict each other" in result.text
        assert "input 2, 3 has 2 different stated answers" in result.text
        assert "no rule is read" in result.text

    def test_the_tool_reports_two_contradictions(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 2, 3 -> 7 ; 4, 5 -> 20 ; "
            "4, 5 -> 21 ? 1, 2")
        assert not result.ok
        assert result.figures["precondition"] == "contradiction"
        assert result.figures["contradiction_input"] == "2, 3"
        assert result.figures["contradiction_answers"] == ["6", "7"]
        assert result.figures["contradictions"] == [
            "2, 3: 6, 7", "4, 5: 20, 21"]
        assert "contradict each other at 2 inputs" in result.text
        assert "input 4, 5 has 2 different stated answers, 20, 21" in result.text

    def test_the_tool_accepts_repeated_identical_demonstrations(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 2, 3 -> 6 ? 3, 5")
        assert result.ok, result.text
        assert result.figures["rule"] == "multiply"
        assert result.figures["answer"] == "15"
        assert result.figures["contradiction_input"] == ""
        assert result.figures["contradiction_answers"] == []
        assert result.figures["contradictions"] == []

    def test_the_tool_reports_a_contradiction_before_reading_a_rule(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 7 ; 2, 3 -> 13 ? 1, 2")
        assert not result.ok
        assert result.figures["precondition"] == "contradiction"
        assert result.figures["rule"] == ""
        assert result.figures["contradiction_answers"] == ["7", "13"]
        assert "contradict each other" in result.text

    def test_the_tool_usage_lists_the_hypothesis_form(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos")
        assert result.ok
        assert "hypothesis" in result.text
        assert "hypothesis multiply : 2, 3 -> 6 ; 4, 5 -> 21" in result.text

    def test_the_tool_tests_a_holding_hypothesis(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos hypothesis multiply : 2, 3 -> 6 ; 4, 5 -> 20")
        assert result.ok, result.text
        assert result.figures["hypothesis"] == "multiply"
        assert result.figures["rule"] == "multiply"
        assert result.figures["says"] == "a * b"
        assert result.figures["holds"] is True
        assert result.figures["checked"] == 2
        assert result.figures["held"] == 2 and result.figures["failed"] == 0
        assert result.figures["failure"] == ""
        assert result.figures["failure_answer"] == ""
        assert "holds on every one of the 2 demonstrations" in result.text

    def test_the_tool_tests_a_failing_hypothesis(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos hypothesis multiply : 2, 3 -> 6 ; 4, 5 -> 21")
        assert result.ok, result.text
        assert result.figures["hypothesis"] == "multiply"
        assert result.figures["rule"] == ""
        assert result.figures["holds"] is False
        assert result.figures["checked"] == 2
        assert result.figures["held"] == 1 and result.figures["failed"] == 1
        assert result.figures["failure"] == "4, 5 -> 21"
        assert result.figures["failure_stated"] == "21"
        assert result.figures["failure_answer"] == "20"
        assert result.figures["failure_relation"] == "4 * 5 = 20"
        assert "does not hold" in result.text
        assert "first fails on '4, 5 -> 21'" in result.text

    def test_the_tool_tests_compound_and_affine_hypotheses(self):
        from glm_universal.runtime import toolbox as tb
        compound = tb.run_tool(
            "tool rule demos hypothesis multiply then add : "
            "2, 3 -> 9 ; 4, 5 -> 25")
        assert compound.ok, compound.text
        assert compound.figures["hypothesis"] == "multiply then add"
        assert compound.figures["says"] == "(a * b) + b"
        assert compound.figures["holds"] is True
        affine = tb.run_tool(
            "tool rule demos hypothesis affine(2, 1) : 2, 3 -> 7 ; 4, 5 -> 14")
        assert affine.ok, affine.text
        assert affine.figures["hypothesis"] == "affine(2, 1)"
        assert affine.figures["p"] == "2" and affine.figures["q"] == "1"
        assert affine.figures["holds"] is False
        assert affine.figures["failure"] == "4, 5 -> 14"
        assert affine.figures["failure_answer"] == "13"
        assert affine.figures["failure_relation"] == "2 * 4 + 1 * 5 = 13"

    def test_the_tool_refuses_a_bad_hypothesis_request(self):
        from glm_universal.runtime import toolbox as tb
        no_colon = tb.run_tool("tool rule demos hypothesis multiply")
        assert not no_colon.ok
        assert no_colon.figures["precondition"] == "data"
        assert "give a named rule, then ':' and the demonstrations" \
            in no_colon.text
        unknown = tb.run_tool(
            "tool rule demos hypothesis cube root : 2, 3 -> 6")
        assert not unknown.ok
        assert unknown.figures["precondition"] == "data"
        assert unknown.figures["hypothesis"] == "cube root"
        assert unknown.figures["holds"] is None
        assert unknown.figures["failure"] == ""
        assert "is not a declared operation, a compound rule, an " \
            "affine rule or a unary operation" in unknown.text

    def test_the_tool_lists_and_reads_unary_operations(self):
        from glm_universal.runtime import toolbox as tb
        usage = tb.run_tool("tool rule demos")
        assert usage.ok
        assert usage.figures["unary_operations"] == 8
        assert usage.figures["unary_names"] == [
            "double", "halve", "square", "cube", "negate", "reciprocal",
            "add one", "subtract one"]
        assert "unary operations: 8" in usage.text
        assert "2 -> 4 ; 3 -> 9 ? 5" in usage.text
        reading = tb.run_tool("tool rule demos 2 -> 4 ; 3 -> 9 ? 5")
        assert reading.ok, reading.text
        assert reading.figures["rule"] == "square"
        assert reading.figures["family"] == "unary"
        assert reading.figures["answer"] == "25"
        assert "5 * 5 = 25" in reading.text

    def test_the_tool_checks_a_proposed_unary_answer(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2 -> 4 ; 3 -> 9 ? 4 -> 17")
        assert result.ok, result.text
        assert result.figures["rule"] == "square"
        assert result.figures["holds"] is False
        assert result.figures["stated"] == "17"
        assert result.figures["answer"] == "16"
        assert "does not hold; the rule gives 16" in result.text

    def test_the_tool_reports_a_unary_ambiguity(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 0 -> 0 ? 3")
        assert not result.ok
        assert result.figures["precondition"] == "ambiguity"
        assert "square" in result.figures["tied"]
        assert result.figures["ask_for_input"] == "1"

    def test_the_tool_tests_a_unary_hypothesis(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos hypothesis square : 2 -> 4 ; 3 -> 10")
        assert result.ok, result.text
        assert result.figures["hypothesis"] == "square"
        assert result.figures["family"] == "unary"
        assert result.figures["holds"] is False
        assert result.figures["checked"] == 2
        assert result.figures["held"] == 1 and result.figures["failed"] == 1
        assert result.figures["failure"] == "3 -> 10"
        assert result.figures["failure_answer"] == "9"
        assert result.figures["failure_relation"] == "3 * 3 = 9"

    def test_the_tool_reports_near_miss_ranking_on_a_law_refusal(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 6 ; 4, 5 -> 20 ; 2, 2 -> 5 ? 3, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["near_miss"] == "multiply"
        assert result.figures["near_miss_agrees"] == 2
        assert result.figures["near_miss_disagrees"] == ["2, 2 -> 5"]
        assert result.figures["near_misses"] == ["multiply: 2 of 3"]
        assert "the closest declared operation is multiply" in result.text

    def test_the_tool_reports_a_near_miss_tie_without_naming_one(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool(
            "tool rule demos 2, 3 -> 5 ; 2, 2 -> 4 ; 1, 1 -> 1 ? 4, 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["near_miss"] == ""
        assert result.figures["near_miss_agrees"] == 0
        assert result.figures["near_miss_disagrees"] == []
        assert result.figures["near_misses"][:2] == [
            "add: 2 of 3", "multiply: 2 of 3"]
        assert ("the closest declared operations agree with 2 of 3 "
                "demonstrations: add, multiply") in result.text

    def test_the_tool_reports_a_unary_near_miss_ranking(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 2 -> 4 ; 3 -> 9 ; 4 -> 15 ? 5")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["family"] == "unary"
        assert result.figures["near_miss"] == "square"
        assert result.figures["near_miss_agrees"] == 2
        assert result.figures["near_miss_disagrees"] == ["4 -> 15"]
        assert result.figures["near_misses"] == [
            "square: 2 of 3", "double: 1 of 3"]
        assert "the closest declared unary operation is square" in result.text

    def test_the_tool_reports_no_near_miss_when_none_agrees(self):
        from glm_universal.runtime import toolbox as tb
        result = tb.run_tool("tool rule demos 1, 1 -> 100 ? 2, 2")
        assert not result.ok
        assert result.figures["precondition"] == "law"
        assert result.figures["near_miss"] == ""
        assert result.figures["near_miss_agrees"] == 0
        assert result.figures["near_misses"] == []
        assert "no declared operation agrees with any demonstration" \
            in result.text
        usage = tb.run_tool("tool rule demos")
        assert "ranked by agreement count in `near_misses`" in usage.text


class TestPhrasePaths:
    """Phase 537: more English openings and GLM question paths to the reader."""

    ARG = "2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
    UARG = "2 -> 4 ; 3 -> 9 ? 5"
    GRID = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"

    def test_more_rule_openings_name_examples_and_verbs(self):
        from glm_universal.runtime import toolbox as tb
        for phrase in (
                f"find the rule from the demonstrations {self.ARG}",
                f"find the rule from the examples {self.ARG}",
                f"guess the rule from the examples {self.ARG}",
                f"induce the rule from these examples {self.ARG}",
                f"which rule fits the examples {self.ARG}",
                f"what operation fits the demonstrations {self.ARG}",
                f"what is the rule from these examples {self.ARG}",
                f"use the rule from these examples {self.ARG}"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {self.ARG}"

    def test_the_colour_induce_opening_keeps_grids(self):
        from glm_universal.runtime import toolbox as tb
        assert tb.phrase_tool(f"induce the rule from {self.GRID}") == \
            f"tool induce {self.GRID}"
        assert tb.phrase_tool(f"please infer the rule in {self.GRID}") == \
            f"tool induce {self.GRID}"
        assert tb.phrase_tool(
            f"find the rule from the demonstrations {self.ARG}"
        ) == f"tool rule demos {self.ARG}"

    def test_rule_openings_reach_unary_examples(self):
        from glm_universal.runtime import toolbox as tb
        for phrase in (
                f"what is the rule from the examples {self.UARG}",
                f"guess the rule from the examples {self.UARG}"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {self.UARG}"

    def test_if_given_when_questions_reach_the_rule_reader(self):
        from glm_universal.runtime import toolbox as tb
        for phrase in (
                "what is 3, 5 if 2, 3 -> 6 ; 4, 5 -> 20",
                "what is 3, 5 given 2, 3 -> 6 ; 4, 5 -> 20?",
                "what is 3, 5 when 2, 3 -> 6 ; 4, 5 -> 20"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {self.ARG}"
        assert tb.phrase_tool("what is 5 if 2 -> 4 ; 3 -> 9") == \
            f"tool rule demos {self.UARG}"

    def test_given_from_if_questions_reach_the_rule_reader(self):
        from glm_universal.runtime import toolbox as tb
        for phrase in (
                "given 2, 3 -> 6 ; 4, 5 -> 20, what is 3, 5",
                "from 2, 3 -> 6 ; 4, 5 -> 20 what is 3, 5",
                "if 2, 3 -> 6 ; 4, 5 -> 20, what is 3, 5"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {self.ARG}"

    def test_router_question_path_reaches_the_rule_reader(self):
        from glm_universal.runtime import router
        from glm_universal.runtime.session import GeometricSession
        session = GeometricSession()
        for phrase in (
                f"find the rule from the demonstrations {self.ARG}",
                f"what is the rule from these examples {self.ARG}",
                "what is 3, 5 if 2, 3 -> 6 ; 4, 5 -> 20",
                "given 2, 3 -> 6 ; 4, 5 -> 20, what is 3, 5"):
            routed = router.route(session, phrase)
            assert routed.answered, routed.text
            assert routed.surface == "toolbox"
            assert "the rule is multiply" in routed.text
            assert "15" in routed.text

    def test_router_question_path_reaches_a_unary_rule(self):
        from glm_universal.runtime import router
        from glm_universal.runtime.session import GeometricSession
        routed = router.route(GeometricSession(),
                              "what is 5 if 2 -> 4 ; 3 -> 9")
        assert routed.answered, routed.text
        assert routed.surface == "toolbox"
        assert "the rule is square" in routed.text
        assert "25" in routed.text

    def test_router_fallback_takes_raw_arithmetic_demonstrations(self):
        from glm_universal.runtime import router, toolbox as tb
        from glm_universal.runtime.session import GeometricSession
        assert tb.rule_demo_request(self.ARG) == \
            f"tool rule demos {self.ARG}"
        assert tb.rule_demo_request(self.UARG) == \
            f"tool rule demos {self.UARG}"
        routed = router.route(GeometricSession(), self.ARG)
        assert routed.answered, routed.text
        assert routed.surface == "toolbox"
        assert "the rule is multiply" in routed.text

    def test_rule_demo_request_keeps_grids_and_plain_text_refused(self):
        from glm_universal.runtime import toolbox as tb
        assert tb.rule_demo_request(self.GRID) is None
        assert tb.rule_demo_request(
            "read the rule from the demonstrations") is None
        assert tb.rule_demo_request("move the 3, 1 cell to 4, 2") is None
