"""``glm_universal.reasoning.external_truth`` -- the machine's values beside the world's.

Why this exists
---------------
Every check the tree had until now compares the machine with itself: a
register against a register, a figure against the code that printed it.  That
establishes that the tree is consistent, not that it is right.  This module is
the small external layer the roadmap's P5 asks for: a declared ledger of facts
with an authoritative definition or a stable reference value, each carrying
its source, the day it was read, its unit, and whether it is a definition, a
measurement or a derived value.

It reads.  It writes nothing, and opens no file for writing (D22's spirit at
the world's edge: a fact enters the tree through the intake, not through a
check).

What it compares, and what it does not
-------------------------------------
* **SI.** The seven defining constants of the 2019 SI: the exact value, and
  the dimension of the unit it is stated in, against
  ``semantics.reference.SI_DEFINING_CONSTANTS``.  A defining constant is a
  *definition*, so its value has no uncertainty and any difference is a
  disagreement, not a measurement error.
* **Chemistry.** The 30 standard atomic weights the tree transcribes in
  ``reasoning.intervals.IUPAC_WEIGHTS``, against the chemistry register's
  ``atomic_weight_u``.  The register digit is consistent when it lies inside
  the standard interval the table gives, or inside the interval its own stated
  precision allows.  A standard that is an interval is *source-dependent*: the
  weight of the element depends on the material, so there is no single value
  to support.
* **Physics.** Four declared identities, combined over the physics register's
  own exponent vectors, against the SI derived unit each identity must
  produce.  ``semantics.reference`` exports no product of two vectors, so the
  sum of exponents is done here, over the vectors the register exports; no
  vector is restated (D21).

The four classes are the roadmap's own, and every record lands in exactly one.
A register value with no record at all is the fourth class too, and the module
counts those separately, because they are not records: nothing external was
declared for them.

No float is built anywhere (D7): every value is a :class:`fractions.Fraction`
and every interval is the package's own :class:`reasoning.intervals.Interval`.

*Created 11 December 2026 (the roadmap round, P5: the marks of
``studies/EXTERNAL_TRUTH_STUDY.md`` §2 were declared before this module was
written).  Last altered 11 December 2026 (the census line names how many of
the supported atomic weights rest on the register's own stated precision).*
"""

from __future__ import annotations

import json
from dataclasses import dataclass, field
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Tuple

from ..integrity import file_digest
from ..semantics import reference as _reference
from ..semantics.meaning import dimension_string
from . import intervals as _intervals
from .derivation_planner import render
from .intervals import IUPAC_WEIGHTS, Interval, standard_interval

__all__ = [
    "READ_DATE", "SOURCES", "CLASSES", "SUPPORTED", "UNVALIDATED",
    "INCONSISTENT", "SOURCE_DEPENDENT", "SI_LEDGER", "PHYSICS_LEDGER",
    "FILES_READ", "records", "report", "summary", "about", "say",
    "render_report", "unvalidated_text",
]


#: The day every record was read.  One date, so a reader can tell the age of
#: the whole ledger at a glance (D17).
READ_DATE = "11 December 2026"

#: The letters a question may put before the quantity it names, stripped
#: before a lookup: "what is the atomic weight of iron" names Iron.
_LEAD_INS: Tuple[str, ...] = ("what is the", "what's the", "what is", "the",
                             "standard", "atomic weight of", "weight of")


#: Where each external side comes from, in one place.
SOURCES: Dict[str, str] = {
    "SI": ("BIPM, The International System of Units (SI), 9th edition (2019), "
           "§2.2 and Table 1, and CGPM Resolution 1 (2018); read at "
           "bipm.org/en/measurement-units/si-defining-constants on "
           "11 December 2026"),
    "chemistry": ("CIAAW/IUPAC, Standard Atomic Weights 2021 (IUPAC Technical "
                  "Report, Pure Appl. Chem. 2022, doi:10.1515/pac-2019-0603), "
                  "checked against ciaaw.org/atomic-weights.htm (the 2024 table; "
                  "these 30 rows are unchanged) on 11 December 2026; the digits "
                  "are the tree's own transcription in "
                  "reasoning.intervals.IUPAC_WEIGHTS"),
    "physics": ("BIPM, The International System of Units (SI), 9th edition "
                "(2019), §2.3.4 -- the SI derived units N, J, Pa and m/s"),
}

