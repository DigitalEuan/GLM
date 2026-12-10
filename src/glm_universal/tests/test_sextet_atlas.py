"""The sextet atlas, re-derived on the Golay substrate this tree already holds.

What is measured, and on which substrate
----------------------------------------
``studies/DIMENSIONS_ARISTOTLE_STUDY.md`` fixed its marks (*§3*, I3) before
this file existed, so the figures below are pre-registered (D13).  Mark I3 is
the atlas, and it names five figures:

* **1,771** partition classes of the 24 coordinates into six tetrads;
* the octad profile **15 / 384 / 360** per class -- ``(4,4)``,
  ``(3,1,1,1,1,1)`` and ``(2,2,2,2)``, the 759 octads classified by how they
  meet the six tetrads of one sextet;
* **C23** acting on the classes as **77 orbits x 23**, with no fixed sextet;
* Lemma **EIO** -- a parity along a union of tetrads carries zero information
  -- on **10,626 of 10,626** four-subsets.

The first figures and EIO are computed from the tree's own octads
(:data:`glm_universal.substrate.mog.OCTAD_MASKS`) and nothing else: a tetrad is
a C(24,4) four-subset, the octad system carries each one in exactly five
octads, and the five complements of those octads are the other five tetrads of
its class.  No figure of the supplied item is read: the item's numbers are the
*claim*, and the assertions here are the re-derivation of it.

**Why C23 is exhibited on a second labelling.**  A 23-cycle acts on the atlas
only if it is an automorphism of the code, and the tree's coordinates are not
labelled cyclically -- the rotation the item uses does not preserve
``mog.OCTAD_MASKS`` (a 23-cycle fixing a coordinate is in M24 only if it does).
So the action is shown on the standard cyclic model of the *same* code, built
here from the generator polynomial of the [23,12,7] quadratic-residue code
extended by a parity coordinate.  That model is checked to be the same code
with the same atlas in the same census -- 4,096 words, 759 octads, 1,771
classes, profile 15 / 384 / 360, EIO on 10,626 of 10,626 -- so these are two
labellings of one atlas and the orbit count transfers.  It cannot be freed by
relabelling in any case: a permutation of order 23 has orbits of size 1 and 23
on 24 coordinates, so it cannot preserve a tetrad (4 points), so no sextet is
fixed, and 1,771 = 77 x 23.

The controls are *§4*'s: a **shuffled partition** (1,000 seeded draws, none a
sextet, so a random partition reproduces neither the count nor the profile),
and a **wrong parity** (a union of *triads* does split tetrads, and separates
the six branches on every one of the 10,626).

*Created 8 December 2026 (intake ``dimensions_aristotle``, mark I3).*
"""

from __future__ import annotations

import random
import unittest
from collections import Counter
from functools import lru_cache
from itertools import combinations
from typing import Dict, FrozenSet, List, Tuple

from glm_universal.substrate.mog import GOLAY_MASKS, OCTAD_MASKS

N = 24
FULL = (1 << N) - 1
LOW23 = (1 << 23) - 1

#: The figures the study declared before this file existed (D13).
TETRADS = 10_626           # C(24, 4), the weight-4 error patterns
SEXTETS = 1_771            # TETRADS / 6, the partition classes
OCTADS = 759               # the weight-8 codewords
CLASSES_PER_OCTAD = 35     # sextets in which an octad is a union of two tetrads
PROFILE = (15, 384, 360)   # (4,4) / (3,1,1,1,1,1) / (2,2,2,2) per class
C23_ORBITS = 77            # SEXTETS / 23
SHUFFLES = 1_000


# ===========================================================================
# 1.  MASKS
# ===========================================================================

def _mask(points) -> int:
    m = 0
    for i in points:
        m |= 1 << i
    return m


def _points(mask: int) -> List[int]:
    return [i for i in range(N) if (mask >> i) & 1]


def _weight(mask: int) -> int:
    return mask.bit_count()


def _union(parts) -> int:
    m = 0
    for p in parts:
        m |= p
    return m


