"""``glm_universal.reasoning.nowmoment_query`` -- the query loop of the supplied
``HISTORY_RECORDED_NOW_V4_STUDY``, Phase 1, read over the package's own carriers.

The supplied item ``source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md``
(Phase 1) claims:

* a query is read at five rungs, **Z, D, A, C, B**, and the first rung with
  ambiguity at most 1 (a unique resolution) resolves it;
* six test queries resolve 6 of 6: three at ``Z``, two at ``D``, one at ``C``;
* each row carries an accumulator state and an integer tax value.

The earlier ``nowmoment_ladder`` study read the rule against the item's own
table: the rule yields 1 of 6 rows.  The ``NOWMOMENT_ESCALATION_STUDY`` study
took Phase 2, the ``now_v4_parts`` round took Phases 3 and 5.  This module
takes the open part the study record names -- **the query-loop integration**,
with no control showing that a nonsense string would not resolve at the same
rung.

It does three things, mark by mark and with exact arithmetic only (D7):

1. audits the remaining figures of the six rows: the accumulator states
   against the item's own interval ``[0, 1)`` and denominator ``2**29``, the
   TAX values against the package's exact ``now_receipt.tax_of`` on the 142
   declared carriers, and the Golay decode of ``0xBB67AE``;
2. builds **the query loop over carriers**: the five rungs of
   ``ladder_escalation`` in the item's order ``Z, D, A, C, B``, a cell
   resolving only when it holds exactly one declared carrier, and the exact
   ``NowMoment`` state (mask, coset weight, codeword flag, candidates, tax) of
   the resolved carrier;
3. runs the missing **nonsense control**: six nonsense strings that name no
   declared subject are refused before the loop, and the same strings given a
   real query's carrier return the identical trace -- the loop reads the
   carrier, not the wording.

The supplied item supplies no code and no map from a question to a carrier;
this round declares one in the study's section 4.5 and states clearly what it
is.  The supplied files under ``source_material/`` stay byte-identical.  No
held check runs, no stored measurement is retaken and no Lean verification is
claimed.

*Created 21 December 2026 (Phase 435, NOWMOMENT_QUERY_STUDY).*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import re
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Sequence, Tuple

from .. import constants
from ..substrate import golay_decode
from . import deep_holes
from . import escalation
from . import exactness
from . import ladder_escalation as LE
from . import now_receipt
from . import nowmoment_ladder as NL

__all__ = [
    "ITEM_ID", "ITEM_RELPATH", "item_path", "item_file_report",
    "RUNGS", "ACCUMULATOR_DENOMINATOR", "ROW_FIGURES", "NONSENSE",
    "HEX_WORD", "declared_subject", "parse_carrier", "resolve_carrier",
    "build_indices", "now_report", "rows_report", "clean_carrier_report",
    "questions_report", "nonsense_report", "self_report",
    "report", "summary_lines", "MARKS", "marks", "marks_report",
]

ITEM_ID: str = "HISTORY_RECORDED_NOW_V4_STUDY"
ITEM_RELPATH: str = "ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md"

#: The item's own order of the five rungs (its section 3.2); one definition,
#: taken from ``nowmoment_ladder``.
RUNGS: Tuple[str, ...] = NL.RUNGS

#: The item's stated denominator of the accumulator state: ``2**29``.
ACCUMULATOR_DENOMINATOR: int = 536870912

#: The 24-bit word of the nearest-codeword query.
HEX_WORD: int = 0xBB67AE

#: ``(question, resolving rung, accumulator numerator, tax)`` -- the item's
#: six rows, exact, as printed in its Phase 1 table.
ROW_FIGURES: Tuple[Tuple[str, str, int, int], ...] = (
    ("What is the velocity of cell (1,1,0)?", "D", 4928643813, 2575340270),
    ("Retrieve the silicon atom", "Z", 5539696561, 2916369249),
    ("What is the coset weight of sqrt(2)?", "Z", 6249871159, 3570350724),
    ("Find the nearest codeword to 0xBB67AE", "Z", 6498408105, 3715599857),
    ("Compute TAX of the Taylor-Green field", "C", 7436554593, 4551007043),
    ("Resolve the deep hole superposition", "D", 5872732273, 3215413503),
)

#: The six declared nonsense strings: none names a declared subject.
NONSENSE: Tuple[str, ...] = (
    "Wibble the quux before Tuesday",
    "Retrieve the unicorn atom",
    "What is the coset weight of a teapot?",
    "Find the nearest codeword to 0xZZZZZZ",
    "Compute TAX of the purple dream",
    "Resolve the wobbling superposition",
)


def item_path():
    """The supplied item's path, resolved through the intake's own helper."""
    return constants.source_material_item(ITEM_RELPATH)


def item_file_report() -> Dict[str, object]:
    """The supplied item's size and digest, read only."""
    path = item_path()
    data = path.read_bytes()
    try:
        shown = str(path.relative_to(constants.REPOSITORY_ROOT))
    except ValueError:
        shown = str(path)
    return {"path": shown, "bytes": len(data),
            "sha256": integrity_stream.sha256(data).hexdigest()}


