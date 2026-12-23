"""``glm_universal.evaluation.colour_ask_read`` -- the corrected reading ask
on colour-induction tasks (Phase 483, ``studies/COLOUR_ASK_READ_STUDY.md``).

Created 23 December 2026 (Phase 483).

The stored colour-induction generator's in-vocabulary set is re-run with the
shipped solver: the 12 families, 30 queries each, at 2, 3 and 4
demonstrations (1,080 queries, the seeds of
:func:`glm_universal.reasoning.colour_induction_study.task`).  Every
``ambiguous`` or ``unread`` refusal goes to
:func:`glm_universal.reasoning.colour_induction.ask_loop` with the task's own
true rule as oracle, at most three asks, under the corrected reading choice of
Phase 483.  The report carries the tallies, the marks R1-R8 declared before
the code edit, the two fixed tool tasks and the no-output control.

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

__all__ = [
    "IN_VOCAB", "DEMOS", "QUERIES", "MAX_ASKS", "EXPECTED_PHASE_481",
    "EXPECTED_PHASE_482", "measure", "colour_ask_read_report", "render",
    "store_path", "save", "load", "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
MAX_ASKS = 3
TAKEN = "2026-12-23"

#: The Phase 481 stored-report figures that must stay unchanged (R8).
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

#: The two fixed tool tasks of R6 (COLOUR_ASK_READ_STUDY §1).
FIXED_AMBIGUOUS = ("mirror_h", 2)
FIXED_UNREAD = ("recolour_by_size", 2)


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
    ``wanted``, what ``tool induce`` says on it and what one ask loop does."""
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


def measure() -> Dict[str, object]:
    """Run the declared corrected-ask measurement on the in-vocabulary set."""
    base: Dict[str, int] = {}
    refusing = {"ambiguous": 0, "unread": 0}
    right = wrong = still = one_ask = 0
    asks_total = 0
    first_no_input = any_no_input = 0
    sep_asks = read_asks = no_out_replies = 0
    sep_exceptions: List[Dict[str, object]] = []
    read_unresolved: List[Dict[str, object]] = []
    still_by_status: Dict[str, int] = {}
    rows: List[Dict[str, object]] = []
    by_family: Dict[str, Dict[str, int]] = {}
    queries = 0
    unread_total = unread_right = unread_still = unread_wrong = 0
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
                if ci.ask_choice(pairs, qx) is None:
                    first_no_input += 1
                res = ci.ask_loop(pairs, qx, rule, max_asks=MAX_ASKS)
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
                rows.append(row)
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
    refused = refusing["ambiguous"] + refusing["unread"]
    fixed_amb = _fixed_task(*FIXED_AMBIGUOUS, "ambiguous")
    fixed_unread = _fixed_task(*FIXED_UNREAD, "unread")
    control = CA._no_output_control()
    phase_ok, phase_info = _phase_481_ok()
    old_ok, old_info = _phase_482_unchanged()
    marks = {
        "R1": wrong == 0 and queries == 1080,
        "R2": refused > 0 and 100 * right >= 95 * refused,
        "R3": unread_total > 0 and unread_right == unread_total
        and unread_still == 0 and wrong == 0,
        "R4": right > 0 and 100 * one_ask >= 90 * right
        and refused > 0
        and 100 * (refused - first_no_input) >= 95 * refused,
        "R5": (sep_asks > 0 and not sep_exceptions
               and not read_unresolved),
        "R6": (bool(fixed_amb["ok"]) is False
               and fixed_amb["status"] == "ambiguous"
               and fixed_amb["ask"] == "100/000"
               and fixed_amb["ask_separates"] is True
               and bool(fixed_amb["names_input"])
               and bool(fixed_amb["key_words"])
               and bool(fixed_amb["mode_matches"])
               and bool(fixed_unread["ok"]) is False
               and fixed_unread["status"] == "unread"
               and bool(fixed_unread["ask"])
               and bool(fixed_unread["names_input"])
               and bool(fixed_unread["key_words"])
               and bool(fixed_unread["mode_matches"])
               and fixed_unread["ask_loop_grade"] == "right"
               and fixed_unread["ask_loop_asks"] == 1
               and bool(fixed_unread["first_triggered"])),
        "R7": (control.get("first_reply_none") is True
               and control.get("all_outputs_removed") is True
               and control.get("grade") != "wrong"
               and control.get("before", 0) > 0),
        "R8": phase_ok and old_ok,
    }
    return {
        "taken": TAKEN, "fresh": True,
        "set": {"queries": queries, "families": list(IN_VOCAB),
                "demos": list(DEMOS), "max_asks": MAX_ASKS},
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
        "fixed_tasks": {"ambiguous": fixed_amb, "unread": fixed_unread},
        "no_output_control": control,
        "phase_481": phase_info,
        "phase_482": old_info,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_ask_read_report() -> Dict[str, object]:
    """The live corrected-ask report (a fresh measurement of the set)."""
    return measure()


def _exactness() -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["reasoning/colour_induction.py",
             "reasoning/colour_induction_study.py",
             "evaluation/colour_ask_read.py"]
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
    """The stored corrected-ask report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_ask_read_report.json"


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
            or "baseline_unread" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    a = got["after_asking"]
    base = got["baseline"]
    u = got["baseline_unread"]
    lines = [
        "the corrected colour-induction reading ask, in-vocabulary set",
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
        f"first ask had no input: {a['first_no_input']} of "
        f"{base['refusals']}",
        f"separating asks: {a['separating_asks']}, exceptions "
        f"{len(a['separating_exceptions'])}",
        f"reading asks: {a['reading_asks']}, unresolved "
        f"{len(a['reading_unresolved'])}",
        f"no-output replies: {a['no_output_replies']}",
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
    got = colour_ask_read_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
