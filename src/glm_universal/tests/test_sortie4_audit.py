"""Tests for the fourth-sortie folder audit (``reasoning/sortie4_audit.py``).

The marks M1-M6 and the controls are declared in
``DIMENSIONS_SORTIE4_STUDY`` §3-§4 before the audit code: the folder and the
49-entry manifest, the eight sortie-4 modules against fourteen carried shells,
the exact interval and simplex controls with the doctrine scan, the six
stored rational certificates, the 18-row ledger and gates, the Golay
exhaustive audit, and five refused perturbations.

*Created 20 December 2026 (Phase 410).*
"""
from __future__ import annotations

import unittest
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import sortie4_audit as S4
from glm_universal.runtime import toolbox as tb


class TestMarksFolderAndSource(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = S4.audit()
        self.assertEqual(S4.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(S4.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_census_manifest_and_roles(self):
        report = S4.audit()
        self.assertEqual(report["folder"]["files"], 53)
        self.assertEqual(report["folder"]["bytes"], 1220755)
        self.assertEqual(report["folder"]["kinds"], {
            "BibTeX": 1, "DS_Store": 1, "HTML": 1, "JSON": 8, "Python": 22,
            "TeX": 12, "csv": 1, "jsonl": 2, "markdown": 4, "text": 1})
        man = report["manifest"]
        self.assertEqual(man["entries"], 49)
        self.assertEqual(man["present"], 48)
        self.assertEqual(man["matched"], 48)
        self.assertEqual(man["stale"], [])
        self.assertEqual(man["absent"], ["Designed-Dimensions_Study.pdf"])
        self.assertEqual(man["extra"], [
            ".DS_Store", "MANIFEST.txt",
            "phantom-hunt/src/diag_sortie4.py",
            "phantom-hunt/src/sortie4_pinned.py",
            "phantom-hunt/worklog.md"])
        self.assertTrue(man["report_present"])
        self.assertTrue(man["ledger_present"])
        src = report["source"]
        self.assertEqual(src["python_files"], 22)
        self.assertEqual(src["sortie4_count"], 8)
        self.assertEqual(src["carried_count"], 14)
        self.assertTrue(src["roles_complete"])
        self.assertEqual(src["sortie4_files"], sorted(S4.SORTIE4_FILES))
        self.assertEqual(src["carried_files"], sorted(S4.CARRIED_FILES))
        self.assertEqual(src["worklog_tasks"], 10)
        self.assertEqual(src["worklog_mentions_sortie4"], 0)
        self.assertTrue(src["worklog_mentions_22_certified"])
        self.assertTrue(src["worklog_mentions_72_jobs"])
        root = S4.sortie4_dir()
        self.assertFalse(any(p.name == "__pycache__" or p.suffix == ".pyc"
                             for p in root.rglob("*")))

    def test_source_doctrine_scan_and_report_formula(self):
        src = S4.audit()["source"]
        self.assertEqual(src["totals"], {
            "float_literals": 306, "float_calls": 135, "clock_calls": 56,
            "math_calls": 36, "math_pi": 0, "hash_sites": 0,
            "random_sites": 2})
        self.assertEqual(src["float_free_doctrine_files"], 21)
        self.assertEqual(
            [p.rsplit("/", 1)[-1] for p in src["core_float_files"]],
            ["ph_exact.py", "ph_gates.py", "sortie4_engine.py",
             "sortie4_run.py"])
        self.assertEqual(src["blocked_count"], 9)
        self.assertTrue(src["golay_uses_numpy"])
        self.assertTrue(src["golay_float_free"])
        self.assertTrue(src["doctrine_in_report"])
        self.assertTrue(src["report_pi_formula_claim"])
        self.assertTrue(src["gate_cprime_uses_pi_interval"])
        self.assertFalse(src["gate_cprime_uses_small_pi"])
        self.assertTrue(src["ph_exact_pi_doc_machin"])
        self.assertFalse(src["report_pi_formula_matches_source"])
        self.assertTrue(src["modcross_ignores_recon"])


class TestCoreCertificatesAndLedger(unittest.TestCase):

    def test_exact_core_controls(self):
        c = S4.audit()["core"]
        inter = c["intervals"]
        self.assertTrue(inter["all_inside"])
        self.assertTrue(inter["smoke"]["all"])
        self.assertEqual(inter["sqrt6_2"], "1.414213")
        lp = c["lp"]
        self.assertTrue(lp["all_ok"])
        self.assertEqual(lp["segment"]["objective"], "-4")
        self.assertEqual(lp["segment"]["maximizers"], [["1", "3"], ["3", "1"]])
        self.assertEqual(lp["unbounded"]["ray"], ["1", "0"])
        self.assertEqual(lp["equality_pair"]["vertex"], ["7", "-5"])
        self.assertEqual(lp["equality_pair"]["objective"], "-5")
        self.assertEqual(c["cuts"]["count"], 3)
        self.assertEqual(c["cuts"]["cuts"], ["1", "2", "3"])
        self.assertTrue(c["cuts"]["all_in_band"])
        mod = c["mod"]
        self.assertTrue(mod["solve_ok"])
        self.assertEqual(mod["solution_mod_10007"], [6930, 5388])
        self.assertTrue(mod["recon_2_ok"])
        self.assertTrue(mod["recon_all_zero"])
        self.assertEqual(len(mod["ledger_modcross"]), 6)
        self.assertTrue(all(m["recon_matches"] == 0
                            and m["exact_rows_ok"] and m["primes"] == 3
                            for m in mod["ledger_modcross"]))

    def test_six_exact_certificates_bounds_and_anchors(self):
        certs = S4.audit()["certificates"]
        self.assertTrue(certs["all_ok"])
        self.assertEqual(sorted(certs["certs"]), sorted(S4.CERT_TAGS))
        self.assertEqual({t: v["bound6"] for t, v in certs["certs"].items()}, {
            "H3_d23_m13": "32.362625",
            "R_d1_m11_b1.0": "0.538432",
            "R_d1_m9_b1.0": "0.596512",
            "R_d2_m9_b1.0": "0.444679",
            "R_d4_m9_b1.0": "0.375418",
            "W3_d8_m11_b1.2": "0.350827"})
        for cert in certs["certs"].values():
            self.assertTrue(all(cert["checks"].values()))
            self.assertEqual(cert["bound6"], cert["floor6"])
        self.assertTrue(certs["report_bounds_match"])
        self.assertTrue(certs["ledger_bounds_match"])
        self.assertEqual(certs["tighter_than_sortie3"], ["R_d1_m11_b1.0"])
        self.assertEqual(certs["looser_than_sortie3"], [
            "R_d1_m9_b1.0", "R_d2_m9_b1.0", "R_d4_m9_b1.0",
            "W3_d8_m11_b1.2"])
        self.assertTrue(certs["h3_anchor"]["ok"])
        self.assertEqual(certs["h3_anchor"]["contact_count"], 3)
        self.assertEqual(sorted(certs["shared_with_sortie6"]), [
            "R_d1_m9_b1.0", "R_d2_m9_b1.0", "W3_d8_m11_b1.2"])
        self.assertTrue(certs["shared_all_differ"])
        shared = certs["shared_with_sortie6"]
        self.assertEqual(shared["R_d2_m9_b1.0"]["bound4"], "0.444679")
        self.assertEqual(shared["R_d2_m9_b1.0"]["bound6"], "0.444677")
        self.assertIn("bound6", shared["R_d2_m9_b1.0"]["differing_fields"])

    def test_ledger_gates_report_walls_and_carried_sortie3(self):
        led = S4.audit()["ledger"]
        s = led["summary"]
        self.assertEqual(s["rows"], 18)
        self.assertEqual(s["ok_count"], 6)
        self.assertEqual(s["failed_count"], 12)
        self.assertEqual(s["distinct_count"], 15)
        self.assertEqual(s["duplicates"], 3)
        self.assertEqual(s["duplicate_tags"], [
            "R_d1_m15_b1.0", "R_d1_m17_b1.0", "R_d4_m9_b1.0"])
        self.assertTrue(s["certified_match"])
        self.assertEqual(s["time_total"], "15692/5")
        self.assertEqual(s["tripwire_fields"], 0)
        self.assertEqual(led["failure_reasons"], {
            "G-side: 2 distinct roots of G in (T, oo)": 1,
            "W has 2 distinct roots in (0, oo)": 1,
            "pass-1 simplex budget": 9,
            "pass-2 ladder infeasible/budget": 1})
        self.assertEqual(led["gate_cprime_true"], [
            "R_d1_m11_b1.0", "R_d2_m9_b1.0", "R_d4_m9_b1.0",
            "W3_d8_m11_b1.2"])
        self.assertEqual(led["gate_cprime_false"], ["R_d1_m9_b1.0"])
        self.assertEqual(led["gate_cprime_none"], ["H3_d23_m13"])
        self.assertEqual(led["gate_f_recorded"], [
            "R_d1_m11_b1.0", "R_d2_m9_b1.0", "R_d4_m9_b1.0"])
        self.assertEqual(led["gate_f_missing"], [
            "H3_d23_m13", "R_d1_m9_b1.0", "W3_d8_m11_b1.2"])
        self.assertTrue(led["gate_f_all_negative"])
        self.assertEqual(led["gates"]["R_d1_m9_b1.0"]["gates_error"],
                         "AssertionError('division by zero polynomial')")
        self.assertEqual(led["gates"]["W3_d8_m11_b1.2"]["gates_error"],
                         "OverflowError('integer division result too large for a float')")
        self.assertEqual(led["gates"]["H3_d23_m13"]["gates_error"],
                         "KeyError(23)")
        self.assertEqual(led["report_gate_cprime_pass_mentions"], 4)
        self.assertTrue(led["report_d1_m9_gate_dash"])
        self.assertTrue(led["report_gate_cprime_widths_claim"])
        self.assertFalse(led["gate_cprime_widths_stored"])
        walls = led["report_walls"]
        self.assertTrue(walls["mentions_m19"])
        self.assertEqual(walls["ledger_m19_rows"], 0)
        self.assertTrue(walls["mentions_d2_m11"])
        self.assertEqual(walls["ledger_d2_m11_rows"], 0)
        self.assertEqual(walls["d8_m13_reason"],
                         "W has 2 distinct roots in (0, oo)")
        self.assertFalse(walls["d8_m13_reason_is_dual_pair"])
        s3 = led["sortie3"]
        self.assertEqual(s3["rows"], 76)
        self.assertEqual(s3["ok_rows"], 26)
        self.assertEqual(s3["distinct_ok_tags"], 24)
        self.assertEqual(s3["tripwire_fields"], 26)
        self.assertEqual(s3["tripwire_ok"], 26)
        self.assertEqual(s3["tripwire_violations"], 0)
        self.assertFalse(s3["certs_sortie3_present"])
        self.assertTrue(s3["worklog_mentions_22_certified"])
        self.assertTrue(s3["worklog_mentions_72_jobs"])
        self.assertEqual(s3["ok_stages"], {"F": 6, "H": 1, "R": 19})


class TestGolayInstrumentAndPerturbations(unittest.TestCase):

    def test_golay_exhaustive_audit(self):
        gol = S4.audit()["golay"]
        self.assertEqual(gol["codewords"], 4096)
        self.assertEqual(gol["min_distance"], 8)
        self.assertEqual(gol["weight_enumerator"], {
            0: 1, 4: 0, 8: 759, 12: 2576, 16: 759, 20: 0, 24: 1})
        self.assertTrue(gol["enum_ok"])
        self.assertTrue(gol["systematic"])
        self.assertTrue(gol["generated_ok"])
        self.assertTrue(gol["code_syndromes_zero"])
        self.assertEqual(gol["decodable_cosets"], 2325)
        self.assertEqual(gol["undecodable_cosets"], 1771)
        self.assertEqual(gol["weight_le_counts"], {
            "weight<=1": 24, "weight<=2": 300, "weight<=3": 2324})
        self.assertEqual(gol["weight4_vectors"], 10626)
        self.assertEqual(gol["c24_4"], 10626)
        self.assertEqual(gol["six_way"], [6])
        self.assertTrue(gol["six_way_ok"])
        self.assertTrue(gol["all_syndromes_covered"])
        self.assertEqual(gol["decode_words"], 9523200)
        self.assertEqual(gol["certificate_words"], 7254016)
        self.assertEqual(gol["total_words"], 16777216)
        self.assertEqual(gol["decode_rate"], "2325/4096")
        self.assertEqual(gol["certificate_rate"], "1771/4096")
        self.assertTrue(gol["stored_json_float_rates"])
        self.assertTrue(gol["stored_all_ok"])
        self.assertTrue(gol["ok"])

    def test_five_perturbations_refused(self):
        pert = S4.audit()["perturbations"]
        for key in ("certificate_U_changed_refused",
                    "certificate_omega_changed_refused",
                    "certificate_bound_changed_refused",
                    "ledger_row_flipped_refused",
                    "golay_count_changed_refused", "all_refused"):
            self.assertTrue(pert[key], key)

    def test_no_float_site(self):
        self.assertEqual(exactness.module_float_sites(Path(S4.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool sortie four")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("sortie four: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["files"], 53)
        self.assertEqual(got.figures["manifest matched"], "48/48")
        self.assertEqual(got.figures["certs ok"], 6)
        self.assertEqual(got.figures["ledger rows"], 18)
        self.assertEqual(got.figures["ledger certified"], 6)
        self.assertEqual(got.figures["golay decode"], 9523200)
        self.assertEqual(got.figures["golay ties"], 10626)
        self.assertTrue(got.figures["perturbations refused"])
        core = tb.run_tool("tool sortie four core")
        self.assertTrue(core.ok, core.text)
        self.assertIn("interval sandwiches", core.text)
        certs = tb.run_tool("tool sortie four certs")
        self.assertTrue(certs.ok, certs.text)
        self.assertIn("0.538432", certs.text)
        led = tb.run_tool("tool sortie four ledger")
        self.assertTrue(led.ok, led.text)
        self.assertIn("18 rows, 6 certified", led.text)
        gol = tb.run_tool("tool sortie four golay")
        self.assertTrue(gol.ok, gol.text)
        self.assertIn("2325 decodable", gol.text)
        man = tb.run_tool("tool sortie four manifest")
        self.assertTrue(man.ok, man.text)
        self.assertIn("49 entries", man.text)
        refused = tb.run_tool("tool sortie four nope")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool("show the sortie four audit"),
                         "tool sortie four")
        self.assertEqual(tb.phrase_tool("what does the fourth sortie say"),
                         "tool sortie four")
        self.assertEqual(tb.phrase_tool("what is the all exact engine"),
                         "tool sortie four")
        self.assertTrue(tb.run_tool(
            tb.phrase_tool("show the sortie four audit")).ok)


if __name__ == "__main__":
    unittest.main()
