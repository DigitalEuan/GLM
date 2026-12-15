"""The forty school questions -- the list, the verdicts and the needs, pinned.

Created 11 December 2026 (the owner's forty school questions).  The questions
are the file supplied in ``source_material/ToDo/40_questions.txt`` as it stands;
the measurement is ``evaluation/school_forty``; the marks are those of
``studies/SCHOOL_FORTY_STUDY.md`` §2.  Only one case is asked through the routed
path here, so the suite does not pay for all forty.

Last altered 15 December 2026 (the seven open operation cases and the twelve
declared marks).
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.evaluation import school_forty as sf
from glm_universal.integrity import file_digest
from glm_universal.runtime.toolbox import phrase_tool, run_tool


class TestTheList:
    def test_forty_cases_in_number_order(self):
        assert len(sf.CASES) == 40
        assert [c.number for c in sf.CASES] == list(range(1, 41))
        assert len({c.key for c in sf.CASES}) == 40

    def test_every_case_names_a_need_from_the_declared_list(self):
        assert all(c.need in sf.NEEDS for c in sf.CASES)
        #  The four cases that were 'one fact away' answer since 11 December
        #  2026, so their declared need is the operation they were refused for
        #  and no case is declared a fact away any more.
        assert [c.need for c in sf.CASES][:6] == [
            "operation", "wall", "wall", "wall", "operation", "operation"]
        assert "fact" not in [c.need for c in sf.CASES]

    def test_every_case_says_what_it_would_require(self):
        assert all(c.why.strip() for c in sf.CASES)

    def test_the_answer_key_is_the_file_s_own_value(self):
        by_key = {c.key: c for c in sf.CASES}
        assert by_key["school-01"].answer == "B) H2O"
        assert by_key["school-06"].answer == "B) 5"
        assert by_key["school-36"].answer == "A) 50,400"
        assert "h2o" in by_key["school-01"].expect

    def test_the_supplied_file_is_the_one_landed(self):
        from glm_universal.constants import source_material_item
        path = str(source_material_item("40_questions.txt"))
        assert sf.SUPPLIED_DIGEST
        assert file_digest(path) == sf.SUPPLIED_DIGEST

    def test_the_declared_right_keys_are_cases(self):
        keys = {c.key for c in sf.CASES}
        assert len(sf.RIGHT_KEYS) == 25 and len(sf.RIGHT_KEYS_READ) == 26
        assert set(sf.RIGHT_KEYS) <= keys and set(sf.RIGHT_KEYS_READ) <= keys
        assert set(sf.RIGHT_KEYS_READ) - set(sf.RIGHT_KEYS) == {"school-20"}

    def test_the_seven_operation_cases_are_declared(self):
        assert len(sf.OPERATION_KEYS) == 7
        assert set(sf.OPERATION_KEYS) == {
            "school-09", "school-20", "school-24", "school-33",
            "school-34", "school-37", "school-40"}
        assert len(sf.SUPPLIED_OPERATION_KEYS) == 6
        assert "school-20" not in sf.SUPPLIED_OPERATION_KEYS

    def test_the_reading_presentation_is_declared_for_every_case(self):
        assert len(sf.PRESENTED) == 40
        assert [key for key, _text in sf.PRESENTED] == [c.key for c in sf.CASES]
        assert all(text.strip() for _key, text in sf.PRESENTED)

    def test_the_quadratic_is_read_once_the_prose_is_out_of_the_way(self):
        #  `find the roots of the quadratic equation x^2 - 5x + 6 = 0` refuses;
        #  the same question without the four words is answered.  The reading
        #  is the one case the second pass moves.  (11 December 2026)
        assert sf.PRESENTED_BY_KEY["school-20"] == "find the roots of x^2 - 5x + 6 = 0"


class TestTheVerdicts:
    def test_right_needs_the_keys_value_in_the_answer(self):
        case = sf.CASES[0]
        assert sf.score(case, True, "Water is H2O.") == "right"
        assert sf.score(case, True, "Water is HO2.") == "wrong"

    def test_a_refusal_is_a_refusal(self):
        assert sf.score(sf.CASES[0], False, "unsolved: nothing held") == "refused"

    def test_a_false_number_is_wrong(self):
        percent = {c.key: c for c in sf.CASES}["school-08"]
        assert sf.score(percent, True, "25% of 160 is 20") == "wrong"
        assert sf.score(percent, True, "25% of 160 is 40") == "right"

    def test_the_cause_is_read_from_the_refusal_s_own_words(self):
        assert sf.cause("unsolved: resolve: 'x' names no carrier in any "
                        "enabled domain") == "no carrier"
        assert sf.cause("The query was not recognised as any of ['verify']") \
            == "not a route"
        assert sf.cause("refused: UNKNOWN_STEP: the planner does not answer") \
            == "no frame"

    def test_an_unknown_refusal_is_unnamed_and_fails_the_mark(self):
        assert sf.cause("refused: something new") == "unnamed"
        assert sf.cause("") == "unnamed"


class TestTheCounts:
    def test_the_two_passes_are_counted_apart(self):
        rows = [{"key": "a", "verdict": "refused", "need": "wall",
                 "cause": "no carrier", "verdict_presented": "right"},
                {"key": "b", "verdict": "right", "need": "operation",
                 "cause": "", "verdict_presented": "right"}]
        total = sf.tally(rows)
        assert (total["right"], total["read"]["right"]) == (1, 2)
        assert total["read_coverage_text"] == "2/2"
        assert total["moved_keys"] == ["a"]
        assert total["read_wrong_keys"] == []

    def test_counts_add_and_coverage_is_exact(self):
        rows = [{"key": "a", "verdict": "right", "need": "operation"},
                {"key": "b", "verdict": "refused", "need": "wall"},
                {"key": "c", "verdict": "refused", "need": "fact"}]
        total = sf.tally(rows)
        assert total["cases"] == 3 and total["right"] == 1
        assert total["refused"] == 2 and total["wrong"] == 0
        assert total["coverage"] == Fraction(1, 3)
        assert total["coverage_text"] == "1/3"
        assert total["needs"] == {"operation": 1, "fact": 1, "wall": 1}
        assert isinstance(total["coverage"], Fraction)

    def test_the_unnamed_refusals_are_named(self):
        rows = [{"key": "a", "verdict": "refused", "need": "wall",
                 "cause": "unnamed"},
                {"key": "b", "verdict": "refused", "need": "wall",
                 "cause": "no frame"}]
        assert sf.tally(rows)["unnamed_keys"] == ["a"]


class TestTheMarks:
    def test_twelve_marks_are_declared(self):
        assert [mark for mark, _ in sf.MARK_CLAIMS] == [
            "S1", "S2", "S3", "S4", "S5", "S6", "S7", "S8", "S9",
            "S10", "S11", "S12"]

    def test_no_float_is_declared_in_a_case(self):
        for case in sf.CASES:
            assert isinstance(case.number, int)
            assert all(isinstance(fragment, str) for fragment in case.expect)


class TestTheTool:
    def test_one_case_answers_through_the_tool(self):
        result = run_tool("tool school school-06")
        assert result.ok
        assert "school-06" in result.text and "Need: operation" in result.text

    def test_a_case_that_does_not_exist_refuses(self):
        result = run_tool("tool school school-99")
        assert not result.ok and "school-01 to school-40" in result.text

    @pytest.mark.parametrize("text", ["the school questions",
                                      "show the school questions",
                                      "school case school-06",
                                      "work through the school questions"])
    def test_the_english_route_reaches_the_tool(self, text):
        assert phrase_tool(text).startswith("tool school")
