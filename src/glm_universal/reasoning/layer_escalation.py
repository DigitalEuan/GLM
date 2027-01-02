"""``glm_universal.reasoning.layer_escalation`` -- the layer-escalation instrument.

`BUILD_ORDER.md` #4 asks for layer escalation as a derivation instrument: derive
the first layer where a claim separates two carriers, or prove that no layer
separates them at any resolution, with exact facet attribution
(``GLM.Facets.pythagoras``).

The claim is that two carriers are different.  The five cumulative layers of
:mod:`glm_universal.reasoning.dimension_layers` are walked in order and each
reports its exact measure; the first non-zero measure names the layer that
separates the claim.  If every measure is zero, the rational distance is zero,
so the carriers are equal and every layer -- being a function of the carrier --
agrees; the instrument returns that proof rather than guessing a layer.

The squared Griess distance is split across the six facets by
:func:`glm_universal.reasoning.facets.facet_distance_breakdown`.  The six parts
sum to the whole :func:`glm_universal.reasoning.metric.distance2` exactly and
the sum is checked on every call; the facets with a non-zero part carry the
difference.  Every value is an integer or a :class:`~fractions.Fraction` (D7);
the layer walk and the facet split are the existing definitions (D21).

*Created 15 December 2026 (Phase 293; ``BUILD_ORDER.md`` #4 -- the
layer-escalation instrument).*

*Last altered 15 December 2026 (Phase 294, ``BUILD_ORDER.md`` #4: the
separation result names its Lean certificate from
:mod:`reasoning.derivation_certificates`, and the proof cites the new
theorems of ``RequestProject.GLM.Derivation.LayerEscalation``).*

*Last altered 27 December 2026 (T8, Stage 1 batch 5: the refinement law
``refinement_law`` certifies that on the cumulative stack the layers that
measure zero form a prefix and the layers that separate form a suffix; its
tests sit in ``test_layer_escalation.py``).*

*Last altered 27 December 2026 (T8, Stage 1 batch 6: the top-layer law
``top_layer_law`` certifies that the rational layer measures the whole squared
distance and that the Griess and universal layers report the same measure,
which is the rational measure plus the non-negative Griess semantic part; its
tests sit in ``test_layer_escalation.py``).*

*Last altered 28 December 2026 (T12: three Lean citations corrected to their
namespaces ``GLM.Derivation`` and ``GLM.Info``).*
"""

from __future__ import annotations

import re
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from ..data_objects import physics as do_physics
from . import dimension_layers, facets, metric
from . import tasks as _tasks
from .derivation_certificates import certificate_for as _certificate_for

__all__ = [
    "LAYER_NAMES",
    "BAR",
    "SEPARATION_CASES",
    "carrier_of_coordinate",
    "resolve_carrier",
    "separation",
    "refinement_law",
    "top_layer_law",
    "layer_escalation_report",
    "parse_operands",
    "layer_text",
]


#: The five cumulative layers, lowest to highest, from the stack itself.
LAYER_NAMES: Tuple[str, ...] = tuple(layer.name
                                     for layer in dimension_layers.LAYERS)

#: The declared pass mark: at least 9 of the 10 declared cases exact, with 0
#: wrong.  Fixed before the instrument was run (D13).
BAR = 9


def carrier_of_coordinate(index: Optional[int] = None,
                          value: int = 1) -> Tuple[Fraction, ...]:
    """A 24-coordinate carrier with one exact coordinate set."""
    coords: List[Fraction] = [Fraction(0)] * metric.DIM
    if index is not None:
        coords[int(index)] = Fraction(value)
    return tuple(coords)