# ---------------------------------------------------------------------------
#  exact helpers
# ---------------------------------------------------------------------------

def _vector24(carrier: Sequence) -> Tuple[Fraction, ...]:
    """A 24-coordinate carrier as exact ``Fraction`` values."""
    values = tuple(Fraction(value) for value in carrier)
    if len(values) != 24:
        raise ValueError("nowmoment_query: expected 24 coordinates")
    return values


def _named_carrier(register: str, name: str) -> Tuple[Fraction, ...]:
    for row in escalation.register_carriers():
        if row.register == register and row.name == name:
            return tuple(Fraction(value) for value in row.carrier)
    raise ValueError(f"nowmoment_query: unknown register carrier {register}:{name}")


def _mask_carrier(word: int) -> Tuple[Fraction, ...]:
    """The 24-coordinate 0/1 carrier of a 24-bit word, bit ``i`` at coordinate ``i``."""
    if word < 0 or word >= (1 << 24):
        raise ValueError("nowmoment_query: expected a 24-bit word")
    return tuple(Fraction((word >> index) & 1) for index in range(24))


def _label(reg: str, name: str) -> str:
    return f"{reg}:{name}"


# ---------------------------------------------------------------------------
#  1. the declared question-to-carrier map
# ---------------------------------------------------------------------------

def declared_subject(text: str) -> Dict[str, object]:
    """The declared subject of one question string, from the study's section 4.5.

    The item gives no map from a question to a carrier.  The study declares
    the subjects the six questions name, before the loop runs:

    * a six-hex-digit ``0x`` word gives its 24-coordinate 0/1 carrier;
    * the phrase ``deep hole superposition`` gives the centre carrier of
      ``deep_holes.octad_pair_hole()``;
    * the word ``silicon`` gives the element's carrier ``chemistry:Si``;
    * the word ``velocity`` names two register carriers (``physics:velocity``
      and ``lexicon:velocity``), so no unique carrier;
    * ``Taylor-Green`` and ``sqrt(2)`` name no register carrier.
    """
    found = re.search(r"0[xX]([0-9a-fA-F]{6})(?![0-9a-fA-F])", text)
    if found:
        digits = found.group(1)
        return {"kind": "carrier", "carrier": _mask_carrier(int(digits, 16)),
                "source": f"hex word 0x{digits.upper()}",
                "named_carriers": ()}
    low = text.lower()
    if "deep hole superposition" in low or "deep-hole superposition" in low:
        center = deep_holes.octad_pair_hole()["center"]
        return {"kind": "carrier", "carrier": _vector24(center),
                "source": "deep_holes.octad_pair_hole center",
                "named_carriers": ()}
    if "silicon" in low:
        return {"kind": "carrier", "carrier": _named_carrier("chemistry", "Si"),
                "source": "element name Silicon -> chemistry:Si",
                "named_carriers": ("chemistry:Si",)}
    if "velocity" in low:
        names = tuple(_label(row.register, row.name)
                      for row in escalation.register_carriers()
                      if row.name.lower() == "velocity")
        return {"kind": "ambiguous", "carrier": None,
                "source": "two named register carriers hold velocity",
                "named_carriers": names}
    if "taylor-green" in low or "taylor green" in low:
        return {"kind": "no_carrier", "carrier": None,
                "source": "no register carrier is named for the Taylor-Green field",
                "named_carriers": ()}
    if "sqrt(2)" in low:
        return {"kind": "no_carrier", "carrier": None,
                "source": "no register carrier is named for sqrt(2)",
                "named_carriers": ()}
    return {"kind": "no_carrier", "carrier": None,
            "source": "no declared subject in this text", "named_carriers": ()}


