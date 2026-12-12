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

    def test_a_small_book_is_exhaustive(self):
        addresses, index = _book({"a": _at(0), "b": _at(2), "c": _at(7)})
        got = wa.nearest_certified("a", addresses, index, k=2)
        self.assertEqual(got["state"], cert.EXACT_EXHAUSTIVE)
        self.assertEqual(got["compared"], 3)
        self.assertEqual(got["addresses"], 3)
        self.assertEqual(len(got["neighbours"]), 2)

    def test_a_tie_left_out_is_not_called_tie_complete(self):
        # b and c are both five steps away from a; d is further.  Once b is
        # gathered the k-th distance is 25, and c's own bound is 25 too, so the
        # walk stops with c unmeasured: complete, but not tie-complete.
        addresses, index = _book({"a": _at(0), "b": _at(5), "c": _at(-5),
                                  "d": _at(9)})
        got = wa.nearest_certified("a", addresses, index, k=1)
        self.assertEqual(got["state"], cert.CERTIFIED_COMPLETE)
        self.assertEqual(got["cutoff"], 25)
        self.assertEqual(got["bound"], 25)
        self.assertLess(got["compared"], got["addresses"])
        self.assertEqual(got["neighbours"], wa.nearest("a", addresses, index, k=1))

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