#: The four classes of the roadmap's discrepancy report.
SUPPORTED = "externally supported and internally consistent"
UNVALIDATED = "internally consistent but externally unvalidated"
INCONSISTENT = "internally inconsistent"
SOURCE_DEPENDENT = "externally disputed or source-dependent"
CLASSES: Tuple[str, ...] = (SUPPORTED, UNVALIDATED, INCONSISTENT, SOURCE_DEPENDENT)

#: The ten axes of the exponent vector, in the order the register and
#: ``semantics.meaning`` both use.
AXES = ("L", "M", "T", "I", "H", "N", "J", "A", "S", "B")


def _vector(*values: Any) -> Tuple[Fraction, ...]:
    """Ten exact exponents, in the shared order."""
    if len(values) != len(AXES):
        raise ValueError(f"a dimension vector has {len(AXES)} axes, got {len(values)}")
    return tuple(Fraction(value) for value in values)


#: The seven defining constants: the key in ``SI_DEFINING_CONSTANTS``, the
#: brochure's exact value, the unit it is stated in, and the dimension that
#: unit has over the ten axes.  The value of ``K_cd`` is lm/W, and this package
#: puts the steradian on the ``S`` axis, as its own unit strings do.
SI_LEDGER: Tuple[Tuple[str, Fraction, str, Tuple[Fraction, ...]], ...] = (
    ("speed_of_light", Fraction(299792458), "m/s", _vector(1, 0, -1, 0, 0, 0, 0, 0, 0, 0)),
    ("planck_constant", Fraction(662607015, 10 ** 42), "J s",
     _vector(2, 1, -1, 0, 0, 0, 0, 0, 0, 0)),
    ("elementary_charge", Fraction(1602176634, 10 ** 28), "C",
     _vector(0, 0, 1, 1, 0, 0, 0, 0, 0, 0)),
    ("boltzmann_constant", Fraction(1380649, 10 ** 29), "J/K",
     _vector(2, 1, -2, 0, -1, 0, 0, 0, 0, 0)),
    ("avogadro_constant", Fraction(602214076 * 10 ** 15), "1/mol",
     _vector(0, 0, 0, 0, 0, -1, 0, 0, 0, 0)),
    ("caesium_hyperfine_frequency", Fraction(9192631770), "Hz",
     _vector(0, 0, -1, 0, 0, 0, 0, 0, 0, 0)),
    ("luminous_efficacy_540thz", Fraction(683), "lm/W",
     _vector(-2, -1, 3, 0, 0, 0, 1, 0, 1, 0)),
)

#: The four identities: what is claimed, the register quantities it combines
#: (with the sign each enters by), the unit the result must have, and that
#: unit's dimension.
PHYSICS_LEDGER: Tuple[Tuple[str, str, Tuple[Tuple[str, int], ...], str, Tuple[Fraction, ...]], ...] = (
    ("speed of a distance in a time", "speed = distance / time",
     (("length", 1), ("time", -1)), "m/s",
     _vector(1, 0, -1, 0, 0, 0, 0, 0, 0, 0)),
    ("force of a mass under an acceleration", "force = mass x acceleration",
     (("mass", 1), ("acceleration", 1)), "N",
     _vector(1, 1, -2, 0, 0, 0, 0, 0, 0, 0)),
    ("energy delivered by a power over a time", "energy = power x time",
     (("power", 1), ("time", 1)), "J",
     _vector(2, 1, -2, 0, 0, 0, 0, 0, 0, 0)),
    ("pressure of a force over an area", "pressure = force / area",
     (("force", 1), ("area", -1)), "Pa",
     _vector(-1, 1, -2, 0, 0, 0, 0, 0, 0, 0)),
)

_ELEMENTS = (Path(__file__).resolve().parent.parent / "data_objects"
             / "_data" / "elements_118.json")
_PHYSICS = (Path(__file__).resolve().parent.parent / "data_objects"
            / "_data" / "physics_660.json")

#: The four files the report reads, and only these.  E5 hashes them.
FILES_READ: Tuple[Path, ...] = (
    Path(_reference.__file__),
    Path(_intervals.__file__),
    _ELEMENTS,
    _PHYSICS,
)


@dataclass(frozen=True)
class Record:
    """One declared fact, and the machine value it is compared against."""

    id: str
    domain: str
    quantity: str
    unit: str
    status: str
    source: str
    read: str
    held_by: str
    #: What the machine holds, as printed for a reader.
    held: str
    #: What the world says, as printed for a reader.
    external: str
    #: One of :data:`CLASSES`.
    cls: str
    #: Why it landed there, when the reason is not the class itself.
    note: str = ""
    detail: Dict[str, Any] = field(default_factory=dict)

    def row(self) -> Dict[str, Any]:
        return {"id": self.id, "domain": self.domain, "quantity": self.quantity,
                "unit": self.unit, "status": self.status, "source": self.source,
                "read": self.read, "held_by": self.held_by, "held": self.held,
                "external": self.external, "class": self.cls, "note": self.note,
                "detail": self.detail}