#: ``(id, left, right, first_layer, carrying_facets, whole)``.  A carrier spec
#: is a physics quantity name, ``(index, value)`` for one non-zero coordinate,
#: or ``None`` for the zero carrier.  Declared before measurement (D13).
SEPARATION_CASES: Tuple[Tuple[str, object, object, Optional[str],
                              Tuple[str, ...], Fraction], ...] = (
    ("energy-torque", "energy", "torque", "substrate",
     ("dimension", "tensor_rank", "nominal_kind"), Fraction(3, 8)),
    ("equal-carrier", (0, 1), (0, 1), None, (), Fraction(0)),
    ("single-coordinate", None, (0, 1), "substrate", ("dimension",),
     Fraction(1, 8)),
    ("double-coordinate-0", None, (0, 2), "integer", ("dimension",),
     Fraction(1, 2)),
    ("double-coordinate-7", None, (7, 2), "rational", ("dimension",),
     Fraction(1, 2)),
    ("double-coordinate-17", None, (17, 2), "rational", ("scale",),
     Fraction(1, 2)),
    ("double-coordinate-18", None, (18, 2), "rational", ("tensor_rank",),
     Fraction(1, 2)),
    ("double-coordinate-19", None, (19, 2), "rational", ("context",),
     Fraction(1, 2)),
    ("double-coordinate-22", None, (22, 2), "rational", ("nominal_kind",),
     Fraction(1, 2)),
    ("double-coordinate-23", None, (23, 2), "rational", ("domain",),
     Fraction(1, 2)),
)


def _carrier_for(spec: object) -> Tuple[Fraction, ...]:
    if spec is None:
        return carrier_of_coordinate()
    if isinstance(spec, str):
        return _tasks._carrier_of(spec)
    index, value = spec                      # type: ignore[misc]
    return carrier_of_coordinate(int(index), int(value))


def separation(left: Sequence, right: Sequence) -> Dict[str, object]:
    """The first layer separating two carriers, or the proof that none does.

    Walks :data:`glm_universal.reasoning.dimension_layers.LAYERS` through
    :func:`dimension_layers.escalate` (one definition, D21).  The first
    non-zero measure is the separating layer.  When every layer measures zero
    the carriers are equal (rational distance zero) and every layer, as a
    function of the carrier, agrees, so no layer at any resolution separates
    them.  The exact six-facet breakdown is checked against the whole squared
    distance by ``GLM.Facets.pythagoras``.
    """
    a = metric.as_exact_vector(left)
    b = metric.as_exact_vector(right)
    walked = dimension_layers.escalate(a, b)
    views: List[Dict[str, object]] = []
    first: Optional[str] = None
    first_measure = Fraction(0)
    for name, _view_a, _view_b, measure in walked["all_views"]:
        value = Fraction(measure)
        views.append({"layer": name, "measure": value})
        if first is None and value != 0:
            first, first_measure = name, value
    whole = metric.distance2(a, b)
    if first is None:
        if whole != 0:                       # pragma: no cover - layer gap
            raise AssertionError(
                "layer_escalation: every layer measured zero but "
                f"distance2 is {whole}")
        proof = (
            "all five layers measure 0 and distance2 = 0, so the carriers "
            "are equal; every layer's view is a function of the carrier, so "
            "no layer at any resolution separates them "
            "(GLM.Derivation.no_layer_separates_of_eq; "
            "GLM.Info.indist_of_carrier_eq)")
    else:
        proof = (
            f"every layer below {first} measures 0 and {first} measures "
            f"{first_measure}, so {first} is the first layer that separates "
            "the claim "
            "(GLM.Derivation.facet_separates_of_ne)")
    parts = facets.facet_distance_breakdown(a, b)
    facet_sum = sum(parts.values(), Fraction(0))
    if facet_sum != whole:                   # pragma: no cover - facet gap
        raise AssertionError(
            "layer_escalation: the facet parts sum to "
            f"{facet_sum}, not the whole {whole} (GLM.Facets.pythagoras)")
    carrying = [name for name, value in parts.items() if value != 0]
    cert = _certificate_for("layer escalation")
    return {
        "views": views,
        "layer_measures": {name: value for name, value in
                           ((row["layer"], row["measure"]) for row in views)},
        "first_layer": first,
        "first_measure": first_measure,
        "separated": first is not None,
        "proof": proof,
        "facets": parts,
        "carrying": carrying,
        "facet_sum": facet_sum,
        "whole": whole,
        "pythagoras_holds": facet_sum == whole,
        "certificate": cert.as_dict() if cert is not None else None,
    }


