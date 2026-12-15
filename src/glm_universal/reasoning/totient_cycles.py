"""The item's totient kinetics, read exactly: the sub-cycles of an N-gon.

The item ``spatial_arithmetic_study`` holds a second system in its
``spatial_totient_kinetics/`` folder, and it is the most developed thing in
that folder: a closed form for the number of internal diagonal loops of a
regular N-gon, and a defect equation for the change in those loops when two
polygons are joined.

* An observer at vertex 0 of a regular N-gon who jumps *k* vertices at a time
  visits ``N / gcd(N, k)`` vertices, so the jump closes a proper sub-polygon
  exactly when ``gcd(N, k) > 1``.  Counting those jumps over
  ``k = 2 .. N // 2`` is the definition (:func:`sub_cycles`).
* The item's theorem is that the same count has a closed form,
  ``C(N) = floor(N/2) - phi(N)/2`` (:func:`sub_cycles_closed`).
* Joining two polygons changes the count by
  ``C(A+B) - C(A) - C(B)``, and the item states it as
  ``[A and B both odd] + (phi(A) + phi(B) - phi(A+B)) / 2``
  (:func:`defect`, :func:`defect_formula`).

Everything here is integer arithmetic (D7): the item's radius and its
"geometric tension" are floats and are **not** ported, because no reading
below needs them.  The item's own census is reproduced at
:func:`census`, over unordered pairs from 3 to 500.

Created 13 December 2026 (Phase 255).
"""

from typing import Dict, List

__all__ = [
    "SMALLEST", "totient", "totient_sieve", "sub_cycles", "sub_cycles_closed",
    "defect", "defect_formula", "census", "check",
]

#: The smallest N the definition is stated for: a cycle of two edges is not a
#: polygon, and phi(1) and phi(2) are odd, so the closed form does not apply.
SMALLEST = 3

#: The item's census counts, read off its ``spatial_totient_kinetics_doc.py``
#: §3: exothermic, endothermic and iso-resonant reactions over A, B in 3..500.
ITEM_CENSUS = {"exothermic": 66649, "endothermic": 55054, "iso": 2548}


def totient(n: int) -> int:
    """Euler's totient by the product formula, in integers only."""
    if n < 1:
        raise ValueError("totient: n >= 1")
    result, rest, p = n, n, 2
    while p * p <= rest:
        if rest % p == 0:
            while rest % p == 0:
                rest //= p
            result -= result // p
        p += 1
    if rest > 1:
        result -= result // rest
    return result


def totient_sieve(limit: int) -> List[int]:
    """The totients up to ``limit`` by a sieve -- the control on :func:`totient`."""
    values = list(range(limit + 1))
    for p in range(2, limit + 1):
        if values[p] == p:
            for multiple in range(p, limit + 1, p):
                values[multiple] -= values[multiple] // p
    return values


def sub_cycles(n: int) -> int:
    """The definition: jumps that close a proper sub-polygon, counted by walking."""
    if n < SMALLEST:
        return 0
    count = 0
    for k in range(2, n // 2 + 1):
        visited, at = set(), 0
        while at not in visited:
            visited.add(at)
            at = (at + k) % n
        if len(visited) < n:
            count += 1
    return count


def sub_cycles_closed(n: int) -> int:
    """The item's closed form: ``floor(N/2) - phi(N)/2``."""
    if n < SMALLEST:
        return 0
    return n // 2 - totient(n) // 2


def defect(a: int, b: int) -> int:
    """The change in sub-cycles when ``a`` and ``b`` are joined."""
    return sub_cycles_closed(a + b) - sub_cycles_closed(a) - sub_cycles_closed(b)


def defect_formula(a: int, b: int) -> int:
    """The item's defect equation, which should equal :func:`defect`."""
    odd_pair = 1 if (a % 2 == 1 and b % 2 == 1) else 0
    return odd_pair + (totient(a) + totient(b) - totient(a + b)) // 2


def census(lo: int = SMALLEST, hi: int = 500) -> Dict[str, object]:
    """The item's reaction census over unordered pairs, each count exact."""
    counts = {"exothermic": 0, "endothermic": 0, "iso": 0}
    for a in range(lo, hi + 1):
        for b in range(a, hi + 1):
            change = defect(a, b)
            if change < 0:
                counts["exothermic"] += 1
            elif change > 0:
                counts["endothermic"] += 1
            else:
                counts["iso"] += 1
    total = sum(counts.values())
    return {"pairs": total, "lo": lo, "hi": hi, **counts,
            "matches_item": all(counts[k] == v for k, v in ITEM_CENSUS.items())}


def check() -> Dict[str, object]:
    """Every figure of §14 in one pass, marks first.

    U1 the closed form equals the walking definition; U2 the totient is read
    twice and agrees; U3 the defect equation equals the direct defect; U4 the
    census reproduces the item's three counts.  A refusal is read too: a
    polygon of fewer than three edges has no totient reading.
    """
    high = 999
    identity_misses = [n for n in range(SMALLEST, high + 1)
                       if sub_cycles(n) != sub_cycles_closed(n)]
    sieve = totient_sieve(high)
    totient_misses = [n for n in range(SMALLEST, high + 1)
                      if totient(n) != sieve[n]]
    pairs = [(a, b) for a in range(SMALLEST, 61) for b in range(a, 61)]
    defect_misses = [pair for pair in pairs
                     if defect(*pair) != defect_formula(*pair)]
    got = census()
    marks = {
        "U1": not identity_misses,
        "U2": not totient_misses,
        "U3": not defect_misses,
        "U4": got["matches_item"],
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "identity_values": high - SMALLEST + 1,
        "identity_misses": len(identity_misses),
        "totient_values": high - SMALLEST + 1,
        "totient_misses": len(totient_misses),
        "defect_pairs": len(pairs),
        "defect_misses": len(defect_misses),
        "census": got,
        "item_census": dict(ITEM_CENSUS),
        "refusals": {"below": [sub_cycles(2), sub_cycles_closed(2)],
                     "totient_of_zero": _refused(0)},
    }


def _refused(n: int) -> str:
    try:
        totient(n)
    except ValueError as exc:
        return str(exc)
    return "no refusal"
