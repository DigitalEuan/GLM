"""Focused tests for the MOG cube 3D study (``studies/MOG_CUBE_3D_STUDY.md``).

The module under test is :mod:`glm_universal.substrate.mog_cube`: the I Ching
hexagram read of the tree's own MOG alignment, the three validity checks of
the 31 December 2026 discussion record, the 3-cube read (18 faces, 36 edges),
the face-parity localisation of errors, and the octad profile on the cubes.

*Created 31 December 2026 (Phase 546: the MOG cube 3D study, marks M1-M5).*
*Last altered 31 December 2026 (Phase 547): four focused tests for the GLM
`tool mog cube` route, its direct I Ching and cube-face read and its refusals.*
"""

import pathlib
import unittest

from glm_universal.reasoning import exactness
from glm_universal.substrate import mog as M
from glm_universal.substrate import mog_cube as C

ROOT = pathlib.Path(__file__).resolve().parents[3]
MODULE = ROOT / "src" / "glm_universal" / "substrate" / "mog_cube.py"


class TestHexagramRead(unittest.TestCase):

    def test_hexagram_rows_round_trip_all_codewords(self):
        for mask in M.GOLAY_MASKS:
            rows = C.hexagram_rows(mask)
            self.assertEqual(len(rows), 4)
            for value in rows:
                self.assertTrue(0 <= value < 64)
            self.assertEqual(C.from_hexagram_rows(rows), mask)
        self.assertEqual(C.hexagram_rows(0), (0, 0, 0, 0))
        self.assertEqual(C.hexagram_rows((1 << 24) - 1), (63, 63, 63, 63))

    def test_codeword_rows_have_equal_parity_and_any_three_settle_it(self):
        pair_values = {pair: set() for pair in (
            (0, 1), (0, 2), (0, 3), (1, 2), (1, 3), (2, 3))}
        triple_values = {tri: set() for tri in (
            (0, 1, 2), (0, 1, 3), (0, 2, 3), (1, 2, 3))}
        for mask in M.GOLAY_MASKS:
            rows = C.hexagram_rows(mask)
            parities = C.row_parities(mask)
            self.assertEqual(len(set(parities)), 1)
            for pair in pair_values:
                pair_values[pair].add((rows[pair[0]], rows[pair[1]]))
            for tri in triple_values:
                triple_values[tri].add(
                    (rows[tri[0]], rows[tri[1]], rows[tri[2]]))
        self.assertEqual({len(v) for v in pair_values.values()}, {2048})
        self.assertEqual({len(v) for v in triple_values.values()}, {4096})

    def test_bad_hexagram_input_refused(self):
        with self.assertRaises(ValueError):
            C.hexagram_rows(-1)
        with self.assertRaises(ValueError):
            C.hexagram_rows(1 << 24)
        with self.assertRaises(ValueError):
            C.from_hexagram_rows([0, 0, 0])
        with self.assertRaises(ValueError):
            C.from_hexagram_rows([0, 0, 0, 64])


class TestValidityChecks(unittest.TestCase):

    def test_known_words(self):
        zero = C.check_word(0)
        self.assertTrue(zero["accepted"])
        self.assertTrue(zero["minimal_pair"])
        self.assertTrue(zero["is_codeword"])
        for mask in M.OCTAD_MASKS[:5]:
            self.assertTrue(C.check_word(mask)["accepted"])
        one = C.check_word(1)
        self.assertFalse(one["accepted"])
        self.assertFalse(one["weight_mod4_zero"])
        self.assertFalse(one["column_parity_is_top_row_parity"])
        self.assertTrue(one["hexacode_shadow_in_hexacode"])
        self.assertFalse(one["is_codeword"])
        self.assertEqual(one["top_row_parity"], 1)
        self.assertEqual(one["column_parities"], (1, 0, 0, 0, 0, 0))

    def test_check_census_is_exact(self):
        census = C.check_census()
        self.assertEqual(census["hexacode_shadow_words"], 262144)
        self.assertEqual(census["accepted"], 4096)
        self.assertTrue(census["accepted_equals_golay"])
        self.assertEqual(census["weight_ok"], 67584)
        self.assertEqual(census["parity_ok"], 4096)
        self.assertEqual(census["weight_and_parity"], 4096)
        self.assertTrue(census["minimal_pair_equals_golay"])
        self.assertEqual(census["per_shadow_accepted_values"], [64])
        self.assertEqual(census["weights_mod4_in_accepted"], [0])

    def test_every_codeword_passes_all_three(self):
        for mask in M.GOLAY_MASKS:
            check = C.check_word(mask)
            self.assertTrue(check["accepted"])
            self.assertTrue(check["minimal_pair"])
        self.assertFalse(C.check_word((1 << 0) | (1 << 1))["accepted"])


