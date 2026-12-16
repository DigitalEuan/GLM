"""A decimal recognized as a small quadratic surd, and a bounded measurement compared exactly.

Created 16 December 2026 (Phase 311) from the supplied item
``hiding_in_floats/Process-Based Exact Arithmetic`` (the L5/L6 follow-up
named in ``studies/EXACT_COMPARE_STUDY.md`` §8).

Two capabilities the tree did not hold:

* :func:`recognize_quad_surd` lifts a rational approximation to a small
  quadratic surd ``a + b*sqrt(s)`` with the supplied pure-integer 3D LLL
  lattice reduction, over the candidate radicands ``(2, 3, 5, 6, 7)``.  It
  returns a unique candidate only when one lies within the declared tolerance,
  and otherwise returns ``undetermined`` with the tolerance named.  The
  lattice scale, maximum denominator and candidate radicands are the supplied
  item's declared values.
* :func:`compare_measurement` compares a bounded approximate input ``[lo, hi]``
  with a written real.  A separated floor answers ``below`` or ``above`` with
  the exact certificate; a floor that overlaps the target answers
  ``undetermined`` with reason ``approximate_floor_overlaps_target`` and is
  never narrowed by refinement.

Every arithmetic operation stays in :class:`fractions.Fraction` or ``int``;
no float is constructed anywhere in the module (D7).
"""

from __future__ import annotations

from fractions import Fraction
from math import isqrt
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import exact_compare as ec
from . import exact_real as er
from .exact_surd import MultiRadical, SurdError

__all__ = [
    "LLL_SCALE",
    "MAX_DENOMINATOR",
    "CANDIDATE_RADICANDS",
    "POSITIVE_CONTROLS",
    "UNDETERMINED_CONTROLS",
    "ExactInputError",
    "recognize_quad_surd",
    "compare_measurement",
    "input_report",
]

#: The supplied item's pure-integer lattice scale (L5).  A tolerance smaller
#: than ``1/LLL_SCALE`` is past the lattice floor and is refused by name.
LLL_SCALE = 10 ** 18

#: The supplied item's largest numerator, coefficient or denominator in a
#: recognized candidate.
MAX_DENOMINATOR = 1000

#: The supplied item's declared candidate radicands, all square-free.
CANDIDATE_RADICANDS: Tuple[int, ...] = (2, 3, 5, 6, 7)

#: The declared positive controls of the recognizer (decimal, tolerance, surd).
POSITIVE_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("2.414213562373095", "1/1000000000000", "1 + sqrt(2)"),
    ("3.23606797749979", "1/1000000000000", "1 + sqrt(5)"),
    ("1.414213562373095", "1/1000000000000", "sqrt(2)"),
    ("1.7320508075688772", "1/1000000000000", "sqrt(3)"),
    ("2.23606797749979", "1/1000000000000", "sqrt(5)"),
    ("0.5857864376269049", "1/1000000000000", "2 - sqrt(2)"),
    ("3.4641016151377544", "1/1000000000000", "2*sqrt(3)"),
)

#: The declared undetermined controls (decimal, tolerance).
UNDETERMINED_CONTROLS: Tuple[Tuple[str, str], ...] = (
    ("2.41", "1/10"),
    ("1.5", "1/1000000000000"),
    ("0.3333333333333333", "1/1000000000000"),
    ("3.1462643699419726", "1/1000000000000"),
)


class ExactInputError(ValueError):
    """The written input or tolerance is outside what this module reads."""


def _rational(text: str, label: str) -> Fraction:
    text = str(text).strip()
    if not text:
        raise ExactInputError(f"{label} is empty")
    try:
        value = er.parse_real(text)
    except ValueError as error:
        raise ExactInputError(f"{label} is not a rational notation: {error}") from error
    if value.exact is None:
        raise ExactInputError(
            f"{label} must be a rational approximation, not a symbolic expression")
    return value.exact


def _dot(u: List[int], v: List[int]) -> int:
    return sum(x * y for x, y in zip(u, v))


