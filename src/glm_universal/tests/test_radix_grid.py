"""Tests for the supplied radix_grid_pure_int folder audit.

The marks F1-F8 and the controls are declared in
``studies/RADIX_GRID_STUDY.md`` before the audit module exists: the folder
snapshot and four PNG headers, the pure-integer generator and figure-script
defects, all 65,536 cells re-derived from the integer formula, the exact,
noisy and coprime counts, the ECW histogram and 255 colours, CSV, HTML and
XLSX agreement including XLSX style fills, the finite document claims and
absent yellow endpoint, the refused PNG, formatting, entropy and application
claims, and ``tool radix grid`` with its English routes and CLI.

*Created 21 December 2026 (Phase 425).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.reasoning import radix_grid as R
from glm_universal.runtime import toolbox as tb

ROOT = Path(__file__).resolve().parents[3]
SHA = "19454a1f02da307b57f26ecafa32bb39e55abc678b9ce3a0fd5428628d7fa634"


def _report():
    return R.audit()


def test_folder_snapshot_is_exact_with_png_headers_and_no_cache():
    snap = _report()["folder"]
    assert snap["files"] == 13
    assert snap["bytes"] == 28227374
    assert snap["python"] == 2
    assert snap["text"] == 2
    assert snap["png"] == 4
    assert snap["html"] == 1
    assert snap["json"] == 1
    assert snap["csv"] == 1
    assert snap["xlsx"] == 1
    assert snap["other"] == 1
    assert snap["sha256"] == SHA
    assert snap["ds_store_bytes"] == 6148
    assert snap["png_ok"] is True
    headers = snap["png_headers"]
    assert headers["Screenshot_radix_grid_pure_int.png"]["width"] == 1350
    assert headers["Screenshot_radix_grid_pure_int.png"]["height"] == 967
    assert headers["radix_coprimes_only.png"]["width"] == 2075
    assert headers["radix_coprimes_only.png"]["height"] == 2100
    assert headers["radix_exact_only.png"]["width"] == 2075
    assert headers["radix_exact_only.png"]["height"] == 2100
    assert headers["radix_ecw_heatmap.png"]["width"] == 2212
    assert headers["radix_ecw_heatmap.png"]["height"] == 1967
    assert all(item["bit_depth"] == 8 and item["color_type"] == 6
               for item in headers.values())
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []
    assert snap["unchanged_after"] is True


def test_supplied_python_static_facts_without_running_scripts():
    got = _report()["static"]
    assert got["python_files"] == 2
    assert got["all_parse"] is True
    assert got["parse_errors"] == []
    assert got["generator_lines"] == 89
    assert got["generator_imports"] == ["csv", "json", "math"]
    assert got["generator_float_literals"] == 0
    assert got["generator_float_calls"] == 0
    assert got["generator_true_divisions"] == 0
    assert got["generator_no_floats"] is True
    assert got["generator_default_precision_k"] == 6
    assert got["generator_executed_precision_k"] == 12
    assert got["renderer_lines"] == 67
    assert got["renderer_imports"] == ["math", "matplotlib", "numpy"]
    assert got["renderer_float_literals"] == 5
    assert got["renderer_float_calls"] == 0
    assert got["renderer_true_divisions"] == 1
    assert got["renderer_division_by_255_float"] is True
    assert got["renderer_imports_numpy"] is True
    assert got["renderer_imports_matplotlib"] is True
    assert got["renderer_grid_loaded"] is True
    assert got["renderer_grid_defined"] is False
    assert got["renderer_undefined_grid"] is True
    assert got["numpy_files"] == ["radix_pngs_1.py"]
    assert got["matplotlib_files"] == ["radix_pngs_1.py"]
    assert set(got["files"]) == {
        "pure_integer_radix_grid.py", "radix_pngs_1.py"}
    assert got["files"]["pure_integer_radix_grid.py"]["imports_supplied"] == []
    assert got["files"]["radix_pngs_1.py"]["imports_supplied"] == []


def test_exact_integer_grid_formula_counts_and_colours():
    got = _report()["grid"]
    assert got["rows"] == 256 and got["cols"] == 256
    assert got["structural_ok"] is True
    assert got["cells"] == 65536
    assert got["cells_ok"] == 65536
    assert got["failures"] == 0
    assert got["failure_examples"] == []
    assert got["exact"] == 8333
    assert got["noisy"] == 57203
    assert got["coprime"] == 39895
    assert got["max_ecw"] == 7
    assert got["ecw_histogram"] == {
        0: 8333, 1: 10962, 2: 15619, 3: 15365,
        4: 9574, 5: 4424, 6: 1134, 7: 125}
    assert got["hex_colors_unique"] == 255
    assert got["green"] == 8333
    assert got["red"] == 1363
    assert got["yellow"] == 0
    assert got["noisy_intensity_min"] == 1
    assert got["noisy_intensity_max"] == 255
    assert got["noisy_cells_with_gcd_gt_1"] == 20121
    assert got["zero_remainder_iff_exact"] is True
    assert got["noisy_remainder_nonzero"] == 57203
    assert got["reduced_color_classes"] == 39895
    assert got["reduced_color_failures"] == 0
    assert got["all_ok"] is True
    cell = R.radix_cell(1, 3)
    assert cell == {
        "n": 1, "d": 3, "is_exact": False, "remainder": 1,
        "delta_numerator": 1, "delta_denominator": 1000000000000,
        "delta_exact_string": "0.000000000001",
        "intensity_0_to_255": 127, "hex_color": "#FF8000",
        "hamming_weight_ecw": 1}
    reduced = R.radix_cell(2, 6)
    assert reduced["n"] == 2 and reduced["d"] == 6
    for key in (
            "is_exact", "remainder", "delta_numerator",
            "delta_denominator", "delta_exact_string",
            "intensity_0_to_255", "hex_color", "hamming_weight_ecw"):
        assert reduced[key] == cell[key]
    assert R.radix_cell(3, 4)["hex_color"] == "#00FF00"
    assert R.radix_cell(3, 4)["delta_exact_string"] == "0.000000000000"


def test_csv_and_html_records_agree_on_all_cells():
    got = _report()["cross_format"]
    csv_report = got["csv"]
    assert csv_report["rows"] == 257
    assert csv_report["cols"] == 257
    assert csv_report["header0"] == "n\\d"
    assert csv_report["header_ok"] is True
    assert csv_report["color_cells"] == 65536
    assert csv_report["colors_ok"] == 65536
    assert csv_report["failures"] == 0
    assert csv_report["failure_examples"] == []
    assert csv_report["ok"] is True
    html = got["html"]
    assert html["tables"] == 1
    assert html["tr"] == 257
    assert html["td"] == 65536
    assert html["th"] == 513
    assert html["matched"] == 65536
    assert html["cells_ok"] == 65536
    assert html["failures"] == 0
    assert html["failure_examples"] == []
    assert html["ok"] is True


def test_xlsx_structure_and_style_fills_match_json_colours():
    got = _report()["cross_format"]["xlsx"]
    assert got["crc_ok"] is True
    assert got["members"] == 9
    assert got["sheet"] == "Radix Grid"
    assert got["sheet_names"] == ["Radix Grid"]
    assert got["dimension"] == "A1:IW257"
    assert got["rows"] == 257
    assert got["all_rows_257_cells"] is True
    assert got["fills"] == 257
    assert got["solid_fills"] == 255
    assert got["unique_solid_rgb"] == 255
    assert got["cell_styles"] == 256
    assert got["color_cells"] == 65536
    assert got["colors_ok"] == 65536
    assert got["failures"] == 0
    assert got["failure_examples"] == []
    assert got["ok"] is True
    assert got["metadata_stored_only"] is True
    assert "Microsoft Excel Compatible" in got["app"]
    assert "Openpyxl 3.1.5" in got["app"]
    assert got["created_stored"] == "2026-12-02T04:56:37Z"
    assert got["modified_stored"] == "2026-12-02T04:56:41Z"


def test_finite_document_claims_and_refused_interpretations():
    got = _report()["documents"]
    assert got["text_files"] == 2
    assert got["pure_note_lines"] == 91
    assert got["application_note_lines"] == 18
    assert got["exact_count_matches"] is True
    assert got["yellow_claim_in_note"] is True
    assert got["yellow_endpoint_absent"] is True
    assert got["smooth_denominator_count"] == 21
    assert got["smooth_denominators"] == [
        1, 2, 4, 5, 8, 10, 16, 20, 25, 32, 40, 50, 64, 80, 100, 125, 128,
        160, 200, 250, 256]
    assert got["smooth_columns_all_exact"] is True
    assert got["smooth_column_failures"] == 0
    assert got["diagonal_all_exact"] is True
    assert got["diagonal_coprime_count"] == 1
    assert got["diagonal_only_1_1"] is True
    assert got["ratio_half_cells"] == 128
    assert got["ratio_half_all_exact"] is True
    assert got["ratio_double_cells"] == 128
    assert got["ratio_double_all_exact"] is True
    assert got["zero_remainder_iff_exact"] is True
    assert got["nonzero_remainder_all_noisy"] is True
    assert got["entropy_wording_present"] is True
    assert got["application_claim_present"] is True
    assert got["qualitative_entropy_refused"] is True
    assert got["application_refused"] is True
    assert got["all_finite_ok"] is True


def test_static_exactness_refusals_and_all_marks():
    report = _report()
    self_static = report["self_static"]
    assert self_static["float_literals"] == 0
    assert self_static["float_calls"] == 0
    assert self_static["float_sites"] == 0
    assert self_static["float_site_scan"] == {}
    assert self_static["certain_float_divisions"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] is False
    path = Path(R.__file__)
    assert exactness.module_float_sites(path) == {}
    assert exactness.module_certain_float_divisions(path) == ()
    refusals = report["refusals"]
    for key in (
            "png_pixels_refused", "ds_store_refused",
            "xlsx_visual_formatting_refused", "xlsx_timestamps_stored_only",
            "yellow_endpoint_absent_recorded", "qualitative_entropy_refused",
            "squares_packing_application_refused", "supplied_scripts_not_run"):
        assert refusals[key] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False
    marks = report["marks"]
    assert marks["declared"] == [
        "F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]
    assert marks["met"] == marks["declared"]
    assert marks["missed"] == []
    assert marks["met_count"] == 8
    assert marks["count"] == 8


def test_tool_routes_and_run_tool_answer_marks_first():
    tool = next(item for item in tb.TOOLS if item.name == "radix grid")
    assert tool.module == "reasoning.radix_grid"
    assert tool.study == "studies/RADIX_GRID_STUDY.md"
    for question in (
            "what is in radix grid",
            "show radix grid audit",
            "radix grid report",
            "pure integer radix grid report"):
        assert tb.phrase_tool(question) == "tool radix grid"
    got = tb.run_tool("tool radix grid")
    assert got.ok, got.text
    assert "radix grid: marks 8/8 met" in got.text
    assert "all 65536/65536 cells match the integer formula" in got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["files"] == 13
    assert got.figures["exact cells"] == 8333
    assert got.figures["noisy cells"] == 57203
    assert got.figures["coprime cells"] == 39895
    assert got.figures["max ECW"] == 7
    assert got.figures["green cells"] == 8333
    assert got.figures["red cells"] == 1363
    assert got.figures["yellow cells"] == 0
    assert got.figures["CSV colours"] == 65536
    assert got.figures["HTML cells"] == 65536
    assert got.figures["XLSX colours"] == 65536
    assert got.figures["XLSX solid fills"] == 255
    assert got.figures["documents finite ok"] is True
    assert got.figures["application refused"] is True
    assert got.figures["held checks"] is False
    assert got.figures["lean verified"] is False


def test_cli_marks_first_text_and_json():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._radix_grid(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           13 files, 28227374 bytes" in text
    assert "grid             65536/65536 cells match" in text
    assert "cross-format     CSV 65536/65536 colours" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._radix_grid(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == SHA
    assert payload["grid"]["exact"] == 8333
    assert payload["grid"]["ecw_histogram"] == {
        "0": 8333, "1": 10962, "2": 15619, "3": 15365,
        "4": 9574, "5": 4424, "6": 1134, "7": 125}
    assert payload["cross_format"]["html"]["cells_ok"] == 65536
    assert payload["cross_format"]["xlsx"]["colors_ok"] == 65536
    assert payload["documents"]["all_finite_ok"] is True
    assert R.folder_snapshot()["sha256"] == SHA


def test_study_register_and_manifest_records():
    study = (ROOT / "studies" / "RADIX_GRID_STUDY.md").read_text(
        encoding="utf-8")
    assert "F1" in study and "F8" in study
    assert (ROOT / "studies" / "RADIX_GRID_STUDY.yaml").is_file()
    parent = (ROOT / "studies" / "EXACT_ARITHMETIC_STUDY.md").read_text(
        encoding="utf-8")
    row = next(line for line in parent.splitlines()
               if line.startswith("| `radix_grid_pure_int/`"))
    assert row.endswith("| taken |")
    intake = (ROOT / "source_material" / "INTAKE.yaml").read_text(
        encoding="utf-8")
    assert "  - RADIX_GRID_STUDY" in intake
    connected = (ROOT / "src" / "glm_universal" / "tests"
                 / "test_connected_machine.py").read_text(encoding="utf-8")
    assert '"radix_grid"' in connected


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
