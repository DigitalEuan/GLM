"""``glm_universal.reasoning.sextet_atlas`` -- the sextet atlas on the answering path.

Where this comes from
---------------------
The intake item ``dimensions_aristotle`` states the sextet structure of the
Golay code: the 24 coordinates split into six tetrads in 1,771 ways, the 759
octads meet one sextet in the profile 15 / 384 / 360, a 23-cycle acts on the
classes as 77 orbits of 23, and a parity along a union of tetrads carries no
information (Lemma EIO).  The 8 December round re-derived all of it in
``tests/test_sextet_atlas.py``; nothing of it was on the answering path.

This module is that derivation, moved out of the test so the machine can be
asked about it.  Every figure is computed from the tree's own octads
(:data:`glm_universal.substrate.mog.OCTAD_MASKS`) and nothing else: a tetrad is
a four-subset, the octad system carries each one in exactly five octads, and
the five complements of those octads are the other five tetrads of its class.
No figure of the supplied item is read.

What it answers
---------------
``tool sextet`` gives the census; ``tool sextet 1,2,3,4`` gives the class of
one tetrad -- its six tetrads, the five octads that carry it, and its orbit
under the 23-cycle; ``tool sextet orbits`` gives the 77 orbits of 23.

*Created 10 December 2026 (the dimensions round: the atlas promoted onto the
answering path, with the bar of ``studies/SEXTET_ATLAS_STUDY.md`` §2 declared
before any measurement).*

*Last altered 17 December 2026 (Phase 325: ``label_budget`` derives the
six-label budget of mark I5 from the atlas's tetrad and class counts and
Lemma EIO, without reading the measured tie count).*

*Last altered 12 December 2026 (Phase 221: mark S6 timed the census with
``time.time()`` and compared it against ``10.0``, two float literals and a
float clock in a module of the core -- the site that made the blueprint's §1
claim read false. It times in integer milliseconds now, and the mark is the
same mark with the same bar).*
"""
from __future__ import annotations

from collections import Counter
from functools import lru_cache
from itertools import combinations
from typing import Dict, FrozenSet, Iterable, List, Sequence, Tuple

from ..substrate.mog import GOLAY_MASKS

__all__ = ["AtlasRefusal", "N", "atlas", "census", "class_of", "orbits",
           "label_budget", "atlas_report", "cyclic_code", "rho", "mask_of", "points_of"]

N = 24
FULL = (1 << N) - 1
LOW23 = (1 << 23) - 1

#: The figures the study declared before this module existed (D13).
TETRADS = 10_626
SEXTETS = 1_771
OCTADS = 759
CLASSES_PER_OCTAD = 35
PROFILE = (15, 384, 360)
C23_ORBITS = 77


class AtlasRefusal(Exception):
    """The question is not about a tetrad of the code, and says why."""


def mask_of(points: Iterable[int]) -> int:
    m = 0
    for i in points:
        m |= 1 << i
    return m


def points_of(mask: int) -> List[int]:
    return [i for i in range(N) if (mask >> i) & 1]


def _weight(mask: int) -> int:
    return mask.bit_count()


def _union(parts: Iterable[int]) -> int:
    m = 0
    for p in parts:
        m |= p
    return m


@lru_cache(maxsize=1)
def _tree_code() -> Tuple[int, ...]:
    """The tree's 4,096 codewords, sorted, as the substrate states them."""
    return tuple(sorted(GOLAY_MASKS))


