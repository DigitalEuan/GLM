"""Tests for the third-sortie package audit (``reasoning/sortie3_audit.py``).

The marks M1-M6 and the controls are declared in
``DIMENSIONS_SORTIE3_STUDY`` §3-§4 before the audit code: the folder and
checksums, the five sortie-3 modules against nine carried files, W2 source
claims, the 24 stored certificates and two extra ledger bodies with the
R_d3_m11 tag collision, the 76-row ledger and report claims, the 17-row
frontier table and stale comparison table, the logs and carried report, and
five refused perturbations.

*Created 20 December 2026 (Phase 411).*
"""
from __future__ import annotations

import unittest
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import sortie3_audit as S3
from glm_universal.runtime import toolbox as tb


class TestMarksFolderAndSource(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = S3.audit()
        self.assertEqual(S3.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(S3.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_census_manifest_checksums_and_cross_folder(self):
        report = S3.audit()
        self.assertEqual(report["folder"]["files"], 74)
        self.assertEqual(report["folder"]["bytes"], 946346)
        self.assertEqual(report["folder"]["kinds"], {
            "BibTeX": 1, "DS_Store": 1, "JSON": 29, "Python": 14,
            "TeX": 12, "csv": 2, "jsonl": 1, "log": 8, "markdown": 2,
            "sha256": 1, "text": 3})
        man = report["manifest"]
        self.assertEqual(man["entries"], 72)
        self.assertEqual(man["present"], 71)
        self.assertFalse(man["duplicates"])
        self.assertEqual(man["absent"], ["Designed-Dimensions_Study.pdf"])
        self.assertEqual(man["extra"], [
            ".DS_Store", "CHECKSUMS.sha256", "README.txt"])
        self.assertTrue(man["manifest_itself_listed"])
        chk = report["checksums"]
        self.assertEqual(chk["entries"], 71)
        self.assertEqual(chk["present"], 70)
        self.assertEqual(chk["matched"], 70)
        self.assertEqual(chk["stale"], [])
        self.assertEqual(chk["absent"], ["Designed-Dimensions_Study.pdf"])
        self.assertEqual(chk["extra"], [
            ".DS_Store", "CHECKSUMS.sha256", "MANIFEST.txt", "README.txt"])
        self.assertTrue(chk["all_full_sha256"])
        src = report["source"]
        self.assertEqual(src["python_files"], 14)
        self.assertEqual(src["sortie3_count"], 5)
        self.assertEqual(src["carried_count"], 9)
        self.assertTrue(src["roles_complete"])
        self.assertEqual(src["sortie3_files"], sorted(S3.SORTIE3_FILES))
        self.assertEqual(src["carried_files"], sorted(S3.CARRIED_FILES))
        cross = report["cross_folder"]
        self.assertTrue(cross["all_identical"])
        self.assertEqual(sorted(cross["identical"]), [
            "SORTIE3_REPORT.md", "gate_report.md",
            "sortie3_frontier_table.csv", "sortie3_ledger.jsonl"])
        self.assertFalse(cross["fourth_certs_sortie3_present"])
        self.assertTrue(cross["supplies_missing_certs"])
        root = S3.sortie3_dir()
        self.assertFalse(any(p.name == "__pycache__" or p.suffix == ".pyc"
                             for p in root.rglob("*")))

    def test_source_scan_and_w2_claims(self):
        src = S3.audit()["source"]
        self.assertEqual(src["totals"], {
            "float_literals": 268, "float_calls": 98, "clock_calls": 41,
            "math_calls": 26, "math_pi": 0, "hash_sites": 0,
            "random_sites": 2})
        self.assertEqual(src["total_sites"], 435)
        self.assertEqual(src["float_free_files"], 14)
        self.assertEqual(src["blocked_count"], 6)
        self.assertEqual(src["third_party_count"], 6)
        self.assertEqual(len(src["numpy_files"]), 4)
        self.assertEqual(len(src["scipy_files"]), 4)
        self.assertEqual(len(src["mpmath_files"]), 4)
        self.assertEqual(len(src["sympy_files"]), 1)
        self.assertEqual(src["gmpy2_files"], [])
        self.assertEqual(src["flint_files"], [])
        self.assertTrue(src["ph_conic_logic_ok"])
        self.assertTrue(all(src["ph_conic_logic"].values()))
        self.assertTrue(src["doc_claim_gmpy2"])
        self.assertTrue(src["report_claim_gmpy2"])
        self.assertTrue(src["claim_unsupported"])
        self.assertFalse(src["mpmath_in_ph_conic"])
        self.assertEqual(src["cert_count"], 24)
        self.assertEqual(src["certs_with_dyadic_denominators"], 0)
        self.assertEqual(src["tp_dyadic"], 0)
        self.assertEqual(src["v0_dyadic"], 0)
        self.assertEqual(src["coeff_dyadic"], 0)
        self.assertTrue(src["dyadic_claim_qualified"])


class TestCertificatesLedgerAndTables(unittest.TestCase):

    def test_twenty_four_exact_certificates_and_extra_bodies(self):
        certs = S3.audit()["certificates"]
        self.assertEqual(certs["count"], 24)
        self.assertTrue(certs["all_ok"])
        self.assertTrue(certs["all_odd_degree"])
        self.assertTrue(certs["all_lc_parity"])
        self.assertTrue(certs["tag_match"])
        self.assertTrue(certs["all_cert_rows_match"])
        self.assertEqual(certs["ledger_bodies_verified"], 26)
        self.assertEqual(certs["extra_body_rows"], [14, 17])
        self.assertTrue(certs["extra_bodies_ok"])
        self.assertTrue(certs["all_ledger_bodies_verified"])
        self.assertEqual(certs["cert_files_not_best"], ["R_d3_m11_b1.0"])
        for cert in certs["certs"].values():
            self.assertTrue(all(cert["checks"].values()), cert["tag"])
            self.assertEqual(len(cert["checks"]), 9)
        rounds = {t: c["round6"] for t, c in certs["certs"].items()}
        self.assertEqual(rounds["R_d1_m9_b1.0"], "0.593362")
        self.assertEqual(rounds["R_d1_m11_b1.0"], "0.539906")
        self.assertEqual(certs["certs"]["R_d1_m11_b1.0"]["floor6"], "0.539905")
        self.assertEqual(rounds["R_d2_m11_b1.0"], "0.363743")
        self.assertEqual(rounds["R_d3_m11_b1.0"], "0.301443")
        self.assertEqual(rounds["R_d4_m11_b1.0"], "0.297433")
        self.assertEqual(rounds["W3_d8_m11_b1.2"], "0.271338")
        self.assertEqual(rounds["H2_d23_w3_m13"], "1431.935029")
        col = certs["cert_file_collision"]
        self.assertEqual(col["rows"], [14, 17, 20])
        self.assertEqual(col["rounds"], ["0.333777", "0.271386", "0.301443"])
        self.assertEqual(col["best_row"], 17)
        self.assertEqual(col["best_round"], "0.271386")
        self.assertEqual(col["cert_row"], 20)
        self.assertEqual(col["cert_round"], "0.301443")
        self.assertFalse(col["cert_file_is_best"])
        self.assertTrue(col["best_body_verified"])
        self.assertTrue(col["all_rows_verified"])
        self.assertTrue(col["ledger_only_best"])

    def test_ledger_counts_and_report_claims(self):
        led = S3.audit()["ledger"]
        s = led["summary"]
        self.assertEqual(s["rows"], 76)
        self.assertEqual(s["ok_count"], 26)
        self.assertEqual(s["failed_count"], 50)
        self.assertEqual(s["distinct_count"], 70)
        self.assertEqual(s["distinct_ok_tags"], 24)
        self.assertEqual(s["duplicate_tags"], [
            "R_d3_m11_b1.0", "R_d3_m15_b1.0", "R_d3_m19_b1.0"])
        self.assertEqual(s["duplicate_ok_tags"], {"R_d3_m11_b1.0": 3})
        self.assertEqual(s["duplicates"], 6)
        self.assertEqual(s["stages"], {"F": 17, "H": 14, "PAR": 3, "R": 42})
        self.assertEqual(s["ok_stages"], {"F": 6, "H": 1, "R": 19})
        self.assertEqual(s["ok_engines"], {"refined": 13, "sortie2": 13})
        self.assertEqual(s["ok_refined"], {"False": 4, "None": 9, "True": 13})
        self.assertEqual(s["time_total"], "4411/5")
        self.assertEqual(s["tripwire_fields"], 26)
        self.assertEqual(s["tripwire_ok"], 26)
        self.assertEqual(s["tripwire_violations"], 0)
        self.assertEqual(s["failed_with_tripwire"], 0)
        self.assertTrue(led["tripwire_claim_limited"])
        self.assertEqual(led["reason_categories"], {
            "G-side 1 root": 18, "G-side 2 roots": 6,
            "G-side 3 roots": 3, "W 2 roots": 4,
            "pass-1 LP infeasible": 1, "pass-2 LP infeasible": 15,
            "pass-2 LP model error": 2, "structure inconsistent": 1})
        self.assertEqual(len(led["parity_rows"]), 3)
        self.assertEqual([r["m"] for r in led["parity_rows"]], [28, 26, 22])
        self.assertEqual(led["parity_named_in_reasons"], 0)
        self.assertTrue(led["parity_claim"])
        self.assertTrue(led["report_parity_claim_refused"])
        self.assertTrue(led["parity_law_holds_on_certificates"])
        self.assertTrue(led["report_headlines_ok"])
        self.assertTrue(led["d3_headline_from_ledger_only"])
        self.assertEqual(led["headlines"]["d3_m11"]["evidence"],
                         "ledger_best_only")
        self.assertTrue(all(h["ok"] for h in led["headlines"].values()))
        self.assertEqual({k: v["computed_gain"]
                          for k, v in led["gain_rows"].items()}, {
            "d1_m9": "1.5%", "d1_m11": "5.4%",
            "d3_m11": "30.8%", "d4_m11": "11.7%"})
        self.assertTrue(all(v["ok"] for v in led["gain_rows"].values()))
        self.assertTrue(led["d2_gain_ok"])
        self.assertTrue(led["gain_table_ok"])
        self.assertTrue(led["plan_claim"])
        self.assertEqual(led["plan_ledger_gap"], 4)
        self.assertTrue(led["wall_consistent"])
        self.assertTrue(led["no_ok_m_21_plus"])

    def test_tables_logs_and_carried_report(self):
        tab = S3.audit()["tables"]
        fr = tab["frontier"]
        self.assertEqual(fr["row_count"], 17)
        self.assertTrue(fr["matches_evidence"])
        self.assertEqual(fr["not_matching_cert_file"], ["R_d3_m11_b1.0"])
        self.assertTrue(fr["anchors_ok"])
        self.assertTrue(fr["engine_ok"])
        self.assertTrue(fr["exact_vertex_ok"])
        d3 = [r for r in fr["rows"] if r["tag"] == "R_d3_m11_b1.0"][0]
        self.assertEqual(d3["certified_center_bound"], "0.271386")
        self.assertEqual(d3["published_ce_2003"], "0.18616")
        self.assertEqual(d3["engine"], "refined")
        self.assertEqual(d3["exact_vertex"], "True")
        cmp_ = tab["comparison"]
        self.assertEqual(cmp_["row_count"], 6)
        self.assertEqual(cmp_["certified"], 5)
        self.assertEqual(cmp_["no_cert"], 1)
        self.assertTrue(cmp_["status_ok"])
        self.assertTrue(cmp_["is_stale"])
        self.assertTrue(all(cmp_["stale_checks"].values()))
        anc = tab["anchors"]
        self.assertTrue(anc["readme_anchors_ok"])
        self.assertTrue(anc["readme_tripwire_claim"])
        self.assertTrue(anc["report_anchors_ok"])
        self.assertTrue(anc["report_corrected_claim"])
        self.assertTrue(anc["report_stale_diagnosis_ok"])
        gs = tab["gate_smoke"]
        self.assertEqual(gs["round6"], "28.515043")
        self.assertEqual(gs["floor6"], "28.515043")
        self.assertTrue(gs["ok"])
        self.assertTrue(gs["tripwire_ok"])
        self.assertTrue(gs["above_achieved"])
        self.assertTrue(tab["orchestrator"]["all_true"])
        self.assertEqual(tab["orchestrator"]["count"], 6)
        fl = tab["frontier_log"]
        self.assertEqual(fl["lines"], 7)
        self.assertTrue(fl["header_only"])
        self.assertTrue(fl["stale_header"])
        self.assertTrue(fl["says_25_40"])
        self.assertTrue(fl["report_9_28"])
        self.assertTrue(tab["gate_report"]["second_sortie"])
        self.assertFalse(tab["gate_report"]["mentions_sortie3"])
        cr = tab["certification_report"]
        self.assertEqual(cr["pass"], 60)
        self.assertEqual(cr["fail"], 0)
        self.assertTrue(cr["summary_ok"])
        self.assertTrue(cr["golay"])
        self.assertFalse(cr["mentions_sortie"])
        self.assertTrue(cr["ok"])

    def test_five_perturbations_refused(self):
        pert = S3.audit()["perturbations"]
        for key in ("U_changed_refused", "V_changed_refused",
                    "bound_square_changed_refused", "nomega_changed_refused",
                    "frontier_value_changed_refused", "all_refused"):
            self.assertTrue(pert[key], key)

    def test_no_float_site(self):
        self.assertEqual(
            exactness.module_float_sites(Path(S3.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool sortie three")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("sortie three: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["files"], 74)
        self.assertEqual(got.figures["manifest present"], 71)
        self.assertEqual(got.figures["checksums matched"], 70)
        self.assertEqual(got.figures["certs ok"], 24)
        self.assertEqual(got.figures["ledger bodies"], 26)
        self.assertEqual(got.figures["ledger rows"], 76)
        self.assertEqual(got.figures["ledger certified"], 26)
        self.assertEqual(got.figures["time total"], "4411/5")
        self.assertEqual(got.figures["frontier rows"], 17)
        self.assertEqual(got.figures["gate smoke"], "28.515043")
        self.assertEqual(got.figures["float sites"], 435)
        self.assertTrue(got.figures["perturbations refused"])
        cr = tb.run_tool("tool sortie three certs")
        self.assertTrue(cr.ok, cr.text)
        self.assertIn("0.301443", cr.text)
        self.assertIn("0.271386", cr.text)
        ld = tb.run_tool("tool sortie three ledger")
        self.assertTrue(ld.ok, ld.text)
        self.assertIn("76 rows, 26 ok", ld.text)
        tb_ = tb.run_tool("tool sortie three tables")
        self.assertTrue(tb_.ok, tb_.text)
        self.assertIn("stale True", tb_.text)
        src = tb.run_tool("tool sortie three source")
        self.assertTrue(src.ok, src.text)
        self.assertIn("gmpy2 imports []", src.text)
        man = tb.run_tool("tool sortie three manifest")
        self.assertTrue(man.ok, man.text)
        self.assertIn("71 present", man.text)
        refused = tb.run_tool("tool sortie three nope")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool("show the sortie three audit"),
                         "tool sortie three")
        self.assertEqual(tb.phrase_tool("what does the third sortie say"),
                         "tool sortie three")
        self.assertEqual(tb.phrase_tool("what is the conic rung"),
                         "tool sortie three")
        self.assertTrue(tb.run_tool(
            tb.phrase_tool("show the sortie three audit")).ok)


if __name__ == "__main__":
    unittest.main()
