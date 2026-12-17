"""``glm_universal.reasoning.pirg_decide`` -- the capped comparison.

Phase 315, ``studies/EXACT_COMPARE_STUDY.md`` §11.  Carries the
``pirg_lattice`` decision oracle as a capped rational comparison:
``decide(x, boundary, cap)`` returns ``cert_event`` or ``cert_not_event``
with a Farey bracket witness when the bracket forces the order, and
``inconclusive`` when the denominator cap cannot force it.  The event is
``x < boundary``.

*Created 17 December 2026 (Phase 315; declared in
``studies/EXACT_COMPARE_STUDY.md`` §11 before code).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Any, Dict, List, Optional, Tuple

from . import exact_real as er

__all__ = [
    "PHASE", "MARKS", "PirgDecisionError", "stern_brocot_bracket",
    "farey_det", "bracket_contains", "bracket_text", "decide",
    "compare_capped", "tool_text", "capped_report",
]

PHASE: int = 315

MARKS: Tuple[str, ...] = ("C1", "C2", "C3", "C4", "C5", "C6")

_BATTERY: Tuple[Tuple[str, str, int, str, Tuple[int, int, int, int]], ...] = (
    ("1/3", "1/2", 100, "cert_event", (0, 1, 1, 3)),
    ("1/3", "1/3 + 2^-60", 2 ** 30, "cert_event", (0, 1, 1, 3)),
    ("1/3", "1/3 - 2^-60", 2 ** 30, "cert_not_event", (0, 1, 1, 3)),
    ("1000001/1000003", "1/2", 3, "cert_not_event", (2, 3, 1, 1)),
    ("9/20", "2/5", 3, "inconclusive", (1, 3, 1, 2)),
)

_GRID_X: Tuple[Fraction, ...] = tuple(
    Fraction(n, d) for n in range(1, 5) for d in (1, 2, 3, 5)
)
_GRID_BOUNDARY: Tuple[Fraction, ...] = tuple(
    Fraction(n, d) for n in range(-2, 3) for d in (1, 2, 3, 5)
)
_GRID_CAPS: Tuple[int, ...] = tuple(range(1, 21))
_GRID_TOTAL: int = len(_GRID_X) * len(_GRID_BOUNDARY) * len(_GRID_CAPS)


class PirgDecisionError(ValueError):
    """A malformed or non-rational capped-comparison request."""


def stern_brocot_bracket(x: Fraction, cap: int) -> Tuple[int, int, int, int]:
    """Farey bracket ``(a, b, c, d)`` with height cap ``cap``.

    The bracket has ``cb - ad = 1``, and ``x`` lies between ``a/b`` and
    ``c/d`` inclusive; ``d = 0`` denotes the right ray at infinity.
    """
    if not isinstance(cap, int) or isinstance(cap, bool):
        raise PirgDecisionError("cap must be a positive integer")
    if cap < 1:
        raise PirgDecisionError("cap must be a positive integer")
    if not isinstance(x, Fraction):
        raise PirgDecisionError("the capped oracle reads exact rationals only")
    if x < 0:
        raise PirgDecisionError("the capped oracle reads non-negative rationals")
    a, b, c, d = 0, 1, 1, 0
    while True:
        m_num, m_den = a + c, b + d
        if m_den > cap:
            return (a, b, c, d)
        if x.numerator * m_den == x.denominator * m_num:
            return (a, b, m_num, m_den)
        if x.numerator * m_den > x.denominator * m_num:
            a, b = m_num, m_den
        else:
            c, d = m_num, m_den


def farey_det(bracket: Tuple[int, int, int, int]) -> int:
    """The determinant ``cb - ad`` of a Farey bracket."""
    a, b, c, d = bracket
    return c * b - a * d


def bracket_contains(bracket: Tuple[int, int, int, int], x: Fraction) -> bool:
    """Whether ``x`` lies inside the closed bracket (right ray included)."""
    a, b, c, d = bracket
    lo = Fraction(a, b)
    if x < lo:
        return False
    if d == 0:
        return True
    hi = Fraction(c, d)
    return x <= hi


def bracket_text(bracket: Tuple[int, int, int, int]) -> str:
    """``[a/b, c/d]``, with ``c/0`` for the right ray at infinity."""
    a, b, c, d = bracket
    return f"[{a}/{b}, {c}/{d}]"


def decide(x: Fraction, boundary: Fraction, cap: int) -> Tuple[str, Tuple[int, int, int, int]]:
    """Return ``(verdict, bracket)`` for the event ``x < boundary``."""
    if not isinstance(boundary, Fraction):
        raise PirgDecisionError("the capped oracle reads exact rationals only")
    if x < 0:
        raise PirgDecisionError("the capped oracle reads non-negative rationals")
    bracket = stern_brocot_bracket(x, cap)
    a, b, c, d = bracket
    lo = Fraction(a, b)
    hi = Fraction(c, d) if d else None
    if lo == x or (hi is not None and hi == x):
        verdict = "cert_event" if x < boundary else "cert_not_event"
        return verdict, bracket
    if lo == boundary:
        return "cert_not_event", bracket
    if hi is not None and hi == boundary:
        return "cert_event", bracket
    if hi is not None and hi < boundary:
        return "cert_event", bracket
    if lo > boundary:
        return "cert_not_event", bracket
    return "inconclusive", bracket


def _exact_rational(text: str) -> Fraction:
    try:
        state = er.parse_real(str(text).strip())
    except ValueError as error:
        raise PirgDecisionError(str(error)) from None
    if state.exact is None:
        raise PirgDecisionError(
            f"{str(text).strip()!r} is not an exact rational, and the capped "
            "oracle reads exact rationals only")
    return state.exact


def compare_capped(left: str, right: str, cap: int) -> Dict[str, Any]:
    """Capped comparison of two exact rationals, with its witness."""
    if not isinstance(cap, int) or isinstance(cap, bool) or cap < 1:
        raise PirgDecisionError("cap must be a positive integer")
    x = _exact_rational(left)
    boundary = _exact_rational(right)
    verdict, bracket = decide(x, boundary, cap)
    det = farey_det(bracket)
    exact_order = "below" if x < boundary else ("equal" if x == boundary else "above")
    exact_verdict = "cert_event" if x < boundary else "cert_not_event"
    sound = (verdict == "inconclusive"
             or (verdict == exact_verdict
                 and (verdict == "cert_event") == (x < boundary)))
    return {
        "left": str(left).strip(),
        "right": str(right).strip(),
        "left_rational": f"{x.numerator}/{x.denominator}",
        "right_rational": f"{boundary.numerator}/{boundary.denominator}",
        "cap": cap,
        "verdict": verdict,
        "status": "inconclusive" if verdict == "inconclusive" else "certified",
        "bracket": list(bracket),
        "witness": bracket_text(bracket),
        "determinant": det,
        "contains": bracket_contains(bracket, x),
        "sound": sound,
        "exact_order": exact_order,
    }


def tool_text(answer: Dict[str, Any]) -> str:
    left, right, cap = answer["left"], answer["right"], answer["cap"]
    if answer["status"] == "inconclusive":
        return (
            f"capped compare at cap {cap}: {left} against {right} is "
            f"inconclusive -- the bracket {answer['witness']} straddles the "
            f"boundary, so cap {cap} cannot certify the order."
        )
    relation = "is below" if answer["verdict"] == "cert_event" else "is not below"
    return (
        f"capped compare at cap {cap}: {left} {relation} {right} "
        f"({answer['verdict']}), witness {answer['witness']}, determinant "
        f"{answer['determinant']}; the Farey bracket forces the answer."
    )


def capped_report() -> Dict[str, object]:
    """Recompute marks C1-C6 of ``studies/EXACT_COMPARE_STUDY.md`` §11."""
    from ..runtime import toolbox
    from . import exact_compare as ec
    from . import exactness
    from pathlib import Path

    # C1 -- the five supplied battery cases
    battery_rows: List[Dict[str, Any]] = []
    c1 = True
    for left, right, cap, expected_verdict, expected_bracket in _BATTERY:
        answer = compare_capped(left, right, cap)
        ok = (answer["verdict"] == expected_verdict
              and tuple(answer["bracket"]) == expected_bracket)
        battery_rows.append({
            "left": left, "right": right, "cap": cap,
            "verdict": answer["verdict"],
            "witness": answer["witness"],
            "expected": expected_verdict,
            "expected_witness": bracket_text(expected_bracket),
            "passed": ok,
        })
        c1 = c1 and ok

    # C2 -- soundness over the declared finite rational grid
    checked = 0
    wrong = 0
    bad_witness = 0
    for x in _GRID_X:
        for boundary in _GRID_BOUNDARY:
            for cap in _GRID_CAPS:
                checked += 1
                verdict, bracket = decide(x, boundary, cap)
                if verdict != "inconclusive":
                    truth = "cert_event" if x < boundary else "cert_not_event"
                    if verdict != truth:
                        wrong += 1
                if abs(farey_det(bracket)) != 1 or not bracket_contains(bracket, x):
                    bad_witness += 1
    c2 = (checked == _GRID_TOTAL and wrong == 0 and bad_witness == 0)

    # C3 -- cap is the capability
    coarse = compare_capped("9/20", "2/5", 3)
    fine = compare_capped("9/20", "2/5", 20)
    c3 = (
        coarse["verdict"] == "inconclusive"
        and coarse["exact_order"] == "above"
        and fine["verdict"] == "cert_not_event"
    )

    # C4 -- tool, refusals and English routes
    r1 = toolbox.run_tool("tool compare capped 100 1/3, 1/2")
    r2 = toolbox.run_tool("tool compare capped 3 9/20, 2/5")
    bad_caps = [
        toolbox.run_tool(f"tool compare capped {bad} 1/3, 1/2")
        for bad in ("0", "-1", "abc")
    ]
    missing = toolbox.run_tool("tool compare capped 1/3, 1/2")
    irrational = toolbox.run_tool("tool compare capped 100 pi, 1/2")
    negative = toolbox.run_tool("tool compare capped 100 -1, 1/2")
    route_below = toolbox.phrase_tool("is 9/20 below 2/5 at cap 3")
    route_compare = toolbox.phrase_tool("compare 1/3 and 1/2 at cap 100")
    c4 = (
        r1.ok and "cert_event" in r1.text and "witness" in r1.text
        and r2.ok and "inconclusive" in r2.text
        and "exact_order" not in r2.figures
        and all(not result.ok and "refused" in result.text for result in bad_caps)
        and not missing.ok and "cap" in missing.text
        and not irrational.ok and "exact rational" in irrational.text
        and not negative.ok and "non-negative" in negative.text
        and route_below == "tool compare capped 3 9/20, 2/5"
        and route_compare == "tool compare capped 100 1/3, 1/2"
    )

    # C5 -- no float site or certain float division
    path = Path(__file__)
    float_sites = exactness.module_float_sites(path)
    bad_divisions = exactness.module_certain_float_divisions(path)
    c5 = not float_sites and not bad_divisions

    # C6 -- ordinary comparison unchanged
    ordinary = ec.compare_report()
    r3 = toolbox.run_tool("tool compare 1/3 + 2^-60, 1/3")
    r4 = toolbox.run_tool("tool compare 1/3, 1/2")
    c6 = (
        bool(ordinary["holds"])
        and int(ordinary["held"]) == 5 and int(ordinary["of"]) == 5
        and r3.ok and "is above" in r3.text
        and r4.ok and "is below" in r4.text
        and toolbox.phrase_tool("is 1/3 below 1/2") == "tool compare 1/3, 1/2"
    )

    marks = [
        {"mark": "C1", "holds": c1,
         "says": "the five supplied battery cases come out exactly"},
        {"mark": "C2", "holds": c2,
         "says": "the capped oracle is sound over the declared rational grid"},
        {"mark": "C3", "holds": c3,
         "says": "cap 3 is inconclusive while cap 20 certifies 9/20 against 2/5"},
        {"mark": "C4", "holds": c4,
         "says": "tool, refusals and two English routes answer"},
        {"mark": "C5", "holds": c5,
         "says": "no float site or certain float division"},
        {"mark": "C6", "holds": c6,
         "says": "the ordinary comparison and its five marks are unchanged"},
    ]
    held = sum(1 for mark in marks if mark["holds"])
    return {
        "phase": PHASE,
        "marks_declared": list(MARKS),
        "marks": marks,
        "held": held,
        "of": len(MARKS),
        "holds": held == len(MARKS),
        "battery": battery_rows,
        "grid": {
            "x_values": len(_GRID_X),
            "boundaries": len(_GRID_BOUNDARY),
            "caps": len(_GRID_CAPS),
            "checked": checked,
            "wrong": wrong,
            "bad_witness": bad_witness,
        },
        "controls": {
            "coarse": coarse,
            "fine": fine,
            "tool_event": r1.text,
            "tool_inconclusive": r2.text,
            "routes": {"below": route_below, "compare": route_compare},
        },
        "float_sites": float_sites,
        "bad_divisions": bad_divisions,
    }
