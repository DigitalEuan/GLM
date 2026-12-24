"""Tests for routing a shape-mixed task to the colour solver (Phase 486,
``COLOUR_ROUTE_STUDY``, marks N1-N8 and E1).

*Created 23 December 2026 (Phase 486).*

*Last altered 24 December 2026 (Phase 505: the live ask loop also asks an ``untested`` refusal through the shipped readable fitted probe of `COLOUR_INDUCTION_STUDY.md` §28 and reads 162 right, 0 wrong, 164 asks; the stored Phase 486 report stays unchanged).*

*Last altered 24 December 2026 (Phase 503: the live fixed tool check moves `mirror_h` 2024 to `120/000` and `recolour_by_size` 2023 to `990/000/009`, and the live ask loop over the 1,350 in-vocabulary queries moves to 147 right, 0 wrong, 149 asks after the shipped count-probe ordering of `COLOUR_INDUCTION_STUDY.md` §26; the stored Phase 486 report stays unchanged as the record).*

*Last altered 23 December 2026 (Phase 494: the Phase 481 stored-report pin's `arc_right` list gains `d43fd935` after the line-drawing operator `lines_to_hub` of `COLOUR_INDUCTION_STUDY.md` §17; the synthetic figures stay 1,183 right, 0 wrong, 167 refused of 1,350 and 0 right, 0 wrong, 450 refused of 450).*

*Last altered 23 December 2026 (Phase 493: the Phase 481 stored-report pin's `arc_right` list gains `5521c0d9` after the per-object operator `lift_objects` of `COLOUR_INDUCTION_STUDY.md` §16; the synthetic figures stay 1,183 right, 0 wrong, 167 refused of 1,350 and 0 right, 0 wrong, 450 refused of 450).*

*Last altered 23 December 2026 (Phase 492: the Phase 481 stored-report pin
moves to the retaken report after the in-vocabulary families `chain3` and
`chain4` join the set: in vocabulary 1,350 queries, 1,183 right, 0 wrong, 167
refused; outside 450 queries, 0 right, 0 wrong, 450 refused; the ask loop
stays 137 right, 0 wrong and 151 asks).*

*Last altered 23 December 2026 (Phase 491: the Phase 481 stored-report pin
moves to the retaken report after the out-of-vocabulary family
`recolour_by_exact_size` joins the set: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 450 queries, 0 right, 0 wrong, 450
refused; 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 490: the Phase 481 stored-report pin
moves to the retaken report after `count_bar` moved in vocabulary and
`diagonal_line` replaced it outside: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 360 queries, 0 right, 0 wrong, 360
refused; 10 of 12 marks with C4 and L missed; the live ask loop now covers the
1,170 in-vocabulary queries and reads 137 right, 0 wrong and 151 asks).*

*Last altered 23 December 2026 (Phase 489: the Phase 481 stored-report pin
moves to 65 right, 0 wrong, 295 refused outside, 10 of 12 marks with C4 and L
missed, after `bar_of_objects` of `COLOUR_INDUCTION_STUDY.md` §12).*

*Last altered 23 December 2026 (Phase 488: the Phase 481 stored-report pin
moves to the eight ARC right tasks of the retaken report after the three new
colour-induction families of `COLOUR_INDUCTION_STUDY.md` §11).*

The boundary is ``enclosed_fill`` seed 3008 at three demonstrations: colours
0 and 1, four grids of shapes 7x7, 5x7, 5x5 and 6x7.  The tests pin the rule,
the named task through ``tool induce``, the unchanged 200 pipeline-kit binary
queries, the unchanged fixed tool tasks and ask loop, the stored reports and
the exactness.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.evaluation import colour_route as cr
from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import colour_induction_study as cis
from glm_universal.reasoning import pipeline_kit as pk
from glm_universal.reasoning.exactness import (module_certain_float_divisions,
                                               module_float_sites)
from glm_universal.runtime import colour_question as cq
from glm_universal.runtime import toolbox as tb
from glm_universal.runtime.conversation import Conversation
from glm_universal.runtime.session import GeometricSession

_BINARY = "10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10"
_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"
_NAMED_ANSWER = "0001110/0001110/0001110/0001110/0001110/0001110"


def _has_float(value) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_has_float(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(v) for v in value)
    return False


def test_named_boundary_task_routes_and_answers():
    pairs, (qx, qy), _rule = cis.task_with_rule(*cr.NAMED)
    shapes = sorted({(len(g), len(g[0])) for p in pairs for g in p}
                    | {(len(qx), len(qx[0]))})
    colours = sorted({v for g in [g for p in pairs for g in p] + [qx]
                      for row in g for v in row})
    assert shapes == [(5, 5), (5, 7), (6, 7), (7, 7)]
    assert colours == [0, 1]
    assert cr._old_is_colour_task(pairs, qx) is False
    assert ci.is_colour_task(pairs, qx) is True
    assert ci.grid_text(qy) == _NAMED_ANSWER
    arg = " ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                     for a, b in pairs) + " ? " + ci.grid_text(qx)
    t = tb.run_tool("tool induce " + arg)
    assert t.ok and t.figures.get("solver") == "colour"
    assert t.figures.get("status") == "answered"
    assert t.figures.get("answer") == _NAMED_ANSWER
    assert "ask" not in t.figures
    assert t.text.startswith(
        f"induce (colour): {_NAMED_ANSWER}, given by every one of the")
    ok, text, fig = ci.induce_tool_text(arg)
    assert ok and fig.get("answer") == _NAMED_ANSWER
    assert fig.get("solver") == "colour"
    assert tb._colour_reason(pairs, qx) == "grids of 4 different shapes"


def test_rule_controls():
    bp, bq, _ = ci.parse_task(_BINARY)
    rp, rq, _ = ci.parse_task(_RECOLOUR)
    assert ci.is_colour_task(bp, bq) is False
    assert ci.is_colour_task(rp, rq) is True
    assert tb._colour_reason(bp, bq) == ""
    assert "colours" in tb._colour_reason(rp, rq)
    mixed_pairs = [(((0,),), ((1,),))]
    mixed_query = ((0, 0), (0, 1))
    assert ci.is_colour_task(mixed_pairs, mixed_query) is True
    assert tb._colour_reason(mixed_pairs, mixed_query) == \
        "grids of 2 different shapes"
    one_pairs = [(((0, 0),), ((1, 1),))]
    one_query = ((0, 1),)
    assert ci.is_colour_task(one_pairs, one_query) is False
    sp, sq, _ = ci.parse_task("01 -> 0011/0011 ? 10")
    assert ci.is_colour_task(sp, sq) is True


def test_pipeline_kit_binary_queries_unchanged():
    b = cr._binary()
    assert b["queries"] == 200
    assert b["same_router"] == 200
    assert b["same_tool"] == 200
    assert b["routed_to_colour"] == 0
    assert b["shape_mixed"] == 0
    assert b["pipeline_status"] == {"ambiguous": 9, "answered": 191}
    fixed = b["fixed"]
    assert fixed["is_colour_task"] is False
    assert fixed["tool_ok"] == fixed["pipeline_ok"]
    assert fixed["tool_text_matches"] is True
    assert fixed["tool_figures_match"] is True
    assert fixed["induce_tool_text_matches"] is True
    want = pk.induce_text(_BINARY)
    got = tb.run_tool("tool induce " + _BINARY)
    assert (got.ok, got.text) == want[:2]


def test_stored_report_marks_and_figures():
    stored = cr.load()
    assert stored is not None
    assert stored["taken"] == "2026-12-23" and stored["fresh"] is False
    marks = stored["marks"]
    assert marks["N3"] is False
    for key in ("N1", "N2", "N4", "N5", "N6", "N7", "N8", "E1"):
        assert marks[key] is True, key
    assert stored["met"] == 8 and stored["marks_taken"] == 9
    assert _has_float(stored) is False
    named = stored["named"]
    assert named["shapes"] == [[5, 5], [5, 7], [6, 7], [7, 7]]
    assert named["colours"] == [0, 1]
    assert named["old_route"] is False and named["new_route"] is True
    assert named["pipeline_status"] == "unsolved"
    assert named["pipeline_tried"] == 0
    assert named["tool_ok"] is True
    assert named["tool_solver"] == "colour"
    assert named["tool_answer"] == _NAMED_ANSWER
    inv = stored["in_vocab"]
    assert inv["old_colour"] == 1079 and inv["new_colour"] == 1080
    assert inv["changes"] == [{"family": "enclosed_fill", "seed": 3008,
                               "demos": 3, "old": False, "new": True,
                               "shapes": [[5, 5], [5, 7], [6, 7], [7, 7]],
                               "colours": [0, 1]}]
    assert inv["tool"] == {"right": 938, "wrong": 0, "refused": 142,
                           "refused_status": {"ambiguous": 98, "unread": 24,
                                              "untested": 15, "unsolved": 5}}
    assert inv["baseline"] == {"answered": 938, "ambiguous": 98,
                               "unread": 24, "untested": 15, "unsolved": 5}
    outv = stored["out_vocab"]
    assert outv["old_colour"] == 353 and outv["new_colour"] == 360
    assert len(outv["changes_to_colour"]) == 7
    assert outv["changes_to_binary"] == []
    assert all(c["family"] == "hollow" for c in outv["changes"])
    assert stored["ask_loop"] == {"right": 122, "wrong": 0, "asks": 123}
    assert stored["binary"]["same_router"] == 200
    assert stored["binary"]["same_tool"] == 200
    assert stored["binary"]["routed_to_colour"] == 0
    text = cr.render(stored)
    assert "N3 NOT met" in text and "8 of 9 marks" in text


def test_phase_481_report_fresh_and_unchanged():
    assert cis.state()["verdict"] == "current"
    r = cis.current()
    assert r is not None
    ins = r["synthetic"]["totals"]["shipped"]["in"]
    outs = r["synthetic"]["totals"]["shipped"]["out"]
    assert ins == {"queries": 1350, "right": 1188, "wrong": 0, "refused": 162}
    assert outs == {"queries": 450, "right": 0, "wrong": 0, "refused": 450}
    assert r["arc"]["right"] == ["00dbd492", "1e0a9b12", "45737921",
                                 "5521c0d9", "7953d61e", "a85d4709",
                                 "ae58858e", "b91ae062", "d43fd935",
                                 "d631b094"]
    assert r["arc"]["wrong"] == []
    b = r["binary"]
    assert (b["same_router"], b["same_tool"], b["routed_to_colour"]) == \
        (200, 200, 0)
    assert r["met"] == 11 and r["taken"] == 12
    assert sorted(k for k, v in r["marks"].items() if not v) == ["L"]


def test_phases_482_to_485_reports_unchanged():
    ok, info = cr._phase_482_unchanged()
    assert ok and info["met"] == 7 and info["Q5"] is False
    ok, info = cr._phase_483_unchanged()
    assert ok and info["right"] == 120 and info["still_refused"] == 2
    ok, info = cr._phase_484_unchanged()
    assert ok and info["right"] == 122 and info["asks"] == 123
    ok, info = cr._phase_485_unchanged()
    assert ok and info["right"] == 122 and info["replies"] == 123
    assert info["total_right"] == 1059 and info["total_refused"] == 21


def test_fixed_tool_tasks_unchanged():
    tool = cr._tool_fixed()
    assert all(tool["checks"].values())
    assert tool["rows"]["mirror_h_2001"]["ask"] == "100/000"
    assert tool["rows"]["recolour_by_size_2000"]["status"] == "unread"
    assert tool["rows"]["mirror_h_2024"]["ask"] == "120/000"
    assert tool["rows"]["recolour_by_size_2023"]["ask"] == "990/000/009"
    pairs, query, _ = ci.parse_task(_RECOLOUR)
    ok, _text, fig = ci.induce_colour_text(pairs, query)
    assert ok and fig.get("answer") == "430/050"
    assert fig.get("solver") == "colour"


def test_ask_loop_with_count_bar_in_vocabulary():
    # Phase 490 moved count_bar in; Phases 491-492 widened the set to 1,350
    # queries; Phase 503 ships the count-probe ask ordering.
    assert cr._ask_loop() == {"right": 162, "wrong": 0, "asks": 164}


def test_named_task_through_conversation_answers_without_question():
    named = cr._named()
    conv = Conversation(session=GeometricSession())
    sol = conv.ask("tool induce " + named["arg"])
    assert sol.ok
    assert dict(sol.payload).get("figures", {}).get("answer") == _NAMED_ANSWER
    assert conv.turns[0].question is None
    assert conv.open_ties() == ()
    assert cq.question_from_text("tool induce " + named["arg"]) is None


def test_exactness_on_changed_modules():
    root = Path(cr.__file__).resolve().parents[1]
    for rel in ("reasoning/colour_induction.py", "runtime/toolbox.py",
                "evaluation/colour_route.py"):
        path = root / rel
        assert module_float_sites(path) == {}, rel
        assert len(module_certain_float_divisions(path)) == 0, rel
