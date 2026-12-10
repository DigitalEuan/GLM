"""``glm_universal.reasoning.dialogue_state`` -- typed multi-turn state, and
set-valued references, over the discourse layer.

Round 2 of the roadmap (P4, ``studies/DIALOGUE_STATE_STUDY.md``).  The
discourse layer (:mod:`glm_universal.runtime.discourse`) already carries a tie
as a column, binds *the one before that*, the plurals and *why?*, and licenses
a follow-up on every surface.  What it does not hold is a **state**: it keeps
turns, and a follow-up is decided by the newest turn that decides, with no
record of what a turn meant -- its intent, the row set it named, the scale its
answer was given in, the ambiguity it left open, or the refusal it ended in.

This module keeps that state, one :class:`TurnState` per turn, and puts three
things the roadmap's P4 names on the answering path:

**Clarification, not a bare refusal (Q).**  When several rows answer a
reference equally well, the layer asks which is meant and names them.  The
question is an **ask**, not an answer and not a refusal: it computes nothing
and it holds the refusal contract -- nothing is answered until the user says
which row.

**Two scales are never added (C).**  A question of two earlier answers on
different scales is refused ``scale-conflict``, and the refusal names both
scales.  On one scale the sum is computed exactly -- :class:`Fraction` only --
and rendered by the package's one decimal writer.

**A refusal is carried forward (R).**  A follow-up after a refusal carries
that refusal's reason and computes nothing.  Without this, a refused reference
is invisible to the next turn, which walks past it to an older turn and
answers a question the user did not ask.

What it does not claim
----------------------
No answer is computed here that an earlier turn did not already give: every
bound follow-up is answered by the same asker as before, and a column is that
asker's answers row by row.  The one thing this module adds is an exact sum of
two turns' answers, under one scale, with the scales as witnesses.  Nothing
here parses English beyond the declared phrasings of the two layers.

The machine-checked half is the discourse layer's
``RequestProject/GLM/DiscourseState.lean``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field as _field
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from ..runtime.conversation import FollowUpError, Turn
from ..runtime.discourse import ColumnBinding, Discourse
from . import dialogue_tasks as T
from .derivation_planner import render

__all__ = [
    "SCALE_OF", "COMBINE", "BINDING", "TurnState", "Dialogue",
    "outcome_of", "run_all", "dialogue_report", "render_dialogue",
]

#: The scale of an answer, read from the unit word it states.  A scale is a
#: token here, never a number: the words are the ones the conversion surface
#: prints.
SCALE_OF: Dict[str, str] = {
    "metre": "m", "metres": "m", "millimetre": "mm", "millimetres": "mm",
    "centimetre": "cm", "centimetres": "cm", "kilometre": "km",
    "kilometres": "km", "gram": "g", "grams": "g", "kilogram": "kg",
    "kilograms": "kg", "milligram": "mg", "milligrams": "mg",
}

#: The phrasings that ask for the total of the two answers before it.
COMBINE: Tuple[str, ...] = (
    "add the two answers", "add both answers", "the sum of the two answers",
    "the sum of both answers")

#: The shapes whose referent is a row or a set: a refusal carries into these.
BINDING: Tuple[str, ...] = ("pronoun", "prior", "plural")

_VALUE = re.compile(r"=\s*(-?\d+(?:\.\d+)?)\s+([A-Za-z]+)")
_FIELD = re.compile(r"\b([a-z][a-z0-9_]+)\s+of\b")


@dataclass(frozen=True)
class TurnState:
    """What one turn meant, as the roadmap's P4 names it.

    ``outcome`` is ``answer``, ``ask`` or ``refuse``.  ``rows`` is the set of
    rows the turn named on its answer side; ``candidates`` the rows a question
    was weighed over; ``value`` and ``scale`` the exact number and the unit a
    conversion answered in.
    """

    index: int
    text: str
    shape: Optional[str]
    intent: str
    outcome: str
    rows: Tuple[str, ...] = ()
    candidates: Tuple[str, ...] = ()
    fields: Tuple[str, ...] = ()
    scale: Optional[str] = None
    scale_word: Optional[str] = None
    value: Optional[Fraction] = None
    value_text: Optional[str] = None
    reason: Optional[str] = None
    carried: Optional[str] = None


def _value_of(answer: Optional[str]):
    """The exact number and scale an answer states, or ``None``."""
    found = _VALUE.search(answer or "")
    if found is None:
        return None
    word = found.group(2).lower()
    if word not in SCALE_OF:
        return None
    return Fraction(found.group(1)), SCALE_OF[word], word


class Dialogue(Discourse):
    """The discourse layer with typed state: asks, scale-safe sums, carried
    refusals.

    ``surfaces=True`` (the default) licenses through the router, as the
    discourse round did; ``states`` is one :class:`TurnState` per turn.
    """

    def __init__(self, session=None, surfaces: bool = True):
        super().__init__(session, surfaces=surfaces)
        self.states: List[TurnState] = []

    # -- one turn ------------------------------------------------------------

    def ask(self, text: str):
        lowered = text.strip().lower()
        if any(phrase in lowered for phrase in COMBINE):
            return self._combine(text)
        shape = self.shape_of(text)
        if shape in BINDING and self.states and self.states[-1].outcome == "refuse":
            self._carry(text, shape)
        try:
            solution = super().ask(text)
        except FollowUpError as error:
            if error.reason == "ambiguous-antecedent" and error.considered:
                return self._ask_back(text, shape, error)
            self._note(text, shape, "refuse", candidates=error.considered,
                       reason=error.reason)
            raise
        self._note_solution(text, shape, solution)
        return solution

    def _note(self, text, shape, outcome, *, intent=None, rows=(),
              candidates=(), fields=(), reason=None, carried=None,
              scale=None, scale_word=None, value=None,
              value_text=None) -> TurnState:
        state = TurnState(index=len(self._turns) - 1, text=text, shape=shape,
                          intent=intent or outcome, outcome=outcome, rows=rows,
                          candidates=candidates, fields=fields, scale=scale,
                          scale_word=scale_word, value=value,
                          value_text=value_text, reason=reason,
                          carried=carried)
        self.states.append(state)
        return state

    def _note_solution(self, text: str, shape: Optional[str], solution) -> None:
        turn = self._turns[-1]
        bound = turn.binding.name if turn.binding is not None else None
        rows = (bound,) if bound else tuple(m.name for m in turn.side("answer"))
        found = _value_of(solution.answer) if solution.ok else None
        scale, word, value, shown = None, None, None, None
        if found is not None:
            value, scale, word = found
            shown = _VALUE.search(solution.answer).group(1)
        self._note(text, shape, "answer", intent=solution.kind, rows=rows,
                   fields=tuple(dict.fromkeys(_FIELD.findall(text.lower()))),
                   scale=scale, scale_word=word, value=value,
                   value_text=shown)

    # -- R: a refusal is carried ---------------------------------------------

    def _carry(self, text: str, shape: str) -> None:
        last = self.states[-1]
        error = FollowUpError(
            "refusal-carried",
            f"{text!r}: turn {last.index} ({last.text!r}) was refused "
            f"{last.reason}, and that refusal stands -- this follow-up refers "
            f"to it, so nothing older is read and nothing is computed",
            considered=last.candidates)
        error.carried = last.reason              # what this refusal carries
        self._record_refusal(text, error)
        self._note(text, shape, "refuse", candidates=last.candidates,
                   reason="refusal-carried", carried=last.reason)
        raise error

    # -- Q: ask which one is meant -------------------------------------------

    def _ask_back(self, text: str, shape: Optional[str], error: FollowUpError):
        """Turn an ambiguity into a question, and record it as an ask."""
        from ..runtime.parser import Query
        from ..runtime.solution import Solution
        candidates = tuple(error.considered)
        question = (f"which do you mean -- {', '.join(candidates)}? "
                    f"{len(candidates)} rows answer {text!r} equally well, so "
                    f"nothing is answered until you name one")
        self._turns[-1] = Turn(index=len(self._turns) - 1, text=text,
                               asked=text, kind="clarify", ok=True,
                               answer=question, mentions=())
        self._note(text, shape, "ask", candidates=candidates)
        query = Query(raw=text, normalised=text.strip(), kind="unknown",
                      rule="dialogue:clarify",
                      trace=(f"dialogue: {len(candidates)} candidates",))
        return Solution(query=query, kind="clarify", answer=question,
                        steps=(), ok=True,
                        payload={"candidates": list(candidates),
                                 "question": question})

    # -- C: two scales are never added ---------------------------------------

    def _combine(self, text: str):
        from ..runtime.parser import Query
        from ..runtime.solution import Solution, Step
        numerals = [s for s in self.states
                    if s.outcome == "answer" and s.value is not None]
        if len(numerals) < 2:
            raise FollowUpError(
                "no-scale",
                f"{text!r}: {len(numerals)} earlier answer(s) state a unit and "
                f"a number, and a total needs two")
        older, newer = numerals[-2], numerals[-1]
        if older.scale != newer.scale:
            raise FollowUpError(
                "scale-conflict",
                f"{text!r}: turn {older.index} answered in {older.scale} and "
                f"turn {newer.index} answered in {newer.scale}; two scales are "
                f"not added without a conversion, and none is licensed",
                considered=(older.scale, newer.scale))
        total = older.value + newer.value
        unit = newer.scale_word
        answer = (f"{older.value_text} {older.scale_word} + "
                  f"{newer.value_text} {newer.scale_word} = "
                  f"{render(total)} {unit} -- both turns are on one scale "
                  f"({newer.scale}), and the total is exact")
        query = Query(raw=text, normalised=text.strip(), kind="unknown",
                      rule="dialogue:combine",
                      trace=(f"dialogue: turns {older.index} and {newer.index}",
                             f"dialogue: scale {newer.scale}"))
        steps = (Step(f"turn {older.index}", older.text, older.value_text),
                 Step(f"turn {newer.index}", newer.text, newer.value_text),
                 Step("sum", f"{older.value_text} + {newer.value_text}",
                      render(total)))
        self._record(text, text, Solution(query=query, kind="combine",
                                          answer=answer, steps=steps, ok=True,
                                          payload={"total": f"{render(total)} {unit}",
                                                   "scale": newer.scale,
                                                   "turns": (older.index,
                                                             newer.index)}), None)
        self._note(text, "combine", "answer", scale=newer.scale,
                   scale_word=unit, value=total, value_text=render(total))
        return self._solutions[len(self._turns) - 1]


# -- what a dialogue comes to -------------------------------------------------


def outcome_of(layer, turns: Sequence[str]) -> Dict[str, object]:
    """What the last turn of ``turns`` comes to, in the declared vocabulary.

    A refusal in the middle of a dialogue is recorded and the dialogue goes
    on: only the **last** turn's outcome is reported, so a follow-up after a
    refusal is measured rather than skipped.
    """
    solution, error = None, None
    for text in turns:
        try:
            solution, error = layer.ask(text), None
        except FollowUpError as caught:
            solution, error = None, caught
    if error is not None:
        carried = getattr(error, "carried", None)
        return {"outcome": ("carry", carried) if carried else
                ("refuse", error.reason),
                "detail": str(error), "reason": error.reason}
    if solution.kind == "clarify":
        return {"outcome": ("ask", tuple(solution.payload["candidates"])),
                "detail": solution.answer}
    if solution.kind == "combine":
        return {"outcome": ("sum", solution.payload["total"]),
                "detail": solution.answer}
    if solution.kind == "column":
        return {"outcome": ("column", tuple(solution.payload["members"])),
                "detail": solution.answer}
    turn = layer.turns[-1]
    if not solution.ok:
        return {"outcome": ("refuse", "unlicensed"), "detail": solution.answer}
    name = turn.binding.name if turn.binding is not None else "whole"
    return {"outcome": ("answer", name), "detail": solution.answer}


def _matches(expect, got: Dict[str, object], detail: str) -> bool:
    """Does ``got`` come to ``expect``, witnesses included?"""
    kind, want, words = expect
    outcome = got["outcome"]
    if kind == "carry":
        return (outcome[0] == "carry" and outcome[1] == want
                and want in str(detail))
    if kind == "refuse":
        if outcome[0] != "refuse" or outcome[1] != want:
            return False
        return all(word in str(detail) for word in words)
    if kind == "ask":
        return outcome[0] == "ask" and tuple(outcome[1]) == tuple(want)
    if kind == "column":
        return outcome[0] == "column" and tuple(outcome[1]) == tuple(want)
    return outcome[0] == kind and outcome[1] == want


def _names(case: Dict[str, object]) -> bool:
    """Does an ask or a refusal name what it is about?  An answer needs nothing."""
    kind, want, words = case["expect"]
    detail = str(case["detail"])
    if kind == "refuse":
        return all(word in detail for word in words)
    if kind == "carry":
        return want in detail
    if kind == "ask":
        return all(name in detail for name in want)
    return True


def _session():
    from ..runtime.session import GeometricSession
    return GeometricSession()


def run_all() -> Dict[str, List[Dict[str, object]]]:
    """Every declared case, under this layer and under the layer before it."""
    session = _session()
    out: Dict[str, List[Dict[str, object]]] = {}
    for group, cases in T.ALL_CASES:
        rows = []
        for key, turns, expect, note in cases:
            got = outcome_of(Dialogue(session), turns)
            before = outcome_of(Discourse(session), turns)
            rows.append({
                "key": key, "group": group, "turns": turns, "expect": expect,
                "got": got["outcome"], "detail": str(got["detail"]),
                "ok": _matches(expect, got, str(got["detail"])),
                "before": before["outcome"],
                "before_detail": str(before["detail"]),
                "before_ok": _matches(expect, before, str(before["detail"])),
                "note": note})
        out[group] = rows
    return out


MARKS = (
    ("A1", "distractor", "6 of 6 distractor dialogues bind the row that answers, not the newest mention"),
    ("A2", "tie", "6 of 6 tie dialogues answer with the declared column"),
    ("A3", "scale", "6 of 6 scale dialogues: 3 conflicts refused with both scales named, 3 sums exact"),
    ("A4", "clarify", "6 of 6 ambiguous references return an ask naming the declared candidates"),
    ("A5", "carry", "6 of 6 follow-ups after a refusal carry the declared reason"),
)


def dialogue_report() -> Dict[str, object]:
    """The five group marks, the confident-wrong count, and the control."""
    rows = run_all()
    marks = []
    for key, group, claim in MARKS:
        cases = rows[group]
        bad = [c["key"] for c in cases if not c["ok"]]
        marks.append({"mark": key, "group": group, "claim": claim,
                      "held": len(cases) - len(bad), "of": len(cases),
                      "misses": bad})
    every = [c for group in T.GROUPS for c in rows[group]]
    wrong = [c["key"] for c in every
             if not c["ok"] and c["expect"][0] in ("answer", "column")]
    silent = [c["key"] for c in every if not _names(c)]
    new_cases = [c for group in T.NEW_GROUPS for c in rows[group]]
    old_cases = [c for group in T.OLD_GROUPS for c in rows[group]]
    control = {
        "new_as_declared": len([c for c in new_cases if c["before_ok"]]),
        "new_cases": len(new_cases),
        "old_moved": [c["key"] for c in old_cases if not c["ok"]],
        "old_cases": len(old_cases),
        "held": (len([c for c in new_cases if c["before_ok"]]) == 0
                 and not [c for c in old_cases if not c["ok"]]),
    }
    held = [m for m in marks if m["held"] != m["of"]]
    return {
        "marks": marks, "held": len(marks) - len(held), "of": len(marks),
        "cases": len(every),
        "wrong": wrong,
        "silent": silent,
        "control": control,
        "rows": rows,
        "holds": (not held and not wrong and not silent and control["held"]),
    }


def render_dialogue(key: str) -> str:
    """One declared dialogue, turn by turn, as text."""
    session = _session()
    case = next((c for c in T.all_cases() if c[0] == key), None)
    if case is None:
        return f"no dialogue named {key!r}"
    _key, turns, expect, note = case
    layer = Dialogue(session)
    lines = [f"dialogue {key} ({note})"]
    for text in turns:
        try:
            solution = layer.ask(text)
            lines.append(f"  {text!r} -> {solution.kind}: {solution.answer}")
        except FollowUpError as error:
            lines.append(f"  {text!r} -> refused {error.reason}: {error}")
    got = outcome_of(Dialogue(session), turns)
    lines.append(f"declared {expect[0]} {expect[1]!r}; got {got['outcome']!r}")
    return "\n".join(lines)


def main() -> None:                             # pragma: no cover
    report = dialogue_report()
    for mark in report["marks"]:
        state = "holds" if mark["held"] == mark["of"] else "FAILS"
        print(f"{mark['mark']}  {state}  {mark['claim']}")
        if mark["misses"]:
            print(f"    {mark['misses']}")
    print(f"cases {report['cases']}, wrong {report['wrong']}, "
          f"silent {report['silent']}")
    print(f"control {report['control']}")
    print(f"{report['held']} of {report['of']} marks hold")


if __name__ == "__main__":                       # pragma: no cover
    main()
