"""``glm_universal.reasoning.tax_medium`` -- rule R-M1 and the 10-field
material-data record of ``TAX_MEDIUM_ASSIGNMENT_STUDY``.

The settled law of :mod:`glm_universal.reasoning.tax_index` admits only the
codeword taxes ``T = wQ`` for ``w in {8, 12, 16, 24}`` (D-029).  This module
implements the pre-registered assignment rule R-M1 and the material-data
record that must be fixed independently of the refractive index before any
TAX reading may run.  No reading runs here: no material record is filled from
a supplied source, no index is measured, and a measured index is refused
wherever it is passed in.

Rule R-M1 (declared before code in Phase 597):

1. one neutral formula unit of main-group elements;
2. each atom's valence count is its periodic-table group count (H 1, He 2,
   groups 1 and 2 give 1 and 2, groups 13-18 give 3-8);
3. the integer count ``v`` is the sum over the formula unit;
4. ``v in {8, 12, 16, 24}`` gives the Golay weight ``w = v`` and
   ``T = wQ``; otherwise the medium is refused ``no_codeword_weight``;
5. the predicted index is ``(24 + wQ)/(24 + 8Q)`` (exactly ``1`` when
   ``w = 8``);
6. a mixture, solution, alloy or glass without one formula unit is refused
   ``no_formula_unit``;
7. an optical measurement must not enter the assignment or the prediction
   (``circular_assignment``).

All arithmetic is ``Fraction`` (D7); the law is imported from
:mod:`glm_universal.reasoning.tax_index` (D21).

*Created 1 January 2027 (Phase 598: implementation of
TAX_MEDIUM_ASSIGNMENT_STUDY, declared before this module existed). Last
altered 1 January 2027 (Phase 600: `first_reading_result` records the taken
water reading `n_meas = 1.33335 +/- 1.5e-5` of 1 January 2027 against the
fixed rule R-M1 prediction `1`; the prediction failed and mark W1 is
missed).*
"""

from __future__ import annotations

import re
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Tuple

from ..data_objects.molecules import molecule_by_name
from ..data_objects.substance_points import load_substance_point_register
from . import exactness as _exactness
from .coherence import Q, decimal_str
from .tax_index import (BUDGET, CEILING, CODEWORD_WEIGHTS, code_tax,
                        index_for_weight)

F = Fraction

#: The main-group valence-electron count of each main-group element symbol.
MAIN_GROUP_VALENCE: Dict[str, int] = {
    "H": 1, "He": 2,
    "Li": 1, "Be": 2, "B": 3, "C": 4, "N": 5, "O": 6, "F": 7, "Ne": 8,
    "Na": 1, "Mg": 2, "Al": 3, "Si": 4, "P": 5, "S": 6, "Cl": 7, "Ar": 8,
    "K": 1, "Ca": 2, "Ga": 3, "Ge": 4, "As": 5, "Se": 6, "Br": 7, "Kr": 8,
    "Rb": 1, "Sr": 2, "In": 3, "Sn": 4, "Sb": 5, "Te": 6, "I": 7, "Xe": 8,
    "Cs": 1, "Ba": 2, "Tl": 3, "Pb": 4, "Bi": 5, "Po": 6, "At": 7, "Rn": 8,
    "Fr": 1, "Ra": 2,
}

#: The remaining element symbols (d-block, f-block and transactinides); a
#: formula unit that contains one is refused ``no_valence_rule``.
OTHER_ELEMENTS = frozenset((
    "Sc", "Ti", "V", "Cr", "Mn", "Fe", "Co", "Ni", "Cu", "Zn",
    "Y", "Zr", "Nb", "Mo", "Tc", "Ru", "Rh", "Pd", "Ag", "Cd",
    "La", "Ce", "Pr", "Nd", "Pm", "Sm", "Eu", "Gd", "Tb", "Dy", "Ho",
    "Er", "Tm", "Yb", "Lu",
    "Hf", "Ta", "W", "Re", "Os", "Ir", "Pt", "Au", "Hg",
    "Ac", "Th", "Pa", "U", "Np", "Pu", "Am", "Cm", "Bk", "Cf", "Es",
    "Fm", "Md", "No", "Lr",
    "Rf", "Db", "Sg", "Bh", "Hs", "Mt", "Ds", "Rg", "Cn",
    "Nh", "Fl", "Mc", "Lv", "Ts", "Og",
))

