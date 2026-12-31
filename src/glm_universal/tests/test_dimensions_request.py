"""Tests for the supplied dimensions_aristotle `RequestProject` folder audit.

The audit reads the five supplied Lean files statically and compares them
with the current tree: the module chain, the docstring claims, the overlap
with what the tree already proves, the exact finite arithmetic and the
placement reading.  The marks R1-R8 are declared in
``DIMENSIONS_REQUEST_STUDY`` section 3 before the module exists.

*Created 21 December 2026 (Phase 437).*
*Altered 31 December 2026 (Phase 544): `Attention.lean` and `HiddenMemory.lean`
are added to the tree and imported by `AxiomAuditAll.lean`, so the checks read
444 Lean files and 442 audit imports.*
*Altered 31 December 2026 (Phase 540): the four supplied modules are now
installed in the tree and imported by `AxiomAuditAll.lean`.*
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from glm_universal.reasoning import dimensions_request as DR
from glm_universal.reasoning import exactness
from glm_universal.reasoning import idle_parts as ip
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


@pytest.fixture(scope="module")
def report():
    return DR.report()


def test_marks_declared_before_the_figures(report):
    assert [name for name, _ in DR.MARKS] == [
        "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
    assert report["marks"] == {"marks": 8, "met": 8, "missed": []}
    got = DR.marks(report)
    assert [name for name, _, _ in got] == [
        "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
    assert all(held for _, _, held in got)
    for name, statement, _held in got:
        assert statement == dict(DR.MARKS)[name]


def test_folder_classified_with_digest_unchanged(report):
    folder = report["folder"]
    assert folder["files"] == 6
    assert folder["bytes"] == 66396
    assert folder["digest"] == DR.FOLDER_DIGEST
    assert folder["digest_same_after"] is True
    assert folder["kinds"] == {"gitkeep": 1, "lean": 5}
    entries = {row["path"]: row for row in folder["entries"]}
    assert entries[".gitkeep"]["bytes"] == 0
    assert entries[".gitkeep"]["kind"] == "gitkeep"
    assert sorted(entries) == [
        ".gitkeep", "GLM/Bounds.lean", "GLM/Golay.lean",
        "GLM/GolayOptimal.lean", "GLM/Mirror.lean", "Main.lean"]
    assert DR.folder_digest() == DR.FOLDER_DIGEST
    assert DR.folder_path().is_dir()


def test_static_lean_audit_of_the_five_files(report):
    lean = report["lean"]
    by_file = lean["by_file"]
    assert [row["file"] for row in lean["files"]] == list(DR.LEAN_FILES)
    assert [by_file[name]["lines"] for name in DR.LEAN_FILES] == [
        24, 378, 136, 384, 486]
    assert [by_file[name]["declarations"] for name in DR.LEAN_FILES] == [
        0, 17, 23, 34, 25]
    totals = lean["totals"]
    assert totals["lines"] == 1408
    assert totals["declarations"] == 99
    assert totals["sorry"] == 0 and totals["admit"] == 0
    assert totals["axiom"] == 0
    assert totals["native_decide"] == 8
    assert totals["raw_native_decide_hits"] == 9
    assert by_file["GLM/Golay.lean"]["native_decide"] == 8
    for name in ("GLM/Bounds.lean", "GLM/Golay.lean",
                 "GLM/GolayOptimal.lean", "GLM/Mirror.lean"):
        assert by_file[name]["module_header"] is True
        assert by_file[name]["namespaces"] == ["GLM"]
        assert by_file[name]["native_decide"] == (
            8 if name == "GLM/Golay.lean" else 0)
    assert by_file["GLM/Bounds.lean"]["imports"] == ["Mathlib"]
    assert by_file["GLM/Golay.lean"]["imports"] == [
        "RequestProject.GLM.Bounds"]
    assert by_file["GLM/GolayOptimal.lean"]["imports"] == [
        "RequestProject.GLM.Golay"]
    assert by_file["GLM/Mirror.lean"]["imports"] == [
        "RequestProject.GLM.GolayOptimal"]
    assert by_file["Main.lean"]["declarations"] == 0
    assert by_file["Main.lean"]["imports"] == ["Mathlib"]


def test_docstring_claims_are_declared(report):
    by_file = report["lean"]["by_file"]
    for name in ("GLM/Bounds.lean", "GLM/GolayOptimal.lean",
                 "GLM/Mirror.lean"):
        assert by_file[name]["doc_missing"] == []
        assert len(by_file[name]["doc_names"]) == (
            6 if name == "GLM/Bounds.lean" else 8)
    golay = by_file["GLM/Golay.lean"]
    assert golay["doc_missing"] == []
    assert len(golay["doc_names"]) == 6
    assert all(golay["doc_names"].values())
    assert "golay_optimal" in by_file["GLM/GolayOptimal.lean"]["names"]
    assert "golay_weight_enumerator" in \
        by_file["GLM/GolayOptimal.lean"]["names"]
    assert "card_golaySextet" in by_file["GLM/Mirror.lean"]["names"]
    assert "side_info_floor_universal" in \
        by_file["GLM/Mirror.lean"]["names"]


def test_tree_comparison_and_no_qualified_clash(report):
    tree = report["tree"]
    assert tree["targets_free"] == 0
    assert tree["installed"] is True
    assert tree["installed_and_audited"] is True
    assert all(target["exists"] is True for target in tree["targets"])
    assert [target["target"] for target in tree["targets"]] == [
        "RequestProject/GLM/Bounds.lean",
        "RequestProject/GLM/Golay.lean",
        "RequestProject/GLM/GolayOptimal.lean",
        "RequestProject/GLM/Mirror.lean"]
    assert all(value is True for value in tree["audit"]["names"].values())
    assert tree["audit"]["imports"] == 442
    assert tree["supplied_declarations"] == 99
    assert tree["bare_overlap"] == 15
    assert tree["clashes_count"] == 0
    assert tree["tree_lean_files"] == 444
    rows = {row["name"]: row for row in tree["overlap_rows"]}
    assert rows["golay_optimal"]["supplied_qualified"] == "GLM.golay_optimal"
    assert "GLM.Golay24.golay_optimal" in \
        rows["golay_optimal"]["tree_qualified"]
    assert rows["golay_optimal"]["clash"] is False
    assert "RequestProject/GLM/DesignedSubstrate.lean" in \
        rows["golay_optimal"]["tree_files"]
    related = {row["file"]: row for row in tree["related"]}
    assert len(related) == 7
    for row in related.values():
        assert row["exists"] is True and row["lines"] > 0
    assert related["DesignedSubstrate.lean"]["namespace"] == "GLM.Golay24"
    assert related["DesignedSubstrate.lean"]["lines"] == 499
    assert related["Golay/Sextet.lean"]["declarations"] == 39


def test_headline_overlap_with_the_tree(report):
    headlines = report["headlines"]
    assert headlines["headlines"] == 8
    assert headlines["proved_in_tree"] == 4
    assert headlines["new"] == 4
    assert headlines["all_hold"] is True
    rows = {row["name"]: row for row in headlines["rows"]}
    proved = {"golay_optimal", "negative_space_floor",
              "weight4_resolvable_le", "golay_weight_enumerator"}
    new = {"successProb_le_qpBound", "card_mul_ballVol_le_side_info",
           "side_info_floor_universal", "golay_side_info_needs_six"}
    for name in proved:
        assert rows[name]["status"] == "proved in tree"
        assert rows[name]["tree_declared"] is True
    for name in new:
        assert rows[name]["status"] == "new"
        assert rows[name]["tree_file"] is None
        assert rows[name]["tree_declared"] is False
        assert rows[name]["holds"] is True
    assert rows["weight4_resolvable_le"]["tree_name"] == \
        "weight4_resolved_le_4096"
    assert rows["golay_optimal"]["tree_file"] == \
        "RequestProject/GLM/DesignedSubstrate.lean"
    assert rows["golay_weight_enumerator"]["tree_file"] == \
        "RequestProject/GLM/GolayWeightEnum.lean"


def test_finite_arithmetic_holds_exactly(report):
    numbers = report["numbers"]
    assert numbers["all_hold"] is True
    assert all(numbers["checks"].values())
    assert numbers["enumerator_sum"] == 4096
    assert numbers["comb_row"] == [1, 24, 276, 2024, 10626]
    assert numbers["small_ball"] == 2325
    assert numbers["sextets"] == 1771
    assert numbers["floor_words"] == 7254016
    assert numbers["total_words"] == 16777216
    assert numbers["weight4_pairs"] == 43524096
    assert numbers["share"] == "1771/4096"
    assert numbers["share_percent_2dp"] == "43.24%"
    assert numbers["share_per_mille"] == "43.2%"
    assert numbers["weight4_share"] == "1/6"
    assert numbers["bits_4"] == 2 and numbers["bits_6"] == 3
    assert numbers["enumerator"][1] == {"weight": 8, "count": 759}
    assert DR._percent(432) == "43.2%"
    assert DR._percent4(4324) == "43.24%"


def test_placement_reading(report):
    place = report["place"]
    assert place["targets_free"] == 0 and place["targets_total"] == 4
    assert place["toolchain_item"] == "leanprover/lean4:v4.28.0"
    assert place["toolchain_tree"] == "leanprover/lean4:v4.28.0"
    assert place["toolchain_equal"] is True
    assert place["lakefile_present"] is True
    assert place["lake_manifest_present"] is True
    assert place["main_declarations"] == 0
    assert place["main_imports"] == ["Mathlib"]
    assert place["tree_root_main"] is False
    assert place["tree_glm_main"] is False
    assert place["tree_lean_files"] == 444
    assert place["audit_imports"] == 442
    assert place["files_installed"] is True
    assert place["lean_verified"] is False


def test_report_exact_unmodified_and_refusals(report):
    static = report["static"]
    assert static["float_sites"] == {}
    assert static["certain_float_divisions"] == []
    assert static["imports_supplied"] is False
    assert static["inexact_imports"] == []
    assert static["register"]["row_found"] is True
    assert static["register"]["verdict"] == "taken"
    folder = report["folder"]
    assert DR.folder_digest() == folder["digest"] == DR.FOLDER_DIGEST
    path = DR.folder_path() / "GLM/GolayOptimal.lean"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == \
        {row["path"]: row["sha256"] for row in folder["entries"]}[
            "GLM/GolayOptimal.lean"]
    assert report["refusals"] == {
        "held_checks_run": False, "stored_measurement_not_retaken": True,
        "lean_verified": False, "supplied_module_imported": True}
    assert len(json.dumps(report, default=str)) > 500
    module = Path(DR.__file__).resolve()
    assert exactness.module_float_sites(module) == {}
    assert exactness.module_certain_float_divisions(module) == ()


def test_tool_cli_routes_and_idle_parts(report):
    tool = tool_named("dimensions request")
    assert tool is not None
    assert tool.module == "reasoning.dimensions_request"
    assert Path(tool.study).exists()
    got = run_tool("tool dimensions request")
    assert got.ok, got.text
    assert got.text.startswith("dimensions request: marks 8/8 met.")
    assert "folder answer" in got.text
    assert "folder: 6 files" in run_tool(
        "tool dimensions request files").text
    assert "Lean files:" in run_tool("tool dimensions request lean").text
    claims = run_tool("tool dimensions request claims").text
    assert "docstring claims" in claims
    assert "headline overlap" in claims
    assert "numbers:" in run_tool("tool dimensions request numbers").text
    place = run_tool("tool dimensions request place").text
    assert "placement:" in place and "files installed (True)" in place
    bad = run_tool("tool dimensions request nonsense")
    assert bad.ok is False and "refused" in bad.text
    assert len(DR.topic_lines(report, "files")) == 1
    assert len(DR.topic_lines(report, "claims")) == 3
    assert len(DR.topic_lines(report, "place")) == 2
    assert len(DR.topic_lines(report, "")) == 8
    assert phrase_tool("show the dimensions request") == \
        "tool dimensions request"
    assert phrase_tool("does the dimensions request stand") == \
        "tool dimensions request"
    assert phrase_tool("is the dimensions request in the tree") == \
        "tool dimensions request place"
    assert phrase_tool("what are the dimensions request claims") == \
        "tool dimensions request claims"
    assert "dimensions request" not in ip.report()["idle_tools"]