# ===========================================================================
# 2.  THE ATLAS OF ONE LABELLING OF THE CODE
# ===========================================================================

@lru_cache(maxsize=1)
def _tree_code() -> Tuple[int, ...]:
    """The tree's 4,096 codewords, sorted, as the substrate states them."""
    return tuple(sorted(GOLAY_MASKS))


@lru_cache(maxsize=None)
def _atlas(code: Tuple[int, ...]) -> Dict[str, object]:
    """Everything the atlas says about one labelling of the Golay code.

    Built from the code alone: the octads are its weight-8 words, a tetrad is
    a four-subset carried by exactly five of them, and the class of a tetrad is
    that tetrad plus the five complements.  Nothing is assumed about sextets;
    they are discovered, and the census below is what discovery produced.

    Returns the tetrad table, the classes, the per-class octad profile, the
    profile totals, the octad-to-class incidence, and Lemma EIO's count -- over
    every class, every union of its tetrads and every one of its six branches.
    """
    octads = tuple(w for w in code if _weight(w) == 8)
    in_code = frozenset(code)

    octads_of_tetrad: Dict[int, List[int]] = {}
    for octad in octads:
        for support in combinations(_points(octad), 4):
            octads_of_tetrad.setdefault(_mask(support), []).append(octad)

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
def _tree_atlas() -> Dict[str, object]:
    return _atlas(_tree_code())


# ===========================================================================
# 3.  THE CYCLIC MODEL OF THE SAME CODE
# ===========================================================================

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
    """A degree-11 divisor of ``x^23 + 1``: the QR code's generator.

    ``x^23 + 1 = (x + 1) * Phi_23`` over F_2, and ``Phi_23`` splits into two
    irreducible factors of degree 11 (the order of 2 mod 23 is 11), so exactly
    two such divisors exist.  Both give the perfect [23,12,7] code; the smaller
    is taken so the choice is deterministic rather than copied.
    """
    modulus = (1 << 23) | 1
    divisors = [g for g in range(1 << 11, 1 << 12)
                if _polymod(modulus, g) == 0]
    assert len(divisors) == 2, f"x^23+1 has {len(divisors)} degree-11 divisors"
    return divisors[0]


@lru_cache(maxsize=1)
def _cyclic_code() -> Tuple[int, ...]:
    """The same code in the cyclic labelling: bits 0..22 = Z23, bit 23 = parity."""
    g = _generator_polynomial()
    words = sorted({_polymul(message, g) for message in range(1 << 12)})
    assert len(words) == 1 << 12 and max(words) < (1 << 23)
    return tuple(sorted(word | ((_weight(word) & 1) << 23) for word in words))


def _rho(mask: int) -> int:
    """One step of C23: ``x -> x * x`` on Z23, the parity coordinate fixed."""
    low = mask & LOW23
    return (((low << 1) & LOW23) | (low >> 22)) | ((mask >> 23) & 1) << 23


@lru_cache(maxsize=1)
def _cyclic_atlas() -> Dict[str, object]:
    return _atlas(_cyclic_code())


# ===========================================================================
# 4.  THE CENSUS: 1,771 CLASSES
# ===========================================================================

class TestTheCensus(unittest.TestCase):
    """I3's first figure: 10,626 four-subsets, five octads each, 1,771 classes."""

    def test_every_four_subset_lies_in_exactly_five_octads(self):
        atlas = _tree_atlas()
        table = atlas["octads_of_tetrad"]
        self.assertEqual(len(table), TETRADS)
        self.assertEqual({len(v) for v in table.values()}, {5})
        self.assertEqual(len(atlas["octads"]), OCTADS)

    def test_the_four_subsets_factor_into_one_thousand_seven_hundred_and_seventy_one_classes(self):
        atlas = _tree_atlas()
        classes = atlas["classes"]
        self.assertEqual(len(classes), SEXTETS)
        self.assertEqual({len(c) for c in classes}, {6})
        self.assertEqual(len(classes) * 6, TETRADS)
        # The classes partition the tetrads: each four-subset in exactly one.
        self.assertEqual(len({tetrad for c in classes for tetrad in c}), TETRADS)

    def test_every_class_is_a_partition_whose_pairs_are_octads(self):
        octads = set(_tree_atlas()["octads"])
        for sextet in _tree_atlas()["classes"]:
            parts = sorted(sextet)
            self.assertEqual(_union(parts), FULL)
            for a, b in combinations(parts, 2):
                self.assertEqual(a & b, 0)
                self.assertIn(a | b, octads)