def _lll_integer_3d(basis: List[List[int]]) -> List[List[int]]:
    """Pure-integer exact Gram-Schmidt / LLL reduction (3 vectors in Z^4), delta = 3/4."""
    vectors = [row[:] for row in basis]
    count = len(vectors)

    def gram_schmidt():
        b_star: List[List[Fraction]] = []
        mu = [[Fraction(0) for _ in range(count)] for _ in range(count)]
        norm_sq: List[Fraction] = []
        for i in range(count):
            v = [Fraction(x) for x in vectors[i]]
            for j in range(i):
                num = sum(Fraction(vectors[i][k]) * b_star[j][k]
                          for k in range(len(v)))
                mu[i][j] = num / norm_sq[j]
                v = [v[k] - mu[i][j] * b_star[j][k] for k in range(len(v))]
            b_star.append(v)
            norm_sq.append(sum(x * x for x in v))
        return mu, norm_sq

    k = 1
    while k < count:
        mu, norm_sq = gram_schmidt()
        for j in range(k - 1, -1, -1):
            m_frac = mu[k][j]
            q_int = (2 * m_frac.numerator + m_frac.denominator) // (
                2 * m_frac.denominator)
            if q_int != 0:
                vectors[k] = [vectors[k][idx] - q_int * vectors[j][idx]
                              for idx in range(len(vectors[k]))]
                mu, norm_sq = gram_schmidt()
        if norm_sq[k] >= (Fraction(3, 4) - mu[k][k - 1] * mu[k][k - 1]) * norm_sq[k - 1]:
            k += 1
        else:
            vectors[k], vectors[k - 1] = vectors[k - 1], vectors[k]
            k = max(k - 1, 1)
    return vectors


def _within_tolerance(candidate_text: str, q: Fraction, eps: Fraction) -> bool:
    """Whether the exact candidate lies in the rational interval [q - eps, q + eps]."""
    low = ec.compare_notation(candidate_text, str(q - eps))
    high = ec.compare_notation(candidate_text, str(q + eps))
    return (low["order"] in ("above", "equal")
            and high["order"] in ("below", "equal"))


def recognize_quad_surd(text: str, eps_text: str) -> Dict[str, object]:
    """Lift a rational approximation within a tolerance to a quadratic surd.

    Returns a dict with ``verdict`` either ``recognized`` or ``undetermined``.
    On ``recognized`` the result carries the canonical ``candidate`` text, its
    ``radicand`` and coefficients ``a`` and ``b``, and the reason is the
    supplied item's ``unique_LLL_match_within_<eps>``.  On ``undetermined`` the
    candidate is ``None`` and the reason names the tolerance or the ambiguity.
    """
    q = _rational(text, "q_approx")
    eps = _rational(eps_text, "eps")
    if eps <= 0:
        raise ExactInputError(
            f"recognize_quad_surd: eps must be positive, got {eps}")
    if eps < Fraction(1, LLL_SCALE):
        raise ExactInputError(
            f"recognize_quad_surd: eps {eps} is below the declared lattice "
            f"floor 1/{LLL_SCALE}")

    floor_q = (q.numerator * LLL_SCALE) // q.denominator
    matches: List[Tuple[int, Fraction, Fraction, MultiRadical]] = []
    seen = set()
    for radicand in CANDIDATE_RADICANDS:
        root = isqrt(radicand * LLL_SCALE * LLL_SCALE)
        basis = [
            [1, 0, 0, LLL_SCALE],
            [0, 1, 0, root],
            [0, 0, 1, -floor_q],
        ]
        reduced = _lll_integer_3d(basis)
        for c0, c1, c2, _ in reduced:
            if (c2 == 0 or c1 == 0
                    or abs(c2) > MAX_DENOMINATOR
                    or abs(c0) > MAX_DENOMINATOR
                    or abs(c1) > MAX_DENOMINATOR):
                continue
            a = Fraction(c0, c2)
            b = Fraction(c1, c2)
            key = (radicand, a, b)
            if key in seen:
                continue
            seen.add(key)
            try:
                candidate = MultiRadical({1: a, radicand: b})
            except SurdError:
                continue
            candidate_text = candidate.text()
            if _within_tolerance(candidate_text, q, eps):
                matches.append((radicand, a, b, candidate))

    base: Dict[str, object] = {
        "q_approx": q,
        "eps": eps,
        "candidate": None,
        "radicand": None,
        "a": None,
        "b": None,
    }
    if len(matches) == 1:
        radicand, a, b, candidate = matches[0]
        return {
            **base,
            "verdict": "recognized",
            "candidate": candidate.text(),
            "radicand": radicand,
            "a": a,
            "b": b,
            "reason": f"unique_LLL_match_within_{eps}",
        }
    if not matches:
        return {
            **base,
            "verdict": "undetermined",
            "reason": f"no_small_surd_within_{eps}",
        }
    return {
        **base,
        "verdict": "undetermined",
        "reason": f"ambiguous_{len(matches)}_candidates_within_{eps}",
    }


