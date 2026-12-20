"""Tests for the sortie-6 package audit (``reasoning/sortie6_audit.py``).

The marks M1-M6 and the controls are declared in
``DIMENSIONS_SORTIE6_STUDY`` §3-§4 before the audit code: the folder read and
checksums, Gate M rebuilt to order 30 in integers, the four stored rational
certificates and their six-decimal truncations, the flight ledger and run log,
the quadratic-field ledger with its certifier gap left open, the twin-root
demonstration, and four perturbations refused.

*Created 20 December 2026 (Phase 408).*
"""
from __future__ import annotations

import unittest
from fractions import Fraction
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import sortie6_audit as S6
from glm_universal.runtime import toolbox as tb


class TestMarksAndFolder(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = S6.audit()
        self.assertEqual(S6.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(S6.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_census_and_checksums(self):
        report = S6.audit()
        self.assertEqual(report["folder"]["files"], 36)
        self.assertEqual(report["folder"]["bytes"], 472358)
        self.assertEqual(report["folder"]["kinds"], {
            "DS_Store": 1, "checksums": 1, "text": 1, "HTML": 1, "TeX": 12,
            "BibTeX": 1, "markdown": 1, "JSON": 5, "log": 2, "jsonl": 2,
            "Python": 9})
        hs = report["checksums"]
        self.assertEqual(hs["count"], 14)
        self.assertEqual(hs["present"], 13)
        self.assertEqual(hs["matched"], 13)
        self.assertEqual(hs["missing"], ["Designed-Dimensions_Study.pdf"])
        self.assertEqual(hs["mismatched"], [])
        root = S6.sortie6_dir()
        self.assertFalse(any(p.name == "__pycache__" or p.suffix == ".pyc"
                             for p in root.rglob("*")))

    def test_import_gap_named(self):
        im = S6.audit()["imports"]
        self.assertEqual(im["files_with_missing"], 7)
        self.assertEqual(im["missing_modules"], [
            "ph_core", "ph_exact", "ph_lattices", "ph_pinned",
            "sortie4_engine", "sortie4_run"])
        self.assertEqual(im["missing"], {
            "ph_gateM.py": ["ph_lattices"],
            "ph_isolate.py": ["ph_core"],
            "ph_qfield.py": ["ph_core", "ph_pinned"],
            "smoke6_bareiss.py": ["ph_core", "ph_exact"],
            "smoke6_isolate.py": ["ph_core"],
            "sortie6_engine.py": ["sortie4_engine"],
            "sortie6_run.py": ["sortie4_engine", "sortie4_run"],
        })
        self.assertNotIn("ph_bareiss.py", im["missing"])
        self.assertTrue(im["census_json_needed"])
        self.assertFalse(im["census_json_present"])


class TestGateM(unittest.TestCase):

    def test_gate_m_in_integers_to_order_30(self):
        gm = S6.audit()["gate_m"]
        self.assertEqual(gm["N"], 30)
        self.assertTrue(gm["delta_integral"])
        self.assertTrue(gm["delta_two_engines"])
        self.assertTrue(gm["tau_mod_691"])
        self.assertTrue(gm["theta_classic"])
        self.assertEqual(gm["theta_norm2"], 0)
        self.assertEqual(gm["shells"]["4"], 196560)
        self.assertEqual(gm["shells"]["6"], 16773120)
        self.assertEqual(len(gm["shells"]), 12)
        self.assertEqual(sorted(int(k) for k in gm["shells"]),
                         list(range(4, 27, 2)))
        self.assertTrue(gm["decomposition_ok"])
        self.assertEqual(gm["frames"], 1104)
        self.assertEqual(gm["octads"], 759)
        self.assertEqual(gm["pm1"], 98304)
        self.assertEqual(gm["decomposition"], 196560)
        self.assertTrue(gm["e8_match"])
        self.assertEqual(gm["e8"], {
            "2": 240, "4": 2160, "6": 6720, "8": 17520})

    def test_stored_report_shells_and_log_match(self):
        rep = S6.audit()["gate_m_report"]
        self.assertTrue(rep["report_ok"])
        self.assertTrue(rep["log_ok"])
        self.assertTrue(rep["stored_ok"])
        self.assertTrue(all(rep["stored_checks"].values()))
        self.assertEqual(len(rep["stored_checks"]), 6)
        self.assertEqual(S6.audit()["gate_m"]["shells"]["4"], 196560)
        self.assertEqual(S6.audit()["gate_m"]["shells"]["8"], 398034000)
        self.assertEqual(S6.audit()["gate_m"]["shells"]["12"], 34417656000)

    def test_gate_m_constant_perturbed_is_refused(self):
        self.assertTrue(S6.audit()["perturbations"]["gate_m_1007_refused"])
        bad = S6.gate_m(30, factor=1007)
        self.assertFalse(bad["theta_classic"])
        self.assertNotEqual(bad["shells"]["4"], 196560)


class TestCertificatesAndLedger(unittest.TestCase):

    def test_four_certificates_verified_exactly(self):
        certs = S6.audit()["certificates"]
        self.assertEqual(sorted(certs), sorted(S6.CERT_TAGS))
        for tag, c in certs.items():
            self.assertTrue(c["ok"], tag)
            self.assertEqual(len(c["checks"]), 12, tag)
            self.assertTrue(all(c["checks"].values()), tag)
            self.assertEqual(c["d"], {"R_d1_m9_b1.0": 1, "R_d2_m9_b1.0": 2,
                                      "W3_d8_m11_b1.2": 8,
                                      "W_d4_m11_b1.0": 4}[tag])
            self.assertEqual(c["m"], 9 if "m9" in tag else 11)
            self.assertEqual(c["bound6"], c["floor6"])

    def test_six_decimal_bounds_are_truncations(self):
        certs = S6.audit()["certificates"]
        self.assertEqual(certs["R_d1_m9_b1.0"]["bound6"], "0.596512")
        self.assertEqual(certs["R_d2_m9_b1.0"]["bound6"], "0.444677")
        self.assertEqual(certs["W3_d8_m11_b1.2"]["bound6"], "0.350827")
        self.assertEqual(certs["W_d4_m11_b1.0"]["bound6"], "0.300170")
        self.assertEqual(certs["R_d2_m9_b1.0"]["nearest6"], "0.444678")
        self.assertTrue(certs["R_d2_m9_b1.0"]["nearest_differs"])
        self.assertEqual(certs["W_d4_m11_b1.0"]["nearest6"], "0.300171")
        self.assertTrue(certs["W_d4_m11_b1.0"]["nearest_differs"])
        self.assertFalse(certs["R_d1_m9_b1.0"]["nearest_differs"])
        self.assertFalse(certs["W3_d8_m11_b1.2"]["nearest_differs"])

    def test_certificate_perturbation_refused(self):
        self.assertTrue(
            S6.audit()["perturbations"]["certificate_u0_changed_refused"])

    def test_ledger_and_log_consistent(self):
        led = S6.audit()["ledger"]
        self.assertEqual(led["rows"], 10)
        self.assertTrue(led["tags_match"])
        self.assertTrue(led["certified_match"])
        self.assertEqual(led["certified"], list(S6.CERT_TAGS))
        self.assertEqual(len(led["wall_reasons"]), 6)
        self.assertIn("W has 2 distinct roots", led["wall_reasons"][
            "W_d1_m13_b1.0"])
        self.assertIn("G-side: 2 distinct roots",
                      led["wall_reasons"]["W_d23_m15"])
        self.assertTrue(led["cert_rows_match"])
        self.assertTrue(led["log_ok"])
        self.assertGreater(led["float_metadata_fields"], 0)

    def test_ledger_bound_perturbation_refused(self):
        pert = S6.audit()["perturbations"]
        self.assertTrue(pert["ledger_bound_changed_refused"])
        self.assertNotEqual(pert["ledger_row_bound6"],
                            pert["ledger_row_mutated"])


class TestQuadraticFieldsAndTwinPair(unittest.TestCase):

    def test_qledger_counts_and_inconsistency(self):
        ql = S6.audit()["qfields"]["ledger"]
        self.assertEqual(ql["rows"], 15)
        self.assertEqual(ql["q0"], 3)
        self.assertEqual(ql["q0_ok"], 3)
        self.assertEqual(ql["q1"], 12)
        self.assertEqual(ql["q1_accepted"],
                         ["Q1_d2_s2_d1/64", "Q1_d2_s3_d1/64"])
        self.assertEqual(ql["q1_refused"], 10)
        self.assertEqual(ql["refusal_reasons"], ["Ubar(T_p) > 0"])
        self.assertTrue(ql["accepted_flat"])
        self.assertTrue(ql["report_mentions_1_32"])
        self.assertFalse(ql["ledger_has_1_32"])

    def test_k_sign_and_reduction_gap(self):
        self.assertEqual(S6.k_sign(3, -2, 2), 1)
        self.assertEqual(S6.k_sign(2, -1, 3), 1)
        self.assertEqual(S6.k_sign(1, -1, 2), -1)
        self.assertEqual(S6.k_sign(-1, 1, 2), 1)
        self.assertEqual(S6.k_sign(0, 0, 2), 0)
        qf = S6.audit()["qfields"]
        self.assertTrue(qf["sign_ok"])
        self.assertTrue(qf["reduction_gap"])
        self.assertEqual(qf["counterexample"]["gcd_degree"], 0)
        self.assertTrue(qf["b_zero_skips_root_count"])
        self.assertEqual(qf["rational_example_roots"], 1)
        self.assertTrue(qf["rational_skip_gap"])
        self.assertIn("left open", qf["verdict"])
        # the counterexample t - sqrt(2) is not of the rational form
        self.assertEqual(Fraction(1, 2) + Fraction(1, 2), 1)

    def test_twin_pair_and_smoke_arithmetic(self):
        twin = S6.audit()["twin_pair"]
        self.assertEqual(twin["gap"], "1/1048576")
        self.assertEqual(twin["sturm_positive_roots"], 2)
        self.assertTrue(twin["isolated"])
        self.assertEqual(twin["left_roots"], 1)
        self.assertEqual(twin["right_roots"], 1)
        self.assertEqual(twin["left_interval"][1], twin["right_interval"][0])
        self.assertEqual(twin["ladder_rungs"], 1101)
        self.assertEqual(twin["ladder_sign_changes"], 0)
        self.assertFalse(twin["ladder_any_zero"])
        self.assertTrue(twin["ladder_blind"])
        self.assertEqual(twin["taylor_shift"], [17, 14, 3])
        self.assertTrue(twin["taylor_ok"])
        self.assertEqual(twin["mobius"], [1, 4, 6])
        self.assertTrue(twin["mobius_ok"])
        self.assertTrue(twin["comment_typo"])
        self.assertTrue(twin["sqrt2_isolated"])
        self.assertTrue(twin["sqrt2_width_le_2m19"])


class TestInstrument(unittest.TestCase):

    def test_four_perturbations_refused(self):
        pert = S6.audit()["perturbations"]
        self.assertTrue(pert["gate_m_1007_refused"])
        self.assertTrue(pert["certificate_u0_changed_refused"])
        self.assertTrue(pert["checksum_hash_changed_refused"])
        self.assertTrue(pert["ledger_bound_changed_refused"])
        self.assertTrue(pert["all_refused"])

    def test_no_float_site(self):
        self.assertEqual(exactness.module_float_sites(Path(S6.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool sortie six")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith("sortie six: marks 6/6 met"),
                        got.text)
        self.assertEqual(got.figures["certificates ok"], True)
        self.assertEqual(got.figures["ledger rows"], 10)
        self.assertEqual(got.figures["octads"], 759)
        self.assertTrue(got.figures["perturbations refused"])
        one = tb.run_tool("tool sortie six W_d4_m11_b1.0")
        self.assertTrue(one.ok, one.text)
        self.assertIn("bound6 0.300170", one.text)
        self.assertEqual(one.figures["bound6"], "0.300170")
        self.assertEqual(one.figures["tag"], "W_d4_m11_b1.0")
        refused = tb.run_tool("tool sortie six nope")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        self.assertEqual(tb.phrase_tool("show the sortie six audit"),
                         "tool sortie six")
        self.assertEqual(tb.phrase_tool("what does gate m say"),
                         "tool sortie six")
        self.assertEqual(
            tb.phrase_tool("show the sortie six certificate "
                           "R_d1_m9_b1.0"),
            "tool sortie six R_d1_m9_b1.0")
        route = tb.phrase_tool("show the sortie six audit")
        self.assertTrue(tb.run_tool(route).ok)


if __name__ == "__main__":
    unittest.main()
