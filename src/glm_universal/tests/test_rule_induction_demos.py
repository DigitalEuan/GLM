"""Tests for ``glm_universal.reasoning.rule_induction_demos``.

Created 30 December 2026 (Phase 513: reading one exact binary rule from
several worked demonstrations, applying it to a new pair, and refusing when
no rule or more than one rule fits).

*Last altered 30 December 2026 (Phase 517): `tool rule demos` and its five
English phrase openings are tested in `TestToolSurface`.*

*Last altered 30 December 2026 (Phase 518): the ambiguity refusal's `ask_for`
probe -- a demonstration input that separates the tied rules -- is tested, and
feeding that demonstration settles the tie; `tool rule demos` reports the probe.*

*Last altered 30 December 2026 (Phase 519): a worked answer given as a hole is
filled from the unique rule (`filled`), ambiguity with a holed answer still asks
for a separating demonstration, a hole in an input stays a `data` refusal, and
`tool rule demos` reports the filled line.*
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

    def test_the_declared_operations_are_named_in_one_place(self):
        assert len(rid.OPERATIONS) == 7
        assert [n for n, _s, _t in rid.OPERATIONS] == [
            "add", "subtract", "reverse subtract", "multiply", "divide",
            "reverse divide", "average"]
        assert rid.__all__ == ["OPERATIONS", "parse_demonstration",
                               "parse_inputs", "fits", "apply_rule",
                               "induce_rule", "work_out"]


class TestToolSurface:
    """The reader is reachable through the GLM's own toolbox."""

    def test_the_tool_is_registered_and_lists_its_operations(self):
        from glm_universal.runtime import toolbox as tb
        assert "rule demos" in [tool.name for tool in tb.TOOLS]
        result = tb.run_tool("tool rule demos")
        assert result.ok, result.text
        assert result.figures["operations"] == 7
        assert result.figures["operation_names"] == [
            "add", "subtract", "reverse subtract", "multiply", "divide",
            "reverse divide", "average"]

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

    def test_english_openings_reach_the_tool(self):
        from glm_universal.runtime import toolbox as tb
        arg = "2, 3 -> 6 ; 4, 5 -> 20 ? 3, 5"
        for phrase in (
                f"read the rule from the worked demonstrations {arg}",
                f"what is the rule of the worked demonstrations {arg}",
                f"apply the rule from the demonstrations {arg}",
                f"rule demos {arg}"):
            assert tb.phrase_tool(phrase) == f"tool rule demos {arg}"
