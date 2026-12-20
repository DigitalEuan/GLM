"""Tests for the explorations-folder extension-family audit
(``reasoning/coset_extensions.py``).

The marks H1-H8 and the controls are declared in
``DIMENSIONS_EXPLORATIONS_STUDY`` §3-§4 before the audit code: the folder read,
the G23 substrate, the 4096 extension codes, the stored table reproduced, the
silent formula, the controls and the four stored search codes, the
classification of the folder's claims, and ``tool extension family`` with its
English routes.

*Created 20 December 2026 (Phase 407).*
"""
from __future__ import annotations

import unittest
from pathlib import Path

from glm_universal.reasoning import coset_extensions as CE
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb


class TestMarksAndFolder(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = CE.audit()
        self.assertEqual(CE.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(CE.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_read_four_files_and_hashes(self):
        report = CE.audit()
        files = report["folder"]["files"]
        self.assertEqual(len(files), 4)
        self.assertEqual(sum(v["bytes"] for v in files.values()), 7522)
        self.assertEqual(
            files["extension_family_output.txt"]["sha256"],
            "895f270ce290214968cb63d25108b1d39c791d518ac6980ad57c7da31c80097d")
        self.assertEqual(
            files["coset_list_search_runs.txt"]["sha256"],
            "5f844d50af6669437764c627dff9654f2395da1d00e9a50302ae1722d7275e8b")
        self.assertTrue(all(v["exists"] for v in files.values()))


class TestGolaySubstrate(unittest.TestCase):

    def test_g23_parameters(self):
        g = CE.g23_properties()
        self.assertEqual(g["codewords"], 4096)
        self.assertEqual(g["min_distance"], 7)
        self.assertTrue(g["weight_enumerator_match"])
        self.assertEqual(
            g["weight_enumerator"],
            {"0": 1, "7": 253, "8": 506, "11": 1288, "12": 1288,
             "15": 506, "16": 253, "23": 1})
        self.assertTrue(g["perfect"])
        self.assertTrue(g["low_bits_bijection"])

    def test_all_4096_extensions_have_distance_at_least_7(self):
        fam = CE.audit()["extension_family"]
        self.assertEqual(fam["distance_counts"], {"7": 4095, "8": 1})
        self.assertEqual(fam["masks"], 4096)
        self.assertTrue(fam["all_syndromes_covered"])
        self.assertEqual(fam["max_list"], 6)
        self.assertEqual(CE.extension_min_distance(0), 7)
        self.assertEqual(CE.extension_min_distance(4095), 8)

    def test_special_masks(self):
        controls = CE.audit()["controls"]
        self.assertTrue(controls["g24"])
        self.assertTrue(controls["dead_coordinate"])
        self.assertNotEqual(CE.extension_min_distance(0), 8)


class TestStoredTable(unittest.TestCase):

    def test_eight_stored_rows_reproduced(self):
        fam = CE.audit()["extension_family"]
        self.assertTrue(fam["table_text_match"])
        self.assertTrue(fam["table_rows_match"])
        self.assertEqual(fam["table_rows"], 8)
        self.assertEqual(fam["table_counts_sum"], 4096)
        self.assertEqual(sum(r["codes"] for r in fam["rows"]), 4096)
        self.assertEqual(fam["silent_values"],
                         [0, 2695, 3920, 4375, 4480, 4935, 6160, 8855])
        self.assertEqual(fam["weight7_counts"],
                         [0, 77, 112, 125, 128, 141, 176, 253])
        for r in fam["rows"]:
            self.assertEqual(r["cosets_hit"], 4096)
            self.assertEqual(r["max_list"], 6)

    def test_silent_formula_all_masks_and_direct_definition(self):
        fam = CE.audit()["extension_family"]
        self.assertTrue(fam["silent_formula_all"])
        self.assertEqual(CE.silent_formula(0), 35 * 253)
        self.assertEqual(CE.silent_formula(4095), 0)
        self.assertEqual(CE.silent_direct(0), 8855)
        self.assertEqual(CE.silent_direct(4095), 0)
        self.assertEqual(CE.silent_direct(1), CE.silent_formula(1))
        raw = CE.raw_profile(0)
        self.assertTrue(raw["all_hit"])
        self.assertEqual(raw["max_list"], 6)
        self.assertEqual(raw["profile"], ((1, 2325), (6, 1771)))

    def test_complement_pairing_and_controls(self):
        report = CE.audit()
        controls = report["controls"]
        self.assertTrue(controls["complement_pairing"])
        self.assertTrue(controls["raw_ok"])
        self.assertTrue(report["perturbations_refused"])
        self.assertTrue(controls["bad_generator_refused"])
        self.assertTrue(controls["bad_A_refused"])
        self.assertTrue(controls["bad_table_refused"])
        self.assertTrue(controls["bad_distance_refused"])
        self.assertEqual(CE.silent_formula(0 ^ 4095), 0)
        self.assertEqual(CE.profile(0), CE.profile(4095))


class TestStoredRunsAndInstrument(unittest.TestCase):

    def test_four_stored_search_codes_re_costed(self):
        runs = CE.audit()["runs"]
        self.assertTrue(runs["ok"])
        self.assertEqual(len(runs["stored"]["free"]), 4)
        self.assertEqual(runs["stored"]["d7_names"], ["sa_d7_5", "sa_d7_6"])
        self.assertTrue(runs["stored"]["d7_no_output"])
        for check in runs["checks"]:
            self.assertTrue(check["maxlist"], check["name"])
            self.assertTrue(check["dmin"], check["name"])
            self.assertTrue(check["ss"], check["name"])
            self.assertTrue(check["hist"], check["name"])
            self.assertEqual(check["computed"]["maxlist"], 6)
            self.assertEqual(check["computed"]["dmin"], 5)
        self.assertEqual(runs["checks"][0]["computed"]["ss"], 180393)

    def test_no_float_site(self):
        self.assertEqual(exactness.module_float_sites(Path(CE.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool extension family")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("extension family: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["distance counts"], {"7": 4095, "8": 1})
        self.assertTrue(got.figures["table text match"])
        self.assertTrue(got.figures["all syndromes covered"])
        one = tb.run_tool("tool extension family 0")
        self.assertTrue(one.ok, one.text)
        self.assertIn("mask 0: minimum distance 7", one.text)
        self.assertEqual(one.figures["silent weight-4"], 8855)
        g24 = tb.run_tool("tool extension family 4095")
        self.assertTrue(g24.ok, g24.text)
        self.assertEqual(g24.figures["min distance"], 8)
        self.assertEqual(g24.figures["silent weight-4"], 0)
        refused = tb.run_tool("tool extension family 4096")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool("show the extension family"),
                         "tool extension family")
        self.assertEqual(
            tb.phrase_tool("how many silent weight 4 errors in the "
                           "extension family"),
            "tool extension family")
        self.assertEqual(
            tb.phrase_tool("what is the profile of mask 0 in the extension "
                           "family"),
            "tool extension family 0")
        route = tb.phrase_tool("show the extension family")
        self.assertTrue(tb.run_tool(route).ok)


if __name__ == "__main__":
    unittest.main()