# ---------------------------------------------------------------------------
#  2. the loop over carriers
# ---------------------------------------------------------------------------

def parse_carrier(text: str) -> Dict[str, object]:
    """A carrier given to the tool: ``hex 0xXXXXXX``, ``register:name`` or 24
    comma-separated exact coordinates.  Malformed input is refused."""
    shown = text.strip()
    if not shown:
        raise ValueError("parse_carrier: empty input")
    if shown.lower().startswith("hex"):
        found = re.fullmatch(r"[hH][eE][xX]\s+0[xX]([0-9a-fA-F]{6})", shown)
        if not found:
            raise ValueError("parse_carrier: a hex word must be six hex digits")
        digits = found.group(1)
        return {"kind": "hex", "carrier": _mask_carrier(int(digits, 16)),
                "label": f"hex 0x{digits.upper()}"}
    if ":" in shown and "," not in shown:
        reg, _, name = shown.partition(":")
        for row in escalation.register_carriers():
            if row.register == reg and row.name == name:
                return {"kind": "register",
                        "carrier": tuple(Fraction(v) for v in row.carrier),
                        "label": _label(reg, name)}
        raise ValueError(
            f"parse_carrier: unknown register carrier {shown}")
    parts = [part.strip() for part in shown.split(",")]
    if len(parts) != 24:
        raise ValueError("parse_carrier: a coordinate list must hold 24 coordinates")
    values: List[Fraction] = []
    for part in parts:
        if not re.fullmatch(r"-?[0-9]+(?:/[0-9]+)?", part):
            raise ValueError(
                "parse_carrier: each coordinate must be an integer or a fraction")
        values.append(Fraction(part))
    return {"kind": "coordinates", "carrier": tuple(values),
            "label": "24 coordinates"}


def build_indices(carriers: Optional[Sequence] = None
                  ) -> Dict[str, Dict[Tuple[int, ...], Tuple[int, ...]]]:
    """The rung index of the declared carrier set, one per rung."""
    rows = LE.sample_carriers() if carriers is None else tuple(carriers)
    return {rung: LE.rung_index(rung, rows) for rung in RUNGS}


def resolve_carrier(carrier: Sequence,
                    carriers: Optional[Sequence] = None,
                    indices: Optional[Dict[str, Dict[Tuple[int, ...],
                                                       Tuple[int, ...]]]] = None
                    ) -> Dict[str, object]:
    """Walk the five rungs in the item's order; stop at the first cell holding
    exactly one declared carrier.

    An empty cell (0 carriers) names nothing; a shared cell (more than one)
    names nothing.  The trace records every visited rung with its ambiguity
    (the number of declared carriers in the cell) and the named carrier.
    """
    values = _vector24(carrier)
    rows = LE.sample_carriers() if carriers is None else tuple(carriers)
    built: Dict[str, Dict[Tuple[int, ...], Tuple[int, ...]]] = (
        dict(indices) if indices is not None else {})
    trace: List[Dict[str, object]] = []
    for rung in RUNGS:
        if rung not in built:
            built[rung] = LE.rung_index(rung, rows)
        point = LE.quantise(values, rung).point
        members = built[rung].get(point, ())
        count = len(members)
        cell = "empty" if count == 0 else ("singleton" if count == 1 else "shared")
        entry: Dict[str, object] = {"rung": rung, "ambiguity": count,
                                    "cell": cell, "named": None}
        if count == 1:
            reg, name, _ = rows[members[0]]
            entry["named"] = _label(reg, name)
            trace.append(entry)
            return {"resolved": True, "rung": rung, "named": entry["named"],
                    "named_index": members[0], "trace": trace}
        trace.append(entry)
    return {"resolved": False, "rung": None, "named": None,
            "named_index": None, "trace": trace}


def now_report(carrier: Sequence) -> Dict[str, object]:
    """The exact NowMoment of a carrier: coordinate mask, coset, candidates, tax."""
    values = _vector24(carrier)
    now = now_receipt.capture_now(values)
    return {
        "coordinate": f"0x{now.coordinate:06x}",
        "coordinate_int": now.coordinate,
        "coset_weight": now.coset_weight,
        "is_codeword": now.is_codeword,
        "candidates": now.candidates,
        "tax": str(now.tax),
        "tax_numerator": now.tax.numerator,
        "tax_denominator": now.tax.denominator,
        "stack_depth": now.stack.depth,
        "layer": now.layer,
    }


