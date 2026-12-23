"""``glm_universal.evaluation.colour_ask`` -- asking for the separating example
on colour-induction tasks (Phase 482, ``studies/COLOUR_ASK_STUDY.md``).

Created 23 December 2026 (Phase 482).

The stored colour-induction generator's in-vocabulary set is re-run with the
shipped solver: the 12 families, 30 queries each, at 2, 3 and 4
demonstrations (1,080 queries, the seeds of
:func:`glm_universal.reasoning.colour_induction_study.task`).  Every
``ambiguous`` or ``unread`` refusal goes to
:func:`glm_universal.reasoning.colour_induction.ask_loop` with the task's own
true rule as oracle, at most three asks.  The report carries the tallies, the
marks Q1-Q8 declared before the code edit, the two fixed tool tasks and the
no-output control.

Integers, tuples and strings only (D7).
"""

from __future__ import annotations

import argparse
import json
from datetime import date
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..reasoning import colour_induction as ci
from ..reasoning import colour_induction_study as cis
from ..reasoning.exactness import (module_certain_float_divisions,
                                   module_float_sites)

__all__ = [
    "IN_VOCAB", "DEMOS", "QUERIES", "MAX_ASKS", "EXPECTED_PHASE_481",
    "measure", "colour_ask_report", "render", "store_path", "save", "load",
    "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
MAX_ASKS = 3
TAKEN = "2026-12-23"

#: The Phase 481 stored-report figures that must stay unchanged (Q8).
EXPECTED_PHASE_481: Dict[str, object] = {
    "in": {"queries": 1080, "right": 938, "wrong": 0, "refused": 142},
    "out": {"queries": 360, "right": 28, "wrong": 10, "refused": 322},
    "arc_right": ["1e0a9b12", "a85d4709", "ae58858e", "b91ae062", "d631b094"],
    "met": 9,
    "taken": 12,
    "missed": ["C3", "C4", "L"],
}

#: The two fixed tool tasks of Q6 (COLOUR_ASK_STUDY §1).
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
    ``wanted``, and what ``tool induce`` says on it."""
    for q in range(QUERIES):
        seed = q + 1000 * d
        pairs, (qx, qy), _rule = cis.task_with_rule(fam, seed, d)
        r = ci.solve(pairs, qx)
        if r["status"] != wanted:
            continue
        ok, text, fig = ci.induce_colour_text(pairs, qx)
        return {"family": fam, "demos": d, "seed": seed,
                "query": ci.grid_text(qx), "status": r["status"],
                "ok": ok, "ask": fig.get("ask"),
                "ask_separates": fig.get("ask_separates"),
                "names_input": "give the output for " in text,
                "key_words": ("another demonstration would decide" in text
                              if wanted == "ambiguous"
                              else "a demonstration showing it would decide"
                              in text)}
    return {"family": fam, "demos": d, "seed": None, "query": None,
            "status": wanted, "ok": None, "ask": None, "ask_separates": None,
            "names_input": False, "key_words": False}


def _no_output_control() -> Dict[str, object]:
    """Q7: on the fixed ambiguous task, answer no output to the chosen input
    and the true rule after it."""
    fam, d = FIXED_AMBIGUOUS
    for q in range(QUERIES):
        seed = q + 1000 * d
        pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
        if ci.solve(pairs, qx)["status"] != "ambiguous":
            continue
        choice = ci.ask_choice(pairs, qx)
        if choice is None:                                  # pragma: no cover
            continue
        first = choice["input"]

        def oracle(g, _first=first, _rule=rule):
            return None if g == _first else _rule(g)

        reading = ci.read_task(pairs, qx)
        before = len(reading["survivors"])
        res = ci.ask_loop(pairs, qx, oracle, max_asks=MAX_ASKS)
        first_ask = res["asks"][0] if res["asks"] else {}
        after = first_ask.get("after") or 0
        out = ci._outcome_fn(reading, pairs, reading["background"])
        with_output = sum(1 for s in reading["survivors"]
                          if out(s, first) is not None)
        removed = before - after
        grade = ("right" if res["status"] == "answered"
                 and res["answer"] == qy else
                 "wrong" if res["status"] == "answered" else "refused")
        return {"family": fam, "demos": d, "seed": seed,
                "query": ci.grid_text(qx),
                "first_input": ci.grid_text(first),
                "first_reply_none": first_ask.get("reply") is None,
                "before": before, "after": after,
                "survivors_with_output": with_output,
                "removed": removed,
                "all_outputs_removed": removed == with_output,
                "final": res["status"], "grade": grade}
    return {"final": "missing"}                            # pragma: no cover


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


def measure() -> Dict[str, object]:
    """Run the declared ask measurement on the in-vocabulary set."""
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
                    if a["separates"]:
                        sep_asks += 1
                        if a["after"] >= a["before"]:
                            sep_exceptions.append({
                                "family": fam, "demos": d, "query": q,
                                "input": a["input"], "before": a["before"],
                                "after": a["after"], "status": a["status"]})
                    else:
                        read_asks += 1
                        if a["status"] == "unread":
                            read_unresolved.append({
                                "family": fam, "demos": d, "query": q,
                                "input": a["input"], "status": a["status"]})
                    if a["reply"] is None:
                        no_out_replies += 1
                row = _refusal_row(fam, d, q, r0["status"], res, qy)
                rows.append(row)
                if row["grade"] == "right":
                    right += 1
                    by_family[fam]["right"] += 1
                    if row["asks"] == 1:
                        one_ask += 1
                elif row["grade"] == "wrong":
                    wrong += 1
                    by_family[fam]["wrong"] += 1
                else:
                    still += 1
                    by_family[fam]["still_refused"] += 1
                    st = str(res["status"])
                    still_by_status[st] = still_by_status.get(st, 0) + 1
    refused = refusing["ambiguous"] + refusing["unread"]
    fixed_amb = _fixed_task(*FIXED_AMBIGUOUS, "ambiguous")
    fixed_unread = _fixed_task(*FIXED_UNREAD, "unread")
    control = _no_output_control()
    phase_ok, phase_info = _phase_481_ok()
    marks = {
        "Q1": wrong == 0 and queries == 1080,
        "Q2": refused > 0 and 100 * right >= 80 * refused,
        "Q3": right > 0 and 100 * one_ask >= 80 * right,
        "Q4": refused > 0
        and 100 * (refused - first_no_input) >= 90 * refused,
        "Q5": (sep_asks > 0 and not sep_exceptions
               and not read_unresolved),
        "Q6": bool(fixed_amb["ok"]) is False
        and bool(fixed_unread["ok"]) is False
        and bool(fixed_amb["ask"]) and bool(fixed_unread["ask"])
        and bool(fixed_amb["names_input"]) and bool(fixed_unread["names_input"])
        and bool(fixed_amb["key_words"]) and bool(fixed_unread["key_words"]),
        "Q7": (control.get("first_reply_none") is True
               and control.get("all_outputs_removed") is True
               and control.get("grade") != "wrong"
               and control.get("before", 0) > 0),
        "Q8": phase_ok,
    }
    return {
        "taken": TAKEN, "fresh": True,
        "set": {"queries": queries, "families": list(IN_VOCAB),
                "demos": list(DEMOS), "max_asks": MAX_ASKS},
        "baseline": {"statuses": base, "refusals": refused,
                     "ambiguous": refusing["ambiguous"],
                     "unread": refusing["unread"]},
        "after_asking": {
            "right": right, "wrong": wrong, "still_refused": still,
            "still_by_status": still_by_status,
            "asks": asks_total, "one_ask_right": one_ask,
            "first_no_input": first_no_input, "any_no_input": any_no_input,
            "separating_asks": sep_asks, "reading_asks": read_asks,
            "no_output_replies": no_out_replies,
            "separating_shrink_exceptions": sep_exceptions,
            "reading_unresolved": read_unresolved,
            "by_family": by_family,
        },
        "fixed_tasks": {"ambiguous": fixed_amb, "unread": fixed_unread},
        "no_output_control": control,
        "phase_481": phase_info,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_ask_report() -> Dict[str, object]:
    """The live ask report (a fresh measurement of the declared set)."""
    return measure()


def _exactness() -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["reasoning/colour_induction.py",
             "reasoning/colour_induction_study.py",
             "evaluation/colour_ask.py"]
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
    """The stored colour-ask report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_ask_report.json"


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
    if not isinstance(got, dict) or "after_asking" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    a = got["after_asking"]
    base = got["baseline"]
    lines = [
        "the colour-induction ask round, in-vocabulary set",
        f"{how}, {got['taken']} -- {got['set']['queries']} queries, "
        f"at most {got['set']['max_asks']} asks",
        f"baseline: {base['statuses']}",
        f"refusals asked about: {base['refusals']} "
        f"(ambiguous {base['ambiguous']}, unread {base['unread']})",
        f"after asking: {a['right']} right, {a['wrong']} wrong, "
        f"{a['still_refused']} still refused; {a['asks']} asks",
        f"one-ask right: {a['one_ask_right']} of {a['right']}",
        f"first ask had no input: {a['first_no_input']} of "
        f"{base['refusals']}",
        f"separating asks: {a['separating_asks']}, shrink exceptions "
        f"{len(a['separating_shrink_exceptions'])}",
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
    got = colour_ask_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
