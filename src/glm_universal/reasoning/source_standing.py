"""``glm_universal.reasoning.source_standing`` -- weights from a source's
standing, for the weighted evidence rules.

*Created 30 December 2026 (T17: the weights line left open by
``studies/LORENTZIAN_MAJORITY_STUDY.md`` section 7 and ``WORK.yaml`` item
``lorentzian-rest``).*

Why this module exists
----------------------
The Lorentzian evidence space (``lorentzian_evidence``), the majority rule
(``lorentzian_majority``) and the plurality rule (``lorentzian_plurality``)
all take non-negative weights over the cues.  The majority and plurality
measurements give every cue weight one, because nothing in the tree supplied
the weights.  This module supplies one declared standing for a source: the
source's tier under the owner's standing rule and the written/supplied split
of ``studies/SOURCE_TIERS_STUDY.md``.

The standing
------------
A source is either **written** (every tier but ``source_material/`` and
``archive/``, as ``knowledge.source_tiers.tier_of`` decides by path alone) or
**supplied** (the less reliable tier under the owner's standing rule).  The
declared weights keep the source-tier down-weighting policy of that study:
written evidence counts twice, a supplied reading counts once
(``STANDING_WEIGHTS``).  The caller may pass another declared table instead;
the default table is the one definition here.

The weights are exact :class:`fractions.Fraction` values and are non-negative,
so the rules' soundness theorems apply without a change.  This module changes
no rule and no answer: it only turns a standing into a weight.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Mapping, Optional, Sequence

from ..knowledge import source_tiers as stt

__all__ = ["STANDINGS", "STANDING_WEIGHTS", "standing_of", "weight_of",
           "weights_of"]

F = Fraction

#: The two declared source standings, from the source-tier split.
STANDINGS = ("supplied", "written")

#: The declared standing weights: written evidence counts twice, a supplied
#: reading once (``SOURCE_TIERS_STUDY``'s down-weighted policy, written tier
#: counted twice).
STANDING_WEIGHTS: Dict[str, Fraction] = {
    "supplied": F(1),
    "written": F(2),
}


def standing_of(source: str) -> str:
    """The declared standing of a source path: ``supplied`` when the tier of
    the path is ``supplied``, otherwise ``written`` (the one tier rule is
    ``knowledge.source_tiers.tier_of``)."""
    return "supplied" if stt.tier_of(str(source)) == "supplied" else "written"


def _check_weight(value, name: str) -> Fraction:
    w = F(value)
    if w < 0:
        raise ValueError(f"source standing weight for {name!r} must be "
                         "non-negative")
    return w


def weight_of(source: str,
              standings: Optional[Mapping[str, object]] = None) -> Fraction:
    """The exact weight of one source: a standing label in the table, or a
    source path mapped through :func:`standing_of`.

    ``standings`` defaults to :data:`STANDING_WEIGHTS`; a custom table must
    hold both declared standings and no negative weight.
    """
    table = STANDING_WEIGHTS if standings is None else standings
    if source in table:
        return _check_weight(table[source], source)
    standing = standing_of(source)
    if standing not in table:
        raise ValueError(f"source standing {standing!r} is not declared; "
                         f"the declared standings are {list(table)}")
    return _check_weight(table[standing], standing)


def weights_of(sources: Sequence[str],
               standings: Optional[Mapping[str, object]] = None) -> list:
    """The exact weights of a sequence of sources, in the same order."""
    return [weight_of(source, standings) for source in sources]
