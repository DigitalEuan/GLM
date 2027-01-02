"""``glm_universal.reasoning.prime_checkpoint`` -- a prime set as its own checkpoint.

Help round of mark I3 of ``studies/THERMAL_DRIFT_STUDY_V2_STUDY.md``: the
supplied item ``thermal_drift_study_v2`` (exp6) measured that a computed prime
set certifies itself with no stored reference copy, while a float64
plausibility check stays blind.  This module answers the three declared
questions of the study's mark I3 through the GLM, on the same frozen inputs
(seed 20270101, 2,000 seeded single bit-flips, the first 40 primes below
2,000), in exact integers and :class:`fractions.Fraction` only (D7):

1. How many of 2,000 single bit-flips injected into the computed prime set
   (the 9,592 primes below 100,000) break trial division or set order, with no
   reference copy?  Also the two ablations: trial division alone, set order
   alone.
2. Does Wilson's theorem hold on the first 40 primes below 2,000 (2 to 173,
   of the 303 below 2,000), and on how many of 40 injected single bit-flips
   in (p - 1)! does the identity break?
3. How many of 2,000 single bit-flips in the float64 X(n) output (p = 1009,
   250 steps) does a plausibility check (0 < value < 10, not NaN) catch,
   against a stored bitwise reference?

**The float64 control, read without a float.**  Question 3 is about IEEE 754
binary64 values, so this module emulates binary64 itself: a finite double is
its exact rational value (a binary fraction), and each addition, multiplication
and division is the exact rational result rounded once to the nearest binary64
value (ties to even), written as its 64-bit pattern.  A bit-flip is an XOR on
that pattern.  The module writes no float literal and calls no float
constructor: ``reasoning.exactness.module_float_sites`` reports no site.  The
random stream is ``random.Random(SEED)`` with integer draws only
(``randrange``), in the supplied script's order: the 2,000 prime-set holes and
bits, the 2,000 float bit indices, the 40 Wilson bit indices.

Created 1 January 2027 (Phase 585, the I3 help round of thermal_drift_study_v2).
"""

from __future__ import annotations

import math
import random
from fractions import Fraction
from typing import Dict, List, Optional, Tuple

__all__ = [
    "SEED", "LIMIT", "TRIALS", "P", "STEPS", "WILSON_BELOW", "WILSON_COUNT",
    "sieve", "is_prime_trial", "double_from_fraction", "fraction_from_double",
    "recurrence_bits", "prime_flip_counts", "float_flip_counts",
    "wilson_counts", "prime_checkpoint_report", "prime_checkpoint_text",
]

#: The frozen inputs of the study's mark I3 (the supplied exp6 seed).
SEED = 20270101
LIMIT = 100000
TRIALS = 2000
P = 1009
STEPS = 250
WILSON_BELOW = 2000
WILSON_COUNT = 40

#: True when a single bit-flip of a float64 value can be seen without
#: a reference copy: the plausibility window of the supplied experiment.
PLAUSIBLE_LOW = 0
PLAUSIBLE_HIGH = 10

SIGN_BIT = 1 << 63
EXPONENT_ALL_ONES = 0x7FF
FRACTION_MASK = (1 << 52) - 1
INFINITY_BITS = EXPONENT_ALL_ONES << 52


def sieve(limit: int) -> List[int]:
    """Every prime at most ``limit``, by the sieve of Eratosthenes."""
    flags = bytearray([1]) * (limit + 1)
    flags[0:2] = b"\x00\x00"
    for i in range(2, math.isqrt(limit) + 1):
        if flags[i]:
            flags[i * i::i] = bytearray(len(flags[i * i::i]))
    return [i for i, flag in enumerate(flags) if flag]


def is_prime_trial(n: int) -> bool:
    """Trial division: exact membership without a stored prime set."""
    if n < 2:
        return False
    if n % 2 == 0:
        return n == 2
    f = 3
    while f * f <= n:
        if n % f == 0:
            return False
        f += 2
    return True


# ---------------------------------------------------------------------------
# Binary64, emulated in exact integers and Fractions


