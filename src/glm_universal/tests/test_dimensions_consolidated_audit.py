"""Tests for the consolidated dimensions package audit (Phase 431)."""

from __future__ import annotations

import contextlib
import io
import unittest

from glm_universal import tools as T
from glm_universal.reasoning import dimensions_consolidated_audit as A
from glm_universal.runtime import toolbox as tb


class TestMarksFolderAndSource(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = A.audit()

    def test_marks_declared_before_the_figures(self):
        report = self.report
        assert A.MARKS == ("M1", "M2", "M3", "M4", "M5", "M6")
        assert report["marks"]["declared"] == list(A.MARKS)
        assert report["marks"]["count"] == 6
        assert report["marks"]["met_count"] == 6
        assert report["marks"]["missed"] == []

    def test_folder_manifest_and_checksums(self):
        report = self.report
        assert report["folder"]["files"] == 199
        assert report["folder"]["bytes"] == 4242711
        assert report["folder"]["kinds"] == {
            "BibTeX": 1, "DS_Store": 1, "HTML": 1, "JSON": 141, "PNG": 12,
            "Python": 21, "TeX": 13, "csv": 2, "jsonl": 2, "markdown": 3,
            "other": 1, "text": 1}
        man = report["manifest"]
        assert man["entries"] == 198
        assert man["present"] == 196
        assert man["matched"] == 196
        assert man["stale"] == []
        assert man["absent"] == [
            "Designed-Dimensions_Study.pdf",
            "phantom-hunt/src/__pycache__/sortie4_pinned.cpython-312.pyc"]
        assert man["extra"] == [".DS_Store", "CHECKSUMS.sha256", "MANIFEST.txt"]
        assert man["pdf_absent"] and man["pyc_absent"]
        chk = report["checksums"]
        assert chk["entries"] == 198
        assert chk["matched"] == 196
        assert chk["stale"] == []
        assert chk["absent"] == man["absent"]
        root = A.consolidated_dir()
        assert not any(p.name == "__pycache__" or p.suffix == ".pyc"
                       for p in root.rglob("*"))

    def test_source_scan_and_readme_claim(self):
        src = self.report["source"]
        assert src["python_files"] == 21
        assert src["top_count"] == 6
        assert src["src_count"] == 15
        assert src["pinned_module"] is True
        assert len(src["sortie3_modules"]) == 5
        assert src["blocked_count"] == 12
        assert src["home_path_total"] == 9
        assert len(src["home_path_files"]) == 8
        assert src["write_total"] == 23
        assert src["float_file_count"] == 21
        assert src["totals"] == {
            "float_literals": 618, "float_calls": 200, "clock_calls": 77,
            "math_calls": 28, "math_pi": 0, "hash_sites": 0,
            "random_sites": 15, "write_sites": 23}
        assert src["readme_determinism_claim"] is True
        assert src["readme_determinism_contradicted"] is True


class TestCertificatesLedgersAndTables(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = A.audit()

    def test_140_certificates_verify_exactly(self):
        c = self.report["certificates"]
        assert c["counts"] == {"sortie2": 5, "sortie3": 24,
                               "sortie4": 111, "total": 140}
        assert c["all_ok"] is True
        assert c["tripwire_all_ok"] is True
        assert all(v["ok"] for v in c["sortie2"].values())
        assert all(v["ok"] for v in c["sortie3"].values())
        assert all(v["ok"] for v in c["sortie4"].values())
        record = c["record"]
        assert record["tag"] == "P_d4_m11_b1.2_tp0.95_z1.15"
        assert record["ok"] is True
        assert record["round6"] == "0.262035"
        assert record["floor6"] == "0.262034"
        assert record["readme_has_round6"] is True
        assert record["readme_has_111"] is True
        best = c["best_by_d"]
        assert best["1"]["bound6"] == "0.539906"
        assert best["2"]["bound6"] == "0.363743"
        assert best["3"]["bound6"] == "0.298533"
        assert best["4"]["bound6"] == "0.262035"

    def test_ledgers_join_certificates_and_collision(self):
        led = self.report["ledger"]
        s3 = led["sortie3"]
        assert s3["rows"] == 76
        assert s3["ok_rows"] == 26
        assert s3["failed_rows"] == 50
        assert s3["distinct_tags"] == 70
        assert s3["distinct_ok_tags"] == 24
        assert s3["cert_files"] == 24
        assert s3["all_ok_rows_verified"] is True
        assert s3["tag_match"] is True
        assert s3["extra_bodies_verified"] == 2
        assert s3["time_total"] == "4411/5"
        assert s3["collisions"] == [{
            "tag": "R_d3_m11_b1.0", "cert_round6": "0.301443",
            "best_round6": "0.271386"}]
        s4 = led["sortie4"]
        assert s4["rows"] == 183
        assert s4["ok_rows"] == 111
        assert s4["failed_rows"] == 72
        assert s4["distinct_tags"] == 183
        assert s4["cert_files"] == 111
        assert s4["all_cert_rows_match"] is True
        assert s4["mismatched_cert_tags"] == []
        assert s4["time_total"] == "2617/10"

    def test_tables_gates_and_anchors(self):
        tab = self.report["tables"]
        assert tab["frontier_rows"] == 17
        assert tab["frontier_all_ok"] is True
        assert tab["frontier_mismatches"] == []
        assert tab["comparison_rows"] == 6
        assert tab["comparison_all_ok"] is True
        assert tab["all_gates_true"] is True
        assert tab["best_bodies_ok"] is True
        assert tab["smoke_bound_round6"] == "28.515043"
        assert tab["smoke_ok"] is True
        assert tab["report_anchors_ok"] is True


class TestDocsSharedPerturbationsAndTools(unittest.TestCase):

    @classmethod
    def setUpClass(cls):
        cls.report = A.audit()

    def test_tex_defects_and_cross_folder(self):
        doc = self.report["docs"]
        assert doc["tex_files"] == 13
        assert doc["labels"] == 133
        assert doc["refs"] == 303
        assert doc["undefined_refs"] == []
        assert doc["duplicate_labels"] == []
        assert doc["figures"] == 12
        assert doc["includes"] == 8
        assert doc["missing_includes"] == []
        assert doc["unused_figures"] == [
            "fig1_forbidden_zone.png", "fig2_magic_margin.png",
            "fig3_noise_balls.png", "fig4_workflow.png"]
        assert doc["readme_pdf_absent"] is True
        assert doc["readme_55_pages_claim"] is True
        assert doc["readme_111_claim"] is True
        assert doc["readme_record_claim"] is True
        assert len(doc["defects"]) == 5
        assert "PDF listed but absent" in doc["defects"]
        assert "README no RNG/no hashing statement contradicted" in doc["defects"]
        sh = self.report["shared"]
        assert sh["s3_cert_matches"] == 24
        assert sh["s2_cert_matches"] == 5
        assert sh["s4_cert_matches_any_sibling"] == 111
        assert sh["s4_cert_matches_lattice"] == 111
        assert sh["s4_cert_matches_outside_lattice"] == 0
        per = sh["per_folder"]
        assert per["sortie3-package"]["same_relative"] == 55
        assert per["Designed-Dimensions_fourth-sortie"]["same_relative"] == 18
        assert per["Designed-Dimensions_fifth-sortie"]["same_relative"] == 27
        assert per["sortie6-package"]["same_relative"] == 5
        assert per["lattice_studies"]["content_matches_any_path"] == 198

    def test_perturbations_and_tool_routes(self):
        pert = self.report["perturbations"]
        assert pert["all_refused"] is True
        assert all(v is True for k, v in pert.items() if k != "all_refused")
        tool = next(t for t in tb.TOOLS if t.name == "dimensions consolidated")
        assert tool.module == "reasoning.dimensions_consolidated_audit"
        assert tool.study == "studies/DIMENSIONS_CONSOLIDATED_STUDY.md"
        routes = {
            "what is the designed dimensions consolidated package":
                "tool dimensions consolidated",
            "show designed dimensions consolidated audit":
                "tool dimensions consolidated",
            "which designed dimensions consolidated certificates verify":
                "tool dimensions consolidated certs",
            "what are the designed dimensions consolidated ledger counts":
                "tool dimensions consolidated ledger",
            "what are the designed dimensions consolidated tables":
                "tool dimensions consolidated tables",
            "what defects does the designed dimensions consolidated package have":
                "tool dimensions consolidated docs",
            "what does the designed dimensions consolidated package share":
                "tool dimensions consolidated shared",
        }
        for question, expected in routes.items():
            assert tb.phrase_tool(question) == expected, question
        got = tb.run_tool("tool dimensions consolidated")
        assert got.ok, got.text
        assert "dimensions consolidated: marks 6/6 met" in got.text
        assert "199 files" in got.text
        assert "140 exact" in got.text
        assert "d=4 record 0.262035" in got.text
        assert got.figures["certificates"] == 140
        got_certs = tb.run_tool("tool dimensions consolidated certs")
        assert got_certs.ok, got_certs.text
        assert "5 sortie-2, 24 sortie-3, 111 sortie-4" in got_certs.text
        refused = tb.run_tool("tool dimensions consolidated bogus")
        assert refused.ok is False
        assert "is not one of folder" in refused.text

        class Args:
            what = "certs"
            json = False

        out = io.StringIO()
        with contextlib.redirect_stdout(out):
            assert T._dimensions_consolidated(Args()) == 0
        assert "140 exact" in out.getvalue()
        parsed = T._parser().parse_args(["dimensions-consolidated", "certs",
                                         "--json"])
        assert parsed.what == "certs" and parsed.json is True
        assert parsed.handler is T._dimensions_consolidated