class TestCubeGeometry(unittest.TestCase):

    def test_faces_and_edges(self):
        self.assertEqual(len(C.CUBE_FACES), 18)
        self.assertEqual(len(C.CUBE_EDGES), 36)
        self.assertEqual(len(C.FACE_MASKS), 18)
        self.assertEqual(len(set(C.FACE_MASKS)), 18)
        for face in C.CUBE_FACES:
            self.assertEqual(len(face[3]), 4)
        for edge in C.CUBE_EDGES:
            self.assertEqual(len(edge[1]), 2)
        face_masks = set(C.FACE_MASKS)
        self.assertEqual(sum(1 for c in M.COLUMNS if c in face_masks), 6)
        self.assertEqual(sum(1 for b in M.BRICKS if b in face_masks), 0)

    def test_single_bit_face_signature_locates_every_coordinate(self):
        self.assertEqual(len(C.SINGLE_BIT_SIGNATURES), 24)
        for bit in range(24):
            self.assertEqual(C.single_bit_location(1 << bit), bit)
            self.assertEqual(sum(C.face_parity_signature(1 << bit)), 3)
        self.assertIsNone(C.single_bit_location(0))

    def test_face_signatures_collide_at_weight_two_and_three(self):
        counts = {}
        for a in range(24):
            for b in range(a + 1, 24):
                sig = C.face_parity_signature((1 << a) | (1 << b))
                counts[sig] = counts.get(sig, 0) + 1
        self.assertEqual(len(counts), 213)
        self.assertEqual(max(counts.values()), 4)


class TestOctadsAndCounts(unittest.TestCase):

    def test_octad_profiles_and_faces(self):
        profiles = C.octad_profiles()
        self.assertEqual(sum(profiles.values()), 759)
        self.assertEqual(len(profiles), 9)
        self.assertTrue(all(all(w % 2 == 0 for w in k) for k in profiles))
        self.assertEqual(sum(v for k, v in profiles.items() if sorted(k) == [0, 4, 4]), 84)
        self.assertEqual(sum(v for k, v in profiles.items() if sorted(k) == [2, 2, 4]), 672)
        self.assertEqual(sum(profiles.get(k, 0) for k in ((8, 0, 0), (0, 8, 0), (0, 0, 8))), 3)

    def test_record_counts_and_steiner_system(self):
        report = C.cube_report()
        self.assertEqual(report["marks"]["declared"],
                         ["M1", "M2", "M3", "M4", "M5"])
        self.assertEqual(report["marks"]["met_count"], 5)
        self.assertEqual(report["marks"]["missed"], [])
        m5 = report["M5"]
        self.assertEqual(m5["codewords"], 4096)
        self.assertEqual(m5["octads"], 759)
        self.assertEqual(m5["trios"], 3795)
        self.assertEqual(m5["sextets"], 1771)
        self.assertEqual(m5["hexagrams"], 64)
        self.assertEqual(m5["hexacode_words"], 64)
        self.assertTrue(m5["steiner_s5_8_24"])
        self.assertEqual(m5["five_subsets"],
                         {"five_subsets_of_octads": 42504,
                          "distinct_five_subsets": 42504,
                          "all_five_subsets": 42504,
                          "duplicate_five_subsets": 0})
        self.assertEqual(m5["four_by_four_cells"], 16)
        self.assertEqual(m5["pg32_points"], 15)
        self.assertEqual(m5["pg32_lines"], 35)
        self.assertEqual(m5["octad_split_4_4"], 35)
        self.assertEqual(m5["one_cube_edges"], 12)
        self.assertEqual(m5["one_cube_faces"], 6)
        self.assertEqual(m5["three_cube_edges"], 36)
        self.assertEqual(m5["three_cube_faces"], 18)
        self.assertFalse(m5["record_4x4_is_pg32_points"])
        self.assertTrue(m5["record_12_edges_is_one_cube"])

    def test_report_marks_and_figure_counts(self):
        report = C.cube_report()
        self.assertEqual(report["M1"]["row_values_each"], [64])
        self.assertEqual(report["M1"]["pair_distinct_values"], [2048])
        self.assertEqual(report["M1"]["triple_distinct_values"], [4096])
        self.assertEqual(report["M3"]["faces"], 18)
        self.assertEqual(report["M3"]["edges"], 36)
        self.assertEqual(report["M3"]["face_parity_rank_full_space"], 12)
        self.assertEqual(report["M3"]["face_signatures_on_code"], 8)
        self.assertEqual(report["M3"]["single_bit_distinct_signatures"], 24)
        self.assertEqual(report["M3"]["weight2_face_distinct"], 213)
        self.assertEqual(report["M3"]["weight3_face_distinct"], 872)
        self.assertEqual(report["M3"]["syndrome_distinct"],
                         {"1": 24, "2": 276, "3": 2024})
        self.assertEqual(report["M4"]["faces_per_octad"],
                         {0: 708, 1: 24, 2: 24, 6: 3})
        self.assertEqual(report["M4"]["octads_as_two_face_unions"], 27)
        self.assertEqual(report["M4"]["octads_as_two_column_unions"], 15)