#: The admitted Golay weights (D-029).
CODEWORD_WEIGHT_SET = frozenset(CODEWORD_WEIGHTS)

#: The declared field order of the material-data record (F1-F10).
FIELD_ORDER: Tuple[Tuple[str, str], ...] = (
    ("F1", "medium_formula"),
    ("F2", "valence"),
    ("F3", "phase"),
    ("F4", "conditions"),
    ("F5", "probe"),
    ("F6", "provenance"),
    ("F7", "method"),
    ("F8", "uncertainty"),
    ("F9", "fail_line"),
    ("F10", "non_circularity"),
)

#: The ten record field names.
REQUIRED_FIELDS: Tuple[str, ...] = tuple(key for _, key in FIELD_ORDER)

#: The admitted measurement kinds of ``SCALE_CALIBRATION_STUDY`` section 2.
METHODS: Tuple[str, ...] = ("A-T1", "A-L1", "A-F2")

#: The declared uncertainty limit (0.001 absolute).
UNCERTAINTY_LIMIT: Fraction = F(1, 1000)

#: The declared index fail margin (0.005 absolute).
INDEX_FAIL_MARGIN: Fraction = F(1, 200)

#: The declared wording of the index fail line for A-T1 and A-L1.
INDEX_FAIL_LINE = "abs(n_meas - n_pred) > 1/200"

#: The declared wording of the ceiling fail line for A-F2.
CEILING_FAIL_LINE = "n_meas > (24 + 24Q)/(24 + 8Q) + 1/200"

#: The declared non-circularity declaration carried by a record.
NON_CIRCULARITY = "prediction_fixed_before_measurement"

#: The temperature of the first record: 293.15 K (20 degrees Celsius).
FIRST_TEMPERATURE_K: Fraction = F(29315, 100)

#: The pressure of the first record: 101.325 kPa (standard atmosphere).
FIRST_PRESSURE_KPA: Fraction = F(101325, 1000)

#: The probe vacuum wavelength of the first reading: 589 nm (sodium D line).
FIRST_PROBE_NM: int = 589

#: The first real material-data record (Phase 599): liquid water at 293.15 K
#: and 101.325 kPa with a 589 nm vacuum probe, method A-T1.  Every field is
#: fixed independently of the refractive index: composition from the
#: molecule register, phase and boiling point from the NIST row, and the
#: conditions and probe declared before measurement.
FIRST_RECORD: Dict[str, object] = {
    "medium_formula": "H2O",
    "valence": 8,
    "phase": "liquid",
    "conditions": {
        "temperature_K": FIRST_TEMPERATURE_K,
        "pressure_kPa": FIRST_PRESSURE_KPA,
    },
    "probe": f"vacuum wavelength {FIRST_PROBE_NM} nm (sodium D line)",
    "provenance": (
        "water identity H2O from data_objects.molecules (row water); "
        "normal boiling point 373.15 K at 101.325 kPa from NIST Chemistry "
        "WebBook SRD 69 (data_objects.substance_points); liquid phase at "
        "293.15 K and 101.325 kPa follows from the boiling point; "
        "conditions and probe declared before measurement; no refractive "
        "index used"),
    "method": "A-T1",
    "uncertainty": UNCERTAINTY_LIMIT,
    "fail_line": INDEX_FAIL_LINE,
    "non_circularity": NON_CIRCULARITY,
}

#: The measured refractive index of liquid water at 293.15 K and the sodium D
#: line, taken on 1 January 2027 (Phase 600): 1.33335.
FIRST_READING_VALUE: Fraction = F(26667, 20000)

#: The absolute uncertainty of that reading: 1.5e-5 (IAPWS R9-97 Table 2).
FIRST_READING_UNCERTAINTY: Fraction = F(3, 200000)

#: The day the reading was taken.
FIRST_READING_DAY = "1 January 2027"

#: Where the measured value and its uncertainty come from.
FIRST_READING_SOURCE = (
    "IAPWS R9-97, Release on the Refractive Index of Ordinary Water "
    "Substance (1997); Harvey, Gallagher and Levelt Sengers, J. Phys. Chem. "
    "Ref. Data 27, 761 (1998), Table 6: water at 20 C, 0.1 MPa, sodium D "
    "line 0.58926 um, n = 1.33335; Table 2 absolute uncertainty 1.5e-5 "
    "(0.40-0.70 um, 5-60 C, ambient liquid); based on the absolute "
    "measurements of Tilton and Taylor, J. Res. Natl. Bur. Stand. 20, 419 "
    "(1938)")


