"""Tests for the across-domains frame reached from the planner and
conversation (Phase 347).

*Created 18 December 2026 (Phase 347).*

*Last altered 18 December 2026 (Phase 348 review: the tests compare each
surface with the engineering surface, ask each offered context follow-up in
the same conversation after the tie, and check the updated report fields).*
"""
from __future__ import annotations

from pathlib import Path

from glm_universal.engineering import context_offer as co
from glm_universal.engineering import context_surfaces as cs
from glm_universal.reasoning import exactness
from glm_universal.runtime.conversation import Conversation
from glm_universal.runtime.discourse import Discourse
from glm_universal.runtime.session import GeometricSession


def test_surfaces_report_meets_marks_and_has_no_float_site():
    report = cs.surfaces_report()
    assert report["marks"] == {
        "marks": 5, "met": 5,
        "met_names": ["S1", "S2", "S3", "S4", "S5"], "missed": [],
    }
    assert report["checks"]["router_ok"] is True
    for name, statement, held in cs.marks(report):
        assert statement == dict(cs.MARKS)[name]
        assert held is True
    root = Path(cs.__file__).resolve().parent.parent
    for name in cs._SOURCES:
        assert exactness.module_float_sites(root / name) == {}, name
        assert not exactness.module_certain_float_divisions(root / name), name


def test_planner_reaches_offer_and_context_follow_up():
    session = GeometricSession()
    question = "derive energy from power and time across domains"
    got = session.ask_planned(question)
    assert not got.ok
    assert got.answer == session.ask_engineering(question).answer
    assert got.answer.startswith("refused: ambiguous:")
    assert "which energy is meant?" in got.answer
    delivered = session.ask_planned(
        question + " where the energy is delivered over a time")
    stored = session.ask_planned(
        question + " where the energy is stored in a capacitor")
    assert delivered.ok and delivered.expected.get("formula") == "power * time"
    assert stored.ok and stored.expected.get("formula") == "1/2 * power * time"
    answered = session.ask_planned(
        "derive density from mass and volume across domains")
    assert answered.ok and answered.expected.get("formula") == "mass / volume"


def test_conversation_and_discourse_reach_offer_and_contexts():
    session = GeometricSession()
    question = "derive energy from power and time across domains"
    eng = session.ask_engineering(question)
    assert not eng.ok
    for cls in (Conversation, Discourse):
        conv = cls(session)
        got = conv.ask(question)
        assert not got.ok
        assert got.answer == eng.answer
        assert "which energy is meant?" in got.answer
        assert conv.turns and conv.turns[-1].ok is False
        for phrase, formula in (
                ("where the energy is delivered over a time", "power * time"),
                ("where the energy is stored in a capacitor",
                 "1/2 * power * time")):
            ans = conv.ask(question + " " + phrase)
            assert ans.ok and ans.expected.get("formula") == formula
    # ordinary questions keep their old conversation path
    old = session.ask("what is 7 times 8?")
    assert not old.ok
    assert Conversation(session).ask("what is 7 times 8?").answer == old.answer
    assert Discourse(session).ask("what is 7 times 8?").answer == old.answer
    assert session.ask_planned("what is 7 times 8?").answer == "7 * 8 = 56"
    # the old offer report still holds
    offer = co.offer_report()
    assert offer["marks"]["met"] == 5 and offer["marks"]["missed"] == []
