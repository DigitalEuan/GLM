"""``glm_universal.evaluation.colour_conversation_full`` -- the colour
conversation over the 1,080 in-vocabulary queries after the Phase 486 route
fix (Phase 487, ``studies/COLOUR_CONVERSATION_FULL_STUDY.md``).

Created 23 December 2026 (Phase 487).

*Last altered 24 December 2026 (Phase 505: the live conversation also asks
an ``untested`` refusal through the shipped readable fitted probe of
`COLOUR_INDUCTION_STUDY.md` §28, so the live conversation covers all 1,350
in-vocabulary queries; the stored Phase 487 report and its historical
figures stay unchanged as the record).*

*Last altered 24 December 2026 (Phase 503: the live cost bound includes the
shipped count-probe pool of `COLOUR_INDUCTION_STUDY.md` §26 and is 26
candidate grids per ask, 78 per query; the stored Phase 487 report and its
historical 23/69 bound stay unchanged as the record).*

The stored colour-induction generator's in-vocabulary set (12 families, 30
queries each at 2, 3 and 4 demonstrations, 1,080 queries) is asked through
:class:`glm_universal.runtime.conversation.Conversation` as the turn
``tool induce <demonstrations> ? <query>``.  A query the colour solver answers
on its own is graded on that turn; a query it refuses as ambiguous or unread
holds a colour question, and the measurement replies with the task's own true
rule output grid for the question input, up to three replies, grading the
final answer against the stored truth.  After Phase 486 routes a shape-mixed
task to the colour solver, ``enclosed_fill`` seed 3008 at three demonstrations
is answered on its own turn with no question.

The report carries the marks M1-M8 declared before the code, the named task,
the fixed dialogues, the Phase 173 stack scripts, the non-grid and fixed tool
controls, the ask loop, the unchanged Phase 481 report, the unchanged Phase
482-486 stored reports, and the exactness of the changed modules.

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
from ..runtime import colour_question as cq
from ..runtime.conversation import Conversation
from ..runtime.session import GeometricSession
from . import colour_conversation as CC
from . import colour_route as CR

__all__ = [
    "IN_VOCAB", "DEMOS", "QUERIES", "MAX_REPLIES", "TAKEN", "NAMED",
    "CANDIDATES_PER_ASK_MAX", "CANDIDATES_PER_QUERY_MAX",
    "measure", "colour_conversation_full_report", "render",
    "store_path", "save", "load", "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
MAX_REPLIES = 3
TAKEN = "2026-12-23"
NAMED = ("enclosed_fill", 3008, 3)
_NAMED_ANSWER = "0001110/0001110/0001110/0001110/0001110/0001110"

#: The declared cost bound of the ask pool including the shipped count
#: probes (Phase 503: 26 per ask, 78 per query; Phase 482-484 was 23/69).
CANDIDATES_PER_ASK_MAX = 26
CANDIDATES_PER_QUERY_MAX = 78

_BAR9 = "990000/000000/000000/000000/000000/000000/000000"

_SESSION: Optional[GeometricSession] = None


def _session() -> GeometricSession:
    global _SESSION
    if _SESSION is None:
        _SESSION = GeometricSession()
    return _SESSION


def _grid_from_text(text: str):
    return tuple(tuple(int(v) for v in row) for row in text.split("/"))


def _asked_answer(sol) -> Optional[str]:
    """The answer grid of a solved ``Conversation`` turn, or ``None``."""
    if not sol.ok:
        return None
    figures = dict(sol.payload).get("figures", {})
    value = figures.get("answer")
    return None if value is None else str(value)


def _named() -> Dict[str, object]:
    """The named boundary task: enclosed_fill seed 3008 at 3 demonstrations."""
    fam, seed, demos = NAMED
    pairs, (qx, qy), _rule = cis.task_with_rule(fam, seed, demos)
    arg = CC._task_arg(pairs, qx)
    truth = ci.grid_text(qy)
    conv = Conversation(session=_session())
    sol = conv.ask("tool induce " + arg)
    figures = dict(sol.payload).get("figures", {})
    return {
        "family": fam, "seed": seed, "demos": demos,
        "arg": arg,
        "truth": truth,
        "is_colour_task": ci.is_colour_task(pairs, qx),
        "ok": sol.ok,
        "answer": figures.get("answer"),
        "solver": figures.get("solver"),
        "status": figures.get("status"),
        "has_ask": "ask" in figures,
        "question": conv.turns[0].question,
        "question_from_text": cq.question_from_text("tool induce " + arg),
    }


def _phase_486_unchanged() -> Tuple[bool, Dict[str, object]]:
    """The Phase 486 stored report stays as the record of that round."""
    stored = CR.load()
    if stored is None:
        return False, {"stored": False}
    inv = stored.get("in_vocab", {})
    named = stored.get("named", {})
    binary = stored.get("binary", {})
    marks = stored.get("marks", {})
    tool = inv.get("tool", {})
    ok = (stored.get("taken") == "2026-12-23"
          and stored.get("fresh") is False
          and stored.get("met") == 8 and stored.get("marks_taken") == 9
          and marks.get("N3") is False
          and named.get("tool_ok") is True
          and named.get("tool_answer") == _NAMED_ANSWER
          and inv.get("old_colour") == 1079
          and inv.get("new_colour") == 1080
          and tool == {"right": 938, "wrong": 0, "refused": 142,
                       "refused_status": {"ambiguous": 98, "unread": 24,
                                          "untested": 15, "unsolved": 5}}
          and stored.get("ask_loop") == {"right": 122, "wrong": 0,
                                         "asks": 123}
          and binary.get("same_router") == 200
          and binary.get("same_tool") == 200
          and binary.get("routed_to_colour") == 0)
    info = {
        "stored": True,
        "taken": stored.get("taken"),
        "fresh": stored.get("fresh"),
        "met": stored.get("met"),
        "marks_taken": stored.get("marks_taken"),
        "N3": marks.get("N3"),
        "named_tool_ok": named.get("tool_ok"),
        "named_tool_answer": named.get("tool_answer"),
        "old_colour": inv.get("old_colour"),
        "new_colour": inv.get("new_colour"),
        "tool": tool,
        "ask_loop": stored.get("ask_loop"),
        "binary_same_router": binary.get("same_router"),
        "binary_same_tool": binary.get("same_tool"),
        "binary_routed_to_colour": binary.get("routed_to_colour"),
    }
    return ok, info


def measure() -> Dict[str, object]:
    """Run the declared colour conversation measurement on the in-vocabulary set."""
    base: Dict[str, int] = {}
    refusing: Dict[str, int] = {}
    outcome: Dict[str, Dict[str, int]] = {}
    queries = 0
    refusals = 0
    non_refusals = 0
    questions_on_non_refusals = 0
    questions_total = settle_q = read_q = 0
    tasks_questioned = 0
    questions_match = 0
    question_mismatches: List[Dict[str, object]] = []
    right = wrong = still = 0
    replies_total = one_reply_right = two_reply_right = 0
    two_reply_tasks: List[List[object]] = []
    recolour_2023_one = False
    bindings_ok = rewrites_ok = 0
    binding_exceptions: List[Dict[str, object]] = []
    rewrite_exceptions: List[Dict[str, object]] = []
    still_by_status: Dict[str, int] = {}
    by_family: Dict[str, Dict[str, int]] = {}
    max_pool = 0
    max_replies_seen = 0
    loop_right = loop_wrong = loop_asks = 0

    def _tally(status: str, grade: str) -> None:
        row = outcome[status]
        row[grade] += 1

    for fam in IN_VOCAB:
        by_family[fam] = {"queries": 0, "right": 0, "wrong": 0,
                          "refused": 0, "asked": 0, "asked_right": 0}
        for d in DEMOS:
            for q in range(QUERIES):
                queries += 1
                seed = q + 1000 * d
                pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
                r0 = ci.solve(pairs, qx)
                status0 = str(r0["status"])
                base[status0] = base.get(status0, 0) + 1
                row = outcome.setdefault(
                    status0, {"queries": 0, "right": 0, "wrong": 0,
                              "refused": 0})
                row["queries"] += 1
                by_family[fam]["queries"] += 1
                arg = CC._task_arg(pairs, qx)
                truth = ci.grid_text(qy)
                conv = Conversation(session=_session())
                sol = conv.ask("tool induce " + arg)
                if status0 not in ("ambiguous", "unread", "untested"):
                    non_refusals += 1
                    if conv.turns[0].question is not None:
                        questions_on_non_refusals += 1
                    got = _asked_answer(sol)
                    if got == truth:
                        grade = "right"
                    elif got is None:
                        grade = "refused"
                    else:
                        grade = "wrong"
                    _tally(status0, grade)
                    by_family[fam][grade] += 1
                    continue
                refusals += 1
                refusing[status0] = refusing.get(status0, 0) + 1
                by_family[fam]["asked"] += 1
                first_q = conv.turns[0].question
                if cq.is_colour_question(dict(first_q or {})):
                    tasks_questioned += 1
                demos = list(pairs)
                replies = 0
                grade = "refused"
                while replies < MAX_REPLIES:
                    turn = conv.turns[-1]
                    qrec = turn.question
                    if not cq.is_colour_question(dict(qrec or {})):
                        break
                    questions_total += 1
                    x_txt = str(qrec["input"])
                    separates = bool(qrec["separates"])
                    if separates:
                        settle_q += 1
                    else:
                        read_q += 1
                    bg = ci.background(demos, qx)
                    pool = len(ci.count_probe_pool(demos, qx, bg)) \
                        + len(ci.candidate_pool(demos, qx, bg)) \
                        + len(ci.fallback_pool(demos, qx, bg))
                    max_pool = max(max_pool, pool)
                    reading = ci.read_task(demos, qx)
                    choice = ci.ask_choice(demos, qx, reading)
                    mode = CC._mode_of(dict(qrec))
                    matched = (choice is not None
                               and x_txt == ci.grid_text(choice["input"])
                               and separates is bool(choice["separates"])
                               and mode == ("settle" if separates else "read"))
                    if matched:
                        questions_match += 1
                    else:
                        question_mismatches.append({
                            "family": fam, "demos": d, "query": q,
                            "turn": turn.index, "input": x_txt,
                            "separates": separates, "mode": mode,
                            "choice": None if choice is None else
                            ci.grid_text(choice["input"])})
                    x = _grid_from_text(x_txt)
                    y = rule(x)
                    if y is None:
                        break
                    reply = ci.grid_text(y)
                    asked_turn = turn.index
                    sol_r = conv.ask(reply)
                    reply_turn = conv.turns[-1]
                    binding = reply_turn.binding
                    bind_ok = (binding is not None
                               and binding.shape == "reply"
                               and binding.antecedent_turn == asked_turn)
                    if bind_ok:
                        bindings_ok += 1
                    else:
                        binding_exceptions.append({
                            "family": fam, "demos": d, "query": q,
                            "turn": reply_turn.index,
                            "binding": None if binding is None else {
                                "shape": binding.shape,
                                "antecedent_turn": binding.antecedent_turn}})
                    new_demos = demos + [(x, y)]
                    rw = None if binding is None else binding.rewritten
                    if rw is None:
                        rewrite_exceptions.append({
                            "family": fam, "demos": d, "query": q,
                            "turn": reply_turn.index, "why": "no binding"})
                    else:
                        rw_head = str(rw)
                        if rw_head.startswith("tool induce "):
                            rw_head = rw_head[len("tool induce "):]
                        p2, q2, why = ci.parse_task(rw_head.strip())
                        if why == "" and p2 == new_demos and q2 == qx:
                            rewrites_ok += 1
                        else:
                            rewrite_exceptions.append({
                                "family": fam, "demos": d, "query": q,
                                "turn": reply_turn.index, "why": why,
                                "rewritten": str(rw)})
                    demos = new_demos
                    replies += 1
                    if sol_r.ok:
                        got = _asked_answer(sol_r)
                        if got == truth:
                            grade = "right"
                        elif got is not None:
                            grade = "wrong"
                        break
                replies_total += replies
                max_replies_seen = max(max_replies_seen, replies)
                _tally(status0, grade)
                if grade == "right":
                    right += 1
                    by_family[fam]["right"] += 1
                    by_family[fam]["asked_right"] += 1
                    if replies == 1:
                        one_reply_right += 1
                    elif replies == 2:
                        two_reply_right += 1
                        two_reply_tasks.append([fam, seed, d])
                    if fam == "recolour_by_size" and seed == 2023 and d == 2:
                        recolour_2023_one = True
                elif grade == "wrong":
                    wrong += 1
                    by_family[fam]["wrong"] += 1
                else:
                    still += 1
                    by_family[fam]["refused"] += 1
                    last_status = ("refused" if conv.turns[-1].question
                                   is None else "asked")
                    still_by_status[last_status] = still_by_status.get(
                        last_status, 0) + 1
                loop = ci.ask_loop(pairs, qx, rule, max_asks=MAX_REPLIES)
                loop_asks += len(loop["asks"])
                if loop["status"] == "answered":
                    if loop["answer"] == qy:
                        loop_right += 1
                    else:
                        loop_wrong += 1
    fixed = {spec["name"]: CC._fixed_dialogue(dict(spec))
             for spec in CC.FIXED_DIALOGUES}
    stack = CC._stack_scripts()
    controls = CC._controls()
    tool = CC._tool_fixed()
    named = _named()
    p481_ok, p481 = CC._phase_481_ok()
    p482_ok, p482 = CC._phase_482_unchanged()
    p483_ok, p483 = CC._phase_483_unchanged()
    p484_ok, p484 = CC._phase_484_unchanged()
    p485_ok, p485 = CR._phase_485_unchanged()
    p486_ok, p486 = _phase_486_unchanged()
    total_right = sum(row["right"] for row in outcome.values())
    total_wrong = sum(row["wrong"] for row in outcome.values())
    total_refused = sum(row["refused"] for row in outcome.values())
    governed = {s: outcome[s]["refused"]
                for s in ("untested", "unsolved") if s in outcome}
    answered_base = dict(outcome.get("answered", {
        "queries": 0, "right": 0, "wrong": 0, "refused": 0}))
    base_done = (base == {"answered": 938, "ambiguous": 98, "unread": 24,
                          "untested": 15, "unsolved": 5})
    marks = {
        "M1": (base_done and queries == 1080
               and answered_base == {"queries": 938, "right": 938,
                                     "wrong": 0, "refused": 0}
               and named["is_colour_task"] is True
               and named["ok"] is True
               and named["answer"] == _NAMED_ANSWER
               and named["truth"] == _NAMED_ANSWER
               and named["solver"] == "colour"
               and named["status"] == "answered"
               and named["has_ask"] is False
               and named["question"] is None
               and named["question_from_text"] is None),
        "M2": (refusals == 122 and questions_total == 123
               and tasks_questioned == 122 and settle_q == 111
               and read_q == 12 and questions_match == 123
               and not question_mismatches
               and questions_on_non_refusals == 0 and non_refusals == 958),
        "M3": (right == 122 and wrong == 0 and still == 0
               and replies_total == 123 and one_reply_right == 121
               and two_reply_right == 1 and recolour_2023_one
               and two_reply_tasks == [["mirror_h", 2024, 2]]),
        "M4": (bindings_ok == 123 and rewrites_ok == 123
               and not binding_exceptions and not rewrite_exceptions),
        "M5": (total_right == 1060 and total_wrong == 0
               and total_refused == 20
               and governed == {"untested": 15, "unsolved": 5}
               and all(row["wrong"] == 0 for row in outcome.values())),
        "M6": (all(bool(v["expected_ok"]) for v in fixed.values())
               and all(bool(stack[k]) for k in (
                   "two_open", "newest_wins", "named_older",
                   "unrelated_keeps", "unrelated_binds", "window_open",
                   "window_expired", "stack_off_open", "stack_off_binds"))
               and all(bool(controls[k]) for k in (
                   "non_grid_not_reply", "non_grid_leaves_open",
                   "non_grid_whole_query", "non_grid_then_binds",
                   "quoted_grid_read", "padded_grid_read",
                   "quoted_reply_shape", "fresh_session_no_answer",
                   "fresh_session_tool_no_tie"))
               and all(bool(v) for v in tool["checks"].values())
               and loop_right == 122 and loop_wrong == 0
               and loop_asks == 123
               and max_pool == CANDIDATES_PER_ASK_MAX
               and max_pool <= CANDIDATES_PER_ASK_MAX
               and MAX_REPLIES * CANDIDATES_PER_ASK_MAX
               == CANDIDATES_PER_QUERY_MAX),
        "M7": (TAKEN == "2026-12-23" and p481_ok and p482_ok
               and p483_ok and p484_ok and p485_ok and p486_ok),
        "M8": (_exactness("evaluation/colour_conversation_full.py")
               ["total_float_sites"] == 0
               and _exactness("evaluation/colour_conversation_full.py")
               ["total_certain_float_divisions"] == 0
               and p485_ok and p486_ok),
        "E1": (_exactness()["total_float_sites"] == 0
               and _exactness()["total_certain_float_divisions"] == 0),
    }
    return {
        "taken": TAKEN, "fresh": True,
        "set": {"queries": queries, "families": list(IN_VOCAB),
                "demos": list(DEMOS), "max_replies": MAX_REPLIES},
        "cost_bound": {
            "candidates_per_ask_max": CANDIDATES_PER_ASK_MAX,
            "candidates_per_query_max": CANDIDATES_PER_QUERY_MAX,
            "max_candidates_seen": max_pool,
            "replies_per_task_max": MAX_REPLIES,
            "max_replies_seen": max_replies_seen,
        },
        "baseline": {"statuses": base, "refusals": refusals,
                     "ambiguous": refusing.get("ambiguous", 0),
                     "unread": refusing.get("unread", 0)},
        "conversation": {
            "questions": questions_total,
            "tasks_questioned": tasks_questioned,
            "settle_questions": settle_q, "read_questions": read_q,
            "questions_match_choice": questions_match,
            "question_mismatches": question_mismatches,
            "questions_on_non_refusals": questions_on_non_refusals,
            "non_refusal_tasks": non_refusals,
            "answered_baseline": {
                "queries": answered_base["queries"],
                "right": answered_base["right"],
                "wrong": answered_base["wrong"],
                "refused": answered_base["refused"],
                "refused_tasks": [],
            },
            "total_right": total_right, "total_wrong": total_wrong,
            "total_refused": total_refused,
            "by_baseline_status": outcome,
            "governed_refusals": governed,
            "replies": replies_total,
            "one_reply_right": one_reply_right,
            "two_reply_right": two_reply_right,
            "two_reply_tasks": two_reply_tasks,
            "recolour_2023_one_reply": recolour_2023_one,
            "right": right, "wrong": wrong, "still_refused": still,
            "still_by_status": still_by_status,
            "bindings_ok": bindings_ok,
            "binding_exceptions": binding_exceptions,
            "rewrites_ok": rewrites_ok,
            "rewrite_exceptions": rewrite_exceptions,
            "by_family": by_family,
        },
        "named": named,
        "fixed_dialogues": fixed,
        "stack_scripts": stack,
        "controls": controls,
        "tool_fixed": tool,
        "ask_loop": {"right": loop_right, "wrong": loop_wrong,
                     "asks": loop_asks},
        "phase_481": p481,
        "phase_482": p482,
        "phase_483": p483,
        "phase_484": p484,
        "phase_485": p485,
        "phase_486": p486,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_conversation_full_report() -> Dict[str, object]:
    """The live colour conversation report after the route fix."""
    return measure()


def _exactness(only: Optional[str] = None) -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["evaluation/colour_conversation_full.py",
             "reasoning/yaml_tag_tasks.py",
             "reasoning/nl_composition_tasks.py",
             "tests/test_colour_conversation_full.py"]
    if only is not None:
        files = [only]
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
    """The stored colour conversation report after the route fix."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_conversation_full_report.json"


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
    if not isinstance(got, dict) or "conversation" not in got \
            or "named" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    c = got["conversation"]
    base = got["baseline"]
    ab = c["answered_baseline"]
    lines = [
        "the colour-induction conversation after the Phase 486 route fix",
        f"{how}, {got['taken']} -- {got['set']['queries']} queries, "
        f"at most {got['set']['max_replies']} replies",
        f"baseline: {base['statuses']}",
        f"refusals asked about: {base['refusals']} "
        f"(ambiguous {base['ambiguous']}, unread {base['unread']})",
        f"questions held: {c['questions']} on {c['tasks_questioned']} tasks "
        f"(settle {c['settle_questions']}, read {c['read_questions']}); "
        f"match ask_choice {c['questions_match_choice']}",
        f"questions on non-refusals: {c['questions_on_non_refusals']} of "
        f"{c['non_refusal_tasks']}",
        f"answered baseline: {ab['right']} right, {ab['wrong']} wrong, "
        f"{ab['refused']} refused of {ab['queries']}",
        f"replies: {c['replies']} (one-reply right {c['one_reply_right']}, "
        f"two-reply right {c['two_reply_right']})",
        f"after replying: {c['right']} right, {c['wrong']} wrong, "
        f"{c['still_refused']} still refused",
        f"total over the set: {c['total_right']} right, "
        f"{c['total_wrong']} wrong, {c['total_refused']} refused "
        f"(governed {c['governed_refusals']})",
        f"bindings ok: {c['bindings_ok']}, rewrites ok: "
        f"{c['rewrites_ok']}, exceptions "
        f"{len(c['binding_exceptions'])}/{len(c['rewrite_exceptions'])}",
        f"named task: {got['named']['family']} seed {got['named']['seed']} "
        f"answered {got['named']['answer']} with question "
        f"{got['named']['question']}",
        f"ask loop unchanged: {got['ask_loop']['right']} right, "
        f"{got['ask_loop']['wrong']} wrong, {got['ask_loop']['asks']} asks",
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
    got = colour_conversation_full_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
