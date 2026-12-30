"""``glm_universal.reasoning.lorentzian_hole_geometry`` -- the lift on the
actual geometry of all 23 deep-hole types.

*Created 30 December 2026 (T20: the follow-up from the ``lorentzian-rest``
brainstorm, recorded in ``WORK.yaml`` item ``lorentzian-rest``).*

Why this module exists
----------------------
``lorentzian_holes.type_evidence`` gets the evidence figures of a deep-hole
type from the derived Niemeier catalogue alone: ``k`` components with Coxeter
number ``h`` give vertex count ``24 + k``, weight ``W = k h``, dispersion
``D = 2 W`` and norm ``-2 W^2``.  Those figures are consistent with the
catalogue, but no actual hole geometry is tested except the Golay
``A_1^24`` hole.

This module reads the actual stored geometry of all 23 types and checks it.
The stored measurements already hold a certified centre and vertex set for
every type: the first round's ``deep_hole_classifier`` carries 10 types, the
``hole_census`` carries 10 more, and ``patience_census`` carries the last 3.
Nothing here builds a hole, changes a rule or writes a stored measurement.

What is checked on the actual geometry
--------------------------------------
For each type the module takes the stored centre ``c`` and vertex set
``V``:

* every vertex is a Leech lattice point at the covering radius, raw squared
  distance ``16`` (true squared distance ``2``) from ``c``;
* the distance graph read off ``V`` is the certified extended Dynkin
  diagram of the named type, and each component's marks are solved from the
  actual edges, sum to the Coxeter number ``h`` and have the hole centre as
  their barycentre;
* with the marks as cue weights, the evidence space on the actual vertices
  has total weight ``W = k h``, consensus at ``c``, dispersion ``D = 2 W``
  and norm ``-W D = -2 W^2``, and its decomposition identity holds;
* the lift of the centre scores every nearest-point root with
  ``1 - 2 / 2 = 0``, and every root has norm ``2``;
* the actual figures equal the catalogue figures of
  ``lorentzian_holes.type_evidence``.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from ..substrate import leech2
from . import deep_hole_classifier as dhc
from . import deep_holes as dh
from . import hole_census as hc
from . import lorentzian_holes as lh
from . import lorentzian_lift as ll
from . import patience_census as pc

__all__ = ["SOURCES", "stored_geometry", "geometry_evidence", "geometry_report"]

F = Fraction

#: The three stored measurements that hold actual reference geometry.
SOURCES: Tuple[str, ...] = (
    "deep_hole_classifier", "hole_census", "patience_census")


def _add(records: Dict[str, Dict[str, object]], label: Optional[str],
         center, vertices, source: str) -> None:
    if not isinstance(label, str) or not label:
        return
    if label not in lh.DEEP_HOLE_TYPES:
        raise ValueError(f"hole geometry: {label!r} is not one of the 23 "
                         "deep-hole types")
    if label in records:
        raise ValueError(f"hole geometry: {label!r} appears in two sources")
    if center is None or len(center) != 24:
        raise ValueError(f"hole geometry: {label!r} has no 24-coordinate "
                         "centre")
    points: List[Tuple[int, ...]] = []
    for point in vertices or ():
        if len(point) != 24:
            raise ValueError(f"hole geometry: {label!r} has a vertex that "
                             "is not 24-dimensional")
        if any(F(x).denominator != 1 for x in point):
            raise ValueError(f"hole geometry: {label!r} has a non-integer "
                             "vertex coordinate")
        points.append(tuple(int(x) for x in point))
    if not points:
        raise ValueError(f"hole geometry: {label!r} has no stored vertices")
    records[label] = {
        "type": label,
        "source": source,
        "center": tuple(F(x) for x in center),
        "vertices": tuple(points),
    }


def _collect() -> Dict[str, Dict[str, object]]:
    records: Dict[str, Dict[str, object]] = {}

    classifier = dhc.measurements()
    if classifier is None:
        raise LookupError("hole geometry: deep_hole_classifier has no stored "
                          "measurement")
    for entry in classifier["table"]["entries"]:
        _add(records, entry.get("label"), entry.get("center"),
             entry.get("vertices"), SOURCES[0])

    census = hc.measurements()
    if census is None:
        raise LookupError("hole geometry: hole_census has no stored "
                          "measurement")
    for entry in census["census"]["entries"]:
        if entry.get("certified") and entry.get("type"):
            _add(records, entry["type"], entry.get("center"),
                 entry.get("vertices"), SOURCES[1])

    patience = pc.measurements()
    if patience is None:
        raise LookupError("hole geometry: patience_census has no stored "
                          "measurement")
    for entry in patience["entries"]:
        if entry.get("certified") and entry.get("type"):
            _add(records, entry["type"], entry.get("center"),
                 entry.get("vertices"), SOURCES[2])

    missing = [name for name in lh.DEEP_HOLE_TYPES if name not in records]
    if missing:
        raise LookupError("hole geometry: stored geometry is missing types: "
                          + ", ".join(missing))
    return {name: records[name] for name in lh.DEEP_HOLE_TYPES}


def stored_geometry(root_system: Optional[str] = None) -> Dict[str, object]:
    """The stored centre and vertex set of a deep-hole type, or of all 23.

    With no argument, returns a mapping from every deep-hole type name to
    its record.  A rootless or unknown name is refused by name.
    """
    records = _collect()
    if root_system is None:
        return records
    if root_system not in lh.DEEP_HOLE_TYPES:
        raise ValueError(f"hole geometry: {root_system!r} is not one of the "
                         "23 deep-hole types")
    return records[root_system]


def geometry_evidence(root_system: str) -> Dict[str, object]:
    """The lift and evidence space checked on the actual stored geometry.

    Returns the actual figures beside the catalogue figures and a boolean
    for each check; ``holds`` is true when every check holds.
    """
    reference = stored_geometry(root_system)
    centre = reference["center"]
    vertices = reference["vertices"]
    n = len(vertices)

    all_leech = all(leech2.in_leech(list(v)) for v in vertices)
    raw_expected = lh.COVERING_RADIUS2 * ll.SCALE
    raw_distances = {
        sum((F(v[i]) - centre[i]) ** 2 for i in range(24))
        for v in vertices}
    all_at_covering_radius = raw_distances == {raw_expected}

    diagram = dh.hole_diagram(vertices, center=centre)
    diagram_matches = diagram["root_system"] == root_system
    certified = bool(diagram["certified_complete"])

    weights: List[Fraction] = [F(0)] * n
    mark_sums: List[int] = []
    marks_solved = True
    for component in diagram["components"]:
        marks = component["marks"]
        members = component["members"]
        if marks is None or len(marks) != len(members):
            marks_solved = False
            continue
        mark_sums.append(sum(marks))
        for index, mark in zip(members, marks):
            weights[index] = F(mark)
    marks_solved = marks_solved and all(w > 0 for w in weights)
    h = diagram["coxeter_number"]
    marks_sum_to_coxeter = (marks_solved and bool(mark_sums)
                            and all(total == h for total in mark_sums))

    evidence = lh.address_evidence(vertices, weights)
    catalogue = lh.type_evidence(root_system)
    matches_catalogue = (
        evidence["weight"] == catalogue["weight"]
        and evidence["dispersion"] == catalogue["dispersion"]
        and evidence["norm"] == catalogue["norm"]
        and n == catalogue["vertices"]
        and diagram["component_count"] == catalogue["component_count"]
        and h == catalogue["coxeter_number"]
        and diagram["rank"] == catalogue["rank"])

    lx = ll.lift(centre)
    roots = tuple(ll.root(v) for v in vertices)
    scores = tuple(ll.inner(lx, root) for root in roots)
    expected_score = F(1) - lh.COVERING_RADIUS2 / 2
    scores_match = all(score == expected_score for score in scores)
    roots_norm_two = all(ll.inner(root, root) == 2 for root in roots)
    lift_null = ll.inner(lx, lx) == 0

    consensus_is_centre = evidence["consensus"] == centre
    holds = all((
        all_leech,
        all_at_covering_radius,
        diagram_matches,
        certified,
        marks_solved,
        marks_sum_to_coxeter,
        consensus_is_centre,
        bool(evidence["decomposition_holds"]),
        bool(evidence["norm_equals_minus_wd"]),
        scores_match,
        roots_norm_two,
        lift_null,
        matches_catalogue,
    ))
    return {
        "type": root_system,
        "source": reference["source"],
        "vertex_count": n,
        "component_count": int(diagram["component_count"]),
        "coxeter_number": int(h),
        "rank": int(diagram["rank"]),
        "mark_sums": tuple(mark_sums),
        "weight": evidence["weight"],
        "dispersion": evidence["dispersion"],
        "norm": evidence["norm"],
        "catalogue_weight": catalogue["weight"],
        "catalogue_dispersion": catalogue["dispersion"],
        "catalogue_norm": catalogue["norm"],
        "raw_distances": tuple(sorted(raw_distances)),
        "scores": tuple(sorted(set(scores))),
        "all_vertices_leech": all_leech,
        "all_at_covering_radius": all_at_covering_radius,
        "diagram_type_matches": diagram_matches,
        "certified_complete": certified,
        "marks_solved": marks_solved,
        "marks_sum_to_coxeter": marks_sum_to_coxeter,
        "consensus_is_centre": consensus_is_centre,
        "evidence_decomposition_holds": bool(evidence["decomposition_holds"]),
        "norm_equals_minus_wd": bool(evidence["norm_equals_minus_wd"]),
        "scores_match_covering_radius": scores_match,
        "roots_norm_two": roots_norm_two,
        "lift_null": lift_null,
        "matches_catalogue_figures": matches_catalogue,
        "holds": holds,
    }


def geometry_report() -> Dict[str, object]:
    """The actual geometry checked for every one of the 23 deep-hole types."""
    rows = tuple(geometry_evidence(name) for name in lh.DEEP_HOLE_TYPES)
    others = tuple(row for row in rows if row["type"] != lh.GOLAY_TYPE)
    counts = {
        source: sum(1 for row in rows if row["source"] == source)
        for source in SOURCES}
    return {
        "types": len(rows),
        "other_types": len(others),
        "all_hold": all(row["holds"] for row in rows),
        "other_types_hold": all(row["holds"] for row in others),
        "source_counts": counts,
        "rows": rows,
    }
