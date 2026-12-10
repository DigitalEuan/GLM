"""``glm_universal.reasoning.noisecore_primality`` -- the item's primality rule, measured against the tree's own.

Ported from ``v27_noisecore 7 8`` (``source_material/ToDo``), whose headline
claim is:

* every integer ``N`` from 2 to 100,000 is classified by whether any fraction
  ``N/k`` reduces to an integer for ``k`` from 2 to ``isqrt(N)``;
* a **prime has no collapse event** -- no such ``k`` exists;
* the reported accuracy is 100%, with no false positive and no false negative,
  and the reading offered is that composites are *resonant exceptions* and
  primes are not special.

This module implements the rule exactly, **as the item states it**, and then
puts it beside the tree's own route, :func:`glm_universal.reasoning.pcgs.is_prime`.

What the rule is, said plainly: ``N`` is composite exactly when some ``k`` in
``[2, isqrt(N)]`` divides it.  That is trial division.  It is exact, and it is
also *the* certificate of compositeness -- a divisor is the proof -- so the
question the intake asks of it ("does it answer something the certificates
cannot?") has to be answered from the measurement, not from the wording.

*Created 9 December 2026.*
"""

from __future__ import annotations

from math import isqrt
from typing import Dict, Tuple

__all__ = ["spectrum", "resonates", "classify", "compare", "report"]

#: The sweep the item claims: every integer from 2 to this limit.
LIMIT = 100_000


def spectrum(n: int) -> Tuple[int, ...]:
    """The ``k`` in ``[2, isqrt(n)]`` whose fraction ``n/k`` reduces to an integer."""
    if n < 4:
        return ()
    return tuple(k for k in range(2, isqrt(n) + 1) if n % k == 0)


def resonates(n: int) -> bool:
    """Whether any ``n/k`` reduces to an integer -- the item's collapse event."""
    return bool(spectrum(n))


def classify(n: int) -> str:
    """The item's two words for an integer."""
    return "resonant" if resonates(n) else "no collapse"


def compare(limit: int = LIMIT) -> Dict[str, object]:
    """The item's rule against :func:`pcgs.is_prime`, over ``2 .. limit``."""
    from glm_universal.reasoning import pcgs

    agree = disagree = primes = composites = 0
    first_disagreement = ""
    widest = (0, 0)
    for n in range(2, limit + 1):
        mine = not resonates(n)          # "no collapse" means prime
        theirs = bool(pcgs.is_prime(n))
        if mine == theirs:
            agree += 1
        else:
            disagree += 1
            if not first_disagreement:
                first_disagreement = f"{n}: item says {classify(n)}, is_prime says {theirs}"
        if theirs:
            primes += 1
        else:
            composites += 1
        width = len(spectrum(n))
        if width > widest[1]:
            widest = (n, width)
    return {
        "integers swept": limit - 1,
        "agree": agree,
        "disagree": disagree,
        "primes": primes,
        "composites": composites,
        "first disagreement": first_disagreement or "none",
        "widest spectrum": f"n = {widest[0]}, {widest[1]} divisors",
    }


def report(limit: int = LIMIT) -> str:
    """The comparison as a short table."""
    figures = compare(limit)
    lines = [f"the item's rule against the tree's is_prime, 2 to {limit}"]
    for key, value in figures.items():
        lines.append(f"  {key:20} {value}")
    return "\n".join(lines)
