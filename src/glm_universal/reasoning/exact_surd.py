"""Exact equality for written algebraic surds.

Created 15 December 2026 from the supplied item
``hiding_in_floats/Process-Based Exact Arithmetic`` (Phase 297).

The item's scripts decide ``(sqrt(8))^2 == 8``,
``sqrt(3 + 2*sqrt(2)) == 1 + sqrt(2)`` and
``(1 + sqrt(2) + sqrt(3)) * inverse == 1`` by exact canonical forms rather
than by bracketing.  The tree's process comparison in :mod:`exact_real` can
separate two different values at some precision, but it cannot prove two
processes equal, so these questions came back ``undecided``.

This module carries the item's exact part in one small algebra: a finite sum
of rational multiples of square roots of distinct square-free integers
(``MultiRadical``).  Addition, subtraction, multiplication, division and
non-negative integer powers stay inside it, equality is decided by
Besicovitch linear independence (two sums are equal exactly when their
canonical term dictionaries are equal), and a square root of a quadratic
surd is denested when its discriminant is a rational square.  A written
expression that stays inside this algebra is compared exactly; anything
outside raises :class:`SurdError` so the caller falls back to the process
comparison.  There is no float anywhere in the module (D7).
"""

from __future__ import annotations

from fractions import Fraction
from math import isqrt
from typing import Dict, Optional

from .exact_forms import factor

__all__ = [
    "SurdError",
    "MultiRadical",
    "parse_surd",
    "surd_equality",
]


class SurdError(ValueError):
    """The written expression is outside the multi-radical algebra."""


