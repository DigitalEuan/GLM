"""``glm_universal.evaluation.colour_conversation`` -- holding the
colour-induction ask open in the conversation and reading the reply back as a
demonstration (Phase 485, ``studies/COLOUR_CONVERSATION_STUDY.md``).

Created 23 December 2026 (Phase 485).

*Last altered 24 December 2026 (Phase 505: the live conversation also asks
an ``untested`` refusal through the shipped readable fitted probe of
`COLOUR_INDUCTION_STUDY.md` §28, and ``EXPECTED_PHASE_481`` rests to the new
shipped in-vocabulary 1,188 right, 0 wrong, 162 refused (the stored Phase 485
report stays unchanged as the record).*

*Last altered 24 December 2026 (Phase 503: the live fixed dialogues, stack
script and tool checks follow the shipped count-probe ask of
`COLOUR_INDUCTION_STUDY.md` §26: `mirror_h` 2024 asks `120/000` and answers
right in one reply `120021/000000`; `recolour_by_size` 2023 asks
`990/000/009` and answers right in one reply `770/000/001`; the live cost
bound counts the count probes and is 26 candidate grids per ask, 78 per
query.  The stored Phase 485 report stays unchanged as the record).*

*Last altered 23 December 2026 (Phase 494: ``EXPECTED_PHASE_481``'s ``arc_right`` list gains ``d43fd935`` after the line-drawing operator ``lines_to_hub`` of ``COLOUR_INDUCTION_STUDY.md`` §17; the synthetic figures and the stored Phase 485 to 487 reports stay as the records of their rounds).*

*Last altered 23 December 2026 (Phase 493: ``EXPECTED_PHASE_481``'s ``arc_right`` list gains ``5521c0d9`` after the per-object operator ``lift_objects`` of ``COLOUR_INDUCTION_STUDY.md`` §16; the synthetic figures and the stored Phase 485 to 487 reports stay as the records of their rounds).*

*Last altered 23 December 2026 (Phase 492: ``EXPECTED_PHASE_481`` is restated
to the retaken report after the in-vocabulary families ``chain3`` and
``chain4`` join the set: in vocabulary 1,350 queries, 1,183 right, 0 wrong,
167 refused; outside 450 queries, 0 right, 0 wrong, 450 refused; 11 of 12 marks
with only L missed).*

*Last altered 23 December 2026 (Phase 491: ``EXPECTED_PHASE_481`` is restated
to the retaken report after the out-of-vocabulary family
``recolour_by_exact_size`` joins the set: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 450 queries, 0 right, 0 wrong, 450
refused; 11 of 12 marks with only L missed).*

*Last altered 23 December 2026 (Phase 490: ``EXPECTED_PHASE_481`` is restated
to the retaken report after ``count_bar`` moved into the in-vocabulary set and
``diagonal_line`` replaced it outside: in vocabulary 1,170 queries, 1,003
right, 0 wrong, 167 refused; outside 360 queries, 0 right, 0 wrong, 360
refused; 10 of 12 marks with C4 and L missed).*

*Last altered 23 December 2026 (Phase 489: ``EXPECTED_PHASE_481`` is restated
to the retaken Phase 481 report after ``bar_of_objects`` of
``COLOUR_INDUCTION_STUDY.md`` §12: outside the vocabulary 65 right, 0 wrong,
295 refused; 10 of 12 marks with C4 and L missed; the in-vocabulary figures,
ARC list and other constants stay unchanged).*

*Last altered 23 December 2026 (Phase 488: ``EXPECTED_PHASE_481``'s
``arc_right`` list is restated to the eight tasks of the retaken Phase 481
report after the three new colour-induction families of
``COLOUR_INDUCTION_STUDY.md`` §11; the synthetic figures, marks and the other
constants stay unchanged).*

The stored colour-induction generator's in-vocabulary set is re-run through
:class:`glm_universal.runtime.conversation.Conversation`: every one of the
1,080 queries is asked as the turn ``tool induce <demonstrations> ? <query>``.
A turn whose colour refusal names an input holds a colour question on the
turn (:mod:`glm_universal.runtime.colour_question`); the measurement replies
with the task's own true rule output grid for that input, up to three
replies, and grades the final answer against the stored truth.  The report
carries the marks H1-H8 declared before the code edit, the fixed dialogues,
the Phase 173 stack scripts, the non-grid and no-conversation controls, the
unchanged tool text and ask loop, and the Phase 481-484 reports.

Integers, tuples and strings only (D7).
"""

