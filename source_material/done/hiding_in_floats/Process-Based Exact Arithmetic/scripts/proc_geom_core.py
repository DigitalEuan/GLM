#!/usr/bin/env python3
"""Phase 1 (L0-L3): Process-Based Exact Geometric Arithmetic Core.
100% UBP-compliant: fractions.Fraction and int only. Zero floats, zero float(), zero round().
Implements:
  L0: Header, Bracket, Verdict (EQUAL, DIFFERENT, UNDETERMINED), Process interface
  L1: RationalProc + Thales/Compass/VI.13 construction constructors
  L2: SurdProc with exact square-free decomposition m = c^2 * s
  L3: QuadFieldProc (a + b*sqrt(s) in Q(sqrt(s))) with conjugate division & exact algebraic compare
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Dict, Optional, Tuple


class Verdict:
    EQUAL = "EQUAL"
    DIFFERENT = "DIFFERENT"
    UNDETERMINED = "UNDETERMINED"


@dataclass(frozen=True)
class Bracket:
    lo: Fraction
    hi: Fraction

    @property
    def width(self) -> Fraction:
        return self.hi - self.lo

    def overlaps(self, other: Bracket) -> bool:
        return not (self.hi < other.lo or other.hi < self.lo)


@dataclass(frozen=True)
class CompareResult:
    verdict: str
    reason: str
    certificate: str


@dataclass(frozen=True)
class Header:
    ray_angle_deg: int = 48
    unit: Fraction = Fraction(1, 1)
    prime_cap: int = 100_000
    max_refine_n: int = 50


def square_free_decompose(m: Fraction, prime_cap: int = 100_000) -> Tuple[Fraction, int]:
    """Decompose positive rational m into c^2 * s with s square-free integer >= 1.
    For m = p / q (reduced), p/q = (p*q) / q^2, so we factor integer N = p*q = k^2 * s
    and return (Fraction(k, q), s).
    """
    if m < 0:
        raise ValueError("Real square root requires non-negative radicand.")
    if m == 0:
        return Fraction(0, 1), 1
    p, q = m.numerator, m.denominator
    n_int = p * q
    k = 1
    s = n_int
    # Factor out 2
    while s % 4 == 0:
        s //= 4
        k *= 2
    # Trial division by odd integers up to min(isqrt(s), prime_cap)
    d = 3
    limit = min(isqrt(s), prime_cap)
    while d <= limit:
        sq = d * d
        while s % sq == 0:
            s //= sq
            k *= d
            limit = min(isqrt(s), prime_cap)
        d += 2
    return Fraction(k, q), s


def sqrt_bracket(m: Fraction, n: int) -> Bracket:
    """Pure integer Newton/isqrt certified rational bracket [lo, hi] for sqrt(m)
    with width hi - lo <= 10^(-n) and lo^2 <= m <= hi^2.
    """
    if m < 0:
        raise ValueError("Negative radicand.")
    if m == 0:
        return Bracket(Fraction(0, 1), Fraction(0, 1))
    scale = 10 ** (n + 1)
    # We want integer r such that r^2 <= m * scale^2 < (r+1)^2
    scaled_num = m.numerator * (scale * scale)
    r = isqrt(scaled_num // m.denominator)
    lo = Fraction(r, scale)
    hi = Fraction(r + 1, scale)
    # Check exactness
    if lo * lo == m:
        return Bracket(lo, lo)
    if hi * hi == m:
        return Bracket(hi, hi)
    return Bracket(lo, hi)


class Process:
    def refine(self, n: int) -> Bracket:
        raise NotImplementedError

    def certificate(self) -> Dict[str, str]:
        raise NotImplementedError

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        raise NotImplementedError


@dataclass(frozen=True)
class RationalProc(Process):
    value: Fraction
    provenance: str = "exact_rational"

    def refine(self, n: int) -> Bracket:
        return Bracket(self.value, self.value)

    def certificate(self) -> Dict[str, str]:
        return {"kind": "Rational", "value": str(self.value), "provenance": self.provenance}

    def as_quad(self) -> QuadFieldProc:
        return QuadFieldProc(self.value, Fraction(0, 1), 1)

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        if isinstance(other, RationalProc):
            if self.value == other.value:
                return CompareResult(Verdict.EQUAL, "exact_rational_match", f"{self.value} == {other.value}")
            return CompareResult(Verdict.DIFFERENT, "exact_rational_distinct", f"{self.value} != {other.value}")
        if isinstance(other, QuadFieldProc):
            return self.as_quad().compare(other, max_n=max_n)
        return _bracket_compare(self, other, max_n)


@dataclass(frozen=True)
class QuadFieldProc(Process):
    """Represents a + b * sqrt(s) with a, b in Q and s square-free integer >= 1.
    Normalized: if b == 0 or s == 1, s is canonicalized to 1 and b folded into a.
    """
    a: Fraction
    b: Fraction
    s: int

    def __post_init__(self):
        if self.s < 1:
            raise ValueError("Radicand s must be >= 1.")
        if self.s == 1 and self.b != 0:
            object.__setattr__(self, "a", self.a + self.b)
            object.__setattr__(self, "b", Fraction(0, 1))
        elif self.b == 0 and self.s != 1:
            object.__setattr__(self, "s", 1)
        elif self.s > 1:
            c, s_free = square_free_decompose(Fraction(self.s, 1))
            if s_free == 1:
                object.__setattr__(self, "a", self.a + self.b * c)
                object.__setattr__(self, "b", Fraction(0, 1))
                object.__setattr__(self, "s", 1)
            elif s_free != self.s or c != 1:
                object.__setattr__(self, "b", self.b * c)
                object.__setattr__(self, "s", s_free)

    @staticmethod
    def from_sqrt(m: Fraction, prime_cap: int = 100_000) -> QuadFieldProc:
        c, s = square_free_decompose(m, prime_cap=prime_cap)
        if s == 1:
            return QuadFieldProc(c, Fraction(0, 1), 1)
        return QuadFieldProc(Fraction(0, 1), c, s)

    def is_rational(self) -> bool:
        return self.b == 0 or self.s == 1

    def norm(self) -> Fraction:
        return self.a * self.a - self.b * self.b * self.s

    def conjugate(self) -> QuadFieldProc:
        return QuadFieldProc(self.a, -self.b, self.s)

    def __add__(self, other: QuadFieldProc) -> QuadFieldProc:
        if self.is_rational():
            return QuadFieldProc(self.a + other.a, other.b, other.s)
        if other.is_rational():
            return QuadFieldProc(self.a + other.a, self.b, self.s)
        if self.s != other.s:
            raise ValueError(f"Cannot stay in single Q(sqrt(s)) for distinct s={self.s}, {other.s}; requires L4 tower.")
        return QuadFieldProc(self.a + other.a, self.b + other.b, self.s)

    def __sub__(self, other: QuadFieldProc) -> QuadFieldProc:
        return self + QuadFieldProc(-other.a, -other.b, other.s)

    def __mul__(self, other: QuadFieldProc) -> QuadFieldProc:
        if self.is_rational():
            return QuadFieldProc(self.a * other.a, self.a * other.b, other.s)
        if other.is_rational():
            return QuadFieldProc(self.a * other.a, self.b * other.a, self.s)
        if self.s != other.s:
            raise ValueError(f"Distinct s={self.s}, {other.s}; requires L4 multi-radical tower.")
        new_a = self.a * other.a + self.b * other.b * self.s
        new_b = self.a * other.b + self.b * other.a
        return QuadFieldProc(new_a, new_b, self.s)

    def __truediv__(self, other: QuadFieldProc) -> QuadFieldProc:
        nrm = other.norm()
        if nrm == 0:
            raise ZeroDivisionError("Division by zero in Q(sqrt(s)).")
        conj = other.conjugate()
        num = self * conj
        return QuadFieldProc(num.a / nrm, num.b / nrm, num.s)

    def refine(self, n: int) -> Bracket:
        if self.is_rational():
            return Bracket(self.a, self.a)
        extra = abs(self.b).numerator.bit_length() + 2
        br_s = sqrt_bracket(Fraction(self.s, 1), n + extra)
        if self.b >= 0:
            lo = self.a + self.b * br_s.lo
            hi = self.a + self.b * br_s.hi
        else:
            lo = self.a + self.b * br_s.hi
            hi = self.a + self.b * br_s.lo
        return Bracket(lo, hi)

    def certificate(self) -> Dict[str, str]:
        if self.is_rational():
            return {"kind": "Rational", "value": str(self.a)}
        return {
            "kind": "QuadField",
            "form": f"({self.a}) + ({self.b})*sqrt({self.s})",
            "min_poly": f"x^2 - ({2*self.a})*x + ({self.norm()}) = 0",
        }

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        if isinstance(other, RationalProc):
            other = other.as_quad()
        if not isinstance(other, QuadFieldProc):
            return _bracket_compare(self, other, max_n)
        if self.is_rational() and other.is_rational():
            if self.a == other.a:
                return CompareResult(Verdict.EQUAL, "rational_collapse_match", f"{self.a} == {other.a}")
            return CompareResult(Verdict.DIFFERENT, "rational_collapse_distinct", f"{self.a} != {other.a}")
        if self.s == other.s:
            if self.a == other.a and self.b == other.b:
                return CompareResult(Verdict.EQUAL, "canonical_quad_match", f"both {self.a} + {self.b}*sqrt({self.s})")
            return CompareResult(Verdict.DIFFERENT, "canonical_quad_distinct", f"same s={self.s}, coefficients differ")
        # Distinct square-free radicals s1 != s2 (at least one > 1): linearly independent over Q!
        return CompareResult(
            Verdict.DIFFERENT,
            "square_free_linear_independence",
            f"1, sqrt({self.s}), sqrt({other.s}) linearly independent over Q",
        )


def _bracket_compare(p1: Process, p2: Process, max_n: int) -> CompareResult:
    for n in range(2, max_n + 1, 4):
        b1, b2 = p1.refine(n), p2.refine(n)
        if not b1.overlaps(b2):
            return CompareResult(Verdict.DIFFERENT, f"brackets_separated_at_10^-{n}", f"{b1} vs {b2}")
    return CompareResult(Verdict.UNDETERMINED, f"brackets_overlap_through_10^-{max_n}", "no separating certificate")


# Classical Constructions (L1 + VI.13)
def compass_add(a: QuadFieldProc, b: QuadFieldProc) -> QuadFieldProc:
    return a + b

def compass_sub(a: QuadFieldProc, b: QuadFieldProc) -> QuadFieldProc:
    return a - b

def thales_mul(a: QuadFieldProc, b: QuadFieldProc) -> QuadFieldProc:
    return a * b

def thales_div(a: QuadFieldProc, b: QuadFieldProc) -> QuadFieldProc:
    return a / b

def geom_mean(a: Fraction, b: Fraction) -> QuadFieldProc:
    return QuadFieldProc.from_sqrt(a * b)