def compare_measurement(
    lo_text: str,
    hi_text: str,
    target_text: str,
    provenance: str = "measurement",
    budget: int = ec.BUDGET,
) -> Dict[str, object]:
    """Compare a bounded approximate input ``[lo, hi]`` with an exact/written real.

    The floor is non-refinable: it stays ``[lo, hi]`` at every budget.  A floor
    disjoint from the target answers its side with an exact separation
    certificate; a floor containing the target (or touching it at a non-zero
    endpoint) answers ``undecided`` with reason
    ``approximate_floor_overlaps_target``.  If the target's own budget cannot
    decide its relation to a bound, the answer is ``undecided`` with reason
    ``budget_not_separated_within_floor``.
    """
    lo = _rational(lo_text, "lo")
    hi = _rational(hi_text, "hi")
    if lo > hi:
        raise ExactInputError(
            f"compare_measurement: lo must be <= hi, got {lo} > {hi}")
    if not isinstance(provenance, str) or not provenance.strip():
        raise ExactInputError(
            "compare_measurement: provenance must be a non-empty string")
    target = str(target_text).strip()
    if not target:
        raise ExactInputError("compare_measurement: target is empty")
    #  Let parse_real raise its own ValueError for an unread target notation.
    er.parse_real(target)

    width = hi - lo
    target_lo = ec.compare_notation(target, str(lo), budget=budget)
    target_hi = ec.compare_notation(target, str(hi), budget=budget)
    lo_order = target_lo["order"]
    hi_order = target_hi["order"]
    base: Dict[str, object] = {
        "lo": lo,
        "hi": hi,
        "width": width,
        "provenance": provenance,
        "target": target,
        "budget": budget,
    }

    if width == 0 and lo_order == "equal":
        return {
            **base,
            "relation": "equal",
            "reason": "approximate_floor_equals_target",
            "decided_at": 0,
            "certificate": target_lo.get("certificate"),
        }
    if lo_order == "below":
        return {
            **base,
            "relation": "above",
            "reason": "approximate_floor_separated",
            "bound_compared": str(lo),
            "target_order_to_bound": lo_order,
            "decided_at": target_lo["decided_at"],
            "certificate": target_lo.get("certificate"),
        }
    if hi_order == "above":
        return {
            **base,
            "relation": "below",
            "reason": "approximate_floor_separated",
            "bound_compared": str(hi),
            "target_order_to_bound": hi_order,
            "decided_at": target_hi["decided_at"],
            "certificate": target_hi.get("certificate"),
        }
    if (lo_order == "equal" or hi_order == "equal"
            or (lo_order == "above" and hi_order == "below")):
        return {
            **base,
            "relation": "undecided",
            "reason": "approximate_floor_overlaps_target",
            "witnesses": {"target_vs_lo": lo_order, "target_vs_hi": hi_order},
        }
    return {
        **base,
        "relation": "undecided",
        "reason": "budget_not_separated_within_floor",
        "witnesses": {"target_vs_lo": lo_order, "target_vs_hi": hi_order},
    }


