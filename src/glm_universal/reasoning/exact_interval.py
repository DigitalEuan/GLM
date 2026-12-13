"""Certified rational enclosures, taken from the item's exact core.

Exact rational arithmetic cannot express ``sqrt 2``, ``e`` or ``log 2``.  The
supplied ``cent_compiler_v12`` package answers with a closed rational interval
and *proves* each enclosure by construction, and this module takes that answer:

* :func:`sqrt_q` -- a scaled integer square root; the endpoints satisfy
  ``lo^2 <= x <= hi^2`` exactly, checked before returning.
* :func:`exp_q` -- a Taylor series on a halved argument, with the Lagrange
  remainder ``|R_N| <= 2 |y|^{N+1}/(N+1)!`` for ``|y| <= 1/2``, then exact
  repeated squaring.
* :func:`log_q` -- the atanh series for ``log(m)``, ``m`` in ``[1, 2)``, with the
  positive tail bound ``2 z^{2N+1}/((2N+1)(1-z^2))`` for ``z <= 1/3``, plus
  ``k log 2``.
* :func:`pi_interval` -- Machin's formula, both arctan series alternating with
  the Leibniz remainder bound.  No float constant is used.

Nothing here is a float computation (D7).  A step budget raises
:class:`IntervalError` when the requested width cannot be certified within it,
so a caller never receives an enclosure that was not proved.

The algorithms and their proofs are the item's ``interval.py`` (480 lines, part
of the same exact core as the design solver of §8); the error type and the
imports are this tree's.  The item's own device error budget and the 24-route
assembly are not taken: they stand on these enclosures and are named as future
work in §9.

Created 13 December 2026 (Phase 262, D23: the exact core under the design
solver, read).
"""

import math
from dataclasses import dataclass
from fractions import Fraction
from typing import Any, Dict, Optional, Union

__all__ = [
    "IntervalError", "Interval", "as_interval", "point", "sqrt_q", "exp_q",
    "log_q", "pi_interval", "exp", "log", "sqrt", "check",
    "DEFAULT_PRECISION",
]

Q = Fraction
DEFAULT_PRECISION = 64
MAX_TERMS = 4096


class IntervalError(ValueError):
    """An enclosure could not be certified, or the input is outside the domain."""


def _m(x: Any) -> Q:
    """A rational from an int, a Fraction or an exact decimal string."""
    if isinstance(x, Fraction):
        return x
    if isinstance(x, int):
        return Fraction(x)
    if isinstance(x, str):
        return Fraction(x)
    raise IntervalError(f"an exact rational is required, got {type(x).__name__}")


@dataclass(frozen=True)
class Interval:
    """A closed rational enclosure ``[lo, hi]``."""

    lo: Q
    hi: Q

    def __post_init__(self) -> None:
        lo, hi = _m(self.lo), _m(self.hi)
        object.__setattr__(self, "lo", lo)
        object.__setattr__(self, "hi", hi)
        if lo > hi:
            raise IntervalError(f"lower endpoint {lo} exceeds upper {hi}")

    @staticmethod
    def point(x: Any) -> "Interval":
        x = _m(x)
        return Interval(x, x)

    @staticmethod
    def of(lo: Any, hi: Any) -> "Interval":
        return Interval(_m(lo), _m(hi))

    @property
    def width(self) -> Q:
        return self.hi - self.lo

    @property
    def midpoint(self) -> Q:
        return (self.lo + self.hi) / 2

    @property
    def is_point(self) -> bool:
        return self.lo == self.hi

    def contains(self, x: Any) -> bool:
        x = _m(x)
        return self.lo <= x <= self.hi

    def __contains__(self, x: Any) -> bool:
        return self.contains(x)

    def __add__(self, other: Any) -> "Interval":
        o = as_interval(other)
        return Interval(self.lo + o.lo, self.hi + o.hi)

    def __radd__(self, other: Any) -> "Interval":
        return as_interval(other) + self

    def __neg__(self) -> "Interval":
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other: Any) -> "Interval":
        return self + (-as_interval(other))

    def __mul__(self, other: Any) -> "Interval":
        o = as_interval(other)
        products = (self.lo * o.lo, self.lo * o.hi, self.hi * o.lo, self.hi * o.hi)
        return Interval(min(products), max(products))

    def __rmul__(self, other: Any) -> "Interval":
        return as_interval(other) * self

    def scale(self, k: Any) -> "Interval":
        k = _m(k)
        if k >= 0:
            return Interval(k * self.lo, k * self.hi)
        return Interval(k * self.hi, k * self.lo)

    def reciprocal(self) -> "Interval":
        if self.lo <= 0 <= self.hi:
            raise IntervalError("an interval containing zero has no reciprocal")
        return Interval(1 / self.hi, 1 / self.lo)

    def __truediv__(self, other: Any) -> "Interval":
        return self * as_interval(other).reciprocal()

    def __or__(self, other: "Interval") -> "Interval":
        """The convex hull of two enclosures."""
        return Interval(min(self.lo, other.lo), max(self.hi, other.hi))

    def __repr__(self) -> str:
        return f"Interval({self.lo}, {self.hi})"


