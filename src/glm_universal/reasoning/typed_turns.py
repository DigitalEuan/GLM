"""``glm_universal.reasoning.typed_turns`` -- typed state carried across turns.

Created 28 December 2026 (T9 Stage 1, ``BUILD_ORDER.md`` #5).  The state keeps
what each turn meant as typed data: a single-valued referent, a set-valued
referent after a tie, an open ambiguity question, the exact number and scale of
an answer, and a refusal reason.  Follow-ups operate on that state alone, with
no English parsing, no session and no router.

The module is cold until it is wired into ``runtime/session.py`` and the
router in one later hot batch.  Values are exact :class:`fractions.Fraction`
instances; a float is refused (D7).

*Last altered 28 December 2026 (T9 Stage 1: the cold typed-turn module added).*
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, Mapping, Optional, Sequence, Tuple

from .derivation_planner import render

__all__ = ["Turn", "TurnState", "exact_value"]

Result = Dict[str, object]


def exact_value(value: object) -> Fraction:
    """An exact rational; integers, fractions and numeric text are accepted.

    A float is refused with :class:`TypeError`, because no float enters a
    result (D7).
    """
    if isinstance(value, bool):
        raise TypeError("a boolean is not an exact value")
    if isinstance(value, Fraction):
        return value
    if isinstance(value, int):
        return Fraction(value)
    if isinstance(value, str):
        try:
            return Fraction(value)
        except (ValueError, ZeroDivisionError):
            raise TypeError(f"{value!r} is not an exact rational") from None
    raise TypeError(f"an exact rational is required, not {type(value).__name__}")


@dataclass(frozen=True)
class Turn:
    """One typed turn: an answer, an ambiguity ask, or a refusal."""

    text: str
    outcome: str
    members: Tuple[str, ...] = ()
    value: Optional[Fraction] = None
    scale: Optional[str] = None
    reason: Optional[str] = None
    candidates: Tuple[str, ...] = ()


@dataclass(frozen=True)
class TurnState:
    """An immutable log of typed turns; every follow-up reads this state."""

    turns: Tuple[Turn, ...] = ()

    # -- recording turns ----------------------------------------------------

    def answer(self, text: str, members: Sequence[str], *,
               value: object = None, scale: Optional[str] = None) -> "TurnState":
        """Record an answer whose referent is ``members`` in order.

        One member is a single referent; two or more members are a set-valued
        referent.  ``value`` is optional and, when given, must be exact.
        """
        names = tuple(str(member) for member in members)
        if not names:
            raise ValueError("an answer needs at least one member")
        exact = None if value is None else exact_value(value)
        turn = Turn(text=text, outcome="answer", members=names,
                    value=exact, scale=scale)
        return TurnState(self.turns + (turn,))

    def ask(self, text: str, candidates: Sequence[str]) -> "TurnState":
        """Record an ambiguity ask that names its candidates in order."""
        names = tuple(str(candidate) for candidate in candidates)
        if not names:
            raise ValueError("an ask needs at least one candidate")
        turn = Turn(text=text, outcome="ask", candidates=names)
        return TurnState(self.turns + (turn,))

    def refuse(self, text: str, reason: str) -> "TurnState":
        """Record a refusal; a later follow-up carries this reason."""
        if not reason:
            raise ValueError("a refusal needs a reason")
        turn = Turn(text=text, outcome="refuse", reason=reason)
        return TurnState(self.turns + (turn,))

    @property
    def last(self) -> Optional[Turn]:
        """The newest turn, or ``None``."""
        return self.turns[-1] if self.turns else None

    # -- shared guards ------------------------------------------------------

    def _fail(self, reason: str, detail: str) -> Tuple["TurnState", Result]:
        new = self.refuse("follow-up", reason)
        return new, {"ok": False, "outcome": "refuse", "reason": reason,
                     "detail": detail}

    def _blocked(self) -> Optional[Tuple["TurnState", Result]]:
        last = self.last
        if last is None:
            return self._fail("no-antecedent",
                              "no earlier answer in the state")
        if last.outcome == "refuse":
            reason = last.reason or "refused"
            return self, {"ok": False, "outcome": "carry", "reason": reason,
                          "carried": True,
                          "detail": f"carried refusal: {reason}"}
        if last.outcome == "ask":
            return self, {
                "ok": False, "outcome": "ask", "reason": "ambiguous-antecedent",
                "candidates": last.candidates,
                "detail": "which of " + ", ".join(last.candidates) +
                          " do you mean?"}
        if last.outcome != "answer":
            return self._fail("no-antecedent",
                              "the last turn holds no referent")
        return None

    def _set_referent(self) -> Tuple[
            Optional[Turn], Optional[Tuple["TurnState", Result]]]:
        last = self.last
        assert last is not None and last.outcome == "answer"
        if len(last.members) < 2:
            return None, self._fail(
                "number-mismatch",
                "the operation needs a set of rows, and the referent is one "
                f"row: {last.members[0]}")
        return last, None

    # -- follow-ups over the state -----------------------------------------

    def choose(self, member: str) -> Tuple["TurnState", Result]:
        """Resolve an open ambiguity ask to the named candidate."""
        last = self.last
        if last is None:
            return self._fail("no-antecedent",
                              "no earlier answer in the state")
        if last.outcome == "refuse":
            reason = last.reason or "refused"
            return self, {"ok": False, "outcome": "carry", "reason": reason,
                          "carried": True,
                          "detail": f"carried refusal: {reason}"}
        if last.outcome != "ask":
            return self._fail("no-pending-ask",
                              "there is no open question to answer")
        if member not in last.candidates:
            return self._fail(
                "not-a-candidate",
                f"{member} is not one of {', '.join(last.candidates)}")
        new = self.answer(f"chose {member}", (member,))
        return new, {"ok": True, "outcome": "answer", "op": "choose",
                     "members": (member,), "detail": member}

    def describe_all(self) -> Tuple["TurnState", Result]:
        """Describe every row of a set-valued referent in set order."""
        blocked = self._blocked()
        if blocked is not None:
            return blocked
        last, failed = self._set_referent()
        if failed is not None:
            return failed
        assert last is not None
        return self, {"ok": True, "outcome": "answer", "op": "describe-many",
                      "members": last.members,
                      "detail": ", ".join(last.members)}

    def field_of_each(
            self, field: str,
            table: Mapping[str, Mapping[str, object]]
    ) -> Tuple["TurnState", Result]:
        """Give each present row's exact value and name each absent row."""
        blocked = self._blocked()
        if blocked is not None:
            return blocked
        last, failed = self._set_referent()
        if failed is not None:
            return failed
        assert last is not None
        present = []
        absent = []
        for row_name in last.members:
            row = table.get(row_name)
            if row is not None and field in row and row[field] is not None:
                present.append((row_name, exact_value(row[field])))
            else:
                absent.append(row_name)
        if not present:
            return self._fail(
                "field-absent",
                f"the field {field} is absent from every row of "
                f"{', '.join(last.members)}")
        present_tuple = tuple(present)
        absent_tuple = tuple(absent)
        shown = "; ".join(
            f"{row} {field} = {render(value)}"
            for row, value in present_tuple)
        if absent_tuple:
            shown += f"; absent: {', '.join(absent_tuple)}"
        return self, {"ok": True, "outcome": "answer",
                      "op": "field-of-each", "field": field,
                      "present": present_tuple, "absent": absent_tuple,
                      "detail": shown}

    def extremum_over_present(
            self, field: str, end: str,
            table: Mapping[str, Mapping[str, object]]
    ) -> Tuple["TurnState", Result]:
        """Give the exact largest or smallest present value and all winners."""
        if end not in ("largest", "smallest"):
            raise ValueError("end must be 'largest' or 'smallest'")
        blocked = self._blocked()
        if blocked is not None:
            return blocked
        last, failed = self._set_referent()
        if failed is not None:
            return failed
        assert last is not None
        present = []
        absent = []
        for row_name in last.members:
            row = table.get(row_name)
            if row is not None and field in row and row[field] is not None:
                present.append((row_name, exact_value(row[field])))
            else:
                absent.append(row_name)
        if not present:
            return self._fail(
                "field-absent",
                f"the field {field} is absent from every row of "
                f"{', '.join(last.members)}")
        values = [value for _row, value in present]
        best = max(values) if end == "largest" else min(values)
        winners = tuple(row for row, value in present if value == best)
        omitted = tuple(absent)
        shown = f"{end} {field} = {render(best)} at {', '.join(winners)}"
        if omitted:
            shown += f"; absent: {', '.join(omitted)}"
        return self, {"ok": True, "outcome": "answer",
                      "op": "extremum-over-present", "end": end,
                      "field": field, "exact": best, "winners": winners,
                      "omitted": omitted, "detail": shown}

    def sum_answers(self) -> Tuple["TurnState", Result]:
        """Sum the last two numeric answers; two scales are refused."""
        blocked = self._blocked()
        if blocked is not None:
            return blocked
        numeric = [turn for turn in self.turns
                   if turn.outcome == "answer" and turn.value is not None]
        if len(numeric) < 2:
            return self._fail(
                "needs-two-answers",
                "a sum needs two earlier answers with exact values")
        left, right = numeric[-2], numeric[-1]
        assert left.value is not None and right.value is not None
        if left.scale != right.scale:
            return self._fail(
                "scale-conflict",
                "the two answers are on different scales: "
                f"{left.scale} and {right.scale}")
        total = left.value + right.value
        scale = left.scale
        suffix = f" {scale}" if scale else ""
        detail = (f"{render(left.value)}{suffix} + "
                  f"{render(right.value)}{suffix} = "
                  f"{render(total)}{suffix}")
        return self, {"ok": True, "outcome": "answer", "op": "sum",
                      "value": total, "total": render(total),
                      "scale": scale, "detail": detail}
