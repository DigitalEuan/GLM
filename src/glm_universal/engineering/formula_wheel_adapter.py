"""``glm_universal.engineering.formula_wheel_adapter`` -- a read-only adapter
that runs the formula-wheel study's 41 preregistered cases through four exact
representations.

The session record's Priority 1 asks for the same 41 cases through:

1. the exact standalone reference (``02_glm_formula_wheel_study_v2.py``);
2. raw ``EXT10``;
3. ``EXT10`` plus tensor rank and the ``P``, ``T``, ``C`` gradings;
4. the full 24-coordinate Golay-Leech carrier.

The supplied item is read only: the reference module is loaded with bytecode
writing disabled for the load, so no ``__pycache__`` is written beside it and
the item stays byte-identical; no package register is edited, and the
arithmetic is ``int`` and :class:`~fractions.Fraction` throughout (D7).  This
module does not call ``ensure_physics_relations()`` and does not adopt
``round(float(...))``.

The four layers are deliberately not collapsed to one score.  The raw EXT10
layer agrees with the preregistered dimensional expectations on 41/41 cases
when the standalone reference's explicit-angle policy is the comparator.
Adding tensor rank and parity separates the equations that really are scalar
monomial identities from the vector or contraction laws: 19/41 hold at that
stricter layer and 31/41 agree with the preregistered dimensional
expectation.  The full carrier repeats that strict result and records the
exact 2-adic digit stack and Golay MOG facet attribution for every
mismatch.  The mismatch is a property of the scalar dimensional
preregistration, not hidden by the adapter.

The full carrier uses the standard 24-coordinate basis.  A general physics
carrier is not an integral point of the Leech lattice, so this adapter does
not claim Leech-basis coordinates or any empirical Golay-Leech advantage; it
uses the carrier dimension fixed by the Leech lattice and the Golay MOG
facet geography of the substrate.

*Created 17 December 2026 (Phase 332, owner direction D-008 4.1).*

*Last altered 18 December 2026 (Phase 333: the loader disables bytecode
writing, the protocol hash has one definition, and the case-sense code is
shared).*
"""

from __future__ import annotations

import importlib.util
import sys
from fractions import Fraction
from functools import lru_cache
from math import gcd
from pathlib import Path
from typing import Dict, List, Mapping, Sequence, Tuple

from .. import constants, integrity
from ..data_objects.physics import PhysicsCodec, quantity_by_name
from ..reasoning import verifier
from ..substrate import digit_stack
from . import study, wheels

__all__ = [
    "LAYERS", "FORMULA_PROTOCOL_HASH", "SOURCE_SHA256", "load_reference",
    "reference_layer", "ext10_layer", "rank_parity_layer",
    "full_carrier_layer", "layers_report", "layers_tool_text",
]

#: The four representations in the record's Priority 1 order.
LAYERS: Tuple[str, ...] = (
    "reference", "ext10", "ext10_rank_ptc", "golay_leech")

#: The protocol hash the supplied reference prints for its 41 cases
#: (session record section 11.1), defined once in ``study``.
FORMULA_PROTOCOL_HASH = study.FORMULA_REFERENCE_HASH

#: The supplied reference script's SHA-256 snapshot (session record 11.2).
SOURCE_SHA256 = (
    "c6dfbd098f29163afeecd0ea6f0abc7bb5e1dc92ed3698bd75be37ce37e5d201")

#: The supplied reference script, read only.
SOURCE_NAME = "formula_wheel/02_glm_formula_wheel_study_v2.py"


def _reference_path() -> Path:
    return constants.source_material_item(SOURCE_NAME)


@lru_cache(maxsize=1)
def load_reference():
    """Load the supplied standalone study without writing to the item."""
    path = _reference_path()
    raw = path.read_bytes()
    module_name = "_glm_formula_wheel_reference_v2"
    spec = importlib.util.spec_from_file_location(module_name, path)
    if spec is None or spec.loader is None:
        raise ImportError(f"formula_wheel_adapter: cannot load {path}")
    module = importlib.util.module_from_spec(spec)
    sys.modules[module_name] = module
    previous = sys.dont_write_bytecode
    sys.dont_write_bytecode = True
    try:
        spec.loader.exec_module(module)
    finally:
        sys.dont_write_bytecode = previous
    return module, path, integrity.sha256_hex(raw)


