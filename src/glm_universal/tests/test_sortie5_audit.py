"""Tests for the fifth-sortie folder audit (``reasoning/sortie5_audit.py``).

The marks M1-M6 and the controls are declared in
``DIMENSIONS_SORTIE5_STUDY`` §3-§4 before the audit code: the folder and the
stale consolidated manifest, the exact-core and Bareiss controls, the published
six-contact linear algebra and even-sector obstruction, the 13-row ledger and
report claims, the lattice shell counts and five refused perturbations.

*Created 20 December 2026 (Phase 409).*
"""
from __future__ import annotations

import unittest
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import sortie5_audit as S5
from glm_universal.runtime import toolbox as tb


class TestMarksFolderAndSource(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = S5.audit()
        self.assertEqual(S5.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(S5.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_census_and_consolidated_manifest(self):
        report = S5.audit()
        self.assertEqual(report["folder"]["files"], 44)
        self.assertEqual(report["folder"]["bytes"], 2556707)
        self.assertEqual(report["folder"]["kinds"], {
            "DS_Store": 1, "text": 1, "markdown": 2, "HTML": 1, "PNG": 12,
            "LaTeX side": 4, "TeX": 13, "BibTeX": 1, "jsonl": 1,
            "Python": 8})
        man = report["manifest"]
        self.assertEqual(man["entries"], 198)
        self.assertEqual(man["present"], 32)
        self.assertEqual(man["matched"], 27)
        self.assertEqual(man["stale"], [
            "packing-study-src/sec-front.tex",
            "packing-study-src/sec7-attacks.tex",
            "packing-study-src/sec7-conjectures.tex",
            "packing-study-src/sec8-programme.tex",
            "phantom-hunt/src/ph_core.py"])
        self.assertEqual(man["absent"], 166)
        self.assertEqual(len(man["extra"]), 12)
        self.assertTrue(man["reports_identical"])
        self.assertTrue(man["is_consolidated_manifest"])
        self.assertFalse(man["report_in_manifest"])
        self.assertFalse(man["ledger_in_manifest"])
        self.assertFalse(man["certs_dir_present"])
        root = S5.sortie5_dir()
        self.assertFalse(any(p.name == "__pycache__" or p.suffix == ".pyc"
                             for p in root.rglob("*")))

    def test_source_import_gap_and_duplicate_function(self):
        src = S5.audit()["source"]
        self.assertEqual(src["blocked_count"], 7)
        self.assertEqual(src["standalone"], ["ph_core.py"])
        self.assertIn("ph_lattices.py", src["blocked"])
        self.assertIn("mpmath", src["blocked"]["ph_lattices.py"])
        self.assertIn("ph_duality.py", src["blocked"])
        self.assertIn("sympy", src["blocked"]["ph_duality.py"])
        self.assertEqual(src["duplicate_functions"],
                         ["certify_structured_k1"])
        self.assertEqual(src["k1_definitions"], 2)
        self.assertTrue(src["k1_identical"])
        st = src["selftest_checks"]
        self.assertTrue(st["fast_rows"])
        self.assertTrue(st["bareiss_basis"])
        self.assertTrue(st["bareiss_vertex"])
        self.assertTrue(st["end_to_end_d1_m11"])
        self.assertFalse(st["m13_claim"])
        self.assertFalse(src["m13_in_code_or_ledger"])
        self.assertTrue(src["m13_in_report"])
        self.assertTrue(src["m13_in_paper"])


class TestCoreAndPublished(unittest.TestCase):

    def test_exact_core_and_bareiss(self):
        c = S5.audit()["core"]
        self.assertTrue(c["naive_fails"])
        self.assertEqual(c["naive_error"], "IndexError")
        self.assertEqual(c["hardened_result"], ["0", "1"])
        self.assertTrue(c["roundtrips"])
        self.assertEqual(c["condition_rows"]["9"], {"rows": 3,
                                                    "equal": True})
        self.assertEqual(c["condition_rows"]["11"], {"rows": 5,
                                                     "equal": True})
        self.assertTrue(c["condition_rows_ok"])
        self.assertEqual(c["bareiss_rref"]["dim_ref"], 5)
        self.assertEqual(c["bareiss_rref"]["dim_bareiss"], 5)
        self.assertTrue(c["bareiss_rref"]["particular_equal"])
        self.assertTrue(c["bareiss_rref"]["basis_equal"])
        self.assertTrue(c["bareiss_rref_ok"])
        self.assertTrue(c["active_vertex_ok"])
        self.assertEqual(c["active_vertex"]["bareiss"], ["7", "-3", "5/2"])

    def test_published_construction_and_even_sector(self):
        p = S5.audit()["published"]
        self.assertTrue(p["degree_ok"])
        self.assertEqual(p["degree"], 26)
        self.assertEqual(p["even_coefficients"], 14)
        self.assertEqual(p["contacts"], 7)
        self.assertEqual(p["conditions"], 14)
        self.assertEqual(p["matrix_size"], 14)
        self.assertEqual(p["det_mod_p"], 26528)
        self.assertTrue(p["det_nonzero"])
        self.assertEqual(p["dup_det_mod_p"], 0)
        self.assertTrue(p["dup_det_zero"])
        self.assertTrue(p["tp_lt_8pi"])
        self.assertFalse(p["quoted_radius_consistent"])
        self.assertEqual(p["radius_floor_4dp"], "1.9711")
        m33 = p["m33"]
        self.assertEqual(m33["rows"], 31)
        self.assertEqual(m33["variables"], 32)
        self.assertEqual(m33["rank_mod_p"], 31)
        self.assertEqual(m33["rank_aug_mod_p"], 31)
        self.assertTrue(m33["consistent"])
        self.assertEqual(m33["free_parameters"], 1)
        self.assertTrue(m33["nk_one"])
        self.assertTrue(p["even_sector_fixed"])
        self.assertTrue(p["odd_index_sign"])
        self.assertTrue(p["parity_ratio_ok"])
        self.assertTrue(p["parity_odd_required"])
        self.assertTrue(p["sign_obstruction"])
        self.assertIn("U(T_p) = 0", p["sign_obstruction_text"])

    def test_ledger_rows_and_report_claims(self):
        led = S5.audit()["ledger"]
        s = led["summary"]
        self.assertEqual(s["rows"], 13)
        self.assertEqual(s["ok_count"], 0)
        self.assertEqual(s["certified"], [])
        self.assertEqual(s["distinct_count"], 7)
        self.assertEqual(s["duplicates"], 6)
        self.assertEqual(s["time_total"], "10042/5")
        self.assertEqual(s["exception_count"], 2)
        self.assertEqual(sorted(s["exceptions"]),
                         ["S5_m29_sh4", "S5_m31_sh4"])
        self.assertEqual(s["tripwire_fields"], 0)
        self.assertEqual(s["nomega_values"], [0, 4, 7])
        self.assertEqual(s["m_values"], [25, 27, 28, 29, 31])
        self.assertTrue(led["tags_match"])
        self.assertTrue(led["all_failed"])
        self.assertEqual(led["parity_time"], "27/10")
        self.assertEqual(led["parity_reason"],
                         "scout LP failed at every stride")
        self.assertFalse(led["parity_reason_is_parity_law"])
        self.assertTrue(led["report_13_rows"])
        self.assertTrue(led["report_zero_tripwire"])
        self.assertTrue(led["report_tripwire_vacuous"])
        self.assertTrue(led["report_sh4_pass_claim"])
        self.assertFalse(led["ledger_has_pass_flag"])
        self.assertTrue(led["report_fifth_shell_claim"])
        self.assertEqual(led["ledger_omega5_rows"], 0)
        self.assertTrue(led["report_kappa2_six_seven_claim"])
        self.assertEqual(led["ledger_kappa2_contacts_rows"], 0)
        self.assertTrue(led["report_mentions_1431"])

    def test_lattice_shells(self):
        sh = S5.audit()["shells"]
        self.assertEqual(sh["e8"], {"2": 240, "4": 2160, "6": 6720,
                                    "8": 17520, "10": 30240, "12": 60480})
        self.assertTrue(sh["e8_match"])
        self.assertTrue(sh["a2_match"])
        self.assertTrue(sh["a2_dual_match"])
        self.assertEqual(sh["a2_first"], {"4": 6, "12": 6, "16": 6,
                                          "28": 12})
        self.assertEqual(sh["d4"], {"4": 24, "8": 24, "12": 96})
        self.assertTrue(sh["d4_match"])


class TestInstrumentAndPerturbations(unittest.TestCase):

    def test_five_perturbations_refused(self):
        pert = S5.audit()["perturbations"]
        self.assertTrue(pert["repeated_contact_det_zero"])
        self.assertTrue(pert["inconsistent_system_rejected"])
        self.assertTrue(pert["e8_constant_changed_refused"])
        self.assertTrue(pert["ledger_row_flipped_refused"])
        self.assertTrue(pert["even_rank_drop_refused"])
        self.assertTrue(pert["all_refused"])
        self.assertLess(pert["perturbed_rank"], 31)

    def test_no_float_site(self):
        self.assertEqual(exactness.module_float_sites(Path(S5.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool sortie five")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("sortie five: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["files"], 44)
        self.assertEqual(got.figures["det mod p"], 26528)
        self.assertEqual(got.figures["m33 free"], 1)
        self.assertTrue(got.figures["sign obstruction"])
        self.assertEqual(got.figures["ledger rows"], 13)
        self.assertEqual(got.figures["ledger certified"], 0)
        one = tb.run_tool("tool sortie five published")
        self.assertTrue(one.ok, one.text)
        self.assertIn("determinant mod 1000003 is 26528", one.text)
        led = tb.run_tool("tool sortie five ledger")
        self.assertIn("13 rows, 0 certified", led.text)
        refused = tb.run_tool("tool sortie five nope")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool("show the sortie five audit"),
                         "tool sortie five")
        self.assertEqual(tb.phrase_tool("what does the fifth sortie say"),
                         "tool sortie five")
        self.assertEqual(tb.phrase_tool("what is the six contact construction"),
                         "tool sortie five")
        route = tb.phrase_tool("show the sortie five audit")
        self.assertTrue(tb.run_tool(route).ok)


if __name__ == "__main__":
    unittest.main()
