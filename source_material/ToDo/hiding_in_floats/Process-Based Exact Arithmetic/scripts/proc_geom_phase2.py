#!/usr/bin/env python3
"""Phase 2 (L4-L5): Multi-Radical Towers, Nested Constructibles & Exact Recognizer.
100% UBP-compliant: fractions.Fraction and int only. Zero floats, zero float(), zero round().
Implements:
  L4: MultiRadicalProc (Q(sqrt(s1), ..., sqrt(sm)) with prime-conjugate division)
      NestedSqrtProc (sqrt(inner) with Ramanujan quadratic denesting & certified bracketing)
  L5: recognize_quad_surd (pure-integer 3D LLL lattice recognizer for a + b*sqrt(s))
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Optional, Tuple

from proc_geom_core import (
    Bracket, CompareResult, Process, QuadFieldProc, RationalProc, Verdict,
    sqrt_bracket, square_free_decompose,
)


def _smallest_prime_factor(n: int) -> int:
    if n % 2 == 0:
        return 2
    d = 3
    while d * d <= n:
        if n % d == 0:
            return d
        d += 2
    return n


class MultiRadicalProc(Process):
    """Exact element of Q(sqrt(s1), ..., sqrt(sm)): sum_{s} c_s * sqrt(s),
    where every key s >= 1 is square-free and c_s != 0 (except canonical zero = {}).
    Equality is decided instantaneously by Besicovitch linear independence of {sqrt(s)}.
    """
    def __init__(self, terms: Optional[Dict[int, Fraction]] = None):
        cleaned: Dict[int, Fraction] = {}
        if terms:
            for s, c in terms.items():
                if c == 0:
                    continue
                k, s_free = square_free_decompose(Fraction(s, 1))
                coeff = c * k
                if coeff != 0:
                    cleaned[s_free] = cleaned.get(s_free, Fraction(0, 1)) + coeff
                    if cleaned[s_free] == 0:
                        del cleaned[s_free]
        self.terms: Dict[int, Fraction] = dict(sorted(cleaned.items()))

    @staticmethod
    def from_rational(q: Fraction) -> MultiRadicalProc:
        return MultiRadicalProc({1: q} if q != 0 else {})

    @staticmethod
    def from_quad(qf: QuadFieldProc) -> MultiRadicalProc:
        return MultiRadicalProc({1: qf.a, qf.s: qf.b})

    def is_zero(self) -> bool:
        return len(self.terms) == 0

    def is_rational(self) -> bool:
        return len(self.terms) == 0 or (len(self.terms) == 1 and 1 in self.terms)

    def rational_value(self) -> Fraction:
        if not self.is_rational():
            raise ValueError("Not a rational value.")
        return self.terms.get(1, Fraction(0, 1))

    def __add__(self, other: MultiRadicalProc) -> MultiRadicalProc:
        res = dict(self.terms)
        for s, c in other.terms.items():
            res[s] = res.get(s, Fraction(0, 1)) + c
        return MultiRadicalProc(res)

    def __sub__(self, other: MultiRadicalProc) -> MultiRadicalProc:
        res = dict(self.terms)
        for s, c in other.terms.items():
            res[s] = res.get(s, Fraction(0, 1)) - c
        return MultiRadicalProc(res)

    def __neg__(self) -> MultiRadicalProc:
        return MultiRadicalProc({s: -c for s, c in self.terms.items()})

    def __mul__(self, other: MultiRadicalProc) -> MultiRadicalProc:
        res: Dict[int, Fraction] = {}
        for s1, c1 in self.terms.items():
            for s2, c2 in other.terms.items():
                k, s_free = square_free_decompose(Fraction(s1 * s2, 1))
                val = c1 * c2 * k
                res[s_free] = res.get(s_free, Fraction(0, 1)) + val
        return MultiRadicalProc(res)

    def inverse(self) -> MultiRadicalProc:
        """Exact multiplicative inverse by iterative prime-conjugate elimination."""
        if self.is_zero():
            raise ZeroDivisionError("Division by zero in MultiRadicalProc.")
        num = MultiRadicalProc.from_rational(Fraction(1, 1))
        den = self
        while not den.is_rational():
            # Pick a prime p dividing some radicand s > 1 in den
            s_pick = next(s for s in den.terms if s > 1)
            p = _smallest_prime_factor(s_pick)
            # Split den = A + B*sqrt(p) where A has terms with p not dividing s,
            # and B*sqrt(p) has terms with p dividing s.
            a_terms: Dict[int, Fraction] = {}
            b_terms: Dict[int, Fraction] = {}
            for s, c in den.terms.items():
                if s % p == 0:
                    b_terms[s // p] = c
                else:
                    a_terms[s] = c
            A = MultiRadicalProc(a_terms)
            B = MultiRadicalProc(b_terms)
            sqrt_p = MultiRadicalProc({p: Fraction(1, 1)})
            conj = A - B * sqrt_p
            num = num * conj
            den = (A * A) - (B * B * MultiRadicalProc.from_rational(Fraction(p, 1)))
        q_den = den.rational_value()
        return num * MultiRadicalProc.from_rational(Fraction(1, 1) / q_den)

    def __truediv__(self, other: MultiRadicalProc) -> MultiRadicalProc:
        return self * other.inverse()

    def refine(self, n: int) -> Bracket:
        if self.is_zero():
            return Bracket(Fraction(0, 1), Fraction(0, 1))
        if self.is_rational():
            v = self.rational_value()
            return Bracket(v, v)
        m_terms = len(self.terms)
        extra = m_terms.bit_length() + 2
        lo_sum, hi_sum = Fraction(0, 1), Fraction(0, 1)
        for s, c in self.terms.items():
            if s == 1:
                lo_sum += c
                hi_sum += c
            else:
                c_extra = abs(c).numerator.bit_length() + extra
                br = sqrt_bracket(Fraction(s, 1), n + c_extra)
                if c >= 0:
                    lo_sum += c * br.lo
                    hi_sum += c * br.hi
                else:
                    lo_sum += c * br.hi
                    hi_sum += c * br.lo
        return Bracket(lo_sum, hi_sum)

    def certificate(self) -> Dict[str, str]:
        if self.is_zero():
            return {"kind": "MultiRadical", "value": "0"}
        parts = [f"({c})*sqrt({s})" if s > 1 else f"({c})" for s, c in self.terms.items()]
        return {"kind": "MultiRadical", "form": " + ".join(parts), "basis": "Besicovitch_Q_independent"}

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        if isinstance(other, RationalProc):
            other = MultiRadicalProc.from_rational(other.value)
        elif isinstance(other, QuadFieldProc):
            other = MultiRadicalProc.from_quad(other)
        if isinstance(other, MultiRadicalProc):
            if self.terms == other.terms:
                return CompareResult(Verdict.EQUAL, "besicovitch_canonical_match", str(self.terms))
            return CompareResult(Verdict.DIFFERENT, "besicovitch_linear_independence", f"{self.terms} != {other.terms}")
        # Fallback to bracket separation
        for n in range(2, max_n + 1, 4):
            b1, b2 = self.refine(n), other.refine(n)
            if not b1.overlaps(b2):
                return CompareResult(Verdict.DIFFERENT, f"brackets_separated_at_10^-{n}", f"{b1} vs {b2}")
        return CompareResult(Verdict.UNDETERMINED, f"brackets_overlap_through_10^-{max_n}", "no separating certificate")


def denest_quad_sqrt(a: Fraction, b: Fraction, s: int) -> Optional[MultiRadicalProc]:
    """Ramanujan/Landau quadratic denesting for sqrt(a + b*sqrt(s)), a > 0, s > 1 square-free.
    Denests iff Delta = a^2 - b^2*s is a rational square d^2 >= 0.
    """
    if a <= 0:
        return None
    delta = a * a - b * b * s
    if delta < 0:
        return None
    d, s_d = square_free_decompose(delta)
    if s_d != 1:
        return None
    # sqrt(a + b*sqrt(s)) = sqrt((a+d)/2) + sgn(b)*sqrt((a-d)/2)
    c1, s1 = square_free_decompose((a + d) / 2)
    c2, s2 = square_free_decompose((a - d) / 2)
    sgn = 1 if b >= 0 else -1
    return MultiRadicalProc({s1: c1}) + MultiRadicalProc({s2: sgn * c2})


@dataclass(frozen=True)
class NestedSqrtProc(Process):
    """Constructible nested radical sqrt(inner) for inner >= 0."""
    inner: Process

    @staticmethod
    def build(inner: Process) -> Process:
        if isinstance(inner, QuadFieldProc) and not inner.is_rational():
            denested = denest_quad_sqrt(inner.a, inner.b, inner.s)
            if denested is not None:
                return denested
        if isinstance(inner, MultiRadicalProc) and inner.is_rational():
            c, s = square_free_decompose(inner.rational_value())
            return MultiRadicalProc({s: c})
        if isinstance(inner, MultiRadicalProc) and len(inner.terms) == 2 and 1 in inner.terms:
            s_other = next(k for k in inner.terms if k > 1)
            denested = denest_quad_sqrt(inner.terms[1], inner.terms[s_other], s_other)
            if denested is not None:
                return denested
        return NestedSqrtProc(inner)

    def refine(self, n: int) -> Bracket:
        # Guard precision for outer sqrt
        br_in = self.inner.refine(2 * n + 4)
        if br_in.hi < 0:
            raise ValueError("Negative inner bracket in NestedSqrtProc.")
        lo_in = max(Fraction(0, 1), br_in.lo)
        br_lo = sqrt_bracket(lo_in, n + 2)
        br_hi = sqrt_bracket(br_in.hi, n + 2)
        return Bracket(br_lo.lo, br_hi.hi)

    def certificate(self) -> Dict[str, str]:
        return {"kind": "NestedSqrt", "relation": "value^2 == inner", "inner_cert": str(self.inner.certificate())}

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        if isinstance(other, NestedSqrtProc):
            if self.inner.compare(other.inner, max_n=max_n).verdict == Verdict.EQUAL:
                return CompareResult(Verdict.EQUAL, "equal_radicand_processes", "inner processes equal")
        for n in range(2, max_n + 1, 4):
            b1, b2 = self.refine(n), other.refine(n)
            if not b1.overlaps(b2):
                return CompareResult(Verdict.DIFFERENT, f"brackets_separated_at_10^-{n}", f"{b1} vs {b2}")
        return CompareResult(Verdict.UNDETERMINED, f"brackets_overlap_through_10^-{max_n}", "no separating certificate")


# L5: Pure-Integer 3D LLL Exact Recognizer for a + b*sqrt(s)
def _dot(u: List[int], v: List[int]) -> int:
    return sum(x * y for x, y in zip(u, v))

def _lll_integer_3d(basis: List[List[int]]) -> List[List[int]]:
    """Pure-integer exact Gram-Schmidt / LLL reduction (3 vectors in Z^4) with delta = 3/4."""
    B = [row[:] for row in basis]
    n = len(B)

    def gs():
        # Store orthogonalized vectors as Fractions for exactness (no floats!)
        b_star: List[List[Fraction]] = []
        mu = [[Fraction(0) for _ in range(n)] for _ in range(n)]
        norm_sq: List[Fraction] = []
        for i in range(n):
            v = [Fraction(x) for x in B[i]]
            for j in range(i):
                num = sum(Fraction(B[i][k]) * b_star[j][k] for k in range(len(v)))
                mu[i][j] = num / norm_sq[j]
                v = [v[k] - mu[i][j] * b_star[j][k] for k in range(len(v))]
            b_star.append(v)
            norm_sq.append(sum(x * x for x in v))
        return mu, norm_sq

    k = 1
    while k < n:
        mu, norm_sq = gs()
        for j in range(k - 1, -1, -1):
            # Nearest integer to Fraction mu[k][j]
            m_frac = mu[k][j]
            q_int = (2 * m_frac.numerator + m_frac.denominator) // (2 * m_frac.denominator)
            if q_int != 0:
                B[k] = [B[k][idx] - q_int * B[j][idx] for idx in range(len(B[k]))]
                mu, norm_sq = gs()
        # Lovasz condition with delta = 3/4
        if norm_sq[k] >= (Fraction(3, 4) - mu[k][k - 1] * mu[k][k - 1]) * norm_sq[k - 1]:
            k += 1
        else:
            B[k], B[k - 1] = B[k - 1], B[k]
            k = max(k - 1, 1)
    return B


def recognize_quad_surd(
    q_approx: Fraction,
    eps: Fraction,
    candidate_radicands: Tuple[int, ...] = (2, 3, 5, 6, 7),
    max_den: int = 1000,
) -> Tuple[str, Optional[QuadFieldProc], str]:
    """Lift a rational approximation q_approx (within eps) to a + b*sqrt(s)
    using pure-integer 3D LLL lattice reduction. Returns (Verdict, candidate, reason).
    """
    scale = 10 ** 18
    Q = (q_approx.numerator * scale) // q_approx.denominator
    matches: List[QuadFieldProc] = []
    for s in candidate_radicands:
        R = isqrt(s * scale * scale)
        # Basis for c0*1 + c1*sqrt(s) - c2*q ≈ 0
        basis = [
            [1, 0, 0, scale],
            [0, 1, 0, R],
            [0, 0, 1, -Q],
        ]
        red = _lll_integer_3d(basis)
        for vec in red:
            c0, c1, c2, _ = vec
            if c2 == 0 or c1 == 0 or abs(c2) > max_den or abs(c0) > max_den or abs(c1) > max_den:
                continue
            cand = QuadFieldProc(Fraction(c0, c2), Fraction(c1, c2), s)
            br = cand.refine(20)
            if br.lo - eps <= q_approx <= br.hi + eps:
                # Check uniqueness in matches
                if not any(m.compare(cand).verdict == Verdict.EQUAL for m in matches):
                    matches.append(cand)
    if len(matches) == 1:
        return Verdict.EQUAL, matches[0], f"unique_LLL_match_within_{eps}"
    if len(matches) == 0:
        return Verdict.UNDETERMINED, None, f"no_small_surd_within_{eps}"
    return Verdict.UNDETERMINED, None, f"ambiguous_{len(matches)}_candidates_within_{eps}"

