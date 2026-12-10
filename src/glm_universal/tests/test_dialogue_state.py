"""Typed multi-turn state and set-valued references -- the round's marks.

Created 10 December 2026 (the roadmap round, P4).  The declared corpus is
``reasoning/dialogue_tasks`` (30 dialogues, written before the layer); the
layer is ``reasoning/dialogue_state``; the marks are those of
``studies/DIALOGUE_STATE_STUDY.md`` §2, declared before the layer was written.
"""

from __future__ import annotations

from pathlib import Path

import pytest

from glm_universal.reasoning import dialogue_state as ds
from glm_universal.reasoning import dialogue_tasks as T
from glm_universal.reasoning import exactness
from glm_universal.runtime.conversation import FollowUpError
from glm_universal.runtime.session import GeometricSession
from glm_universal.runtime.toolbox import phrase_tool, run_tool


@pytest.fixture(scope="module")
def session():
    return GeometricSession()


@pytest.fixture(scope="module")
def report():
    return ds.dialogue_report()


class TestTheDeclaration:
    def test_thirty_in_five_groups_of_six(self):
        assert T.check() == ()
        assert len(T.all_cases()) == 30
        assert T.report()["groups"] == {g: 6 for g in T.GROUPS}

    def test_the_new_and_old_groups_are_named(self):
        assert T.NEW_GROUPS == ("scale", "clarify", "carry")
        assert T.OLD_GROUPS == ("distractor", "tie")


class TestTheMarks:
    def test_every_mark_holds(self, report):
        assert report["holds"], [m for m in report["marks"] if m["held"] != m["of"]]
        assert report["held"] == 5

    def test_no_confident_wrong_antecedent(self, report):
        assert report["wrong"] == []

    def test_no_silent_refusal(self, report):
        assert report["silent"] == []

    def test_the_control_held(self, report):
        c = report["control"]
        assert c["held"], c
        assert c["new_as_declared"] == 0      # the layer before gets none of it
        assert c["old_moved"] == []           # and nothing old moved


class TestTheState:
    def test_a_turn_is_typed(self, session):
        layer = ds.Dialogue(session)
        layer.ask("describe carbon")
        layer.ask("field electronegativity_pauling of it")
        assert [s.outcome for s in layer.states] == ["answer", "answer"]
        last = layer.states[-1]
        assert last.intent == "field"
        assert last.rows == ("C",)
        assert last.fields == ("electronegativity_pauling",)

    def test_a_scale_is_read_from_the_answer(self, session):
        layer = ds.Dialogue(session)
        layer.ask("how many mm in 1.5 m")
        state = layer.states[-1]
        assert (state.scale, state.value_text) == ("mm", "1500")


class TestTheAsk:
    def test_an_ambiguity_is_asked_not_answered(self, session):
        layer = ds.Dialogue(session)
        layer.ask("order atomic_weight_u of carbon and oxygen")
        solution = layer.ask("describe it")
        assert solution.kind == "clarify" and solution.ok
        assert tuple(solution.payload["candidates"]) == ("C", "O")
        assert "C" in solution.answer and "O" in solution.answer
        assert layer.states[-1].outcome == "ask"

    def test_the_ask_names_the_count(self, session):
        layer = ds.Dialogue(session)
        layer.ask("order molar_mass_u of water and carbon dioxide")
        solution = layer.ask("describe it")
        assert "2 rows" in solution.answer


class TestTheScale:
    def test_two_scales_are_refused_and_named(self, session):
        layer = ds.Dialogue(session)
        layer.ask("how many mm in 1.5 m")
        layer.ask("how many cm in 2 m")
        with pytest.raises(FollowUpError) as err:
            layer.ask("add the two answers")
        assert err.value.reason == "scale-conflict"
        assert "mm" in str(err.value) and "cm" in str(err.value)

    def test_one_scale_sums_exactly(self, session):
        layer = ds.Dialogue(session)
        layer.ask("how many cm in 2 m")
        layer.ask("how many cm in 4 m")
        solution = layer.ask("add the two answers")
        assert solution.payload["total"] == "600 centimetres"
        assert solution.payload["scale"] == "cm"

    def test_the_half_is_kept(self, session):
        layer = ds.Dialogue(session)
        layer.ask("how many m in 2.5 km")
        layer.ask("convert 150 cm to m")
        assert layer.ask("the sum of the two answers").payload["total"] \
            == "2501.5 metres"

    def test_a_total_needs_two_numbered_answers(self, session):
        layer = ds.Dialogue(session)
        layer.ask("describe carbon")
        with pytest.raises(FollowUpError) as err:
            layer.ask("add the two answers")
        assert err.value.reason == "no-scale"


class TestTheCarry:
    def test_a_refusal_is_carried_not_walked_past(self, session):
        layer = ds.Dialogue(session)
        layer.ask("smallest charge in molecule")
        with pytest.raises(FollowUpError):
            layer.ask("field electronegativity_pauling of it")
        with pytest.raises(FollowUpError) as err:
            layer.ask("describe it")
        assert err.value.reason == "refusal-carried"
        assert getattr(err.value, "carried", None) == "unlicensed"
        assert layer.states[-1].carried == "unlicensed"

    def test_a_hole_is_carried(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError):
            layer.ask("field electronegativity_pauling of it")
        with pytest.raises(FollowUpError) as err:
            layer.ask("describe both of them")
        assert getattr(err.value, "carried", None) == "column-incomplete"

    def test_why_still_explains_and_is_not_carried(self, session):
        layer = ds.Dialogue(session)
        layer.ask("largest abstract_concrete in carrier:lexicon")
        with pytest.raises(FollowUpError):
            layer.ask("field electronegativity_pauling of it")
        solution = layer.ask("why?")
        assert solution.kind == "why"
        assert solution.payload["subject"] == "column-incomplete"


class TestTheTool:
    def test_the_census_names_the_marks(self):
        got = run_tool("tool dialogue")
        assert got.ok
        assert "30 declared" in got.text
        assert "5 of 5 marks" in got.text

    def test_one_dialogue_replays(self):
        got = run_tool("tool dialogue C1")
        assert got.ok
        assert "scale-conflict" in got.text
        assert "declared refuse 'scale-conflict'" in got.text

    def test_an_ask_dialogue_replays(self):
        got = run_tool("tool dialogue Q1")
        assert got.ok
        assert "clarify" in got.text

    def test_an_unknown_dialogue_is_refused(self):
        got = run_tool("tool dialogue ZZ9")
        assert not got.ok
        assert "no dialogue named" in got.text

    def test_the_sentence_routes_reach_the_tool(self):
        assert phrase_tool("run dialogue C1") == "tool dialogue C1"
        assert phrase_tool("replay the dialogue Q4") == "tool dialogue Q4"


class TestStatic:
    def test_no_float(self):
        for module in (ds, T):
            assert exactness.module_float_sites(Path(module.__file__)) == {}
