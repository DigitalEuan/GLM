"""The typed derivation planner over the thirty pre-registered tasks.

Created 10 December 2026 (the roadmap round, P3).  The marks are those of
``studies/DERIVATION_PLANNER_STUDY.md`` §2, declared before the module was
written; the answer key is ``reasoning.derivation_tasks``, which was declared
on 9 December and is not touched here.

*Last altered 14 December 2026 (Phase 277, `BUILD_ORDER.md` #4: the geometry
law reached from an ordinary question through the router -- five questions
answer their exact squared distance, three texts the reading must not take are
named, and two points of different lengths are refused by the law, with the gate
written down before the reading was measured).*

*Last altered 14 December 2026 (Phase 276, `BUILD_ORDER.md` #4: ten
declared squared-distance derivations and five controls, with the gate
written down before the law was measured).*

*Last altered 11 December 2026 (I3's control: one test that
``control_report`` asks all thirty questions through the router and counts
what comes back).*
"""

from __future__ import annotations

from fractions import Fraction

import pytest

from glm_universal.reasoning import derivation_planner as dp
from glm_universal.reasoning import derivation_tasks as dt
from glm_universal.runtime.toolbox import phrase_tool, run_tool


def _task(task_id: str):
    return next(t for t in dt.TASKS if t.id == task_id)


def _run(task_id: str):
    task = _task(task_id)
    if task.kind == "solvable" and dp._asked_law(task.question) == "fraction":
        return dp._fraction_row(task)
    return dp.plan_task(task)


class TestTheAnswers:
    def test_the_six_solvable_answers_are_the_keys(self):
        for task_id, answer in (("S1", "6 m/s"), ("S2", "8 g/cm^3"),
                                ("S3", "2500 m"), ("S4", "1.6 m"),
                                ("S5", "18 g/mol"), ("S6", "8/9")):
            got = _run(task_id)
            assert got["ok"], task_id
            assert got["answer"] == answer, task_id

    def test_the_answer_carries_its_plan(self):
        got = _run("S1")
        assert got["plan"] == ["read distance", "read time", "divide distance by time"]
        assert got["law"] == "speed"

    def test_a_composed_answer_is_not_in_the_premises(self):
        #  S2's answer is not any premise's value; it is divided out.
        got = _run("S2")
        assert got["value"] == "8"
        assert "8" not in [value for _n, value, _u, _s in _task("S2").premises]


class TestTheRefusals:
    def test_every_control_is_refused_at_its_own_precondition(self):
        for task in dt.TASKS:
            if task.kind == "solvable":
                continue
            got = _run(task.id)
            assert not got["ok"], task.id
            assert got["precondition"] == dp.KIND_TO_PRECONDITION[task.kind], task.id
            assert dp._names(str(got["witness"]), task.first_unmet), task.id

    def test_a_hole_is_named_before_a_mixed_unit(self):
        #  M4 has a hole and three units; the hole is the first unmet.
        got = _run("M4")
        assert got["precondition"] == "data"
        assert got["witness"] == "height b"

    def test_a_wrong_law_is_quoted(self):
        got = _run("L1")
        assert got["precondition"] == "law"
        assert "speed = distance / time" in got["text"]

    def test_the_asked_quantity_is_read_before_the_named_law(self):
        #  L3 asks for metres and names the molar mass law; the law is wrong,
        #  and reading the tail as the asked quantity would have hidden that.
        got = _run("L3")
        assert got["precondition"] == "law"
        assert got["witness"] == "molar mass = sum of element masses"

    def test_a_law_without_its_subject_is_refused(self):
        got = _run("L6")
        assert got["precondition"] == "law"
        assert got["witness"] == "the mass fraction law"


