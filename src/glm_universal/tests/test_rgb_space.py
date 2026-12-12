"""Tests for the RGB space used on the GLM's own 24-bit objects (Phase 211,
``studies/RGB_STUDY.md`` §9): :mod:`glm_universal.reasoning.rgb_space`.

Fast and synthetic: every case is a hand-made set of masks, so the corpus and
the item are never read and no measurement is re-taken.

*Created 12 December 2026 (the RGB study's use round).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path
import tempfile

from glm_universal.reasoning import rgb_space as rs


class TestAddressSpace(unittest.TestCase):

    def test_pack_unpack_are_one_inverse_pair(self):
        for value in (0, 1, 0xFF, 0x010000, 0x123456, rs.ADDRESS_COUNT - 1):
            self.assertEqual(rs.pack(*rs.unpack(value)), value)
        self.assertEqual(rs.unpack(0x123456), (0x12, 0x34, 0x56))

    def test_a_channel_outside_the_space_is_refused(self):
        with self.assertRaises(ValueError):
            rs.pack(0, 0, 256)
        with self.assertRaises(ValueError):
            rs.pack(-1, 0, 0)

    def test_squared_distance_and_hamming_are_exact(self):
        self.assertEqual(rs.squared_distance(0x000000, 0x000001), 1)
        self.assertEqual(rs.squared_distance(0x000000, 0x010101), 3)
        self.assertEqual(rs.squared_distance(0x000000, 0x0000FF), 65025)
        self.assertEqual(rs.hamming(0x000000, 0x0000FF), 8)
        self.assertEqual(rs.hamming(0x000000, 0x000001), 1)

    def test_the_store_is_three_bytes_a_value_and_replays(self):
        values = (0, 1, 0x010203, rs.ADDRESS_COUNT - 1)
        stored = rs.store(values)
        self.assertEqual(stored["count"], 4)
        self.assertEqual(len(stored["blob"]), 3 * 4)
        self.assertEqual(rs.replay(stored), values)
        self.assertEqual(stored["blob"][:3], b"\x00\x00\x00")

    def test_a_tampered_store_is_refused(self):
        stored = dict(rs.store((1, 2, 3)))
        stored["blob"] = b"\x00\x00\x04" + stored["blob"][3:]
        with self.assertRaises(ValueError):
            rs.replay(stored)

    def test_a_truncated_store_is_refused(self):
        with self.assertRaises(ValueError):
            rs.from_bytes(b"\x00\x00")


class TestFrontier(unittest.TestCase):

    VALUES = (0x000000, 0x000001, 0x0000FF, 0x010101, 0x0F0F0F, 0xF0F0F0)

    def test_the_bin_rule_is_width_four(self):
        self.assertEqual(rs.BIN_WIDTH, 4)
        self.assertEqual(rs.BIN_COUNT, 64)
        self.assertEqual(rs.bin_of(0x000003), (0, 0, 0))
        self.assertEqual(rs.bin_of(0x000004), (0, 0, 1))

    def test_a_bin_lower_bound_is_never_above_a_real_distance(self):
        for query in self.VALUES:
            for value in self.VALUES:
                bound = rs.bin_lower_bound(query, rs.bin_of(value))
                self.assertLessEqual(bound, rs.squared_distance(query, value))

    def test_every_frontier_is_the_exhaustive_one(self):
        for query in self.VALUES:
            got = rs.frontier(self.VALUES, query, k=3)
            self.assertEqual(got["frontier"],
                             rs.exhaustive_frontier(self.VALUES, query, k=3))
            self.assertIn(got["state"], rs.STATES)

    def test_the_states_are_the_three_that_can_occur(self):
        self.assertEqual(len(rs.STATES), 3)
        self.assertNotIn("inconclusive", rs.STATES)

    def test_a_tie_keeps_the_lower_address_first(self):
        points = (0x000002, 0x000001, 0x000004)
        got = rs.frontier(points, 0x000000, k=1)
        self.assertEqual(got["frontier"], (0x000001,))

    def test_the_certificate_says_what_it_proved(self):
        spread = tuple(1 << bit for bit in range(23))
        got = rs.frontier(spread, 0x000000, k=2)
        self.assertIn(got["state"], (rs.CERTIFIED_COMPLETE,
                                    rs.CERTIFIED_TIE_COMPLETE,
                                    rs.EXACT_EXHAUSTIVE))


class TestGeometries(unittest.TestCase):

    def test_the_two_geometries_agree_on_a_simple_set(self):
        words = (0x000000, 0x0000FF, 0x00FF00)
        got = rs.neighbour_sets(words)
        self.assertEqual(got["least_weight"], 8)
        for row in got["rows"]:
            self.assertTrue(row["agrees"])

    def test_a_disagreement_is_found_and_carried(self):
        # 0x80 is one step from 0x7F in colour and eight bits away in the
        # mask; 0x7B is sixteen colour steps away and one bit away.
        words = (0x00007F, 0x000080, 0x00007B)
        got = rs.neighbour_sets(words)
        first = got["rows"][0]
        self.assertEqual(first["value"], 0x00007F)
        self.assertEqual(first["ties"], (0x000080,))
        self.assertEqual(first["weights"], (8,))
        self.assertFalse(first["agrees"])

    def test_the_control_has_the_same_size_and_no_code(self):
        values = rs._control_values(64)
        self.assertEqual(len(values), 64)
        self.assertEqual(len(set(values)), 64)

    def test_the_geometry_summary_is_a_fraction(self):
        summary = rs._geometry(rs._control_values(8))
        self.assertEqual(summary["values"], 8)
        self.assertIsInstance(summary["rate"], Fraction)
        self.assertEqual(summary["rate"],
                         Fraction(summary["agree"], summary["values"]))


class TestMarks(unittest.TestCase):

    def test_each_mark_reads_its_own_figure(self):
        report = {"identity_holds": True, "replay_holds": True,
                  "values": 4096, "queries": 64,
                  "frontier_mismatches": 0,
                  "states": {"certified_tie_complete": 64},
                  "code": {"values": 4096, "least_weight": 8}}
        self.assertEqual(rs.marks(report),
                         {"U1": True, "U2": True, "U3": True, "U4": None})
        report["frontier_mismatches"] = 1
        self.assertFalse(rs.marks(report)["U2"])
        report["replay_holds"] = False
        self.assertFalse(rs.marks(report)["U1"])

    def test_a_stored_take_is_present_current_or_stale(self):
        root = Path(tempfile.mkdtemp())
        self.assertEqual(rs.state(root / "nothing.json")["verdict"], "absent")
        take = root / "take.json"
        take.write_text('{"source_digest": "%s"}' % rs.module_digest(),
                        encoding="utf-8")
        self.assertEqual(rs.state(take)["verdict"], "current")
        take.write_text('{"source_digest": "taken before the code moved"}',
                        encoding="utf-8")
        self.assertEqual(rs.state(take)["verdict"], "stale")


if __name__ == "__main__":  # pragma: no cover
    unittest.main()