_TOKEN = re.compile(r"([A-Z][a-z]?)([0-9]*)")
_SEPARATORS = ("+", ",", "\u00b7", " ", "\t", "/")


def _refused(reason: str, detail: str, **extra) -> Dict[str, object]:
    result: Dict[str, object] = {
        "status": "refused",
        "answer": None,
        "reason": reason,
        "detail": detail,
    }
    result.update(extra)
    return result


def parse_formula(formula: str) -> Tuple[Tuple[str, int], ...]:
    """Parse one neutral formula unit into ``(symbol, count)`` pairs."""
    if not isinstance(formula, str) or not formula.strip():
        raise ValueError(
            "no_formula_unit: no neutral formula unit is declared")
    text = formula.strip()
    if any(separator in text for separator in _SEPARATORS):
        raise ValueError(
            f"no_formula_unit: {formula!r} names more than one formula unit "
            "or a mixture")
    counts: Dict[str, int] = {}
    order: List[str] = []
    position = 0
    while position < len(text):
        match = _TOKEN.match(text, position)
        if not match or match.end() == position:
            raise ValueError(
                f"bad_formula: {formula!r} is not a sequence of element "
                "symbols with integer subscripts")
        symbol, digits = match.group(1), match.group(2)
        count = int(digits) if digits else 1
        if count <= 0:
            raise ValueError(
                f"bad_formula: {formula!r} has a non-positive subscript")
        if symbol not in counts:
            order.append(symbol)
        counts[symbol] = counts.get(symbol, 0) + count
        position = match.end()
    return tuple((symbol, counts[symbol]) for symbol in order)


def valence_count(formula: str) -> int:
    """The integer valence-electron count per neutral formula unit (R-M1)."""
    total = 0
    for symbol, count in parse_formula(formula):
        if symbol in MAIN_GROUP_VALENCE:
            total += MAIN_GROUP_VALENCE[symbol] * count
        elif symbol in OTHER_ELEMENTS:
            raise ValueError(
                f"no_valence_rule: {symbol} is not a main-group element, so "
                "R-M1 has no group-number valence count for it")
        else:
            raise ValueError(
                f"unknown_element: {symbol} is not a declared element symbol")
    return total


def medium_assignment(formula: str,
                     measured_index: Optional[Fraction] = None
                     ) -> Dict[str, object]:
    """Apply rule R-M1 to one neutral formula unit.

    Returns ``status = "assigned"`` with the integer valence, the Golay
    weight, the exact tax and the predicted index ``(24 + wQ)/(24 + 8Q)``.
    Every refusal returns ``status = "refused"``, ``answer = None`` and a
    named reason.  A measured index passed in is refused
    ``circular_assignment`` and never used.
    """
    if measured_index is not None:
        return _refused(
            "circular_assignment",
            f"a measured index was passed for {formula!r}; a measured index "
            "must not choose the Golay weight or enter the prediction "
            "(SCALE_CALIBRATION_STUDY section 5)",
            formula=formula)
    try:
        valence = valence_count(formula)
    except ValueError as exc:
        text = str(exc)
        reason = text.split(":", 1)[0]
        return _refused(reason, text, formula=formula)
    if valence not in CODEWORD_WEIGHT_SET:
        return _refused(
            "no_codeword_weight",
            f"valence count {valence} for {formula!r} is not a nonzero Golay "
            f"codeword weight (one of "
            f"{', '.join(str(w) for w in CODEWORD_WEIGHTS)})",
            formula=formula, valence=valence)
    return {
        "status": "assigned",
        "formula": formula,
        "valence": valence,
        "weight": valence,
        "tax": code_tax(valence),
        "predicted_index": index_for_weight(valence),
    }


