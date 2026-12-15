"""Tests for the certificate carried by a word's nearest list (Phase 212,
``studies/RGB_STUDY.md`` §11): :func:`glm_universal.knowledge.word_address.
nearest_certified`.

Fast and synthetic: the address book is hand-made, so no corpus is loaded and
nothing is cached.

*Created 12 December 2026 (the certificate-on-the-answer round).*
"""
from __future__ import annotations

import unittest

from glm_universal.knowledge import word_address as wa
from glm_universal.reasoning import rgb_space as cert


def _book(points):
    """A hand-made address book: ``word -> 24 coordinates``."""
    addresses = dict(points)
    index = {}
    for word, address in addresses.items():
        index.setdefault(address, []).append(word)
    for words in index.values():
        words.sort()
    return addresses, index


def _at(value, rest=0):
    """A 24-coordinate address whose first coordinate is ``value``."""
    return (value,) + (rest,) * 23


class TestCertifiedNearest(unittest.TestCase):

    def test_the_list_is_the_list_nearest_gives(self):
        addresses, index = _book({
            "a": _at(0), "b": _at(1), "c": _at(3), "d": _at(10), "e": _at(-4),
        })
        for word in addresses:
            got = wa.nearest_certified(word, addresses, index, k=2)
            self.assertEqual(got["neighbours"], wa.nearest(word, addresses, index, k=2))
            self.assertIn(got["state"], cert.STATES)

    def test_a_book_in_one_cell_is_exhaustive(self):
        addresses, index = _book({"a": _at(0), "b": _at(2), "c": _at(3)})
        got = wa.nearest_certified("a", addresses, index, k=2)
        self.assertEqual(got["state"], cert.EXACT_EXHAUSTIVE)
        self.assertEqual(got["compared"], 3)
        self.assertEqual(got["addresses"], 3)
        self.assertEqual(len(got["neighbours"]), 2)

    def test_the_bound_can_cut_the_walk(self):
        # Forty addresses spread along the first coordinate: the bound on the
        # far cells is far past the cutoff, so most addresses are never
        # measured and the list is still the one a full scan gives.
        points = {f"w{i:02d}": _at(i * 4) for i in range(40)}
        addresses, index = _book(points)
        got = wa.nearest_certified("w20", addresses, index, k=3)
        self.assertEqual(got["state"], cert.CERTIFIED_COMPLETE)
        self.assertLess(got["compared"], got["addresses"])
        self.assertEqual(got["bound"], got["cutoff"])
        self.assertEqual(got["neighbours"],
                         wa.nearest("w20", addresses, index, k=3))

    def test_one_cut_serves_many_words(self):
        # §13's sweep cuts the cells once and asks them about every word; the
        # answer must be the answer a fresh cut gives, key for key.
        points = {f"w{i:02d}": _at(i * 3) for i in range(30)}
        addresses, index = _book(points)
        _distinct, bucket = wa.bucketed(index, cell=4)
        for word in ("w03", "w15", "w29"):
            self.assertEqual(
                wa.nearest_certified(word, addresses, index, 3, bucket),
                wa.nearest_certified(word, addresses, index, 3))

    def test_the_states_are_the_shared_ones(self):
        self.assertEqual(wa.cert.STATES, cert.STATES)
        self.assertEqual(len(cert.STATES), 3)

    def test_a_bound_beyond_the_cutoff_is_tie_complete(self):
        addresses, index = _book({"a": _at(0), "b": _at(1), "c": _at(-2),
                                  "d": _at(9)})
        got = wa.nearest_certified("a", addresses, index, k=1)
        self.assertEqual(got["state"], cert.CERTIFIED_TIE_COMPLETE)
        self.assertGreater(got["bound"], got["cutoff"])

    def test_two_words_at_one_address_are_both_offered(self):
        addresses, index = _book({"a": _at(0), "b": _at(2), "c": _at(2),
                                  "d": _at(9)})
        got = wa.nearest_certified("a", addresses, index, k=2)
        self.assertEqual([w for w, _ in got["neighbours"]], ["b", "c"])

    def test_a_book_of_one_word_says_nothing_is_there(self):
        addresses, index = _book({"a": _at(0)})
        got = wa.nearest_certified("a", addresses, index, k=3)
        self.assertEqual(got["neighbours"], [])
        self.assertEqual(got["state"], cert.EXACT_EXHAUSTIVE)


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
