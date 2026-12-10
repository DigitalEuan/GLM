"""``glm_universal.engineering.operators`` -- the typed physical operators the formula-wheel item asks for in its Priority 5.

The item's session record asks, in its own words:

    Introduce typed dot products, cross products, tensor contractions,
    conjugation, real/imaginary projections, complex magnitude/phase, and
    frame/orientation assumptions.  Ordinary multiplication must not stand for
    every physical operator.

This module supplies those operators over the tree's exact complex number,
:class:`~glm_universal.engineering.smith.GaussQ`: a Gaussian rational
``re + im·j``.  Every operator is named for what it computes, and the
operators whose answer is not rational **refuse** instead of returning a
float (D7): a magnitude that is irrational, a phase that is not on an axis, a
power whose root is not rational.

The one that matters most is :func:`apparent_power`.  Complex power is
``V · conj(I)``: the conjugation carries the sign of the reactive part.  Plain
multiplication gives ``V · I``, which is a different quantity with the same
symbol ``S`` in careless working -- the defect the item's own W2 wheel names,
where dimensions cannot tell real, reactive, apparent and complex power apart.

*Created 9 December 2026 (the formula-wheel round, Priority 5).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import List, Optional, Sequence, Tuple

from glm_universal.engineering.smith import GaussQ, rational_sqrt

__all__ = [
    "OperatorError", "conjugate", "real_part", "imaginary_part",
    "magnitude_squared", "magnitude", "quarter_turn_phase", "power",
    "rational_power", "dot", "cross", "inner_product", "matvec",
    "apparent_power", "active_power", "reactive_power", "operator_checks",
]


class OperatorError(ValueError):
    """An operator was asked for something it does not compute."""


# --------------------------------------------------------------------------
# conjugation and the two projections


def conjugate(z: GaussQ) -> GaussQ:
    """``conj(z)``: the imaginary part's sign flips, exactly."""
    return z.conj()


def real_part(z: GaussQ) -> Fraction:
    """The projection onto the real axis."""
    return z.re


def imaginary_part(z: GaussQ) -> Fraction:
    """The projection onto the imaginary axis, signed."""
    return z.im


# --------------------------------------------------------------------------
# magnitude and phase: exact, or refused


def magnitude_squared(z: GaussQ) -> Fraction:
    """``|z|^2 = re^2 + im^2``: always rational, never negative."""
    return z.norm2()


def magnitude(z: GaussQ) -> Fraction:
    """``|z|`` when it is rational, else :class:`OperatorError`.

    ``|3 + 4j| = 5`` exactly.  ``|1 + j| = sqrt(2)`` has no rational value, so
    the operator refuses and names the squared magnitude; a float would break
    D7 and a fraction would be a lie.
    """
    root = rational_sqrt(z.norm2())
    if root is None:
        raise OperatorError(
            f"|{z.render()}| is irrational: |z|^2 = {z.norm2()}. Use magnitude_squared.")
    return root


def quarter_turn_phase(z: GaussQ) -> int:
    """The phase in quarter turns: 0, 1, 2 or 3 for the axes, else refused.

    ``1`` gives 0, ``j`` gives 1, ``-1`` gives 2, ``-j`` gives 3.  Any point
    off the axes has a phase that is not a rational number of turns, and this
    operator does not return an angle it cannot state exactly.
    """
    if z.re == 0 and z.im == 0:
        raise OperatorError("0 has no phase")
    if z.im == 0:
        return 0 if z.re > 0 else 2
    if z.re == 0:
        return 1 if z.im > 0 else 3
    raise OperatorError(
        f"the phase of {z.render()} is not a whole number of quarter turns")


# --------------------------------------------------------------------------
# power: integer exponents always exact, rational ones only when exact


def power(z: GaussQ, n: int) -> GaussQ:
    """``z**n`` by repeated multiplication: exact for every integer ``n``.

    Negative ``n`` is the reciprocal power; ``0`` is one.
    """
    if not isinstance(n, int):
        raise OperatorError("an integer exponent is required; use rational_power")
    if n == 0:
        return GaussQ(Fraction(1), Fraction(0))
    if n < 0:
        return power(z.inv(), -n)
    out = GaussQ(Fraction(1), Fraction(0))
    base = z
    while n:
        if n & 1:
            out = out * base
        base = base * base
        n >>= 1
    return out


