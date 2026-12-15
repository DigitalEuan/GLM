"""Tie-forward composition -- the round's marks (`BUILD_ORDER.md` item 5).

Created 15 December 2026.  The declared corpus is
``reasoning/tie_forward_tasks`` (24 dialogues, written before the layer);
the layer is ``reasoning/dialogue_state``; the marks are those of
``studies/TIE_FORWARD_STUDY.md`` §2, declared before the layer was written.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import dialogue_state as ds
from glm_universal.reasoning import exactness
from glm_universal.reasoning import tie_forward as tf
from glm_universal.reasoning import tie_forward_tasks as T
from glm_universal.runtime.conversation import FollowUpError
from glm_universal.runtime.session import GeometricSession
from glm_universal.runtime.toolbox import phrase_tool, run_tool


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def report():
    return tf.tie_forward_report()


class TestTheDeclaration:
    def test_twenty_four_in_four_groups_of_six(self):
        assert T.check() == ()
        assert len(T.all_cases()) == 24
        assert T.report()["groups"] == {g: 6 for g in T.GROUPS}

    def test_the_new_and_guard_groups_are_named(self):
        assert T.NEW_GROUPS == ("many", "each", "present-extremum")
        assert T.GUARD_GROUP == ("guard",)
        assert T.report()["new"] == 18
        assert {"field-absent", "mixed-scale", "not-ordered",
                "number-mismatch"} <= set(T.REASONS)


class TestTheMarks:
    def test_every_mark_holds(self, report):
        assert report["holds"], [
            m for m in report["marks"] if m["held"] != m["of"]]
        assert report["held"] == 4
        assert [m["mark"] for m in report["marks"]] == [
            "T1", "T2", "T3", "T4"]

    def test_no_confident_wrong_or_silent(self, report):
        assert report["wrong"] == []
        assert report["silent"] == []

    def test_the_control_held(self, report):
        c = report["control"]
        assert c["held"], c
        assert c["new_as_declared"] == 0
        assert c["new_cases"] == T.report()["new"] == 18
        assert c["guard_cases"] == 6
        assert c["guard_moved"] == []
        assert c["old_cases"] == 30
        assert (c["old_marks"], c["old_of"]) == (5, 5)
        assert c["old_wrong"] == [] and c["old_silent"] == []


class TestTheSetOperations:
    def test_describe_many_returns_every_row_in_order(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        solution = layer.ask("describe them all")
        assert solution.kind == "describe-many"
        assert tuple(solution.payload["members"]) == T.LEXICON_TIE
        assert layer.states[-1].intent == "describe-many"
        assert layer.states[-1].rows == T.LEXICON_TIE

    def test_field_of_each_keeps_present_and_names_absent(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        solution = layer.ask("field electronegativity_pauling of each of them")
        assert solution.kind == "field-of-each"
        assert tuple(solution.payload["present"]) == (
            ("C", "51/20"), ("Cl", "79/25"))
        assert set(solution.payload["absent"]) == set(
            T.LEXICON_ELECTRONEG_ABSENT)
        assert "C: 51/20" in solution.answer and "Cl: 79/25" in solution.answer
        assert "atom: no electronegativity_pauling" in solution.answer
        assert layer.states[-1].intent == "field-of-each"

    def test_field_of_each_refuses_a_field_no_row_holds(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError) as err:
            layer.ask("field boiling_point of each of them")
        assert err.value.reason == "field-absent"
        assert "boiling_point" in str(err.value)
        assert layer.states[-1].outcome == "refuse"

    def test_present_extremum_names_winners_and_omitted(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        solution = layer.ask(
            "which of them has the largest electronegativity_pauling")
        assert solution.kind == "extremum-over-present"
        assert tuple(solution.payload["winners"]) == ("Cl",)
        assert solution.payload["exact"] == "79/25"
        assert set(solution.payload["omitted"]) == set(
            T.LEXICON_ELECTRONEG_ABSENT)
        assert "Cl" in solution.answer and "12 rows are omitted" in solution.answer
        assert layer.states[-1].intent == "extremum-over-present"

    def test_present_extremum_reports_both_tied_winners(self, session):
        layer = ds.Dialogue(session)
        layer.ask("smallest charge in molecule")
        solution = layer.ask("which of them has the largest charge")
        assert tuple(solution.payload["winners"]) == T.ION_TIE
        assert solution.payload["exact"] == "-2"
        assert tuple(solution.payload["omitted"]) == ()

    def test_present_extremum_refuses_when_nothing_is_present(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError) as err:
            layer.ask("which of them has the largest boiling_point")
        assert err.value.reason == "field-absent"

    def test_set_survives_a_column_and_a_field_of_each(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        layer.ask("describe it")
        solution = layer.ask("describe them all")
        assert tuple(solution.payload["members"]) == T.LEXICON_TIE
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        layer.ask("field electronegativity_pauling of each of them")
        solution = layer.ask("describe them all")
        assert tuple(solution.payload["members"]) == T.LEXICON_TIE


class TestThePhrasings:
    def test_case_spacing_and_punctuation_are_read(self, session):
        layer = ds.Dialogue(session)
        layer.ask("smallest charge in molecule")
        solution = layer.ask("  Describe   them all. ")
        assert solution.kind == "describe-many"
        assert tuple(solution.payload["members"]) == T.ION_TIE

    def test_field_and_extremum_phrasing_variants(self, session):
        for phrase in (
                "field molar_mass_u for each of them",
                "field molar_mass_u of all of them",
                "field molar_mass_u for each one of them"):
            layer = ds.Dialogue(session)
            layer.ask("smallest charge in molecule")
            solution = layer.ask(phrase)
            assert solution.kind == "field-of-each"
            assert tuple(solution.payload["present"]) == (
                ("carbonate ion", "7501/125"),
                ("sulfate ion", "48033/500"))
        for phrase, end, winner in (
                ("which one of them has the biggest molar_mass_u?",
                 "largest", "sulfate ion"),
                ("smallest molar_mass_u among them",
                 "smallest", "carbonate ion")):
            layer = ds.Dialogue(session)
            layer.ask("smallest charge in molecule")
            solution = layer.ask(phrase)
            assert solution.kind == "extremum-over-present"
            assert solution.payload["end"] == end
            assert tuple(solution.payload["winners"]) == (winner,)


class TestRefusalPaths:
    def test_no_antecedent_is_named_and_recorded(self, session):
        layer = ds.Dialogue(session)
        with pytest.raises(FollowUpError) as err:
            layer.ask("describe them all")
        assert err.value.reason == "no-antecedent"
        assert layer.states[-1].reason == "no-antecedent"
        assert len(layer.turns) == 1

    def test_field_of_each_refuses_two_tables(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError) as err:
            layer.ask("field name of each of them")
        assert err.value.reason == "mixed-scale"
        assert "element" in str(err.value) and "molecule" in str(err.value)
        assert layer.states[-1].reason == "mixed-scale"

    def test_present_extremum_refuses_a_label_column(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError) as err:
            layer.ask("which of them has the largest name")
        assert err.value.reason == "not-ordered"
        assert "label" in str(err.value)
        assert layer.states[-1].reason == "not-ordered"

    def test_a_new_refusal_is_carried(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError) as first:
            layer.ask("field boiling_point of each of them")
        assert first.value.reason == "field-absent"
        with pytest.raises(FollowUpError) as second:
            layer.ask("describe them all")
        assert second.value.reason == "refusal-carried"
        assert getattr(second.value, "carried", None) == "field-absent"
        assert layer.states[-1].carried == "field-absent"


class TestTheGuards:
    def test_the_ask_is_not_weakened(self, session):
        layer = ds.Dialogue(session)
        layer.ask("order atomic_weight_u of carbon and oxygen")
        solution = layer.ask("describe it")
        assert solution.kind == "clarify"
        assert tuple(solution.payload["candidates"]) == ("C", "O")

    def test_one_row_refuses_the_plural_set_operation(self, session):
        for text in (
                "describe them all",
                "field electronegativity_pauling of each of them",
                "which of them has the largest electronegativity_pauling"):
            layer = ds.Dialogue(session)
            layer.ask("describe carbon")
            with pytest.raises(FollowUpError) as err:
                layer.ask(text)
            assert err.value.reason == "number-mismatch"
            assert "C" in str(err.value)

    def test_a_refusal_is_carried_not_walked_past(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError):
            layer.ask("field electronegativity_pauling of it")
        with pytest.raises(FollowUpError) as err:
            layer.ask("which of them has the largest electronegativity_pauling")
        assert err.value.reason == "refusal-carried"
        assert getattr(err.value, "carried", None) == "column-incomplete"

    def test_the_old_tie_column_still_answers(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        solution = layer.ask("describe it")
        assert solution.kind == "column"
        assert tuple(solution.payload["members"]) == T.LEXICON_TIE


class TestTheTool:
    def test_the_census_names_the_marks(self):
        got = run_tool("tool tie-forward")
        assert got.ok
        assert "24 declared" in got.text
        assert "4 of 4 marks" in got.text
        assert "0 of 18" in got.text

    def test_one_dialogue_replays(self):
        got = run_tool("tool tie-forward present-electroneg-largest")
        assert got.ok
        assert "extremum-over-present" in got.text
        assert "declared present-extremum" in got.text

    def test_an_unknown_dialogue_is_refused(self):
        got = run_tool("tool tie-forward ZZ9")
        assert not got.ok
        assert "no tie-forward dialogue named" in got.text

    def test_the_sentence_routes_reach_the_tool(self):
        assert phrase_tool("run tie-forward many-fourteen") == \
            "tool tie-forward many-fourteen"
        assert phrase_tool("run the tie-forward") == "tool tie-forward"


class TestStatic:
    def test_no_float(self):
        for module in (ds, tf, T):
            assert exactness.module_float_sites(Path(module.__file__)) == {}