# ===========================================================================
# 5.  THE OCTAD PROFILE: 15 / 384 / 360
# ===========================================================================

class TestTheOctadProfile(unittest.TestCase):
    """I3's second figure: the 759 octads classified against one class."""

    def test_the_profile_is_fifteen_three_eighty_four_three_sixty_for_every_class(self):
        per_class = _tree_atlas()["per_class"]
        self.assertEqual(len(per_class), SEXTETS)
        self.assertEqual(set(per_class.values()), {PROFILE})

    def test_no_other_profile_occurs_and_the_three_sums_to_the_octads(self):
        totals = _tree_atlas()["totals"]
        self.assertEqual(sorted(totals), [(2, 2, 2, 2, 0, 0),
                                          (3, 1, 1, 1, 1, 1),
                                          (4, 4, 0, 0, 0, 0)])
        (four_four, three_one, two_two) = totals[(4, 4, 0, 0, 0, 0)], \
            totals[(3, 1, 1, 1, 1, 1)], totals[(2, 2, 2, 2, 0, 0)]
        self.assertEqual((four_four, three_one, two_two),
                         tuple(n * SEXTETS for n in PROFILE))
        self.assertEqual(four_four + three_one + two_two, OCTADS * SEXTETS)

    def test_every_octad_is_a_pair_union_in_thirty_five_classes(self):
        atlas = _tree_atlas()
        pair_unions = atlas["pair_unions"]
        self.assertEqual(len(pair_unions), OCTADS)
        self.assertEqual(set(pair_unions.values()), {CLASSES_PER_OCTAD})
        self.assertEqual(SEXTETS * 15, OCTADS * CLASSES_PER_OCTAD)


# ===========================================================================
# 6.  LEMMA EIO: 10,626 OF 10,626
# ===========================================================================

class TestLemmaEIO(unittest.TestCase):
    """I3's third figure: a parity along a union of tetrads says nothing."""

    def test_a_parity_along_a_union_of_tetrads_answers_zero_on_every_branch(self):
        atlas = _tree_atlas()
        self.assertEqual(atlas["eio_total"], TETRADS)
        self.assertEqual(atlas["eio_held"], TETRADS)

    def test_the_queries_are_not_only_codeword_masks(self):
        """EIO is stronger than "a codeword's parity is a coset invariant".

        Every union of an even number of tetrads is an octad, and every union
        of an odd number is *not* a codeword at all -- yet both answer the same
        on all six branches, so the zero is the even-intersection obstruction
        and not the self-duality of the code.
        """
        atlas = _tree_atlas()
        self.assertEqual(atlas["even_in_code"], atlas["even_queries"])
        self.assertEqual(atlas["odd_in_code"], 0)
        self.assertEqual(atlas["odd_queries"],
                         SEXTETS * (6 + 20 + 6))   # C(6,k) for k odd


# ===========================================================================
# 7.  THE CONTROLS
# ===========================================================================