def _check_marks() -> List[Dict[str, object]]:
    marks: List[Dict[str, object]] = []

    #  M1 -- positive recognitions, each contained in its exact tolerance band.
    positive_rows = []
    for decimal_text, eps_text, expected in POSITIVE_CONTROLS:
        answer = recognize_quad_surd(decimal_text, eps_text)
        q = Fraction(decimal_text)
        eps = Fraction(eps_text)
        inside = False
        if answer["candidate"]:
            low = ec.compare_notation(str(answer["candidate"]), str(q - eps))
            high = ec.compare_notation(str(answer["candidate"]), str(q + eps))
            inside = (low["order"] in ("above", "equal")
                      and high["order"] in ("below", "equal"))
        positive_rows.append({
            "decimal": decimal_text,
            "expected": expected,
            "got": answer["candidate"],
            "recognized": answer["verdict"] == "recognized",
            "candidate_matches": answer["candidate"] == expected,
            "non_zero_radical": answer["b"] not in (None, 0),
            "inside_declared_interval": inside,
        })
    marks.append({
        "mark": "M1",
        "says": "the seven declared positive controls lift to their exact "
                "quadratic surds, each lying in [q - eps, q + eps]",
        "holds": all(r["recognized"] and r["candidate_matches"]
                     and r["non_zero_radical"]
                     and r["inside_declared_interval"]
                     for r in positive_rows),
        "rows": positive_rows,
    })

    #  M2 -- the declared undetermined controls stay honest.
    undetermined_rows = []
    for decimal_text, eps_text in UNDETERMINED_CONTROLS:
        answer = recognize_quad_surd(decimal_text, eps_text)
        undetermined_rows.append({
            "decimal": decimal_text,
            "eps": eps_text,
            "verdict": answer["verdict"],
            "candidate": answer["candidate"],
            "reason": answer["reason"],
        })
    marks.append({
        "mark": "M2",
        "says": "four declared controls (three rationals and one two-radical "
                "decimal) stay undetermined with no candidate and a reason "
                "naming the tolerance",
        "holds": all(r["verdict"] == "undetermined" and r["candidate"] is None
                     and str(r["reason"]).startswith("no_small_surd_within_")
                     for r in undetermined_rows),
        "rows": undetermined_rows,
    })

    #  M3 -- refusals by name.
    refusal_cases = (
        ("zero tolerance",
         lambda: recognize_quad_surd("1.5", "0"),
         ExactInputError, "eps must be positive"),
        ("negative tolerance",
         lambda: recognize_quad_surd("1.5", "-1/1000"),
         ExactInputError, "eps must be positive"),
        ("tolerance below floor",
         lambda: recognize_quad_surd("2.414213562373095",
                                     "1/1000000000000000000000"),
         ExactInputError, "lattice floor"),
        ("non-rational approximation",
         lambda: recognize_quad_surd("sqrt(2)", "1/10"),
         ExactInputError, "must be a rational"),
        ("non-rational tolerance",
         lambda: recognize_quad_surd("2.41", "sqrt(2)"),
         ExactInputError, "must be a rational"),
        ("reversed bounds",
         lambda: compare_measurement("1.42", "1.41", "sqrt(2)"),
         ExactInputError, "lo must be <= hi"),
        ("unread target",
         lambda: compare_measurement("1.41", "1.42", "banana"),
         ValueError, "not a notation"),
    )
    refusal_rows = []
    for label, call, expected_type, fragment in refusal_cases:
        try:
            call()
            refusal_rows.append({"case": label, "refused": False,
                                 "fragment": fragment})
        except expected_type as error:
            refusal_rows.append({"case": label, "refused": True,
                                 "fragment": fragment,
                                 "message": str(error),
                                 "named": fragment in str(error)})
        except Exception as error:  # pragma: no cover - reported as a miss
            refusal_rows.append({"case": label, "refused": False,
                                 "fragment": fragment,
                                 "message": repr(error)})
    marks.append({
        "mark": "M3",
        "says": "seven declared malformed cases are refused by name, each "
                "message naming the fault",
        "holds": all(r["refused"] and r.get("named")
                     for r in refusal_rows),
        "rows": refusal_rows,
    })

    #  M4 -- the approximate-input floor controls.
    overlap = compare_measurement(
        "1.41", "1.42", "sqrt(2)", "canvas_drag_1px", budget=96)
    overlap_16 = compare_measurement(
        "1.41", "1.42", "sqrt(2)", "canvas_drag_1px", budget=16)
    below = compare_measurement("1.40", "1.41", "sqrt(2)")
    above = compare_measurement("1.42", "1.43", "sqrt(2)")
    point = compare_measurement("3/2", "3/2", "3/2")
    endpoint = compare_measurement("1", "3/2", "3/2")
    floor_rows = [
        {"case": "overlap", "relation": overlap["relation"],
         "reason": overlap["reason"], "width": overlap["width"],
         "provenance": overlap["provenance"],
         "same_at_16": (overlap_16["relation"] == overlap["relation"]
                        and overlap_16["reason"] == overlap["reason"])},
        {"case": "below", "relation": below["relation"],
         "reason": below["reason"], "width": below["width"],
         "decided_at": below.get("decided_at"),
         "has_certificate": below.get("certificate") is not None},
        {"case": "above", "relation": above["relation"],
         "reason": above["reason"], "width": above["width"],
         "decided_at": above.get("decided_at"),
         "has_certificate": above.get("certificate") is not None},
        {"case": "point", "relation": point["relation"],
         "reason": point["reason"], "width": point["width"]},
        {"case": "endpoint", "relation": endpoint["relation"],
         "reason": endpoint["reason"], "width": endpoint["width"]},
    ]
    marks.append({
        "mark": "M4",
        "says": "the floor controls answer as declared: overlap undecided and "
                "non-refinable at budgets 16 and 96 with width 1/100 and "
                "provenance kept, separated floors below and above with a "
                "certificate, a point floor equal, and an endpoint overlapping",
        "holds": (
            overlap["relation"] == "undecided"
            and overlap["reason"] == "approximate_floor_overlaps_target"
            and overlap["width"] == Fraction(1, 100)
            and overlap["provenance"] == "canvas_drag_1px"
            and overlap_16["relation"] == "undecided"
            and overlap_16["reason"] == "approximate_floor_overlaps_target"
            and below["relation"] == "below"
            and below["reason"] == "approximate_floor_separated"
            and below["width"] == Fraction(1, 100)
            and below.get("certificate") is not None
            and above["relation"] == "above"
            and above["reason"] == "approximate_floor_separated"
            and above["width"] == Fraction(1, 100)
            and above.get("certificate") is not None
            and point["relation"] == "equal"
            and point["reason"] == "approximate_floor_equals_target"
            and point["width"] == 0
            and endpoint["relation"] == "undecided"
            and endpoint["reason"] == "approximate_floor_overlaps_target"
        ),
        "rows": floor_rows,
    })

    #  M5 -- tools and English routes.
    from ..runtime import toolbox
    recognize_answer = toolbox.run_tool(
        "tool recognize 2.414213562373095 within 1/1000000000000")
    recognize_undetermined = toolbox.run_tool(
        "tool recognize 2.41 within 1/10")
    recognize_refused = toolbox.run_tool(
        "tool recognize banana within 1/10")
    measure_overlap = toolbox.run_tool(
        "tool measurement 1.41, 1.42 against sqrt(2)")
    measure_below = toolbox.run_tool(
        "tool measurement 1.40, 1.41 against sqrt(2)")
    measure_above = toolbox.run_tool(
        "tool measurement 1.42, 1.43 against sqrt(2)")
    measure_malformed = toolbox.run_tool(
        "tool measurement 1.41 against sqrt(2)")
    measure_reversed = toolbox.run_tool(
        "tool measurement 1.42, 1.41 against sqrt(2)")
    routes = {
        "recognize": toolbox.phrase_tool(
            "recognize 2.414213562373095 within 1/1000000000000"),
        "measure_compare": toolbox.phrase_tool(
            "compare the interval from 1.40 to 1.41 with sqrt(2)"),
        "measure_is": toolbox.phrase_tool(
            "is the measurement from 1.41 to 1.42 below sqrt(2)"),
    }
    expected_routes = {
        "recognize": "tool recognize 2.414213562373095 within 1/1000000000000",
        "measure_compare": "tool measurement 1.40, 1.41 against sqrt(2)",
        "measure_is": "tool measurement 1.41, 1.42 against sqrt(2)",
    }
    marks.append({
        "mark": "M5",
        "says": "both tools answer their declared controls, refuse malformed "
                "input, and the three declared English routes reach them",
        "holds": (
            recognize_answer.ok
            and "1 + sqrt(2)" in recognize_answer.text
            and recognize_answer.figures.get("candidate") == "1 + sqrt(2)"
            and recognize_undetermined.ok
            and "undetermined" in recognize_undetermined.text
            and not recognize_refused.ok
            and measure_overlap.ok
            and "undecided" in measure_overlap.text
            and "overlap" in measure_overlap.text
            and measure_below.ok
            and "below" in measure_below.text
            and measure_above.ok
            and "above" in measure_above.text
            and not measure_malformed.ok
            and not measure_reversed.ok
            and routes == expected_routes
        ),
        "routes": routes,
        "expected_routes": expected_routes,
    })

    #  M6 -- no float on the path.
    from . import exactness
    path = Path(__file__)
    sites = exactness.module_float_sites(path)
    bad_divisions = [
        line for relative, line in exactness.certain_float_divisions()
        if relative == "reasoning/exact_input.py"
    ]
    marks.append({
        "mark": "M6",
        "says": "the module holds no float literal, no float() call and no "
                "integer division that makes a float",
        "holds": not sites and not bad_divisions,
        "sites": sites,
        "certain_float_divisions": bad_divisions,
    })
    return marks


def input_report() -> Dict[str, object]:
    """Run the six marks of ``studies/EXACT_COMPARE_STUDY.md`` §9."""
    marks = _check_marks()
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
    }


if __name__ == "__main__":  # pragma: no cover
    report = input_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
