"""The four register facts the forty asked for -- answers, sources and refusals.

Created 11 December 2026 (the school round's second target).  The facts are
declared in ``reasoning/science_facts`` and read by the typed planner's
``science-fact`` frame, so a question of one of the four shapes is answered on
the ordinary path.  Two of the four were already held by the tree and are read
from it, not copied; the tests assert that no second copy is made.
"""

from __future__ import annotations

import pytest

from glm_universal.reasoning import science_facts as facts
from glm_universal.runtime.router import ask_routed
from glm_universal.runtime.session import GeometricSession


class TestTheRows:
    def test_the_four_facts_are_declared_once(self):
        assert len(facts.FACTS) == len(facts.KEYS) == 4
        assert len(facts.FACTS_BY_KEY) == 4

    def test_every_row_names_its_source(self):
        for fact in facts.FACTS:
            assert fact.source, f"{fact.id} names no source"

    def test_the_two_held_facts_are_read_and_not_copied(self):
        #  D21: water's formula and force's unit are register rows the tree
        #  keeps, so a fact that reads one of them holds no copy of the value.
        water = facts.FACTS_BY_KEY[("chemical-symbol", "water")]
        unit = facts.FACTS_BY_KEY[("si-unit", "force")]
        assert water.value == "" and unit.value == ""
        assert facts.value(water) == "H2O"
        assert facts.value(unit) == "newton"

    def test_the_two_supplied_facts_hold_their_value_and_condition(self):
        ph = facts.FACTS_BY_KEY[("ph", "pure water")]
        particle = facts.FACTS_BY_KEY[("atomic-number-particle", "")]
        assert ph.value == "7" and ph.condition == "25 degrees celsius"
        assert particle.value == "proton"


class TestTheAnswers:
    @pytest.mark.parametrize("question,expected", [
        ("what is the chemical symbol for water", "H2O"),
        ("what is the pH of pure water at 25 degrees Celsius", "7"),
        ("what is the SI unit of force", "newton"),
        ("which subatomic particle determines the atomic number of an element",
         "proton"),
    ])
    def test_a_fact_answers_its_own_value(self, question, expected):
        got = facts.read(question)
        assert got is not None
        value, answer = facts.answer(*got)
        assert value == expected
        assert expected in answer

    @pytest.mark.parametrize("question,fragment", [
        ("what is the chemical symbol for water", "H2O"),
        ("what is the pH of pure water", "7"),
        ("what is the SI unit of force", "newton"),
        ("which subatomic particle determines the atomic number of an element",
         "proton"),
    ])
    def test_a_fact_answers_on_the_ordinary_path(self, question, fragment):
        answer = ask_routed(GeometricSession(), question)
        assert answer.ok
        assert fragment in (answer.answer or "")

    def test_the_pH_states_the_condition_it_holds_at(self):
        value, answer = facts.answer(*facts.read("what is the pH of pure water"))
        assert value == "7" and "25 degrees celsius" in answer


class TestTheRefusals:
    def test_a_subject_no_row_holds_refuses_and_names_it(self):
        with pytest.raises(facts.FactRefusal) as caught:
            facts.read("what is the chemical symbol for mercury")
        assert "mercury" in str(caught.value)
        assert "one register row would supply it" in str(caught.value)

    def test_a_condition_the_row_does_not_hold_refuses(self):
        with pytest.raises(facts.FactRefusal) as caught:
            facts.read("what is the pH of pure water at 40 degrees Celsius")
        assert "40 degrees celsius" in str(caught.value)

    def test_a_question_outside_the_four_shapes_reads_as_nothing(self):
        assert facts.read("what is the speed of light") is None
        assert facts.read("what is the modulus of 3+4i") is None
        assert facts.read("") is None

    def test_a_subject_the_rows_do_not_hold_refuses_even_when_it_is_wider(self):
        #  The shape reads the whole of `force in cooking` as its subject, and
        #  no row holds it: the refusal names what it read rather than
        #  answering the part it recognised.
        with pytest.raises(facts.FactRefusal) as caught:
            facts.read("what is the SI unit of force in cooking")
        assert "force in cooking" in str(caught.value)

    def test_a_subject_no_row_holds_refuses_on_the_ordinary_path(self):
        answer = ask_routed(GeometricSession(),
                            "what is the chemical symbol for mercury")
        assert not answer.ok
        said = f"{getattr(answer, 'error', '') or ''} {answer.answer or ''}"
        assert "mercury" in said


class TestTheWiring:
    def test_the_planner_holds_the_frame(self):
        from glm_universal.runtime import semantic_plan as sp
        assert "science-fact" in [name for name, _frame in sp.FRAMES]
