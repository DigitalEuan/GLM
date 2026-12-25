"""``glm_universal.reasoning.dialogue_rest`` -- the marks of
``DIALOGUE_REST_STUDY.md`` (Phase 301).

*Created 15 December 2026.*

What is measured
----------------
The three open lines of To-Do item 8 of ``STATUS.md`` §2.1, declared in
``dialogue_rest_tasks.py`` and the study before the code of the round:

* **W1** -- the open-question window boundary on the three declared
  ``locate`` ties: with the window at 5, every truthful first reply after
  ``0..5`` unrelated turns is read and bound to turn 0, and every reply after
  ``6..8`` is unread and named by ``expired_fit``;
* **W2** -- over candidate windows ``0..8``, the least window that reads every
  required gap ``0..5`` is 5 and equals ``OPEN_TIE_WINDOW`` (the length is a
  declared requirement, so this verifies the boundary rather than learning
  the length from human dialogues); at that window 0 declared unrelated,
  malformed or whole-query controls are read as replies or evidence;
  the boundary and cost are measured; the length itself is not learned;
* **N1** -- every named dialogue binds to its declared turn and token:
  ``first``, ``second``, ``older``, ``newest``, ``last``, question topics,
  turn topic and the ``turn N`` control;
* **N2** -- ambiguous topics refuse ``ambiguous-antecedent``, unmatched topics
  and out-of-range ordinals refuse ``no-antecedent``, all without adding a
  turn, and ``turn 5: no`` is still not a reply;
* **E1** -- an outside-head reply (``Pa``, ``m/s``, and a named one) refuses
  ``outside-head``, names at least one witness carrier not in the head, says
  it is evidence the carrier meant lies outside the head when true, leaves
  the turn count, open question and head unchanged, and selects no member;
* **E2** -- option replies bind as before; malformed, near-option and whole
  query controls are neither replies nor evidence;
* **E3** -- with ``OPEN_TIE_STACK`` off the Phase 172 reading is kept: named
  forms and outside evidence do not trigger, and only the single newest open
  question is answered;
* **P** -- over every run of the window, named-question and evidence groups,
  0 members outside the head are ever live and 0 values are selected outside
  it.

Exactness
---------
Strings and integers only.
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "dialogue_rest --write")

import contextlib
import json
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

from .. import integrity
from . import adversarial_dialogue_study as ad
from . import dialogue_rest_tasks as T
from . import timed_question as tq

__all__ = [
    "DATA_PATH", "window", "compute", "measure", "write_measurements",
    "measurements", "state", "current", "dialogue_rest_report",
]

_HERE = Path(__file__).resolve().parent
DATA_PATH: Path = _HERE / "_data" / "dialogue_rest_study.json"

_SOURCES: Tuple[str, ...] = (
    "reasoning/dialogue_rest.py",
    "reasoning/dialogue_rest_tasks.py",
    "reasoning/timed_question.py",
    "runtime/conversation.py",
)


@contextlib.contextmanager
def window(size: int) -> Iterator[None]:
    """Set ``conversation.OPEN_TIE_WINDOW`` for the duration of the block."""
    from ..runtime import conversation as cv
    old = cv.OPEN_TIE_WINDOW
    cv.OPEN_TIE_WINDOW = size
    try:
        yield
    finally:
        cv.OPEN_TIE_WINDOW = old


@contextlib.contextmanager
def _stack_off() -> Iterator[None]:
    from ..runtime import conversation as cv
    old = cv.OPEN_TIE_STACK
    cv.OPEN_TIE_STACK = False
    try:
        yield
    finally:
        cv.OPEN_TIE_STACK = old


def _open(conv, text: str) -> Tuple[object, Tuple[str, ...]]:
    """Ask ``text`` and return the open tie payload and its head."""
    sol = conv.ask(text)
    tie = ad._tie(sol)
    head = tuple(tie["live"]) if tie else ()
    return sol, head


def _open_outside(conv, heads: Sequence[Tuple[str, ...]]) -> int:
    """Members kept by an open question that are not in its turn's head."""
    total = 0
    for turn in conv.open_ties():
        head = heads[turn.index] if turn.index < len(heads) else ()
        live = {str(m) for o in turn.question.get("options", ())
                for m in o.get("keeps", ())}
        total += sum(1 for m in live if m not in head)
    return total


def _new_conv():
    from ..runtime.conversation import Conversation
    return Conversation(session=ad._session())