def refinement_law(left: Sequence, right: Sequence) -> Dict[str, object]:
    """The refinement law for two carriers, certified on the layer walk.

    The five layers are cumulative: each view holds what the layer below saw,
    and each measure is zero only when every reading in the view agrees.  So
    the layers that measure zero form a prefix of :data:`LAYER_NAMES` and the
    layers that separate form a suffix of it.  The law is checked by walking
    :func:`dimension_layers.escalate` and reading the measures in order.  The
    certificate states the measures and the shape they take for this pair.
    """
    a = metric.as_exact_vector(left)
    b = metric.as_exact_vector(right)
    walked = dimension_layers.escalate(a, b)
    measures: List[Tuple[str, Fraction]] = []
    for name, _view_a, _view_b, measure in walked["all_views"]:
        measures.append((name, Fraction(measure)))
    seen_nonzero = False
    holds = True
    for _name, value in measures:
        if value != 0:
            seen_nonzero = True
        elif seen_nonzero:
            holds = False
    zero_layers = tuple(name for name, value in measures if value == 0)
    separating_layers = tuple(name for name, value in measures if value != 0)
    first = separating_layers[0] if separating_layers else None
    values = ", ".join(f"{name} {value}" for name, value in measures)
    if first is None:
        shape = ("all five layers measure 0, so the prefix is the whole "
                 "stack and the carriers are equal")
    else:
        at = LAYER_NAMES.index(first)
        below = ", ".join(LAYER_NAMES[:at]) or "none"
        above = ", ".join(LAYER_NAMES[at:])
        shape = (f"the layers below {first} ({below}) measure 0 and "
                 f"{first} measures {measures[at][1]}, so {first} and every "
                 f"layer above it ({above}) separate")
    certificate = (
        "the five layers are cumulative, so the layers that measure zero "
        "form a prefix of the stack and the layers that separate form a "
        f"suffix of it: {values}; {shape}")
    return {
        "measures": {name: value for name, value in measures},
        "zero_layers": zero_layers,
        "separating_layers": separating_layers,
        "first_layer": first,
        "holds": holds,
        "certificate": certificate,
    }


def top_layer_law(left: Sequence, right: Sequence) -> Dict[str, object]:
    """The top-layer law for two carriers, certified on the layer walk.

    The rational layer's view holds the carrier and measures
    :func:`metric.distance2`, which is the whole squared distance.  The
    Griess and universal views hold the same carrier and the same algebra
    element, so they report one and the same measure: the whole squared
    distance plus the Griess semantic part, which is non-negative.  The law
    reads the measures from :func:`dimension_layers.escalate` and states the
    three facts for this pair.
    """
    a = metric.as_exact_vector(left)
    b = metric.as_exact_vector(right)
    walked = dimension_layers.escalate(a, b)
    measures: Dict[str, Fraction] = {}
    views: Dict[str, Tuple[Dict[str, object], Dict[str, object]]] = {}
    for name, view_a, view_b, measure in walked["all_views"]:
        measures[name] = Fraction(measure)
        views[name] = (view_a, view_b)
    whole = metric.distance2(a, b)
    semantic = dimension_layers.griess_semantic_component(*views["griess"])
    rational_equals_whole = measures["rational"] == whole
    top_layers_agree = measures["griess"] == measures["universal"]
    spread = measures["griess"] - measures["rational"]
    holds = rational_equals_whole and top_layers_agree and spread >= 0
    values = ", ".join(f"{name} {value}" for name, value in
                       measures.items())
    certificate = (
        "the rational layer measures the whole squared distance "
        f"{whole} and the Griess and universal layers report one and the "
        "same measure, which is the rational measure plus the non-negative "
        f"Griess semantic part {semantic}; measures {values}")
    return {
        "measures": measures,
        "whole": whole,
        "semantic": semantic,
        "spread": spread,
        "rational_equals_whole": rational_equals_whole,
        "top_layers_agree": top_layers_agree,
        "holds": holds,
        "certificate": certificate,
    }


