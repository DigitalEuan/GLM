"""``glm_universal.reasoning.lorentzian_holes`` -- the lift and evidence space
on Leech-level address ties and the other 22 deep-hole types.

*Created 30 December 2026 (T18: the last line left open by
``studies/LORENTZIAN_LIFT_STUDY.md`` section 7, ``studies/LORENTZIAN_EVIDENCE_STUDY.md``
section 8 and ``WORK.yaml`` item ``lorentzian-rest``).*

Why this module exists
----------------------
The lift (``lorentzian_lift``) was proved for any finite set of points and
the evidence space (``lorentzian_evidence``) for any weighted cues.  Two
lines were left unmeasured.  One is the Leech-level nearest-point tie of
``reasoning/tie_break.py``, where the tied points are Leech lattice points
rather than Golay codewords.  The other is the 22 deep-hole types that are
not ``A_1^24``, the type of every Golay tie.

This module is cold.  It changes no rule and no stored measurement.  It
writes the certificate and the type figures so both lines are explicit and
checked.

Leech-level address ties
------------------------
For a rational 24-vector ``x``, the nearest Leech points are the members of
its tie class under ``tie_break.tie_class``.  With the lift ``L(x)`` and the
root ``r_p = L(p) - w`` of each nearest point ``p``, the key identity

    ``<L(x), r_p> = 1 - |x - p|^2 / 2``

holds exactly in the raw Leech scale.  Because every member of the tie class
has the same squared distance from ``x``, every tied root has the same
Lorentzian score.  ``address_tie_certificate`` computes that score and the
exact tie class; it does not pick a winner, because a tie carries no
information that chooses one member.  ``address_evidence`` gives the weighted
consensus, dispersion, evidence vector and norm on any set of Leech points,
so the evidence identities are checked on the tie class itself.

Deep-hole types
---------------
A deep hole has its nearest Leech points at covering radius squared 2.  They
form the extended Dynkin diagram of one of the 23 Niemeier root systems
derived in ``niemeier``; ``A_1^24`` is the Golay tie type and the other 22
are the remaining types.  For a type with ``k`` components and Coxeter
number ``h``, the marked-barycentre identity of ``deep_holes.hole_diagram``
gives each component marks whose sum is ``h``, with the hole centre as the
marked barycentre.  Taking the marks as the cue weights therefore gives
total weight ``W = k h``, consensus at the hole centre, and dispersion
``D = 2 W`` because every vertex is at squared distance 2 from the centre.
The evidence norm is then ``-W D = -2 W^2``.  ``type_evidence`` reports these
figures for every type from the derived catalogue alone.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from . import lorentzian_evidence as le
from . import lorentzian_lift as ll
from . import niemeier
from . import tie_break as tb

__all__ = [
    "GOLAY_TYPE", "DEEP_HOLE_TYPES", "OTHER_TYPES",
    "address_tie_certificate", "address_evidence", "type_evidence",
]

F = Fraction

#: The one deep-hole type that every Golay tie exhibits.
GOLAY_TYPE: str = "A_1^24"

#: All 23 deep-hole types, derived by ``niemeier``.
DEEP_HOLE_TYPES: Tuple[str, ...] = tuple(
    name for name, _rank, _h in niemeier.NIEMEIER_ROOT_SYSTEMS)

#: The other 22 deep-hole types.
OTHER_TYPES: Tuple[str, ...] = tuple(
    name for name in DEEP_HOLE_TYPES if name != GOLAY_TYPE)

#: The covering radius squared of the Leech lattice in the package scale.
COVERING_RADIUS2: Fraction = F(2)


def address_tie_certificate(vector: Sequence,
                            cap: int = 4096) -> Dict[str, object]:
    """The lifted reading of a Leech-level address tie.

    Returns the tie size, the exact nearest points when the class is no
    larger than ``cap``, the common Lorentzian score ``1 - |x - p|^2 / 2``,
    and the checks that every tied root has norm 2 and equal score and that
    the lift of the carrier is null.  A class above ``cap`` is reported as a
    tie with ``listed`` False and no candidates; it is never truncated.
    """
    values = tuple(F(v) for v in vector)
    if len(values) != 24:
        raise ValueError("address tie: a Leech vector has 24 coordinates")
    record = tb.tie_record(values)
    size = int(record["size"])
    raw_distance2 = F(record["distance2"])
    distance2 = raw_distance2 / ll.SCALE
    score = 1 - distance2 / 2
    lx = ll.lift(values)
    out: Dict[str, object] = {
        "status": "unique" if size == 1 else "tied",
        "size": size,
        "distance2_raw": raw_distance2,
        "distance2": distance2,
        "score": score,
        "lift_null": ll.inner(lx, lx) == 0,
    }
    if size > cap:
        out.update(listed=False, candidates=None, scores=None,
                   equal_scores=None, score_matches_distance=None,
                   roots_norm_two=None)
        return out
    candidates = tuple(tb.tie_class(values, cap=cap))
    roots = tuple(ll.root(point) for point in candidates)
    scores = tuple(ll.inner(lx, root) for root in roots)
    out.update(
        listed=True,
        candidates=candidates,
        scores=scores,
        equal_scores=len(set(scores)) == 1,
        score_matches_distance=all(s == score for s in scores),
        roots_norm_two=all(ll.inner(root, root) == 2 for root in roots),
    )
    return out


def address_evidence(points: Sequence[Sequence],
                     weights: Optional[Sequence] = None
                     ) -> Dict[str, object]:
    """The evidence space on a weighted set of Leech points (raw scale).

    Returns the exact weight, consensus, dispersion, evidence vector, norm
    and the two evidence identities ``V = W L(xbar) + (D / 2) w`` and
    ``<V, V> = -W D``.  The points use the raw Leech scale of
    ``lorentzian_lift`` (true norm is raw norm / 8).
    """
    pts = tuple(tuple(F(v) for v in point) for point in points)
    if not pts or any(len(point) != 24 for point in pts):
        raise ValueError("address evidence: each point has 24 coordinates "
                         "and at least one point is needed")
    if weights is None:
        ws = [F(1)] * len(pts)
    else:
        ws = [F(w) for w in weights]
        if len(ws) != len(pts):
            raise ValueError("address evidence: one weight per point")
    cues = tuple(zip(pts, ws))
    W = le.weight(cues)
    consensus = le.consensus(cues)
    D = le.dispersion(cues, scale=ll.SCALE)
    V = le.evidence(cues, scale=ll.SCALE)
    norm = le.inner(V, V, scale=ll.SCALE)
    return {
        "count": len(pts),
        "weight": W,
        "consensus": consensus,
        "dispersion": D,
        "evidence": V,
        "norm": norm,
        "decomposition_holds": le.decomposition_holds(cues, scale=ll.SCALE),
        "norm_equals_minus_wd": norm == -W * D,
        "cues": cues,
    }


def type_evidence(root_system: str) -> Dict[str, object]:
    """The evidence-space figures of any deep hole of one Niemeier type.

    The cues are the nearest lattice points weighted by the affine marks of
    their component.  Each component's marks sum to the Coxeter number
    ``h``, so ``k`` components give total weight ``W = k h``; every vertex is
    at squared distance 2 from the centre, so ``D = 2 W`` and the norm is
    ``-2 W^2``.  The vertex count is the extended diagram node count
    ``24 + k``.  The Leech lattice's rootless entry and unknown names are
    refused because neither is the type of a deep hole.
    """
    if (root_system == niemeier.LEECH_ROOT_SYSTEM
            or root_system not in niemeier.NIEMIER_BY_NAME):
        raise ValueError(f"type evidence: {root_system!r} is not one of the "
                         "23 deep-hole types")
    summary = niemeier.root_system_summary(root_system)
    if summary["is_leech"] or summary["rank"] != niemeier.DIMENSION:
        raise ValueError(f"type evidence: {root_system!r} is not a rank-24 "
                         "deep-hole type")
    components = summary["components"]
    if not isinstance(components, tuple):
        raise ValueError("type evidence: the catalogue gave no components")
    k = sum(mult for _letter, _rank, mult in components)
    h = int(summary["coxeter_number"])
    vertices = int(summary["extended_diagram_nodes"])
    W = F(k * h)
    D = COVERING_RADIUS2 * W
    return {
        "type": root_system,
        "components": components,
        "rank": int(summary["rank"]),
        "coxeter_number": h,
        "component_count": k,
        "vertices": vertices,
        "roots": int(summary["n_roots"]),
        "mark_sum_per_component": h,
        "weight": W,
        "dispersion": D,
        "norm": -W * D,
        "covering_radius2": COVERING_RADIUS2,
    }
