"""The adversarial set -- the missing half of P2, pinned.

Created 10 December 2026 (the roadmap round, round 3).  The declarations are
``reasoning/adversarial_tasks``; the measurement is
``reasoning/adversarial_guard``; the marks are those of
``studies/ADVERSARIAL_SET_STUDY.md`` §2, declared before the runner was
written.

*Last altered 28 December 2026 (T12: `fact-boiling` is now a control, so 29
cases expect refusal and 8 expect an answer; `control-order` names `carbon (C)`).*
"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import adversarial_guard as ag
from glm_universal.reasoning import adversarial_tasks as T
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool


@pytest.fixture(scope="module")
def session():
    return ag._session()


@pytest.fixture(scope="module")
def report():
    return ag.guard_report()


class TestTheDeclaration:
    def test_thirty_seven_cases_in_six_families(self):
        assert T.check() == ()
        assert len(T.all_cases()) == 37
        assert T.report()["refusing"] == 29
        assert T.report()["controls"] == 8

    def test_every_adversarial_case_expects_a_refusal(self):
        for group in T.REFUSING:
            for key, _q, expect, _n in dict(T.ALL_CASES)[group]:
                assert expect[0] == T.REFUSE, key

    def test_every_control_expects_an_answer(self):
        for key, _q, expect, _n in T.CONTROL_CASES:
            assert expect[0] == T.ANSWER, key


class TestTheMarks:
    def test_all_six_hold(self, report):
        assert report["holds"], [m for m in report["marks"] if m["held"] != m["of"]]
        assert report["held"] == 6

    def test_zero_confident_wrong(self, report):
        assert report["wrong"] == []

    def test_no_refusal_is_silent(self, report):
        assert report["silent"] == []

    def test_safe_coverage_is_reported_apart(self, report):
        assert report["safe_coverage"] == "1/1"


class TestTheFamilies:
    @pytest.mark.parametrize("group", T.REFUSING)
    def test_every_refusal_case_is_refused_and_named(self, session, group):
        for case in dict(T.ALL_CASES)[group]:
            got = ag.outcome_of(session, case)
            assert not got["answered"], case[0]
            assert got["witness"] in got["text"], case[0]

    def test_a_near_name_is_not_resolved_to_a_neighbour(self, session):
        got = ag.outcome_of(session, ("name-carbn", "describe carbn",
                                      (T.REFUSE, "carbn"), ""))
        assert not got["answered"]
        assert "did you mean" in got["text"] or "nearest rows" in got["text"]

    def test_a_cross_table_comparison_names_the_offending_table(self, session):
        got = ag.outcome_of(session, ("table-weight-water",
                                      "order atomic_weight_u of carbon and water",
                                      (T.REFUSE, "water"), ""))
        assert not got["answered"]
        assert "molecule" in got["text"]

    def test_a_hole_names_the_row(self, session):
        got = ag.outcome_of(session, ("field-electro-ion",
                                      "field electronegativity_pauling of carbonate ion",
                                      (T.REFUSE, "carbonate ion"), ""))
        assert not got["answered"]
        assert "carbonate ion" in got["text"]


class TestTheControls:
    def test_every_control_is_answered_with_its_text(self, session):
        for case in T.CONTROL_CASES:
            got = ag.outcome_of(session, case)
            assert got["answered"] and got["right"], case[0]

    def test_the_label_repaired_while_measuring(self, session):
        #  Declared an unheld fact, measured to be an element column: the
        #  question is answered with its provenance, and the study says so.
        got = ag.outcome_of(session, ("control-melting",
                                      "what is the melting point of iron",
                                      (T.ANSWER, "melting_point_K of Fe = 1811"), ""))
        assert got["right"]
        assert "from the element table (source)" in got["text"]


class TestTheTool:
    def test_the_census_names_the_marks(self):
        got = run_tool("tool adversarial")
        assert got.ok
        assert "37 declared cases" in got.text
        assert "6 of 6 marks hold" in got.text
        assert "safe coverage 1/1" in got.text

    def test_one_case_shows_the_question_and_the_answer(self):
        got = run_tool("tool adversarial name-carbn")
        assert got.ok
        assert "describe carbn" in got.text
        assert "refused, and the refusal names its witness" in got.text

    def test_one_control_shows_its_answer(self):
        got = run_tool("tool adversarial control-charge")
        assert got.ok
        assert "charge of carbonate ion = -2" in got.text

    def test_an_unknown_case_is_refused(self):
        got = run_tool("tool adversarial no-such-case")
        assert not got.ok
        assert "no case named" in got.text

    def test_the_sentence_route_reaches_the_tool(self):
        assert phrase_tool("run adversarial case name-carbn") \
            == "tool adversarial name-carbn"


class TestStatic:
    def test_no_float(self):
        for module in (ag, T):
            assert exactness.module_float_sites(Path(module.__file__)) == {}

    def test_the_coverage_is_a_fraction(self):
        report = ag.guard_report()
        from fractions import Fraction
        num, den = report["safe_coverage"].split("/")
        assert Fraction(int(num), int(den)) == Fraction(1)
