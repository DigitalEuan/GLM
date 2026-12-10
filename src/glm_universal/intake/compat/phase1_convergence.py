"""``glm_universal.intake.compat.phase1_convergence`` -- the generators one
supplied study imports and did not bring.

*Created 9 December 2026 (the wobble round; directive D17).*

`source_material/ToDo/wobble/Exact Integer Wobble/exact_integer_study.py` names
its method in full and then imports three generators from a module it left on
the machine it was written on.  The method is complete without them: each is a
standard exact rational approximation, so this file supplies them from the
item's own text rather than declaring the item unrunnable.

Every value is a :class:`fractions.Fraction`.  No float crosses these
functions, so a caller that takes ``.numerator`` and ``.denominator`` has the
exact rational it asked for.

The file is copied beside a scratch copy of an item by
:func:`glm_universal.intake.actions.make_portable` when the item names a folder
that does not exist in it; the item's own bytes are never changed.
"""
from fractions import Fraction
from typing import List

__all__ = ["sqrt_babylonian", "pi_machin_generator", "e_taylor_generator"]


def sqrt_babylonian(n: int, steps: int) -> List[Fraction]:
    """Heron's method on ``n``: ``steps + 1`` exact rationals, the last one the
    approximation.  Starts at ``n`` (above the root for ``n > 1``) and each
    step replaces ``x`` by ``(x + n/x) / 2``.  The error squares at every step,
    so ten steps of a two-bit start carry roughly two thousand bits."""
    if n <= 0:
        raise ValueError("sqrt_babylonian wants a positive integer")
    x = Fraction(n)
    out = [x]
    for _ in range(steps):
        x = (x + Fraction(n, 1) / x) / 2
        out.append(x)
    return out


def pi_machin_generator(terms: int) -> List[Fraction]:
    """Machin's formula ``pi/4 = 4 arctan(1/5) - arctan(1/239)``, cut after
    ``terms`` terms of each arctangent series.  Returns the running
    approximations, one per term; the last is the approximation."""
    a5 = Fraction(0)
    a239 = Fraction(0)
    out: List[Fraction] = []
    for k in range(terms):
        sign = -1 if k % 2 else 1
        a5 += sign * Fraction(1, (2 * k + 1) * 5 ** (2 * k + 1))
        a239 += sign * Fraction(1, (2 * k + 1) * 239 ** (2 * k + 1))
        out.append(4 * (4 * a5 - a239))
    return out


def e_taylor_generator(terms: int) -> List[Fraction]:
    """``e = sum 1/k!``, cut after ``terms`` terms.  Returns the running
    partial sums; the last is the approximation."""
    total = Fraction(0)
    factorial = 1
    out: List[Fraction] = []
    for k in range(terms):
        if k:
            factorial *= k
        total += Fraction(1, factorial)
        out.append(total)
    return out
