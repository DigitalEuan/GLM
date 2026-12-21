"""Tests for the supplied exact_arithmetic_study folder audit.

The marks F1-F8 and the controls are declared in
``studies/EXACT_VISIBILITY_STUDY.md`` before the audit module exists: the
117-file snapshot and eight PNG headers, the static Python/JS counts without
running supplied scripts, the 15-case exact branch over four archives
(60/60 records), all 67,500 run-CSV rows and the control CSV, five cap deaths,
the 80-cell round-trip matrix, JS E/D/G/A exact checks, certified-Henon
summary counts and analysis-table joins, finite document defects and input
deltas, refused float/empirical/figure/log claims, no float site, unchanged
supplied bytes and ``tool exact visibility`` with its English routes and CLI.

*Created 21 December 2026 (Phase 426).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import exact_visibility as E
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
SHA = "5880ab84cda238ca72cb69ba32886cb869241e40d55a4a6e4fdb0ea735312354"


def _report():
    return E.audit()


def test_folder_snapshot_is_exact_with_png_headers_and_no_cache():
    snap = _report()["folder"]
    assert snap["files"] == 117
    assert snap["bytes"] == 33533333
    assert snap["csv"] == 61
    assert snap["json"] == 20
    assert snap["python"] == 9
    assert snap["text"] == 9
    assert snap["png"] == 8
    assert snap["markdown"] == 5
    assert snap["js"] == 3
    assert snap["other"] == 2
    assert snap["sha256"] == SHA
    assert snap["ds_store_bytes"] == 12296
    assert snap["png_ok"] is True
    headers = snap["png_headers"]
    assert len(headers) == 8
    assert headers["plots/denominator_growth.png"]["width"] == 980
    assert headers["plots/denominator_growth.png"]["height"] == 616
    assert headers["plots/denominator_growth.png"]["bytes"] == 72606
    assert headers["plots/diffusion_conservation.png"]["width"] == 1540
    assert headers["plots/diffusion_conservation.png"]["height"] == 560
    assert headers["plots/gap_curves.png"]["width"] == 2800
    assert headers["plots/gap_curves.png"]["height"] == 504
    assert headers["plots/henon_fate_map.png"]["width"] == 840
    assert headers["plots/henon_fate_map.png"]["height"] == 700
    assert headers["plots/logistic_roundoff_structure.png"]["width"] == 1540
    assert headers["plots/regime_precision_map.png"]["width"] == 1120
    assert headers["plots/replicator_absorption.png"]["height"] == 588
    assert headers["plots/stagnation_scaling.png"]["height"] == 560
    assert all(item["bit_depth"] == 8 and item["color_type"] == 6
               for item in headers.values())
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []
    assert snap["unchanged_after"] is True
    assert snap["no_supplied_edit"] is True


def test_supplied_python_and_js_static_facts_without_running_scripts():
    got = _report()["static"]
    assert got["python_files"] == 9
    assert got["all_parse"] is True
    assert got["parse_errors"] == []
    assert got["totals"] == {
        "lines": 2805, "float_literals": 116, "float_calls": 45}
    assert got["totals_match"] is True
    assert got["static_matches_recorded"] is True
    assert got["js_matches_recorded"] is True
    assert got["home_or_windows_paths"] == []
    runner = got["files"]["exact_arithmetic_study.py"]
    assert runner["lines"] == 812
    assert runner["imports"] == [
        "argparse", "csv", "decimal", "fractions", "json", "os", "struct",
        "sys"]
    assert runner["float_literals"] == 13
    assert runner["float_calls"] == 11
    assert runner["imports_supplied"] == []
    provenance = got["files"]["exact_provenance_process.py"]
    assert provenance["lines"] == 256
    assert provenance["imports"] == [
        "__future__", "dataclasses", "fractions", "math", "typing"]
    assert provenance["float_literals"] == 0
    assert provenance["float_calls"] == 0
    controls = got["files"]["controls.py"]
    assert controls["lines"] == 629
    assert controls["float_literals"] == 61
    assert controls["float_calls"] == 12
    assert controls["imports_supplied"] == ["exact_arithmetic_study"]
    roundtrip = got["files"]["roundtrip_battery.py"]
    assert roundtrip["lines"] == 163
    assert roundtrip["float_literals"] == 0
    assert roundtrip["float_calls"] == 4
    assert got["js_files"] == {
        "cycles_multi.js": {"lines": 70, "matches_recorded": True},
        "independent_check.js": {"lines": 455, "matches_recorded": True},
        "make_instrumented.js": {"lines": 20, "matches_recorded": True},
    }


def test_exact_summary_matches_all_four_archives_and_gd_classes():
    got = _report()["exact_summary"]
    assert got["records_checked"] == 60
    assert got["records_ok"] == 60
    assert got["failures"] == 0
    assert got["events_exact_empty"] == 60
    assert got["inputs_consistent"] is True
    assert got["case_ids_match"] is True
    assert got["ok"] is True
    deaths = got["death_steps"]
    assert deaths["logistic_L-nominal"] == 19
    assert deaths["logistic_L-dyadic"] is None
    assert deaths["logistic_L-r39"] == 14
    assert deaths["henon_H-crisis"] == 17
    assert deaths["henon_H-classic"] == 20
    for cid in (
            "gd_G-thresh-plus", "gd_G-thresh-minus", "gd_G-thresh-a3",
            "gd_G-thresh-1e40", "gd_G-stagnation", "gd_G-clean",
            "repl_R-odds", "diff_P-nominal"):
        assert deaths[cid] is None
    assert deaths["repl_R-absorb"] == 16
    assert deaths["repl_R-stagnate"] == 17
    assert [cid for cid, mono in got["monotone"].items() if not mono] == [
        "gd_G-stagnation"]
    assert [cid for cid, mass in got["mass_conserved"].items()
            if mass is True] == ["diff_P-nominal"]
    assert all(mass is None for cid, mass in got["mass_conserved"].items()
               if cid != "diff_P-nominal")
    assert got["gd_exact_classes"] == {
        "gd_G-thresh-plus": "divergent",
        "gd_G-thresh-minus": "convergent",
        "gd_G-thresh-a3": "divergent",
        "gd_G-thresh-1e40": "divergent",
        "gd_G-stagnation": "convergent",
        "gd_G-clean": "convergent",
    }
    summary = json.loads(
        (E.ITEM / "results" / "results_250" / "summary.json").read_text(
            encoding="utf-8"))
    stag = next(c for c in summary["cases"]
                if c["case"] == "gd_G-stagnation")
    traj = E.exact_step("gd", stag["inputs"], 5, E.CAP_BITS)
    assert traj["rowbits"] == [101, 102, 103, 102, 105]
    assert traj["monotone"] is False
    assert traj["events"] == {}
    assert traj["death_step"] is None


def test_all_run_csv_rows_and_control_csv_match_exact_bits():
    got = _report()["csv"]
    assert got["run_files"] == 60
    assert got["run_rows"] == 67500
    assert got["run_rows_ok"] == 67500
    assert got["run_failures"] == 0
    assert got["run_failure_examples"] == []
    assert got["total_csv_files"] == 61
    assert got["total_data_rows"] == 67560
    assert got["ok"] is True
    assert got["run_dirs"]["results_250"] == {
        "files": 15, "rows": 3750, "rows_ok": 3750,
        "missing": [], "extra": []}
    assert got["run_dirs"]["results_250_orderb"]["rows_ok"] == 3750
    assert got["run_dirs"]["results_2000"]["rows_ok"] == 30000
    assert got["run_dirs"]["results_2000_orderb"]["rows_ok"] == 30000
    control = got["control"]
    assert control["rows"] == 60
    assert control["steps_1_to_60"] is True
    assert control["first19_match"] is True
    assert control["rows_1_to_22_strictly_increasing"] is True
    assert control["death_step"] == 23
    assert control["death_cap"] == 16777216
    assert control["death_row_bits"] == 19477745
    assert control["frozen_value"] == 9738873
    assert control["freeze_ok"] is True
    assert control["rows_20_to_23_stored_only"] is True
    assert control["first19_bits"][-1] == 1217360
    assert control["rows20_to_23_bits"] == [
        2434719, 4869437, 9738873, 19477745]
    assert control["rows24_to_60_frozen"] is True
    assert control["ok"] is True


def test_denominator_caps_and_roundtrip_matrix_controls():
    ctrl = _report()["controls"]
    assert ctrl["json_files"] == 20
    assert ctrl["json_parse_ok"] is True
    assert ctrl["json_parse_errors"] == []
    caps = ctrl["denominator_caps"]
    assert caps["ok"] is True
    assert caps["key_name_off_by_one"] is True
    assert caps["stored_only_rows20_to_23"] is True
    records = caps["records"]
    expected = {
        "cap_2^17": 15, "cap_2^19": 17, "cap_2^21": 19,
        "cap_2^23": 21, "cap_2^25": 23}
    for key, death in expected.items():
        row = records[key]
        assert row["stored_death_step"] == death
        assert row["derived_death_step"] == death
        assert row["actual_exponent"] == row["named_exponent"] - 1
        assert row["actual_cap"] == 2 ** row["actual_exponent"]
        assert row["monotone"] is True
        assert row["ok"] is True
    rt = ctrl["roundtrip"]
    assert rt["pairs"] == 10
    assert rt["semantics"] == 8
    assert rt["cells"] == 80
    assert rt["boolean_failures"] == 0
    assert rt["failure_counts"] == {
        "float16 (p=11)": 2, "bfloat16 (p=8)": 0,
        "float32 (p=24)": 0, "float64 (p=53)": 1,
        "decimal-25": 5, "decimal-50": 5, "decimal-100": 4,
        "exact rational (process)": 0,
    }
    assert rt["failure_counts_match"] is True
    assert rt["residual_failures"] == 0
    assert rt["float64_residual_stored_only"] is True
    assert rt["ok"] is True
    f64 = rt["residuals"]["float64 (p=53)"]
    assert f64["exact_match"] is False
    assert f64["stored_only"] is True
    assert f64["parsed_max_residual"] == "1/10000000000000000"
    assert f64["stored_max_residual"] == "1/9007199254740992"
    assert f64["stored_worst_pair"] == "1/49"
    assert rt["residuals"]["exact rational (process)"]["exact_match"] is True
    assert rt["residuals"]["decimal-25"]["exact_match"] is True


def test_js_exact_checks_certified_henon_and_analysis_tables():
    ctrl = _report()["controls"]
    js = ctrl["js_check"]
    assert js["E_bits"] == [
        4, 5, 10, 19, 38, 75, 149, 298, 595, 1189, 2378, 4756, 9511]
    assert js["E_ok"] is True
    assert js["D_odds_40_ok"] is True
    assert js["G_mass_12_ok"] is True
    assert js["A_ok"] is True
    assert js["ok"] is True
    assert {k: v["derived_class"] for k, v in js["A_classes"].items()} == {
        "G-thresh-plus": "divergent",
        "G-thresh-minus": "convergent",
        "G-thresh-a3": "divergent",
        "G-thresh-1e40": "divergent",
    }
    ch = ctrl["certified_henon"]
    assert ch["records"] == 17
    assert ch["escape_count"] == 3
    assert ch["premature_f64_count"] == 1
    assert ch["vacuous_nonnull"] == 14
    assert ch["divergence_steps"] == {"min": 1, "median": 2, "max": 2}
    assert ch["vacuous_steps"] == {"min": 390, "median": 404, "max": 425}
    assert ch["ok"] is True
    at = ctrl["analysis_tables"]
    assert at["ok"] is True
    assert at["keys"] == [
        "controls", "gd_stagnation", "results_2000", "results_250"]
    for key in ("results_250", "results_2000"):
        row = at["tables"][key]
        assert row["rows"] == 15
        assert row["case_order_ok"] is True
        assert row["deaths_ok"] is True
        assert row["certificate_ok"] is True
        assert row["ok"] is True


def test_finite_document_defects_input_deltas_and_refusals():
    report = _report()
    docs = report["documents"]
    assert docs["markdown_count"] == 5
    assert docs["report_12_cases"] == {
        "preregistration_12_cases": True,
        "final_report_12_cases": True,
        "actual_cases": 15,
        "defect": True,
    }
    deltas = docs["input_deltas"]
    assert deltas["logistic_L-r39_x0"]["delta"] == (
        "-1/7000000000000000000000000000000")
    assert deltas["gd_G-stagnation_c"]["delta"] == (
        "-1/3000000000000000000000000000000")
    assert deltas["gd_G-thresh-a3_eta"]["delta"] == (
        "1/3000000000000000000000000000000")
    assert all(row["nonzero"] for row in deltas.values())
    assert docs["threshold_words"] == {
        "preregistration_1e-27": True,
        "runner_note_1e-29": True,
        "ledger_1e-29_count": 3,
        "stored_delta_nonzero": True,
    }
    u0 = docs["diffusion_u0"]
    assert u0["cells"] == 8
    assert u0["finite_decimal_strings"] is True
    assert u0["mismatch_cells"] == [1, 4, 5, 7]
    assert u0["not_exact_one_third"] is True
    assert u0["not_exact_one_sixth"] is True
    assert u0["not_exact_one_seventh"] is True
    assert u0["not_exact_one_ninth"] is True
    assert docs["cap_key_off_by_one"]["actual_caps"] == [
        "2^16", "2^18", "2^20", "2^22", "2^24"]
    assert docs["multiplier_display_rounded"]["heads_hiding_delta"] == 2
    assert docs["monotone_naming_defect"]["l_dyadic_first_bits"] == [
        3, 3, 3, 3, 3]
    assert docs["monotone_naming_defect"]["stored_strictly_increasing"] is True
    assert docs["stored_only"]["control_csv_rows20_to_23"] == [
        2434719, 4869437, 9738873, 19477745]
    assert docs["all_defects_recorded"] is True
    assert all(docs["defects"].values())
    refusals = report["refusals"]
    for key in (
            "non_exact_semantics_refused", "float_decimal_mpmath_refused",
            "javascript_node_refused", "empirical_bootstrap_wilson_refused",
            "png_pixels_refused", "narrative_logs_refused",
            "ds_store_refused", "wall_clock_refused",
            "qualitative_claims_refused", "supplied_scripts_not_run",
            "control_csv_giant_bits_stored_only",
            "float64_roundtrip_residual_stored_only"):
        assert refusals[key] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False


def test_self_static_exactness_marks_and_unchanged_folder():
    report = _report()
    self_static = report["self_static"]
    assert self_static["float_literals"] == 0
    assert self_static["float_calls"] == 0
    assert self_static["float_sites"] == 0
    assert self_static["float_site_scan"] == {}
    assert self_static["certain_float_divisions"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] is False
    path = Path(E.__file__)
    assert exactness.module_float_sites(path) == {}
    assert exactness.module_certain_float_divisions(path) == ()
    marks = report["marks"]
    assert marks["declared"] == [
        "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]
    assert marks["met"] == marks["declared"]
    assert marks["missed"] == []
    assert marks["met_count"] == 8
    assert marks["count"] == 8
    assert E.folder_snapshot()["sha256"] == SHA
    assert E.folder_snapshot()["no_cache"] is True


def test_tool_routes_and_run_tool_answer_marks_first():
    tool = next(item for item in tb.TOOLS if item.name == "exact visibility")
    assert tool.module == "reasoning.exact_visibility"
    assert tool.study == "studies/EXACT_VISIBILITY_STUDY.md"
    for question in (
            "what is in exact visibility",
            "show exact visibility audit",
            "exact visibility report"):
        assert tb.phrase_tool(question) == "tool exact visibility"
    got = tb.run_tool("tool exact visibility")
    assert got.ok, got.text
    assert "exact visibility: marks 8/8 met" in got.text
    assert "exact summary 60/60 case records match" in got.text
    assert "67500/67500 run rows match exact denominator bits" in got.text
    assert "cap deaths [15, 17, 19, 21, 23]" in got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["files"] == 117
    assert got.figures["bytes"] == 33533333
    assert got.figures["exact summary records"] == 60
    assert got.figures["exact summary checked"] == 60
    assert got.figures["exact events empty"] == 60
    assert got.figures["run CSV rows"] == 67500
    assert got.figures["run CSV total"] == 67500
    assert got.figures["control CSV frozen"] == 9738873
    assert got.figures["cap deaths"] == [15, 17, 19, 21, 23]
    assert got.figures["roundtrip cells"] == 80
    assert got.figures["roundtrip boolean failures"] == 0
    assert got.figures["JS exact checks"] is True
    assert got.figures["certified Henon records"] == 17
    assert got.figures["analysis tables ok"] is True
    assert got.figures["documents defects recorded"] is True
    assert got.figures["held checks"] is False
    assert got.figures["lean verified"] is False


def test_cli_marks_first_text_and_json_and_records():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._exact_visibility(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           117 files, 33533333 bytes" in text
    assert "exact summary    60/60 case records match" in text
    assert "CSV              67500/67500 run rows match" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._exact_visibility(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == SHA
    assert payload["exact_summary"]["records_ok"] == 60
    assert payload["csv"]["run_rows_ok"] == 67500
    assert payload["controls"]["denominator_caps"]["ok"] is True
    assert payload["documents"]["all_defects_recorded"] is True
    assert payload["refusals"]["held_checks_run"] is False
    assert payload["refusals"]["lean_verified"] is False
    study = (ROOT / "studies" / "EXACT_VISIBILITY_STUDY.md").read_text(
        encoding="utf-8")
    assert "F1" in study and "F8" in study
    parent = (ROOT / "studies" / "EXACT_ARITHMETIC_STUDY.md").read_text(
        encoding="utf-8")
    row = next(line for line in parent.splitlines()
               if line.startswith("| `exact_arithmetic_study/`"))
    assert row.endswith("| taken |")
    intake = (ROOT / "source_material" / "INTAKE.yaml").read_text(
        encoding="utf-8")
    assert "  - EXACT_VISIBILITY_STUDY" in intake
    connected = (ROOT / "src" / "glm_universal" / "tests"
                 / "test_connected_machine.py").read_text(encoding="utf-8")
    assert '"exact_visibility"' in connected


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
