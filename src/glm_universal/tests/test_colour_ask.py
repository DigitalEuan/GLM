"""Focused tests for asking for the separating example on colour tasks
(Phase 482, COLOUR_ASK_STUDY).

Created 23 December 2026.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_ask as CA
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


def test_candidate_pool_is_exact_and_excludes_query_and_demos():
    seed, pairs, qx, qy, rule = _fixed("mirror_h", 2, "ambiguous")
    pool = ci.candidate_pool(pairs, qx)
    assert pool and len(pool) == len(set(pool))
    assert qx not in pool
    for x, _y in pairs:
        assert x not in pool
    assert pool == ci.candidate_pool(pairs, qx)
    assert all(isinstance(v, int) for g in pool for row in g for v in row)
    assert all(len(g) == len(qx) and len(g[0]) == len(qx[0]) for g in pool)


def test_the_separating_choice_names_one_input_and_splits_survivors():
    seed, pairs, qx, qy, rule = _fixed("mirror_h", 2, "ambiguous")
    choice = ci.ask_choice(pairs, qx)
    assert choice is not None and choice["separates"] is True
    assert choice["splits"] >= 2 and choice["survivors"] >= 2
    x = choice["input"]
    assert x != qx and all(x != a for a, _ in pairs)
    sentence, again = ci.ask_text(pairs, qx)
    assert again is not None
    assert sentence.startswith("to settle it, give the output for ")
    assert ci.grid_text(x) in sentence
    assert "no output counts as a reply of its own" in sentence


def test_asking_answers_the_fixed_ambiguous_task_right_after_one_ask():
    seed, pairs, qx, qy, rule = _fixed("mirror_h", 2, "ambiguous")
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert len(res["asks"]) == 1
    ask = res["asks"][0]
    assert ask["separates"] is True
    assert ask["after"] < ask["before"]
    assert ask["reply"] == ci.grid_text(rule(ci.parse_grid(ask["input"])))


def test_asking_reads_the_fixed_unread_task_right_after_one_ask():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    r0 = ci.solve(pairs, qx)
    assert r0["status"] == "unread" and r0["answer"] is None
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert 1 <= len(res["asks"]) <= CA.MAX_ASKS
    assert res["asks"][0]["status"] != "unread"


def test_the_no_output_control_removes_output_survivors():
    c = CA._no_output_control()
    assert c["first_reply_none"] is True
    assert c["before"] > 0 and c["after"] == 0
    assert c["all_outputs_removed"] is True
    assert c["grade"] != "wrong"
    assert c["final"] == "unsolved"


def test_the_tool_ambiguous_refusal_names_the_input():
    seed, pairs, qx, qy, rule = _fixed("mirror_h", 2, "ambiguous")
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "ambiguous"
    assert "another demonstration would decide" in text
    assert "to settle it, give the output for " in text
    assert fig.get("ask") and fig.get("ask_separates") is True
    assert fig["ask"] in text
    arg = (" ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(qx))
    t = run_tool("tool induce " + arg)
    assert not t.ok and t.figures.get("ask") == fig["ask"]


def test_the_tool_unread_refusal_names_the_input():
    seed, pairs, qx, qy, rule = _fixed("recolour_by_size", 2, "unread")
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "unread"
    assert "unread_fitted_refuses" in text
    assert "a demonstration showing it would decide" in text
    assert "give the output for " in text
    assert fig.get("ask") and fig["ask"] in text


def test_answered_colour_task_is_unchanged():
    pairs, query, why = ci.parse_task(_RECOLOUR)
    assert why == ""
    ok, text, fig = ci.induce_colour_text(pairs, query)
    assert ok and fig["answer"] == "430/050"
    assert "ask" not in fig and "to settle it" not in text


def test_stored_report_and_marks():
    stored = CA.load()
    assert stored is not None, "run python3 -m glm_universal.evaluation.colour_ask --store"
    assert stored["taken"] == "2026-12-23"
    assert stored["fresh"] is False
    a = stored["after_asking"]
    assert a["right"] == 109 and a["wrong"] == 0 and a["still_refused"] == 13
    assert a["asks"] == 130 and a["one_ask_right"] == 109
    assert stored["baseline"]["refusals"] == 122
    assert stored["baseline"]["ambiguous"] == 98
    assert stored["baseline"]["unread"] == 24
    assert stored["marks"]["Q1"] and stored["marks"]["Q2"]
    assert stored["marks"]["Q3"] and stored["marks"]["Q4"]
    assert stored["marks"]["Q5"] is False          # the recorded miss
    assert stored["marks"]["Q6"] and stored["marks"]["Q7"]
    assert stored["marks"]["Q8"] is True
    assert stored["met"] == 7 and stored["marks_taken"] == 8
    assert stored["exactness"]["total_float_sites"] == 0
    assert stored["exactness"]["total_certain_float_divisions"] == 0
    assert stored["phase_481"]["fresh"] is True


def test_changed_modules_have_no_floats_or_float_divisions():
    for rel in ("reasoning/colour_induction.py",
                "reasoning/colour_induction_study.py",
                "evaluation/colour_ask.py"):
        path = PACKAGE / rel
        assert sum(exactness.module_float_sites(path).values()) == 0, rel
        assert not exactness.module_certain_float_divisions(path), rel
