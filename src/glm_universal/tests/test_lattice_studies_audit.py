"""Tests for the lattice-studies package audit
(``reasoning/lattice_studies_audit.py``).

The marks M1-M6 and the controls are declared in
``DIMENSIONS_LATTICE_STUDIES_STUDY`` §3-§4 before the audit code: the 598-file
census and archive map, the rebuilt ``glm_package`` reference objects, the
static Lean index, the reports and design-track tables, the logs and
experiments, the folder-wide source scan, and five refused perturbations.

*Created 20 December 2026 (Phase 412).*
"""
from __future__ import annotations

import unittest
from pathlib import Path

from glm_universal.reasoning import exactness
from glm_universal.reasoning import lattice_studies_audit as LS
from glm_universal.runtime import toolbox as tb


class TestMarksFolderAndArchive(unittest.TestCase):

    def test_marks_declared_before_the_figures(self):
        report = LS.audit()
        self.assertEqual(LS.MARKS, ("M1", "M2", "M3", "M4", "M5", "M6"))
        self.assertEqual(report["marks"]["declared"], list(LS.MARKS))
        self.assertEqual(report["marks"]["count"], 6)
        self.assertEqual(report["marks"]["met_count"], 6)
        self.assertEqual(report["marks"]["missed"], [])

    def test_folder_census_duplicates_and_archive(self):
        report = LS.audit()
        folder = report["folder"]
        self.assertEqual(folder["files"], 598)
        self.assertEqual(folder["bytes"], 11707829)
        self.assertTrue(folder["no_pycache"])
        self.assertEqual(folder["top_areas"], {
            "RequestProject": 23, "experiments": 90, "glm_package": 4,
            "reports": 8, "root": 5, "source_material": 468})
        self.assertEqual(folder["kinds"]["Python"], 115)
        self.assertEqual(folder["kinds"]["JSON"], 197)
        self.assertEqual(folder["kinds"]["Lean"], 22)
        self.assertEqual(folder["kinds"]["C"], 7)
        self.assertEqual(folder["kinds"]["none"], 5)
        self.assertEqual(folder["kinds"]["log"], 59)
        self.assertEqual(folder["kinds"]["out"], 10)
        dup = report["duplicates"]
        self.assertEqual(dup["distinct_hashes"], 461)
        self.assertEqual(dup["duplicate_groups"], 84)
        self.assertEqual(dup["duplicate_extra_files"], 137)
        self.assertEqual(dup["group_size_counts"], {
            "1": 377, "2": 52, "3": 18, "4": 7, "5": 7})
        self.assertEqual(dup["largest_group"], 5)
        arch = report["archive"]
        self.assertTrue(arch["packing_all_match"])
        self.assertEqual(arch["packing_total_nested"], 228)
        for key, n in (("phantom-hunt-certrep", 25),
                       ("sortie3-package", 73), ("sortie4-package", 52),
                       ("sortie5-package", 43), ("sortie6-package", 35)):
            item = arch["packing"][key]
            self.assertEqual(item["nested_files"], n)
            self.assertEqual(item["top_files"], n + 1)
            self.assertEqual(item["matched"], n)
            self.assertEqual(item["missing_in_nested"], [".DS_Store"])
            self.assertEqual(item["extra_in_nested"], [])
        design = arch["design_track"]
        self.assertTrue(design["ok"])
        self.assertEqual(design["nested_files"], 33)
        self.assertEqual(design["top_files"], 23)
        self.assertEqual(design["common_same"], 21)
        self.assertEqual(design["nested_only_count"], 12)
        self.assertEqual(design["top_only_count"], 2)
        paper = arch["paper"]
        self.assertTrue(paper["ok"])
        self.assertEqual(paper["consolidated_nested"], 198)
        self.assertEqual(paper["consolidated_top"], 199)
        self.assertEqual(paper["consolidated_matched"], 198)
        self.assertEqual(paper["top_only"], [".DS_Store"])
        self.assertEqual(paper["supplementary_files"], 7)
        self.assertEqual(paper["total_files"], 205)
        self.assertTrue(arch["docs"]["study_overview_identical_top"])
        self.assertTrue(arch["docs"]["hpskl_present"])
        self.assertEqual(arch["source_material"],
                         {"files": 468, "bytes": 10696428})
        root = LS.lattice_studies_dir()
        self.assertFalse(any(p.name == "__pycache__" or p.suffix == ".pyc"
                             for p in root.rglob("*")))


