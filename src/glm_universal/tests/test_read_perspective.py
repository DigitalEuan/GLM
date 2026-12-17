"""Tests for the read perspective on a GLM sequence (Phase 217,
``studies/RGB_STUDY.md`` §17, mark R3).

Fast and synthetic: a hand-made sequence, no corpus, nothing written.

*Created 12 December 2026 (Phase 217).*
*Last altered 17 December 2026 (Phase 325: R2 -- the byte contract on the
stored take, exact integers and the rule fixed before the count).*
"""
from __future__ import annotations

import unittest

from glm_universal.reasoning import read_perspective as rp


class TestTheViews(unittest.TestCase):

    def test_the_delta_view_inverts(self):
        sequence = [4, 4, 9, 0, 9, 9]
        view = rp.delta_view(sequence)
        self.assertEqual(view[0], 4)
        self.assertEqual(view[1], rp.OFFSET)          # no change
        self.assertEqual(view[2], 5 + rp.OFFSET)      # +5
        self.assertEqual(rp.inverse(view, "temporal_delta"), sequence)

    def test_the_absolute_view_inverts(self):
        sequence = [7, 0, 12345]
        view = rp.absolute_view(sequence)
        self.assertEqual(view, sequence)
        self.assertEqual(rp.inverse(view, "absolute_index"), sequence)

    def test_the_two_views_are_two_views(self):
        sequence = [1, 2, 3]
        self.assertNotEqual(rp.absolute_view(sequence), rp.delta_view(sequence))

    def test_an_empty_sequence_is_no_view(self):
        self.assertEqual(rp.delta_view([]), [])
        self.assertEqual(rp.inverse([], "temporal_delta"), [])

    def test_an_unknown_view_is_refused(self):
        with self.assertRaises(ValueError):
            rp.inverse([1, 2], "some_other_view")

    def test_a_value_outside_the_space_is_refused(self):
        with self.assertRaises(ValueError):
            rp._checked([rp.LIMIT], "absolute_index")
        with self.assertRaises(ValueError):
            rp._checked([-1], "temporal_delta")


class TestTheFigure(unittest.TestCase):

    def test_the_successors_are_ranked_and_capped(self):
        view = [1, 2, 2, 3, 2, 1]
        successors = rp.relation(view, len(view))
        self.assertEqual(successors[1], [2])          # 1 is followed by 2
        self.assertEqual(successors[2], [1, 2, 3])    # one each: by value
        self.assertEqual(successors[3], [2])
        self.assertEqual(rp.CANDIDATES, 256)

    def test_a_checkpoint_adds_up(self):
        view = list(range(16)) * 2
        row = rp.score(view, 3)
        self.assertEqual(row["hits"] + row["misses"], row["transitions"])
        self.assertEqual(row["bitmap_bytes"], (row["transitions"] + 7) // 8)
        self.assertEqual(row["payload_bytes"],
                         row["hits"] + 3 * row["misses"] + row["bitmap_bytes"])

    def test_a_checkpoint_needs_a_prefix(self):
        with self.assertRaises(ValueError):
            rp.score([1, 2, 3], 0)


def _result(sequence):
    """A hand-made result of the shape :func:`rp.measure` returns."""
    views = {"absolute_index": rp.absolute_view(sequence),
             "temporal_delta": rp.delta_view(sequence)}
    return {
        "rows": [rp.score(views[name], checkpoint, name)
                 for checkpoint in range(1, rp.CHECKPOINTS) for name in rp.VIEWS],
        "exact_inverse": {name: rp.inverse(view, name) == sequence
                          for name, view in views.items()},
        "views": {name: {"length": len(view)}
                  for name, view in views.items()},
        "boundaries": {"points": rp._splits(len(sequence)), "same": True},
        "elements_differing": 3,
    }


class TestTheByteContract(unittest.TestCase):

    def _take(self):
        return rp.take_byte_contract()

    def test_the_stored_take_closes_and_compares_with_raw(self):
        got = self._take()
        self.assertTrue(got["marks"]["R2"])
        self.assertEqual({row["view"] for row in got["rows"]}, set(rp.VIEWS))
        for row in got["rows"]:
            self.assertTrue(row["arithmetic_closes"])
            self.assertEqual(
                row["payload_bytes"],
                row["rank_bytes"] + row["literal_bytes"] + row["bitmap_bytes"])
            self.assertEqual(
                row["model_bytes"],
                row["frequency_table_bytes"] + row["relation_table_bytes"]
                + row["model_digest_bytes"])
            self.assertEqual(row["total_bytes"],
                             row["payload_bytes"] + row["model_bytes"])
            self.assertEqual(row["raw_bytes"], 3 * row["transitions"])
            self.assertEqual(row["raw_minus_total"],
                             row["raw_bytes"] - row["total_bytes"])

    def test_the_rule_is_stated_before_the_count(self):
        got = self._take()
        self.assertEqual(got["rule"]["literal_bytes"], 3)
        self.assertEqual(got["rule"]["rank_bytes"], 1)
        self.assertEqual(got["rule"]["frequency_entry_bytes"], 7)
        self.assertEqual(got["rule"]["relation_edge_bytes"], 10)
        self.assertEqual(got["rule"]["bitmap"], "ceil(transitions / 8)")
        self.assertIn("total against raw", got["rule"]["comparison"])

    def test_a_missing_row_is_refused(self):
        with self.assertRaises(ValueError):
            rp.byte_contract({"rows": [], "views": {}}, "absolute_index")


class TestTheMarks(unittest.TestCase):

    def test_the_four_marks_are_read_off_a_result(self):
        result = _result([1, 2, 3, 2, 1, 2, 3] * 6)
        self.assertEqual(rp.marks(result),
                         {"P1": True, "P2": True, "P3": True, "P4": True})

    def test_the_same_view_twice_is_not_two_views(self):
        result = _result([1, 2, 3, 2, 1, 2, 3] * 6)
        result["elements_differing"] = 0
        self.assertFalse(rp.marks(result)["P2"])

    def test_a_missing_block_is_a_caught_gap(self):
        result = _result([1, 2, 3, 2, 1, 2, 3] * 6)
        result["rows"] = [row for row in result["rows"]
                          if row["view"] != "temporal_delta"]
        self.assertFalse(rp.marks(result)["P4"])
        self.assertFalse(rp.marks(result)["P3"])


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