def _expected_dimensional(case) -> bool:
    if case.expected_dimensional_explicit is not None:
        return case.expected_dimensional_explicit
    return case.expected_dimensional


def _quantity(name: str):
    return quantity_by_name(wheels.REGISTER_ALIASES.get(name, name))


def _monomial_sense(monomial):
    """The exact full :class:`verifier.Sense` of a monomial.

    Numeric coefficients are exact in the parser and do not change a
    quantity's dimension, scale, rank or parity, so only the named powers
    enter the sense algebra.
    """
    out = verifier.SCALAR_SENSE
    for name, exponent in monomial.powers:
        q = _quantity(name)
        sense = verifier.Sense(
            tuple(q.exps_ext10), q.scale, q.rank, q.p, q.t, q.c)
        out = out + sense.power(exponent)
    return out


def _case_senses(case):
    lhs, rhs = wheels.parse_equation(case.equation)
    return _monomial_sense(lhs), _monomial_sense(rhs)


def _stack_parameters(lhs: Sequence[Fraction],
                      rhs: Sequence[Fraction]) -> Tuple[int, int]:
    """The least admissible ``(offset, depth)`` for a pair of carriers."""
    den = 1
    for value in list(lhs) + list(rhs):
        value = Fraction(value)
        den = den * value.denominator // gcd(den, value.denominator)
    max_abs = max(
        abs(int(Fraction(value) * den)) for value in list(lhs) + list(rhs))
    return digit_stack.derive_stack_parameters(max_abs)


def _all_cases() -> List[Tuple[object, object]]:
    return [(wheel, case) for wheel in wheels.WHEELS for case in wheel.cases]


def reference_layer() -> Dict[str, object]:
    """Run the exact standalone reference under both angle policies."""
    module, path, digest = load_reference()
    reference_wheels = module.study_wheels()
    reference_cases = [
        (case.id, case.equation)
        for wheel in reference_wheels for case in wheel.cases
    ]
    local_cases = [
        (case.id, case.equation) for _, case in _all_cases()
    ]
    protocol = module.protocol_hash(reference_wheels)
    policies: Dict[str, Dict[str, int]] = {}
    for policy in ("si", "explicit"):
        _, results = module.run_study(policy)
        policies[policy] = {
            "cases": len(results),
            "dimensional_correct": sum(
                1 for result in results if result.dimensional_correct),
            "derivation_correct": sum(
                1 for result in results if result.derivation_correct),
            "errors": sum(1 for result in results if result.error is not None),
        }
    unchanged = integrity.sha256_hex(path.read_bytes()) == digest
    holds = (
        len(reference_cases) == 41
        and reference_cases == local_cases
        and protocol == FORMULA_PROTOCOL_HASH
        and digest == SOURCE_SHA256
        and unchanged
        and all(row["cases"] == 41
                and row["dimensional_correct"] == 41
                and row["derivation_correct"] == 41
                and row["errors"] == 0
                for row in policies.values())
    )
    return {
        "layer": "reference",
        "description": "exact standalone reference script, SI and explicit "
                       "angle policies, read only",
        "cases": len(reference_cases),
        "wheels": len(reference_wheels),
        "protocol_hash": protocol,
        "protocol_hash_matches_record": protocol == FORMULA_PROTOCOL_HASH,
        "source_sha256": digest,
        "source_sha256_matches_record": digest == SOURCE_SHA256,
        "source_unchanged": unchanged,
        "cases_match_local_transcription": reference_cases == local_cases,
        "policies": policies,
        "holds": holds,
    }


def _layer_row(wheel, case, held: bool, expected: bool,
               detail: Mapping[str, object]) -> Dict[str, object]:
    row: Dict[str, object] = {
        "wheel": wheel.id,
        "case": case.id,
        "equation": case.equation,
        "held": held,
        "expected_dimensional": expected,
        "agrees": held == expected,
    }
    row.update(detail)
    return row


