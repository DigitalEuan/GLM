"""Focused tests for the rule-demo ask held open across conversation turns.

*Created 1 January 2027 (Phase 575: implementation of
RULE_DEMO_CONVERSATION_STUDY, committed as 45eebedb before this module existed).*
"""

from __future__ import annotations

from functools import lru_cache
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import rule_induction_demos as rid
from glm_universal.runtime import rule_demo_question as rdq
from glm_universal.runtime.conversation import Conversation
from glm_universal.runtime.session import GeometricSession

BINARY_TURN = "tool rule demos 0, 0 -> 0 ? 2, 2"
UNARY_TURN = "tool rule demos 0 -> 0 ? 5"


@lru_cache(maxsize=1)
def _report():
    return rdq.rule_demo_question_report()


@lru_cache(maxsize=1)
def _session():
    return GeometricSession()


def test_question_layer_holds_the_ambiguity_ask():
    record = rdq.question_from_text(BINARY_TURN)
    assert rdq.is_rule_demo_question(record)
    assert record["kind"] == "rule_demo" and record["key"] == "rule_demo_ask"
    assert record["input"] == "1, 1"
    assert record["answers"] == {"add": "2", "subtract": "0",
                                 "reverse subtract": "0", "multiply": "1",
                                 "average": "1"}
    assert record["options"] == []
    unary = rdq.question_from_text(UNARY_TURN)
    assert unary["input"] == "1"
    assert unary["answers"] == {"double": "2", "halve": "1/2",
                                "square": "1", "cube": "1", "negate": "-1"}
    assert rdq.question_from_text("tool rule demos 2, 3 -> 6 ? 3, 5") is None
    assert rdq.question_from_text("describe carbon") is None
    assert rdq.parse_reply(record, "1, 1 -> 2") == "1, 1 -> 2"
    assert rdq.parse_reply(record, "2") == "1, 1 -> 2"
    assert rdq.parse_reply(record, '"1, 1 -> 2".') == "1, 1 -> 2"
    for bad in ("2, 2 -> 4", "1, 1 -> x", "blue", ""):
        assert rdq.parse_reply(record, bad) is None, bad
    assert rid.parse_answer("6/2") == "3"
    assert rid.parse_answer("blue") is None


def test_replies_settle_binary_and_unary_asks():
    conv = Conversation(session=_session())
    sol = conv.ask(BINARY_TURN)
    assert not sol.ok
    sol = conv.ask("1, 1 -> 2")
    assert sol.ok and "2 + 2 = 4" in sol.answer
    assert conv.turns[1].binding.rewritten == (
        "tool rule demos 0, 0 -> 0 ; 1, 1 -> 2 ? 2, 2")
    assert conv.open_ties() == ()
    assert conv.ask("1, 1 -> 2") is not None

    conv = Conversation(session=_session())
    conv.ask(BINARY_TURN)
    sol = conv.ask("1, 1 -> 1")
    assert not sol.ok
    question = conv.turns[1].question
    assert rdq.is_rule_demo_question(question)
    assert question["input"] == "1, 2"
    sol = conv.ask("1, 2 -> 2")
    assert sol.ok and "2 * 2 = 4" in sol.answer

    conv = Conversation(session=_session())
    conv.ask(UNARY_TURN)
    sol = conv.ask("1 -> 2")
    assert sol.ok and "2 * 5 = 10" in sol.answer


def test_law_refusal_and_bad_replies():
    conv = Conversation(session=_session())
    conv.ask(BINARY_TURN)
    sol = conv.ask("1, 1 -> 7")
    assert not sol.ok
    assert "no declared operation fits" in sol.answer
    assert "= 4" not in sol.answer

    conv = Conversation(session=_session())
    conv.ask(BINARY_TURN)
    record = conv.turns[0].question
    assert rdq.parse_reply(record, "2, 2 -> 4") is None
    assert rdq.parse_reply(record, "blue") is None
    conv.ask("blue")
    sol = conv.ask("1, 1 -> 2")
    assert sol.ok and "2 + 2 = 4" in sol.answer


def test_existing_paths_unchanged_and_marks():
    report = _report()
    cases = report["cases"]
    assert cases["A"]["input"] == "1, 1"
    assert cases["F"]["input"] == "1"
    assert "2 + 2 = 4" in cases["B"]["answer"]
    assert "2 * 2 = 4" in cases["C"]["answer"]
    assert cases["D"]["law"] is True
    assert cases["E"]["open_after"] is True
    assert all(report["unchanged"].values())
    assert report["exactness"]["passed"] is True
    assert report["marks"] == {"R1": True, "R2": True, "R3": True,
                               "R4": True, "R5": True}
    root = Path(rdq.__file__).resolve().parents[1]
    for name in rdq.EXACT_FILES:
        path = root / name
        assert exactness.module_float_sites(path) == {}
        assert exactness.module_certain_float_divisions(path) == ()
