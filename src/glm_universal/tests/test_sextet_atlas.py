"""The sextet atlas, re-derived on the Golay substrate this tree already holds.

The derivation moved into :mod:`glm_universal.reasoning.sextet_atlas` on
10 December 2026, when the atlas was promoted onto the answering path as
``tool sextet``; this file keeps the assertions, so the module and the study
cannot drift apart.  The figures were pre-registered in
``studies/DIMENSIONS_ARISTOTLE_STUDY.md`` §3 (mark I3) before either file
existed (D13), and the bar of the promotion is
``studies/SEXTET_ATLAS_STUDY.md`` §2.

*Created 8 December 2026 (intake ``dimensions_aristotle``, mark I3).*
*Last altered 17 December 2026 (Phase 325: I5 -- the label budget derived
from the atlas and compared, afterwards, with the measured tie count).*

*Last altered 10 December 2026 (the dimensions round: the computation moved to
`reasoning/sextet_atlas`; the assertions are unchanged).*
"""

from __future__ import annotations

import random
import unittest
from collections import Counter
from itertools import combinations

from glm_universal.reasoning import sextet_atlas as SA

#  The module's own names, under the names these assertions were written with.
N = SA.N
FULL = SA.FULL
LOW23 = SA.LOW23
TETRADS = SA.TETRADS
SEXTETS = SA.SEXTETS
OCTADS = SA.OCTADS
CLASSES_PER_OCTAD = SA.CLASSES_PER_OCTAD
PROFILE = SA.PROFILE
C23_ORBITS = SA.C23_ORBITS
SHUFFLES = 1_000

_mask = SA.mask_of
_points = SA.points_of
_weight = SA._weight
_union = SA._union
_tree_atlas = SA.atlas
_cyclic_atlas = SA._cyclic_atlas
_cyclic_code = SA.cyclic_code
_rho = SA.rho
_generator_polynomial = SA._generator_polynomial
_polymul = SA._polymul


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


# ===========================================================================
# 9.  THE TOOL: THE ATLAS ON THE ANSWERING PATH
# ===========================================================================

class TestI5TheLabelBudget(unittest.TestCase):
    """I5: the atlas derives the label budget before the measured six is read."""

    def test_the_budget_is_the_tetrads_divided_by_the_partition_classes(self):
        got = SA.label_budget()
        self.assertEqual(got["tetrads"], TETRADS)
        self.assertEqual(got["classes"], SEXTETS)
        self.assertEqual(got["class_sizes"], [6])
        self.assertEqual(got["labels"], TETRADS // SEXTETS)
        self.assertEqual(got["labels"], got["class_sizes"][0])

    def test_eio_holds_across_every_derived_branch(self):
        got = SA.label_budget()
        self.assertTrue(got["branches_equal_on_every_tetrad"])
        self.assertEqual(got["eio_held"], TETRADS)
        self.assertEqual(got["eio_total"], TETRADS)

    def test_the_derived_budget_agrees_with_the_trees_measured_tie_count(self):
        from glm_universal.substrate.superposition import TIE_COUNT
        self.assertEqual(SA.label_budget()["labels"], TIE_COUNT)


class TestTheTool(unittest.TestCase):
    """`tool sextet`, the atlas reached from the machine's own surface."""

    def test_the_census_answers(self):
        from glm_universal.runtime import toolbox
        answer = toolbox.run_tool("tool sextet")
        self.assertTrue(answer.ok)
        self.assertIn("1771 classes of 6 tetrads", answer.text)
        self.assertIn("10626 of 10626", answer.text)
        self.assertIn("77 orbits of 23", answer.text)
        self.assertTrue(answer.figures["holds"])

    def test_one_tetrad_answers_with_its_class(self):
        from glm_universal.runtime import toolbox
        answer = toolbox.run_tool("tool sextet 1,2,3,4")
        self.assertTrue(answer.ok)
        self.assertEqual(len(answer.figures["tetrads"]), 6)
        self.assertEqual(len(answer.figures["octads"]), 5)
        self.assertEqual(tuple(answer.figures["profile"]), PROFILE)
        self.assertIn([1, 2, 3, 4], answer.figures["tetrads"])

    def test_the_orbits_answer(self):
        from glm_universal.runtime import toolbox
        answer = toolbox.run_tool("tool sextet orbits")
        self.assertTrue(answer.ok)
        self.assertEqual(answer.figures["orbits"], C23_ORBITS)
        self.assertEqual(answer.figures["lengths"], [23])

    def test_a_wrong_sized_subset_is_refused(self):
        from glm_universal.runtime import toolbox
        for bad in ("tool sextet 1,2,3", "tool sextet 1,2,3,4,5",
                    "tool sextet 0,0,1,2", "tool sextet 22,23,24,25"):
            answer = toolbox.run_tool(bad)
            self.assertFalse(answer.ok, bad)
            self.assertIn("refused", answer.text)

    def test_the_english_routes_reach_it(self):
        from glm_universal.runtime import toolbox
        self.assertEqual(toolbox.phrase_tool("the sextet of 1,2,3,4"),
                         "tool sextet 1,2,3,4")
        self.assertEqual(toolbox.phrase_tool("what is the sextet atlas"),
                         "tool sextet")
        self.assertEqual(toolbox.phrase_tool("the sextet orbits"),
                         "tool sextet orbits")

    def test_the_report_holds_every_mark(self):
        report = SA.atlas_report()
        self.assertTrue(report["holds"])
        self.assertTrue(all(report["marks"].values()))
        self.assertEqual(report["sextets"], SEXTETS)
        self.assertEqual(report["eio_held"], TETRADS)