def ext10_layer() -> Dict[str, object]:
    """Raw EXT10 dimensional consistency from the physics register."""
    rows: List[Dict[str, object]] = []
    for wheel, case in _all_cases():
        left, right = _case_senses(case)
        residual = {
            axis: str(a - b)
            for axis, a, b in zip(verifier.AXES, left.exps, right.exps)
            if a != b
        }
        expected = _expected_dimensional(case)
        rows.append(_layer_row(
            wheel, case, not residual, expected, {"residual": residual}))
    mismatches = [row["case"] for row in rows if not row["agrees"]]
    return {
        "layer": "EXT10",
        "description": "raw ten-axis EXT10 exponents from the 726-quantity "
                       "physics register",
        "cases": len(rows),
        "held": sum(1 for row in rows if row["held"]),
        "agrees": sum(1 for row in rows if row["agrees"]),
        "mismatches": mismatches,
        "rows": rows,
    }


def _sense_signature(sense) -> Tuple[object, ...]:
    return (sense.exps, sense.rank, sense.p, sense.t, sense.c)


def rank_parity_layer() -> Dict[str, object]:
    """EXT10 plus tensor rank and the P, T and C anomaly fields."""
    rows: List[Dict[str, object]] = []
    for wheel, case in _all_cases():
        left, right = _case_senses(case)
        held = _sense_signature(left) == _sense_signature(right)
        detail = {
            "lhs_rank": left.rank,
            "rhs_rank": right.rank,
            "lhs_p": left.p,
            "rhs_p": right.p,
            "lhs_t": left.t,
            "rhs_t": right.t,
            "lhs_c": left.c,
            "rhs_c": right.c,
        }
        rows.append(_layer_row(
            wheel, case, held, _expected_dimensional(case), detail))
    mismatches = [row["case"] for row in rows if not row["agrees"]]
    return {
        "layer": "EXT10 + rank/P/T/C",
        "description": "the same EXT10 exponents plus tensor rank and the "
                       "register's P, T and C anomaly fields",
        "cases": len(rows),
        "held": sum(1 for row in rows if row["held"]),
        "agrees": sum(1 for row in rows if row["agrees"]),
        "mismatches": mismatches,
        "rows": rows,
    }


def _carriers_round_trip() -> Dict[str, int]:
    """Check the full 24-coordinate codec on every quantity the cases name."""
    names = sorted({
        wheels.REGISTER_ALIASES.get(name, name)
        for wheel, case in _all_cases()
        for monomial in wheels.parse_equation(case.equation)
        for name, _ in monomial.powers
    })
    codec = PhysicsCodec()
    passed = 0
    for name in names:
        quantity = quantity_by_name(name)
        obj = codec.encode(quantity)
        if (len(obj.carrier) == 24 and obj.round_trip_ok()
                and codec.decode(obj) == quantity):
            passed += 1
    return {"checked": len(names), "round_trip": passed}


def full_carrier_layer() -> Dict[str, object]:
    """The full 24-coordinate carrier through the 2-adic digit stack."""
    rows: List[Dict[str, object]] = []
    for wheel, case in _all_cases():
        left, right = _case_senses(case)
        lhs_carrier = verifier.sense_carrier(left, "full")
        rhs_carrier = verifier.sense_carrier(right, "full")
        offset, depth = _stack_parameters(lhs_carrier, rhs_carrier)
        verdict = digit_stack.verify_equation(
            lhs_carrier, rhs_carrier, depth=depth, offset=offset)
        detail = {
            "lhs_rank": left.rank,
            "rhs_rank": right.rank,
            "failing_planes": list(verdict.failing_planes),
            "blamed_facets": list(verdict.blamed_facets),
            "difference_coordinates": [
                verifier.RELATION_LAYOUT[i] for i in range(24)
                if lhs_carrier[i] != rhs_carrier[i]
            ],
            "depth": depth,
            "offset": offset,
        }
        rows.append(_layer_row(
            wheel, case, verdict.holds, _expected_dimensional(case), detail))
    mismatches = [row["case"] for row in rows if not row["agrees"]]
    carriers = _carriers_round_trip()
    return {
        "layer": "full Golay-Leech carrier",
        "description": "24-coordinate carrier in the physics layout, "
                       "expanded on the 2-adic digit stack in the standard "
                       "basis with Golay MOG facet attribution",
        "cases": len(rows),
        "held": sum(1 for row in rows if row["held"]),
        "agrees": sum(1 for row in rows if row["agrees"]),
        "mismatches": mismatches,
        "carriers_checked": carriers["checked"],
        "carriers_round_trip": carriers["round_trip"],
        "rows": rows,
    }


