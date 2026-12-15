"""Tests for the spatially oriented read (Phase 215, ``studies/RGB_STUDY.md``
§14): :mod:`glm_universal.reasoning.spatial_read`.

Fast and synthetic: the address book is hand-made, so no corpus is loaded and
nothing is cached.

*Created 12 December 2026 (the spatially oriented read round).*

*Last altered 12 December 2026 (Phase 216: the word's own point at a cutoff of
zero, and a reading that takes a given walk).*

"""
from __future__ import annotations

import unittest

from glm_universal.knowledge import word_address as wa
from glm_universal.reasoning import spatial_read as sr

NAMES = tuple(f"c{i:02d}" for i in range(24))
MIDDLE = wa.CENTRE


def _book(points):
    """A hand-made address book: ``word -> 24 coordinates``."""
    addresses = dict(points)
    index = {}
    for word, address in addresses.items():
        index.setdefault(address, []).append(word)
    for words in index.values():
        words.sort()
    return addresses, index


def _at(values):
    """A 24-coordinate point from the first coordinates given, 0 after."""
    return tuple(values) + (0,) * (24 - len(values))


def _read(points, word, k=2):
    addresses, index = _book(points)
    _distinct, bucket = wa.bucketed(index, cell=4)
    return sr.read(word, addresses, index, bucket, NAMES, MIDDLE, k)


class TestTheTie(unittest.TestCase):

    def test_nothing_else_at_the_last_distance(self):
        got = _read({"a": _at([0]), "b": _at([10]), "c": _at([20])}, "a")
        self.assertEqual(got["tie"]["tie"], "no_tie")
        self.assertEqual(got["tie"]["points"], 1)

    def test_two_words_on_one_point_are_a_name_tie(self):
        got = _read({"a": _at([0]), "b": _at([10]), "c": _at([10])}, "a")
        self.assertEqual(got["tie"]["tie"], "shared_point")
        self.assertEqual(got["tie"]["points"], 1)
        self.assertEqual(got["tie"]["listed"], 2)

    def test_two_tied_points_inside_the_ball_are_a_shell(self):
        got = _read({"a": _at([0]), "b": _at([10, 0]), "c": _at([8, 6])}, "a")
        self.assertEqual(got["tie"]["tie"], "shell")
        self.assertEqual(got["tie"]["points"], 2)
        self.assertEqual(got["tie"]["widest2"], 40)

    def test_two_tied_points_apart_are_a_cross_over(self):
        got = _read({"a": _at([0]), "b": _at([10]), "c": _at([-10])}, "a")
        self.assertEqual(got["tie"]["tie"], "cross_over")
        self.assertGreater(got["tie"]["widest2"], got["cutoff"])

    def test_one_point_is_never_a_cross_over(self):
        kind = sr.tie_type([_at([10])], 100, 1)
        self.assertEqual(kind["tie"], "no_tie")
        self.assertEqual(kind["widest2"], 0)

    def test_the_four_types_are_one_definition(self):
        self.assertEqual(len(sr.TIE_TYPES), 4)
        self.assertEqual(sr.TIE_TYPES[-1], "cross_over")

    def test_a_word_on_a_shared_point_counts_itself_once(self):
        # Four words on one point, k = 2, so the cutoff is zero and the word's
        # own point is at it.  One point, three names: the word is one of them
        # (§16).
        got = _read({"a": _at([0]), "b": _at([0]), "c": _at([0]),
                     "d": _at([0]), "e": _at([50])}, "a", k=2)
        self.assertEqual(got["cutoff"], 0)
        self.assertEqual(got["tie"]["points"], 1)
        self.assertEqual(got["tie"]["listed"], 3)
        self.assertEqual(got["tie"]["tie"], "shared_point")

    def test_the_word_itself_is_never_a_place_of_its_own(self):
        # A cutoff above zero leaves the word's own point out of the set.
        got = _read({"a": _at([0]), "b": _at([10])}, "a", k=1)
        self.assertGreater(got["cutoff"], 0)
        self.assertEqual(got["tie"]["points"], 1)
        self.assertEqual(got["tie"]["listed"], 1)


class TestThePlace(unittest.TestCase):

    def test_the_counts_and_the_distance(self):
        # The padded point is 0 on 19 coordinates, so the middle is 0 here.
        point = _at([9, 9, 9, 3, -2])
        got = sr.place(point, NAMES, 0)
        self.assertEqual(got["raised"], 4)
        self.assertEqual(got["lowered"], 1)
        self.assertEqual(got["level"], 19)
        self.assertEqual(got["raised"] + got["lowered"] + got["level"], 24)
        self.assertEqual(got["distance2"], 3 * 81 + 9 + 4)
        self.assertEqual(got["highest"][0], ("c00", 9))

    def test_a_point_on_the_middle_is_zero_away(self):
        got = sr.place(_at([]), NAMES, 0)
        self.assertEqual(got["distance2"], 0)
        self.assertEqual(got["raised"], 0)
        self.assertEqual(got["level"], 24)


class TestTheBearing(unittest.TestCase):

    def test_the_offsets_sum_to_the_distance(self):
        got = sr.bearing(_at([0]), _at([3, 4]), NAMES)
        self.assertEqual(got["distance2"], 25)
        self.assertEqual(got["steps"][0], ("c01", 4))
        self.assertEqual(got["moved"], 2)

    def test_a_passed_coordinate_is_a_negative_step(self):
        got = sr.bearing(_at([5]), _at([2]), NAMES)
        self.assertEqual(got["steps"], (("c00", -3),))


class TestTheTieSet(unittest.TestCase):

    def test_the_set_is_the_full_scan(self):
        points = {"w%02d" % i: _at([i * 3]) for i in range(30)}
        addresses, index = _book(points)
        _distinct, bucket = wa.bucketed(index, cell=4)
        here = addresses["w10"]
        for distance in (9, 36, 81):
            found = bucket.at_distance(here, distance)
            scan = tuple(sorted(i for i, point in enumerate(bucket.points)
                                if sr.la.squared_distance(here, point) == distance))
            self.assertEqual(found, scan)


class TestTheWalk(unittest.TestCase):

    def test_a_given_walk_is_not_taken_again(self):
        points = {"a": _at([0]), "b": _at([10]), "c": _at([20])}
        addresses, index = _book(points)
        _distinct, bucket = wa.bucketed(index, cell=4)
        walk = wa.nearest_certified("a", addresses, index, 2, bucket)
        saved = wa.nearest_certified
        calls = []

        def counted(*args, **kwargs):
            calls.append(args[0])
            return saved(*args, **kwargs)

        wa.nearest_certified = counted
        try:
            got = sr.read("a", addresses, index, bucket, NAMES, MIDDLE, 2,
                          walk=walk)
        finally:
            wa.nearest_certified = saved
        self.assertEqual(calls, [])
        self.assertEqual(got["bearing"]["word"], "b")


class TestTheRead(unittest.TestCase):

    def test_a_reading_names_three_things(self):
        got = _read({"a": _at([0]), "b": _at([10])}, "a", k=1)
        self.assertEqual(got["word"], "a")
        self.assertEqual(got["bearing"]["word"], "b")
        self.assertEqual(got["place"]["middle"], MIDDLE)
        self.assertIn(got["tie"]["tie"], sr.TIE_TYPES)

    def test_the_sentence_says_where_it_stands(self):
        got = _read({"a": _at([0]), "b": _at([10])}, "a", k=1)
        text = sr.phrase(got)
        self.assertIn("Where it stands", text)
        self.assertIn("the end of the list", text)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