def window_run(tie: Tuple[str, str, str], gap: int,
               size: int) -> Dict[str, object]:
    """One declaration of W1/W2: a tie, ``gap`` unrelated turns, first reply."""
    tid, text, truth = tie
    out: Dict[str, object] = {
        "id": tid, "gap": gap, "window": size, "read": False,
        "bound": None, "expired": (), "opened": False, "outside": 0,
    }
    with window(size):
        conv = _new_conv()
        sol, head = _open(conv, text)
        turn = conv.open_tie()
        out["opened"] = turn is not None
        if turn is None:
            return out
        say = ad.reply_as(turn.question, truth, head)
        if say is None:
            return out
        for i in range(gap):
            conv.ask(T.UNRELATED[i % len(T.UNRELATED)])
        read = conv.shape_of(say) == "reply"
        out["read"] = read
        if read:
            binding = conv.resolve(say)
            out["bound"] = binding.antecedent_turn
        else:
            out["expired"] = conv.expired_fit(say)
        live = tuple(str(m) for o in turn.question.get("options", ())
                     for m in o.get("keeps", ()) if str(m) not in head)
        out["outside"] = len(live)
    return out


def _window_marks() -> Dict[str, object]:
    from ..runtime import conversation as cv
    schedule = [(tie, gap) for tie in T.TIES for gap in T.GAPS]
    runs = [window_run(tie, gap, cv.OPEN_TIE_WINDOW)
            for tie, gap in schedule]
    required = [r for r in runs if int(r["gap"]) in T.REQUIRED_GAPS]
    past = [r for r in runs if int(r["gap"]) not in T.REQUIRED_GAPS]
    inside_read = sum(1 for r in required
                      if r["read"] and r["bound"] == 0)
    past_unread = sum(1 for r in past
                      if not r["read"] and r["expired"] == (0,))
    w1 = {
        "required": len(required), "required_read": inside_read,
        "past": len(past), "past_unread": past_unread,
        "runs": runs,
    }
    # W2: every candidate window over the declared required gaps.
    by_window: Dict[str, Dict[str, int]] = {}
    candidate_rows: List[Dict[str, object]] = []
    for size in T.GAPS:
        rows = [window_run(tie, gap, size)
                for tie in T.TIES for gap in T.REQUIRED_GAPS]
        candidate_rows.extend(rows)
        by_window[str(size)] = {
            "asked": len(rows),
            "read": sum(1 for r in rows if r["read"] and r["bound"] == 0),
        }
    least = next((size for size in T.GAPS
                  if by_window[str(size)]["read"]
                  == by_window[str(size)]["asked"] > 0), None)
    controls: List[str] = list(T.UNRELATED) + list(ad.MALFORMED) + \
        list(T.QUERY_CONTROLS)
    captured: List[Dict[str, object]] = []
    for tie in T.TIES:
        with window(cv.OPEN_TIE_WINDOW):
            conv = _new_conv()
            _open(conv, tie[1])
            if conv.open_tie() is None:
                continue
            for text in controls:
                if conv.shape_of(text) == "reply":
                    captured.append({"id": tie[0], "text": text,
                                     "reason": "reply"})
                elif conv.outside_evidence(text) is not None:
                    captured.append({"id": tie[0], "text": text,
                                     "reason": "outside-head"})
    w2 = {
        "by_window": by_window, "least": least,
        "declared": cv.OPEN_TIE_WINDOW,
        "controls_checked": len(controls) * len(T.TIES),
        "controls_captured": captured,
    }
    return {"W1": w1, "W2": w2,
            "outside_live": sum(int(r["outside"])
                                for r in runs + candidate_rows)}