def _has_float(value) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, dict):
        return any(_has_float(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(v) for v in value)
    return False


def _probe_record(method: str = "A-T1") -> Dict[str, object]:
    """An in-memory schema probe, not material data; used by the report."""
    record: Dict[str, object] = {
        "medium_formula": "H2O",
        "phase": "schema probe, not material data",
        "conditions": "schema probe, not material data",
        "probe": "schema probe, not material data",
        "provenance": "schema probe, not material data",
        "method": method,
        "uncertainty": UNCERTAINTY_LIMIT,
        "fail_line": (CEILING_FAIL_LINE if method == "A-F2"
                      else INDEX_FAIL_LINE),
        "non_circularity": NON_CIRCULARITY,
    }
    if method == "A-F2":
        record["medium_formula"] = "C"
    else:
        record["valence"] = 8
    return record


def validate_record(record) -> Dict[str, object]:
    """Check the 10-field material-data record before any reading.

    A-F2 needs F1 and F3-F10 (it tests the ceiling and needs no assigned
    weight); A-T1 and A-L1 need all ten fields.  A measured index anywhere in
    the record refuses ``circular_assignment``; a missing field refuses
    ``material_data_missing``.
    """
    if not isinstance(record, dict):
        return _refused("material_data_missing",
                        "record is not a mapping of the declared fields")
    keys = [str(key) for key in record]
    index_keys = sorted(
        key for key in keys
        if ("index" in key.lower() or "n_meas" in key.lower()
            or "refract" in key.lower()))
    if index_keys:
        return _refused(
            "circular_assignment",
            f"record carries optical data in field(s) {', '.join(index_keys)}; "
            "the prediction record must contain no measured index")
    extra = sorted(key for key in keys if key not in REQUIRED_FIELDS)
    if extra:
        return _refused(
            "unknown_field",
            f"record has undeclared field(s) {', '.join(extra)}")
    method = record.get("method")
    if method is None or (isinstance(method, str) and not method.strip()):
        return _refused("material_data_missing",
                        "record is missing required field(s): method")
    if not isinstance(method, str) or method not in METHODS:
        return _refused(
            "unknown_method",
            f"method {method!r} is not one of {', '.join(METHODS)}")
    required = [key for key in REQUIRED_FIELDS
                if not (method == "A-F2" and key == "valence")]
    missing = []
    for key in required:
        if key not in record:
            missing.append(key)
        elif record[key] is None or (
                isinstance(record[key], str) and not record[key].strip()):
            missing.append(key)
    if missing:
        return _refused(
            "material_data_missing",
            f"record is missing required field(s): {', '.join(missing)}")
    if _has_float(record):
        return _refused(
            "float_not_allowed",
            "record holds a float; use exact integers, Fractions and text (D7)")
    if not isinstance(record["medium_formula"], str):
        return _refused("bad_type", "medium_formula must be text")
    for key in ("phase", "provenance"):
        if not isinstance(record[key], str):
            return _refused("bad_type", f"{key} must be text")
    if not isinstance(record["conditions"], (str, dict)):
        return _refused("bad_type", "conditions must be text or a mapping")
    probe = record["probe"]
    if isinstance(probe, bool) or not isinstance(probe, (str, int, Fraction,
                                                         list, tuple)):
        return _refused("bad_type",
                        "probe must be exact (Fraction, integer, text or list)")
    uncertainty = record["uncertainty"]
    if not isinstance(uncertainty, Fraction):
        return _refused("bad_type",
                        "uncertainty must be an exact Fraction")
    if uncertainty <= 0 or uncertainty > UNCERTAINTY_LIMIT:
        return _refused(
            "uncertainty_too_wide",
            f"declared uncertainty {uncertainty} must be positive and at most "
            f"{UNCERTAINTY_LIMIT} absolute")
    expected_fail = (CEILING_FAIL_LINE if method == "A-F2"
                     else INDEX_FAIL_LINE)
    if record["fail_line"] != expected_fail:
        return _refused(
            "fail_line_mismatch",
            f"fail line {record['fail_line']!r} does not equal the declared "
            f"line for {method}: {expected_fail!r}")
    declaration = record["non_circularity"]
    if not (declaration is True or declaration == NON_CIRCULARITY):
        return _refused(
            "circular_assignment",
            "the record must carry the non-circularity declaration "
            f"{NON_CIRCULARITY!r}; the prediction and weight are fixed before "
            "the measurement")
    if method in ("A-T1", "A-L1"):
        assignment = medium_assignment(record["medium_formula"])
        if assignment["status"] == "refused":
            return _refused(str(assignment["reason"]),
                            str(assignment.get("detail", "")),
                            formula=record["medium_formula"])
        valence = record["valence"]
        if isinstance(valence, bool) or not isinstance(valence, int):
            return _refused("bad_type", "valence must be an integer")
        if valence != assignment["valence"]:
            return _refused(
                "valence_mismatch",
                f"declared valence {valence} does not equal the rule count "
                f"{assignment['valence']} for {record['medium_formula']!r}")
    elif "valence" in record and record["valence"] is not None:
        valence = record["valence"]
        if isinstance(valence, bool) or not isinstance(valence, int):
            return _refused("bad_type", "valence must be an integer")
    return {"status": "valid", "method": method, "required_fields": required}


def prediction_for_record(record) -> Dict[str, object]:
    """The pre-reading prediction of one validated material-data record.

    No measurement is made or read: ``measured`` is always ``False``.  A-T1
    and A-L1 return the R-M1 predicted index; A-F2 returns the ceiling.
    """
    checked = validate_record(record)
    if checked["status"] == "refused":
        return checked
    method = str(checked["method"])
    if method == "A-F2":
        return {
            "status": "predicted",
            "method": method,
            "formula": record["medium_formula"],
            "ceiling": CEILING,
            "fail_line": CEILING_FAIL_LINE,
            "measured": False,
        }
    assignment = medium_assignment(record["medium_formula"])
    if assignment["status"] == "refused":
        return assignment
    return {
        "status": "predicted",
        "method": method,
        "formula": record["medium_formula"],
        "valence": assignment["valence"],
        "weight": assignment["weight"],
        "tax": assignment["tax"],
        "predicted_index": assignment["predicted_index"],
        "fail_line": INDEX_FAIL_LINE,
        "measured": False,
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan of this module."""
    sites = _exactness.module_float_sites(Path(__file__).resolve())
    divisions = list(_exactness.module_certain_float_divisions(
        Path(__file__).resolve()))
    return {"passed": not sites and not divisions, "float_sites": sites,
            "certain_float_divisions": divisions}


def medium_report() -> Dict[str, object]:
    """The declared cases R1-R6, the marks M1-M5 and the exactness scan
    (Phase 598, TAX_MEDIUM_ASSIGNMENT_STUDY)."""
    a_h2o = medium_assignment("H2O")
    a_o2 = medium_assignment("O2")
    a_co2 = medium_assignment("CO2")
    a_so3 = medium_assignment("SO3")
    a_n2 = medium_assignment("N2")
    a_c = medium_assignment("C")
    a_mix = medium_assignment("N2+O2")
    a_fe = medium_assignment("Fe2O3")
    circ = medium_assignment("H2O", measured_index=F(1333, 1000))
    probe_t1 = _probe_record("A-T1")
    probe_af2 = _probe_record("A-F2")
    missing_record = dict(probe_t1)
    missing_record.pop("provenance")
    index_record = dict(probe_t1)
    index_record["measured_index"] = F(1333, 1000)
    wide_record = dict(probe_t1)
    wide_record["uncertainty"] = F(1, 100)
    bad_line_record = dict(probe_t1)
    bad_line_record["fail_line"] = "anything"
    bad_decl_record = dict(probe_t1)
    bad_decl_record["non_circularity"] = False
    bad_valence_record = dict(probe_t1)
    bad_valence_record["valence"] = 12
    valid_t1 = validate_record(probe_t1)
    valid_af2 = validate_record(probe_af2)
    pred_t1 = prediction_for_record(probe_t1)
    pred_af2 = prediction_for_record(probe_af2)
    r_missing = validate_record(missing_record)
    r_index = validate_record(index_record)
    r_wide = validate_record(wide_record)
    r_line = validate_record(bad_line_record)
    r_decl = validate_record(bad_decl_record)
    r_valence = validate_record(bad_valence_record)
    exact = exactness_report()
    cases = {
        "R1": {
            "status": a_h2o.get("status"),
            "weight": a_h2o.get("weight"),
            "tax_is_8Q": a_h2o.get("tax") == 8 * Q,
            "index": (decimal_str(a_h2o["predicted_index"], 6)
                      if a_h2o.get("status") == "assigned" else ""),
            "exact_one": a_h2o.get("predicted_index") == 1,
        },
        "R2": {
            "status": a_o2.get("status"),
            "weight": a_o2.get("weight"),
            "index": (decimal_str(a_o2["predicted_index"], 6)
                      if a_o2.get("status") == "assigned" else ""),
            "exact": (a_o2.get("predicted_index")
                      == (24 + 12 * Q) / BUDGET),
        },
        "R3": {
            "status": a_co2.get("status"),
            "weight": a_co2.get("weight"),
            "index": (decimal_str(a_co2["predicted_index"], 6)
                      if a_co2.get("status") == "assigned" else ""),
            "exact": (a_co2.get("predicted_index")
                      == (24 + 16 * Q) / BUDGET),
        },
        "R4": {
            "status": a_so3.get("status"),
            "weight": a_so3.get("weight"),
            "index": (decimal_str(a_so3["predicted_index"], 6)
                      if a_so3.get("status") == "assigned" else ""),
            "equals_ceiling": a_so3.get("predicted_index") == CEILING,
        },
        "R5": {
            "n2": a_n2.get("reason"),
            "carbon": a_c.get("reason"),
            "mixture": a_mix.get("reason"),
            "iron": a_fe.get("reason"),
        },
        "R6": {
            "circular": circ.get("reason"),
            "missing": r_missing.get("reason"),
            "index_key": r_index.get("reason"),
        },
    }
    marks = {
        "M1": (
            len(MAIN_GROUP_VALENCE) == 44
            and CODEWORD_WEIGHT_SET == {8, 12, 16, 24}
            and cases["R1"]["status"] == "assigned"
            and cases["R1"]["weight"] == 8
            and cases["R1"]["tax_is_8Q"]
            and cases["R1"]["exact_one"]
            and cases["R2"]["weight"] == 12
            and cases["R3"]["weight"] == 16
            and cases["R4"]["weight"] == 24
        ),
        "M2": (
            cases["R2"]["index"] == "1.057479"
            and cases["R3"]["index"] == "1.114959"
            and cases["R4"]["index"] == "1.229919"
            and cases["R2"]["exact"] and cases["R3"]["exact"]
            and cases["R4"]["equals_ceiling"]
            and cases["R1"]["exact_one"]
        ),
        "M3": (
            cases["R5"]["n2"] == "no_codeword_weight"
            and cases["R5"]["carbon"] == "no_codeword_weight"
            and cases["R5"]["mixture"] == "no_formula_unit"
            and cases["R5"]["iron"] == "no_valence_rule"
            and cases["R6"]["circular"] == "circular_assignment"
            and cases["R6"]["missing"] == "material_data_missing"
            and cases["R6"]["index_key"] == "circular_assignment"
        ),
        "M4": (
            len(REQUIRED_FIELDS) == 10
            and valid_t1["status"] == "valid"
            and valid_af2["status"] == "valid"
            and valid_af2.get("required_fields") == [
                key for key in REQUIRED_FIELDS if key != "valence"]
            and pred_t1.get("status") == "predicted"
            and pred_t1.get("predicted_index") == 1
            and pred_t1.get("measured") is False
            and pred_af2.get("status") == "predicted"
            and pred_af2.get("ceiling") == CEILING
            and pred_af2.get("measured") is False
            and r_wide.get("reason") == "uncertainty_too_wide"
            and r_line.get("reason") == "fail_line_mismatch"
            and r_decl.get("reason") == "circular_assignment"
            and r_valence.get("reason") == "valence_mismatch"
        ),
        "M5": bool(exact["passed"]),
    }
    return {"cases": cases, "marks": marks, "exactness": exact,
            "records_filled": 0, "readings_run": 0, "wrong": 0}


def first_reading_report() -> Dict[str, object]:
    """The first real material-data record and the pre-registered A-T1
    reading of TAX_READING_STUDY (Phase 599); no reading runs."""
    validation = validate_record(FIRST_RECORD)
    prediction = prediction_for_record(FIRST_RECORD)
    molecule = molecule_by_name("water")
    boiling = load_substance_point_register()[0]
    independent = (
        FIRST_RECORD["medium_formula"] == molecule.formula == "H2O"
        and boiling.key == "water"
        and boiling.formula == "H2O"
        and boiling.boiling_point_K == F(37315, 100)
        and boiling.pressure_kPa == FIRST_PRESSURE_KPA
        and FIRST_TEMPERATURE_K < boiling.boiling_point_K)
    index_record = dict(FIRST_RECORD, measured_index=F(1333, 1000))
    index_refusal = validate_record(index_record)
    assignment_refusal = medium_assignment(
        FIRST_RECORD["medium_formula"], measured_index=F(1333, 1000))
    exact = exactness_report()
    cases = {
        "U1": {"validation": validation.get("status"),
               "fields": len(FIRST_RECORD),
               "independent": independent},
        "U2": {"status": prediction.get("status"),
               "weight": prediction.get("weight"),
               "tax_is_8Q": prediction.get("tax") == 8 * Q,
               "index": (decimal_str(prediction["predicted_index"], 6)
                         if prediction.get("status") == "predicted" else ""),
               "exact_one": prediction.get("predicted_index") == 1},
        "U3": {"method": FIRST_RECORD["method"],
               "probe": FIRST_RECORD["probe"],
               "fail_line": FIRST_RECORD["fail_line"],
               "uncertainty": str(FIRST_RECORD["uncertainty"]),
               "limit": str(UNCERTAINTY_LIMIT)},
        "U4": {"measured": prediction.get("measured"),
               "index_record": index_refusal.get("reason"),
               "index_assignment": assignment_refusal.get("reason")},
        "U5": {"reading_run": False, "measured_index": None},
    }
    marks = {
        "H1": (validation.get("status") == "valid"
               and len(FIRST_RECORD) == 10
               and set(FIRST_RECORD) == set(REQUIRED_FIELDS)
               and independent),
        "H2": (prediction.get("status") == "predicted"
               and prediction.get("weight") == 8
               and prediction.get("tax") == 8 * Q
               and prediction.get("predicted_index") == 1
               and prediction.get("predicted_index")
               == (24 + 8 * Q) / BUDGET),
        "H3": (FIRST_RECORD["method"] == "A-T1"
               and FIRST_RECORD["fail_line"] == INDEX_FAIL_LINE
               and FIRST_RECORD["uncertainty"] == UNCERTAINTY_LIMIT
               and FIRST_RECORD["uncertainty"] <= UNCERTAINTY_LIMIT
               and FIRST_RECORD["non_circularity"] == NON_CIRCULARITY),
        "H4": (prediction.get("measured") is False
               and index_refusal.get("reason") == "circular_assignment"
               and assignment_refusal.get("reason") == "circular_assignment"),
        "H5": bool(exact["passed"]),
    }
    return {"cases": cases, "marks": marks, "validation": validation,
            "prediction": prediction, "record": FIRST_RECORD,
            "records_filled": 1, "readings_run": 0,
            "reading_run": False, "measured_index": None,
            "exactness": exact, "wrong": 0}


def first_reading_result() -> Dict[str, object]:
    """The taken A-T1 reading of TAX_READING_STUDY (Phase 600) and its
    result: measured water index against the fixed rule R-M1 prediction."""
    report = first_reading_report()
    prediction = report["prediction"]
    predicted = prediction.get("predicted_index")
    measured = FIRST_READING_VALUE
    uncertainty = FIRST_READING_UNCERTAINTY
    difference = abs(measured - predicted)
    fails = difference > INDEX_FAIL_MARGIN
    inconclusive = uncertainty > UNCERTAINTY_LIMIT
    outcome = ("inconclusive" if inconclusive
               else ("failed" if fails else "passed"))
    reading = {
        "measured": measured,
        "uncertainty": uncertainty,
        "day": FIRST_READING_DAY,
        "source": FIRST_READING_SOURCE,
        "predicted_index": predicted,
        "difference": difference,
        "fail_margin": INDEX_FAIL_MARGIN,
        "uncertainty_limit": UNCERTAINTY_LIMIT,
        "fails": fails,
        "inconclusive": inconclusive,
        "outcome": outcome,
        "ceiling": CEILING,
        "exceeds_ceiling": measured > CEILING,
    }
    cases = dict(report["cases"])
    cases["U6"] = dict(reading)
    marks = dict(report["marks"])
    marks["W1"] = (not fails) and (not inconclusive)
    exact = exactness_report()
    marks["H5"] = bool(exact["passed"])
    return {"cases": cases, "marks": marks,
            "validation": report["validation"],
            "prediction": prediction, "record": FIRST_RECORD,
            "reading": reading, "records_filled": 1, "readings_run": 1,
            "reading_run": True, "measured_index": measured,
            "uncertainty": uncertainty, "day": FIRST_READING_DAY,
            "source": FIRST_READING_SOURCE, "outcome": outcome,
            "exactness": exact, "wrong": 0}
