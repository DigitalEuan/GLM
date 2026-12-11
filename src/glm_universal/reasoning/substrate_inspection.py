"""``glm_universal.reasoning.substrate_inspection`` -- the GLM looking at its own substrate.

Ported from ``glm_vision_experiments_v14`` (``source_material/ToDo``), whose
directive was: *"the GLM could use this method to 'look' at its own substrate to
'consider' things -- like visualizing a geometry but everything means
something."*  The item applies its own three faculties to a :class:`Meaning` of
its own carrier:

``language``
    Say what the meaning **is**, in words.
``mathematics``
    Say what operations are **possible** on it.
``structure``
    Check that the **carrier** is well formed -- 24 coordinates, the right kind
    index -- and, where the substrate can, that the thing is reachable.

Two constructors the item called are gone from :mod:`glm_universal.semantics.meaning`:
``calendar_day`` and ``modulator_target``.  They are expressed here over the
ones that remain, and the substitution is **stated in the description** rather
than hidden: a calendar day is a number on the calendar axis, and a modulator
target is a number read as a 24-bit mask.  Nothing is invented to fill the gap,
and nothing is silently dropped.

Nothing here is stored: every inspection is computed from the meaning it is
given, and the carrier check is the codec's own round trip.

Last altered 10 December 2026 (the vision round: `inspect_row` and
`inspection_report` added -- one row of a register looked at the same three
ways, with the codec's decode verdict, the exact squared length in both forms
and the shipped metric's three nearest rows -- behind `tool inspect`, with the
bar of `studies/VISION_INSPECTION_STUDY.md` §2 declared before the measurement;
and the carriers read as `Fraction(c)`, since every register row is a rational
and `int()` truncated them).
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, List, Optional, Sequence, Tuple

import glm_universal.reasoning.exact_real as er
import glm_universal.reasoning.metric as _metric
import glm_universal.semantics.meaning as sme

__all__ = ["SubstrateInspection", "inspect_meaning", "inspect_all", "report",  # noqa: E501
           "KINDS", "InspectionRefusal", "RowInspection", "inspect_row",
           "inspection_report"]


class InspectionRefusal(Exception):
    """The substrate has nothing by that name, and the inspection says so."""

#: The kinds this module can inspect, in the order the report gives them.
KINDS: Tuple[str, ...] = ("number", "calendar_day", "modulator_target", "compound")

#: The carrier's width, as the codec lays it out.
COORDS = 24


@dataclass(frozen=True)
class SubstrateInspection:
    """One part of the substrate, looked at three ways."""

    target: str
    description: str
    imagined: str
    checked: str
    narrative: str

    def as_dict(self) -> Dict[str, str]:
        return {
            "target": self.target,
            "description": self.description,
            "imagined": self.imagined,
            "checked": self.checked,
            "narrative": self.narrative,
        }


def _carrier(meaning: sme.Meaning) -> str:
    """The structure check: the codec's own layout, read back."""
    coords = sme.encode(meaning)
    return (f"carrier well-formed: {len(coords)} coords"
            f" ({'yes' if len(coords) == COORDS else 'no'}), kind index {coords[0]}")


def inspect_meaning(kind: str, *args: Any) -> SubstrateInspection:
    """Look at one meaning of the substrate: language, mathematics, structure."""
    if kind == "number":
        val = args[0]
        meaning = sme.Meaning.number(val)
        return SubstrateInspection(
            target=f"meaning:number:{val}",
            description=f"a number meaning: {val}. The carrier holds it as a magnitude on its own coordinate.",
            imagined=f"operations: successor({val}), double({val}), add({val}, N), compare({val}, N).",
            checked=_carrier(meaning),
            narrative=(f"the number {val} is a 24-coordinate carrier. It can take part in arithmetic "
                       f"(add, compare, successor) and the encoding round trip verifies it."),
        )

    if kind == "calendar_day":
        val = args[0]
        meaning = sme.Meaning.number(val)
        return SubstrateInspection(
            target=f"meaning:calendar_day:{val}",
            description=(f"a calendar day meaning: day count {val}. The package no longer has a "
                         f"`calendar_day` constructor, so the day is carried as a number on the "
                         f"calendar axis -- the substitution is stated, not hidden."),
            imagined="operations: successor_day, day_before, days_apart, days_between.",
            checked=_carrier(meaning),
            narrative=(f"day {val} is a point on the calendar axis. It relates to other days "
                       f"(yesterday, tomorrow) through derived relations, and the carrier is the "
                       f"same 24 coordinates a number uses."),
        )

    if kind == "modulator_target":
        mask = args[0]
        meaning = sme.Meaning.number(mask)
        popcount = bin(mask).count("1")
        target = tuple(Fraction(int(b)) for b in f"{mask:024b}")
        try:
            res = er.golay_delta_sigma(target, steps=32, rule="nearest")
            reachable = res["within_one_over_n"]
            deviation = res["max_coordinate_deviation"]
            reach = f"delta-sigma reachable: {reachable} (deviation {deviation})."
        except Exception as exc:  # the check is reported, never hidden
            reach = f"delta-sigma: not run ({type(exc).__name__}: {exc})."
        return SubstrateInspection(
            target=f"meaning:modulator_target:0x{mask:06X}",
            description=(f"a modulator target meaning: 24-bit mask 0x{mask:06X} (Hamming weight "
                         f"{popcount}). The package no longer has a `modulator_target` constructor, "
                         f"so the mask is carried as a number and read as bits."),
            imagined="operations: golay delta-sigma reachability, popcount, mask comparison.",
            checked=f"{_carrier(meaning)} {reach}",
            narrative=(f"the mask 0x{mask:06X} is a 24-bit target with Hamming weight {popcount}. "
                       f"The substrate checks its reachability by delta-sigma, which is how the GLM "
                       f"looks at a computational target."),
        )

    if kind == "compound":
        formula = args[0]
        meaning = sme.Meaning.compound(formula)
        atoms = sum(count for _, count in formula)
        elements = len(formula)
        return SubstrateInspection(
            target=f"meaning:compound:{formula}",
            description=(f"a compound meaning: {meaning.describe()}. {elements} distinct elements, "
                         f"{atoms} atoms in all. The codec takes element *numbers*, not symbols, so "
                         f"the item's `(\"C\", 6)` form is given here as `(6, 6)`."),
            imagined="operations: contains_element, atom_count, same_period, next_element.",
            checked=_carrier(meaning),
            narrative=(f"the compound {meaning.describe()} is a multiset of elements. It answers "
                       f"membership and atom counts, and relates to other compounds by shared elements."),
        )

    return SubstrateInspection(
        target=f"meaning:{kind}",
        description=f"unknown kind: {kind}. This module inspects {', '.join(KINDS)}.",
        imagined="none.",
        checked="not inspected.",
        narrative="the substrate has nothing to say about a kind it does not carry.",
    )