# ---------------------------------------------------------------------------
#  3. the six-row audit
# ---------------------------------------------------------------------------

def rows_report() -> Dict[str, object]:
    """The six rows read exactly: the rule, the accumulator states, TAX, 0xBB67AE."""
    audit = NL.audit()
    rows: List[Dict[str, object]] = []
    fractional: List[Fraction] = []
    for question, rung, numerator, tax in ROW_FIGURES:
        state = Fraction(numerator, ACCUMULATOR_DENOMINATOR)
        frac = Fraction(state.numerator % state.denominator, state.denominator)
        fractional.append(frac)
        rows.append({
            "question": question,
            "rung": rung,
            "state": str(state),
            "state_numerator": state.numerator,
            "state_denominator": state.denominator,
            "in_unit_interval": bool(Fraction(0) <= state < Fraction(1)),
            "exceeds_one_by": str(state - 1),
            "fractional_part": str(frac),
            "tax": tax,
        })
    accumulator = {
        "stated_denominator": ACCUMULATOR_DENOMINATOR,
        "denominator_bits": 29,
        "all_share_denominator": all(
            row["state_denominator"] == ACCUMULATOR_DENOMINATOR for row in rows),
        "in_unit_interval": sum(1 for row in rows if row["in_unit_interval"]),
        "above_one": sum(1 for row in rows if not row["in_unit_interval"]),
        "distinct_fractional_parts": len(set(fractional)),
    }
    tax_rows: List[Tuple[str, Fraction]] = []
    for reg, name, carrier in LE.sample_carriers():
        tax_rows.append((_label(reg, name), now_receipt.tax_of(carrier)))
    integers = [(name, value.numerator) for name, value in tax_rows
                if value.denominator == 1]
    integer_ge1 = [(name, value) for name, value in integers if value >= 1]
    item_values = [int(row_tax) for _, _, _, row_tax in ROW_FIGURES]
    matches = sum(1 for item_value in item_values
                  if any(value == Fraction(item_value) for _, value in tax_rows))
    tax = {
        "carriers": len(tax_rows),
        "integer_tax": len(integers),
        "integer_tax_names": [name for name, _ in integers],
        "integer_tax_values": [value for _, value in integers],
        "integer_tax_at_least_1": len(integer_ge1),
        "carriers_with_tax_at_least_1": sum(
            1 for _, value in tax_rows if value >= 1),
        "item_tax_matches": matches,
        "max_tax_numerator_digits": max(len(str(value.numerator))
                                        for _, value in tax_rows),
        "item_supplies_carrier_or_scale": False,
        "reproduced": 0,
    }
    decoding = golay_decode.decode_complete(HEX_WORD)
    hex_report = {
        "word": f"0x{HEX_WORD:06X}",
        "hamming_weight": bin(HEX_WORD).count("1"),
        "coset_weight": decoding.weight,
        "status": decoding.status,
        "candidates": len(decoding.candidates),
        "candidate_hex": [f"0x{word:06x}" for word in decoding.candidates],
        "unique": len(decoding.candidates) == 1,
        "nearest": (None if decoding.corrected is None
                    else f"0x{decoding.corrected:06x}"),
    }
    return {"audit": audit, "rows": rows, "accumulator": accumulator,
            "tax": tax, "hex": hex_report}


# ---------------------------------------------------------------------------
#  4. the clean-carrier loop, the six questions, the nonsense control
# ---------------------------------------------------------------------------

def clean_carrier_report(carriers: Optional[Sequence] = None,
                         indices: Optional[Dict[str, object]] = None
                         ) -> Dict[str, object]:
    """The loop on each of the declared carriers themselves."""
    rows = LE.sample_carriers() if carriers is None else tuple(carriers)
    built = build_indices(rows) if indices is None else indices
    by_rung: Dict[str, int] = {}
    refused: List[str] = []
    named_self = 0
    wrong = 0
    for index, (reg, name, carrier) in enumerate(rows):
        got = resolve_carrier(carrier, rows, built)
        if got["resolved"]:
            by_rung[got["rung"]] = by_rung.get(got["rung"], 0) + 1
            if got["named_index"] == index:
                named_self += 1
            else:
                wrong += 1
        else:
            refused.append(_label(reg, name))
    resolved = sum(by_rung.values())
    return {
        "carriers": len(rows),
        "resolved": resolved,
        "refused": len(refused),
        "by_rung": by_rung,
        "named_self": named_self,
        "wrong": wrong,
        "refused_names": refused,
    }