def _register_weights() -> Dict[str, Fraction]:
    """``symbol -> atomic_weight_u`` from the chemistry register, as exact rationals."""
    raw = json.loads(_ELEMENTS.read_text(encoding="utf-8"))
    return {rec["symbol"]: Fraction(rec["atomic_weight_u"]) for rec in raw["elements"]
            if rec["atomic_weight_u"] is not None}


def _register_vectors() -> Dict[str, Tuple[Fraction, ...]]:
    """``quantity -> ext10 exponents`` from the physics register."""
    raw = json.loads(_PHYSICS.read_text(encoding="utf-8"))
    return {concept["name"]: tuple(Fraction(e) for e in concept["exps_ext10"])
            for concept in raw["concepts"]}


def _si_records() -> List[Record]:
    rows: List[Record] = []
    for key, value, unit, dimension in SI_LEDGER:
        held_exponents, held_value, _held_note = _reference.SI_DEFINING_CONSTANTS[key]
        held_dimension = tuple(Fraction(e) for e in held_exponents)
        agrees = held_value == value and held_dimension == dimension
        row = Record(
            id=f"SI:{key}", domain="SI",
            quantity=key.replace("_", " "), unit=unit, status="definition",
            source=SOURCES["SI"], read=READ_DATE,
            held_by="semantics.reference.SI_DEFINING_CONSTANTS",
            held=f"{held_value} {unit} as {dimension_string(held_dimension)}",
            external=f"{value} {unit} as {dimension_string(dimension)}",
            cls=SUPPORTED if agrees else INCONSISTENT,
            note="" if agrees else "the value or the dimension differs",
            detail={"value_agrees": held_value == value,
                    "dimension_agrees": held_dimension == dimension})
        rows.append(row)
    return rows


def _chemistry_records() -> List[Record]:
    held = _register_weights()
    rows: List[Record] = []
    for symbol, kind, x, y in IUPAC_WEIGHTS:
        standard, central = standard_interval((symbol, kind, x, y))
        value = held[symbol]
        as_held = Interval.as_held(value, "register")
        if standard.contains(value):
            if kind == "interval":
                cls = SOURCE_DEPENDENT
                note = ("the standard is an interval because the element's "
                        "isotopic composition varies; the register digit sits inside it")
            else:
                cls = SUPPORTED
                note = "" if central == value else (
                    "the register digit is not the table's central value, and "
                    "lies inside the uncertainty the table states")
        elif standard.overlaps(as_held):
            cls = SUPPORTED
            note = ("equal at the register's stated precision, not inside the "
                    "table's own uncertainty")
        else:
            cls = INCONSISTENT
            note = "the register digit lies outside the standard interval"
        rows.append(Record(
            id=f"chemistry:{symbol}", domain="chemistry",
            quantity=f"standard atomic weight of {symbol}", unit="u",
            status="measurement", source=SOURCES["chemistry"], read=READ_DATE,
            held_by="data_objects/_data/elements_118.json :: atomic_weight_u",
            held=f"{render(value)} u",
            external=f"[{render(standard.lo)}, {render(standard.hi)}] u",
            cls=cls, note=note,
            detail={"register": str(value), "standard_lo": str(standard.lo),
                    "standard_hi": str(standard.hi), "kind": kind,
                    "inside": standard.contains(value),
                    "at_stated_precision": standard.overlaps(as_held)}))
    return rows


def _physics_records() -> List[Record]:
    vectors = _register_vectors()
    rows: List[Record] = []
    for quantity, identity, terms, unit, dimension in PHYSICS_LEDGER:
        combined = [Fraction(0)] * len(AXES)
        for name, sign in terms:
            vector = vectors[name]
            for index, exponent in enumerate(vector):
                combined[index] += sign * exponent
        combined_tuple = tuple(combined)
        agrees = combined_tuple == dimension
        rows.append(Record(
            id=f"physics:{unit}", domain="physics", quantity=quantity,
            unit=unit, status="derived", source=SOURCES["physics"],
            read=READ_DATE,
            held_by="data_objects/_data/physics_660.json :: exps_ext10",
            held=f"{identity} -> {dimension_string(combined_tuple)}",
            external=f"{unit} is {dimension_string(dimension)}",
            cls=SUPPORTED if agrees else INCONSISTENT,
            note="" if agrees else "the identity does not produce the unit declared for it",
            detail={"identity": identity,
                    "combined": [str(e) for e in combined_tuple],
                    "declared": [str(e) for e in dimension]}))
    return rows


