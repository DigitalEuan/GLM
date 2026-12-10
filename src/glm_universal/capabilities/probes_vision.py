"""Capability probes for the three faculties ported from ``glm_vision_experiments_v14``.

Each probe asks whether a faculty does its own job on a puzzle whose answer is
known, and states the boundary where it stops.  The faculties themselves are in
:mod:`glm_universal.reasoning.vision_faculties`.

*Created 9 December 2026.*
"""

from __future__ import annotations

from typing import Tuple

from glm_universal.capabilities.harness import Outcome, breaks, holds, probe
from glm_universal.reasoning import vision_faculties as vf

__all__ = ["VISION_PROBE_NAMES"]

#: The probes this file declares, so the inventory test can account for them.
VISION_PROBE_NAMES: Tuple[str, ...] = (
    "vision_filter_cuts_before_verifying",
    "vision_understand_builds_the_rule",
    "vision_cross_domain_names_every_operation",
)

#: A quarter turn, twice: the rule is ``rotate_90``.
TURN = (
    (((1, 2), (3, 4)), ((3, 1), (4, 2))),
    (((5, 6), (7, 8)), ((7, 5), (8, 6))),
)

#: Nonzero cells fall: the rule is ``gravity_down``.
FALL = (
    (((1, 0), (0, 0)), ((0, 0), (1, 0))),
    (((0, 2), (0, 0)), ((0, 0), (0, 2))),
)

#: Every 1 becomes 2: the rule is a recolour.
RECOLOUR = (
    (((1, 0), (0, 1)), ((2, 0), (0, 2))),
)


@probe("vision_filter_cuts_before_verifying", "substrate",
       "can the machine cut implausible rules by looking at them, before it checks them?",
       "holds")
def _filter() -> Outcome:
    kept, cut = vf.filter_candidates(TURN)
    kept_names = tuple(c.name for c, _ in kept)
    if "rotate_90" not in kept_names:
        return breaks("the filter cut the rule that is right",
                      kept=", ".join(kept_names) or "none",
                      cut=len(cut))
    if not cut:
        return breaks("the filter cut nothing, so it is not a filter",
                      kept=len(kept))
    return holds(f"{len(cut)} of {len(kept) + len(cut)} candidates cut before verification",
                 kept=", ".join(kept_names),
                 cut=", ".join(c.name for c, _ in cut[:5]))


@probe("vision_understand_builds_the_rule", "substrate",
       "can the machine build the rule from the pairs, for a turn, a fall and a recolour?",
       "holds")
def _understand() -> Outcome:
    found = {}
    for label, pairs, wanted in (("turn", TURN, "rotate_90"),
                                 ("fall", FALL, "gravity_down"),
                                 ("recolour", RECOLOUR, "recolour")):
        built = vf.understand(pairs)
        good = tuple(c.name for c in built if vf.verify(c, pairs))
        found[label] = good
        if wanted not in good:
            return breaks(f"the rule for the {label} was not built",
                          built=", ".join(c.name for c in built[:6]),
                          verified=", ".join(good) or "none")
    return holds("the rule is built and verified for a turn, a fall and a recolour",
                 turn=", ".join(found["turn"]),
                 fall=", ".join(found["fall"]),
                 recolour=", ".join(found["recolour"]))


@probe("vision_cross_domain_names_every_operation", "substrate",
       "can the machine say every rule it can apply, and read the words back?",
       "holds")
def _cross_domain() -> Outcome:
    unnamed = tuple(name for name in vf.OPERATIONS if not vf.words_for(name))
    if unnamed:
        return breaks("an operation has no words", unnamed=", ".join(unnamed))
    back = vf.round_trip()
    if len(back) != len(vf.OPERATIONS):
        lost = tuple(name for name in vf.OPERATIONS if name not in back)
        return breaks("the words do not parse back to the operation",
                      lost=", ".join(lost))
    return holds(f"all {len(vf.OPERATIONS)} operations are named and parse back",
                 words=len(vf.WORDS),
                 round_trip=len(back))
