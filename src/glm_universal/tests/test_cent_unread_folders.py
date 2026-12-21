"""Tests for the Phase 417 audit of the cent compiler's unread folders.

*Created 20 December 2026 (Phase 417).*

The pre-registered marks are P1, R1, C1, C2, A1 and I1 in
``studies/CENT_UNREAD_FOLDERS_STUDY.md``.  This file checks the four module
marks P1-C2, exactness, the supplied item snapshot, the D23 register update,
the three tools, their English routes and the CLI.
"""
from __future__ import annotations

import contextlib
import io
import json
from pathlib import Path

import pytest

from glm_universal import tools
from glm_universal.reasoning import cent_unread_folders as unread
from glm_universal.reasoning import exactness
from glm_universal.reasoning import item_depth
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_the_four_module_marks_are_met():
    report = unread.report()
    assert report["marks"] == {
        "marks": 4, "met": ["P1", "R1", "C1", "C2"], "missed": []}
    assert report["folders"] == ["patches", "review", "tools"]


def test_the_patches_folder_is_exact_and_d10_is_applied():
    p = unread.report()["patches"]
    assert p["files"] == 4
    assert p["d10_sections"] == 343
    assert p["d10_mode_only"] == 314
    assert p["d10_changed"] == 29
    assert p["d10_hunks"] == 73
    assert len(p["d10_new_files"]) == 7
    assert p["d10_new_files"] == sorted(unread.NEW_FILES)
    assert p["new_files_missing"] == []
    assert p["d8_subset"] is True
    assert p["d9_subset"] is True
    assert p["d10_is_superset"] is True
    rev = p["reverse_dry_run"]
    assert rev["exit"] == 0
    assert rev["checked_files"] == 339
    assert rev["failed_hunks"] == 0
    assert rev["dropped_ds_store_sections"] == 4
    assert rev["dropped"] == sorted([
        ".DS_Store", "cent_compiler/.DS_Store",
        "docs/.DS_Store", "examples/.DS_Store"])
    assert rev["clean"] is True
    assert p["stats"]["d8_origination.patch"]["changed"] == 11
    assert p["stats"]["d9_origination.patch"]["changed"] == 22


def test_the_refutation_ledger_is_internally_consistent():
    f = unread.report()["refutations"]
    assert f["schema"] == "cent-tier-d-ledger/1"
    assert f["generator"] == "tier-d-witness-search"
    assert f["ok"] is True
    assert f["summary"] == {
        "instances": 13, "generated_negatives": 8,
        "hand_declared_negatives": 6, "exceeds_hand_declared": True,
        "derived_obligations": 10, "authored_obligations": 0,
        "retired_leads": 1,
    }
    assert len(f["instances"]) == 13
    assert len(f["negatives"]) == 8
    assert len(f["obligations"]) == 10
    assert len(f["retired_leads"]) == 1
    assert f["kind_counts"] == {
        "observable-separation": 8, "bounded-state": 1,
        "mean-reconstruction": 1}
    assert f["retired_ids"] == ["nematic-q-tensor-bounding-box"]
    assert all(row["schema"] == "cent-tier-d-witness/1"
               and row["different"] is True for row in f["negative_rows"])
    assert all(row["schema"] == "cent-tier-d-obligation/1"
               and row["authored"] is False for row in f["obligation_rows"])
    assert f["all_checks"] is True


