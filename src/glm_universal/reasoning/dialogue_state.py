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

from ..runtime.conversation import FollowUpError, Mention, Turn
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

#: The set-capable operations added by the tie-forward round.
_END_WORDS = {
    "largest": "largest", "highest": "largest", "maximum": "largest",
    "greatest": "largest", "most": "largest", "biggest": "largest",
    "smallest": "smallest", "lowest": "smallest", "minimum": "smallest",
    "least": "smallest"}
_EXTREMUM_PATTERN = "|".join(
    re.escape(word) for word in sorted(_END_WORDS, key=len, reverse=True))
_SET_MANY = re.compile(
    r"^(?:describe|show)\s+(?:them\s+all|all\s+of\s+them|each\s+of\s+them|"
    r"every\s+one\s+of\s+them)$", re.I)
_SET_FIELD = re.compile(
    r"^field\s+([A-Za-z][A-Za-z0-9_]*)\s+(?:of|for)\s+"
    r"(?:each\s+of\s+them|all\s+of\s+them|them\s+all|"
    r"each\s+one\s+of\s+them|every\s+one\s+of\s+them)$", re.I)
_SET_EXTREMUM = re.compile(
    rf"^which(?:\s+one)?\s+of\s+them\s+(?:has|have)\s+the\s+"
    rf"({_EXTREMUM_PATTERN})\s+([A-Za-z][A-Za-z0-9_]*)$", re.I)
_SET_EXTREMUM_SHORT = re.compile(
    rf"^({_EXTREMUM_PATTERN})\s+([A-Za-z][A-Za-z0-9_]*)\s+"
    rf"(?:of|over|among)\s+(?:them|all\s+of\s+them|"
    rf"each\s+of\s+them|them\s+all)$", re.I)