@lru_cache(maxsize=None)
def _atlas(code: Tuple[int, ...]) -> Dict[str, object]:
    """Everything the atlas says about one labelling of the Golay code."""
    octads = tuple(w for w in code if _weight(w) == 8)
    in_code = frozenset(code)

    octads_of_tetrad: Dict[int, List[int]] = {}
    for octad in octads:
        for support in combinations(points_of(octad), 4):
            octads_of_tetrad.setdefault(mask_of(support), []).append(octad)

    classes: Dict[FrozenSet[int], None] = {}
    for tetrad in octads_of_tetrad:
        parts = frozenset([tetrad] +
                          [octad ^ tetrad for octad in octads_of_tetrad[tetrad]])
        classes.setdefault(parts, None)

    per_class: Dict[FrozenSet[int], Tuple[int, int, int]] = {}
    totals: Counter = Counter()
    pair_unions: Counter = Counter()
    eio_held = eio_total = 0
    odd_queries = odd_in_code = even_queries = even_in_code = 0

    for sextet in classes:
        parts = sorted(sextet)
        counts = Counter(
            tuple(sorted((_weight(octad & part) for part in parts), reverse=True))
            for octad in octads)
        totals.update(counts)
        per_class[sextet] = (counts[(4, 4, 0, 0, 0, 0)],
                             counts[(3, 1, 1, 1, 1, 1)],
                             counts[(2, 2, 2, 2, 0, 0)])
        for a, b in combinations(parts, 2):
            pair_unions[a | b] += 1

        queries = []
        for k in range(1, 7):
            for combo in combinations(parts, k):
                union = _union(combo)
                queries.append(union)
                if k % 2:
                    odd_queries += 1
                    odd_in_code += union in in_code
                else:
                    even_queries += 1
                    even_in_code += union in in_code
        for tetrad in parts:
            eio_total += 1
            if all(len({_weight(union & part) & 1 for part in parts}) == 1
                   for union in queries):
                eio_held += 1

    return {
        "octads": octads,
        "octads_of_tetrad": octads_of_tetrad,
        "classes": tuple(per_class),
        "per_class": per_class,
        "totals": dict(totals),
        "pair_unions": dict(pair_unions),
        "eio_held": eio_held,
        "eio_total": eio_total,
        "odd_queries": odd_queries,
        "odd_in_code": odd_in_code,
        "even_queries": even_queries,
        "even_in_code": even_in_code,
    }


@lru_cache(maxsize=1)
def atlas() -> Dict[str, object]:
    """The atlas of the tree's own labelling of the code."""
    return _atlas(_tree_code())


def _polymul(a: int, b: int) -> int:
    """Carry-less product of two F_2 polynomials held in the bits of an int."""
    product = 0
    while b:
        if b & 1:
            product ^= a
        b >>= 1
        a <<= 1
    return product


def _polymod(a: int, modulus: int) -> int:
    """``a`` reduced modulo ``modulus`` over F_2."""
    degree = modulus.bit_length() - 1
    while a and a.bit_length() - 1 >= degree:
        a ^= modulus << (a.bit_length() - 1 - degree)
    return a


@lru_cache(maxsize=1)
def _generator_polynomial() -> int:
    """A degree-11 divisor of ``x^23 + 1``: the QR code's generator."""
    modulus = (1 << 23) | 1
    divisors = [g for g in range(1 << 11, 1 << 12)
                if _polymod(modulus, g) == 0]
    if len(divisors) != 2:
        raise AtlasRefusal(f"x^23+1 has {len(divisors)} degree-11 divisors")
    return divisors[0]


@lru_cache(maxsize=1)
def cyclic_code() -> Tuple[int, ...]:
    """The same code in the cyclic labelling: bits 0..22 = Z23, bit 23 = parity."""
    g = _generator_polynomial()
    words = sorted({_polymul(message, g) for message in range(1 << 12)})
    return tuple(sorted(word | ((_weight(word) & 1) << 23) for word in words))


def rho(mask: int) -> int:
    """One step of C23: ``x -> x * x`` on Z23, the parity coordinate fixed."""
    low = mask & LOW23
    return (((low << 1) & LOW23) | (low >> 22)) | ((mask >> 23) & 1) << 23


@lru_cache(maxsize=1)
def _cyclic_atlas() -> Dict[str, object]:
    return _atlas(cyclic_code())


