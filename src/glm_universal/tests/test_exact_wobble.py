"""Tests for the supplied wobble Exact Integer Wobble folder audit.

The marks F1-F8 and the controls are declared in
``studies/EXACT_WOBBLE_STUDY.md`` before the audit module exists: the folder
snapshot, the duplicated mantissa module and supplied static defects, the 59
exact-integer study entries and exact generators, the extended mantissa,
harmony, Cesaro, Golay, NRCI and prime records, the seven GLM awareness
projections, Protocol I, the ordered null and TMM sequence samples, the
earlier float-study defect, the refused float and optical records, and
``tool exact wobble`` with its English routes and CLI.

*Created 21 December 2026 (Phase 424).*
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

from glm_universal import tools
from glm_universal.reasoning import exactness
from glm_universal.runtime import toolbox as tb
from glm_universal.reasoning import exact_wobble as E

ROOT = Path(__file__).resolve().parents[3]


def _report():
    return E.audit()


def test_folder_snapshot_is_exact_with_png_headers_and_no_cache():
    snap = _report()["folder"]
    assert snap["files"] == 14
    assert snap["bytes"] == 2656989
    assert snap["python"] == 2
    assert snap["json"] == 7
    assert snap["markdown"] == 2
    assert snap["png"] == 2
    assert snap["other"] == 1
    assert snap["sha256"] == (
        "f846800b2dff2e1e8ee8a58e00ddffbae66b796f76828d28e838010f77c80ab7")
    assert snap["ds_store_bytes"] == 6148
    assert snap["png_ok"] is True
    assert snap["png_headers"]["null_model_comparison.png"]["width"] == 2423
    assert snap["png_headers"]["null_model_comparison.png"]["height"] == 1867
    assert snap["png_headers"]["tmm_spectra.png"]["width"] == 2223
    assert snap["png_headers"]["tmm_spectra.png"]["height"] == 1867
    assert snap["matches_recorded"] is True
    assert snap["no_cache"] is True
    assert snap["cache_files"] == []
    assert snap["unchanged_after"] is True


def test_mantissa_duplicate_and_supplied_static_defects():
    static = _report()["static"]
    assert static["python_files"] == 2
    assert static["all_parse"] is True
    assert static["parse_errors"] == []
    assert static["mantissa_identical"] is True
    assert static["mantissa_sha256"] == (
        "34900e98c1289b834155422a23194e1f066a2413bd0b77895b3793e3fff646c5")
    assert static["mantissa_float_literals"] == 0
    assert static["mantissa_float_calls"] == 0
    assert static["study_float_literals"] == 3
    assert static["study_float_calls"] == 13
    assert static["study_home_z_paths"] == 2
    assert static["study_phase1_missing"] is True
    assert static["study_imports"] == [
        "json", "math", "numpy", "os", "phase1_convergence", "sys",
        "time", "typing"]
    assert static["numpy_files"] == ["exact_integer_study.py"]
    assert static["time_files"] == ["exact_integer_study.py"]
    assert static["files"]["exact_integer_study.py"]["lines"] == 431
    assert static["files"]["mantissa.py"]["lines"] == 469


def test_exact_integer_entries_constants_and_comparative_means():
    got = _report()["exact_study"]
    assert got["methodology"] == "exact_integer_wobble"
    assert got["categories"] == {
        "primes": 25, "twin_primes": 12, "composites": 15,
        "constants_and_special": 7}
    assert got["rows_total"] == 59
    assert got["rows_ok"] == 59
    assert got["mean_run_ok"] == 71
    assert got["constant_pairs_ok"] == 7
    assert got["constant_rows_ok"] == 7
    assert got["twin_pairs"] == 12
    assert got["twin_ok"] == 12
    assert got["twin_failures"] == []
    assert got["failures"] == []
    assert got["comparative_ok"] is True
    assert got["exact_means"] == {
        "prime_period_mean": "109/4",
        "composite_period_mean": "23/4",
        "prime_hamming_mean": "246/25",
        "composite_hamming_mean": "53/5",
        "twin_period_diff_mean": "197/6",
        "twin_hamming_diff_mean": "137/12",
    }
    assert all(got["means_match"].values())
    assert got["exact_entropy_fields_refused"] == 71


def test_extended_mantissa_harmony_cesaro_and_sturmian_records():
    got = _report()["extended"]
    assert got["mantissa_rows"] == 41
    assert got["mantissa_dyadic"] == 27
    assert got["mantissa_odd_prime"] == 14
    assert got["mantissa_dyadic_ok"] == 27
    assert got["mantissa_prime_ok"] == 14
    assert got["mantissa_ok"] is True
    assert got["harmony_rows"] == 50
    assert got["harmony_ok"] == 50
    assert got["harmony_all"] is True
    assert got["cesaro_rows"] == 7
    assert got["cesaro_ok"] == 7
    assert got["cesaro_all"] is True
    assert got["sturmian_rows"] == 29
    assert got["sturmian_targets_ok"] is True
    assert got["sturmian_entropy_refused"] is True
    assert got["stored_section_sizes"] == {
        "sturmian": 29, "mantissa": 41, "harmony": 50, "cesaro": 7,
        "nrci": 7, "extended_primes": 24}


def test_golay_census_nrci_and_extended_prime_bounds():
    got = _report()["extended"]
    golay = got["golay"]
    assert golay["tree_codewords"] == 4096
    assert golay["patterns"] == 12951
    assert golay["syndromes_hit"] == 4096
    assert golay["histogram"] == {
        0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}
    assert golay["total"] == 4096
    assert golay["weighted_sum"] == 13732
    assert golay["exact_mean"] == "3433/1024"
    assert golay["unique"] == 2325
    assert golay["ambiguous"] == 1771
    assert golay["mean_gt_three"] is True
    assert golay["mean_lt_four"] is True
    assert got["golay_ok"] is True
    assert got["nrci_rows"] == 7
    assert got["nrci_ok"] == 7
    assert got["nrci_all"] is True
    assert got["nrci_transcendental_refused"] is True
    assert got["extended_primes"] == 24
    assert got["extended_primes_ok"] == 24
    assert got["extended_all"] is True
    assert got["reversible"] == {"verified": True}


def test_awareness_projections_protocols_optics_and_float_study_defect():
    got = _report()
    awareness = got["awareness"]
    assert awareness["rows"] == 7
    assert awareness["rows_ok"] == 7
    assert awareness["all_ok"] is True
    assert awareness["bits_lost"] == 48
    assert awareness["failures"] == []

    protocol = got["protocols"]["protocol_i"]
    assert protocol["width"] == 24
    assert protocol["n_steps"] == 10000
    assert protocol["standard_transitions"] == 19995
    assert protocol["standard_mean"] == "3999/2000"
    assert protocol["standard_max"] == 14
    assert protocol["gray_transitions"] == 10000
    assert protocol["gray_mean"] == "1/1"
    assert protocol["gray_max"] == 1
    assert protocol["standard_sequence_ok"] is True
    assert protocol["gray_sequence_ok"] is True
    assert protocol["ok"] is True
    assert got["protocols"]["protocol_ii"] == {
        "tests": 8, "summary_ok": True, "stored_only": True}
    assert got["protocols"]["protocol_iii"] == {
        "tests": 20, "summary_ok": True, "stored_only": True}
    assert got["protocols"]["protocol_iv"]["carriers"] == 100
    assert got["protocols"]["protocol_iv"]["summary_ok"] is True
    assert got["protocols"]["protocol_iv"]["persistence_refused"] is True

    null = got["optics"]["null"]
    assert null["targets"] == 9
    assert null["ordered_samples_ok"] == 9
    assert null["shuffled_differ"] == 9
    assert null["failures"] == []
    assert null["reflectance_lengths"] == {"rows": 18, "all_300": True}
    assert null["structure_lost_all"] is True
    tmm = got["optics"]["tmm"]
    assert tmm["targets"] == 11
    assert tmm["samples_ok"] == 11
    assert tmm["failures"] == []
    assert tmm["all_layers_200"] is True
    assert tmm["all_arrays_300"] is True

    study = got["float_study"]
    assert study["counts"] == {
        "primes": 30, "twin_primes": 15, "composites": 20,
        "constants_and_special": 7}
    assert study["counts_ok"] is True
    assert study["stream_rows"] == 57
    assert study["negative_stream_counts"] == 4
    assert study["sum_not_600"] == 57
    assert study["defect_ok"] is True
    assert study["fine_name"] == "alpha=1/137"
    assert study["fine_period"] == 68
    assert study["fine_hamming_weight"] == 13
    assert study["fine_active_bits"] == 29


def test_static_exactness_refusals_and_all_marks():
    report = _report()
    self_static = report["self_static"]
    assert self_static["float_literals"] == 0
    assert self_static["float_calls"] == 0
    assert self_static["float_sites"] == 0
    assert self_static["inexact_imports"] == []
    assert self_static["imports_supplied"] is False
    path = Path(E.__file__)
    assert exactness.module_float_sites(path) == {}
    assert exactness.module_certain_float_divisions(path) == ()
    refusals = report["refusals"]
    for key in (
            "float_entropy_refused", "float_comparative_means_refused",
            "tmm_optics_refused", "null_optics_refused",
            "shuffled_null_ordering_refused", "protocol_ii_iii_stored_only",
            "protocol_iv_persistence_refused", "nrci_transcendental_refused",
            "capped_periods_refused_as_measurement",
            "png_pixels_and_ds_store_refused", "wall_clock_time_refused",
            "supplied_scripts_not_run"):
        assert refusals[key] is True
    assert refusals["held_checks_run"] is False
    assert refusals["lean_verified"] is False
    marks = report["marks"]
    assert marks["declared"] == ["F1", "F2", "F3", "F4", "F5", "F6", "F7", "F8"]
    assert marks["met"] == marks["declared"]
    assert marks["missed"] == []
    assert marks["met_count"] == 8


def test_tool_three_english_routes_and_registered_study():
    tool = next(item for item in tb.TOOLS if item.name == "exact wobble")
    assert tool.module == "reasoning.exact_wobble"
    assert tool.study == "studies/EXACT_WOBBLE_STUDY.md"
    for question in (
            "what is in exact wobble",
            "show exact wobble audit",
            "exact integer wobble report"):
        assert tb.phrase_tool(question) == "tool exact wobble"
    got = tb.run_tool("tool exact wobble")
    assert got.ok, got.text
    assert "exact wobble: marks 8/8 met" in got.text
    assert got.figures["marks met"] == "8/8"
    assert got.figures["files"] == 14
    assert got.figures["mantissa identical"] is True
    assert got.figures["exact entries"] == 59
    assert got.figures["twin pairs"] == 12
    assert got.figures["Golay mean"] == "3433/1024"
    assert got.figures["awareness rows"] == 7
    assert got.figures["protocol I transitions"] == 19995
    assert got.figures["null ordered samples"] == 9
    assert got.figures["TMM samples"] == 11
    assert got.figures["float defect negatives"] == 4


def test_cli_marks_first_text_and_json():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._exact_wobble(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "F1-F8  8/8 met" in text
    assert "folder           14 files, 2656989 bytes" in text
    assert "mantissa         supplied copy identical to tree True" in text
    assert "exact study      59/59 entries" in text
    assert "extended         mantissa True" in text
    assert "marks met        8/8" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._exact_wobble(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["folder"]["sha256"] == (
        "f846800b2dff2e1e8ee8a58e00ddffbae66b796f76828d28e838010f77c80ab7")
    assert payload["exact_study"]["rows_ok"] == 59
    assert payload["extended"]["golay"]["unique"] == 2325
    assert payload["awareness"]["all_ok"] is True
    assert payload["protocols"]["protocol_i"]["standard_transitions"] == 19995
    assert payload["optics"]["tmm"]["samples_ok"] == 11
    assert payload["float_study"]["negative_stream_counts"] == 4
    assert E.folder_snapshot()["sha256"] == (
        "f846800b2dff2e1e8ee8a58e00ddffbae66b796f76828d28e838010f77c80ab7")


def test_study_register_and_manifest_records():
    study = (ROOT / "studies" / "EXACT_WOBBLE_STUDY.md").read_text(
        encoding="utf-8")
    assert "F1-F8" in study or "F1" in study
    assert (ROOT / "studies" / "EXACT_WOBBLE_STUDY.yaml").is_file()
    parent = (ROOT / "studies" / "WOBBLE_BIT_REVERSIBILITY_STUDY.md").read_text(
        encoding="utf-8")
    row = next(line for line in parent.splitlines()
               if line.startswith("| `Exact Integer Wobble/`"))
    assert row.endswith("| taken |")
    intake = (ROOT / "source_material" / "INTAKE.yaml").read_text(
        encoding="utf-8")
    assert "  - EXACT_WOBBLE_STUDY" in intake
    connected = (ROOT / "src" / "glm_universal" / "tests"
                 / "test_connected_machine.py").read_text(encoding="utf-8")
    assert '"exact_wobble"' in connected


if __name__ == "__main__":
    raise SystemExit(__import__("pytest").main([__file__, "-q"]))