def layer_escalation_report() -> Dict[str, object]:
    """The declared benchmark, measured with the instrument itself."""
    rows = []
    for cid, left, right, want_layer, want_carrying, want_whole \
            in SEPARATION_CASES:
        got = separation(_carrier_for(left), _carrier_for(right))
        ok = (got["first_layer"] == want_layer
              and tuple(got["carrying"]) == want_carrying
              and got["whole"] == want_whole
              and got["pythagoras_holds"])
        rows.append({
            "id": cid,
            "first_layer": got["first_layer"],
            "carrying": got["carrying"],
            "whole": str(got["whole"]),
            "declared": ok,
        })
    answered = sum(1 for row in rows if row["declared"])
    wrong = len(rows) - answered
    return {
        "cases": len(rows),
        "answered": answered,
        "wrong": wrong,
        "bar": BAR,
        "bar_met": answered >= BAR and wrong == 0,
        "rows": tuple(rows),
        "checks_hold": answered == len(rows),
        "layers": LAYER_NAMES,
        "never_above_rational": all(row["first_layer"] in
                                    ("substrate", "integer", "rational", None)
                                    for row in rows),
    }


def resolve_carrier(token: str) -> Tuple[Fraction, ...]:
    """A physics quantity name or a bracketed 24-coordinate carrier."""
    text = token.strip()
    if text.startswith("[") and text.endswith("]"):
        try:
            values = [Fraction(part) for part in
                      text[1:-1].replace(",", " ").split()]
        except (ValueError, ZeroDivisionError):
            raise ValueError(
                "a bracketed carrier holds 24 exact rational coordinates"
            ) from None
        return metric.as_exact_vector(values)
    try:
        do_physics.quantity_by_name(text)
    except KeyError:
        raise ValueError(
            f"no physics quantity or bracketed carrier named {text!r}"
        ) from None
    return _tasks._carrier_of(text)


def parse_operands(arg: str) -> Tuple[str, str]:
    """Split ``A ; B``, ``A, B`` or two bracket groups into two operands."""
    text = arg.strip()
    if not text:
        raise ValueError("write two carriers: physics names or bracketed "
                         "exact coordinates")
    if ";" in text:
        left, right = text.split(";", 1)
    elif text.startswith("[") and text.count("[") == 2:
        groups = re.findall(r"\[[^\]]*\]", text)
        if len(groups) != 2:
            raise ValueError("write two bracketed carriers")
        left, right = groups
    elif "," in text and not text.startswith("["):
        left, right = text.split(",", 1)
    else:
        parts = text.split()
        if len(parts) != 2:
            raise ValueError("write two carriers: NAME NAME, NAME, NAME or "
                             "[COORDS] ; [COORDS]")
        left, right = parts
    if not left.strip() or not right.strip():
        raise ValueError("both carriers are needed")
    return left.strip(), right.strip()


def layer_text(arg: str) -> Tuple[bool, str, Dict[str, object]]:
    """``tool layer escalation`` -- the instrument's one text surface."""
    try:
        left_text, right_text = parse_operands(arg)
        left, right = resolve_carrier(left_text), resolve_carrier(right_text)
        got = separation(left, right)
    except (ValueError, TypeError) as error:
        return False, f"refused: {error}", {}
    measures = ", ".join(f"{name} {measure}" for name, measure in
                         ((row["layer"], row["measure"])
                          for row in got["views"]))
    plan_parts = ", ".join(f"{name} {value}" for name, value
                           in got["facets"].items())
    carrying = ", ".join(got["carrying"]) or "no facet"
    if got["separated"]:
        text = (f"layer escalation: the claim separates at "
                f"{got['first_layer']} (measure {got['first_measure']}); "
                f"layer measures {measures}; facets {plan_parts}; "
                f"carrying the difference: {carrying}; facet sum "
                f"{got['facet_sum']} = whole {got['whole']}; "
                f"proof: {got['proof']}")
    else:
        text = (f"layer escalation: no layer separates these carriers at any "
                f"resolution; layer measures {measures}; facets "
                f"{plan_parts}; facet sum 0 = whole 0; "
                f"proof: {got['proof']}")
    figures = {
        "first_layer": got["first_layer"] or "none",
        "separated": got["separated"],
        "layers": len(got["views"]),
        "whole": str(got["whole"]),
        "facet_sum": str(got["facet_sum"]),
        "pythagoras_holds": got["pythagoras_holds"],
        "carrying": ", ".join(got["carrying"]),
    }
    return True, text, figures
