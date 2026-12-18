"""Declared controls and marks for ``GUARD_UNITS_STUDY.md`` (Phase 356).

*Created 18 December 2026 (Phase 356; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They fix the weighted row, the guard readings and marks G1-G5 for the
``source-tiers`` item that asks for a guard read in the units of its decision
(``SOURCE_TIERS_STUDY.md`` §7.5).

The decision under a down-weighting
-----------------------------------

A two-token context row has ``r`` counts from the written tier and ``s``
counts from the supplied tier.  The whole row is ``w = r + s``.  The declared
down-weighting of Phase 162 counts the written tier ``WRITTEN_WEIGHT`` times
and the supplied tier ``SUPPLIED_WEIGHT`` times: the **weighted row** is
``d = WRITTEN_WEIGHT * r + SUPPLIED_WEIGHT * s``.

The guard readings
------------------

Five **reference** readings are the policies of Phase 162: ``whole``,
``excluded``, ``downweighted``, ``downweighted_unweighted`` (the T5' amendment)
and ``confirmed``.  Three **new** readings read the guard in the units of its
decision:

* ``units_observe``: the guard is read on the whole row in observation units
  (K3' on ``w``); when it admits, the answer is the weighted row's unique
  maximum.
* ``units_winner``: the answer is the weighted row's K3' winner, and the
  winner itself must have been observed at least three times (``w[c] >= 3``).
* ``units_scaled``: the answer is the weighted row's K3' winner, and the
  weighted support must be at least ``3 * WRITTEN_WEIGHT`` -- the guard's
  threshold of three read in the units of the weighted row.

The control corpus
------------------

Six two-token contexts, each with a declared pair of counts ``(r, s)``.  The
written sentences are in ``notes/`` (tier ``core``) and the supplied sentences
under ``source_material/todo/`` (tier ``supplied``); every sentence is its own
document.  ``CONTROL`` gives the exact answer of each reading on each
context, written before the code.

Strings and exact integers only; exactness stays with the counted corpus.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

__all__ = [
    "MARKS", "WRITTEN_WEIGHT", "SUPPLIED_WEIGHT", "REFERENCE", "NEW",
    "READINGS", "CONTEXTS", "WRITTEN_SENTENCES", "SUPPLIED_SENTENCES",
    "CONTROL", "SUPPORT", "SCALED_SUPPORT",
]

#: The declared weights of the down-weighting (the policy of Phase 162).
WRITTEN_WEIGHT = 2
SUPPLIED_WEIGHT = 1

#: The support threshold of the K3' guard, in observations.
SUPPORT = 3

#: The support threshold in the units of the weighted row.
SCALED_SUPPORT = SUPPORT * WRITTEN_WEIGHT

#: The five reference policies of Phase 162.
REFERENCE: Tuple[str, ...] = (
    "whole", "excluded", "downweighted", "downweighted_unweighted", "confirmed",
)

#: The three new guard readings, in the units of their decision.
NEW: Tuple[str, ...] = ("units_observe", "units_winner", "units_scaled")

READINGS: Tuple[str, ...] = REFERENCE + NEW

#: The five marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("G1", "on the declared six-context control corpus each of the eight "
           "readings gives its declared answer, and each new reading differs "
           "from all five reference policies on at least one context"),
    ("G2", "on the written test of the live corpus the five reference "
           "policies and the three new readings are each read with answered "
           "positions, right positions, precision and coverage at the "
           "declared weighting (written x2, supplied x1)"),
    ("G3", "at least one new reading gives precision at least the "
           "whole-corpus policy's precision and coverage at least half the "
           "whole-corpus policy's coverage on the live written test"),
    ("G4", "the guard readings are exact: every count is an exact integer, "
           "every rate is a Fraction, and the path has no float site"),
    ("G5", "the stored measurements are not retaken or changed, no held "
           "check runs, and no Lean claim is made"),
)

#: The six control context pairs, in declared order.
CONTEXTS: Tuple[Tuple[str, str], ...] = (
    ("amber", "boat"), ("cedar", "door"), ("elm", "fig"),
    ("gold", "hill"), ("iron", "jug"), ("kettle", "lamp"),
)

#: The written control sentences; each is its own document in ``notes/``.
WRITTEN_SENTENCES: Tuple[str, ...] = (
    "amber boat sits.", "amber boat sits.", "amber boat sits.",
    "amber boat jumps.",
    "cedar door sits.", "cedar door sits.",
    "elm fig sits.",
    "gold hill sits.", "gold hill sits.", "gold hill sits.",
    "iron jug sits.", "iron jug sits.",
    "kettle lamp sits.",
)

#: The supplied control sentences; each is its own document under
#: ``source_material/todo/``.
SUPPLIED_SENTENCES: Tuple[str, ...] = (
    "amber boat jumps.", "amber boat jumps.", "amber boat jumps.",
    "elm fig sits.", "elm fig sits.",
    "gold hill jumps.", "gold hill jumps.", "gold hill jumps.",
    "gold hill jumps.", "gold hill jumps.", "gold hill jumps.",
    "iron jug sits.", "iron jug sits.",
    "iron jug jumps.", "iron jug jumps.", "iron jug jumps.",
    "iron jug jumps.",
    "kettle lamp sits.",
    "kettle lamp jumps.", "kettle lamp jumps.",
)

#: The written and supplied count pairs of each context, declared.
COUNTS: Dict[Tuple[str, str], Tuple[Dict[str, int], Dict[str, int]]] = {
    ("amber", "boat"): ({"sits": 3, "jumps": 1}, {"jumps": 3}),
    ("cedar", "door"): ({"sits": 2}, {}),
    ("elm", "fig"): ({"sits": 1}, {"sits": 2}),
    ("gold", "hill"): ({"sits": 3}, {"jumps": 6}),
    ("iron", "jug"): ({"sits": 2}, {"sits": 2, "jumps": 4}),
    ("kettle", "lamp"): ({"sits": 1}, {"sits": 1, "jumps": 2}),
}

#: The declared answer of each reading on each control context, or None for
#: a refusal.
CONTROL: Dict[str, Tuple[Any, ...]] = {
    "whole": ("jumps", None, "sits", "jumps", None, None),
    "excluded": ("sits", None, None, "sits", None, None),
    "downweighted": ("sits", "sits", "sits", None, "sits", "sits"),
    "downweighted_unweighted": ("sits", None, "sits", None, "sits", "sits"),
    "confirmed": ("jumps", None, "sits", None, None, None),
    "units_observe": ("sits", None, "sits", None, None, None),
    "units_winner": ("sits", None, "sits", None, "sits", None),
    "units_scaled": ("sits", None, None, None, "sits", None),
}