_NEW_KINDS = ("describe-many", "field-of-each", "extremum-over-present")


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

    def __init__(self, session=None, surfaces: bool = True,
                 set_ops: bool = True):
        super().__init__(session, surfaces=surfaces)
        self.states: List[TurnState] = []
        self.set_ops = set_ops

    # -- one turn ------------------------------------------------------------

    def ask(self, text: str):
        lowered = text.strip().lower()
        if any(phrase in lowered for phrase in COMBINE):
            return self._combine(text)
        shape = self.shape_of(text)
        if shape in BINDING and self.states and self.states[-1].outcome == "refuse":
            self._carry(text, shape)
        op = self._set_op_kind(text)
        if op is not None:
            try:
                return self._set_op_ask(text, shape, op)
            except FollowUpError as error:
                self._note(text, shape, "refuse", candidates=error.considered,
                           reason=error.reason)
                raise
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

    # -- set-capable operations after a tie (the tie-forward round) ----------

    def _record(self, text, asked, solution, binding):
        turn = super()._record(text, asked, solution, binding)
        if solution.ok and solution.kind in _NEW_KINDS:
            rows = tuple(solution.payload.get("answer_rows", ()))
            if len(rows) >= 2:
                self._groups[turn.index] = rows
        return turn

    def _mentions_of(self, index: int, solution) -> Tuple[Mention, ...]:
        if solution.ok and solution.kind in _NEW_KINDS:
            out: List[Mention] = []
            for name in solution.payload.get("answer_rows", ()):
                hit = self._lookup(name)
                if hit is not None:
                    domain, resolved = hit
                    out.append(Mention(name=resolved, domain=domain,
                                       turn=index, side="answer"))
            if out:
                return tuple(out)
        return super()._mentions_of(index, solution)

    def _set_op_kind(self, text: str):
        """The tie-forward operation a set-capable phrasing asks, or ``None``."""
        if not self.set_ops:
            return None
        s = re.sub(r"\s+", " ", text.strip()).rstrip("?.!").strip().lower()
        if _SET_MANY.match(s):
            return ("describe-many", None)
        found = _SET_FIELD.match(s)
        if found:
            return ("field-of-each", found.group(1))
        found = _SET_EXTREMUM.match(s) or _SET_EXTREMUM_SHORT.match(s)
        if found:
            end = _END_WORDS.get(found.group(1), "largest")
            return ("extremum-over-present", (end, found.group(2)))
        return None

    def _set_members(self, text: str) -> Tuple[Tuple[str, ...], int]:
        """The newest set-valued referent, or a named refusal."""
        if not self._turns:
            raise FollowUpError(
                "no-antecedent",
                f"{text!r}: no earlier turn names a set for 'them' to stand for")
        for turn in reversed(self._turns):
            if turn.index in self._groups:
                members = tuple(self._groups[turn.index])
                if len(members) >= 2:
                    return members, turn.index
            for side in ("answer", "subject"):
                names = tuple(dict.fromkeys(m.name for m in turn.side(side)))
                if not names:
                    continue
                if len(names) >= 2:
                    return names, turn.index
                raise FollowUpError(
                    "number-mismatch",
                    f"{text!r}: 'them' is plural and turn {turn.index} offers "
                    f"one row ({names[0]})",
                    considered=tuple(m.name for m in turn.mentions))
        raise FollowUpError(
            "no-antecedent",
            f"{text!r}: no earlier turn names a set for 'them' to stand for")

    def _set_op_ask(self, text: str, shape: Optional[str], op):
        from ..runtime.parser import Query
        from ..runtime.solution import Solution, Step
        kind, data = op
        try:
            members, source = self._set_members(text)
            if kind == "describe-many":
                solution = self._describe_many(text, members, source)
            elif kind == "field-of-each":
                solution = self._field_of_each(text, data, members, source)
            else:
                end, field = data
                solution = self._extremum_over_present(
                    text, end, field, members, source)
        except FollowUpError as error:
            self._record_refusal(text, error)
            raise
        self._record(text, text, solution, None)
        self._note_solution(text, shape, solution)
        return solution

    def _describe_many(self, text: str, members: Tuple[str, ...],
                       source: int):
        from ..runtime.parser import Query
        from ..runtime.solution import Solution, Step
        cells = []
        for row in members:
            asked = f"describe {row}"
            solution = self._ask_one(asked)
            cells.append({"row": row, "asked": asked, "ok": bool(solution.ok),
                          "kind": solution.kind, "answer": solution.answer})
        missing = tuple(c["row"] for c in cells if not c["ok"])
        if missing:
            raise FollowUpError(
                "column-incomplete",
                f"{text!r}: {len(missing)} of the {len(members)} rows of set "
                f"turn {source} do not describe ({', '.join(missing[:6])})",
                considered=members)
        lines = "; ".join(f"{c['row']}: {c['answer']}" for c in cells)
        answer = (f"the {len(members)} rows of set turn "
                  f"{source}, each described alone -- {lines}")
        query = Query(raw=text, normalised=text.strip(), kind="unknown",
                      rule="dialogue:describe-many",
                      trace=(f"dialogue: set turn {source}",))
        steps = tuple(Step(c["row"], c["asked"], c["answer"]) for c in cells)
        return Solution(
            query=query, kind="describe-many", answer=answer, steps=steps,
            ok=True,
            payload={"members": list(members), "cells": cells,
                     "answer_rows": list(members), "source_turn": source})

    def _field_of_each(self, text: str, field: str,
                       members: Tuple[str, ...], source: int):
        from ..runtime import fields as fl
        from ..runtime.parser import Query
        from ..runtime.solution import Solution, Step
        from .coordinate_order import as_exact
        surface = self.session.field_surface
        cells = []
        present: List[Tuple[str, str]] = []
        absent: List[str] = []
        tables: List[str] = []
        steps: List[Step] = []
        for row in members:
            try:
                found = surface.field(field, row)
            except fl.FieldError:
                found = None
            if found is None:
                absent.append(row)
                cells.append({"row": row, "ok": False,
                              "answer": f"no {field}"})
                steps.append(Step(row, f"field {field} of {row}",
                                  f"no {field}"))
                continue
            exact = as_exact(found.value)
            exact_text = str(exact) if exact is not None else found.rendered
            present.append((row, exact_text))
            if found.table not in tables:
                tables.append(found.table)
            cells.append({
                "row": row, "ok": True, "exact": exact_text,
                "rendered": found.rendered, "table": found.table,
                "derived": found.derived,
                "answer": f"{field} of {row} = {found.rendered}"})
            steps.append(Step(row, f"field {field} of {row}",
                              found.rendered))
        if not present:
            raise FollowUpError(
                "field-absent",
                f"{text!r}: none of the {len(members)} rows in set turn "
                f"{source} has a reading of {field!r}; rows tried: "
                f"{', '.join(members)}", considered=members)
        if len(tables) > 1:
            raise FollowUpError(
                "mixed-scale",
                f"{text!r}: {field!r} is read from {len(tables)} tables "
                f"({', '.join(tables)}) across the set; the rows are not one "
                f"column", considered=members)
        parts = []
        for cell in cells:
            if cell["ok"]:
                suffix = " (derived)" if cell["derived"] else ""
                parts.append(f"{cell['row']}: {cell['exact']}{suffix}")
            else:
                parts.append(f"{cell['row']}: no {field}")
        answer = (f"{field} for each of the {len(members)} rows of set "
                  f"turn {source}: {len(present)} have a reading and "
                  f"{len(absent)} do not -- {'; '.join(parts)}")
        query = Query(raw=text, normalised=text.strip(), kind="unknown",
                      rule="dialogue:field-of-each",
                      trace=(f"dialogue: set turn {source}",
                             f"dialogue: field {field}"))
        return Solution(
            query=query, kind="field-of-each", answer=answer,
            steps=tuple(steps), ok=True,
            payload={"field": field, "members": list(members),
                     "cells": cells,
                     "present": present, "absent": tuple(absent),
                     "answer_rows": list(members), "source_turn": source})

    def _extremum_over_present(self, text: str, end: str, field: str,
                               members: Tuple[str, ...], source: int):
        from ..runtime import fields as fl
        from ..runtime.parser import Query
        from ..runtime.solution import Solution, Step
        from .coordinate_order import as_exact
        surface = self.session.field_surface
        present = []
        omitted = []
        tables: List[str] = []
        cells = []
        steps: List[Step] = []
        for row in members:
            try:
                found = surface.field(field, row)
            except fl.FieldError:
                found = None
            if found is None:
                omitted.append(row)
                cells.append({"row": row, "ok": False,
                              "answer": f"no {field}"})
                continue
            exact = as_exact(found.value)
            if exact is None:
                raise FollowUpError(
                    "not-ordered",
                    f"{text!r}: {field} of {row} is {found.rendered!r}, "
                    f"which is a label rather than a quantity; a set of "
                    f"labels has no extremum",
                    considered=members)
            if found.table not in tables:
                tables.append(found.table)
            present.append((row, exact, found))
            cells.append({"row": row, "ok": True, "exact": str(exact),
                          "rendered": found.rendered,
                          "table": found.table})
            steps.append(Step(row, f"field {field} of {row}",
                              found.rendered))
        if not present:
            raise FollowUpError(
                "field-absent",
                f"{text!r}: none of the {len(members)} rows in set turn "
                f"{source} has a reading of {field!r}; rows tried: "
                f"{', '.join(members)}", considered=members)
        if len(tables) > 1:
            raise FollowUpError(
                "mixed-scale",
                f"{text!r}: {field!r} is read from {len(tables)} tables "
                f"({', '.join(tables)}) across the set; the rows are not one "
                f"column", considered=members)
        values = [entry[1] for entry in present]
        best = max(values) if end == "largest" else min(values)
        winners = tuple(entry[0] for entry in present if entry[1] == best)
        rendered = next(entry[2].rendered for entry in present
                        if entry[1] == best)
        rest = [value for value in values if value != best]
        runner_up = (max(rest) if end == "largest" else min(rest)) if rest \
            else None
        names = ", ".join(winners)
        who = (f"{len(winners)} rows -- {names}"
               if len(winners) > 1 else names)
        left = (f"{len(omitted)} rows are omitted for having no reading: "
                f"{', '.join(omitted)}" if omitted else "no row is omitted")
        gap = ("" if runner_up is None else
               f", ahead of the next distinct value by an exact "
               f"{abs(best - runner_up)}")
        steps.append(Step(
            "the extremum over the present rows",
            f"{len(present)} of {len(members)} rows hold {field}",
            f"{rendered} attained by {who}"))
        answer = (f"the {end} {field} over the "
                  f"{len(present)} present rows of the {len(members)} in set "
                  f"turn {source} is {rendered}, attained by {who}{gap}; "
                  f"{left}; every present row read on the {tables[0]} scale "
                  f"exactly")
        query = Query(raw=text, normalised=text.strip(), kind="unknown",
                      rule="dialogue:extremum-over-present",
                      trace=(f"dialogue: set turn {source}",
                             f"dialogue: field {field}",
                             f"dialogue: end {end}"))
        return Solution(
            query=query, kind="extremum-over-present", answer=answer,
            steps=tuple(steps), ok=True,
            payload={"end": end, "field": field, "exact": str(best),
                     "rendered": rendered, "winners": list(winners),
                     "omitted": list(omitted),
                     "present": [entry[0] for entry in present],
                     "members": list(members), "cells": cells,
                     "answer_rows": list(winners), "source_turn": source,
                     "table": tables[0]})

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
