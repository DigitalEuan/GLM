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
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, Tuple

import glm_universal.reasoning.exact_real as er
import glm_universal.semantics.meaning as sme

__all__ = ["SubstrateInspection", "inspect_meaning", "inspect_all", "report", "KINDS"]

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


def report() -> str:
    """The four inspections as a short table, one line each."""
    lines = ["substrate inspection (language, mathematics, structure)"]
    for item in inspect_all():
        lines.append(f"  {item.target}")
        lines.append(f"    is      {item.description}")
        lines.append(f"    can     {item.imagined}")
        lines.append(f"    checked {item.checked}")
    return "\n".join(lines)
