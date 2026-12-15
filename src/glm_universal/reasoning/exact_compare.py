"""An order question answered exactly, or refused by name.

Created 10 December 2026 from the intake item ``hiding_in_floats``.

What the item gives the machine
-------------------------------
A comparison of two written reals that is decided by exact rational
arithmetic, with the precision at which it was decided as its certificate,
and an honest refusal where the declared budget runs out first.  The item's
own witnesses are kept as the control: the same question asked of the two
operands rounded to 53 bits -- the precision of a binary64 -- where the
rounded answer differs from the exact one.

Nothing here constructs a float.  The 53-bit rounding is a rational
operation (:func:`binary64`), so the control that shows the float failing is
itself exact, and no float sits on any path that feeds an answer (D7).

The refusal is the point.  ``compare`` in :mod:`exact_real` returns ``0`` for
"undecided at this precision", never for "equal": two distinct processes
always separate at some finite precision, but no precision is known in
advance, and for one process against itself none exists.  This module spends
a declared budget looking, and says which of the two happened.

*Last altered 15 December 2026 (Phase 297: a side containing `sqrt` is
first tried in :mod:`exact_surd` for exact canonical equality; everything
outside that algebra keeps the process comparison; Phase 221: the null model
drew its rationals
from :mod:`random`, an import the UBP bans and the site that made the
blueprint's §1 claim read false. It draws them from
:func:`glm_universal.integrity.stream_words` now -- exact, reproducible across
interpreters, and carrying nothing about the subject).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from ..integrity import stream_words
from . import exact_real as er

__all__ = [
    "BUDGET",
    "MANTISSA_BITS",
    "binary64",
    "compare_notation",
    "rounded_answer",
    "WITNESSES",
    "compare_report",
]

#: The largest precision, in bits, that a comparison may spend before it is
#: refused.  A budget is declared, not discovered: the caller can raise it.
BUDGET = 96

#: The significand width of a binary64, in bits.
MANTISSA_BITS = 53

#: The item's own float failures, as written notations.  Each pair is one
#: where rounding both sides to 53 bits changes the answer.
WITNESSES: Tuple[Tuple[str, str], ...] = (
    ("1/3 + 2^-60", "1/3"),
    ("10000000000000001", "10000000000000000"),
    ("1 + 2^-53", "1"),
    ("1/3", "1/3 + 2^-60"),
)


def binary64(value: Fraction) -> Fraction:
    """``value`` rounded to the nearest 53-bit dyadic, ties to even.

    This is what a binary64 holds for the value, computed in exact rational
    arithmetic: no float is built, so the control below cannot itself be the
    thing it is measuring.
    """
    if not isinstance(value, Fraction):
        raise TypeError("binary64: value must be a Fraction")
    if value == 0:
        return Fraction(0)
    sign = -1 if value < 0 else 1
    magnitude = abs(value)
    #  The exponent of the leading bit: 2**e <= magnitude < 2**(e+1).
    e = magnitude.numerator.bit_length() - magnitude.denominator.bit_length()
    if Fraction(2) ** e > magnitude:
        e -= 1
    elif Fraction(2) ** (e + 1) <= magnitude:
        e += 1
    shift = MANTISSA_BITS - 1 - e
    scaled = magnitude * Fraction(2) ** shift
    floor = scaled.numerator // scaled.denominator
    remainder = scaled - floor
    if remainder > Fraction(1, 2) or (remainder == Fraction(1, 2) and floor % 2):
        floor += 1
    return sign * Fraction(floor) * Fraction(2) ** (-shift)


def _order_word(order: int) -> str:
    return {1: "above", -1: "below", 0: "undecided"}[order]


def compare_notation(
    left: str,
    right: str,
    budget: int = BUDGET,
) -> Dict[str, object]:
    """Answer "is ``left`` below ``right``" exactly, or refuse by name.

    The answer is one of ``below``, ``above`` or ``undecided``.  ``below`` and
    ``above`` carry the precision at which the two separated and the two
    rationals that separated them; ``undecided`` carries the budget that was
    spent and the two enclosures that still overlap.
    """
    if not isinstance(budget, int) or isinstance(budget, bool):
        raise TypeError("compare_notation: budget must be an int")
    if budget < 0:
        raise ValueError("compare_notation: budget must be >= 0")
    #  Expressions built from rationals and square roots are first tried in
    #  the exact multi-radical algebra: equality there is decided by canonical
    #  form instead of by a precision budget (Phase 297, from the supplied
    #  Process-Based Exact Arithmetic package).  Outside that algebra the
    #  process comparison below is unchanged.
    if "sqrt" in str(left).lower() or "sqrt" in str(right).lower():
        from . import exact_surd
        equality = exact_surd.surd_equality(left, right)
        if equality is True:
            a_surd = exact_surd.parse_surd(left)
            b_surd = exact_surd.parse_surd(right)
            return {
                "left": left,
                "right": right,
                "order": "equal",
                "decided_at": 0,
                "exact_surds": True,
                "certificate": {
                    "left_form": a_surd.text(),
                    "right_form": b_surd.text(),
                    "slack": Fraction(0),
                },
                "rounded": rounded_answer(left, right),
            }
    a = er.parse_real(left)
    b = er.parse_real(right)
    #  Two rationals known exactly have a decidable order at no precision at
    #  all: ``compare`` would spend the whole budget and then report
    #  "undecided" for 0.1 + 0.2 against 0.3, which is the very boundary
    #  artefact this module exists to prevent (see the study's §6a).
    if a.exact is not None and b.exact is not None:
        order = (a.exact > b.exact) - (a.exact < b.exact)
        return {
            "left": left,
            "right": right,
            "order": {1: "above", -1: "below", 0: "equal"}[order],
            "decided_at": 0,
            "exact_rationals": True,
            "certificate": {
                "left_at": a.exact,
                "right_at": b.exact,
                "slack": Fraction(0),
            },
            "rounded": rounded_answer(left, right),
        }
    for k in range(0, budget + 1):
        order = er.compare(a, b, k)
        if order != 0:
            return {
                "left": left,
                "right": right,
                "order": _order_word(order),
                "decided_at": k,
                "certificate": {
                    "left_at": a.at(k + 1),
                    "right_at": b.at(k + 1),
                    "slack": Fraction(2) ** (-k),
                },
                "rounded": rounded_answer(left, right),
            }
    return {
        "left": left,
        "right": right,
        "order": "undecided",
        "budget": budget,
        "enclosures": {"left_at": a.at(budget + 1), "right_at": b.at(budget + 1)},
        "reason": (
            f"not separated within {budget} bits: the two enclosures still "
            f"overlap, so the order is not known at this budget -- raise it, "
            f"or accept that the two may be the same number"),
        "rounded": rounded_answer(left, right),
    }


def rounded_answer(left: str, right: str) -> str:
    """The same question asked of both sides rounded to 53 bits.

    This is the item's control, not a result: it says what a binary64 would
    answer, so a caller can see where the rounded answer and the exact one
    part company.
    """
    a = binary64(er.parse_real(left).at(200))
    b = binary64(er.parse_real(right).at(200))
    #  A float always answers: two equal rounded values are reported as
    #  "equal", which is a claim, not a refusal to decide.
    return {1: "above", -1: "below", 0: "equal"}[(a > b) - (a < b)]


def _sampled_rationals(count: int,
                       seed: str = "exact-compare-null") -> List[Fraction]:
    """``count`` rationals from the project's exact seeded stream.

    The stream is :func:`glm_universal.integrity.stream_words`: no import of
    :mod:`random`, and the same draw on every interpreter.
    """
    words = stream_words(seed, 2 * count)
    out: List[Fraction] = []
    for _ in range(count):
        numerator = next(words) % 2_000_001 - 1_000_000
        denominator = next(words) % 1_000_000 + 1
        out.append(Fraction(numerator, denominator))
    return out


def compare_report() -> Dict[str, object]:
    """Run the five marks of ``studies/EXACT_COMPARE_STUDY.md`` §2.

    The marks were declared before this function was written; the numbers
    below are what it found.
    """
    marks: List[Dict[str, object]] = []

    #  D1 -- the item's witnesses: the exact answer is right and the rounded
    #  answer is the other one.
    witness_rows = []
    for left, right in WITNESSES:
        answer = compare_notation(left, right)
        exact = answer["order"]
        rounded = answer["rounded"]
        truth = (er.parse_real(left).at(400) > er.parse_real(right).at(400)) - (
            er.parse_real(left).at(400) < er.parse_real(right).at(400))
        witness_rows.append({
            "left": left,
            "right": right,
            "exact": exact,
            "rounded": rounded,
            "exact_is_right": exact == _order_word(truth),
            "rounded_differs": rounded != exact,
        })
    marks.append({
        "mark": "D1",
        "says": "the four witness pairs are answered correctly and the 53-bit "
                "rounding gives the other answer on each",
        "holds": all(r["exact_is_right"] and r["rounded_differs"] for r in witness_rows),
        "rows": witness_rows,
    })

    #  D2 -- 100 random rational pairs agree with Fraction's own order.
    pairs = _sampled_rationals(200)
    agree = 0
    worst = 0
    for i in range(0, len(pairs), 2):
        left, right = pairs[i], pairs[i + 1]
        answer = compare_notation(str(left), str(right))
        truth = (left > right) - (left < right)
        if answer["order"] == _order_word(truth):
            agree += 1
        worst = max(worst, int(answer.get("decided_at", 0)))
    marks.append({
        "mark": "D2",
        "says": "100 sampled rational pairs agree with Fraction's order, each "
                "decided inside the budget",
        "holds": agree == 100 and worst <= BUDGET,
        "agree": agree,
        "deepest": worst,
    })

    #  D3 -- the refusal: one pair undecided at a small budget, decided at a
    #  larger one, and the same process against itself never decided.
    near_pi = str(er.pi().at(40))
    small = compare_notation(near_pi, "pi", budget=40)
    large = compare_notation(near_pi, "pi", budget=96)
    same = compare_notation("pi", "pi", budget=96)
    marks.append({
        "mark": "D3",
        "says": "a rational within 2**-40 of pi is undecided at budget 40 and "
                "decided at budget 96, and pi against pi is undecided at 96",
        "holds": (small["order"] == "undecided" and large["order"] != "undecided"
                  and same["order"] == "undecided"),
        "small": small["order"],
        "large": large["order"],
        "same": same["order"],
    })

    #  D4 -- the tool: the router reaches it, and a notation it does not read
    #  is refused with the notations it does.
    from ..runtime import toolbox
    routed = toolbox.run_tool("tool compare 1/3 + 2^-60, 1/3")
    refused = toolbox.run_tool("tool compare banana, 1")
    marks.append({
        "mark": "D4",
        "says": "the router answers the witness pair and refuses a notation it "
                "does not read, naming what it reads",
        "holds": (routed.ok and "above" in routed.text
                  and not refused.ok and "sqrt(" in refused.text),
        "routed": routed.text[:120],
        "refused": refused.text[:160],
    })

    #  D5 -- no float on the path: no float literal and no float() call.
    from . import exactness
    import pathlib
    sites = exactness.module_float_sites(pathlib.Path(__file__))
    marks.append({
        "mark": "D5",
        "says": "the module holds no float literal and no float() call",
        "holds": not sites,
        "sites": sites,
    })

    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
    }


if __name__ == "__main__":  # pragma: no cover
    report = compare_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