class TestGlmSubstrateLeanAndTables(unittest.TestCase):

    def test_glm_reference_rebuilt_exactly(self):
        glm = LS.audit()["glm"]
        self.assertTrue(glm["ok"])
        const = glm["constants"]
        self.assertEqual(const["N"], 24)
        self.assertEqual(const["K"], 12)
        self.assertEqual(const["GEN_POLY"], 2787)
        self.assertEqual(len(const["TAG_MASKS"]), 7)
        chk = glm["checks"]
        self.assertEqual(chk["codewords"], 4096)
        self.assertEqual(chk["weight_enumerator"], {
            "0": 1, "8": 759, "12": 2576, "16": 759, "24": 1})
        self.assertEqual(chk["leader_census"], [1, 24, 276, 2024, 1771])
        self.assertEqual(chk["low_weight_masks"], 12951)
        self.assertEqual(chk["syndromes_covered"], 4096)
        self.assertEqual(chk["leader_checksum"], 539488205)
        self.assertEqual(chk["code_checksum"], 35560637)
        self.assertTrue(chk["checksums_ok"])
        self.assertTrue(chk["code_ok"] and chk["leader_ok"])
        self.assertEqual(chk["triggered_count"], 1771)
        self.assertEqual(chk["sextets_ok"], 1771)
        self.assertEqual(chk["candidates_pairwise_ok"], 1771)
        self.assertTrue(chk["partial_mirror_ok"])
        self.assertEqual(chk["octads_count"], 759)
        self.assertTrue(chk["octad_tags_nonzero"])
        self.assertEqual(chk["triggered_tags_distinct"], 1771)
        self.assertEqual(chk["batch_bits"], [3, 6, 8, 11, 13])
        self.assertTrue(chk["batch_ok"])
        self.assertEqual(chk["soft_7flip_hard_weight"], 7)
        self.assertEqual(chk["soft_7flip_dist"], "71407/10000")
        self.assertTrue(chk["soft_7flip_certified"])
        self.assertEqual(chk["soft_sharp_dist"], "8")
        self.assertTrue(chk["soft_sharp_ok"])
        self.assertTrue(chk["soft_tetrad_identity_ok"])
        self.assertTrue(chk["soft_ok"])
        scan = glm["source_scan"]
        self.assertEqual(scan["substrate"]["float_literals"], 8)
        self.assertEqual(scan["substrate"]["math_calls"], 4)
        self.assertEqual(scan["substrate"]["clock_calls"], 0)
        self.assertEqual(scan["substrate"]["random_sites"], 0)
        self.assertEqual(scan["test"]["float_literals"], 6)
        self.assertEqual(scan["test"]["math_calls"], 1)
        self.assertEqual(scan["test"]["random_sites"], 3)
        self.assertEqual(scan["third_party"], [])
        self.assertTrue(scan["stdlib_only"])
        self.assertTrue(glm["radius_source_ok"])
        self.assertEqual(glm["test_count"], 12)
        self.assertIn("test_matches_lean_tables", glm["test_names"])
        self.assertTrue(glm["tests_read_not_run"])

    def test_lean_static_index(self):
        lean = LS.audit()["lean"]
        self.assertTrue(lean["ok"])
        self.assertEqual(lean["lean_files"], 22)
        self.assertEqual(lean["glm_files"], 21)
        self.assertTrue(lean["main_file"])
        self.assertEqual(lean["total_lines"], 5453)
        self.assertEqual(lean["theorem_lemma_count"], 280)
        self.assertEqual(lean["declaration_counts"], {
            "theorem": 165, "lemma": 115, "def": 81, "abbrev": 1,
            "structure": 1, "inductive": 0})
        self.assertEqual(lean["unique_decl_names"], 363)
        self.assertEqual(lean["sorry_count"], 0)
        self.assertEqual(lean["admit_count"], 0)
        self.assertEqual(lean["axiom_decl_count"], 0)
        self.assertEqual(lean["native_decide_count"], 36)
        self.assertTrue(lean["layout_ok"])
        self.assertTrue(lean["layout_in_readme"])
        self.assertTrue(lean["readme_21_files"])
        self.assertEqual(lean["theorem_index_names"], 115)
        self.assertEqual(lean["theorem_index_theorems"], 112)
        self.assertEqual(lean["theorem_index_non_theorems"], [
            "leechLattice", "mirror5Code", "qpBound"])
        self.assertEqual(lean["theorem_index_missing"], [])
        self.assertTrue(lean["every_name_declared"])
        self.assertFalse(lean["every_name_is_theorem"])
        self.assertTrue(lean["statement_qualified"])
        self.assertFalse(lean["lean_build_run"])

    def test_reports_tables_and_m24(self):
        rep = LS.audit()["reports_tables"]
        self.assertTrue(rep["ok"])
        reports = rep["reports"]
        self.assertTrue(reports["current_note"])
        self.assertTrue(reports["m24_factor_ok"])
        self.assertTrue(reports["m24_lines_ok"])
        self.assertTrue(reports["m24_report_ok"])
        self.assertTrue(reports["source_audit_mentions_482"])
        self.assertEqual(reports["line_counts"], {
            "01-golay-optimality-report.md": 294,
            "02-designed-substrate-study.md": 312,
            "03-cheaper-mirror-study.md": 161,
            "04-triggered-mirror-and-open-items.md": 225,
            "05-hpskl-free-space-and-open-items.md": 341})
        csv_ = rep["csv"]
        self.assertEqual(csv_["claims"], 80)
        self.assertEqual(csv_["clarification"], 1771)
        self.assertEqual(csv_["coset_catalog"], 4096)
        self.assertEqual(csv_["mirror_sextets"], 1771)
        self.assertEqual(csv_["void_hole_candidates"], 16)
        self.assertEqual(csv_["histogram"], {
            "0": 1, "1": 24, "2": 276, "3": 2024, "4": 1771})
        self.assertTrue(csv_["catalog_ok"])
        self.assertTrue(csv_["sextets_ok"])
        self.assertTrue(csv_["clarify_match"])
        js = rep["json"]
        self.assertEqual(js["anchors"], [26, 26])
        self.assertEqual(js["agreement_workload"], 12951)
        self.assertEqual(js["headtohead"], [22, 22])
        self.assertEqual(js["mirror"], [22, 22])
        self.assertEqual(js["ambiguous_cosets"], 1771)
        self.assertEqual(js["ambiguous_fraction"], "43.2373%")
        self.assertEqual(js["words_in_mirror_region"], 7254016)
        self.assertEqual(js["unique_cosets"], 2325)
        self.assertEqual(js["tetrads_total"], 10626)
        self.assertEqual(js["num_orbits"], 77)
        self.assertEqual(js["void_checks"], 43)
        self.assertEqual(js["void_group_order"], 244823040)
        self.assertEqual(js["census23_checks"], 3)
        self.assertTrue(js["ok"])

    def test_logs_and_open_items(self):
        logs = LS.audit()["reports_tables"]["logs"]
        hp = logs["hpskl"]
        self.assertTrue(hp["ok"])
        self.assertEqual(hp["sum_inner"], 196560)
        self.assertEqual(hp["ray_counts"], [4600, 47104, 46575])
        self.assertEqual(hp["phase_counts"], [2, 1518, 2576])
        gated = logs["gated_free"]
        self.assertTrue(gated["ok"])
        self.assertEqual(gated["rows"], 7)
        self.assertEqual(gated["cert_wrong"], [1, 1, 1, 0, 0, 0, 0])
        self.assertEqual(gated["nonzero_cert_wrong_rows"],
                         ["0.0", "1.0", "2.0"])
        self.assertTrue(gated["header_has_cert_wrong"])
        self.assertFalse(gated["report_mentions_cert_wrong"])
        rel = logs["relaxations"]
        self.assertTrue(rel["ok"])
        self.assertEqual(rel["lp_rows"], 8)
        self.assertEqual(rel["lp_feasible"], 8)
        self.assertEqual(rel["sdp_rows"], 18)
        self.assertEqual(rel["sdp_infeasible"], 2)
        self.assertEqual(rel["sdp_optimal"], 12)
        self.assertEqual(rel["sdp_inaccurate"], 4)
        self.assertEqual(rel["l5d8_infeasible"], 2)