class TestTheControls(unittest.TestCase):
    """§4: a shuffled partition, and a wrong parity."""

    def test_a_shuffled_partition_is_never_a_sextet(self):
        octads = set(_tree_atlas()["octads"])
        rng = random.Random(20261207)
        histogram: Counter = Counter()
        for _ in range(SHUFFLES):
            order = list(range(N))
            rng.shuffle(order)
            parts = [_mask(order[4 * i:4 * i + 4]) for i in range(6)]
            histogram[sum(1 for a, b in combinations(parts, 2)
                          if (a | b) in octads)] += 1
        self.assertEqual(sum(histogram.values()), SHUFFLES)
        # A sextet is exactly a partition whose 15 pair unions are all octads.
        self.assertEqual(histogram.get(15, 0), 0)
        # And the (4,4) count of 15 is out of reach for every draw.
        self.assertLess(max(histogram), PROFILE[0])

    def test_a_parity_along_triads_separates_the_six_branches(self):
        separated = 0
        for sextet in _tree_atlas()["classes"]:
            parts = sorted(sextet)
            triads = [part ^ (part & -part) for part in parts]
            queries = []
            for k in range(1, 7):
                for combo in combinations(triads, k):
                    queries.append(_union(combo))
            for _ in parts:
                if any(len({_weight(q & part) & 1 for part in parts}) > 1
                       for q in queries):
                    separated += 1
        self.assertEqual(separated, TETRADS)


# ===========================================================================
# 8.  C23: 77 ORBITS OF 23
# ===========================================================================

class TestC23(unittest.TestCase):
    """I3's fourth figure, on the cyclic model of the same code."""

    def test_the_cyclic_model_is_the_same_code(self):
        code = _cyclic_code()
        self.assertEqual(len(code), 4096)
        distribution: Counter = Counter(_weight(word) for word in code)
        self.assertEqual(dict(sorted(distribution.items())),
                         {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1})
        # Doubly even and self-orthogonal: a linear code is self-orthogonal
        # when its generators are, so the 12 rows of [I | g] suffice.
        g = _generator_polynomial()
        rows = tuple(_polymul(1 << k, g) for k in range(12))
        rows = tuple(row | ((_weight(row) & 1) << 23) for row in rows)
        for a in rows:
            self.assertEqual(_weight(a) % 4, 0)
            for b in rows:
                self.assertEqual(_weight(a & b) % 2, 0)

    def test_the_cyclic_atlas_has_the_tree_atlas_census(self):
        tree, cyclic = _tree_atlas(), _cyclic_atlas()
        self.assertEqual(len(cyclic["classes"]), SEXTETS)
        self.assertEqual(set(cyclic["per_class"].values()), {PROFILE})
        # The masks differ between the labellings; the census does not.
        self.assertEqual(cyclic["totals"], tree["totals"])
        self.assertEqual(sorted(cyclic["pair_unions"].values()),
                         sorted(tree["pair_unions"].values()))
        self.assertEqual(cyclic["eio_held"], TETRADS)
        self.assertEqual(cyclic["eio_total"], TETRADS)

    def test_rho_is_a_code_automorphism_of_order_twenty_three(self):
        code = frozenset(_cyclic_code())
        self.assertEqual(frozenset(_rho(word) for word in code), code)
        # Exactly 23: the 24 coordinates break into one fixed point and one
        # 23-cycle, so the generator's order is the length of that cycle.
        self.assertEqual([p for p in range(N) if _rho(1 << p) == 1 << p], [23])
        orbit, point = [], 1
        for _ in range(23):
            orbit.append(point)
            point = _rho(point)
        self.assertEqual(len(set(orbit)), 23)
        self.assertEqual(point, 1)
        self.assertEqual(_rho(1), 2)

    def test_c23_acts_on_the_atlas_as_seventy_seven_orbits_of_twenty_three(self):
        classes = set(_cyclic_atlas()["classes"])
        images = {frozenset(_rho(tetrad) for tetrad in sextet)
                  for sextet in classes}
        self.assertTrue(images <= classes, "rho leaves the atlas")
        self.assertEqual(len(images), SEXTETS)

        seen = set()
        lengths: Counter = Counter()
        for sextet in classes:
            if sextet in seen:
                continue
            length, current = 0, sextet
            while current not in seen:
                seen.add(current)
                current = frozenset(_rho(t) for t in current)
                length += 1
            lengths[length] += 1
        self.assertEqual(dict(lengths), {23: C23_ORBITS})
        self.assertEqual(C23_ORBITS * 23, SEXTETS)
        # No fixed class: a 23-cycle cannot preserve a tetrad of four points.
        self.assertEqual(min(lengths), 23)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