def layers_report() -> Dict[str, object]:
    """All four representations over the same 41 preregistered cases."""
    reference = reference_layer()
    ext10 = ext10_layer()
    rank_parity = rank_parity_layer()
    full = full_carrier_layer()
    holds = (
        reference["holds"]
        and ext10["agrees"] == 41
        and rank_parity["cases"] == 41
        and full["cases"] == 41
        and full["carriers_checked"] == full["carriers_round_trip"]
        and rank_parity["held"] == full["held"]
        and rank_parity["agrees"] == full["agrees"]
    )
    return {
        "cases": 41,
        "wheels": 10,
        "protocol_hash": reference["protocol_hash"],
        "source_sha256": reference["source_sha256"],
        "layers": {
            "reference": reference,
            "ext10": ext10,
            "ext10_rank_ptc": rank_parity,
            "golay_leech": full,
        },
        "held": 41 if holds else 0,
        "of": 41,
        "holds": holds,
    }


def layers_tool_text(report: Mapping[str, object]) -> Dict[str, object]:
    """A short exact summary of :func:`layers_report` for the tool."""
    layers = report["layers"]
    ref = layers["reference"]
    ext = layers["ext10"]
    rank = layers["ext10_rank_ptc"]
    full = layers["golay_leech"]
    si = ref["policies"]["si"]
    explicit = ref["policies"]["explicit"]
    text = (
        f"formula wheel layers: {report['cases']} cases in "
        f"{report['wheels']} wheels, exact and read-only. "
        f"Reference SI: {si['dimensional_correct']}/{si['cases']} "
        f"dimensional, {si['derivation_correct']}/{si['cases']} derivable; "
        f"reference explicit: {explicit['dimensional_correct']}/"
        f"{explicit['cases']} dimensional, {explicit['derivation_correct']}/"
        f"{explicit['cases']} derivable. "
        f"Raw EXT10 agrees on {ext['agrees']}/{ext['cases']}. "
        f"EXT10 + rank/P/T/C holds {rank['held']}/{rank['cases']} and agrees "
        f"on {rank['agrees']}/{rank['cases']}. "
        f"Full 24-coordinate carrier holds {full['held']}/{full['cases']} and "
        f"agrees on {full['agrees']}/{full['cases']}; "
        f"{full['carriers_round_trip']}/{full['carriers_checked']} quantity "
        f"carriers round-trip."
    )
    figures = {
        "cases": report["cases"],
        "wheels": report["wheels"],
        "reference_si_dimensional": si["dimensional_correct"],
        "reference_si_derivation": si["derivation_correct"],
        "reference_explicit_dimensional": explicit["dimensional_correct"],
        "reference_explicit_derivation": explicit["derivation_correct"],
        "raw_ext10_agree": ext["agrees"],
        "rank_ptc_held": rank["held"],
        "rank_ptc_agree": rank["agrees"],
        "full_held": full["held"],
        "full_agree": full["agrees"],
        "carriers_round_trip": full["carriers_round_trip"],
        "protocol_hash": report["protocol_hash"],
    }
    return {"text": text, "figures": figures}


if __name__ == "__main__":  # pragma: no cover
    import json

    report = layers_report()
    print(json.dumps(
        {k: v for k, v in report.items() if k != "layers"},
        indent=2, default=str))
    print(json.dumps(
        {name: {k: v for k, v in layer.items() if k != "rows"}
         for name, layer in report["layers"].items()},
        indent=2, default=str))