def _squarefree_parts(n: int) -> tuple[int, int]:
    """``n = outside ** 2 * squarefree`` for a positive integer ``n``."""
    if n < 1:
        raise SurdError(f"a positive integer is needed, got {n}")
    if n == 1:
        return 1, 1
    outside = 1
    squarefree = 1
    for prime, exponent in factor(n).items():
        outside *= prime ** (exponent // 2)
        if exponent % 2:
            squarefree *= prime
    return outside, squarefree


def _rational_sqrt(q: Fraction) -> Optional[Fraction]:
    """The non-negative rational square root of ``q``, or ``None``."""
    q = Fraction(q)
    if q < 0:
        return None
    n, d = q.numerator, q.denominator
    rn, rd = isqrt(n), isqrt(d)
    if rn * rn == n and rd * rd == d:
        return Fraction(rn, rd)
    return None


class MultiRadical:
    """A canonical finite sum of rational multiples of square roots."""

    __slots__ = ("terms",)

    def __init__(self, terms: Optional[Dict[int, Fraction]] = None) -> None:
        cleaned: Dict[int, Fraction] = {}
        if terms:
            for radicand, coefficient in terms.items():
                coefficient = Fraction(coefficient)
                radicand = int(radicand)
                if radicand < 1:
                    raise SurdError(f"radicand must be positive, got {radicand}")
                if coefficient == 0:
                    continue
                if radicand != 1:
                    #  The keys of an algebra term must be square-free.
                    outside, squarefree = _squarefree_parts(radicand)
                    if outside != 1:
                        raise SurdError(
                            f"radicand {radicand} is not square-free")
                else:
                    squarefree = 1
                total = cleaned.get(squarefree, Fraction(0)) + coefficient
                if total:
                    cleaned[squarefree] = total
                elif squarefree in cleaned:
                    del cleaned[squarefree]
        self.terms: Dict[int, Fraction] = dict(sorted(cleaned.items()))

    @classmethod
    def from_rational(cls, value) -> "MultiRadical":
        q = Fraction(value)
        return cls({1: q}) if q else cls()

    @classmethod
    def sqrt_rational(cls, value) -> "MultiRadical":
        q = Fraction(value)
        if q < 0:
            raise SurdError("a negative rational has no real square root")
        if q == 0:
            return cls()
        outside, squarefree = _squarefree_parts(q.numerator * q.denominator)
        return cls({squarefree: Fraction(outside, q.denominator)})

    @classmethod
    def sqrt_of(cls, value: "MultiRadical") -> "MultiRadical":
        """The principal square root of ``value`` if it stays in the algebra."""
        if value.is_rational():
            return cls.sqrt_rational(value.rational())
        irrationals = [s for s in value.terms if s != 1]
        if len(irrationals) != 1:
            raise SurdError(
                "the square root of a sum of several square roots is not "
                "denested here")
        radicand = irrationals[0]
        a = value.terms.get(1, Fraction(0))
        b = value.terms[radicand]
        disc = a * a - b * b * radicand
        root = _rational_sqrt(disc)
        if root is None:
            raise SurdError(
                "the nested square root has no rational discriminant, so it "
                "is not denested here")
        for candidate in ((a + root) / 2, (a - root) / 2):
            c = _rational_sqrt(candidate)
            if c is None or c == 0:
                continue
            d = b / (2 * c)
            if c * c + d * d * radicand == a and 2 * c * d == b:
                return cls({1: c, radicand: d})
        raise SurdError("the nested square root is not denested here")

    def is_rational(self) -> bool:
        return not any(s != 1 for s in self.terms)

    def rational(self) -> Fraction:
        if not self.is_rational():
            raise SurdError("the value is not rational")
        return self.terms.get(1, Fraction(0))

    def __eq__(self, other: object) -> bool:
        if not isinstance(other, MultiRadical):
            return NotImplemented
        return self.terms == other.terms

    def __hash__(self) -> int:
        return hash(tuple(self.terms.items()))

    def __repr__(self) -> str:
        if not self.terms:
            return "MultiRadical(0)"
        return f"MultiRadical({self.terms!r})"

    def text(self) -> str:
        if not self.terms:
            return "0"
        parts = []
        for radicand, coefficient in self.terms.items():
            if radicand == 1:
                parts.append(str(coefficient))
            elif coefficient == 1:
                parts.append(f"sqrt({radicand})")
            elif coefficient == -1:
                parts.append(f"-sqrt({radicand})")
            else:
                parts.append(f"{coefficient}*sqrt({radicand})")
        return " + ".join(parts).replace("+ -", "- ")

    def __neg__(self) -> "MultiRadical":
        return MultiRadical({s: -c for s, c in self.terms.items()})

    def __add__(self, other: "MultiRadical") -> "MultiRadical":
        if not isinstance(other, MultiRadical):
            return NotImplemented
        out = dict(self.terms)
        for radicand, coefficient in other.terms.items():
            out[radicand] = out.get(radicand, Fraction(0)) + coefficient
        return MultiRadical(out)

    def __sub__(self, other: "MultiRadical") -> "MultiRadical":
        if not isinstance(other, MultiRadical):
            return NotImplemented
        return self + (-other)

    def __mul__(self, other: "MultiRadical") -> "MultiRadical":
        if not isinstance(other, MultiRadical):
            return NotImplemented
        out: Dict[int, Fraction] = {}
        for s1, c1 in self.terms.items():
            for s2, c2 in other.terms.items():
                outside, squarefree = _squarefree_parts(s1 * s2)
                value = c1 * c2 * outside
                out[squarefree] = out.get(squarefree, Fraction(0)) + value
        return MultiRadical(out)

    def inverse(self) -> "MultiRadical":
        if not self.terms:
            raise SurdError("division by zero in the surd algebra")
        numerator = MultiRadical.from_rational(1)
        denominator = self
        while not denominator.is_rational():
            pick = next(s for s in denominator.terms if s > 1)
            prime = min(factor(pick))
            a_terms: Dict[int, Fraction] = {}
            b_terms: Dict[int, Fraction] = {}
            for radicand, coefficient in denominator.terms.items():
                if radicand % prime == 0:
                    b_terms[radicand // prime] = coefficient
                else:
                    a_terms[radicand] = coefficient
            a = MultiRadical(a_terms)
            b = MultiRadical(b_terms)
            root = MultiRadical({prime: Fraction(1)})
            conjugate = a - b * root
            numerator = numerator * conjugate
            denominator = a * a - b * b * MultiRadical.from_rational(prime)
        return numerator * MultiRadical.from_rational(
            Fraction(1) / denominator.rational())

    def __truediv__(self, other: "MultiRadical") -> "MultiRadical":
        if not isinstance(other, MultiRadical):
            return NotImplemented
        return self * other.inverse()

    def power(self, exponent: int) -> "MultiRadical":
        exponent = int(exponent)
        if exponent == 0:
            return MultiRadical.from_rational(1)
        if exponent < 0:
            return self.inverse().power(-exponent)
        result = MultiRadical.from_rational(1)
        base = self
        while exponent:
            if exponent & 1:
                result = result * base
            exponent >>= 1
            if exponent:
                base = base * base
        return result


class _Parser:
    def __init__(self, text: str) -> None:
        self.text = text
        self.at = 0

    def _peek(self) -> str:
        return self.text[self.at] if self.at < len(self.text) else ""

    def _take(self, char: str) -> None:
        if self._peek() != char:
            raise SurdError(
                f"expected {char!r} at position {self.at} in {self.text!r}")
        self.at += 1

    def expression(self) -> MultiRadical:
        value = self.term()
        while self._peek() in ("+", "-"):
            op = self._peek()
            self.at += 1
            right = self.term()
            value = value + right if op == "+" else value - right
        return value

    def term(self) -> MultiRadical:
        value = self.unary()
        while self._peek() in ("*", "/"):
            op = self._peek()
            self.at += 1
            right = self.unary()
            value = value * right if op == "*" else value / right
        return value

    def unary(self) -> MultiRadical:
        if self._peek() == "+":
            self.at += 1
            return self.unary()
        if self._peek() == "-":
            self.at += 1
            return -self.unary()
        return self.power()

    def power(self) -> MultiRadical:
        value = self.atom()
        if self._peek() == "^":
            self.at += 1
            sign = 1
            if self._peek() in ("+", "-"):
                if self._peek() == "-":
                    sign = -1
                self.at += 1
            start = self.at
            while self._peek().isdigit():
                self.at += 1
            if start == self.at:
                raise SurdError("expected an integer exponent")
            exponent = sign * int(self.text[start:self.at])
            value = value.power(exponent)
        return value

    def atom(self) -> MultiRadical:
        if self._peek() == "(":
            self.at += 1
            value = self.expression()
            self._take(")")
            return value
        if self.text.startswith("sqrt", self.at):
            self.at += 4
            self._take("(")
            inside = self.expression()
            self._take(")")
            return MultiRadical.sqrt_of(inside)
        start = self.at
        while self._peek().isdigit() or (
                self._peek() == "." and self.at + 1 < len(self.text)
                and self.text[self.at + 1].isdigit()):
            self.at += 1
        if start == self.at:
            raise SurdError(
                f"unexpected character at position {self.at} in {self.text!r}")
        return MultiRadical.from_rational(Fraction(self.text[start:self.at]))


def parse_surd(text: str) -> MultiRadical:
    """Parse a written expression in the multi-radical algebra."""
    compact = str(text).strip().lower().replace(" ", "")
    if not compact:
        raise SurdError("an empty expression")
    parser = _Parser(compact)
    value = parser.expression()
    if parser.at != len(compact):
        raise SurdError(
            f"trailing text at position {parser.at} in {compact!r}")
    return value


def surd_equality(left: str, right: str) -> Optional[bool]:
    """Whether two written surds are equal in the algebra, or ``None``.

    ``None`` means at least one side is outside the algebra this module
    reads; the caller keeps its process comparison for that case.
    """
    try:
        return parse_surd(left) == parse_surd(right)
    except (SurdError, ZeroDivisionError):
        return None