def test_the_capability_registry_and_transfer_lookup_reconcile():
    report = unread.report()
    c = report["capabilities"]
    assert c["schema"] == "cent-capabilities/1"
    assert c["atomic_count"] == 29
    assert c["composite_count"] == 12
    assert len(c["contracts"]) == 41
    assert set(c["atomic"]) | set(c["composite"]) == set(c["contracts"])
    assert c["status_counts"]["implemented_tested"] == 41
    assert c["tier_counts"] == {
        "classical": 13, "conservative": 8, "continuum": 5,
        "stochastic_topological": 3}
    assert c["contract_status"]["scale"] == "implemented_tested"
    assert c["contract_status"]["sqrt"] == "implemented_tested"
    assert c["contract_status"]["div"] == "implemented_tested"
    rec = report["reconciliation"]
    assert rec["known_transfer_count"] == 10
    assert "scale" in rec["registry_not_in_transfer"]
    assert "sqrt" not in rec["registry_not_in_transfer"]
    assert "div" not in rec["registry_not_in_transfer"]
    assert rec["probes"]["scale"]["status"] == "refused"
    assert "unknown operation contract" in rec["probes"]["scale"]["reason"]
    assert rec["probes"]["sqrt"]["ok"] is True
    assert rec["probes"]["sqrt"]["mechanism"] == "log-domain-sqrt"
    assert (rec["probes"]["sqrt"]["passed"], rec["probes"]["sqrt"]["vectors"]) == (3, 3)
    assert rec["probes"]["div"]["ok"] is True
    assert rec["probes"]["div"]["mechanism"] == "log-domain-arithmetic"
    assert (rec["probes"]["div"]["passed"], rec["probes"]["div"]["vectors"]) == (3, 3)
    assert rec["scale_mismatch"] is True
    assert rec["all_checks"] is True


def test_no_float_reaches_the_report_and_the_module_has_no_float_site():
    assert exactness.module_float_sites(Path(unread.__file__)) == {}
    report = unread.report()

    def walk(value) -> None:
        assert not isinstance(value, float), value
        if isinstance(value, dict):
            for key, item in value.items():
                walk(key)
                walk(item)
        elif isinstance(value, (list, tuple)):
            for item in value:
                walk(item)

    walk(report)
    json.dumps(report, sort_keys=True)


def test_the_supplied_item_is_unchanged():
    report = unread.report()
    assert report["supplied_unchanged"] is True
    snap = unread.item_snapshot()
    assert report["item"] == snap
    assert snap["files"] > 0 and snap["bytes"] > 0
    assert len(str(snap["sha256"])) == 64


def test_the_d23_register_moves_the_three_folders_to_taken():
    text = (Path(__file__).resolve().parents[3]
            / "studies" / "CENT_WHEELS_STUDY.md").read_text(encoding="utf-8")
    register = item_depth.register(text)
    for folder in ("patches", "review", "tools"):
        assert register.get(folder) == "taken", (folder, register.get(folder))


def test_the_three_tools_and_english_routes_answer_with_the_marks_first():
    assert phrase_tool("show the compiler patches") == "tool compile patches"
    assert phrase_tool("were the cent compiler patches applied") == (
        "tool compile patches")
    assert phrase_tool("show the compiler capability registry") == (
        "tool compile capabilities")
    assert phrase_tool("what operations can the cent compiler implement") == (
        "tool compile capabilities")
    assert phrase_tool("show the compiler refutation ledger") == (
        "tool compile refutations")
    assert phrase_tool("what does the cent compiler refute") == (
        "tool compile refutations")
    for topic in ("patches", "capabilities", "refutations"):
        assert tool_named(f"compile {topic}") is not None
        got = run_tool(f"tool compile {topic}")
        assert got.ok
        assert got.text.startswith(
            f"compile {topic}: marks 4/4 met.")
        assert got.figures["marks"]["missed"] == []
    caps = run_tool("tool compile capabilities").text
    assert "scale is implemented_tested" in caps
    assert "unknown operation contract" in caps
    refs = run_tool("tool compile refutations").text
    assert "nematic-q-tensor-bounding-box" in refs
    patches = run_tool("tool compile patches").text
    assert "343 sections" in patches
    assert "339 files" in patches


def test_cli_prints_the_marks_first_and_the_json_parses():
    class Args:
        json = False

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_folders(Args()) == 0
    text = out.getvalue()
    assert "the marks, declared before the figures" in text
    assert "P1  met" in text
    assert "patches:" in text
    assert "refutations:" in text
    assert "capabilities:" in text
    assert "marks met            4/4" in text

    class JsonArgs:
        json = True

    out = io.StringIO()
    with contextlib.redirect_stdout(out):
        assert tools._compile_folders(JsonArgs()) == 0
    payload = json.loads(out.getvalue())
    assert payload["marks"]["missed"] == []
    assert payload["figures"]["patches"]["d10_sections"] == 343
    assert payload["figures"]["reconciliation"]["scale_mismatch"] is True


if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-q"]))
