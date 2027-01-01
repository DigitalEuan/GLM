"""``glm_universal.reasoning.tax_index`` -- the anchor-free TAX index law
under the settled gates: exact codeword spectrum, ceiling and refusals.

Decision D-028 fixes the tick budget at ``24 + 8Q``.  Decision D-029 fixes the
tax spectrum as the codeword tax ``T = wQ`` for the nonzero Golay weights
``w in {8, 12, 16, 24}``, with ``Q = Y + 1/8``: the vacuum is ``w = 8`` at
``T = 8Q`` and the hard ceiling is ``w = 24`` at ``T = 24Q``.  The anchor-free
law is ``n(T) = (24 + T) / (24 + 8Q)``.  Integer TAX is retired.

No material reading is possible here: the rule that assigns TAX to a real
medium and material data fixed independently of the index are missing, so
:func:`medium_reading` refuses by name and never infers TAX from an index.

All arithmetic is ``Fraction`` (D7); ``Q`` is imported from
:mod:`glm_universal.reasoning.coherence` (D21).

*Created 1 January 2027 (Phase 596: implementation of TAX_INDEX_LAW_STUDY,
declared before this module existed).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Dict, Optional, Tuple

from . import exactness as _exactness
from .coherence import Q, decimal_str

F = Fraction

#: The locked tick budget of D-028: ``24 + 8Q`` ticks per cell.
BUDGET: Fraction = 24 + 8 * Q

#: The nonzero Golay codeword weights admitted by D-029.
CODEWORD_WEIGHTS: Tuple[int, ...] = (8, 12, 16, 24)

#: The codeword tax of each admitted weight: ``T = wQ``.
CODEWORD_TAXES: Dict[int, Fraction] = {w: w * Q for w in CODEWORD_WEIGHTS}

#: The hard ceiling of the codeword spectrum, ``w = 24``.
CEILING: Fraction = (24 + 24 * Q) / BUDGET

#: The retired integer-TAX ceiling (``T <= 24``), kept for contrast only.
RETIRED_INTEGER_CEILING: Fraction = 48 / BUDGET


def code_tax(weight: int) -> Fraction:
    """The codeword tax ``T = wQ`` for an admitted nonzero Golay weight."""
    if weight not in CODEWORD_WEIGHTS:
        raise ValueError(
            f"tax spectrum: weight {weight} is not a nonzero Golay codeword "
            f"weight (one of {', '.join(str(w) for w in CODEWORD_WEIGHTS)})")
    return CODEWORD_TAXES[weight]


def index_of(tax: Fraction, spectrum: str = "codeword") -> Fraction:
    """The anchor-free index at a declared codeword tax.

    Only the codeword spectrum of D-029 is declared.  Any other spectrum name
    or any tax that is not exactly ``wQ`` for an admitted weight is refused.
    """
    if spectrum != "codeword":
        raise ValueError(
            "tax spectrum: only the codeword spectrum is declared (D-029); "
            f"the {spectrum!r} spectrum is not admitted (integer TAX is retired)")
    value = F(tax)
    for weight in CODEWORD_WEIGHTS:
        if value == CODEWORD_TAXES[weight]:
            return (24 + value) / BUDGET
    raise ValueError(
        f"tax spectrum: {value} is not a codeword tax wQ for a nonzero Golay "
        f"weight (one of {', '.join(str(w) for w in CODEWORD_WEIGHTS)})")


def index_for_weight(weight: int) -> Fraction:
    """The anchor-free index ``(24 + wQ)/(24 + 8Q)`` for weight ``w``."""
    return index_of(code_tax(weight))


def ceiling() -> Fraction:
    """The codeword-spectrum ceiling ``(24 + 24Q)/(24 + 8Q)``."""
    return CEILING


def retired_integer_ceiling() -> Fraction:
    """The retired integer-TAX ceiling ``48/(24 + 8Q)``, for contrast only."""
    return RETIRED_INTEGER_CEILING


def medium_reading(medium: str) -> Dict[str, object]:
    """Refuse a TAX reading for a real medium until the missing data exist."""
    return {
        "status": "refused",
        "answer": None,
        "reason": "material_data_missing",
        "medium": medium,
        "detail": (
            f"no TAX reading for {medium!r}: the rule that assigns TAX to the "
            "medium and material data fixed independently of the index are "
            "missing; a measured index is never used to infer TAX"),
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan of this module."""
    sites = _exactness.module_float_sites(Path(__file__).resolve())
    divisions = list(_exactness.module_certain_float_divisions(
        Path(__file__).resolve()))
    return {"passed": not sites and not divisions, "float_sites": sites,
            "certain_float_divisions": divisions}


def _refusal(call) -> str:
    try:
        call()
    except ValueError as exc:
        return str(exc)
    return ""


def tax_index_report() -> Dict[str, object]:
    """The declared cases C1-C6, the marks H1-H5 and the exactness scan
    (Phase 596, TAX_INDEX_LAW_STUDY)."""
    n8 = index_for_weight(8)
    n12 = index_for_weight(12)
    n16 = index_for_weight(16)
    n24 = index_for_weight(24)
    taxes = [code_tax(w) for w in CODEWORD_WEIGHTS]
    r_weight = [_refusal(lambda w=w: code_tax(w)) for w in (0, 4, 20)]
    r_integer = _refusal(lambda: index_of(Q, spectrum="integer"))
    r_other_tax = _refusal(lambda: index_of(F(8)))
    reading = medium_reading("diamond")
    exact = exactness_report()
    cases = {
        "C1": {"tax_is_8Q": taxes[0] == 8 * Q, "index": decimal_str(n8, 6),
               "exact_one": n8 == 1},
        "C2": {"index": decimal_str(n12, 6),
               "exact": n12 == (24 + 12 * Q) / BUDGET},
        "C3": {"index": decimal_str(n16, 6),
               "exact": n16 == (24 + 16 * Q) / BUDGET},
        "C4": {"index": decimal_str(n24, 6),
               "equals_ceiling": n24 == ceiling(),
               "retired_integer": decimal_str(retired_integer_ceiling(), 6),
               "below_retired": n24 < retired_integer_ceiling(),
               "below_two": n24 < 2},
        "C5": {"weight_refusals": r_weight, "integer_refusal": r_integer,
               "other_tax_refusal": r_other_tax},
        "C6": {"reading": reading},
    }
    marks = {
        "H1": (BUDGET == 24 + 8 * Q
               and all(taxes[i] == w * Q for i, w in enumerate(CODEWORD_WEIGHTS))
               and cases["C1"]["tax_is_8Q"] and cases["C1"]["exact_one"]),
        "H2": (cases["C2"]["index"] == "1.057479"
               and cases["C3"]["index"] == "1.114959"
               and cases["C2"]["exact"] and cases["C3"]["exact"]
               and n8 < n12 < n16 < n24),
        "H3": (cases["C4"]["index"] == "1.229919"
               and cases["C4"]["equals_ceiling"]
               and cases["C4"]["retired_integer"] == "1.770080"
               and cases["C4"]["below_retired"] and cases["C4"]["below_two"]),
        "H4": (all(bool(text) for text in r_weight)
               and bool(r_integer) and bool(r_other_tax)
               and reading.get("reason") == "material_data_missing"
               and reading.get("answer") is None),
        "H5": bool(exact["passed"]),
    }
    return {"cases": cases, "marks": marks, "exactness": exact, "wrong": 0}