def rational_power(z: GaussQ, p: int, q: int = 1) -> GaussQ:
    """``z**(p/q)`` when the ``q``-th root is a Gaussian rational, else refused.

    ``(3 + 4j)**(1/2) = 2 + j`` exactly; ``(1 + j)**(1/2)`` has no Gaussian
    rational root and refuses.  The leading root is the one returned, and the
    ``q`` roots are all reachable by :func:`power` with the ``q``-th roots of
    unity, which this tree does not carry for ``q > 4``.
    """
    if not isinstance(p, int) or not isinstance(q, int) or q == 0:
        raise OperatorError("two integers, the denominator non-zero, are required")
    if q < 0:
        p, q = -p, -q
    root = _exact_root(z, q)
    if root is None:
        raise OperatorError(
            f"{z.render()} has no Gaussian rational {q}-th root")
    return power(root, p)


def _exact_root(z: GaussQ, q: int) -> Optional[GaussQ]:
    """A Gaussian rational ``w`` with ``w**q == z``, or ``None``.

    By the rational root test on ``norm2``: ``|w|^2`` must be rational, so
    ``|w|^2`` is the exact ``q``-th root of ``|z|^2``, and ``z``'s argument is
    recovered from ``Re(w) = |w| cos(theta)``.  Search is over the divisors the
    quadratic form allows, which for ``q = 2`` is exhaustive.
    """
    if q < 1:
        raise OperatorError("the root order must be positive")
    if q == 1:
        return z
    if q == 2:
        # Re(w)^2 = (|z| + Re z) / 2 and Im(w)^2 = (|z| - Re z) / 2.
        norm = magnitude(z) if _is_rational_norm(z) else None
        if norm is None:
            return None
        re2 = (norm + z.re) / 2
        im2 = (norm - z.re) / 2
        re = rational_sqrt(re2)
        im = rational_sqrt(im2)
        if re is None or im is None:
            return None
        w = GaussQ(re, im)
        if power(w, 2) == z:
            return w
        return None
    # Higher orders: try the integer roots of the norm's numerator and
    # denominator as candidates for |w|, then the divisors of Re and Im.
    norm2 = z.norm2()
    root2 = _exact_root_of_fraction(norm2, q)
    if root2 is None:
        return None
    for re in _divisors_signed(root2.numerator):
        for im in _divisors_signed(root2.denominator):
            for sign in (1, -1):
                w = GaussQ(Fraction(re), Fraction(sign * im))
                if w.norm2() == root2 and power(w, q) == z:
                    return w
    return None


def _is_rational_norm(z: GaussQ) -> bool:
    return rational_sqrt(z.norm2()) is not None


def _exact_root_of_fraction(value: Fraction, q: int) -> Optional[Fraction]:
    """The exact ``q``-th root of a positive fraction, or ``None``."""
    if value < 0:
        return None
    num = _integer_root(value.numerator, q)
    den = _integer_root(value.denominator, q)
    if num is None or den is None:
        return None
    return Fraction(num, den)


def _integer_root(n: int, q: int) -> Optional[int]:
    """The exact ``q``-th root of a non-negative integer, or ``None``."""
    if n < 0:
        return None
    if n in (0, 1):
        return n
    low, high = 0, 1
    while high ** q < n:
        high *= 2
    while low <= high:
        mid = (low + high) // 2
        value = mid ** q
        if value == n:
            return mid
        if value < n:
            low = mid + 1
        else:
            high = mid - 1
    return None


