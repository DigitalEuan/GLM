"""Focused tests for the corrected reading ask on colour tasks
(Phase 483, COLOUR_ASK_READ_STUDY).

Created 23 December 2026 (Phase 483).
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_ask as CA
from glm_universal.evaluation import colour_ask_read as CR
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import run_tool

PACKAGE = Path(__file__).resolve().parents[1]
_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"


def _fixed(fam, d, status):
    for q in range(cis.QUERIES):
        seed = q + 1000 * d
        pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
        if ci.solve(pairs, qx)["status"] == status:
            return seed, pairs, qx, qy, rule
    raise AssertionError((fam, d, status))


def test_reading_choice_triggers_the_query_parameter():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    r = ci.solve(pairs, qx)
    reading = ci.read_task(pairs, qx)
    unread = {s.name: set(s.unread) for s in reading["survivors"] if s.unread}
    assert unread
    choice = ci.ask_choice(pairs, qx, reading)
    assert choice is not None and choice["reads"] >= 1 and choice["hits"] >= 1
    res = ci.ask_loop(pairs, qx, rule)
    ask = res["asks"][0]
    assert set(ask["triggered"]) & set(unread)
    for name, hit in ask["triggered"].items():
        assert set(hit) <= unread[name]


def test_fixed_unread_task_answers_right_after_one_reading_ask():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    assert seed == 2000
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert len(res["asks"]) == 1
    ask = res["asks"][0]
    assert ask["separates"] is False and ask["reads"] >= 1
    assert ask["triggered"] and set(ask["triggered"]) <= set(ask["resolved"])
    assert ask["status"] != "unread"


def test_fixed_colour_map_unread_task_answers_right_after_one_ask():
    seed, pairs, qx, qy, rule = _fixed("colour_map", 2, "unread")
    r0 = ci.solve(pairs, qx)
    assert r0["status"] == "unread"
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert len(res["asks"]) == 1
    ask = res["asks"][0]
    assert ask["triggered"] and ask["resolved"] == sorted(ask["triggered"])
    assert ask["status"] == "answered"


def test_fixed_ambiguous_choice_is_unchanged():
    seed, pairs, qx, qy, rule = _fixed("mirror_h", 2, "ambiguous")
    assert seed == 2001
    choice = ci.ask_choice(pairs, qx)
    assert choice is not None and choice["separates"] is True
    assert ci.grid_text(choice["input"]) == "100/000"
    assert choice["reads"] == 0 and choice["hits"] == 0
    sentence, again = ci.ask_text(pairs, qx)
    assert again is not None
    assert sentence.startswith("to settle it, give the output for 100/000")


def test_reading_sentence_names_the_missing_parameter():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    sentence, again = ci.ask_text(pairs, qx)
    assert again is not None and again["separates"] is False
    assert sentence.startswith("to read it, give the output for ")
    assert "lacks a parameter there that the query needs" in sentence
    assert "the output reads it" in sentence


def test_tool_unread_refusal_names_the_reading_input_and_mode():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "unread"
    assert "unread_fitted_refuses" in text
    assert "a demonstration showing it would decide" in text
    assert fig.get("ask") and fig["ask"] in text
    assert fig.get("ask_separates") is False
    assert "to read it, give the output for " in text
    arg = (" ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(qx))
    t = run_tool("tool induce " + arg)
    assert not t.ok and t.figures.get("ask") == fig["ask"]


def test_no_output_control_still_refuses_and_removes_output_survivors():
    c = CA._no_output_control()
    assert c["first_reply_none"] is True
    assert c["before"] > 0 and c["after"] == 0
    assert c["all_outputs_removed"] is True
    assert c["grade"] != "wrong" and c["final"] == "unsolved"


def test_answered_colour_task_is_unchanged():
    pairs, query, why = ci.parse_task(_RECOLOUR)
    assert why == ""
    ok, text, fig = ci.induce_colour_text(pairs, query)
    assert ok and fig["answer"] == "430/050"
    assert "ask" not in fig and "to read it" not in text


def test_stored_report_and_marks():
    stored = CR.load()
    assert stored is not None, \
        "run python3 -m glm_universal.evaluation.colour_ask_read --store"
    assert stored["taken"] == "2026-12-23"
    assert stored["fresh"] is False
    a = stored["after_asking"]
    u = stored["baseline_unread"]
    assert stored["baseline"]["refusals"] == 122
    assert stored["baseline"]["ambiguous"] == 98
    assert stored["baseline"]["unread"] == 24
    assert a["right"] == 120 and a["wrong"] == 0 and a["still_refused"] == 2
    assert a["still_by_status"] == {"ambiguous": 2}
    assert a["asks"] == 121 and a["one_ask_right"] == 120
    assert a["first_no_input"] == 1
    assert u == {"unread": 24, "right": 24, "wrong": 0, "still_unread": 0}
    assert a["separating_asks"] == 109 and not a["separating_exceptions"]
    assert a["reading_asks"] == 24 and not a["reading_unresolved"]
    assert all(stored["marks"].values()), stored["marks"]
    assert stored["met"] == 8 and stored["marks_taken"] == 8
    assert stored["phase_481"]["fresh"] is True
    assert stored["phase_481"]["met"] == 9
    assert stored["phase_482"]["Q5"] is False
    assert stored["exactness"]["total_float_sites"] == 0
    assert stored["exactness"]["total_certain_float_divisions"] == 0


def test_phase_482_stored_report_is_unchanged():
    old = CA.load()
    assert old is not None
    assert old["taken"] == "2026-12-23" and old["fresh"] is False
    a = old["after_asking"]
    assert a["right"] == 109 and a["wrong"] == 0 and a["still_refused"] == 13
    assert a["asks"] == 130 and a["one_ask_right"] == 109
    assert old["marks"]["Q5"] is False and old["met"] == 7
    assert old["marks_taken"] == 8


def test_changed_modules_have_no_floats_or_float_divisions():
    for rel in ("reasoning/colour_induction.py",
                "reasoning/colour_induction_study.py",
                "evaluation/colour_ask_read.py"):
        path = PACKAGE / rel
        assert sum(exactness.module_float_sites(path).values()) == 0, rel
        assert not exactness.module_certain_float_divisions(path), rel