def questions_report(carriers: Optional[Sequence] = None,
                     indices: Optional[Dict[str, object]] = None
                     ) -> Dict[str, object]:
    """The six item questions mapped by the declared subjects and run."""
    rows = LE.sample_carriers() if carriers is None else tuple(carriers)
    built = build_indices(rows) if indices is None else indices
    items: List[Dict[str, object]] = []
    counts = {"resolved": 0, "refused": 0, "no_unique_subject": 0,
              "no_carrier": 0}
    for question, _rung, _numerator, _tax in ROW_FIGURES:
        subject = declared_subject(question)
        entry: Dict[str, object] = {
            "question": question,
            "kind": subject["kind"],
            "source": subject["source"],
            "named_carriers": list(subject["named_carriers"]),
            "verdict": "",
            "rung": None,
            "named": None,
            "trace": [],
            "now": None,
        }
        if subject["kind"] == "carrier":
            loop = resolve_carrier(subject["carrier"], rows, built)
            entry["rung"] = loop["rung"]
            entry["named"] = loop["named"]
            entry["trace"] = loop["trace"]
            entry["verdict"] = "resolved" if loop["resolved"] else "refused"
            if loop["resolved"]:
                entry["now"] = now_report(subject["carrier"])
                counts["resolved"] += 1
            else:
                counts["refused"] += 1
        elif subject["kind"] == "ambiguous":
            entry["verdict"] = "no unique carrier"
            counts["no_unique_subject"] += 1
        else:
            entry["verdict"] = "no carrier"
            counts["no_carrier"] += 1
        items.append(entry)
    return {
        "questions": len(items),
        "resolved": counts["resolved"],
        "refused": counts["refused"],
        "no_unique_subject": counts["no_unique_subject"],
        "no_carrier": counts["no_carrier"],
        "resolved_rate": f"{counts['resolved']}/{len(items)}",
        "items": items,
    }


def nonsense_report(carriers: Optional[Sequence] = None,
                    indices: Optional[Dict[str, object]] = None,
                    questions: Optional[Dict[str, object]] = None
                    ) -> Dict[str, object]:
    """The missing control: nonsense with no carrier, and nonsense with a real
    query's carrier."""
    rows = LE.sample_carriers() if carriers is None else tuple(carriers)
    built = build_indices(rows) if indices is None else indices
    asked = questions_report(rows, built) if questions is None else questions
    real_carriers = [(item["question"], declared_subject(item["question"]))
                     for item in asked["items"] if item["kind"] == "carrier"]
    maps = []
    for text in NONSENSE:
        subject = declared_subject(text)
        maps.append({"text": text, "kind": subject["kind"],
                     "source": subject["source"]})
    no_carrier = sum(1 for entry in maps if entry["kind"] == "no_carrier")
    pairs: List[Dict[str, object]] = []
    identical = 0
    refused_where_real_resolved = 0
    for text in NONSENSE:
        for question, subject in real_carriers:
            real_subject = declared_subject(question)
            real_loop = resolve_carrier(real_subject["carrier"], rows, built)
            fake_loop = resolve_carrier(subject["carrier"], rows, built)
            same = (real_loop["resolved"] == fake_loop["resolved"]
                    and real_loop["rung"] == fake_loop["rung"]
                    and real_loop["named"] == fake_loop["named"]
                    and real_loop["trace"] == fake_loop["trace"])
            if same:
                identical += 1
            if fake_loop["resolved"] is False and real_loop["resolved"] is True:
                refused_where_real_resolved += 1
            pairs.append({"text": text, "question": question,
                          "same_carrier": True, "identical": same,
                          "resolved": fake_loop["resolved"],
                          "rung": fake_loop["rung"],
                          "named": fake_loop["named"]})
    return {
        "strings": len(NONSENSE),
        "maps_to_no_carrier": no_carrier,
        "entered_loop": len(NONSENSE) - no_carrier,
        "maps": maps,
        "carriers_paired": [question for question, _ in real_carriers],
        "pair_count": len(pairs),
        "identical": identical,
        "all_identical": identical == len(pairs),
        "refused_where_real_resolved": refused_where_real_resolved,
        "pairs": pairs,
    }