from __future__ import annotations

import argparse
import contextlib
import json
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..reasoning import colour_induction as ci
from ..reasoning import colour_induction_study as cis
from ..reasoning.exactness import (module_certain_float_divisions,
                                   module_float_sites)
from ..runtime import colour_question as cq
from ..runtime import conversation as cv
from ..runtime.conversation import Conversation
from ..runtime.session import GeometricSession
from . import colour_ask as CA
from . import colour_ask_pool as CP
from . import colour_ask_read as CR

__all__ = [
    "IN_VOCAB", "DEMOS", "QUERIES", "MAX_REPLIES", "EXPECTED_PHASE_481",
    "EXPECTED_PHASE_482", "EXPECTED_PHASE_483", "EXPECTED_PHASE_484",
    "FIXED_DIALOGUES", "measure", "colour_conversation_report", "render",
    "store_path", "save", "load", "main",
]

IN_VOCAB: Tuple[str, ...] = cis.IN_VOCAB
DEMOS: Tuple[int, ...] = cis.DEMOS
QUERIES: int = cis.QUERIES
MAX_REPLIES = 3
TAKEN = "2026-12-23"

#: The Phase 481 stored-report figures that must stay unchanged (H8).
EXPECTED_PHASE_481: Dict[str, object] = {
    "in": {"queries": 1350, "right": 1188, "wrong": 0, "refused": 162},
    "out": {"queries": 450, "right": 0, "wrong": 0, "refused": 450},
    "arc_right": ["00dbd492", "1e0a9b12", "45737921", "5521c0d9",
                  "7953d61e", "a85d4709", "ae58858e", "b91ae062",
                  "d43fd935", "d631b094"],
    "met": 11,
    "taken": 12,
    "missed": ["L"],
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

#: The Phase 484 stored-report figures that stay as the record of that round.
EXPECTED_PHASE_484: Dict[str, object] = {
    "taken": "2026-12-23", "fresh": False,
    "right": 122, "wrong": 0, "still_refused": 0,
    "asks": 123, "one_ask_right": 121,
    "refusals": 122, "ambiguous": 98, "unread": 24,
    "met": 8, "marks_taken": 8,
    "max_candidates_seen": 23,
}

#: The declared cost bound of the ask pool including the shipped count
#: probes (Phase 503: 26 per ask, 78 per query; Phase 482-484 was 23/69).
CANDIDATES_PER_ASK_MAX = 26
CANDIDATES_PER_QUERY_MAX = 78

BAR9 = "990000/000000/000000/000000/000000/000000/000000"

#: The four fixed dialogues of H8: each reply grid is the true rule's output
#: for the question input the turn before it holds.
FIXED_DIALOGUES: Tuple[Dict[str, object], ...] = (
    {"name": "mirror_h_2024", "family": "mirror_h", "seed": 2024, "demos": 2,
     "replies": ("120021/000000",),
     "questions": (("120/000", True, "settle"),),
     "answer": "000000/000000"},
    {"name": "recolour_by_size_2023", "family": "recolour_by_size",
     "seed": 2023, "demos": 2,
     "replies": ("770/000/001",),
     "questions": (("990/000/009", True, "settle"),),
     "answer": "002222/000000/100000/022220/000000/022000/022000"},
    {"name": "recolour_by_size_2000", "family": "recolour_by_size",
     "seed": 2000, "demos": 2,
     "replies": ("000000/050000/500000/000044/111044/000000",),
     "questions": (("000000/090000/900000/000099/999099/000000", False,
                    "read"),),
     "answer": "000000/050000/400000/400044/444044/000000"},
    {"name": "mirror_h_2001", "family": "mirror_h", "seed": 2001, "demos": 2,
     "replies": ("100001/000000",),
     "questions": (("100/000", True, "settle"),),
     "answer": "005500/071170"},
)

#: The answered colour task of Phase 481 (H6).
_RECOLOUR_TASK = "120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030"

_SESSION: Optional[GeometricSession] = None


def _session() -> GeometricSession:
    global _SESSION
    if _SESSION is None:
        _SESSION = GeometricSession()
    return _SESSION


def _task_arg(pairs, query) -> str:
    return " ; ".join(f"{ci.grid_text(a)} -> {ci.grid_text(b)}"
                      for a, b in pairs) + " ? " + ci.grid_text(query)


def _grid_from_text(text: str):
    return tuple(tuple(int(v) for v in row) for row in text.split("/"))


def _answer_of(solution) -> Optional[str]:
    """The answer grid of a solved ``tool induce`` solution, or ``None``."""
    if not solution.ok:
        return None
    figures = dict(solution.payload).get("figures", {})
    value = figures.get("answer")
    return None if value is None else str(value)


@contextlib.contextmanager
def _stack(flag: bool):
    old = cv.OPEN_TIE_STACK
    cv.OPEN_TIE_STACK = flag
    try:
        yield
    finally:
        cv.OPEN_TIE_STACK = old


def _mode_of(record: Dict[str, object]) -> str:
    text = str(record.get("text", ""))
    if "to settle it, give the output for " in text:
        return "settle"
    if "to read it, give the output for " in text:
        return "read"
    return "other"


def _fixed_dialogue(spec: Dict[str, object]) -> Dict[str, object]:
    """Run one declared fixed dialogue and check it against ``spec``."""
    pairs, (qx, qy), rule = cis.task_with_rule(
        str(spec["family"]), int(spec["seed"]), int(spec["demos"]))
    truth = ci.grid_text(qy)
    conv = Conversation(session=_session())
    sol = conv.ask("tool induce " + _task_arg(pairs, qx))
    turns: List[Dict[str, object]] = []
    checks: List[bool] = []
    replies = list(spec["replies"])
    questions = list(spec["questions"])
    demos = list(pairs)
    for i, reply in enumerate(replies):
        turn = conv.turns[i]
        q = turn.question or {}
        want_input, want_sep, want_mode = questions[i]
        xg = _grid_from_text(str(q.get("input", "")))
        yg = rule(xg)
        reply_true = yg is not None and ci.grid_text(yg) == reply
        mode = _mode_of(q)
        ok_q = (cq.is_colour_question(dict(q))
                and q.get("input") == want_input
                and bool(q.get("separates")) is bool(want_sep)
                and mode == want_mode)
        checks.append(ok_q and reply_true)
        turns.append({"index": turn.index, "ok": turn.ok,
                      "question": {"input": q.get("input"),
                                   "separates": q.get("separates"),
                                   "mode": mode},
                      "reply": reply, "reply_true": reply_true})
        demos = demos + [(xg, yg)]
        sol = conv.ask(reply)
        bt = conv.turns[-1]
        binding = bt.binding
        ok_bind = (binding is not None and binding.shape == "reply"
                   and binding.antecedent_turn == i)
        checks.append(ok_bind)
        answered = _answer_of(sol)
        last_q = bt.question
        turns[-1].update({
            "binding": None if binding is None else {
                "shape": binding.shape,
                "antecedent_turn": binding.antecedent_turn,
                "rewritten": binding.rewritten},
            "answered": answered,
            "status": "answered" if sol.ok else
                      ("asked" if last_q is not None else "refused"),
            "next_question": (None if last_q is None else
                              {"input": last_q.get("input"),
                               "separates": last_q.get("separates"),
                               "mode": _mode_of(dict(last_q))}),
        })
    final_answer = _answer_of(sol)
    grade = ("right" if final_answer == truth else
             "wrong" if final_answer is not None else "refused")
    checks.append(grade == "right" and len(conv.turns) == len(replies) + 1)
    # the truth of the fixed task is the stored truth of `cis.task`
    checks.append(truth == str(spec["answer"]))
    return {"name": spec["name"], "family": spec["family"],
            "seed": spec["seed"], "demos": spec["demos"],
            "query": ci.grid_text(qx), "truth": truth,
            "replies": replies, "turns": turns, "grade": grade,
            "final_answer": final_answer,
            "expected_ok": all(checks)}


def _stack_scripts() -> Dict[str, object]:
    """The four Phase 173 stack scripts of H5 over two fixed colour tasks."""
    a_pairs, (aq, atruth), _ = cis.task_with_rule("mirror_h", 2001, 2)
    b_pairs, (bq, btruth), _ = cis.task_with_rule("recolour_by_size", 2023, 2)
    a_task = "tool induce " + _task_arg(a_pairs, aq)
    b_task = "tool induce " + _task_arg(b_pairs, bq)
    a_grid = "100001/000000"
    b_grid = "770/000/001"
    a_truth = ci.grid_text(atruth)
    b_truth = ci.grid_text(btruth)
    unrelated = "describe carbon"

    conv = Conversation(session=_session())
    conv.ask(a_task)
    conv.ask(b_task)
    two_open = [t.index for t in conv.open_ties()] == [1, 0]
    sol_b = conv.ask(b_grid)
    bt = conv.turns[-1]
    newest_wins = (bt.binding is not None and bt.binding.shape == "reply"
                   and bt.binding.antecedent_turn == 1
                   and bt.binding.also == (0,)
                   and _answer_of(sol_b) == b_truth
                   and [t.index for t in conv.open_ties()] == [0])
    sol_a = conv.ask("turn 0: " + a_grid)
    at = conv.turns[-1]
    named_older = (at.binding is not None and at.binding.shape == "reply"
                   and at.binding.antecedent_turn == 0
                   and _answer_of(sol_a) == a_truth
                   and conv.open_ties() == ())

    conv = Conversation(session=_session())
    conv.ask(a_task)
    conv.ask(unrelated)
    unrelated_keeps = (conv.turns[-1].binding is None
                       and [t.index for t in conv.open_ties()] == [0])
    sol_u = conv.ask(a_grid)
    ut = conv.turns[-1]
    unrelated_binds = (ut.binding is not None
                       and ut.binding.antecedent_turn == 0
                       and _answer_of(sol_u) == a_truth)

    conv = Conversation(session=_session())
    conv.ask(a_task)
    for _ in range(cv.OPEN_TIE_WINDOW):
        conv.ask(unrelated)
    window_open = [t.index for t in conv.open_ties()] == [0]

    conv2 = Conversation(session=_session())
    conv2.ask(a_task)
    for _ in range(cv.OPEN_TIE_WINDOW + 1):
        conv2.ask(unrelated)
    window_expired = (conv2.open_ties() == ()
                      and conv2.expired_fit(a_grid) == (0,)
                      and conv2.shape_of(a_grid) is None)

    conv = Conversation(session=_session())
    with _stack(False):
        conv.ask(a_task)
        conv.ask(b_task)
        off_open = ([t.index for t in conv.open_ties()] == [1]
                    and conv.shape_of(b_grid) == "reply")
        sol_o = conv.ask(b_grid)
        ot = conv.turns[-1]
        off_bind = (ot.binding is not None
                    and ot.binding.antecedent_turn == 1
                    and _answer_of(sol_o) == b_truth)
    return {
        "two_open": two_open, "newest_wins": newest_wins,
        "named_older": named_older,
        "unrelated_keeps": unrelated_keeps,
        "unrelated_binds": unrelated_binds,
        "window_open": window_open, "window_expired": window_expired,
        "stack_off_open": off_open, "stack_off_binds": off_bind,
        "window": cv.OPEN_TIE_WINDOW,
    }


def _controls() -> Dict[str, object]:
    """The H7 non-grid and no-conversation controls."""
    a_pairs, (aq, atruth), _ = cis.task_with_rule("mirror_h", 2001, 2)
    a_task = "tool induce " + _task_arg(a_pairs, aq)
    a_grid = "100001/000000"
    a_truth = ci.grid_text(atruth)
    texts = ("maybe", "12/345", "desc/ribe", "hello world")

    conv = Conversation(session=_session())
    conv.ask(a_task)
    shapes = {t: conv.shape_of(t) for t in texts}
    not_reply = all(v is None for v in shapes.values())
    replies = [conv.ask(t) for t in texts]
    still_open = ([t.index for t in conv.open_ties()] == [0]
                  and all(conv.turns[-len(texts) + i].binding is None
                          for i in range(len(texts))))
    whole_queries = all(r.kind != "tool" or not r.ok for r in replies)
    sol = conv.ask(a_grid)
    binds_after = (conv.turns[-1].binding is not None
                   and conv.turns[-1].binding.antecedent_turn == 0
                   and _answer_of(sol) == a_truth)

    quoted = cq.parse_reply('"' + a_grid + '"') == a_grid
    padded = cq.parse_reply("  " + a_grid + "  ") == a_grid
    conv_q = Conversation(session=_session())
    conv_q.ask(a_task)
    quoted_reply = conv_q.shape_of('"' + a_grid + '"') == "reply"

    fresh = GeometricSession()
    sol_g = fresh.ask(a_grid)
    fresh_no_answer = (not sol_g.ok) and "tie" not in dict(sol_g.payload)
    sol_t = fresh.ask(a_task)
    fresh_tool_no_tie = (not sol_t.ok) and "tie" not in dict(sol_t.payload)

    return {
        "non_grid_shapes": shapes,
        "non_grid_not_reply": not_reply,
        "non_grid_leaves_open": still_open,
        "non_grid_whole_query": whole_queries,
        "non_grid_then_binds": binds_after,
        "quoted_grid_read": quoted,
        "padded_grid_read": padded,
        "quoted_reply_shape": quoted_reply,
        "fresh_session_no_answer": fresh_no_answer,
        "fresh_session_tool_no_tie": fresh_tool_no_tie,
    }


def _tool_fixed() -> Dict[str, object]:
    """The H6 fixed tool tasks of Phase 484, unchanged."""
    rows: Dict[str, Dict[str, object]] = {}

    def one(name: str, fam: str, seed: int, d: int) -> None:
        pairs, (qx, qy), rule = cis.task_with_rule(fam, seed, d)
        ok, text, fig = ci.induce_colour_text(pairs, qx)
        rows[name] = {"ok": ok, "status": fig.get("status"),
                      "ask": fig.get("ask"),
                      "ask_separates": fig.get("ask_separates"),
                      "text": text}

    one("mirror_h_2001", "mirror_h", 2001, 2)
    one("recolour_by_size_2000", "recolour_by_size", 2000, 2)
    one("recolour_by_size_2023", "recolour_by_size", 2023, 2)
    one("mirror_h_2024", "mirror_h", 2024, 2)
    pairs, query, why = ci.parse_task(_RECOLOUR_TASK)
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
            why == "" and ok_a is True and fig_a.get("answer") == "430/050"
            and "ask" not in fig_a and "to read it" not in text_a
            and "to settle it" not in text_a),
    }
    return {"rows": rows, "checks": checks}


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