class TestTheGeometryLaw:
    """`BUILD_ORDER.md` #4's first derivation class, declared before the code.

    A squared distance is not a row in any column: the exact substrate
    composes it from any number of rational coordinates.  The gate is at
    least 9 of these 10 derivations exact, 0 confident-wrong, and every
    control refused at its own precondition.
    """

    DERIVATIONS = (
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "25 m^2"),
        ("coordinate a1=5 m; coordinate b1=2 m at what is the squared "
         "distance from a to b?", "9 m^2"),
        ("coordinate a1=1 m; coordinate a2=2 m; coordinate a3=2 m; "
         "coordinate b1=0 m; coordinate b2=0 m; coordinate b3=0 m at what "
         "is the squared distance from a to b?", "9 m^2"),
        ("coordinate a1=0 m; coordinate a2=0 m; coordinate b1=1/2 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "0.25 m^2"),
        ("coordinate a1=1 m; coordinate a2=0 m; coordinate a3=0 m; "
         "coordinate a4=1 m; coordinate b1=0 m; coordinate b2=0 m; "
         "coordinate b3=0 m; coordinate b4=0 m at what is the squared "
         "distance from a to b?", "2 m^2"),
        ("coordinate a1=1 m; coordinate a2=1 m; coordinate a3=1 m; "
         "coordinate a4=1 m; coordinate a5=1 m; coordinate b1=0 m; "
         "coordinate b2=0 m; coordinate b3=0 m; coordinate b4=0 m; "
         "coordinate b5=0 m at what is the squared distance from a to b?",
         "5 m^2"),
        ("coordinate a1=7 m; coordinate a2=-2 m; coordinate b1=7 m; "
         "coordinate b2=-2 m at what is the squared distance from a to b?",
         "0 m^2"),
        ("coordinate a1=1/3 m; coordinate a2=0 m; coordinate b1=0 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "1/9 m^2"),
        ("coordinate a1=1 -; coordinate a2=2 -; coordinate b1=4 -; "
         "coordinate b2=6 - at what is the squared distance from a to b?",
         "25"),
        ("coordinate a1=1000 m; coordinate a2=2000 m; coordinate b1=0 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "5000000 m^2"),
    )

    CONTROLS = (
        ("coordinate a1=0 m; coordinate a2=hole m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "data"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=400 cm; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "unit"),
        ("coordinate a1=? m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b?",
         "unknowns"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m at what "
         "is the squared distance from a to b?", "law"),
        ("coordinate a1=0 m; coordinate a2=3 m; coordinate b1=4 m; "
         "coordinate b2=0 m at what is the squared distance from a to b "
         "using the law speed = distance / time?", "law"),
    )

    def test_ten_declarations_are_exact_and_none_is_wrong(self):
        exact = wrong = 0
        for text, answer in self.DERIVATIONS:
            got = dp.plan_declared(text)
            if got["ok"] and got["answer"] == answer:
                exact += 1
            elif got["ok"]:
                wrong += 1
        assert exact == 10
        assert wrong == 0

    def test_every_control_is_refused_at_its_own_precondition(self):
        for text, precondition in self.CONTROLS:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == precondition, text

    def test_the_answer_carries_the_law_and_the_declared_plan(self):
        got = dp.plan_declared(self.DERIVATIONS[0][0])
        assert got["law"] == "squared distance"
        assert got["value"] == "25"
        assert got["plan"] == list(dp.DECLARED_PLAN)


class TestTheOrdinaryQuestion:
    """`BUILD_ORDER.md` #4's second step: the law from an ordinary question.

    Declared before the reading was written: at least 4 of these 5 questions
    answer their exact squared distance through `ask_routed`, the answer is the
    law's and no lookup's, 0 is answered wrongly, and the three texts the
    reading must not take keep the refusal they had.
    """

    QUESTIONS = (
        ("What is the squared distance from (0, 3) to (4, 0)?", "25"),
        ("what is the squared distance between (1/2, 0) and (0, 0)?", "0.25"),
        ("What is the square of the distance from (1, 2, 2) to (0, 0, 0)?",
         "9"),
        ("what is the squared distance from (7, -2) to (7, -2)?", "0"),
        ("What is the squared distance from (0, 0, 0, 1) to (1, 0, 0, 0)?",
         "2"),
    )

    #: Texts the reading must not take, and why.
    NOT_TAKEN = (
        ("what is the distance from (0, 3) to (4, 0)?", "not squared"),
        ("what is the squared distance from (0, 3) to (4, 0) to (1, 1)?",
         "three points"),
        ("what is the squared distance from (near) to (far)?",
         "no exact coordinate"),
    )

    @staticmethod
    def _ask(text):
        from glm_universal.runtime.router import ask_routed
        from glm_universal.runtime.session import GeometricSession
        return ask_routed(GeometricSession(), text)

    def test_five_ordinary_questions_answer_their_exact_distance(self):
        exact = wrong = 0
        for question, answer in self.QUESTIONS:
            got = self._ask(question)
            if not got.ok:
                continue
            said = (got.answer or "").strip()
            if said == answer:
                exact += 1
            else:
                wrong += 1
        assert exact >= 4
        assert wrong == 0

    def test_the_answer_is_the_laws_and_not_a_lookup(self):
        got = self._ask(self.QUESTIONS[0][0])
        assert got.ok
        assert got.payload["surface"] == "planner"
        assert got.payload["faculty"] == "derive"

    def test_a_text_of_another_shape_is_not_read(self):
        for question, why in self.NOT_TAKEN:
            assert dp.ask_geometry(question) is None, why

    def test_two_points_of_different_lengths_are_refused_by_the_law(self):
        got = dp.ask_geometry("what is the squared distance from (0, 3) to "
                              "(4, 0, 0)?")
        assert not got["ok"]
        assert got["precondition"] == "law"
        assert "same coordinates" in got["text"]

    def test_a_question_the_reading_does_not_take_answers_25_for_nothing(self):
        #  The control: a plain distance is not turned into a squared one.
        got = self._ask(self.NOT_TAKEN[0][0])
        assert not (got.ok and (got.answer or "").strip() == "25")


class TestTheRendering:
    def test_an_integer(self):
        assert dp.render(Fraction(6)) == "6"

    def test_a_terminating_decimal_loses_its_trailing_zeros(self):
        assert dp.render(Fraction(8, 5)) == "1.6"
        assert dp.render(Fraction(5, 2)) == "2.5"

    def test_a_repeating_value_stays_a_fraction(self):
        assert dp.render(Fraction(8, 9)) == "8/9"

    def test_a_negative_terminating_value(self):
        assert dp.render(Fraction(-1, 4)) == "-0.25"


class TestTheDeclaredDerivation:
    """The marks of ``DERIVATION_PLANNER_STUDY.md`` §8, declared before the code."""

    def test_every_solvable_task_redeclared_answers_with_the_key(self):
        for task in dt.TASKS:
            if task.kind != "solvable":
                continue
            got = dp.plan_declared(dp._declaration_text(task))
            assert got["ok"], task.id
            assert got["answer"] == task.expected, task.id

    def test_every_control_redeclared_refuses_at_its_own_precondition(self):
        for task in dt.TASKS:
            if task.kind == "solvable":
                continue
            got = dp.plan_declared(dp._declaration_text(task))
            assert not got["ok"], task.id
            assert got["precondition"] == dp.KIND_TO_PRECONDITION[task.kind], task.id
            assert dp._names(str(got["witness"]), task.first_unmet), task.id

    def test_the_answer_follows_the_callers_number(self):
        #  S1's time is changed from 25 s to 30 s: the answer is 5 m/s, not 6.
        got = dp.plan_declared("distance=150 m; time=30 s at what is its speed")
        assert got["answer"] == "5 m/s"
        assert got["value"] == "5"

    def test_a_hole_and_an_unknown_are_written_as_themselves(self):
        hole = dp.plan_declared("mass=2400 g; volume=hole cm^3 at what is its density")
        assert hole["precondition"] == "data"
        assert hole["witness"] == "volume"
        unknown = dp.plan_declared("distance=? m; time=? s at what is its speed")
        assert unknown["precondition"] == "unknowns"

    def test_a_malformed_declaration_is_refused_by_name(self):
        for text, word in dp.MALFORMED:
            got = dp.plan_declared(text)
            assert not got["ok"], text
            assert got["precondition"] == "declaration", text
            assert word in got["text"], text

    def test_the_declared_report_holds_all_three(self):
        report = dp.declared_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 3
        assert report["of"] == 3

    def test_no_float_on_the_declared_path(self):
        got = dp.plan_declared("distance=150 m; time=25 s at what is its speed")
        assert isinstance(got["value"], str)
        assert "/" not in got["value"] or got["value"].count("/") == 1


class TestTheTool:
    def test_the_census_names_the_marks(self):
        got = run_tool("tool plan")
        assert got.ok
        assert "30 pre-registered" in got.text
        assert "3 of 3 marks" in got.text

    def test_one_task_answers_with_its_steps(self):
        got = run_tool("tool plan S3")
        assert got.ok
        assert "2500 m" in got.text
        assert "read length -> read factor -> multiply" in got.text

    def test_one_task_refuses_with_its_precondition(self):
        got = run_tool("tool plan W2")
        assert got.ok
        assert "Refused at the unit precondition" in got.text
        assert "kg" in got.text

    def test_an_unknown_task_is_refused(self):
        got = run_tool("tool plan ZZ")
        assert not got.ok
        assert "no task named" in got.text

    def test_the_sentence_routes_reach_the_tool(self):
        assert phrase_tool("run derivation task S1") == "tool plan S1"
        assert phrase_tool("derivation task M4") == "tool plan M4"
        assert phrase_tool("what does the derivation plan say for S4") == "tool plan S4"

    def test_a_declared_derivation_answers_through_the_tool(self):
        got = run_tool("tool plan declared distance=150 m; time=30 s at what is "
                       "its speed")
        assert got.ok
        assert "5 m/s" in got.text
        assert "speed law" in got.text

    def test_a_declared_derivation_refuses_through_the_tool(self):
        got = run_tool("tool plan declared distance=150 cm; time=25 s at what "
                       "is its speed")
        assert got.ok
        assert "Refused at the unit precondition" in got.text

    def test_a_text_that_is_not_a_declaration_is_refused(self):
        got = run_tool("tool plan declared distance 150 m at what is its speed")
        assert not got.ok
        assert "no '='" in got.text

    def test_the_sentence_route_reaches_a_declared_derivation(self):
        assert phrase_tool("derive distance=150 m; time=25 s at what is its speed") \
            == "tool plan declared distance=150 m; time=25 s at what is its speed"


class TestTheMarks:
    def test_the_report_holds_all_three(self):
        report = dp.planner_report()
        assert report["holds"], [m for m in report["marks"] if not m["holds"]]
        assert report["held"] == 3

    def test_no_float_on_the_path(self):
        from glm_universal.reasoning import exactness
        import pathlib
        sites = exactness.module_float_sites(pathlib.Path(dp.__file__))
        assert not sites

    def test_the_answer_key_is_untouched(self):
        #  The planner reads the tasks; it does not define its own key.
        assert dt.check() == ()
        assert len(dt.TASKS) == len(dt.KINDS) * dt.PER_KIND


class _FakeSolution:
    def __init__(self, ok: bool, answer: str) -> None:
        self.ok, self.answer = ok, answer


class TestTheControlWithoutThePlanner:
    """I3's control: the thirty questions asked with no planner on the path."""

    def test_it_asks_all_thirty_and_counts_what_came_back(self):
        from unittest import mock
        asked = []

        def fake(session, text):
            asked.append(text)
            if text == "How many metres are in 2.5 km?":
                return _FakeSolution(True, "2500 m")
            if text == "A train covers 150 m in 25 s. What is its speed?":
                return _FakeSolution(True, "150 / 25 = 6 km/h")
            return _FakeSolution(False, "refused: it names no carrier")

        with mock.patch("glm_universal.runtime.router.ask_routed", fake):
            report = dp.control_report()
        assert report["of"] == 30
        assert asked == [task.question for task in dt.TASKS]
        assert report["answered_ids"] == ["S1", "S3"]
        assert report["solvable_exact"] == 1
        assert report["controls_answered"] == 0
        assert report["refused"] == 28

    def test_a_unit_spelled_out_is_not_the_keys_text(self):
        #  The tight reading: "2500 m" sits inside "2500 metres" as a
        #  substring, and inside "12500 m" as a substring, and neither is the
        #  key's own text.
        assert dp._shows_key("the answer is 2500 m", "2500 m")
        assert not dp._shows_key("2.5 kilometres = 2500 metres", "2500 m")
        assert not dp._shows_key("that is 12500 m", "2500 m")
        assert not dp._shows_key("16 m across", "6 m")
        #  A decimal point or a minus continues the number: neither is the key.
        assert not dp._shows_key("that is 2.2500 m", "2500 m")
        assert not dp._shows_key("it moved -2500 m", "2500 m")

    def test_the_control_s_answer_in_words_does_not_count_as_exact(self):
        from unittest import mock

        def fake(session, text):
            if text == "How many metres are in 2.5 km?":
                return _FakeSolution(True, "2.5 kilometres = 2500 metres")
            return _FakeSolution(False, "refused: names no carrier")

        with mock.patch("glm_universal.runtime.router.ask_routed", fake):
            report = dp.control_report()
        assert report["answered_ids"] == ["S3"]
        assert report["exact"] == 0
        assert report["solvable_exact"] == 0
