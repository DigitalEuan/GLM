#!/usr/bin/env python3
"""Phase 3 (L6-L8): ApproximateInput, Live Undetermined Verdict & CauchyProcess.
100% UBP-compliant: fractions.Fraction and int only. Zero floats, zero float(), zero round().
Implements:
  L6: ApproxInputProc (bounded UI/sensor [lo, hi] with provenance, non-refinable floor)
  L7: IntervalProc arithmetic (+, -, *, /, sqrt) & live Verdict.UNDETERMINED
  L8: CauchyProc (Machin pi, rational-bracket cos/sin for Thales 48 deg ray)
"""
from __future__ import annotations
from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Dict, Optional

from proc_geom_core import (
    Bracket, CompareResult, Process, QuadFieldProc, RationalProc, Verdict,
    sqrt_bracket,
)


@dataclass(frozen=True)
class ApproxInputProc(Process):
    """Bounded measurement or UI input [lo, hi] that cannot be refined below its floor."""
    lo: Fraction
    hi: Fraction
    provenance: str = "measurement"

    def __post_init__(self):
        if self.lo > self.hi:
            raise ValueError("ApproxInputProc requires lo <= hi.")

    def refine(self, n: int) -> Bracket:
        return Bracket(self.lo, self.hi)

    def certificate(self) -> Dict[str, str]:
        return {
            "kind": "ApproximateInput",
            "lo": str(self.lo),
            "hi": str(self.hi),
            "floor_width": str(self.hi - self.lo),
            "provenance": self.provenance,
            "refinable": "False",
        }

    def compare(self, other: Process, max_n: int = 30) -> CompareResult:
        br_self = self.refine(max_n)
        br_other = other.refine(max_n)
        if not br_self.overlaps(br_other):
            return CompareResult(
                Verdict.DIFFERENT,
                "approximate_floor_separated",
                f"[{br_self.lo}, {br_self.hi}] disjoint from [{br_other.lo}, {br_other.hi}]",
            )
        return CompareResult(
            Verdict.UNDETERMINED,
            "approximate_floor_overlaps_target",
            f"floor [{br_self.lo}, {br_self.hi}] overlaps [{br_other.lo}, {br_other.hi}]",
        )


def interval_add(p1: Process, p2: Process) -> ApproxInputProc:
    b1, b2 = p1.refine(20), p2.refine(20)
    return ApproxInputProc(b1.lo + b2.lo, b1.hi + b2.hi, "interval_add")

def interval_sub(p1: Process, p2: Process) -> ApproxInputProc:
    b1, b2 = p1.refine(20), p2.refine(20)
    return ApproxInputProc(b1.lo - b2.hi, b1.hi - b2.lo, "interval_sub")

def interval_mul(p1: Process, p2: Process) -> ApproxInputProc:
    b1, b2 = p1.refine(20), p2.refine(20)
    prods = (b1.lo * b2.lo, b1.lo * b2.hi, b1.hi * b2.lo, b1.hi * b2.hi)
    return ApproxInputProc(min(prods), max(prods), "interval_mul")

def interval_div(p1: Process, p2: Process) -> ApproxInputProc:
    b1, b2 = p1.refine(20), p2.refine(20)
    if b2.lo <= 0 <= b2.hi:
        raise ZeroDivisionError("Interval division straddles zero; result unbounded.")
    quots = (b1.lo / b2.lo, b1.lo / b2.hi, b1.hi / b2.lo, b1.hi / b2.hi)
    return ApproxInputProc(min(quots), max(quots), "interval_div")

def interval_sqrt(p: Process, n: int = 20) -> ApproxInputProc:
    b = p.refine(n)
    if b.lo < 0:
        raise ValueError("Interval sqrt cannot certify negative lower bound.")
    return ApproxInputProc(sqrt_bracket(b.lo, n).lo, sqrt_bracket(b.hi, n).hi, "interval_sqrt")


# L8: Transcendental CauchyProcess (Machin pi & Taylor sin/cos with Lagrange bounds)
def _atan_recip_bracket(m: int, k_terms: int) -> Bracket:
    """Alternating series bracket for arctan(1/m), m >= 2 integer.
    Partial sum S_k and S_{k+1} bracket arctan(1/m) monotonically.
    """
    s = Fraction(0, 1)
    m_sq = m * m
    p_pow = Fraction(1, m)
    for j in range(k_terms):
        term = p_pow / (2 * j + 1)
        if j % 2 == 0:
            s += term
        else:
            s -= term
        p_pow /= m_sq
    next_term = p_pow / (2 * k_terms + 1)
    if k_terms % 2 == 0:
        # Next term is positive -> s <= exact <= s + next_term
        return Bracket(s, s + next_term)
    else:
        # Next term is negative -> s - next_term <= exact <= s
        return Bracket(s - next_term, s)