def as_interval(value: Any) -> Interval:
    if isinstance(value, Interval):
        return value
    return Interval.point(_m(value))


def point(x: Any) -> Interval:
    return as_interval(x)


def sqrt_q(x: Any, prec_bits: int = DEFAULT_PRECISION) -> Interval:
    """Certified enclosure of ``sqrt(x)``; a rational root is a point."""
    x = _m(x)
    if x < 0:
        raise IntervalError("sqrt of a negative rational")
    if x == 0:
        return Interval.point(Fraction(0))
    n, d = x.numerator, x.denominator
    rn, rd = math.isqrt(n), math.isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Interval.point(Fraction(rn, rd))
    if not 0 < prec_bits <= 8192:
        raise IntervalError("prec_bits must be in 1..8192")
    scale = 1 << prec_bits
    s = math.isqrt(n * d * scale * scale)
    lo = Fraction(s, d * scale)
    hi = Fraction(s + 1, d * scale)
    if lo * lo > x or hi * hi <= x:
        raise IntervalError("sqrt enclosure invariant failed")
    return Interval(lo, hi)


def _exp_series(y: Q, tol: Q, max_terms: int) -> Interval:
    """Taylor enclosure of ``exp(y)`` for ``|y| <= 1/2``, using ``e^|y| <= 2``."""
    term = Fraction(1)
    total = Fraction(1)
    ay = abs(y)
    power = ay
    factorial = 1
    n = 0
    while True:
        n += 1
        term = term * y / n
        total += term
        remainder = 2 * power * ay / (factorial * (n + 1))
        if remainder <= tol:
            return Interval(total, total + remainder)
        if n >= max_terms:
            raise IntervalError(
                f"exp series did not reach the requested width in {n} terms")
        power *= ay
        factorial *= n + 1