class TestTextAndExactness(unittest.TestCase):

    def test_cube_text(self):
        line = C.cube_text(0)
        self.assertIn("hexagrams [0, 0, 0, 0]", line)
        self.assertIn("codeword True", line)
        line1 = C.cube_text(1)
        self.assertIn("single-bit face 0", line1)
        with self.assertRaises(ValueError):
            C.cube_text(1 << 24)
        with self.assertRaises(ValueError):
            C.face_parity_signature(-1)

    def test_module_has_no_float(self):
        self.assertEqual(exactness.module_float_sites(MODULE), {})


class TestToolRoute(unittest.TestCase):

    def test_tool_catalogue_and_phrase_openings(self):
        from glm_universal.runtime import toolbox as tb
        tool = tb.tool_named("mog cube")
        self.assertIsNotNone(tool)
        self.assertEqual(tool.module, "substrate.mog_cube")
        self.assertEqual(tool.study, "studies/MOG_CUBE_3D_STUDY.md")
        self.assertEqual(tb.phrase_tool("show the mog cube"), "tool mog cube")
        self.assertEqual(
            tb.phrase_tool("read the i ching hexagrams of 0x100000"),
            "tool mog cube 0x100000")
        self.assertEqual(
            tb.phrase_tool("show the cube face read of 0x100000"),
            "tool mog cube 0x100000")
        self.assertEqual(
            tb.phrase_tool("what are the cube face parities of 0x100000"),
            "tool mog cube 0x100000")
        self.assertEqual(
            tb.phrase_tool("show the face parities of 0x100000"),
            "tool mog cube 0x100000")

    def test_tool_reads_word_decimal_hex_and_hexagrams(self):
        from glm_universal.runtime import toolbox as tb
        mask = M.OCTAD_MASKS[0]
        rows = C.hexagram_rows(mask)
        expected = "mog cube: " + C.cube_text(mask)
        for arg in (str(mask), f"0x{mask:06x}",
                    ",".join(str(v) for v in rows)):
            got = tb.run_tool("tool mog cube " + arg)
            self.assertTrue(got.ok, got.text)
            self.assertEqual(got.text, expected)
            self.assertEqual(got.figures["mask"], mask)
            self.assertEqual(got.figures["hexagrams"], list(rows))
            self.assertTrue(got.figures["codeword"])
            self.assertEqual(got.figures["face_parities"],
                             list(C.face_parity_signature(mask)))
        single = tb.run_tool("tool mog cube 1")
        self.assertTrue(single.ok, single.text)
        self.assertEqual(single.figures["mask"], 1)
        self.assertFalse(single.figures["codeword"])
        self.assertEqual(single.figures["single_bit_face"],
                         C.single_bit_location(1))
        self.assertIn("single-bit face", single.text)
        binary = tb.run_tool("tool mog cube 0b1")
        self.assertTrue(binary.ok, binary.text)
        self.assertEqual(binary.figures["mask"], 1)

    def test_tool_default_report_and_mark_count(self):
        from glm_universal.runtime import toolbox as tb
        got = tb.run_tool("tool mog cube")
        self.assertTrue(got.ok, got.text)
        self.assertIn("marks 5/5 met", got.text)
        self.assertIn("18 faces", got.text)
        self.assertIn("36 edges", got.text)
        self.assertIn("24/24 distinct", got.text)
        self.assertIn("usage: tool mog cube <word>", got.text)
        self.assertEqual(got.figures["marks"]["met_count"], 5)
        self.assertEqual(got.figures["faces"], 18)
        self.assertEqual(got.figures["edges"], 36)
        self.assertEqual(got.figures["octads"], 759)

    def test_tool_refuses_bad_words(self):
        from glm_universal.runtime import toolbox as tb
        for arg in ("0x1000000", "hello", "1,2,3", "64,0,0,0", "1 2",
                    "1,0,0,-1"):
            got = tb.run_tool("tool mog cube " + arg)
            self.assertFalse(got.ok, arg)
            self.assertIn("refused", got.text)


if __name__ == "__main__":
    unittest.main()