def records() -> List[Dict[str, Any]]:
    """Every record of the ledger, in the order SI, chemistry, physics."""
    return [record.row() for record in
            (_si_records() + _chemistry_records() + _physics_records())]


def report() -> Dict[str, Any]:
    """The ledger compared, the four classes counted, and the read proved inert.

    The digests are taken before and after the comparison, so E5 is a
    measurement of the run and not a claim about the module.
    """
    before = {str(path): file_digest(path) for path in FILES_READ}
    rows = records()
    after = {str(path): file_digest(path) for path in FILES_READ}

    counts = {name: 0 for name in CLASSES}
    for row in rows:
        counts[row["class"]] += 1

    with_record = {row["id"].split(":", 1)[1] for row in rows
                   if row["domain"] == "chemistry"}
    held_symbols = sorted(_register_weights())
    without_record = [symbol for symbol in held_symbols if symbol not in with_record]

    #  The classes count records.  A register value with no record is not in
    #  one of them: it was never compared, so it is counted apart and named.
    #  A digit equal only at the register's stated precision is in the
    #  supported class, and named here so the count cannot hide it.
    precision_only = [row["id"] for row in rows
                      if row["class"] == SUPPORTED
                      and row["note"].startswith("equal at the register's")]
    return {
        "rows": rows,
        "of": len(rows),
        "by_domain": {domain: len([r for r in rows if r["domain"] == domain])
                      for domain in ("SI", "chemistry", "physics")},
        "classes": counts,
        "precision_only": precision_only,
        "unvalidated": len(without_record),
        "held_symbols": len(held_symbols),
        "unvalidated_symbols": without_record,
        "digests_before": before,
        "digests_after": after,
        "digests_match": before == after,
    }


def _element_names() -> Dict[str, str]:
    """``symbol -> name`` from the chemistry register, in lower case."""
    raw = json.loads(_ELEMENTS.read_text(encoding="utf-8"))
    return {rec["symbol"]: rec["name"].lower() for rec in raw["elements"]}


def about(text: str) -> Dict[str, Any]:
    """The one record a question names, or ``{}`` when it names none.

    A question reaches a record by its id, by an element's symbol or name, or
    by the quantity it names; the longest quantity that matches wins, so
    ``speed of light`` is the constant and not the speed identity.
    """
    asked = " ".join(text.lower().split())
    for lead in _LEAD_INS:
        if asked.startswith(lead + " "):
            asked = asked[len(lead) + 1:].strip()
            break
    rows = records()
    if not asked:
        return {}
    for row in rows:
        if asked == row["id"].lower():
            return row
    names = _element_names()
    for row in rows:
        if row["domain"] != "chemistry":
            continue
        symbol = row["id"].split(":", 1)[1]
        if asked in (symbol.lower(), names.get(symbol, "")):
            return row
    best: Dict[str, Any] = {}
    for row in rows:
        quantity = row["quantity"].lower()
        if asked in quantity or quantity in asked:
            if not best or len(row["quantity"]) > len(best["quantity"]):
                best = row
    return best


def say(row: Dict[str, Any]) -> str:
    """One record, in the words a reader needs: both values, the class, the source."""
    return (f"world: {row['quantity']} ({row['domain']}, {row['status']}, "
            f"unit {row['unit']}) -- the machine holds {row['held']}; the world "
            f"says {row['external']}; {row['class']}"
            + (f", {row['note']}" if row["note"] else "")
            + f". Source: {row['source']}"
            + ("." if row["read"] in row["source"]
               else f", read {row['read']}."))