def pi_bracket(n: int) -> Bracket:
    """Certified rational bracket for pi via Machin's formula: pi = 16*atan(1/5) - 4*atan(1/239)."""
    # Width of 16*atan(1/5) after K terms is <= 16 / ((2K+1)*5^(2K+1))
    k5 = 1
    while 16 * (10 ** (n + 1)) > (2 * k5 + 1) * (5 ** (2 * k5 + 1)):
        k5 += 1
    k239 = 1
    while 4 * (10 ** (n + 1)) > (2 * k239 + 1) * (239 ** (2 * k239 + 1)):
        k239 += 1
    b5 = _atan_recip_bracket(5, k5)
    b239 = _atan_recip_bracket(239, k239)
    lo = 16 * b5.lo - 4 * b239.hi
    hi = 16 * b5.hi - 4 * b239.lo
    return Bracket(lo, hi)


def _cos_sin_taylor_bracket(x: Fraction, n: int) -> Tuple[Bracket, Bracket]:
    """Certified Taylor brackets for cos(x) and sin(x) for |x| <= 4 using Lagrange remainder."""
    # Choose K such that |x|^(2K) / (2K)! <= 10^-(n+2)
    abs_x = abs(x)
    fact = 1
    pow_x = Fraction(1, 1)
    k = 1
    while True:
        fact *= (2 * k - 1) * (2 * k)
        pow_x *= abs_x * abs_x
        rem = pow_x / fact
        if rem <= Fraction(1, 10 ** (n + 2)):
            break
        k += 1
    # Compute cos(x) partial sum up to x^(2k-2)/(2k-2)!
    cos_sum = Fraction(0, 1)
    sin_sum = Fraction(0, 1)
    term_cos = Fraction(1, 1)
    term_sin = x
    for j in range(k):
        if j % 2 == 0:
            cos_sum += term_cos
            sin_sum += term_sin
        else:
            cos_sum -= term_cos
            sin_sum -= term_sin
        denom_cos = (2 * j + 1) * (2 * j + 2)
        term_cos = term_cos * x * x / denom_cos
        denom_sin = (2 * j + 2) * (2 * j + 3)
        term_sin = term_sin * x * x / denom_sin
    # Remainder bound for cos: |x|^(2k)/(2k)!; for sin: |x|^(2k+1)/(2k+1)!
    rem_cos = pow_x / fact
    rem_sin = rem_cos * abs_x / (2 * k + 1)
    return (
        Bracket(cos_sum - rem_cos, cos_sum + rem_cos),
        Bracket(sin_sum - rem_sin, sin_sum + rem_sin),
    )


@dataclass(frozen=True)
class CauchyProc(Process):
    """Constructive transcendental process with certified refine(n) and modulus."""
    name: str
    refine_fn: Callable[[int], Bracket]
    cert_note: str

    def refine(self, n: int) -> Bracket:
        return self.refine_fn(n)

    def certificate(self) -> Dict[str, str]:
        return {"kind": "CauchyProcess", "name": self.name, "certificate": self.cert_note}

    def compare(self, other: Process, max_n: int = 20) -> CompareResult:
        if isinstance(other, CauchyProc) and self.name == other.name:
            return CompareResult(Verdict.EQUAL, "identical_cauchy_generator", self.name)
        for n in range(2, max_n + 1, 2):
            b1, b2 = self.refine(n), other.refine(n)
            if not b1.overlaps(b2):
                return CompareResult(Verdict.DIFFERENT, f"brackets_separated_at_10^-{n}", f"[{b1.lo}, {b1.hi}] vs [{b2.lo}, {b2.hi}]")
        return CompareResult(Verdict.UNDETERMINED, f"brackets_overlap_through_10^-{max_n}", "no separating certificate")


def make_pi_process() -> CauchyProc:
    return CauchyProc("pi", pi_bracket, "Machin: 16*atan(1/5) - 4*atan(1/239)")

def make_cos_deg_process(deg_num: int, deg_den: int = 1) -> CauchyProc:
    """Construct certified cos(deg * pi / 180) as a CauchyProcess."""
    angle_frac = Fraction(deg_num, deg_den) / 180
    def ref(n: int) -> Bracket:
        br_pi = pi_bracket(n + 3)
        # cos is decreasing on [0, pi], monotonic on [0, pi]
        x_lo = angle_frac * br_pi.lo
        x_hi = angle_frac * br_pi.hi
        c_lo, _ = _cos_sin_taylor_bracket(x_hi, n + 2)
        c_hi, _ = _cos_sin_taylor_bracket(x_lo, n + 2)
        return Bracket(min(c_lo.lo, c_hi.lo), max(c_lo.hi, c_hi.hi))
    return CauchyProc(f"cos({deg_num}/{deg_den} deg)", ref, "Taylor+Lagrange over Machin pi")

def make_sin_deg_process(deg_num: int, deg_den: int = 1) -> CauchyProc:
    """Construct certified sin(deg * pi / 180) as a CauchyProcess."""
    angle_frac = Fraction(deg_num, deg_den) / 180
    def ref(n: int) -> Bracket:
        br_pi = pi_bracket(n + 3)
        x_lo = angle_frac * br_pi.lo
        x_hi = angle_frac * br_pi.hi
        _, s_lo = _cos_sin_taylor_bracket(x_lo, n + 2)
        _, s_hi = _cos_sin_taylor_bracket(x_hi, n + 2)
        return Bracket(min(s_lo.lo, s_hi.lo), max(s_lo.hi, s_hi.hi))
    return CauchyProc(f"sin({deg_num}/{deg_den} deg)", ref, "Taylor+Lagrange over Machin pi")