def _divisors_signed(n: int) -> List[int]:
    """The positive divisors of ``n``, each with both signs."""
    n = abs(n)
    if n == 0:
        return [0]
    out: List[int] = []
    d = 1
    while d * d <= n:
        if n % d == 0:
            out.extend([d, -d])
            if d != n // d:
                out.extend([n // d, -(n // d)])
        d += 1
    return out


# --------------------------------------------------------------------------
# products that are not one product


def dot(u: Sequence[Fraction], v: Sequence[Fraction]) -> Fraction:
    """The real dot product of two real vectors of one length.

    A complex vector has no real dot product: the Hermitian inner product
    conjugates one side, so the caller must say which with
    :func:`inner_product`.  Refusing here is the point.
    """
    if len(u) != len(v):
        raise OperatorError("the vectors have different lengths")
    total = Fraction(0)
    for a, b in zip(u, v):
        if isinstance(a, GaussQ) or isinstance(b, GaussQ):
            raise OperatorError(
                "a complex vector has no real dot product; use inner_product (it conjugates)")
        total += Fraction(a) * Fraction(b)
    return total


def inner_product(u: Sequence[GaussQ], v: Sequence[GaussQ]) -> GaussQ:
    """``sum conj(u_k) * v_k``: the Hermitian inner product."""
    if len(u) != len(v):
        raise OperatorError("the vectors have different lengths")
    total = GaussQ(Fraction(0), Fraction(0))
    for a, b in zip(u, v):
        total = total + conjugate(a) * b
    return total


def cross(u: Sequence[Fraction], v: Sequence[Fraction]) -> Tuple[Fraction, Fraction, Fraction]:
    """The cross product of two real 3-vectors, with the right-hand rule."""
    if len(u) != 3 or len(v) != 3:
        raise OperatorError("a cross product is defined on two 3-vectors")
    if any(isinstance(a, GaussQ) for a in (*u, *v)):
        raise OperatorError("a cross product is defined on real vectors")
    a0, a1, a2 = (Fraction(x) for x in u)
    b0, b1, b2 = (Fraction(x) for x in v)
    return (a1 * b2 - a2 * b1, a2 * b0 - a0 * b2, a0 * b1 - a1 * b0)


def matvec(matrix: Sequence[Sequence[Fraction]], vector: Sequence[Fraction]) -> List[Fraction]:
    """A tensor contraction: ``M · v`` for a real matrix and a real vector."""
    out: List[Fraction] = []
    for row in matrix:
        if len(row) != len(vector):
            raise OperatorError("the matrix's rows and the vector differ in length")
        out.append(dot(row, vector))
    return out


# --------------------------------------------------------------------------
# complex power: the operator that needs the conjugation


def apparent_power(voltage: GaussQ, current: GaussQ) -> GaussQ:
    """``S = V · conj(I)``: the complex power, with the conjugation carried."""
    return voltage * conjugate(current)


def active_power(voltage: GaussQ, current: GaussQ) -> Fraction:
    """``P = Re(V · conj(I))``: the real power."""
    return real_part(apparent_power(voltage, current))


def reactive_power(voltage: GaussQ, current: GaussQ) -> Fraction:
    """``Q = Im(V · conj(I))``: the reactive power, signed."""
    return imaginary_part(apparent_power(voltage, current))


def plain_product(voltage: GaussQ, current: GaussQ) -> GaussQ:
    """``V · I`` -- what a careless multiplication gives, kept only to compare."""
    return voltage * current


# --------------------------------------------------------------------------
# the round's checks


def operator_checks() -> List[Tuple[str, bool]]:
    """The operators held to their definitions, refusals included."""
    one = GaussQ(Fraction(1), Fraction(0))
    j = GaussQ(Fraction(0), Fraction(1))
    checks: List[Tuple[str, bool]] = []

    checks.append(("conj twice is the identity", conjugate(conjugate(one + j)) == one + j))
    checks.append(("|3 + 4j| = 5", magnitude(GaussQ(Fraction(3), Fraction(4))) == 5))
    checks.append(("|1 + j| refuses", _refuses(lambda: magnitude(one + j))))
    checks.append(("phase of j is one quarter turn", quarter_turn_phase(j) == 1))
    checks.append(("phase off the axes refuses", _refuses(lambda: quarter_turn_phase(one + j))))
    checks.append(("(1 + j)^2 = 2j", power(one + j, 2) == GaussQ(Fraction(0), Fraction(2))))
    checks.append(("(1 + j)^-1 is exact", power(one + j, -1) == GaussQ(Fraction(1, 2), Fraction(-1, 2))))
    checks.append(("sqrt(3 + 4j) = 2 + j",
                   rational_power(GaussQ(Fraction(3), Fraction(4)), 1, 2)
                   == GaussQ(Fraction(2), Fraction(1))))
    checks.append(("sqrt(1 + j) refuses", _refuses(lambda: rational_power(one + j, 1, 2))))
    checks.append(("dot of a complex vector refuses",
                   _refuses(lambda: dot([one + j], [one]))))
    checks.append(("inner product conjugates",
                   inner_product([j], [one]) == GaussQ(Fraction(0), Fraction(-1))))
    checks.append(("cross of e1 and e2 is e3",
                   cross([1, 0, 0], [0, 1, 0]) == (0, 0, 1)))
    checks.append(("M v contracts", matvec([[1, 2], [3, 4]], [1, 1]) == [3, 7]))
    checks.append(("S = V conj(I) is -j for V = 1, I = j",
                   apparent_power(one, j) == GaussQ(Fraction(0), Fraction(-1))))
    checks.append(("V I is +j for the same pair", plain_product(one, j) == j))
    checks.append(("the two differ in the reactive sign",
                   reactive_power(one, j) == -1 and imaginary_part(plain_product(one, j)) == 1))
    checks.append(("active power is zero for V = 1, I = j", active_power(one, j) == 0))
    return checks


def _refuses(call) -> bool:
    try:
        call()
    except OperatorError:
        return True
    return False