def _round_interval_outward(value: Interval, places: int) -> Interval:
    """Widen an enclosure to a fixed decimal grid, keeping containment."""
    scale = 10 ** places
    lo_scaled = value.lo * scale
    hi_scaled = value.hi * scale
    lo = lo_scaled.numerator // lo_scaled.denominator
    hi = -((-hi_scaled.numerator) // hi_scaled.denominator)
    return Interval(Fraction(lo, scale), Fraction(hi, scale))


def exp_q(x: Any, prec_bits: int = DEFAULT_PRECISION,
          max_terms: int = MAX_TERMS, *,
          round_places: Optional[int] = None) -> Interval:
    """Certified enclosure of ``exp(x)`` for any rational ``x``."""
    x = _m(x)
    if x == 0:
        return Interval.point(Fraction(1))
    negative = x < 0
    a = -x if negative else x
    k = 0
    while a / (1 << k) > Fraction(1, 2):
        k += 1
    y = a / (1 << k)
    tol = Fraction(1, 1 << (prec_bits + k + 4))
    interval = _exp_series(y, tol, max_terms)
    if round_places is not None:
        interval = _round_interval_outward(interval, round_places)
    for _ in range(k):
        interval = Interval(interval.lo * interval.lo, interval.hi * interval.hi)
        if round_places is not None:
            interval = _round_interval_outward(interval, round_places)
    if negative:
        interval = interval.reciprocal()
    return interval


def _floor_log2(x: Q) -> int:
    """Exact ``floor(log2(x))`` for ``x > 0``."""
    n, d = x.numerator, x.denominator
    k = n.bit_length() - d.bit_length()
    if Fraction(2) ** k > x:
        k -= 1
    while Fraction(2) ** (k + 1) <= x:
        k += 1
    return k


def _atanh_series(z: Q, tol: Q, max_terms: int) -> Interval:
    """Enclosure of ``2 atanh(z)`` for ``0 <= z <= 1/3``, all terms positive."""
    z2 = z * z
    power = z
    partial = Fraction(0)
    n = 0
    while True:
        partial += power / (2 * n + 1)
        remainder = 2 * (power * z2) / ((2 * n + 3) * (1 - z2))
        if remainder <= tol:
            return Interval(2 * partial, 2 * partial + remainder)
        if n >= max_terms:
            raise IntervalError(
                f"log series did not reach the requested width in {n} terms")
        power *= z2
        n += 1


def _log2_interval(prec_bits: int, max_terms: int) -> Interval:
    return _atanh_series(Fraction(1, 3), Fraction(1, 1 << (prec_bits + 4)),
                         max_terms)


def log_q(x: Any, prec_bits: int = DEFAULT_PRECISION,
          max_terms: int = MAX_TERMS) -> Interval:
    """Certified enclosure of the natural logarithm for ``x > 0``."""
    x = _m(x)
    if x <= 0:
        raise IntervalError("log requires a strictly positive argument")
    if x == 1:
        return Interval.point(Fraction(0))
    k = _floor_log2(x)
    m = x / (Fraction(2) ** k)
    z = (m - 1) / (m + 1)
    tol = Fraction(1, (1 << (prec_bits + 4)) * (abs(k) + 1))
    log_m = _atanh_series(z, tol, max_terms)
    log_2 = _log2_interval(prec_bits + 8, max_terms)
    return log_m + log_2.scale(k)


def _atan_series(z: Q, tol: Q, max_terms: int = MAX_TERMS) -> Interval:
    """Enclosure of ``arctan(z)`` for ``0 <= z <= 1``, Leibniz bound."""
    z2 = z * z
    power = z
    partial = Fraction(0)
    sign = 1
    n = 0
    while True:
        partial += sign * power / (2 * n + 1)
        next_power = power * z2
        remainder = next_power / (2 * n + 3)
        if remainder <= tol:
            if sign > 0:
                return Interval(partial - remainder, partial)
            return Interval(partial, partial + remainder)
        if n >= max_terms:
            raise IntervalError(
                f"arctan series did not reach the requested width in {n} terms")
        power = next_power
        sign = -sign
        n += 1


def pi_interval(prec_bits: int = DEFAULT_PRECISION) -> Interval:
    """Certified enclosure of pi by Machin's formula, no float constant."""
    tol = Fraction(1, 1 << (prec_bits + 8))
    a = _atan_series(Fraction(1, 5), tol)
    b = _atan_series(Fraction(1, 239), tol)
    return Interval(16 * a.lo - 4 * b.hi, 16 * a.hi - 4 * b.lo)


def exp(x: Any, prec_bits: int = DEFAULT_PRECISION) -> Interval:
    return exp_q(x, prec_bits)


def log(x: Any, prec_bits: int = DEFAULT_PRECISION) -> Interval:
    return log_q(x, prec_bits)


def sqrt(x: Any, prec_bits: int = DEFAULT_PRECISION) -> Interval:
    return sqrt_q(x, prec_bits)


#: The classical rational bounds on pi that the enclosure is checked inside:
#: ``333/106 < pi < 355/113``.
PI_LOW = Fraction(333, 106)
PI_HIGH = Fraction(355, 113)


def check() -> Dict[str, object]:
    """The four marks, measured on the item's own algorithms."""
    # Z1: sqrt is certified by squaring, and a rational root is a point.
    roots = [Fraction(2), Fraction(10), Fraction(1, 3), Fraction(7, 5),
             Fraction(10 ** 6)]
    squared = 0
    square_misses = 0
    for x in roots:
        for bits in (8, 32, 64):
            box = sqrt_q(x, bits)
            squared += 1
            if not (box.lo * box.lo <= x <= box.hi * box.hi):
                square_misses += 1
    exact_roots = (sqrt_q(Fraction(4), 64).is_point
                   and sqrt_q(Fraction(9, 4), 64).is_point
                   and sqrt_q(Fraction(0), 64).is_point)

    # Z2: exp and log are inverses, by monotonicity of the enclosures:
    # log(q.lo) <= t <= log(q.hi) when q encloses exp(t), and
    # exp(l.lo) <= x <= exp(l.hi) when l encloses log(x).
    arguments = [Fraction(-3), Fraction(-1), Fraction(1, 2), Fraction(1),
                 Fraction(7)]
    inverses = 0
    inverse_misses = 0
    for t in arguments:
        box = exp_q(t, 48)
        inverses += 1
        if not (log_q(box.lo, 48).lo <= t <= log_q(box.hi, 48).hi):
            inverse_misses += 1
    for x in (Fraction(1, 2), Fraction(3), Fraction(7), Fraction(1000),
              Fraction(10 ** 6)):
        box = log_q(x, 48)
        inverses += 1
        if not (exp_q(box.lo, 48).lo <= x <= exp_q(box.hi, 48).hi):
            inverse_misses += 1
    exact_points = (exp_q(Fraction(0), 32).is_point
                    and log_q(Fraction(1), 32).is_point)
    widening = exp_q(Fraction(1), 32).width > 0

    # Z3: pi lies inside the classical bounds, and the enclosure proves it.
    top = pi_interval(64)
    inside_bounds = PI_LOW < top.lo and top.hi < PI_HIGH
    # Z4: a wider budget narrows the box, and the box is strictly narrower
    # than the classical bound's width at 64 bits.
    widths = [sqrt_q(Fraction(2), bits).width for bits in (8, 16, 32, 64)]
    pi_widths = [pi_interval(bits).width for bits in (16, 32, 64)]
    narrows = all(a > b for a, b in zip(widths, widths[1:])) and \
        all(a > b for a, b in zip(pi_widths, pi_widths[1:]))

    marks = {
        "Z1": square_misses == 0 and squared == 15 and exact_roots,
        "Z2": inverse_misses == 0 and inverses == 10 and exact_points and widening,
        "Z3": inside_bounds,
        "Z4": narrows and widths[-1] <= Fraction(1, 1 << 60)
              and pi_widths[-1] <= Fraction(1, 1 << 60),
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "squared": squared,
        "square_misses": square_misses,
        "inverses": inverses,
        "inverse_misses": inverse_misses,
        "pi_bits": 64,
        "sqrt_widths": widths,
        "pi_widths": pi_widths,
        "pi_low": top.lo,
        "pi_high": top.hi,
    }
