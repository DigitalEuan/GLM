"""``glm_universal.evaluation.colour_route`` -- routing a shape-mixed task to
the colour solver, the Phase 485 boundary at ``is_colour_task``
(Phase 486, ``studies/COLOUR_ROUTE_STUDY.md``).

Created 23 December 2026 (Phase 486).

*Last altered 24 December 2026 (Phase 505: the live ask loop also asks an
``untested`` refusal through the shipped readable fitted probe of
`COLOUR_INDUCTION_STUDY.md` §28 and reads 162 right, 0 wrong, 164 asks; the
stored Phase 486 report stays unchanged as the record).*

*Last altered 24 December 2026 (Phase 503: the live fixed tool checks follow
the shipped count-probe ask of `COLOUR_INDUCTION_STUDY.md` §26:
`recolour_by_size` 2023 asks `990/000/009` and `mirror_h` 2024 asks
`120/000`; the stored Phase 486 report and its ask loop (`122 right, 123
asks`) stay unchanged as the record, while the live ask loop over the 1,350
queries reads 147 right, 149 asks).*

The stored colour-induction generator's in-vocabulary set (1,080 queries) and
out-of-vocabulary set (360 queries) are swept with the old Phase 178 routing
rule and the new rule of :func:`glm_universal.reasoning.colour_induction.is_colour_task`
(a task is a colour task when some cell is not 0 or 1, when its grids do not
all share one shape, or when a demonstration changes shape).  Every
in-vocabulary query is run through ``induce_tool_text`` and graded against
its stored truth; the named task ``enclosed_fill`` seed 3008 at three
demonstrations, the 200 pipeline-kit binary queries, the four fixed tool
tasks, the ask loop, the conversation on the named task, the Phase 481
report and the Phase 482-485 stored reports are checked beside it.

Integers, tuples and strings only (D7).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..reasoning import colour_induction as ci
from ..reasoning import colour_induction_study as cis
from ..reasoning import pipeline_kit as pk
from ..reasoning.exactness import (module_certain_float_divisions,
                                   module_float_sites)
from ..runtime import colour_question as cq
from ..runtime import toolbox as tb
from ..runtime.conversation import Conversation
from ..runtime.session import GeometricSession
from . import colour_ask as CA
from . import colour_ask_pool as CP
from . import colour_ask_read as CR
from . import colour_conversation as CC

__all__ = [
    "IN_VOCAB", "OUT_VOCAB", "DEMOS", "QUERIES", "TAKEN", "NAMED",
    "EXPECTED_PHASE_481", "EXPECTED_PHASE_482", "EXPECTED_PHASE_483",
    "EXPECTED_PHASE_484", "EXPECTED_PHASE_485", "measure",
    "colour_route_report", "render", "store_path", "save", "load", "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
OUT_VOCAB: Tuple[str, ...] = cis.OUT_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
TAKEN = "2026-12-23"
NAMED = ("enclosed_fill", 3008, 3)

_BINARY = "10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10"
_RECOLOUR = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"
_RECOLOUR_ANSWER = "430/050"
_NAMED_ANSWER = "0001110/0001110/0001110/0001110/0001110/0001110"
_BAR9 = "990000/000000/000000/000000/000000/000000/000000"

EXPECTED_PHASE_481: Dict[str, object] = {
    "in": {"queries": 1080, "right": 938, "wrong": 0, "refused": 142},
    "out": {"queries": 360, "right": 28, "wrong": 10, "refused": 322},
    "arc_right": ["1e0a9b12", "a85d4709", "ae58858e", "b91ae062", "d631b094"],
    "binary_same_router": 200, "binary_same_tool": 200,
    "binary_routed_to_colour": 0,
    "met": 9, "taken": 12, "missed": ["C3", "C4", "L"],
}

EXPECTED_PHASE_482: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "right": 109, "wrong": 0, "still_refused": 13,
    "asks": 130, "one_ask_right": 109,
    "refusals": 122, "ambiguous": 98, "unread": 24,
    "met": 7, "marks_taken": 8, "Q5": False, "Q8": True,
}

EXPECTED_PHASE_483: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "right": 120, "wrong": 0, "still_refused": 2,
    "asks": 121, "one_ask_right": 120,
    "refusals": 122, "ambiguous": 98, "unread": 24,
    "statuses": {"answered": 938, "ambiguous": 98, "unread": 24,
                 "untested": 15, "unsolved": 5},
    "unread_right": 24, "unread_still": 0, "unread_wrong": 0,
    "separating_asks": 109, "reading_asks": 24,
    "met": 8, "marks_taken": 8,
}

EXPECTED_PHASE_484: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "right": 122, "wrong": 0, "still_refused": 0,
    "asks": 123, "one_ask_right": 121,
    "refusals": 122, "ambiguous": 98, "unread": 24,
    "met": 8, "marks_taken": 8,
    "max_candidates_seen": 23,
}

EXPECTED_PHASE_485: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "questions": 123, "tasks_questioned": 122,
    "settle": 111, "read": 12,
    "replies": 123, "right": 122, "wrong": 0, "still_refused": 0,
    "total_right": 1059, "total_wrong": 0, "total_refused": 21,
    "met": 8, "marks_taken": 8,
}


def _shape(g) -> Tuple[int, int]:
    return (len(g), len(g[0]) if g else 0)


def _old_is_colour_task(pairs, query) -> bool:
    """The Phase 178 routing rule: a colour other than 0 or 1, or a
    demonstration pair that changes shape."""
    grids = [g for p in pairs for g in p] + [query]
    if any(v not in (0, 1) for g in grids for row in g for v in row):
        return True
    return any(_shape(a) != _shape(b) for a, b in pairs)


def _task_arg(pairs, query) -> str:
    return " ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(query)


def _shapes_of(pairs, query) -> List[List[int]]:
    grids = [g for p in pairs for g in p] + [query]
    return [[h, w] for h, w in sorted({_shape(g) for g in grids})]


def _colours_of(pairs, query) -> List[int]:
    grids = [g for p in pairs for g in p] + [query]
    return sorted({v for g in grids for row in g for v in row})


def _named() -> Dict[str, object]:
    """The named boundary task: enclosed_fill seed 3008 at 3 demonstrations."""
    fam, seed, demos = NAMED
    pairs, (qx, qy), _rule = cis.task_with_rule(fam, seed, demos)
    arg = _task_arg(pairs, qx)
    truth = ci.grid_text(qy)
    old = _old_is_colour_task(pairs, qx)
    new = ci.is_colour_task(pairs, qx)
    r = ci.solve(pairs, qx)
    answer = None if r.get("answer") is None else ci.grid_text(r["answer"])
    ok_pk, text_pk, fig_pk = pk.induce_text(arg)
    ok_t, text_t, fig_t = ci.induce_tool_text(arg)
    t = tb.run_tool("tool induce " + arg)
    reason = tb._colour_reason(pairs, qx)
    return {
        "family": fam, "seed": seed, "demos": demos,
        "grids": [_grid_text(g) for p in pairs for g in p] + [ci.grid_text(qx)],
        "truth": truth, "shapes": _shapes_of(pairs, qx),
        "colours": _colours_of(pairs, qx),
        "old_route": old, "new_route": new,
        "colour_status": r["status"], "colour_answer": answer,
        "colour_survivors": list(r.get("survivors", [])),
        "pipeline_status": fig_pk.get("status"),
        "pipeline_tried": fig_pk.get("tried"),
        "pipeline_ok": ok_pk,
        "induce_tool_text_ok": ok_t,
        "induce_tool_text_answer": fig_t.get("answer"),
        "induce_tool_text_solver": fig_t.get("solver"),
        "tool_ok": t.ok, "tool_answer": t.figures.get("answer"),
        "tool_solver": t.figures.get("solver"),
        "tool_status": t.figures.get("status"),
        "tool_text": t.text,
        "tool_has_ask": "ask" in t.figures,
        "reason": reason,
        "arg": arg,
    }


def _grid_text(g) -> str:
    return ci.grid_text(g)


def _controls() -> Dict[str, object]:
    """The routing controls: fixed binary, fixed recolour, made 0/1 tasks."""
    bp, bq, _ = ci.parse_task(_BINARY)
    rp, rq, _ = ci.parse_task(_RECOLOUR)
    mix_pairs = [(((0,),), ((1,),))]
    mix_query = ((0, 0), (0, 1))
    one_pairs = [(((0, 0),), ((1, 1),))]
    one_query = ((0, 1),)
    shape_change = "01 -> 0011/0011 ? 10"
    sp, sq, _ = ci.parse_task(shape_change)
    values = {
        "binary_false": ci.is_colour_task(bp, bq) is False,
        "recolour_true": ci.is_colour_task(rp, rq) is True,
        "mixed_01_true": ci.is_colour_task(mix_pairs, mix_query) is True,
        "one_shape_01_false": ci.is_colour_task(one_pairs, one_query) is False,
        "shape_change_pair_true": ci.is_colour_task(sp, sq) is True,
    }
    return {
        "checks": values,
        "reasons": {
            "binary": tb._colour_reason(bp, bq),
            "recolour": tb._colour_reason(rp, rq),
            "mixed_01": tb._colour_reason(mix_pairs, mix_query),
        },
    }


def _in_vocab() -> Dict[str, object]:
    old_colour = new_colour = 0
    changes: List[Dict[str, object]] = []
    changes_to_colour: List[List[object]] = []
    changes_to_binary: List[List[object]] = []
    one_shape_01_colour = 0
    shaped_mixed_colour = 0
    baseline: Dict[str, int] = {}
    refusing: Dict[str, int] = {}
    right = wrong = refused = 0
    refused_status: Dict[str, int] = {}
    by_family: Dict[str, Dict[str, int]] = {}
    for fam in IN_VOCAB:
        by_family[fam] = {"queries": 0, "right": 0, "wrong": 0, "refused": 0}
        for d in DEMOS:
            for q in range(QUERIES):
                seed = q + 1000 * d
                pairs, (qx, qy) = cis.task(fam, seed, d)
                old = _old_is_colour_task(pairs, qx)
                new = ci.is_colour_task(pairs, qx)
                old_colour += old
                new_colour += new
                colours = _colours_of(pairs, qx)
                shapes = _shapes_of(pairs, qx)
                if new:
                    if len(shapes) > 1:
                        shaped_mixed_colour += 1
                    if set(colours) <= {0, 1} and len(shapes) == 1:
                        one_shape_01_colour += 1
                if old != new:
                    changes.append({"family": fam, "seed": seed, "demos": d,
                                    "old": old, "new": new,
                                    "shapes": shapes, "colours": colours})
                    row = [fam, seed, d, old, new]
                    if new:
                        changes_to_colour.append(row)
                    else:
                        changes_to_binary.append(row)
                r0 = ci.solve(pairs, qx)
                baseline[r0["status"]] = baseline.get(r0["status"], 0) + 1
                if r0["status"] in ("ambiguous", "unread"):
                    refusing[r0["status"]] = refusing.get(r0["status"], 0) + 1
                arg = _task_arg(pairs, qx)
                ok, _text, fig = ci.induce_tool_text(arg)
                by_family[fam]["queries"] += 1
                if ok:
                    if fig.get("answer") == ci.grid_text(qy):
                        right += 1
                        by_family[fam]["right"] += 1
                    else:
                        wrong += 1
                        by_family[fam]["wrong"] += 1
                else:
                    refused += 1
                    by_family[fam]["refused"] += 1
                    st = str(fig.get("status", "other"))
                    refused_status[st] = refused_status.get(st, 0) + 1
    return {
        "queries": 1080,
        "old_colour": old_colour, "old_binary": 1080 - old_colour,
        "new_colour": new_colour, "new_binary": 1080 - new_colour,
        "changes": changes,
        "changes_to_colour": changes_to_colour,
        "changes_to_binary": changes_to_binary,
        "shape_mixed_colour": shaped_mixed_colour,
        "one_shape_01_colour": one_shape_01_colour,
        "baseline": baseline, "refusing": refusing,
        "tool": {"right": right, "wrong": wrong, "refused": refused,
                 "refused_status": refused_status},
        "by_family": by_family,
    }


def _out_vocab() -> Dict[str, object]:
    old_colour = new_colour = 0
    changes: List[Dict[str, object]] = []
    to_colour: List[List[object]] = []
    to_binary: List[List[object]] = []
    for fam in OUT_VOCAB:
        for d in DEMOS:
            for q in range(QUERIES):
                seed = q + 1000 * d
                pairs, (qx, _qy) = cis.task(fam, seed, d)
                old = _old_is_colour_task(pairs, qx)
                new = ci.is_colour_task(pairs, qx)
                old_colour += old
                new_colour += new
                if old != new:
                    changes.append({"family": fam, "seed": seed, "demos": d,
                                    "old": old, "new": new,
                                    "shapes": _shapes_of(pairs, qx),
                                    "colours": _colours_of(pairs, qx)})
                    row = [fam, seed, d, old, new]
                    if new:
                        to_colour.append(row)
                    else:
                        to_binary.append(row)
    return {"queries": 360,
            "old_colour": old_colour, "old_binary": 360 - old_colour,
            "new_colour": new_colour, "new_binary": 360 - new_colour,
            "changes": changes, "changes_to_colour": to_colour,
            "changes_to_binary": to_binary}


def _binary() -> Dict[str, object]:
    """The 200 pipeline-kit binary queries and the fixed binary task."""
    report = cis.binary()
    names = sorted(pk.FAMILIES)
    shape_mixed = 0
    pk_status: Dict[str, int] = {}
    for q in range(cis.BINARY_QUERIES):
        name = names[q % len(names)]
        arg = cis._binary_arg(name, q // len(names))
        pairs, query, _ = ci.parse_task(arg)
        if pairs is None or query is None:
            continue
        if len(_shapes_of(pairs, query)) > 1:
            shape_mixed += 1
        _ok, _tx, fig = pk.induce_text(arg)
        st = str(fig.get("status"))
        pk_status[st] = pk_status.get(st, 0) + 1
    bp, bq, _ = ci.parse_task(_BINARY)
    want = pk.induce_text(_BINARY)
    b = tb.run_tool("tool induce " + _BINARY)
    t = ci.induce_tool_text(_BINARY)
    fixed = {
        "is_colour_task": ci.is_colour_task(bp, bq),
        "pipeline_ok": want[0],
        "tool_ok": b.ok, "tool_text_matches": b.text == want[1],
        "tool_figures_match": {k: v for k, v in b.figures.items()
                               if k not in ("source", "lean_files")}
                              == want[2],
        "tool_source": b.figures.get("source"),
        "induce_tool_text_matches": t == want,
    }
    return {
        "queries": report["queries"],
        "same_router": report["same_router"],
        "same_tool": report["same_tool"],
        "routed_to_colour": report["routed_to_colour"],
        "differ": report["differ"],
        "shape_mixed": shape_mixed,
        "pipeline_status": pk_status,
        "fixed": fixed,
    }


def _tool_fixed() -> Dict[str, object]:
    """The Phase 484 fixed tool tasks, unchanged."""
    rows: Dict[str, Dict[str, object]] = {}

    def one(name: str, fam: str, seed: int, d: int) -> None:
        pairs, (qx, qy), _rule = cis.task_with_rule(fam, seed, d)
        ok, text, fig = ci.induce_colour_text(pairs, qx)
        rows[name] = {"ok": ok, "status": fig.get("status"),
                      "ask": fig.get("ask"),
                      "ask_separates": fig.get("ask_separates"),
                      "answer": fig.get("answer"),
                      "text": text}

    one("mirror_h_2001", "mirror_h", 2001, 2)
    one("recolour_by_size_2000", "recolour_by_size", 2000, 2)
    one("recolour_by_size_2023", "recolour_by_size", 2023, 2)
    one("mirror_h_2024", "mirror_h", 2024, 2)
    pairs, query, why = ci.parse_task(_RECOLOUR)
    ok_a, text_a, fig_a = ci.induce_colour_text(pairs, query)
    checks = {
        "ambiguous_2001": (
            rows["mirror_h_2001"]["ok"] is False
            and rows["mirror_h_2001"]["status"] == "ambiguous"
            and rows["mirror_h_2001"]["ask"] == "100/000"
            and rows["mirror_h_2001"]["ask_separates"] is True
            and "to settle it, give the output for 100/000"
            in str(rows["mirror_h_2001"]["text"])),
        "unread_2000": (
            rows["recolour_by_size_2000"]["ok"] is False
            and rows["recolour_by_size_2000"]["status"] == "unread"
            and rows["recolour_by_size_2000"]["ask"]
            == "000000/090000/900000/000099/999099/000000"
            and rows["recolour_by_size_2000"]["ask_separates"] is False
            and "to read it, give the output for "
            in str(rows["recolour_by_size_2000"]["text"])),
        "fallback_2023": (
            rows["recolour_by_size_2023"]["ok"] is False
            and rows["recolour_by_size_2023"]["status"] == "ambiguous"
            and rows["recolour_by_size_2023"]["ask"] == "990/000/009"
            and rows["recolour_by_size_2023"]["ask_separates"] is True
            and "to settle it, give the output for 990/000/009"
            in str(rows["recolour_by_size_2023"]["text"])),
        "residual_2024": (
            rows["mirror_h_2024"]["ok"] is False
            and rows["mirror_h_2024"]["status"] == "ambiguous"
            and rows["mirror_h_2024"]["ask"] == "120/000"
            and rows["mirror_h_2024"]["ask_separates"] is True),
        "answered": (
            why == "" and ok_a is True
            and fig_a.get("answer") == _RECOLOUR_ANSWER
            and fig_a.get("solver") == "colour"
            and "ask" not in fig_a and "to read it" not in text_a
            and "to settle it" not in text_a),
    }
    return {"rows": rows, "checks": checks}


def _named_transcript(named: Dict[str, object]) -> Dict[str, object]:
    conv = Conversation(session=GeometricSession())
    sol = conv.ask("tool induce " + str(named["arg"]))
    answer = None
    if sol.ok:
        answer = dict(sol.payload).get("figures", {}).get("answer")
    return {
        "ok": sol.ok,
        "answer": answer,
        "question": conv.turns[0].question,
        "question_from_text": cq.question_from_text(
            "tool induce " + str(named["arg"])),
    }


def _ask_loop() -> Dict[str, int]:
    right = wrong = asks = 0
    for fam in IN_VOCAB:
        for d in DEMOS:
            for q in range(QUERIES):
                seed = q + 1000 * d
                pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
                if ci.solve(pairs, qx)["status"] not in ("ambiguous",
                                                         "unread",
                                                         "untested"):
                    continue
                loop = ci.ask_loop(pairs, qx, rule, max_asks=3)
                asks += len(loop["asks"])
                if loop["status"] == "answered":
                    if loop["answer"] == qy:
                        right += 1
                    else:
                        wrong += 1
    return {"right": right, "wrong": wrong, "asks": asks}


def _phase_481_ok() -> Tuple[bool, Dict[str, object]]:
    r = cis.current()
    if r is None:
        return False, {"fresh": False}
    ins = r["synthetic"]["totals"]["shipped"]["in"]
    outs = r["synthetic"]["totals"]["shipped"]["out"]
    b = r["binary"]
    exp = EXPECTED_PHASE_481
    ok = (ins == exp["in"] and outs == exp["out"]
          and r["arc"]["right"] == exp["arc_right"]
          and r["arc"]["wrong"] == []
          and b["same_router"] == exp["binary_same_router"]
          and b["same_tool"] == exp["binary_same_tool"]
          and b["routed_to_colour"] == exp["binary_routed_to_colour"]
          and r["met"] == exp["met"] and r["taken"] == exp["taken"]
          and sorted(k for k, v in r["marks"].items() if not v)
          == exp["missed"])
    return ok, {"fresh": True, "in": ins, "out": outs,
                "arc_right": r["arc"]["right"],
                "arc_wrong": r["arc"]["wrong"],
                "binary_same_router": b["same_router"],
                "binary_same_tool": b["same_tool"],
                "binary_routed_to_colour": b["routed_to_colour"],
                "met": r["met"], "taken": r["taken"],
                "missed": sorted(k for k, v in r["marks"].items() if not v)}


def _phase_482_unchanged() -> Tuple[bool, Dict[str, object]]:
    stored = CA.load()
    if stored is None:
        return False, {"stored": False}
    a = stored.get("after_asking", {})
    b = stored.get("baseline", {})
    exp = EXPECTED_PHASE_482
    marks = stored.get("marks", {})
    ok = (stored.get("taken") == exp["taken"]
          and stored.get("fresh") is exp["fresh"]
          and a.get("right") == exp["right"]
          and a.get("wrong") == exp["wrong"]
          and a.get("still_refused") == exp["still_refused"]
          and a.get("asks") == exp["asks"]
          and a.get("one_ask_right") == exp["one_ask_right"]
          and b.get("refusals") == exp["refusals"]
          and b.get("ambiguous") == exp["ambiguous"]
          and b.get("unread") == exp["unread"]
          and stored.get("met") == exp["met"]
          and stored.get("marks_taken") == exp["marks_taken"]
          and marks.get("Q5") is exp["Q5"] and marks.get("Q8") is exp["Q8"])
    info = {"stored": True, "taken": stored.get("taken"),
            "fresh": stored.get("fresh"),
            "right": a.get("right"), "wrong": a.get("wrong"),
            "still_refused": a.get("still_refused"),
            "asks": a.get("asks"), "one_ask_right": a.get("one_ask_right"),
            "refusals": b.get("refusals"),
            "ambiguous": b.get("ambiguous"), "unread": b.get("unread"),
            "met": stored.get("met"),
            "marks_taken": stored.get("marks_taken"),
            "Q5": marks.get("Q5"), "Q8": marks.get("Q8")}
    return ok, info


def _phase_483_unchanged() -> Tuple[bool, Dict[str, object]]:
    stored = CR.load()
    if stored is None:
        return False, {"stored": False}
    a = stored.get("after_asking", {})
    b = stored.get("baseline", {})
    u = stored.get("baseline_unread", {})
    exp = EXPECTED_PHASE_483
    ok = (stored.get("taken") == exp["taken"]
          and stored.get("fresh") is exp["fresh"]
          and a.get("right") == exp["right"]
          and a.get("wrong") == exp["wrong"]
          and a.get("still_refused") == exp["still_refused"]
          and a.get("asks") == exp["asks"]
          and a.get("one_ask_right") == exp["one_ask_right"]
          and b.get("refusals") == exp["refusals"]
          and b.get("ambiguous") == exp["ambiguous"]
          and b.get("unread") == exp["unread"]
          and b.get("statuses") == exp["statuses"]
          and u.get("right") == exp["unread_right"]
          and u.get("still_unread") == exp["unread_still"]
          and u.get("wrong") == exp["unread_wrong"]
          and a.get("separating_asks") == exp["separating_asks"]
          and a.get("reading_asks") == exp["reading_asks"]
          and stored.get("met") == exp["met"]
          and stored.get("marks_taken") == exp["marks_taken"])
    info = {"stored": True, "taken": stored.get("taken"),
            "fresh": stored.get("fresh"),
            "right": a.get("right"), "wrong": a.get("wrong"),
            "still_refused": a.get("still_refused"),
            "asks": a.get("asks"), "one_ask_right": a.get("one_ask_right"),
            "refusals": b.get("refusals"),
            "ambiguous": b.get("ambiguous"), "unread": b.get("unread"),
            "statuses": b.get("statuses"),
            "unread_right": u.get("right"),
            "separating_asks": a.get("separating_asks"),
            "reading_asks": a.get("reading_asks"),
            "met": stored.get("met"),
            "marks_taken": stored.get("marks_taken")}
    return ok, info


def _phase_484_unchanged() -> Tuple[bool, Dict[str, object]]:
    stored = CP.load()
    if stored is None:
        return False, {"stored": False}
    a = stored.get("after_asking", {})
    b = stored.get("baseline", {})
    cb = stored.get("cost_bound", {})
    exp = EXPECTED_PHASE_484
    ok = (stored.get("taken") == exp["taken"]
          and stored.get("fresh") is exp["fresh"]
          and a.get("right") == exp["right"]
          and a.get("wrong") == exp["wrong"]
          and a.get("still_refused") == exp["still_refused"]
          and a.get("asks") == exp["asks"]
          and a.get("one_ask_right") == exp["one_ask_right"]
          and b.get("refusals") == exp["refusals"]
          and b.get("ambiguous") == exp["ambiguous"]
          and b.get("unread") == exp["unread"]
          and cb.get("max_candidates_seen") == exp["max_candidates_seen"]
          and stored.get("met") == exp["met"]
          and stored.get("marks_taken") == exp["marks_taken"])
    info = {"stored": True, "taken": stored.get("taken"),
            "fresh": stored.get("fresh"),
            "right": a.get("right"), "wrong": a.get("wrong"),
            "still_refused": a.get("still_refused"),
            "asks": a.get("asks"), "one_ask_right": a.get("one_ask_right"),
            "refusals": b.get("refusals"),
            "ambiguous": b.get("ambiguous"), "unread": b.get("unread"),
            "max_candidates_seen": cb.get("max_candidates_seen"),
            "met": stored.get("met"),
            "marks_taken": stored.get("marks_taken")}
    return ok, info


def _phase_485_unchanged() -> Tuple[bool, Dict[str, object]]:
    stored = CC.load()
    if stored is None:
        return False, {"stored": False}
    c = stored.get("conversation", {})
    exp = EXPECTED_PHASE_485
    fixed = stored.get("fixed_dialogues", {})
    ok = (stored.get("taken") == exp["taken"]
          and stored.get("fresh") is exp["fresh"]
          and c.get("questions") == exp["questions"]
          and c.get("tasks_questioned") == exp["tasks_questioned"]
          and c.get("settle_questions") == exp["settle"]
          and c.get("read_questions") == exp["read"]
          and c.get("replies") == exp["replies"]
          and c.get("right") == exp["right"]
          and c.get("wrong") == exp["wrong"]
          and c.get("still_refused") == exp["still_refused"]
          and c.get("total_right") == exp["total_right"]
          and c.get("total_wrong") == exp["total_wrong"]
          and c.get("total_refused") == exp["total_refused"]
          and stored.get("met") == exp["met"]
          and stored.get("marks_taken") == exp["marks_taken"]
          and all(bool(v.get("expected_ok")) for v in fixed.values()))
    info = {"stored": True, "taken": stored.get("taken"),
            "fresh": stored.get("fresh"),
            "questions": c.get("questions"),
            "tasks_questioned": c.get("tasks_questioned"),
            "settle": c.get("settle_questions"),
            "read": c.get("read_questions"),
            "replies": c.get("replies"),
            "right": c.get("right"), "wrong": c.get("wrong"),
            "still_refused": c.get("still_refused"),
            "total_right": c.get("total_right"),
            "total_wrong": c.get("total_wrong"),
            "total_refused": c.get("total_refused"),
            "fixed_ok": all(bool(v.get("expected_ok"))
                            for v in fixed.values()),
            "met": stored.get("met"),
            "marks_taken": stored.get("marks_taken")}
    return ok, info


def measure() -> Dict[str, object]:
    """Run the declared routing-boundary measurement."""
    named = _named()
    controls = _controls()
    controls["reasons"]["named"] = named["reason"]
    inv = _in_vocab()
    outv = _out_vocab()
    binary = _binary()
    tool_fixed = _tool_fixed()
    transcript = _named_transcript(named)
    loop = _ask_loop()
    p481_ok, p481 = _phase_481_ok()
    p482_ok, p482 = _phase_482_unchanged()
    p483_ok, p483 = _phase_483_unchanged()
    p484_ok, p484 = _phase_484_unchanged()
    p485_ok, p485 = _phase_485_unchanged()
    reason_rec = str(controls["reasons"]["recolour"])
    reason_bin = str(controls["reasons"]["binary"])
    text_named = str(named["tool_text"])
    marks = {
        "N1": (named["shapes"] == [[5, 5], [5, 7], [6, 7], [7, 7]]
               and named["colours"] == [0, 1]
               and named["old_route"] is False
               and named["new_route"] is True
               and named["colour_status"] == "answered"
               and named["colour_answer"] == _NAMED_ANSWER
               and named["truth"] == _NAMED_ANSWER
               and named["tool_ok"] is True
               and named["tool_solver"] == "colour"
               and named["tool_answer"] == _NAMED_ANSWER
               and named["induce_tool_text_ok"] is True
               and named["induce_tool_text_answer"] == _NAMED_ANSWER),
        "N2": (all(bool(v) for v in controls["checks"].values())
               and inv["queries"] == 1080
               and inv["new_colour"] == 1080 and inv["new_binary"] == 0
               and inv["old_colour"] == 1079 and inv["old_binary"] == 1),
        "N3": (inv["tool"] == {"right": 1060, "wrong": 0, "refused": 20,
                               "refused_status": {"untested": 15,
                                                  "unsolved": 5}}
               and inv["baseline"] == {"answered": 938, "ambiguous": 98,
                                       "unread": 24, "untested": 15,
                                       "unsolved": 5}),
        "N4": (transcript["ok"] is True
               and transcript["answer"] == _NAMED_ANSWER
               and transcript["question"] is None
               and transcript["question_from_text"] is None
               and all(bool(v) for v in tool_fixed["checks"].values())
               and loop == {"right": 122, "wrong": 0, "asks": 123}
               and p485_ok),
        "N5": (binary["queries"] == 200
               and binary["same_router"] == 200
               and binary["same_tool"] == 200
               and binary["routed_to_colour"] == 0
               and binary["shape_mixed"] == 0
               and binary["pipeline_status"] == {"ambiguous": 9,
                                                 "answered": 191}
               and binary["fixed"]["is_colour_task"] is False
               and binary["fixed"]["tool_ok"] == binary["fixed"]["pipeline_ok"]
               and binary["fixed"]["tool_text_matches"] is True
               and binary["fixed"]["tool_figures_match"] is True
               and binary["fixed"]["induce_tool_text_matches"] is True),
        "N6": bool(
            text_named.startswith(
                f"induce (colour): {_NAMED_ANSWER}, given by every one of "
                "the")
            and named["tool_status"] == "answered"
            and named["tool_solver"] == "colour"
            and named["tool_answer"] == _NAMED_ANSWER
            and named["tool_has_ask"] is False
            and reason_bin == ""
            and "colours" in reason_rec
            and "grids of 4 different shapes" in str(named["reason"])
            and tool_fixed["checks"]["answered"] is True
            and tool_fixed["rows"]["mirror_h_2001"]["ok"] is False),
        "N7": (TAKEN == "2026-12-23" and p481_ok
               and p482_ok and p483_ok and p484_ok),
        "N8": (inv["changes"] == [{"family": "enclosed_fill",
                                   "seed": 3008, "demos": 3,
                                   "old": False, "new": True,
                                   "shapes": [[5, 5], [5, 7], [6, 7],
                                              [7, 7]],
                                   "colours": [0, 1]}]
               and inv["changes_to_binary"] == []
               and inv["one_shape_01_colour"] == 0
               and outv["queries"] == 360
               and outv["old_colour"] == 353 and outv["new_colour"] == 360
               and len(outv["changes_to_colour"]) == 7
               and outv["changes_to_binary"] == []
               and all(c["family"] == "hollow" for c in outv["changes"])),
        "E1": (_exactness()["total_float_sites"] == 0
               and _exactness()["total_certain_float_divisions"] == 0),
    }
    return {
        "taken": TAKEN, "fresh": True,
        "set": {"in_vocab": list(IN_VOCAB), "out_vocab": list(OUT_VOCAB),
                "demos": list(DEMOS), "queries": QUERIES,
                "in_queries": 1080, "out_queries": 360},
        "named": named,
        "controls": controls,
        "in_vocab": inv,
        "out_vocab": outv,
        "binary": binary,
        "tool_fixed": tool_fixed,
        "named_transcript": transcript,
        "ask_loop": loop,
        "phase_481": p481,
        "phase_482": p482,
        "phase_483": p483,
        "phase_484": p484,
        "phase_485": p485,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_route_report() -> Dict[str, object]:
    """The live colour route report (a fresh measurement of the set)."""
    return measure()


def _exactness() -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["reasoning/colour_induction.py",
             "runtime/toolbox.py",
             "evaluation/colour_route.py"]
    floats = {}
    divisions = {}
    for rel in files:
        path = root / rel
        floats[rel] = sum(1 for _ in module_float_sites(path).values())
        divisions[rel] = len(module_certain_float_divisions(path))
    return {"float_sites": floats,
            "total_float_sites": sum(floats.values()),
            "certain_float_divisions": divisions,
            "total_certain_float_divisions": sum(divisions.values())}


def store_path() -> Path:
    """The stored colour route report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_route_report.json"


