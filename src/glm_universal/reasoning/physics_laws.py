"""``glm_universal.reasoning.physics_laws`` -- each physics law declared once.

Why this exists
---------------
On 11 December 2026 the school forms and the typed derivation planner both
computed a speed and a force, from two copies of the same equation.  Two copies
drift: a change to one leaves the other answering the old law, and a refusal
can then quote a law the tree no longer applies.  This module is the one
definition (D21): the equation as a refusal quotes it, the kinds of premise it
takes, the right-hand side in words, and the exact computation.

Both readers use it and neither restates it:

* :mod:`glm_universal.reasoning.derivation_planner` applies it to named
  premises (``distance``, ``time``; ``mass``, ``acceleration``) after its four
  preconditions;
* :mod:`glm_universal.reasoning.school_forms` applies it to numbers written in
  a school question.

The arithmetic is exact -- a law takes and returns :class:`fractions.Fraction`
-- and a law whose divisor is 0 refuses instead of raising, so a caller reports
a reason rather than a traceback (D7).

*Created 11 December 2026 (the school round: one definition per law, after the
owner found speed and force computed twice).*
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Dict, Optional, Tuple

__all__ = ["Law", "LawRefusal", "LAWS", "value"]


class LawRefusal(ValueError):
    """A law that ran and found a precondition unmet."""


@dataclass(frozen=True)
class Law:
    """One law: its equation, what it takes, and its exact computation."""

    id: str
    #: The equation, written as a refusal quotes it.
    says: str
    #: The kinds of premise it consumes, in the words a refusal uses.
    takes: Tuple[str, ...]
    #: The right-hand side, in words -- what the law does to what it takes.
    answers: str
    #: The computation over :class:`fractions.Fraction` values.
    compute: Callable[..., Fraction]
    #: The divisor, named, when the law divides by one; ``None`` otherwise.
    divisor: Optional[str] = None

    def value(self, *values: Fraction) -> Fraction:
        """The law's exact value, or :class:`LawRefusal`."""
        if len(values) != len(self.takes):
            raise LawRefusal(f"{self.says} takes {len(self.takes)} values and "
                             f"{len(values)} were given")
        try:
            return self.compute(*values)
        except ZeroDivisionError:
            raise LawRefusal(f"{self.says} needs {self.divisor}, and the one "
                             f"given is 0") from None


#: The laws, each named by its own equation so a refusal can quote it.  A law
#: is added here once and read from here by every caller.
LAWS: Dict[str, Law] = {
    "speed": Law("speed", "speed = distance / time",
                 ("a distance", "a time"), "distance / time",
                 lambda distance, time: distance / time,
                 divisor="a time that is not 0"),
    "force": Law("force", "force = mass x acceleration",
                 ("a mass", "an acceleration"), "mass x acceleration",
                 lambda mass, acceleration: mass * acceleration),
}


def value(law_id: str, *values: Fraction) -> Fraction:
    """The exact value of one named law, or :class:`LawRefusal`."""
    law = LAWS.get(law_id)
    if law is None:                                  # pragma: no cover
        raise LawRefusal(f"no law is declared as {law_id!r}")
    return law.value(*values)