def _round_to_even(q: Fraction) -> int:
    """Round a non-negative Fraction to the nearest integer, ties to even."""
    whole, rest = divmod(q.numerator, q.denominator)
    twice = 2 * rest - q.denominator
    if twice > 0 or (twice == 0 and (whole & 1)):
        whole += 1
    return whole


def _power_of_two(exponent: int) -> Fraction:
    if exponent >= 0:
        return Fraction(1 << exponent)
    return Fraction(1, 1 << (-exponent))


def double_from_fraction(q: Fraction) -> int:
    """The 64-bit pattern of the binary64 value nearest ``q`` (ties to even)."""
    if q == 0:
        return 0
    if q < 0:
        return double_from_fraction(-q) | SIGN_BIT
    e = q.numerator.bit_length() - q.denominator.bit_length()
    if _power_of_two(e) > q:
        e -= 1
    while _power_of_two(e + 1) <= q:
        e += 1
    if e < -1022:
        m = _round_to_even(q * _power_of_two(1074))
        if m == 0:
            return 0
        if m < (1 << 52):
            return m
        return ((-1022 + 1023) << 52)
    m = _round_to_even(q * _power_of_two(52 - e))
    if m == (1 << 53):
        m >>= 1
        e += 1
    if e > 1023:
        return INFINITY_BITS
    return ((e + 1023) << 52) | (m - (1 << 52))


def fraction_from_double(bits: int) -> Tuple[str, Optional[Fraction]]:
    """Classify a 64-bit pattern: ``finite`` (with its exact value), ``inf`` or ``nan``."""
    sign = (bits >> 63) & 1
    exponent = (bits >> 52) & EXPONENT_ALL_ONES
    fraction = bits & FRACTION_MASK
    if exponent == EXPONENT_ALL_ONES:
        return ("nan", None) if fraction else ("inf", None)
    if exponent == 0:
        value = Fraction(fraction) * _power_of_two(-1074)
    else:
        value = Fraction((1 << 52) + fraction) * _power_of_two(exponent - 1075)
    return ("finite", -value if sign else value)


def _finite_value(bits: int) -> Fraction:
    kind, value = fraction_from_double(bits)
    if kind != "finite" or value is None:
        raise ValueError("binary64 operand is not finite")
    return value


def _double_add_bits(a: int, b: int) -> int:
    return double_from_fraction(_finite_value(a) + _finite_value(b))


def _double_mul_bits(a: int, b: int) -> int:
    return double_from_fraction(_finite_value(a) * _finite_value(b))


def _double_div_bits(a: int, b: int) -> int:
    return double_from_fraction(_finite_value(a) / _finite_value(b))


def recurrence_bits() -> int:
    """The final binary64 pattern of X(n): p = 1009, a = (p+1)/p, x0 = 1/2, 250 steps."""
    one = double_from_fraction(Fraction(1))
    half = double_from_fraction(Fraction(1, 2))
    p_bits = double_from_fraction(Fraction(P))
    a = _double_div_bits(_double_add_bits(p_bits, one), p_bits)
    inv_p = _double_div_bits(one, p_bits)
    x = half
    for i in range(STEPS):
        term = inv_p if (i & 1) == 0 else (inv_p | SIGN_BIT)
        x = _double_add_bits(_double_mul_bits(a, x), term)
    return x


# ---------------------------------------------------------------------------
# The three declared questions


def prime_flip_counts(rng: random.Random, primes: List[int]) -> Dict[str, int]:
    """Question 1: single bit-flips in the computed prime set, judged without a reference."""
    detected = 0
    trial_alone = 0
    order_alone = 0
    for _ in range(TRIALS):
        idx = rng.randrange(len(primes))
        p = primes[idx]
        bit = rng.randrange(p.bit_length())
        flipped = p ^ (1 << bit)
        ok_prime = is_prime_trial(flipped) and flipped <= LIMIT
        ok_order = ((idx == 0 or flipped > primes[idx - 1])
                    and (idx == len(primes) - 1 or flipped < primes[idx + 1]))
        if not ok_prime:
            trial_alone += 1
        if not ok_order:
            order_alone += 1
        if not (ok_prime and ok_order):
            detected += 1
    return {"trials": TRIALS,
            "detected_by_self_verification": detected,
            "trial_division_alone_detected": trial_alone,
            "set_order_alone_detected": order_alone}


