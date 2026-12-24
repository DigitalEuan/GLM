"""Focused tests for the two-probe fallback ask on colour tasks
(Phase 484, COLOUR_ASK_POOL_STUDY).

Created 23 December 2026 (Phase 484).

*Last altered 24 December 2026 (Phase 503: the live fixed-task tests follow
the shipped count-probe ask of `COLOUR_INDUCTION_STUDY.md` §26; the legacy
Phase 484 choices stay tested with `count_probes=False` and the stored Phase
484 report stays unchanged as the record).*
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_ask as CA
from glm_universal.evaluation import colour_ask_pool as CP
from glm_universal.evaluation import colour_ask_read as CR
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import run_tool

PACKAGE = Path(__file__).resolve().parents[1]
_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"
_BAR9 = "990000/000000/000000/000000/000000/000000/000000"


def _task(fam, seed, d):
    pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
    return pairs, qx, qy, rule


def test_fallback_pool_is_the_declared_two_probes():
    pairs, qx, qy, rule = _task("mirror_h", 2024, 2)
    probes = ci.fallback_pool(pairs, qx)
    assert [ci.grid_text(g) for g in probes] == ["110/000", "120/000"]
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    probes = ci.fallback_pool(pairs, qx)
    assert [ci.grid_text(g) for g in probes] == [
        _BAR9, "910000/000000/000000/000000/000000/000000/000000"]
    for g in probes:
        assert len(g) == len(qx) and len(g[0]) == len(qx[0])
        assert g != qx and all(g != a for a, _ in pairs)


def test_base_pool_choice_is_used_when_it_has_a_usable_grid():
    pairs, qx, qy, rule = _task("mirror_h", 2001, 2)
    assert ci.grid_text(ci.ask_choice(pairs, qx)["input"]) == "100/000"
    assert (ci.ask_choice(pairs, qx)["input"]
            == ci.ask_choice(pairs, qx, fallback=False)["input"])
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    assert ci.grid_text(ci.ask_choice(pairs, qx, fallback=False)["input"]) \
        == "990/000/009"
    assert ci.ask_choice(pairs, qx, fallback=False, count_probes=False) is None
    assert ci.ask_choice(pairs, qx, count_probes=False) is not None


def test_mirror_h_2024_resolves_in_one_ask_and_legacy_in_two():
    pairs, qx, qy, rule = _task("mirror_h", 2024, 2)
    assert ci.solve(pairs, qx)["status"] == "ambiguous"
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert [a["input"] for a in res["asks"]] == ["120/000"]
    assert len(res["asks"]) == 1
    assert res["asks"][0]["separates"] is True
    assert res["asks"][0]["before"] == 7 and res["asks"][0]["after"] == 4
    legacy = ci.ask_loop(pairs, qx, rule, count_probes=False)
    assert legacy["status"] == "answered" and legacy["answer"] == qy
    assert [a["input"] for a in legacy["asks"]] == ["100/000", "120/000"]
    assert legacy["asks"][1]["separates"] is True
    assert legacy["asks"][1]["after"] < legacy["asks"][1]["before"]
    base = ci.ask_loop(pairs, qx, rule, fallback=False, count_probes=False)
    assert base["status"] == "ambiguous" and len(base["asks"]) == 1
    assert base["no_input"] is True


def test_recolour_by_size_2023_resolves_in_one_ask():
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    assert ci.solve(pairs, qx)["status"] == "ambiguous"
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and res["answer"] == qy
    assert [a["input"] for a in res["asks"]] == ["990/000/009"]
    assert len(res["asks"]) == 1
    ask = res["asks"][0]
    assert ask["separates"] is True
    assert ask["before"] == 2 and ask["after"] == 1
    legacy = ci.ask_loop(pairs, qx, rule, count_probes=False)
    assert legacy["status"] == "answered" and legacy["answer"] == qy
    assert [a["input"] for a in legacy["asks"]] == [_BAR9]
    base = ci.ask_loop(pairs, qx, rule, fallback=False, count_probes=False)
    assert base["status"] == "ambiguous" and base["asks"] == []
    assert base["no_input"] is True


def test_phase_483_fixed_tool_tasks_are_unchanged():
    pairs, qx, qy, rule = _task("mirror_h", 2001, 2)
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "ambiguous"
    assert fig["ask"] == "100/000" and fig["ask_separates"] is True
    assert "to settle it, give the output for 100/000" in text
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and len(res["asks"]) == 1
    pairs, qx, qy, rule = _task("recolour_by_size", 2000, 2)
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "unread"
    assert fig["ask"] == "000000/090000/900000/000099/999099/000000"
    assert fig["ask_separates"] is False
    assert "to read it, give the output for " in text
    res = ci.ask_loop(pairs, qx, rule)
    assert res["status"] == "answered" and len(res["asks"]) == 1


def test_tool_on_residual_tasks_uses_the_shipped_choice():
    pairs, qx, qy, rule = _task("recolour_by_size", 2023, 2)
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["status"] == "ambiguous"
    assert fig["ask"] == "990/000/009" and fig["ask_separates"] is True
    assert "to settle it, give the output for 990/000/009" in text
    arg = (" ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(qx))
    t = run_tool("tool induce " + arg)
    assert not t.ok and t.figures.get("ask") == "990/000/009"
    pairs, qx, qy, rule = _task("mirror_h", 2024, 2)
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    assert not ok and fig["ask"] == "120/000"
    assert fig["ask_separates"] is True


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
    stored = CP.load()
    assert stored is not None, \
        "run python3 -m glm_universal.evaluation.colour_ask_pool --store"
    assert stored["taken"] == "2026-12-23"
    assert stored["fresh"] is False
    assert stored["baseline"]["statuses"] == {
        "answered": 938, "ambiguous": 98, "unread": 24,
        "untested": 15, "unsolved": 5}
    assert stored["baseline"]["refusals"] == 122
    a = stored["after_asking"]
    assert a["right"] == 122 and a["wrong"] == 0 and a["still_refused"] == 0
    assert a["asks"] == 123 and a["one_ask_right"] == 121
    assert a["first_no_input"] == 1
    assert a["separating_asks"] == 111 and a["reading_asks"] == 24
    assert not a["separating_exceptions"] and not a["reading_unresolved"]
    assert a["no_output_replies"] == 0
    u = stored["baseline_unread"]
    assert u == {"unread": 24, "right": 24, "wrong": 0, "still_unread": 0}
    c = stored["control_no_fallback"]
    assert c["right"] == 120 and c["wrong"] == 0 and c["still_refused"] == 2
    assert c["traces_unchanged"] == 120 and not c["trace_mismatches"]
    cb = stored["cost_bound"]
    assert cb["candidates_per_ask_max"] == 23
    assert cb["candidates_per_query_max"] == 69
    assert cb["max_candidates_seen"] == 23
    mirror = stored["residual_tasks"]["mirror_h_2024"]
    assert mirror["grade"] == "right" and mirror["asks"] == 2
    assert mirror["ask_inputs"] == ["100/000", "120/000"]
    assert mirror["second_choice"]["decides"] is True
    recolour = stored["residual_tasks"]["recolour_by_size_2023"]
    assert recolour["grade"] == "right" and recolour["asks"] == 1
    assert recolour["ask_inputs"] == [_BAR9]
    assert recolour["first_choice"]["separates"] is True
    assert recolour["first_choice"]["decides"] is True
    assert all(stored["marks"].values()), stored["marks"]
    assert stored["met"] == 8 and stored["marks_taken"] == 8
    assert stored["phase_481"]["fresh"] is True
    assert stored["phase_481"]["met"] == 9
    assert stored["phase_482"]["Q5"] is False
    assert stored["phase_483"]["right"] == 120
    assert stored["phase_483"]["still_refused"] == 2
    assert stored["phase_483"]["met"] == 8
    assert stored["exactness"]["total_float_sites"] == 0
    assert stored["exactness"]["total_certain_float_divisions"] == 0


def test_phase_483_and_482_reports_are_unchanged():
    old = CR.load()
    assert old is not None
    assert old["taken"] == "2026-12-23" and old["fresh"] is False
    a = old["after_asking"]
    assert a["right"] == 120 and a["wrong"] == 0 and a["still_refused"] == 2
    assert a["asks"] == 121 and a["one_ask_right"] == 120
    assert old["met"] == 8 and old["marks_taken"] == 8
    older = CA.load()
    assert older is not None
    a = older["after_asking"]
    assert a["right"] == 109 and a["wrong"] == 0 and a["still_refused"] == 13
    assert a["asks"] == 130 and a["one_ask_right"] == 109
    assert older["marks"]["Q5"] is False and older["met"] == 7


def test_changed_modules_have_no_floats_or_float_divisions():
    for rel in ("reasoning/colour_induction.py",
                "reasoning/colour_induction_study.py",
                "evaluation/colour_ask_pool.py"):
        path = PACKAGE / rel
        assert sum(exactness.module_float_sites(path).values()) == 0, rel
        assert not exactness.module_certain_float_divisions(path), rel