def save(got: Dict[str, object], path: Optional[Path] = None) -> Path:
    """Write the report, marked as stored rather than fresh."""
    target = Path(path) if path is not None else store_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    record = dict(got)
    record["fresh"] = False
    record["exactness"] = _exactness()
    target.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                      encoding="utf-8")
    return target


def load(path: Optional[Path] = None) -> Optional[Dict[str, object]]:
    target = Path(path) if path is not None else store_path()
    try:
        got = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(got, dict) or "named" not in got \
            or "in_vocab" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    n = got["named"]
    inv = got["in_vocab"]
    outv = got["out_vocab"]
    b = got["binary"]
    lines = [
        "the routing boundary at is_colour_task (a shape-mixed colour task)",
        f"{how}, {got['taken']} -- {got['set']['in_queries']} in-vocabulary "
        f"and {got['set']['out_queries']} out-of-vocabulary queries",
        f"named task {n['family']} seed {n['seed']} at {n['demos']} "
        f"demonstrations: shapes {n['shapes']}, colours {n['colours']}",
        f"old route {n['old_route']}, new route {n['new_route']}; "
        f"colour solver {n['colour_status']} {n['colour_answer']}",
        f"tool induce: ok {n['tool_ok']}, solver {n['tool_solver']}, "
        f"answer {n['tool_answer']}; pipeline kit: {n['pipeline_status']}, "
        f"tried {n['pipeline_tried']}",
        f"in-vocabulary route: old colour {inv['old_colour']}, new colour "
        f"{inv['new_colour']}; changes {len(inv['changes'])}",
        f"in-vocabulary tool: {inv['tool']['right']} right, "
        f"{inv['tool']['wrong']} wrong, {inv['tool']['refused']} refused "
        f"({inv['tool']['refused_status']})",
        f"baseline statuses: {inv['baseline']}",
        f"out-of-vocabulary route: old colour {outv['old_colour']}, new "
        f"colour {outv['new_colour']}; changes {len(outv['changes'])}",
        f"binary 200: same_router {b['same_router']}, same_tool "
        f"{b['same_tool']}, routed_to_colour {b['routed_to_colour']}, "
        f"shape_mixed {b['shape_mixed']}, pipeline {b['pipeline_status']}",
        f"ask loop: {got['ask_loop']['right']} right, "
        f"{got['ask_loop']['wrong']} wrong, {got['ask_loop']['asks']} asks",
        "marks: " + "  ".join(f"{k} {'met' if v else 'NOT met'}"
                               for k, v in got["marks"].items()),
        f"{got['met']} of {got['marks_taken']} marks",
    ]
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--store", action="store_true",
                        help="write the report under _derived")
    parser.add_argument("--json", metavar="PATH", default=None,
                        help="write the whole report as JSON to PATH")
    args = parser.parse_args(argv)
    got = colour_route_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