def measure() -> Dict[str, object]:
    """Run the declared colour conversation measurement on the in-vocabulary set."""
    base: Dict[str, int] = {}
    refusing: Dict[str, int] = {}
    right = wrong = still = 0
    replies_total = one_reply_right = two_reply_right = 0
    questions_total = settle_q = read_q = 0
    tasks_questioned = 0
    questions_match = 0
    question_mismatches: List[Dict[str, object]] = []
    questions_on_non_refusals = 0
    non_refusals = 0
    answered_base_q = answered_base_right = answered_base_wrong = 0
    answered_base_refused = 0
    answered_base_refused_tasks: List[List[object]] = []
    bindings_ok = rewrites_ok = 0
    binding_exceptions: List[Dict[str, object]] = []
    rewrite_exceptions: List[Dict[str, object]] = []
    still_by_status: Dict[str, int] = {}
    by_family: Dict[str, Dict[str, int]] = {}
    two_reply_tasks: List[List[object]] = []
    recolour_2023_one = False
    max_pool = 0
    max_replies_seen = 0
    loop_right = loop_wrong = loop_asks = 0
    queries = 0
    refusals = 0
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
                arg = _task_arg(pairs, qx)
                conv = Conversation(session=_session())
                sol = conv.ask("tool induce " + arg)
                if r0["status"] not in ("ambiguous", "unread",
                                         "untested"):
                    non_refusals += 1
                    if conv.turns[0].question is not None:
                        questions_on_non_refusals += 1
                    if r0["status"] == "answered":
                        answered_base_q += 1
                        got = _answer_of(sol)
                        if got == ci.grid_text(qy):
                            answered_base_right += 1
                        elif got is None:
                            answered_base_refused += 1
                            answered_base_refused_tasks.append(
                                [fam, seed, d])
                        else:
                            answered_base_wrong += 1
                    continue
                refusals += 1
                refusing[r0["status"]] = refusing.get(r0["status"], 0) + 1
                by_family[fam]["refused"] += 1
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
                    want_mode = ("settle it" if separates else "read it")
                    mode = _mode_of(dict(qrec))
                    matched = (choice is not None
                               and x_txt == ci.grid_text(choice["input"])
                               and separates is bool(choice["separates"])
                               and mode == ("settle" if separates else "read")
                               and want_mode in str(qrec.get("text", "")))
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
                        got = _answer_of(sol_r)
                        if got == ci.grid_text(qy):
                            grade = "right"
                        elif got is not None:
                            grade = "wrong"
                        break
                replies_total += replies
                max_replies_seen = max(max_replies_seen, replies)
                if grade == "right":
                    right += 1
                    by_family[fam]["right"] += 1
                    if replies == 1:
                        one_reply_right += 1
                    elif replies == 2:
                        two_reply_right += 1
                        two_reply_tasks.append([fam, seed, d])
                        if fam == "mirror_h" and seed == 2024 and d == 2:
                            pass
                    if fam == "recolour_by_size" and seed == 2023 and d == 2:
                        recolour_2023_one = True
                elif grade == "wrong":
                    wrong += 1
                    by_family[fam]["wrong"] += 1
                else:
                    still += 1
                    by_family[fam]["still_refused"] += 1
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
    fixed = {spec["name"]: _fixed_dialogue(dict(spec))
             for spec in FIXED_DIALOGUES}
    stack = _stack_scripts()
    controls = _controls()
    tool = _tool_fixed()
    phase_ok, phase_info = _phase_481_ok()
    old482_ok, old482_info = _phase_482_unchanged()
    old483_ok, old483_info = _phase_483_unchanged()
    old484_ok, old484_info = _phase_484_unchanged()
    total_right = answered_base_right + right
    total_wrong = answered_base_wrong + wrong
    total_refused = (non_refusals - answered_base_q + answered_base_refused
                     + still)
    marks = {
        "H1": (wrong == 0 and answered_base_wrong == 0 and queries == 1080
               and answered_base_q == 938
               and answered_base_right + answered_base_refused == 938
               and base == {"answered": 938, "ambiguous": 98, "unread": 24,
                            "untested": 15, "unsolved": 5}),
        "H2": (refusals == 122 and right == 122 and wrong == 0 and still == 0
               and replies_total == 123 and one_reply_right == 121
               and two_reply_right == 1 and recolour_2023_one
               and two_reply_tasks == [["mirror_h", 2024, 2]]),
        "H3": (bindings_ok == 123 and rewrites_ok == 123
               and not binding_exceptions and not rewrite_exceptions
               and wrong == 0 and right == 122),
        "H4": (questions_total == 123 and questions_match == 123
               and not question_mismatches and tasks_questioned == 122
               and settle_q == 111 and read_q == 12
               and questions_on_non_refusals == 0 and non_refusals == 958),
        "H5": all(bool(stack[k]) for k in (
            "two_open", "newest_wins", "named_older", "unrelated_keeps",
            "unrelated_binds", "window_open", "window_expired",
            "stack_off_open", "stack_off_binds")),
        "H6": (all(tool["checks"].values())
               and loop_right == 122 and loop_wrong == 0 and loop_asks == 123
               and max_pool == CANDIDATES_PER_ASK_MAX
               and max_pool <= CANDIDATES_PER_ASK_MAX
               and MAX_REPLIES * CANDIDATES_PER_ASK_MAX
               == CANDIDATES_PER_QUERY_MAX),
        "H7": all(bool(controls[k]) for k in (
            "non_grid_not_reply", "non_grid_leaves_open",
            "non_grid_whole_query", "non_grid_then_binds",
            "quoted_grid_read", "padded_grid_read", "quoted_reply_shape",
            "fresh_session_no_answer", "fresh_session_tool_no_tie")),
        "H8": (all(bool(v["expected_ok"]) for v in fixed.values())
               and phase_ok and old482_ok and old483_ok and old484_ok),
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
            "answered_baseline": {"queries": answered_base_q,
                                  "right": answered_base_right,
                                  "wrong": answered_base_wrong,
                                  "refused": answered_base_refused,
                                  "refused_tasks":
                                      answered_base_refused_tasks},
            "total_right": total_right, "total_wrong": total_wrong,
            "total_refused": total_refused,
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
        "fixed_dialogues": fixed,
        "stack_scripts": stack,
        "controls": controls,
        "tool_fixed": tool,
        "ask_loop": {"right": loop_right, "wrong": loop_wrong,
                     "asks": loop_asks},
        "phase_481": phase_info,
        "phase_482": old482_info,
        "phase_483": old483_info,
        "phase_484": old484_info,
        "marks": marks,
        "met": sum(marks.values()), "marks_taken": len(marks),
    }