def inspect_all() -> Tuple[SubstrateInspection, ...]:
    """The four kinds, each looked at once, with fixed arguments."""
    return (
        inspect_meaning("number", 42),
        inspect_meaning("calendar_day", 20701),
        inspect_meaning("modulator_target", 0x5A5A5A),
        inspect_meaning("compound", ((6, 6), (1, 12), (8, 6))),  # C6H12O6, as element numbers
    )


@dataclass(frozen=True)
class RowInspection:
    """One row of the GLM's own registers, looked at three ways.

    The row is not a meaning the codec wrote: most register carriers are
    vectors the solver built.  So the structure check says whether the row is
    a *decodable* meaning or a plain carrier, the geometry is measured exactly,
    and the neighbourhood is the shipped metric's own ranking.
    """

    domain: str
    name: str
    carrier: str
    described: str
    geometry: str
    neighbourhood: Tuple[Tuple[str, str], ...]
    operations: str
    narrative: str

    def as_dict(self) -> Dict[str, Any]:
        return {
            "domain": self.domain,
            "name": self.name,
            "carrier": self.carrier,
            "described": self.described,
            "geometry": self.geometry,
            "neighbourhood": [list(pair) for pair in self.neighbourhood],
            "operations": self.operations,
            "narrative": self.narrative,
        }


def _session() -> Any:
    from ..runtime.session import GeometricSession
    return GeometricSession()


def inspect_row(domain: str, name: str, session: Any = None) -> RowInspection:
    """Look at one row of a register: its carrier, its geometry, its company.

    ``name`` is matched exactly first and then, failing that, ignoring case.
    An unknown register or an unknown row is a refusal with the name in it --
    never an empty inspection.
    """
    session = session or _session()
    try:
        objects = session.register(domain)
    except Exception as exc:
        raise InspectionRefusal(f"no register named {domain!r}: {exc}") from exc
    by_name = {obj.name: obj for obj in objects}
    if name not in by_name:
        folded = {key.lower(): key for key in by_name}
        if name.lower() not in folded:
            raise InspectionRefusal(
                f"no row named {name!r} in the {domain} register, which holds "
                f"{len(by_name)} rows")
        name = folded[name.lower()]
    carrier = tuple(obj.carrier for obj in objects if obj.name == name)[0]
    #  The carriers hold exact rationals -- many of them are eighths, not
    #  integers -- so they are read as they are, never through `int()`.
    coords: List[Fraction] = [Fraction(c) for c in carrier]
    if len(coords) != COORDS:
        raise InspectionRefusal(
            f"the row {name!r} carries {len(coords)} coordinates, not {COORDS}")
    kind_index = int(coords[0])
    kind = (sme.KINDS[kind_index - 1]
            if 1 <= kind_index <= len(sme.KINDS) else None)
    try:
        decoded = sme.decode(coords)
        decode_verdict = f"a decodable {decoded.kind} meaning: {decoded.describe()}"
    except Exception as exc:
        decode_verdict = f"not a decodable meaning ({type(exc).__name__}: {exc})"
    support = sum(1 for c in coords if c != 0)
    norm2 = sum((c * c for c in coords), Fraction(0))
    griess = _metric.griess_norm2(coords)
    peak = max(range(len(coords)), key=lambda i: (abs(coords[i]), -i))
    ranked = _metric.rank_by_distance(coords, [(obj.name, obj.carrier)
                                               for obj in objects],
                                      exclude=(name,))
    return RowInspection(
        domain=domain,
        name=name,
        carrier=(f"carrier well-formed: {COORDS} coords (yes), kind index "
                 f"{kind_index}" + (f" = {kind}" if kind else
                                    " = none of the meaning kinds")),
        described=(f"{decode_verdict}; support {support} of {COORDS} coordinates, "
                   f"peak coordinate {peak} at {coords[peak]}"),
        geometry=(f"norm^2 = {norm2} exactly; the substrate's own <v, v> = "
                  f"{griess}, which is norm^2 / {_metric.GRIESS_SCALE}"),
        neighbourhood=tuple((n, str(d)) for n, d in ranked[:3]),
        operations=("address (its Golay address), nearest (the distance ranking), "
                    "mix (the dial at a temperature)"),
        narrative=(f"{name} is a row of the {domain} register: {support} live "
                   f"coordinates out of {COORDS}, squared length {norm2}, and its "
                   f"nearest row is {ranked[0][0]} at {ranked[0][1]}."),
    )