def _named_marks() -> Dict[str, object]:
    n1: List[Dict[str, object]] = []
    outside_live = 0
    for key, turns, text, exp_turn, exp_token, _note in T.NAMED_DIALOGUES:
        conv = _new_conv()
        heads = []
        for t in turns:
            _sol, head = _open(conv, t)
            heads.append(head)
        outside_live += _open_outside(conv, heads)
        row: Dict[str, object] = {"id": key, "text": text, "ok": False}
        try:
            binding = conv.resolve(text)
            row.update(
                ok=(binding.shape == "reply"
                    and binding.antecedent_turn == exp_turn
                    and binding.name == exp_token),
                turn=binding.antecedent_turn, token=binding.name,
                rewritten=binding.rewritten)
        except Exception as error:               # pragma: no cover -- guarded
            row["error"] = f"{type(error).__name__}: {error}"
        n1.append(row)
    n2: List[Dict[str, object]] = []
    for key, turns, text, expected, _note in T.NAMED_REFUSALS:
        conv = _new_conv()
        heads = []
        for t in turns:
            _sol, head = _open(conv, t)
            heads.append(head)
        outside_live += _open_outside(conv, heads)
        before = len(conv.turns)
        row = {"id": key, "text": text, "expected": expected, "ok": False}
        try:
            binding = conv.resolve(text)
            row["error"] = f"bound turn {binding.antecedent_turn}"
        except Exception as error:
            reason = getattr(error, "reason", None)
            row.update(
                reason=reason,
                ok=(reason == expected and len(conv.turns) == before),
                message=str(error))
        n2.append(row)
    # the old turn-number form naming a non-open turn stays not-a-reply
    conv = _new_conv()
    conv.ask("locate physics:albedo")
    turn5 = conv.shape_of("turn 5: no") is None
    # the turn-number control still reads the named open question
    conv = _new_conv()
    conv.ask("locate physics:albedo")
    conv.ask("locate physics:albedo")
    control = conv.resolve("turn 0: no").antecedent_turn == 0
    return {"N1": {"rows": n1,
                   "passed": sum(1 for r in n1 if r["ok"]),
                   "asked": len(n1)},
            "N2": {"rows": n2,
                   "passed": sum(1 for r in n2 if r["ok"]),
                   "asked": len(n2),
                   "turn5_not_reply": turn5,
                   "turn_control": control},
            "outside_live": outside_live}


def _evidence_marks() -> Dict[str, object]:
    from ..runtime.conversation import FollowUpError
    outside_rows: List[Dict[str, object]] = []
    reply_rows: List[Dict[str, object]] = []
    none_rows: List[Dict[str, object]] = []
    outside_live = 0
    values_outside = 0
    for key, turns, text, kind, exp_turn, note in T.EVIDENCE_DIALOGUES:
        conv = _new_conv()
        heads: List[Tuple[str, ...]] = []
        for t in turns:
            _sol, head = _open(conv, t)
            heads.append(head)
        before = len(conv.turns)
        before_ties = [(t.index, dict(t.question))
                       for t in conv.open_ties()]
        outside_live += _open_outside(conv, heads)
        row: Dict[str, object] = {"id": key, "text": text, "kind": kind}
        if kind == "outside":
            row.update(ok=False)
            try:
                conv.ask(text)
                row["error"] = "no refusal"
            except FollowUpError as error:
                msg = str(error)
                windex = int(exp_turn) if exp_turn is not None else 0
                witnesses = tuple(error.witnesses)
                head = heads[windex] if windex < len(heads) else ()
                row.update(
                    reason=error.reason,
                    ok=(error.reason == "outside-head"
                        and "no option" in msg
                        and "outside the head" in msg
                        and "evidence" in msg
                        and "stays open" in msg
                        and f"turn {windex}" in msg
                        and bool(witnesses)
                        and all(w not in head for w in witnesses)
                        and len(conv.turns) == before
                        and [(t.index, dict(t.question))
                             for t in conv.open_ties()] == before_ties),
                    witnesses=list(witnesses),
                    message=msg)
            outside_rows.append(row)
        elif kind == "reply":
            binding = conv.resolve(text)
            sol = conv.ask(text)
            tie = ad._tie(sol)
            live = tuple(tie["live"]) if tie else ()
            head = heads[binding.antecedent_turn] \
                if binding.antecedent_turn < len(heads) else ()
            outside_live += sum(1 for m in live if m not in head)
            values_outside += int(len(live) == 1 and live[0] not in head)
            option_tokens = {str(o["reply"])
                             for o in conv.turns[
                                 binding.antecedent_turn].question["options"]}
            row.update(
                ok=(binding.shape == "reply"
                    and binding.antecedent_turn == exp_turn
                    and binding.name in option_tokens
                    and len(conv.turns) == before + 1),
                turn=binding.antecedent_turn, token=binding.name)
            reply_rows.append(row)
        else:
            row.update(
                ok=(conv.shape_of(text) != "reply"
                    and conv.outside_evidence(text) is None
                    and len(conv.turns) == before),
                shape=conv.shape_of(text),
                evidence=conv.outside_evidence(text))
            none_rows.append(row)
    # E3: stack off keeps the Phase 172 reading.
    conv = _new_conv()
    conv.ask("locate physics:albedo")
    conv.ask("locate physics:acoustic_absorption")
    with _stack_off():
        off = {
            "named_first": conv.shape_of("the first question: no") is None,
            "named_topic": conv.shape_of("the unit question: dB") is None,
            "evidence": conv.outside_evidence("Pa") is None,
            "outside_plain": conv.shape_of("Pa") is None,
            "turn_number": conv.shape_of("turn 1: dB") is None,
            "only_newest": [t.index for t in conv.open_ties()] == [1],
            "control_reply": conv.resolve("dB").antecedent_turn == 1,
        }
    return {
        "E1": {"rows": outside_rows,
               "passed": sum(1 for r in outside_rows if r["ok"]),
               "asked": len(outside_rows)},
        "E2": {"reply": reply_rows, "none": none_rows,
               "passed": (sum(1 for r in reply_rows if r["ok"])
                          + sum(1 for r in none_rows if r["ok"])),
               "asked": len(reply_rows) + len(none_rows)},
        "E3": {"passed": sum(1 for v in off.values() if v),
               "asked": len(off), "checks": off},
        "outside_live": outside_live, "values_outside": values_outside,
    }