# ---------------------------------------------------------------------------
#  5. the static view, the report and its marks
# ---------------------------------------------------------------------------

def self_report() -> Dict[str, object]:
    """The module's own exactness and imports, read statically."""
    path = Path(__file__).resolve()
    text = path.read_text(encoding="utf-8")
    imports: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            parts = stripped.replace("(", " ").split()
            if "import" in parts:
                position = parts.index("import")
                if position + 1 < len(parts):
                    imports.append(parts[position + 1].split(".")[0].lstrip("."))
            elif parts and parts[0] == "from" and len(parts) > 1:
                imports.append(parts[1].split(".")[0].lstrip("."))
    bad = sorted({name for name in imports
                  if name in ("random", "numpy", "scipy", "float")})
    return {
        "path": str(path.relative_to(constants.REPOSITORY_ROOT)),
        "float_sites": exactness.module_float_sites(path),
        "certain_float_divisions": list(
            exactness.module_certain_float_divisions(path)),
        "imports_supplied": any("source_material" in line for line in imports),
        "inexact_imports": bad,
    }


#: The marks this line declares before it reads anything (D13): each is a
#: statement of the item, read here against the package's own carriers.  A
#: missed mark is the finding, not a fault of the line.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("Q1", "every row's resolving rung is the first rung the item's own rule "
           "(a stated ambiguity at most 1) resolves"),
    ("Q2", "every one of the six accumulator states lies in the item's own "
           "interval [0,1) and shares the stated denominator 2**29"),
    ("Q3", "the item's formula reproduces the six integer TAX values from a "
           "declared carrier, or a declared carrier's exact TAX equals one"),
    ("Q4", "the nearest-codeword query 'Find the nearest codeword to "
           "0xBB67AE' has a unique nearest codeword"),
    ("Q5", "the carrier loop resolves the item's six questions as queries"),
    ("Q6", "the loop refuses a nonsense string where a real query is refused: "
           "one with no carrier, and one given a real query's carrier"),
    ("Q7", "on the 142 declared carriers the loop names the carrier itself at "
           "the first singleton cell, with 0 wrong and a recorded refusal count"),
    ("Q8", "the new module has 0 float sites and 0 certain float divisions, the "
           "supplied item is unchanged, and no held check, stored retake or "
           "Lean claim is made"),
)


def _holds(rep: Dict[str, object]) -> Dict[str, bool]:
    rows = rep["rows"]
    audit = rows["audit"]
    acc = rows["accumulator"]
    tax = rows["tax"]
    hex_report = rows["hex"]
    questions = rep["questions"]
    nonsense = rep["nonsense"]
    clean = rep["clean"]
    static = rep["static"]
    item = rep["item_file"]
    q1 = audit["consistent with the rule"] == audit["queries"]
    q2 = (acc["all_share_denominator"]
          and acc["in_unit_interval"] == len(rows["rows"]))
    q3 = (tax["reproduced"] == len(rows["rows"])
          or tax["item_tax_matches"] == len(rows["rows"]))
    q4 = bool(hex_report["unique"])
    q5 = questions["resolved"] == questions["questions"]
    q6 = (nonsense["maps_to_no_carrier"] == nonsense["strings"]
          and all(pair["resolved"] is False for pair in nonsense["pairs"]))
    q7 = (clean["carriers"] == 142 and clean["resolved"] > 0
          and clean["wrong"] == 0 and clean["named_self"] == clean["resolved"])
    q8 = (static["float_sites"] == {}
          and static["certain_float_divisions"] == []
          and static["imports_supplied"] is False
          and item["bytes"] == 22972
          and item["sha256"] == "00ab65199b0bdd185dc1109de9069dd004f8503e7b352a8dd778ac997f1219de"
          and rep["refusals"]["held_checks_run"] is False
          and rep["refusals"]["stored_measurement_not_retaken"] is True
          and rep["refusals"]["lean_verified"] is False)
    return {"Q1": bool(q1), "Q2": bool(q2), "Q3": bool(q3), "Q4": bool(q4),
            "Q5": bool(q5), "Q6": bool(q6), "Q7": bool(q7), "Q8": bool(q8)}