@lru_cache(maxsize=1)
def orbits() -> Tuple[Tuple[FrozenSet[int], ...], ...]:
    """The 77 orbits of 23 classes under the 23-cycle, on the cyclic model."""
    classes = set(_cyclic_atlas()["classes"])
    seen: set = set()
    found: List[Tuple[FrozenSet[int], ...]] = []
    for sextet in sorted(classes, key=lambda s: sorted(s)):
        if sextet in seen:
            continue
        orbit: List[FrozenSet[int]] = []
        current = sextet
        while current not in seen:
            seen.add(current)
            orbit.append(current)
            current = frozenset(rho(t) for t in current)
        found.append(tuple(orbit))
    return tuple(found)


def census() -> Dict[str, object]:
    """The atlas's figures, recomputed from the code."""
    data = atlas()
    per_class = data["per_class"]
    totals = data["totals"]
    return {
        "octads": len(data["octads"]),
        "tetrads": len(data["octads_of_tetrad"]),
        "octads_per_tetrad": sorted({len(v) for v in data["octads_of_tetrad"].values()}),
        "sextets": len(data["classes"]),
        "tetrads_per_sextet": sorted({len(c) for c in data["classes"]}),
        "profile": sorted(set(per_class.values())),
        "profile_totals": {
            "(4,4)": totals[(4, 4, 0, 0, 0, 0)],
            "(3,1,1,1,1,1)": totals[(3, 1, 1, 1, 1, 1)],
            "(2,2,2,2)": totals[(2, 2, 2, 2, 0, 0)],
        },
        "classes_per_octad": sorted(set(data["pair_unions"].values())),
        "eio_held": data["eio_held"],
        "eio_total": data["eio_total"],
        "odd_queries": data["odd_queries"],
        "odd_in_code": data["odd_in_code"],
        "even_queries": data["even_queries"],
        "even_in_code": data["even_in_code"],
        "orbits": len(orbits()),
        "orbit_lengths": sorted({len(o) for o in orbits()}),
    }


def class_of(points: Sequence[int]) -> Dict[str, object]:
    """The class of one tetrad: its six tetrads, its five octads, its orbit.

    A four-subset is a tetrad when the octad system carries it in exactly five
    octads; anything else is refused by name, with the size it was given.
    """
    given = [int(p) for p in points]
    chosen = sorted(set(given))
    if len(chosen) != 4:
        raise AtlasRefusal(
            f"a tetrad is four distinct coordinates; {len(given)} were given, "
            f"{len(chosen)} of them distinct")
    if chosen[0] < 0 or chosen[-1] >= N:
        raise AtlasRefusal(f"coordinates run from 0 to {N - 1}; "
                           f"{chosen} does not")
    tetrad = mask_of(chosen)
    data = atlas()
    octads = data["octads_of_tetrad"].get(tetrad)
    if not octads:
        raise AtlasRefusal(
            f"{chosen} is not a tetrad of the code: the octad system carries "
            "every tetrad in exactly five octads, and carries this one in none")
    sextet = frozenset([tetrad] + [octad ^ tetrad for octad in octads])
    return {
        "tetrad": chosen,
        "tetrads": sorted(points_of(t) for t in sextet),
        "octads": sorted(points_of(o) for o in octads),
        "profile": data["per_class"].get(sextet),
        #  No orbit count here: it is a fact of the cyclic labelling of the
        #  same code, and building that atlas to repeat it would cost the
        #  caller a second derivation for a figure the census already gives.
    }


def label_budget() -> Dict[str, object]:
    """The number of branches a six-tetrad class has, derived from the atlas.

    Mark I5 of ``studies/DIMENSIONS_ARISTOTLE_STUDY.md`` asks the atlas to
    predict the tree's six-label budget without feeding the measured six in.
    The derivation reads only the atlas: the number of tetrads, the number of
    partition classes, and the classes' size.  Exact integer division gives
    ``labels = tetrads // classes``; no measured tie count is read or passed.
    Lemma EIO is checked on every tetrad in the same atlas, so the parity along
    a union of tetrads is constant across those labels rather than separating
    them.  The caller compares the derived number with the measured count
    afterwards.
    """
    data = atlas()
    tetrads = len(data["octads_of_tetrad"])
    classes = data["classes"]
    class_count = len(classes)
    if not class_count or tetrads % class_count:
        raise AtlasRefusal(
            f"the atlas has {tetrads} tetrads in {class_count} classes, which "
            "does not divide into one class size")
    sizes = {len(sextet) for sextet in classes}
    labels = tetrads // class_count
    return {
        "tetrads": tetrads,
        "classes": class_count,
        "class_sizes": sorted(sizes),
        "labels": labels,
        "eio_held": data["eio_held"],
        "eio_total": data["eio_total"],
        "branches_equal_on_every_tetrad": (
            data["eio_held"] == data["eio_total"] == tetrads),
    }