class TestSourceScanAndInstrument(unittest.TestCase):

    def test_source_scan_and_experiments(self):
        src = LS.audit()["source"]
        self.assertTrue(src["ok"])
        self.assertEqual(src["python_files"], 115)
        self.assertEqual(src["parsed"], 115)
        self.assertEqual(src["totals"], {
            "float_literals": 1646, "float_calls": 656, "clock_calls": 269,
            "math_calls": 161, "math_pi": 0, "random_sites": 33})
        self.assertEqual(src["total_sites"], 2765)
        self.assertEqual(src["clean_files"], 22)
        self.assertEqual(src["dirty_files"], 93)
        self.assertEqual(src["third_party_file_counts"], {
            "numpy": 33, "scipy": 24, "mpmath": 26, "sympy": 10,
            "gmpy2": 0, "flint": 0})
        self.assertEqual(src["gmpy2_files"], [])
        self.assertEqual(src["flint_files"], [])
        self.assertEqual(
            src["glm_package_scans"]["glm_package/glm_substrate.py"]
            ["imports"], ["__future__", "math", "typing"])
        ex = src["experiments"]
        self.assertEqual(ex["files"], 90)
        self.assertEqual(ex["kinds"], {
            "c": 7, "log": 42, "md": 1, "none": 3, "out": 9, "py": 22,
            "txt": 6})
        self.assertEqual(len(ex["binaries"]), 3)
        self.assertTrue(ex["readme_exploratory_ok"])

    def test_five_perturbations_refused(self):
        pert = LS.audit()["perturbations"]
        for key in ("checksum_changed_refused", "zero_tag_mask_refused",
                    "dropped_tetrad_refused", "raised_radius_refused",
                    "coset_histogram_changed_refused", "all_refused"):
            self.assertTrue(pert[key], key)

    def test_no_float_site(self):
        self.assertEqual(
            exactness.module_float_sites(Path(LS.__file__)), {})

    def test_tool_and_english_routes(self):
        got = tb.run_tool("tool lattice studies")
        self.assertTrue(got.ok, got.text)
        self.assertTrue(got.text.startswith(
            "lattice studies: marks 6/6 met"), got.text)
        self.assertEqual(got.figures["files"], 598)
        self.assertEqual(got.figures["bytes"], 11707829)
        self.assertEqual(got.figures["unique hashes"], 461)
        self.assertEqual(got.figures["duplicate groups"], 84)
        self.assertEqual(got.figures["glm codewords"], 4096)
        self.assertTrue(got.figures["glm checksums ok"])
        self.assertEqual(got.figures["triggered sextets"], 1771)
        self.assertEqual(got.figures["tags distinct"], 1771)
        self.assertEqual(got.figures["lean files"], 22)
        self.assertEqual(got.figures["lean theorems"], 280)
        self.assertEqual(got.figures["theorem index names"], 115)
        self.assertEqual(got.figures["design cosets"], 4096)
        self.assertEqual(got.figures["float sites"], 2765)
        self.assertEqual(got.figures["clean files"], 22)
        self.assertEqual(got.figures["experiment files"], 90)
        self.assertTrue(got.figures["perturbations refused"])
        for topic, needle in (
                ("glm", "leader census [1, 24, 276, 2024, 1771]"),
                ("lean", "Lean static: 22 files"),
                ("reports", "CSV claims 80"),
                ("source", "source scan: 115 Python files"),
                ("archive", "nested packing 228 files all match True")):
            res = tb.run_tool(f"tool lattice studies {topic}")
            self.assertTrue(res.ok, res.text)
            self.assertIn(needle, res.text)
        refused = tb.run_tool("tool lattice studies nope")
        self.assertFalse(refused.ok)
        self.assertIn("refused", refused.text)
        for phrase in ("show the lattice studies audit",
                       "what does the lattice studies package say",
                       "what is the glm substrate package"):
            self.assertEqual(tb.phrase_tool(phrase),
                             "tool lattice studies", phrase)
            self.assertTrue(tb.run_tool(tb.phrase_tool(phrase)).ok)


if __name__ == "__main__":
    unittest.main()
