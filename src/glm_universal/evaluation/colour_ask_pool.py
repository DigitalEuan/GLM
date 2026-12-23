"""``glm_universal.evaluation.colour_ask_pool`` -- the two-probe fallback ask
on colour-induction tasks (Phase 484, ``studies/COLOUR_ASK_POOL_STUDY.md``).

Created 23 December 2026 (Phase 484).

The stored colour-induction generator's in-vocabulary set is re-run with the
shipped solver: the 12 families, 30 queries each, at 2, 3 and 4
demonstrations (1,080 queries, the seeds of
:func:`glm_universal.reasoning.colour_induction_study.task`).  Every
``ambiguous`` or ``unread`` refusal goes to
:func:`glm_universal.reasoning.colour_induction.ask_loop` with the task's own
true rule as oracle, at most three asks, with the Phase 484 fallback pool
tried only when the declared pool holds no usable grid.  The report carries
the tallies, the marks S1-S8 declared before the code edit, the two residual
tasks, the two fixed tool tasks of Phase 483, the unchanged control with the
fallback disabled and the no-output control.

Integers, tuples and strings only (D7).
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..reasoning import colour_induction as ci
from ..reasoning import colour_induction_study as cis
from ..reasoning.exactness import (module_certain_float_divisions,
                                   module_float_sites)
from . import colour_ask as CA
from . import colour_ask_read as CR

__all__ = [
    "IN_VOCAB", "DEMOS", "QUERIES", "MAX_ASKS", "EXPECTED_PHASE_481",
    "EXPECTED_PHASE_482", "EXPECTED_PHASE_483", "measure",
    "colour_ask_pool_report", "render", "store_path", "save", "load", "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
MAX_ASKS = 3
TAKEN = "2026-12-23"

#: The Phase 481 stored-report figures that must stay unchanged (S8).
EXPECTED_PHASE_481: Dict[str, object] = {
    "in": {"queries": 1080, "right": 938, "wrong": 0, "refused": 142},
    "out": {"queries": 360, "right": 28, "wrong": 10, "refused": 322},
    "arc_right": ["1e0a9b12", "a85d4709", "ae58858e", "b91ae062", "d631b094"],
    "met": 9,
    "taken": 12,
    "missed": ["C3", "C4", "L"],
}

#: The Phase 482 stored-report figures that stay as the record of that round.
EXPECTED_PHASE_482: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "right": 109, "wrong": 0, "still_refused": 13,
    "asks": 130, "one_ask_right": 109,
    "refusals": 122, "ambiguous": 98, "unread": 24,
    "met": 7, "marks_taken": 8, "Q5": False, "Q8": True,
}

#: The Phase 483 stored-report figures that stay as the record of that round.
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

#: The two fixed tool tasks of Phase 483 (kept unchanged in S6).
FIXED_AMBIGUOUS = ("mirror_h", 2)
FIXED_UNREAD = ("recolour_by_size", 2)

#: The two residual ambiguous tasks of Phase 483 (S3): family, seed, demos.
RESIDUAL_MIRROR = ("mirror_h", 2024, 2)
RESIDUAL_RECOLOUR = ("recolour_by_size", 2023, 2)
_RESIDUAL_ANSWERED = (("mirror_h", 2024, 2, 2),
                      ("recolour_by_size", 2023, 2, 1))

_RECOLOUR_TASK = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"


def _grid_text_to_grid(text: str) -> ci.Grid:
    return tuple(tuple(int(v) for v in row) for row in text.split("/"))


def _refusal_row(fam: str, d: int, q: int, before: str,
                 res: Dict[str, object], truth) -> Dict[str, object]:
    if res["status"] == "answered":
        grade = "right" if res["answer"] == truth else "wrong"
    else:
        grade = "refused"
    return {"family": fam, "demos": d, "query": q,
            "status_before": before, "status_after": res["status"],
            "grade": grade, "asks": len(res["asks"]),
            "no_input": bool(res["no_input"]),
            "ask_trace": res["asks"]}


def _fixed_task(fam: str, d: int, wanted: str) -> Dict[str, object]:
    """The first query of ``fam`` at ``d`` demonstrations with status
    ``wanted``, what ``tool induce`` says on it and what one ask loop does
    (with the fallback pool)."""
    for q in range(QUERIES):
        seed = q + 1000 * d
        pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
        r = ci.solve(pairs, qx)
        if r["status"] != wanted:
            continue
        ok, text, fig = ci.induce_colour_text(pairs, qx)
        res = ci.ask_loop(pairs, qx, rule, max_asks=MAX_ASKS)
        if res["status"] == "answered":
            grade = "right" if res["answer"] == qy else "wrong"
        else:
            grade = "refused"
        first = res["asks"][0] if res["asks"] else {}
        separates = bool(fig.get("ask_separates"))
        words = ("another demonstration would decide" if wanted == "ambiguous"
                 else "a demonstration showing it would decide")
        mode_text = ("to settle it, give the output for " if separates
                     else "to read it, give the output for ")
        return {"family": fam, "demos": d, "seed": seed,
                "query": ci.grid_text(qx), "status": r["status"],
                "ok": ok, "ask": fig.get("ask"),
                "ask_separates": fig.get("ask_separates"),
                "names_input": "give the output for " in text,
                "key_words": words in text,
                "mode_matches": mode_text in text,
                "ask_loop_grade": grade, "ask_loop_asks": len(res["asks"]),
                "ask_loop_status": res["status"],
                "first_triggered": bool(first.get("triggered"))}
    return {"family": fam, "demos": d, "seed": None, "query": None,
            "status": wanted, "ok": None, "ask": None,
            "ask_separates": None, "names_input": False,
            "key_words": False, "mode_matches": False,
            "ask_loop_grade": "refused", "ask_loop_asks": 0,
            "ask_loop_status": "missing", "first_triggered": False}


def _residual_task(fam: str, seed: int, d: int) -> Dict[str, object]:
    """One residual task (S3): the solve, the tool refusal, the ask loop
    with the fallback, and the choices before the first and second asks."""
    pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
    r0 = ci.solve(pairs, qx)
    ok, text, fig = ci.induce_colour_text(pairs, qx)
    choice1 = ci.ask_choice(pairs, qx)
    res = ci.ask_loop(pairs, qx, rule, max_asks=MAX_ASKS)
    if res["status"] == "answered":
        grade = "right" if res["answer"] == qy else "wrong"
    else:
        grade = "refused"
    probes = ci.fallback_pool(pairs, qx)
    second = None
    if len(res["asks"]) >= 2:
        first = res["asks"][0]
        x0 = _grid_text_to_grid(str(first["input"]))
        y0 = _grid_text_to_grid(str(first["reply"]))
        reading2 = ci.read_task(pairs + [(x0, y0)], qx)
        c2 = ci.ask_choice(pairs + [(x0, y0)], qx, reading2)
        if c2 is not None:
            second = {"input": ci.grid_text(c2["input"]),
                      "separates": c2["separates"],
                      "decides": c2["decides"],
                      "splits": c2["splits"]}
    return {
        "family": fam, "seed": seed, "demos": d,
        "query": ci.grid_text(qx), "truth": ci.grid_text(qy),
        "status": r0["status"],
        "tool_ok": ok, "tool_text": text, "tool_figure": fig,
        "fallback_pool": [ci.grid_text(g) for g in probes],
        "first_choice": (None if choice1 is None else {
            "input": ci.grid_text(choice1["input"]),
            "separates": choice1["separates"],
            "decides": choice1["decides"], "splits": choice1["splits"]}),
        "second_choice": second,
        "grade": grade, "asks": len(res["asks"]),
        "ask_status": res["status"],
        "ask_inputs": [a["input"] for a in res["asks"]],
        "ask_trace": res["asks"],
    }


def _phase_481_ok() -> Tuple[bool, Dict[str, object]]:
    r = cis.current()
    if r is None:
        return False, {"fresh": False}
    ins = r["synthetic"]["totals"]["shipped"]["in"]
    outs = r["synthetic"]["totals"]["shipped"]["out"]
    exp = EXPECTED_PHASE_481
    ok = (ins == exp["in"] and outs == exp["out"]
          and r["arc"]["right"] == exp["arc_right"]
          and r["met"] == exp["met"] and r["taken"] == exp["taken"]
          and sorted(k for k, v in r["marks"].items() if not v)
          == exp["missed"])
    return ok, {"fresh": True, "in": ins, "out": outs,
                "arc_right": r["arc"]["right"],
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


def measure() -> Dict[str, object]:
    """Run the declared fallback-ask measurement on the in-vocabulary set."""
    base: Dict[str, int] = {}
    refusing = {"ambiguous": 0, "unread": 0}
    right = wrong = still = one_ask = 0
    asks_total = 0
    first_no_input = any_no_input = 0
    sep_asks = read_asks = no_out_replies = 0
    sep_exceptions: List[Dict[str, object]] = []
    read_unresolved: List[Dict[str, object]] = []
    still_by_status: Dict[str, int] = {}
    by_family: Dict[str, Dict[str, int]] = {}
    queries = 0
    unread_total = unread_right = unread_still = unread_wrong = 0
    base_right = base_wrong = base_still = 0
    trace_mismatches: List[Dict[str, object]] = []
    fallback_used = 0
    max_candidates = 0
    for fam in IN_VOCAB:
        by_family[fam] = {"queries": 0, "refused": 0, "right": 0,
                          "wrong": 0, "still_refused": 0}
        for d in DEMOS:
            for q in range(QUERIES):
                queries += 1
                seed = q + 1000 * d
                pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
                r0 = ci.solve(pairs, qx)
                base[r0["status"]] = base.get(r0["status"], 0) + 1
                by_family[fam]["queries"] += 1
                if r0["status"] not in ("ambiguous", "unread"):
                    continue
                refusing[r0["status"]] += 1
                by_family[fam]["refused"] += 1
                bg = ci.background(pairs, qx)
                cands = len(ci.candidate_pool(pairs, qx, bg)) \
                    + len(ci.fallback_pool(pairs, qx, bg))
                max_candidates = max(max_candidates, cands)
                base_choice = ci.ask_choice(pairs, qx, fallback=False)
                if base_choice is None:
                    first_no_input += 1
                    fallback_used += 1
                res = ci.ask_loop(pairs, qx, rule, max_asks=MAX_ASKS)
                base_res = ci.ask_loop(pairs, qx, rule, max_asks=MAX_ASKS,
                                       fallback=False)
                probes_text = {ci.grid_text(g) for g in
                               ci.fallback_pool(pairs, qx, bg)}
                if any(a["input"] in probes_text for a in res["asks"]):
                    fallback_used += 1
                asks_total += len(res["asks"])
                if res["no_input"]:
                    any_no_input += 1
                for a in res["asks"]:
                    triggered = a.get("triggered") or {}
                    resolved = list(a.get("resolved") or [])
                    if a["reply"] is None:
                        no_out_replies += 1
                    if a["separates"]:
                        sep_asks += 1
                        if a["after"] >= a["before"] and not resolved:
                            sep_exceptions.append({
                                "family": fam, "demos": d, "query": q,
                                "input": a["input"], "before": a["before"],
                                "after": a["after"], "status": a["status"],
                                "triggered": triggered, "resolved": resolved})
                    if triggered and a["reply"] is not None:
                        read_asks += 1
                        done = (set(triggered) <= set(resolved)
                                and a["status"] != "unread")
                        if not done:
                            read_unresolved.append({
                                "family": fam, "demos": d, "query": q,
                                "input": a["input"], "status": a["status"],
                                "triggered": triggered, "resolved": resolved})
                row = _refusal_row(fam, d, q, r0["status"], res, qy)
                if r0["status"] == "unread":
                    unread_total += 1
                    if res["status"] == "unread":
                        unread_still += 1
                if row["grade"] == "right":
                    right += 1
                    by_family[fam]["right"] += 1
                    if row["asks"] == 1:
                        one_ask += 1
                    if r0["status"] == "unread":
                        unread_right += 1
                elif row["grade"] == "wrong":
                    wrong += 1
                    by_family[fam]["wrong"] += 1
                    if r0["status"] == "unread":
                        unread_wrong += 1
                else:
                    still += 1
                    by_family[fam]["still_refused"] += 1
                    st = str(res["status"])
                    still_by_status[st] = still_by_status.get(st, 0) + 1
                # S4 control: the same loop with the fallback disabled.
                if base_res["status"] == "answered":
                    if base_res["answer"] == qy:
                        base_right += 1
                        if (base_res["asks"] != res["asks"]
                                or base_res["status"] != res["status"]):
                            trace_mismatches.append({
                                "family": fam, "demos": d, "query": q,
                                "base": base_res["asks"],
                                "live": res["asks"]})
                    else:
                        base_wrong += 1
                else:
                    base_still += 1
    refused = refusing["ambiguous"] + refusing["unread"]
    fixed_amb = _fixed_task(*FIXED_AMBIGUOUS, "ambiguous")
    fixed_unread = _fixed_task(*FIXED_UNREAD, "unread")
    residual_mirror = _residual_task(*RESIDUAL_MIRROR)
    residual_recolour = _residual_task(*RESIDUAL_RECOLOUR)
    control = CA._no_output_control()
    phase_ok, phase_info = _phase_481_ok()
    old482_ok, old482_info = _phase_482_unchanged()
    old483_ok, old483_info = _phase_483_unchanged()
    task_pairs, task_query, _why = ci.parse_task(_RECOLOUR_TASK)
    task_ok, task_text, task_fig = ci.induce_colour_text(task_pairs, task_query)
    residual_ok = True
    for rec, _fam, want_asks in (
            (residual_mirror, RESIDUAL_MIRROR[0], _RESIDUAL_ANSWERED[0][3]),
            (residual_recolour, RESIDUAL_RECOLOUR[0],
             _RESIDUAL_ANSWERED[1][3])):
        probes = rec["fallback_pool"]
        if _fam == "mirror_h":
            second = rec["second_choice"] or {}
            probes_ok = (len(probes) >= 2
                         and rec["ask_inputs"] == ["100/000", probes[1]]
                         and second.get("decides") is True
                         and second.get("separates") is True)
            colours = {v for row in _grid_text_to_grid(str(rec["ask_inputs"][1]))
                       for v in row if v != 0}
            probes_ok = probes_ok and len(colours) >= 2
        else:
            first = rec["first_choice"] or {}
            probes_ok = (len(probes) >= 1 and bool(probes)
                         and rec["ask_inputs"] == [probes[0]]
                         and first.get("separates") is True
                         and first.get("decides") is True
                         and set(probes[0]) == {"0", "9", "/"})
        residual_ok = (residual_ok and rec["grade"] == "right"
                       and rec["asks"] == want_asks
                       and rec["status"] == "ambiguous" and probes_ok)
    marks = {
        "S1": wrong == 0 and queries == 1080,
        "S2": refused == 122 and right == 122 and wrong == 0 and still == 0,
        "S3": residual_ok and residual_mirror["grade"] == "right"
        and residual_mirror["asks"] == 2
        and residual_recolour["grade"] == "right"
        and residual_recolour["asks"] == 1,
        "S4": (not trace_mismatches and base_right == 120
               and base_still == 2 and base_wrong == 0
               and base == {"answered": 938, "ambiguous": 98, "unread": 24,
                            "untested": 15, "unsolved": 5}),
        "S5": (sep_asks > 0 and not sep_exceptions
               and read_asks > 0 and not read_unresolved),
        "S6": (bool(fixed_amb["ok"]) is False
               and fixed_amb["status"] == "ambiguous"
               and fixed_amb["ask"] == "100/000"
               and fixed_amb["ask_separates"] is True
               and bool(fixed_amb["names_input"])
               and bool(fixed_amb["key_words"])
               and bool(fixed_amb["mode_matches"])
               and fixed_amb["ask_loop_grade"] == "right"
               and fixed_amb["ask_loop_asks"] == 1
               and bool(fixed_unread["ok"]) is False
               and fixed_unread["status"] == "unread"
               and fixed_unread["ask"]
               == "000000/090000/900000/000099/999099/000000"
               and fixed_unread["ask_separates"] is False
               and bool(fixed_unread["names_input"])
               and bool(fixed_unread["key_words"])
               and bool(fixed_unread["mode_matches"])
               and fixed_unread["ask_loop_grade"] == "right"
               and fixed_unread["ask_loop_asks"] == 1
               and bool(fixed_unread["first_triggered"])
               and residual_recolour["tool_ok"] is False
               and residual_recolour["tool_figure"].get("ask")
               == residual_recolour["fallback_pool"][0]
               and residual_recolour["tool_figure"].get("ask_separates")
               is True
               and "to settle it, give the output for " in
               str(residual_recolour["tool_text"])
               and residual_mirror["tool_figure"].get("ask") == "100/000"
               and residual_mirror["tool_figure"].get("ask_separates")
               is True
               and task_ok and task_fig.get("answer") == "430/050"
               and "ask" not in task_fig and "to read it" not in task_text),
        "S7": (control.get("first_reply_none") is True
               and control.get("all_outputs_removed") is True
               and control.get("grade") != "wrong"
               and control.get("before", 0) > 0),
        "S8": phase_ok and old482_ok and old483_ok,
    }
    return {
        "taken": TAKEN, "fresh": True,
        "set": {"queries": queries, "families": list(IN_VOCAB),
                "demos": list(DEMOS), "max_asks": MAX_ASKS},
        "cost_bound": {
            "base_pool_max": 21, "fallback_max": 2,
            "candidates_per_ask_max": 23,
            "candidates_per_query_max": 69,
            "max_candidates_seen": max_candidates,
            "asks_per_query_max": MAX_ASKS,
            "fallback_tried": fallback_used,
        },
        "baseline": {"statuses": base, "refusals": refused,
                     "ambiguous": refusing["ambiguous"],
                     "unread": refusing["unread"]},
        "baseline_unread": {
            "unread": unread_total, "right": unread_right,
            "wrong": unread_wrong, "still_unread": unread_still,
        },
        "after_asking": {
            "right": right, "wrong": wrong, "still_refused": still,
            "still_by_status": still_by_status,
            "asks": asks_total, "one_ask_right": one_ask,
            "first_no_input": first_no_input, "any_no_input": any_no_input,
            "separating_asks": sep_asks, "reading_asks": read_asks,
            "no_output_replies": no_out_replies,
            "separating_exceptions": sep_exceptions,
            "reading_unresolved": read_unresolved,
            "by_family": by_family,
        },
        "control_no_fallback": {
            "right": base_right, "wrong": base_wrong, "still_refused": base_still,
            "trace_mismatches": trace_mismatches,
            "traces_unchanged": base_right - len(trace_mismatches),
        },
        "residual_tasks": {"mirror_h_2024": residual_mirror,
                           "recolour_by_size_2023": residual_recolour},
        "fixed_tasks": {"ambiguous": fixed_amb, "unread": fixed_unread},
        "no_output_control": control,
        "phase_481": phase_info,
        "phase_482": old482_info,
        "phase_483": old483_info,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_ask_pool_report() -> Dict[str, object]:
    """The live fallback-ask report (a fresh measurement of the set)."""
    return measure()


def _exactness() -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["reasoning/colour_induction.py",
             "reasoning/colour_induction_study.py",
             "evaluation/colour_ask_pool.py"]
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
    """The stored fallback-ask report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_ask_pool_report.json"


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
    if not isinstance(got, dict) or "after_asking" not in got \
            or "residual_tasks" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    a = got["after_asking"]
    base = got["baseline"]
    u = got["baseline_unread"]
    c = got["control_no_fallback"]
    lines = [
        "the colour-induction fallback ask, in-vocabulary set",
        f"{how}, {got['taken']} -- {got['set']['queries']} queries, "
        f"at most {got['set']['max_asks']} asks",
        f"baseline: {base['statuses']}",
        f"refusals asked about: {base['refusals']} "
        f"(ambiguous {base['ambiguous']}, unread {base['unread']})",
        f"after asking: {a['right']} right, {a['wrong']} wrong, "
        f"{a['still_refused']} still refused; {a['asks']} asks",
        f"baseline unread right: {u['right']} of {u['unread']}, "
        f"still unread {u['still_unread']}",
        f"one-ask right: {a['one_ask_right']} of {a['right']}",
        f"first ask had no input in the declared pool: "
        f"{a['first_no_input']} of {base['refusals']}",
        f"separating asks: {a['separating_asks']}, exceptions "
        f"{len(a['separating_exceptions'])}",
        f"reading asks: {a['reading_asks']}, unresolved "
        f"{len(a['reading_unresolved'])}",
        f"no-output replies: {a['no_output_replies']}",
        f"fallback disabled: {c['right']} right, {c['wrong']} wrong, "
        f"{c['still_refused']} still refused; traces unchanged "
        f"{c['traces_unchanged']} of {c['right']}",
        f"cost bound: at most {got['cost_bound']['candidates_per_ask_max']} "
        f"candidates per ask, largest seen "
        f"{got['cost_bound']['max_candidates_seen']}",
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
    got = colour_ask_pool_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
