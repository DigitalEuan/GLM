"""Focused tests for the frame ask held open across conversation turns.

*Created 1 January 2027 (Phase 587: implementation of
FRAME_ASK_CONVERSATION_STUDY, declared before this module existed).*
"""

from __future__ import annotations

from functools import lru_cache

from glm_universal.runtime import frame_question as fq
from glm_universal.runtime.conversation import Conversation
from glm_universal.runtime.session import GeometricSession

TURN_2D = "tool frame 1,0 -> 0,1 ? 0,1"
TURN_3D = "tool frame 1,0,0 -> 1,0,0 ? 1,1,0"


@lru_cache(maxsize=1)
def _report():
    return fq.frame_ask_report()


@lru_cache(maxsize=1)
def _session():
    return GeometricSession()


def test_question_layer_holds_the_frame_ask():
    record = fq.question_from_text(TURN_2D)
    assert fq.is_frame_question(record)
    assert record["kind"] == "frame" and record["key"] == "frame_ask"
    assert record["input"] == "2,1" and record["components"] == 2
    assert record["options"] == [] and record["others"] == []
    three = fq.question_from_text(TURN_3D)
    assert three["input"] == "2,1,0" and three["components"] == 3
    assert fq.question_from_text("tool frame 1,0 -> 0,1 ; 0,1 -> -1,0 ? 1,1") is None
    assert fq.question_from_text("describe carbon") is None
    assert fq.parse_reply(record, "2,1 -> -1,2") == "2,1 -> -1,2"
    assert fq.parse_reply(record, "-1,2") == "2,1 -> -1,2"
    assert fq.parse_reply(record, '"2,1 -> -1,2".') == "2,1 -> -1,2"
    for bad in ("2,2 -> 4", "2,1 -> x", "blue", ""):
        assert fq.parse_reply(record, bad) is None, bad


def test_replies_settle_both_declared_asks():
    report = _report()
    assert all(report["marks"].values()), report["marks"]
    assert report["wrong"] == 0
    conv = Conversation(session=_session())
    assert not conv.ask(TURN_2D).ok
    solved = conv.ask("2,1 -> -1,2")
    assert solved.ok and "-1,0" in solved.answer
    assert conv.turns[-1].asked == "tool frame 1,0 -> 0,1 ; 2,1 -> -1,2 ? 0,1"
    three = Conversation(session=_session())
    assert not three.ask(TURN_3D).ok
    solved3 = three.ask("2,1,0 -> 2,1,0")
    assert solved3.ok and "1,1,0" in solved3.answer


def test_bad_reply_keeps_the_ask_open():
    conv = Conversation(session=_session())
    assert not conv.ask(TURN_2D).ok
    assert not conv.ask("2,1 -> x").ok
    solved = conv.ask("-1,2")
    assert solved.ok and "-1,0" in solved.answer


def test_exactness_and_report():
    report = _report()
    assert report["marks"]["F4"] and report["exactness"]["passed"]
    for sites in report["exactness"]["float_sites"].values():
        assert not sites
    assert fq.append_demo("tool frame 1,0 -> 0,1 ? 0,1", {"kind": "frame"},
                          "2,1 -> -1,2") == \
        "tool frame 1,0 -> 0,1 ; 2,1 -> -1,2 ? 0,1"
