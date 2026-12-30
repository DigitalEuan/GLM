"""``glm_universal.reasoning.lorentzian_plurality`` -- the plurality rule for
sources whose wrong examples are independent.

*Created 30 December 2026 (T16: the plurality line left open by
``studies/LORENTZIAN_MAJORITY_STUDY.md`` section 7 and ``WORK.yaml`` item
``lorentzian-rest``).*

Why this module exists
----------------------
The majority rule of Phase 184 (``reasoning/lorentzian_majority.py``) answers
only when one agreeing group holds a strict majority of the weight.  On
``decoy4`` (two honest examples against two decoys of different relations) the
majority rule refuses, while the plurality vote answers right; on ``collude5``
the same plurality vote follows a colluding pair and is wrong.  Which vote is
sound is a claim about the source of the examples: the majority rule needs no
such claim, and the plurality rule needs the wrong examples to be independent
accidents.

This module declares that second rule as its own policy, with the source claim
written as an explicit input.  It does not change the majority rule or its
study: both rules read the same agreeing groups, and the caller must state
whether the source claim is granted.

The rule
--------
Split the examples into agreeing groups, as in the majority rule.  The
plurality winner is the target whose group has strictly more weight than every
other group; a tie for the largest weight is refused, and no positive weight
is refused as ``no_weight``.

The condition, stated before the rule is used: the wrong examples are
independent and the honest group is larger than any one decoy group.  Under
that condition the plurality winner is the honest target.  Without the
condition a colluding decoy group can be the largest group, so
:func:`independent_plurality` refuses until the caller grants the condition
(``independent=True``).  The rule cannot check the condition from the targets
alone.

Exactness
---------
``Fraction`` and ``int`` only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Hashable, Optional, Sequence

from . import lorentzian_majority as lm

__all__ = ["SOURCE_CONDITION", "groups", "plurality", "independent_plurality"]

F = Fraction

#: The claim about the source that makes the plurality rule sound.
SOURCE_CONDITION: str = (
    "the wrong examples are independent and the honest group is larger than "
    "any one decoy group"
)


def groups(targets: Sequence[Hashable],
           weights: Optional[Sequence] = None) -> Dict[Hashable, Fraction]:
    """``target -> W_v``, the weight of each agreeing group, in first-seen
    order.  The one definition is the majority rule's :func:`groups` (D21)."""
    return lm.groups(targets, weights)


def plurality(targets: Sequence[Hashable],
              weights: Optional[Sequence] = None) -> Dict[str, object]:
    """The plurality rule: the target whose group has strictly the largest
    weight, or a named refusal.

    Statuses:
    * ``plurality`` -- one target has the strictly largest positive weight;
    * ``tie`` -- two or more targets share the largest positive weight;
    * ``no_weight`` -- no target has positive weight;
    * ``empty`` -- no targets were given.

    ``runner_up`` is the largest weight of any other group (zero when there is
    none), ``lead`` is ``largest - runner_up``, and ``decoys_needed`` is the
    winning group's weight: without the source condition a colluding decoy
    group must weigh at least that much to take the answer.
    """
    g = groups(targets, weights)
    W = sum(g.values(), F(0))
    positive = {v: w for v, w in g.items() if w > 0}
    out: Dict[str, object] = {
        "weight": W, "groups": g, "largest": max(g.values()) if g else F(0),
        "runner_up": F(0), "lead": None, "share": None, "value": None,
        "condition": SOURCE_CONDITION,
    }
    if not g:
        out.update(status="empty", decoys_needed=None)
        return out
    if not positive:
        out.update(status="no_weight", decoys_needed=None)
        return out
    ordered = sorted(positive.values(), reverse=True)
    largest = ordered[0]
    runner_up = ordered[1] if len(ordered) > 1 else F(0)
    winners = [v for v, w in positive.items() if w == largest]
    out.update(largest=largest, runner_up=runner_up,
               lead=largest - runner_up)
    if len(winners) > 1:
        out.update(status="tie", tied=tuple(winners), decoys_needed=None)
        return out
    v = winners[0]
    out.update(status="plurality", value=v, share=largest / W,
               decoys_needed=largest, tied=())
    return out


def independent_plurality(targets: Sequence[Hashable],
                          weights: Optional[Sequence] = None,
                          *, independent: bool = False) -> Dict[str, object]:
    """The plurality rule applied only when the caller grants the source claim.

    With ``independent=True`` the result is :func:`plurality` with ``source``
    set to ``independent``.  Without the claim the status is
    ``source_unverified``, the value is refused, and the condition is named:
    no reading of the targets alone can tell independent decoys from colluding
    ones (``LORENTZIAN_MAJORITY_STUDY.md`` section 7).
    """
    out = plurality(targets, weights)
    if independent is not True:
        out.update(status="source_unverified", value=None, share=None,
                   lead=None, source="unverified")
        return out
    out.update(source="independent")
    return out