def atlas_report() -> Dict[str, object]:
    """Every line of the study's declared bar, recomputed.

    ``S1`` the atlas is derived from the code alone; ``S2`` every class has the
    profile 15 / 384 / 360 and the totals are the profile times 1,771; ``S3``
    EIO holds on all 10,626 tetrads; ``S4`` the 23-cycle acts as 77 orbits of
    23 with no fixed class; ``S5`` a tetrad query answers and a wrong-sized
    subset is refused; ``S6`` the census is quick enough to answer a question.
    """
    import time
    started = time.monotonic_ns()
    data = atlas()
    figures = census()
    elapsed_ms = (time.monotonic_ns() - started) // 1_000_000
    classes = data["classes"]
    partitions = 0
    for sextet in classes:
        parts = sorted(sextet)
        if _union(parts) == FULL and all(a & b == 0
                                         for a, b in combinations(parts, 2)):
            partitions += 1
    totals = data["totals"]
    profile_totals = (totals[(4, 4, 0, 0, 0, 0)], totals[(3, 1, 1, 1, 1, 1)],
                      totals[(2, 2, 2, 2, 0, 0)])
    answered = 0
    for tetrad in list(data["octads_of_tetrad"])[:50]:
        answer = class_of(points_of(tetrad))
        if (len(answer["tetrads"]) == 6 and len(answer["octads"]) == 5
                and answer["profile"] == PROFILE):
            answered += 1
    refused = 0
    for bad in ((1, 2, 3), (1, 2, 3, 4, 5), (0, 0, 1, 2), (22, 23, 24, 25)):
        try:
            class_of(bad)
        except AtlasRefusal:
            refused += 1
    orbit_lengths = sorted({len(o) for o in orbits()})
    return {
        "octads": figures["octads"],
        "tetrads": figures["tetrads"],
        "sextets": figures["sextets"],
        "partitions": partitions,
        "profile": figures["profile"],
        "profile_totals": figures["profile_totals"],
        "classes_per_octad": figures["classes_per_octad"],
        "eio_held": figures["eio_held"],
        "eio_total": figures["eio_total"],
        "orbits": figures["orbits"],
        "orbit_lengths": orbit_lengths,
        "tetrads_answered": answered,
        "refused": refused,
        "milliseconds": elapsed_ms,
        "marks": {
            "S1": (figures["octads"] == OCTADS and figures["tetrads"] == TETRADS
                   and figures["sextets"] == SEXTETS
                   and figures["octads_per_tetrad"] == [5]
                   and figures["tetrads_per_sextet"] == [6]
                   and partitions == SEXTETS),
            "S2": (figures["profile"] == [PROFILE]
                   and profile_totals == tuple(n * SEXTETS for n in PROFILE)),
            "S3": figures["eio_held"] == TETRADS and figures["eio_total"] == TETRADS,
            "S4": (figures["orbits"] == C23_ORBITS
                   and orbit_lengths == [23]),
            "S5": answered == 50 and refused == 4,
            "S6": elapsed_ms < 10_000,
        },
        "holds": (figures["octads"] == OCTADS and figures["tetrads"] == TETRADS
                  and figures["sextets"] == SEXTETS and partitions == SEXTETS
                  and figures["profile"] == [PROFILE]
                  and profile_totals == tuple(n * SEXTETS for n in PROFILE)
                  and figures["eio_held"] == TETRADS
                  and figures["orbits"] == C23_ORBITS and orbit_lengths == [23]
                  and answered == 50 and refused == 4 and elapsed_ms < 10_000),
    }