def marks(rep: Optional[Dict[str, object]] = None
          ) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, declared statement, held)`` for the eight module marks."""
    full = report() if rep is None else rep
    held = _holds(full)
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(rep: Optional[Dict[str, object]] = None) -> Dict[str, object]:
    """The marks counted: how many hold, and which ones miss."""
    got = marks(rep)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}


def report() -> Dict[str, object]:
    """Everything the audit finds, with the marks declared first in the module."""
    carriers = LE.sample_carriers()
    indices = build_indices(carriers)
    facts: Dict[str, object] = {
        "item": ITEM_ID,
        "item_file": item_file_report(),
        "rows": rows_report(),
        "clean": clean_carrier_report(carriers, indices),
    }
    facts["questions"] = questions_report(carriers, indices)
    facts["nonsense"] = nonsense_report(carriers, indices, facts["questions"])
    facts["static"] = self_report()
    facts["refusals"] = {
        "held_checks_run": False,
        "stored_measurement_not_retaken": True,
        "lean_verified": False,
    }
    facts["marks"] = marks_report(facts)
    return facts


def summary_lines(rep: Optional[Dict[str, object]] = None) -> List[str]:
    """Short plain lines for the tool and the command line, marks excluded."""
    full = report() if rep is None else rep
    rows = full["rows"]
    audit = rows["audit"]
    acc = rows["accumulator"]
    tax = rows["tax"]
    hex_report = rows["hex"]
    questions = full["questions"]
    nonsense = full["nonsense"]
    clean = full["clean"]
    return [
        (f"six rows: the item's own rule yields {audit['the rule\'s own rate']} "
         f"(consistent {audit['consistent with the rule']}, impossible "
         f"{audit['impossible under the rule']}, unquantified rung "
         f"{audit['unquantified rung']}); resolving rungs Z {audit['resolved at Z']}, "
         f"D {audit['resolved at D']}, C {audit['resolved at C']}, "
         f"rate {audit['the item\'s rate']}"),
        (f"accumulator states: denominator {acc['stated_denominator']} shared "
         f"({acc['all_share_denominator']}); in [0,1): "
         f"{acc['in_unit_interval']} of {len(rows['rows'])}, above one "
         f"{acc['above_one']}; distinct fractional parts "
         f"{acc['distinct_fractional_parts']}"),
        (f"TAX: integer TAX on {tax['integer_tax']} of {tax['carriers']} "
         f"declared carriers (values {tax['integer_tax_values']}); integer "
         f"TAX at least 1: {tax['integer_tax_at_least_1']}; carriers with TAX "
         f"at least 1: {tax['carriers_with_tax_at_least_1']}; item TAX values "
         f"matched: {tax['item_tax_matches']}, reproduced "
         f"{tax['reproduced']}"),
        (f"0xBB67AE: Hamming weight {hex_report['hamming_weight']}, coset "
         f"weight {hex_report['coset_weight']}, status {hex_report['status']}, "
         f"{hex_report['candidates']} nearest codewords, unique "
         f"({hex_report['unique']})"),
        (f"loop on the {clean['carriers']} declared carriers: resolved "
         f"{clean['resolved']} (by rung {clean['by_rung']}), named self "
         f"{clean['named_self']}, wrong {clean['wrong']}, refused "
         f"{clean['refused']}"),
        (f"the six questions through the declared map: resolved "
         f"{questions['resolved']}/6, refused {questions['refused']}, no "
         f"unique carrier {questions['no_unique_subject']}, no carrier "
         f"{questions['no_carrier']}"),
        (f"nonsense control: {nonsense['maps_to_no_carrier']} of "
         f"{nonsense['strings']} name no carrier (refused before the loop); "
         f"given a real query's carrier, {nonsense['identical']} of "
         f"{nonsense['pair_count']} pairs trace identically to the real query"),
        ("Phase 1 loop answer: the loop reads a carrier, not a question; on "
         "carriers it names the carrier itself with no wrong answer, and it "
         "cannot separate a real question from a nonsense string given the "
         "same carrier."),
    ]