def colour_conversation_report() -> Dict[str, object]:
    """The live colour conversation report (a fresh measurement of the set)."""
    return measure()


def _exactness() -> Dict[str, object]:
    root = Path(__file__).resolve().parents[1]
    files = ["runtime/colour_question.py",
             "runtime/conversation.py",
             "evaluation/colour_conversation.py"]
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
    """The stored colour conversation report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "colour_conversation_report.json"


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
            or "fixed_dialogues" not in got:
        return None
    return got


def render(got: Dict[str, object]) -> str:
    how = "taken now" if got.get("fresh") else "read from the stored report"
    c = got["conversation"]
    base = got["baseline"]
    ab = c["answered_baseline"]
    lines = [
        "the colour-induction ask held open in the conversation",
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
        f"matched the declared ask: {c['questions_match_choice']}",
        f"replies: {c['replies']} (one-reply right {c['one_reply_right']}, "
        f"two-reply right {c['two_reply_right']})",
        f"after replying: {c['right']} right, {c['wrong']} wrong, "
        f"{c['still_refused']} still refused",
        f"total over the set: {c['total_right']} right, "
        f"{c['total_wrong']} wrong, {c['total_refused']} refused",
        f"bindings ok: {c['bindings_ok']}, rewrites ok: "
        f"{c['rewrites_ok']}, exceptions "
        f"{len(c['binding_exceptions'])}/{len(c['rewrite_exceptions'])}",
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
    got = colour_conversation_report()
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0 if got["met"] == got["marks_taken"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