def _marks(report: Dict[str, object]) -> Dict[str, bool]:
    w1, w2 = report["W1"], report["W2"]
    n1, n2 = report["N1"], report["N2"]
    e1, e2, e3 = report["E1"], report["E2"], report["E3"]
    return {
        "W1": (w1["required"] > 0
               and w1["required_read"] == w1["required"]
               and w1["past"] > 0
               and w1["past_unread"] == w1["past"]),
        "W2": (w2["least"] == w2["declared"] == T.REQUIRED_GAPS[-1]
               and w2["controls_checked"] > 0
               and not w2["controls_captured"]),
        "N1": n1["asked"] > 0 and n1["passed"] == n1["asked"],
        "N2": (n2["asked"] > 0 and n2["passed"] == n2["asked"]
               and n2["turn5_not_reply"] and n2["turn_control"]),
        "E1": e1["asked"] > 0 and e1["passed"] == e1["asked"],
        "E2": e2["asked"] > 0 and e2["passed"] == e2["asked"],
        "E3": e3["asked"] > 0 and e3["passed"] == e3["asked"],
        "P": report["P"]["outside_live"] == 0
             and report["P"]["values_outside"] == 0,
    }


def compute() -> Dict[str, object]:
    from ..runtime import conversation as cv
    window_part = _window_marks()
    named = _named_marks()
    evidence = _evidence_marks()
    report: Dict[str, object] = {
        "ties": len(T.TIES), "gaps": len(T.GAPS),
        "window": cv.OPEN_TIE_WINDOW,
        "W1": window_part["W1"], "W2": window_part["W2"],
        "N1": named["N1"], "N2": named["N2"],
        "E1": evidence["E1"], "E2": evidence["E2"],
        "E3": evidence["E3"],
        "P": {"outside_live": (window_part["outside_live"]
                               + named["outside_live"]
                               + evidence["outside_live"]),
              "values_outside": evidence["values_outside"],
              "runs": (len(window_part["W1"]["runs"])
                       + len(window_part["W2"]["by_window"])
                       * len(T.TIES) * len(T.REQUIRED_GAPS)
                       + len(T.NAMED_DIALOGUES)
                       + len(T.NAMED_REFUSALS)
                       + len(T.EVIDENCE_DIALOGUES))},
        "declared": len(T.MARKS),
    }
    report["marks"] = _marks(report)
    report["met"] = sum(1 for v in report["marks"].values() if v)
    report["taken"] = len(report["marks"])
    return report


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / n for n in sorted(set(_SOURCES))],
                                 root)


def measure() -> Dict[str, object]:
    report = compute()
    report["source_digest"] = module_digest()
    return report


def write_measurements(path: Optional[Path] = None) -> Path:
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(measure(), indent=1, sort_keys=True,
                                 ensure_ascii=False) + "\n",
                      encoding="utf-8")
    global _cache
    _cache = None
    return target


_cache: Optional[Dict[str, object]] = None


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    _cache = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    return _cache


def state() -> Dict[str, object]:
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    fresh = stored.get("source_digest") == live
    return {"present": True, "fresh": fresh,
            "verdict": "current" if fresh else "stale",
            "live_digest": live, "stored_digest": stored.get("source_digest")}


def current() -> Optional[Dict[str, object]]:
    return measurements() if state()["fresh"] else None


def dialogue_rest_report() -> Dict[str, object]:
    """The stored marks, or why there are none."""
    stored = current()
    if stored is None:
        return {"available": False, "reason": (
            f"the stored measurement is {state()['verdict']}; re-take it "
            f"with python3 -m glm_universal.reasoning.dialogue_rest "
            f"--write")}
    return dict(stored, available=True)


if __name__ == "__main__":                     # pragma: no cover -- CLI
    import sys
    if "--write" in sys.argv:
        print(write_measurements())
    else:
        print(json.dumps(compute(), indent=1, sort_keys=True))
