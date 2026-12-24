"""Focused tests for holding the colour-induction ask open in the
conversation and reading the reply back as a demonstration (Phase 485,
COLOUR_CONVERSATION_STUDY).

Created 23 December 2026 (Phase 485).

*Last altered 24 December 2026 (Phase 505: the held-question test also covers the shipped readable fitted probe of `COLOUR_INDUCTION_STUDY.md` §28 -- an ``untested`` turn now holds a read question with ``separates`` false, while an answered turn holds none; the stored Phase 485 report stays unchanged).*

*Last altered 24 December 2026 (Phase 503: the live fixed dialogues and ask
loop follow the shipped count-probe ask of `COLOUR_INDUCTION_STUDY.md` §26:
`mirror_h` 2024 asks `120/000` and answers right in one reply
`120021/000000`; `recolour_by_size` 2023 asks `990/000/009` and answers right
in one reply `770/000/001`.  The stored Phase 485 report stays unchanged as
the record).*
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_ask as CA
from glm_universal.evaluation import colour_ask_pool as CP
from glm_universal.evaluation import colour_ask_read as CR
from glm_universal.evaluation import colour_conversation as CC
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning import exactness
from glm_universal.runtime import colour_question as cq
from glm_universal.runtime.conversation import Conversation
from glm_universal.runtime.session import GeometricSession

PACKAGE = Path(__file__).resolve().parents[1]
_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"
_BAR9 = "990000/000000/000000/000000/000000/000000/000000"
_READING = "000000/090000/900000/000099/999099/000000"
_SESSION = None


def _session() -> GeometricSession:
    global _SESSION
    if _SESSION is None:
        _SESSION = GeometricSession()
    return _SESSION


def _conv() -> Conversation:
    return Conversation(session=_session())


def _task(fam, seed, d):
    pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
    return pairs, qx, qy, rule


def _arg(pairs, query) -> str:
    return " ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(query)


def _answer(sol):
    if not sol.ok:
        return None
    return dict(sol.payload).get("figures", {}).get("answer")


def test_grid_reply_parser():
    assert cq.parse_reply("100001/000000") == "100001/000000"
    assert cq.parse_reply('"100001/000000"') == "100001/000000"
    assert cq.parse_reply("  100001/000000  ") == "100001/000000"
    assert cq.parse_reply("000/000.") == "000/000"
    for text in ("maybe", "12/345", "desc/ribe", "hello world", "1/",
                 "/1", "", "1//2"):
        assert cq.parse_reply(text) is None, text


def test_colour_question_is_held_on_a_refused_turn():
    pairs, qx, qy, rule = _task("mirror_h", 2001, 2)
    conv = _conv()
    sol = conv.ask("tool induce " + _arg(pairs, qx))
    assert not sol.ok
    q = conv.turns[0].question
    assert cq.is_colour_question(dict(q))
    assert q["key"] == "colour_ask" and q["options"] == []
    assert q["input"] == "100/000" and q["separates"] is True
    assert q["text"].startswith("to settle it, give the output for 100/000")
    assert [t.index for t in conv.open_ties()] == [0]

    pairs, qx, qy, rule = _task("recolour_by_size", 2000, 2)
    conv = _conv()
    sol = conv.ask("tool induce " + _arg(pairs, qx))
    assert not sol.ok
    q = conv.turns[0].question
    assert q["input"] == _READING and q["separates"] is False
    assert q["text"].startswith("to read it, give the output for " + _READING)

    pairs, query, why = ci.parse_task(_RECOLOUR)
    assert why == ""
    conv = _conv()
    sol = conv.ask("tool induce " + _RECOLOUR)
    assert sol.ok and conv.turns[0].question is None

    # Phase 505 ships the readable fitted probe: an untested turn now holds
    # a read question (separates false), while an answered turn holds none.
    for fam, seed, d in (("colour_map", 2005, 2),
                         ("half_logic", 2025, 2)):
        pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
        assert ci.solve(pairs, qx)["status"] == "untested"
        conv = _conv()
        sol = conv.ask("tool induce " + _arg(pairs, qx))
        assert not sol.ok
        q = conv.turns[0].question
        assert cq.is_colour_question(dict(q))
        assert q["separates"] is False
        assert q["text"].startswith("to read it, give the output for ")
    pairs, (qx, qy), rule = cis.task_with_rule("half_logic", 2007, 2)
    assert ci.solve(pairs, qx)["status"] == "answered"
    conv = _conv()
    sol = conv.ask("tool induce " + _arg(pairs, qx))
    assert sol.ok and conv.turns[0].question is None


def test_reply_is_read_back_as_a_demonstration():
    pairs, qx, qy, rule = _task("mirror_h", 2001, 2)
    conv = _conv()
    conv.ask("tool induce " + _arg(pairs, qx))
    sol = conv.ask("100001/000000")
    turn = conv.turns[1]
    binding = turn.binding
    assert binding is not None and binding.shape == "reply"
    assert binding.antecedent_turn == 0 and binding.name == "100001/000000"
    want = ("tool induce " + _arg(pairs, qx)).replace(
        " ? ", " ; 100/000 -> 100001/000000 ? ", 1)
    assert binding.rewritten == want
    head = binding.rewritten[len("tool induce "):]
    p2, q2, why = ci.parse_task(head)
    assert why == "" and q2 == qx
    assert len(p2) == len(pairs) + 1 and p2[:-1] == list(pairs)
    assert p2[-1][0] == ((1, 0, 0), (0, 0, 0))
    assert ci.grid_text(p2[-1][1]) == "100001/000000"
    assert _answer(sol) == ci.grid_text(qy) == "005500/071170"
    assert turn.question is None and conv.open_ties() == ()


def test_mirror_h_2024_right_in_one_reply():
    pairs, qx, qy, rule = _task("mirror_h", 2024, 2)
    conv = _conv()
    sol = conv.ask("tool induce " + _arg(pairs, qx))
    assert not sol.ok and conv.turns[0].question["input"] == "120/000"
    assert conv.turns[0].question["separates"] is True
    sol = conv.ask("120021/000000")
    assert sol.ok and _answer(sol) == ci.grid_text(qy) == "000000/000000"
    assert conv.turns[1].binding.antecedent_turn == 0
    assert conv.turns[1].question is None and conv.open_ties() == ()
    assert len(conv.turns) == 2


def test_recolour_tasks_right_in_one_reply():
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    conv = _conv()
    conv.ask("tool induce " + _arg(pairs, qx))
    assert conv.turns[0].question["input"] == "990/000/009"
    sol = conv.ask("770/000/001")
    assert sol.ok and _answer(sol) == ci.grid_text(qy)
    assert len(conv.turns) == 2 and conv.open_ties() == ()

    pairs, qx, qy, rule = _task("recolour_by_size", 2000, 2)
    conv = _conv()
    conv.ask("tool induce " + _arg(pairs, qx))
    assert conv.turns[0].question["separates"] is False
    sol = conv.ask("000000/050000/500000/000044/111044/000000")
    assert sol.ok and _answer(sol) == "000000/050000/400000/400044/444044/000000"
    assert _answer(sol) == ci.grid_text(qy)


def test_stack_scripts_and_named_reply():
    pairs_a, aq, atruth, _ = _task("mirror_h", 2001, 2)
    pairs_b, bq, btruth, _ = _task("recolour_by_size", 2023, 2)
    conv = _conv()
    conv.ask("tool induce " + _arg(pairs_a, aq))
    conv.ask("tool induce " + _arg(pairs_b, bq))
    assert [t.index for t in conv.open_ties()] == [1, 0]
    sol = conv.ask("770/000/001")
    assert conv.turns[-1].binding.antecedent_turn == 1
    assert conv.turns[-1].binding.also == (0,)
    assert _answer(sol) == ci.grid_text(btruth)
    assert [t.index for t in conv.open_ties()] == [0]
    sol = conv.ask("turn 0: 100001/000000")
    assert conv.turns[-1].binding.antecedent_turn == 0
    assert _answer(sol) == ci.grid_text(atruth)
    assert conv.open_ties() == ()

    stack = CC._stack_scripts()
    for key in ("two_open", "newest_wins", "named_older", "unrelated_keeps",
                "unrelated_binds", "window_open", "window_expired",
                "stack_off_open", "stack_off_binds"):
        assert stack[key] is True, key
    assert stack["window"] == 5


def test_non_grid_and_no_conversation_controls():
    controls = CC._controls()
    for key in ("non_grid_not_reply", "non_grid_leaves_open",
                "non_grid_whole_query", "non_grid_then_binds",
                "quoted_grid_read", "padded_grid_read", "quoted_reply_shape",
                "fresh_session_no_answer", "fresh_session_tool_no_tie"):
        assert controls[key] is True, key
    fresh = GeometricSession()
    pairs, qx, qy, rule = _task("mirror_h", 2001, 2)
    sol = fresh.ask("100001/000000")
    assert not sol.ok and "tie" not in dict(sol.payload)


def test_tool_fixed_tasks_and_shipped_ask_loop():
    tool = CC._tool_fixed()
    for key in ("ambiguous_2001", "unread_2000", "fallback_2023",
                "residual_2024", "answered"):
        assert tool["checks"][key] is True, key
    pairs, qx, qy, rule = _task("mirror_h", 2024, 2)
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert [a["input"] for a in res["asks"]] == ["120/000"]
    legacy = ci.ask_loop(pairs, qx, rule, count_probes=False)
    assert [a["input"] for a in legacy["asks"]] == ["100/000", "120/000"]
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and len(res["asks"]) == 1
    assert res["asks"][0]["input"] == "990/000/009"


def test_stored_report_and_marks():
    stored = CC.load()
    assert stored is not None, \
        "run python3 -m glm_universal.evaluation.colour_conversation --store"
    assert stored["taken"] == "2026-12-23"
    assert stored["fresh"] is False
    assert stored["baseline"]["statuses"] == {
        "answered": 938, "ambiguous": 98, "unread": 24,
        "untested": 15, "unsolved": 5}
    assert stored["baseline"]["refusals"] == 122
    c = stored["conversation"]
    assert c["questions"] == 123 and c["tasks_questioned"] == 122
    assert c["settle_questions"] == 111 and c["read_questions"] == 12
    assert c["questions_match_choice"] == 123
    assert not c["question_mismatches"]
    assert c["questions_on_non_refusals"] == 0
    assert c["non_refusal_tasks"] == 958
    ab = c["answered_baseline"]
    assert ab["queries"] == 938 and ab["right"] == 937
    assert ab["wrong"] == 0 and ab["refused"] == 1
    assert ab["refused_tasks"] == [["enclosed_fill", 3008, 3]]
    assert c["total_right"] == 1059 and c["total_wrong"] == 0
    assert c["total_refused"] == 21
    assert c["replies"] == 123
    assert c["one_reply_right"] == 121 and c["two_reply_right"] == 1
    assert c["two_reply_tasks"] == [["mirror_h", 2024, 2]]
    assert c["recolour_2023_one_reply"] is True
    assert c["right"] == 122 and c["wrong"] == 0 and c["still_refused"] == 0
    assert c["bindings_ok"] == 123 and c["rewrites_ok"] == 123
    assert not c["binding_exceptions"] and not c["rewrite_exceptions"]
    fixed = stored["fixed_dialogues"]
    for name in ("mirror_h_2024", "recolour_by_size_2023",
                 "recolour_by_size_2000", "mirror_h_2001"):
        assert fixed[name]["expected_ok"] is True, name
        assert fixed[name]["grade"] == "right", name
    assert [t["question"]["input"] for t in fixed["mirror_h_2024"]["turns"]] \
        == ["100/000", "120/000"]
    assert fixed["mirror_h_2024"]["final_answer"] == "000000/000000"
    assert fixed["recolour_by_size_2023"]["final_answer"] == \
        "002222/000000/100000/022220/000000/022000/022000"
    assert fixed["recolour_by_size_2000"]["final_answer"] == \
        "000000/050000/400000/400044/444044/000000"
    assert fixed["mirror_h_2001"]["final_answer"] == "005500/071170"
    for key, value in stored["stack_scripts"].items():
        assert value is True or key == "window", key
    for key, value in stored["controls"].items():
        if key != "non_grid_shapes":
            assert value is True, key
    assert all(stored["tool_fixed"]["checks"].values())
    assert stored["ask_loop"] == {"right": 122, "wrong": 0, "asks": 123}
    cb = stored["cost_bound"]
    assert cb["candidates_per_ask_max"] == 23
    assert cb["candidates_per_query_max"] == 69
    assert cb["max_candidates_seen"] == 23
    assert all(stored["marks"].values()), stored["marks"]
    assert stored["met"] == 8 and stored["marks_taken"] == 8
    assert stored["phase_481"]["fresh"] is True
    assert stored["phase_481"]["met"] == 9
    assert stored["phase_482"]["Q5"] is False
    assert stored["phase_483"]["right"] == 120
    assert stored["phase_484"]["right"] == 122
    assert stored["phase_484"]["max_candidates_seen"] == 23
    assert stored["exactness"]["total_float_sites"] == 0
    assert stored["exactness"]["total_certain_float_divisions"] == 0


def test_phase_482_483_484_reports_are_unchanged():
    older = CA.load()
    assert older is not None and older["taken"] == "2026-12-23"
    assert older["fresh"] is False and older["met"] == 7
    a = older["after_asking"]
    assert a["right"] == 109 and a["wrong"] == 0 and a["still_refused"] == 13
    assert a["asks"] == 130 and older["marks"]["Q5"] is False
    read = CR.load()
    assert read is not None and read["taken"] == "2026-12-23"
    assert read["fresh"] is False and read["met"] == 8
    a = read["after_asking"]
    assert a["right"] == 120 and a["wrong"] == 0 and a["still_refused"] == 2
    assert a["asks"] == 121
    pool = CP.load()
    assert pool is not None and pool["taken"] == "2026-12-23"
    assert pool["fresh"] is False and pool["met"] == 8
    a = pool["after_asking"]
    assert a["right"] == 122 and a["wrong"] == 0 and a["still_refused"] == 0
    assert a["asks"] == 123 and a["one_ask_right"] == 121


def test_changed_modules_have_no_floats_or_float_divisions():
    for rel in ("runtime/colour_question.py", "runtime/conversation.py",
                "evaluation/colour_conversation.py"):
        path = PACKAGE / rel
        assert sum(exactness.module_float_sites(path).values()) == 0, rel
        assert not exactness.module_certain_float_divisions(path), rel
