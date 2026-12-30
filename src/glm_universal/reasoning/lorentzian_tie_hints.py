"""``glm_universal.reasoning.lorentzian_tie_hints`` -- settling a Leech-level
address tie with several address hints.

*Created 30 December 2026 (T23: the follow-up from the ``lorentzian-rest``
brainstorm, recorded in ``WORK.yaml`` item ``lorentzian-rest``).*

Why this module exists
----------------------
``lorentzian_holes.address_tie_certificate`` certifies a Leech-level address
tie: the tied roots have norm 2 and the same exact Lorentzian score
``1 - distance2 / 2``, so the geometry alone cannot pick a member.  The lift
module already states the way out: scores from several readings add
(``lorentzian_lift``, ``summed_score_le``).  This module applies that rule to
the address feature space.

What it does
------------
An address is the scaled feature vector of a declaration
(``lean_address.feature_table`` times ``lean_address.SCALE``).  A *hint* is
another 24-coordinate reading in the same raw Leech scale -- for example the
same declaration with one feature count moved by one, or the address of a
nearby declaration.  With the evidence vector ``V = sum_j L(h_j)`` of the
hints, each tied candidate ``p`` scores

    ``<V, r_p> = sum_j (1 - |h_j - p|^2 / 2)``

raw Euclidean squared distance divided by ``lorentzian_lift.SCALE`` (8).  The
function ``settle_tie`` reports:

* ``settled`` -- one tied candidate has the strictly largest summed score;
  the value is that candidate and the margin is exact;
* ``tied`` -- several candidates share the largest score: refused, with the
  tied set named, never an arbitrary pick;
* ``conflicting`` -- the hints disagree among themselves: the dispersion of
  the hints exceeds ``budget`` (``dispersion_guard_sound``), so they do not
  read as one point; refused;
* ``unique`` -- the address was already decided by geometry; the value is
  its single nearest Leech point and the hints do not move it;
* ``uncut`` -- the tie class is above the listing cap; refused, never
  truncated.

It also checks the score identity against the summed distance form and the
evidence identities of ``lorentzian_holes.address_evidence`` on the hints.

This module is cold and read-only.  It changes no rule, stores no
measurement and writes no file.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Mapping, Optional, Sequence, Tuple

from . import lean_address as la
from . import lorentzian_holes as lh
from . import lorentzian_lift as ll

__all__ = [
    "DEFAULT_CAP", "hint_vector", "declaration_hint", "hint_with",
    "settle_tie", "settle_text",
]

F = Fraction

#: The cap on a listed tie class; an unlisted class is refused, not cut.
DEFAULT_CAP: int = 4096


def hint_vector(features: Sequence[int]) -> Tuple[Fraction, ...]:
    """The raw Leech-scale address vector of one feature vector."""
    values = tuple(int(value) for value in features)
    if len(values) != 24:
        raise ValueError("tie hints: a feature vector has 24 coordinates")
    return tuple(F(value * la.SCALE) for value in values)


def declaration_hint(name: str) -> Tuple[Fraction, ...]:
    """The address hint of one named Lean declaration, read-only."""
    if not isinstance(name, str) or not name.strip():
        raise ValueError("tie hints: no address name was given")
    key = name.strip()
    table = la.feature_table()
    if key not in table:
        raise ValueError(f"tie hints: {key!r} is not an address declaration "
                         "in the feature table")
    return hint_vector(table[key])


def hint_with(vector: Sequence,
              changes: Mapping[int, int]) -> Tuple[Fraction, ...]:
    """A hint made by moving some coordinates of an address vector.

    ``changes`` maps a coordinate index (0 to 23) to the integer amount
    added in the raw scale.  One unit is a one-count reading difference.
    """
    values = [F(v) for v in vector]
    if len(values) != 24:
        raise ValueError("tie hints: an address vector has 24 coordinates")
    for index, delta in changes.items():
        if not 0 <= int(index) < 24:
            raise ValueError(f"tie hints: coordinate {index!r} is not in "
                             "0 to 23")
        if int(delta) != delta:
            raise ValueError("tie hints: a hint change is an integer")
        values[int(index)] += F(delta)
    return tuple(values)


def settle_tie(vector: Sequence,
               hints: Sequence[Sequence],
               cap: int = DEFAULT_CAP,
               budget: Optional[Fraction] = None) -> Dict[str, object]:
    """Settle the Leech-level tie of ``vector`` with summed hint scores.

    Returns the status (``settled``, ``tied``, ``conflicting``, ``unique`` or
    ``uncut``), the winning candidate when settled, the tied candidates when
    tied, the exact scores, margin, hint evidence figures and the checks.
    A refusal names its reason and never picks a candidate.
    """
    values = tuple(F(v) for v in vector)
    if len(values) != 24:
        raise ValueError("tie hints: an address vector has 24 coordinates")
    if not hints:
        raise ValueError("tie hints: at least one hint is needed")
    points = tuple(tuple(F(c) for c in hint) for hint in hints)
    if any(len(point) != 24 for point in points):
        raise ValueError("tie hints: each hint has 24 coordinates")
    if budget is not None:
        budget = F(budget)
        if budget < 0:
            raise ValueError("tie hints: the budget is not negative")

    certificate = lh.address_tie_certificate(values, cap=cap)
    evidence = lh.address_evidence(points)
    out: Dict[str, object] = {
        "size": certificate["size"],
        "distance2": certificate["distance2"],
        "original_score": certificate["score"],
        "lift_null": certificate["lift_null"],
        "hint_count": len(points),
        "weight": evidence["weight"],
        "consensus": evidence["consensus"],
        "dispersion": evidence["dispersion"],
        "evidence": evidence["evidence"],
        "norm": evidence["norm"],
        "decomposition_holds": evidence["decomposition_holds"],
        "norm_equals_minus_wd": evidence["norm_equals_minus_wd"],
        "budget": budget,
        "status": None,
        "value": None,
        "tied": (),
        "reason": "",
    }

    if certificate["status"] == "unique":
        out.update(status="unique", value=certificate["candidates"][0],
                   reason="the address has one nearest Leech point")
        return out

    if not certificate["listed"]:
        out.update(
            status="uncut",
            reason=(f"the tie class has {certificate['size']} members, above "
                    f"the listing cap {cap}"),
        )
        return out

    candidates = tuple(certificate["candidates"])
    roots = tuple(ll.root(point) for point in candidates)
    V = evidence["evidence"]
    scores = tuple(ll.inner(V, root) for root in roots)
    scale = ll.SCALE
    identity = tuple(
        sum((1 - sum((h[i] - p[i]) ** 2
                     for i in range(24)) / scale / 2 for h in points), F(0))
        for p in candidates
    )
    identity_holds = identity == scores
    top = max(scores)
    best = tuple(index for index, score in enumerate(scores)
                 if score == top)
    rest = [score for score in scores if score != top]
    margin = (top - max(rest)) if rest else None
    out.update(
        candidates=candidates,
        scores=scores,
        identity_scores=identity,
        identity_holds=identity_holds,
        top=top,
        margin=margin,
    )

    if budget is not None and evidence["dispersion"] > budget:
        out.update(
            status="conflicting",
            tied=tuple(candidates[index] for index in best),
            reason=(f"the hints disagree: dispersion "
                    f"{evidence['dispersion']} is above the budget "
                    f"{budget}"),
        )
        return out

    if len(best) > 1:
        out.update(
            status="tied",
            tied=tuple(candidates[index] for index in best),
            reason=(f"the hints leave {len(best)} candidates tied at summed "
                    f"score {top}"),
        )
        return out

    out.update(
        status="settled",
        value=candidates[best[0]],
        reason=(f"one candidate has the strictly largest summed score "
                f"{top}, margin {margin}"),
    )
    return out


def settle_text(figures: Dict[str, object]) -> str:
    """One readable line for the result of :func:`settle_tie`."""
    status = figures["status"]
    head = f"tie hints: {status}"
    if status in ("settled", "unique"):
        return f"{head} -- {figures['value']}, {figures['reason']}"
    return f"{head} -- refused: {figures['reason']}"