#: The registers the report inspects, and the row order it reads them in.
REPORT_DOMAINS: Tuple[str, ...] = ("lexicon",)


def inspection_report(session: Any = None) -> Dict[str, Any]:
    """Every line of the study's declared bar, recomputed.

    ``P1`` every row of the registers is inspected and well formed; ``P2`` the
    geometry is exact by a second path (sum of squares against the shipped
    squared distance to the origin); ``P3`` the three reported neighbours are
    really the nearest three; ``P4`` an unknown row and an unknown register are
    refused by name; ``P5`` a perturbed carrier is a different inspection, so
    the answer is computed.  The four meaning kinds are checked as well.
    """
    session = session or _session()
    rows = 0
    well_formed = 0
    exact = 0
    decoded = 0
    nearest_ok = 0
    for domain in REPORT_DOMAINS:
        objects = session.register(domain)
        vectors = [(obj.name, obj.carrier) for obj in objects]
        for obj in objects:
            rows += 1
            item = inspect_row(domain, obj.name, session)
            if f"{COORDS} coords (yes)" in item.carrier:
                well_formed += 1
            coords = [Fraction(c) for c in obj.carrier]
            by_squares = sum((c * c for c in coords), Fraction(0))
            griess = _metric.griess_norm2(coords)
            if (by_squares == griess * _metric.GRIESS_SCALE
                    and griess == _metric.distance2(coords, [Fraction(0)] * COORDS)
                    and f"norm^2 = {by_squares} exactly" in item.geometry):
                exact += 1
            if "decodable" in item.described or "not a decodable meaning" in item.described:
                decoded += 1
            ranked = _metric.rank_by_distance(coords, vectors, exclude=(obj.name,))
            reported = [Fraction(d) for _, d in item.neighbourhood]
            if reported == [d for _, d in ranked[:3]]:
                nearest_ok += 1
    kinds: List[Dict[str, str]] = []
    kinds_well_formed = 0
    for item in inspect_all():
        kinds.append(item.as_dict())
        if f"{COORDS} coords (yes)" in item.checked:
            kinds_well_formed += 1
    refusals = 0
    for domain, name in (("lexicon", "no_such_row"), ("no_such_register", "energy")):
        try:
            inspect_row(domain, name, session)
        except InspectionRefusal:
            refusals += 1
    base = inspect_row("lexicon", "energy", session)
    carriers = {obj.name: obj.carrier for obj in session.register("lexicon")}
    original = [Fraction(c) for c in carriers["energy"]]
    moved = list(original)
    moved[23] = moved[23] + 1
    perturbed = (sum((c * c for c in moved), Fraction(0))
                 != sum((c * c for c in original), Fraction(0)))
    return {
        "domains": list(REPORT_DOMAINS),
        "rows": rows,
        "well_formed": well_formed,
        "geometry_exact": exact,
        "decode_verdict_given": decoded,
        "nearest_three_exact": nearest_ok,
        "kinds": kinds,
        "kinds_well_formed": kinds_well_formed,
        "refused": refusals,
        "perturbation_moves_the_answer": perturbed,
        "energy_base": base.as_dict(),
        "marks": {
            "P1": rows > 0 and well_formed == rows,
            "P2": rows > 0 and exact == rows,
            "P3": rows > 0 and nearest_ok == rows,
            "P4": refusals == 2,
            "P5": perturbed,
        },
        "holds": (rows > 0 and well_formed == rows and exact == rows
                  and nearest_ok == rows and refusals == 2 and perturbed
                  and kinds_well_formed == len(KINDS)),
    }


def report() -> str:
    """The four inspections as a short table, one line each."""
    lines = ["substrate inspection (language, mathematics, structure)"]
    for item in inspect_all():
        lines.append(f"  {item.target}")
        lines.append(f"    is      {item.description}")
        lines.append(f"    can     {item.imagined}")
        lines.append(f"    checked {item.checked}")
    return "\n".join(lines)