def render_report(result: Dict[str, Any]) -> str:
    """The four classes of a whole report, in one line a reader can check.

    The line states the shortfall as a number: how many of the supported
    atomic weights are equal to the table only at the precision the register
    itself states, and which ones, so a count of 20 cannot hide them.
    """
    counts = result["classes"]
    supported_weights = [row for row in result["rows"]
                         if row["domain"] == "chemistry"
                         and row["class"] == SUPPORTED]
    precision_names = [record.split(":", 1)[1]
                       for record in result["precision_only"]]
    return (f"world: {result['of']} records in {len(result['by_domain'])} "
            f"domains ({result['by_domain']['SI']} SI, "
            f"{result['by_domain']['chemistry']} chemistry, "
            f"{result['by_domain']['physics']} physics); "
            f"{counts[SUPPORTED]} externally supported and internally consistent, "
            f"{counts[SOURCE_DEPENDENT]} externally disputed or source-dependent, "
            f"{counts[INCONSISTENT]} internally inconsistent, and "
            f"{result['unvalidated']} of the {result['held_symbols']} register "
            f"atomic weights with no record at all; "
            f"{len(precision_names)} of the {len(supported_weights)} supported "
            f"atomic weights are equal only at the register's own stated "
            f"precision ({', '.join(precision_names)}); "
            f"{sum(1 for row in result['rows'] if row['source'] and row['read'])} "
            f"of {result['of']} carry their source and the day it was read; "
            f"the {len(FILES_READ)} files it reads are "
            + ("unchanged." if result["digests_match"] else "NOT unchanged."))


def unvalidated_text(result: Dict[str, Any]) -> str:
    """The register values in the fourth class, named."""
    symbols = result["unvalidated_symbols"]
    return (f"world: {len(symbols)} of the {result['held_symbols']} register "
            f"atomic weights have no external record, so they are internally "
            f"consistent and externally unvalidated: {', '.join(symbols)}.")


def _complete(row: Dict[str, Any]) -> bool:
    """Whether a record carries every field E1 names."""
    return all(str(row.get(key, "")).strip() for key in
               ("id", "domain", "quantity", "unit", "status", "source",
                "read", "held_by", "held", "external", "class"))


def summary() -> Dict[str, Any]:
    """The five marks of ``studies/EXTERNAL_TRUTH_STUDY.md`` §2, measured."""
    result = report()
    rows = result["rows"]
    missing = [row["id"] for row in rows if not _complete(row)]
    si = [row for row in rows if row["domain"] == "SI"]
    chemistry = [row for row in rows if row["domain"] == "chemistry"]
    physics = [row for row in rows if row["domain"] == "physics"]

    si_agree = [row["id"] for row in si if row["class"] == SUPPORTED]
    si_disagree = [row["id"] for row in si if row["class"] != SUPPORTED]

    unclassified = [row["id"] for row in chemistry if row["class"] not in CLASSES]
    unnamed = [row["id"] for row in chemistry if row["class"] == INCONSISTENT
               and not row["detail"]["standard_lo"]]
    chemistry_inconsistent = [row["id"] for row in chemistry
                              if row["class"] == INCONSISTENT]

    physics_agree = [row["id"] for row in physics if row["class"] == SUPPORTED]
    physics_wrong = [row["id"] for row in physics if row["class"] != SUPPORTED]

    match = [path for path, digest in result["digests_before"].items()
             if result["digests_after"].get(path) == digest]

    marks = [
        {"mark": "E1", "says": "every record carries its source, read date, unit and status",
         "holds": not missing and len(rows) == 41,
         "complete": len(rows) - len(missing), "of": len(rows), "missing": missing},
        {"mark": "E2", "says": "the seven defining constants of the SI agree on value and dimension",
         "holds": len(si_agree) == len(si) == 7, "agree": len(si_agree),
         "of": len(si), "disagree": si_disagree},
        {"mark": "E3", "says": "every standard atomic weight record is classified, and a disagreement is named",
         "holds": not unclassified and not unnamed and len(chemistry) == 30,
         "classified": len(chemistry) - len(unclassified), "of": len(chemistry),
         "inconsistent": chemistry_inconsistent},
        {"mark": "E4", "says": "every physics identity has the dimension of its SI derived unit",
         "holds": len(physics_agree) == len(physics) == 4, "agree": len(physics_agree),
         "of": len(physics), "wrong": physics_wrong},
        {"mark": "E5", "says": "the report writes nothing: the four files read are byte-identical across a run",
         "holds": result["digests_match"] and len(match) == len(FILES_READ),
         "matched": len(match), "of": len(FILES_READ)},
    ]
    return {"marks": marks, "holds": all(mark["holds"] for mark in marks),
            "held": sum(1 for mark in marks if mark["holds"]), "of": len(marks),
            "report": result}


if __name__ == "__main__":  # pragma: no cover
    measured = summary()
    for mark in measured["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
        extra = {key: value for key, value in mark.items()
                 if key not in ("mark", "says", "holds")}
        print(f"     {extra}")
    print(f"{measured['held']} of {measured['of']} marks hold")
    classes = measured["report"]["classes"]
    print("classes:")
    for name in CLASSES:
        print(f"  {name}: {classes[name]}")
    print(f"register values with no record: {len(measured['report']['unvalidated_symbols'])}")