def float_flip_counts(rng: random.Random, value_bits: int) -> Dict[str, int]:
    """Question 3: single bit-flips in the final float64 value, plausibility vs a bitwise reference."""
    plausibility = 0
    bitwise = 0
    for _ in range(TRIALS):
        bit = rng.randrange(64)
        flipped = value_bits ^ (1 << bit)
        kind, value = fraction_from_double(flipped)
        plausible = (kind == "finite" and value is not None
                     and PLAUSIBLE_LOW < value < PLAUSIBLE_HIGH)
        if not plausible:
            plausibility += 1
        if flipped != value_bits:
            bitwise += 1
    return {"trials": TRIALS,
            "plausibility_detected": plausibility,
            "bitwise_reference_detected": bitwise,
            "recurrence_p": P,
            "recurrence_steps": STEPS}


def wilson_counts(rng: random.Random, primes: List[int]) -> Dict[str, object]:
    """Question 2: Wilson's theorem on the first 40 primes below 2,000 and 40 injected flips."""
    small = [p for p in primes if p < WILSON_BELOW]
    first = small[:WILSON_COUNT]
    holds = all(math.factorial(p - 1) % p == p - 1 for p in first)
    breaks = 0
    for p in first:
        k = rng.randrange(1, 20)
        corrupted = (math.factorial(p - 1) ^ (1 << k)) % p
        if corrupted != p - 1:
            breaks += 1
    return {"wilson_holds": holds,
            "primes_checked": len(first),
            "last_prime": first[-1],
            "primes_below_2000": len(small),
            "breaks_after_flip": breaks}


def prime_checkpoint_report() -> Dict[str, object]:
    """All three declared answers on the frozen seed, read in exact integers."""
    rng = random.Random(SEED)
    primes = sieve(LIMIT)
    q1 = prime_flip_counts(rng, primes)
    value_bits = recurrence_bits()
    q3 = float_flip_counts(rng, value_bits)
    q2 = wilson_counts(rng, primes)
    return {
        "seed": SEED,
        "limit": LIMIT,
        "primes_below_limit": len(primes),
        "question_1": q1,
        "question_2": q2,
        "question_3": q3,
        "exact_path": True,
    }


def prime_checkpoint_text(report: Optional[Dict[str, object]] = None,
                          which: str = "") -> str:
    """One plain-English line for each declared question, or for all three."""
    r = report if report is not None else prime_checkpoint_report()
    q1 = r["question_1"]
    q2 = r["question_2"]
    q3 = r["question_3"]
    lines = {
        "1": (f"question 1: {q1['detected_by_self_verification']} of {q1['trials']} "
              f"single bit-flips in the computed prime set ({r['primes_below_limit']} "
              f"primes below {LIMIT}, seed {SEED}) break trial division or set order "
              f"with no reference copy; ablated, trial division alone catches "
              f"{q1['trial_division_alone_detected']} and set order alone "
              f"{q1['set_order_alone_detected']}"),
        "2": (f"question 2: Wilson's theorem holds on the first {q2['primes_checked']} "
              f"primes below {WILSON_BELOW} (2 to {q2['last_prime']}, of "
              f"{q2['primes_below_2000']}), and one injected bit-flip breaks it on "
              f"{q2['breaks_after_flip']} of {q2['primes_checked']} (the one that "
              f"holds is p = 2)"),
        "3": (f"question 3: a float64 plausibility check catches "
              f"{q3['plausibility_detected']} of {q3['trials']} single bit-flips in "
              f"the X(n) output (p = {q3['recurrence_p']}, {q3['recurrence_steps']} "
              f"steps), against {q3['bitwise_reference_detected']} of "
              f"{q3['trials']} by a stored bitwise reference"),
    }
    if which in lines:
        return lines[which]
    return ("prime checkpoint: " + "; ".join(lines[k] for k in ("1", "2", "3"))
            + "; read in exact integers and Fractions (binary64 emulated exactly, "
              "no float site)")
