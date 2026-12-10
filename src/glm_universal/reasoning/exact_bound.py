"""A named real to k bits, with the rational it sits within and that bound.

Created 10 December 2026 from the intake item ``hiding_in_floats``.

What the item gives the machine
-------------------------------
The item's second part is the bound that shrinks to zero: ask a quantity to a
named precision and get a rational, together with a guarantee of how far it can
be from the value.  The process machinery is already here -- every process in
:mod:`exact_real` promises ``at(k)`` within ``2**-k`` -- but nothing could be
asked for it, so the promise was never an answer.

This module asks it.  The bound is the module's own contract, not a number
read off a float: ``at(k)`` is within ``2**-k``, so a caller who wants k bits
gets a rational and a bound of ``2**-k`` -- and where the value is a rational
the module holds exactly, the bound is zero, because there is nothing left to
approximate.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List

from . import exact_real as er

__all__ = ["BIT_CAP", "bound_notation", "decimal_digits", "bound_report"]

#: The deepest precision a question may ask for.  Declared, not discovered:
#: ``at(k)`` is exact arithmetic over integers with roughly ``k`` bits, so a
#: hundred thousand bits is a slow question rather than a wrong one.
BIT_CAP = 4096


def decimal_digits(value: Fraction, digits: int) -> str:
    """The first ``digits`` decimal places of ``value``, by integer division.

    Written out because a float conversion would be the very artefact this
    module refuses: ``10**digits`` is an integer, and so is every step.
    """
    if not isinstance(value, Fraction):
        raise TypeError("decimal_digits: value must be a Fraction")
    if not isinstance(digits, int) or isinstance(digits, bool) or digits < 0:
        raise ValueError("decimal_digits: digits must be a non-negative int")
    negative = value < 0
    magnitude = abs(value)
    scale = 10 ** digits
    whole, rest = divmod(magnitude.numerator * scale, magnitude.denominator)
    sign = "-" if negative else ""
    if digits == 0:
        return f"{sign}{whole}"
    return f"{sign}{whole // scale}.{whole % scale:0{digits}d}"


def bound_notation(text: str, bits: int) -> Dict[str, object]:
    """``text`` to ``bits`` bits, with the rational and its bound.

    The answer carries the rational, the bound ``2**-bits``, and the interval
    that bound names.  A rational the module holds exactly answers with a bound
    of zero, because no approximation took place.
    """
    if not isinstance(bits, int) or isinstance(bits, bool):
        raise TypeError("bound_notation: bits must be an int")
    if bits < 0:
        raise ValueError("bound_notation: bits must be >= 0")
    if bits > BIT_CAP:
        raise ValueError(
            f"bound_notation: {bits} bits is past the declared cap of {BIT_CAP}; "
            f"a deeper question is asked in several steps, not one")
    value = er.parse_real(text)
    if value.exact is not None:
        return {
            "notation": text,
            "bits": bits,
            "rational": value.exact,
            "bound": Fraction(0),
            "exact": True,
            "interval": (value.exact, value.exact),
            "decimal": decimal_digits(value.exact, min(bits, 64)),
        }
    rational = value.at(bits)
    bound = Fraction(2) ** (-bits)
    return {
        "notation": text,
        "bits": bits,
        "rational": rational,
        "bound": bound,
        "exact": False,
        "interval": (rational - bound, rational + bound),
        "decimal": decimal_digits(rational, min(bits, 64)),
    }


def _check_marks() -> List[Dict[str, object]]:
    """The five marks of ``studies/EXACT_BOUND_STUDY.md`` §2, as asked."""
    marks: List[Dict[str, object]] = []

    #  B1 -- the bound is true: the reported rational is within 2**-bits of a
    #  far deeper approximation of the same process, on five constants at four
    #  depths.
    constants = ("pi", "e", "phi", "sqrt(2)", "cbrt(2)")
    depths = (8, 16, 32, 64)
    held = 0
    worst_ratio = Fraction(0)
    for name in constants:
        deeper = er.parse_real(name)
        for bits in depths:
            answer = bound_notation(name, bits)
            truth = deeper.at(bits + 64)
            gap = abs(answer["rational"] - truth)
            if gap <= answer["bound"]:
                held += 1
            if answer["bound"]:
                worst_ratio = max(worst_ratio, gap / answer["bound"])
    marks.append({
        "mark": "B1",
        "says": "on five constants at four depths, the reported rational is "
                "within 2**-bits of a deeper approximation of the same process",
        "holds": held == len(constants) * len(depths),
        "held": held,
        "of": len(constants) * len(depths),
        "worst_gap_over_bound": worst_ratio,
        "worst_gap_over_bound_decimal": decimal_digits(worst_ratio, 6),
    })

    #  B2 -- the bound shrinks exactly with the bits asked for.
    widths = []
    for bits in (8, 16, 24, 32, 64, 128):
        answer = bound_notation("pi", bits)
        widths.append((bits, answer["bound"]))
    shrinks = all(
        earlier[1] == 2 * later[1] for earlier, later in zip(widths, widths[1:])) \
        if len(widths) > 1 else False
    #  The jumps are not all one bit, so compare each bound to its own 2**-k.
    exact_halving = all(bound == Fraction(2) ** (-bits) for bits, bound in widths)
    marks.append({
        "mark": "B2",
        "says": "every reported bound is exactly 2**-bits",
        "holds": exact_halving,
        "widths": [(bits, str(bound)) for bits, bound in widths],
        "halves_each_step": shrinks,
    })

    #  B3 -- the refusals: past the cap, a negative depth, and a notation the
    #  module does not read; and an exact rational answered with a zero bound.
    refusals = []
    for text, bits in (("pi", BIT_CAP + 1), ("pi", -1), ("banana", 16)):
        try:
            bound_notation(text, bits)
            refusals.append(None)
        except ValueError as error:
            refusals.append(str(error).split(":")[0])
    exact_answer = bound_notation("3/10", 16)
    marks.append({
        "mark": "B3",
        "says": "a depth past the cap, a negative depth and an unread notation "
                "are refused by name, and a rational is answered with a bound of zero",
        "holds": (refusals[0] == "bound_notation" and refusals[1] == "bound_notation"
                  and refusals[2] == "parse_real"
                  and exact_answer["bound"] == 0 and exact_answer["exact"]),
        "refusals": refusals,
        "exact_bound": str(exact_answer["bound"]),
    })

    #  B4 -- the tool: the router reaches it, and the answer names the bound.
    from ..runtime import toolbox
    routed = toolbox.run_tool("tool bound pi to 12 bits")
    refused = toolbox.run_tool("tool bound pi to 5000 bits")
    marks.append({
        "mark": "B4",
        "says": "the router answers pi to 12 bits with its bound, and refuses a "
                "depth past the cap naming the cap",
        "holds": (routed.ok and "within" in routed.text and "1/4096" in routed.text
                  and not refused.ok and str(BIT_CAP) in refused.text),
        "routed": routed.text[:140],
        "refused": refused.text[:140],
    })

    #  B5 -- no float on the path.
    from . import exactness
    import pathlib
    sites = exactness.module_float_sites(pathlib.Path(__file__))
    marks.append({
        "mark": "B5",
        "says": "the module holds no float literal and no float() call",
        "holds": not sites,
        "sites": sites,
    })
    return marks


def bound_report() -> Dict[str, object]:
    """The marks of ``studies/EXACT_BOUND_STUDY.md`` §2, declared before the run."""
    marks = _check_marks()
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
    }


if __name__ == "__main__":  # pragma: no cover
    report = bound_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
