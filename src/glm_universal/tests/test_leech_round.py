"""Tests for the supplied leechlean round folder `2_LEECHLEAN_STUDY` audit.

The audit reads the supplied round folder as text and JSON only and checks,
against the current tree, the folder classification and digest, the claimed
port, the Lean half, the logs and record, the stored report's arithmetic and
the 15 questions and 6 controls.  The marks R1-R8 are declared in
``LEECH_ROUND_STUDY`` section 3 before the module exists.

*Created 21 December 2026 (Phase 436).*
*Altered 31 December 2026 (Phase 544): the Lean tree now holds 444 files after
`Attention.lean` and `HiddenMemory.lean` are added.*
*Altered 31 December 2026 (Phase 540): the four supplied dimensions_aristotle
modules are installed.*
"""

from __future__ import annotations

import hashlib
import json
from pathlib import Path

import pytest

from glm_universal.reasoning import exactness
from glm_universal.reasoning import idle_parts as ip
from glm_universal.reasoning import leech_round as LR
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


@pytest.fixture(scope="module")
def report():
    return LR.report()


def test_marks_declared_before_the_figures(report):
    assert [name for name, _ in LR.MARKS] == [
        "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
    assert report["marks"] == {"marks": 8, "met": 4,
                               "missed": ["R2", "R4", "R6", "R7"]}
    got = LR.marks(report)
    assert [name for name, _, _ in got] == [
        "R1", "R2", "R3", "R4", "R5", "R6", "R7", "R8"]
    assert dict((name, held) for name, _, held in got) == {
        "R1": True, "R2": False, "R3": True, "R4": False,
        "R5": True, "R6": False, "R7": False, "R8": True}
    for name, statement, _held in got:
        assert statement == dict(LR.MARKS)[name]


def test_folder_classified_with_digest_unchanged(report):
    folder = report["folder"]
    assert folder["files"] == 25
    assert folder["bytes"] == 646404
    assert folder["digest"] == LR.FOLDER_DIGEST
    assert folder["digest_same_after"] is True
    assert folder["kinds"] == {
        "json": 1, "lean": 6, "log": 2, "md": 3, "patch": 1, "py": 7,
        "txt": 2, "webloc": 1, "yaml": 2}
    assert len(folder["entries"]) == 25
    assert LR.folder_digest() == LR.FOLDER_DIGEST
    assert LR.folder_report()["files"] == 25
    assert LR.folder_path().is_dir()


def test_claimed_port_is_absent_from_the_tree(report):
    port = report["port"]
    rows = {row["tree"]: row for row in port["rows"]}
    assert len(rows) == 8
    assert port["same"] == 0 and port["different"] == 2
    assert port["absent"] == 6
    leech = rows["src/glm_universal/reasoning/leech_lean.py"]
    assert leech["status"] == "different"
    assert leech["supplied_lines"] == 916 and leech["supplied_bytes"] == 34838
    assert leech["tree_lines"] == 403
    assert "part" in str(leech["tree_first_line"]).lower()
    for name in ("leech_lean_tools.py", "leech_lean_study.py",
                 "_data/leech_lean_core.json.gz"):
        assert rows["src/glm_universal/reasoning/" + name]["status"] == \
            "absent"
    for name in ("test_leech_lean_tools.py", "test_leech_lean_study.py",
                 "test_leechlean_in_glm.py"):
        assert rows["src/glm_universal/tests/" + name]["status"] == \
            "absent"
    assert rows["src/glm_universal/tests/test_leech_lean.py"]["status"] == \
        "different"
    assert port["tool_present"] is False
    assert port["routes"] == 0
    assert port["cases_mentions"] == 0
    assert port["provisional_mentions"] == 0
    assert port["patch"] == {"sections": 37, "new_files": 13,
                             "binary_files": 2}
    assert port["tree_lean_files"] == 444
    assert port["summary_claims_442"] is True
    assert tool_named("leechlean") is None


def test_lean_half_stands_in_the_tree(report):
    lean = report["lean"]
    rows = {row["name"]: row for row in lean["files"]}
    assert list(rows) == list(LR.LEAN_FILES)
    assert rows["LeechLeanCodec.lean"]["status"] == "different"
    for name in ("LeechLeanGolay.lean", "Derivability.lean",
                 "NextTerm.lean", "RuleThirtyBits.lean",
                 "SporadicOrderCheck.lean"):
        assert rows[name]["status"] == "same"
        assert rows[name]["tree_exists"] is True
    codec = lean["codec"]
    assert codec["supplied_misspelled"] is True
    assert codec["tree_fixed"] is True
    assert "RequestProject.GLM.IntakeChecks.LechLeanGolay" in \
        codec["supplied_imports"]
    assert "RequestProject.GLM.IntakeChecks.LeechLeanGolay" in \
        codec["tree_imports"]
    assert all(lean["audit_imports"].values())
    totals = lean["totals"]
    assert totals["declarations"] == 98
    assert totals["sorry"] == 0 and totals["admit"] == 0
    assert totals["axiom"] == 0 and totals["native_decide"] == 0
    assert totals["raw_sorry_hits"] == 2
    assert totals["raw_native_decide_hits"] == 6
    assert totals["lines"] == 1434


def test_logs_and_record_contradict_the_compile_claim(report):
    record = report["record"]
    assert record["logs"]["codec_compile"] == "EXIT 137"
    assert record["logs"]["codec_exit_137"] is True
    assert record["logs"]["complete"].startswith("ABORT")
    assert record["logs"]["complete_aborted"] is True
    assert record["summary"]["says_both_compiled"] is True
    assert record["summary"]["says_codec_open"] is True
    assert record["summary"]["says_chain_unfinished"] is True
    assert record["study"]["i2_pending"] is True
    assert record["study"]["i4_pending"] is True
    assert record["study"]["declared"] == ["I1", "I2", "I3", "I4"]
    assert record["study"]["met"] == ["I1", "I3"]
    assert record["record"]["stage"] == "tested"
    assert record["record"]["gaps"] == 3
    assert len(record["record"]["gap_lines"]) == 3
    assert record["record"]["next_step_mentions_codec"] is True
    assert record["check"]["records"] == 45
    assert record["check"]["errors"] == 53
    assert record["check"]["notes"] == 8
    assert record["check"]["verdict"] == "FAILED"


def test_stored_report_arithmetic_is_consistent(report):
    stored = report["stored"]
    assert stored["grades_right"] == 15 and stored["grades_total"] == 15
    assert stored["baseline_refused"] == 15
    assert stored["baseline_right"] == 0
    assert stored["right"] == 15 and stored["wrong"] == 0
    assert stored["control_refused"] == 5
    assert stored["control_flagged"] == 1
    assert stored["control_answered"] == 0
    assert stored["part_per_mille"] == 425
    assert stored["move_per_mille"] == 516
    assert stored["part_percent"] == "42.5%"
    assert stored["move_percent"] == "51.6%"
    assert stored["margin_per_mille"] == 91
    assert stored["stored_part_top1"] == "42.5%"
    assert stored["stored_move_top1"] == "51.6%"
    assert stored["stored_margin"] == 91
    assert stored["checks_match"] is True
    assert stored["counts_match"] is True
    assert stored["percentages_match"] is True
    assert all(stored["figure_tokens"].values())
    assert stored["all_checks_hold"] is True
    assert stored["consistent"] is True


def test_questions_and_controls_are_refused_on_the_current_surface(report):
    questions = report["questions"]
    assert questions["questions"] == 15
    assert questions["distinct_commands"] == 12
    assert questions["answered"] == 0 and questions["refused"] == 15
    assert all(item["in_source"] for item in questions["items"])
    assert all(item["outcome"] == "refused"
               for item in questions["items"])
    assert all("no tool named" in item["reply"]
               for item in questions["items"])
    assert questions["controls"] == 6
    assert questions["controls_refused"] == 6
    assert questions["controls_flagged"] == 0
    assert questions["controls_held"] == 5
    assert questions["flagged_control_flagged"] is False
    flagged = [item for item in questions["control_items"]
               if item["id"] == "n5_corrupted_as_clean"]
    assert len(flagged) == 1
    assert flagged[0]["expected"] == "flagged"
    assert flagged[0]["outcome"] == "refused"
    assert flagged[0]["held"] is False
    assert all(item["in_source"] for item in questions["control_items"])


def test_supplied_python_static_exactness(report):
    python = report["python"]
    rows = {row["name"]: row for row in python["files"]}
    assert len(rows) == 7
    assert python["exact_files"] == 6
    for name in ("leech_lean.py", "leech_lean_tools.py",
                 "leech_lean_study.py", "test_leech_lean.py",
                 "test_leech_lean_tools.py", "test_leech_lean_study.py"):
        assert rows[name]["float_sites"] == {}
        assert rows[name]["certain_float_divisions"] == 0
    battery = rows["test_leechlean_in_glm.py"]
    assert battery["float_sites"] != {}
    assert battery["imports_numpy"] is True
    assert python["imports_numpy"] == 1
    assert rows["leech_lean.py"]["imports_random"] is True
    assert rows["leech_lean_study.py"]["imports_random"] is True
    assert python["imports_random"] == 2


def test_report_exact_unmodified_and_refusals(report):
    static = report["static"]
    assert static["float_sites"] == {}
    assert static["certain_float_divisions"] == []
    assert static["imports_supplied"] is False
    assert static["inexact_imports"] == []
    assert static["register"]["row_found"] is True
    assert static["register"]["verdict"] == "taken"
    path = LR.folder_path()
    folder = report["folder"]
    assert LR.folder_digest() == folder["digest"] == LR.FOLDER_DIGEST
    assert hashlib.sha256((path / "leechlean_report.json").read_bytes()
                          ).hexdigest() == report["stored"]["sha256"]
    assert report["refusals"] == {
        "held_checks_run": False, "stored_measurement_not_retaken": True,
        "lean_verified": False, "supplied_module_imported": False}
    assert len(json.dumps(report, default=str)) > 500
    module = Path(LR.__file__).resolve()
    assert exactness.module_float_sites(module) == {}
    assert exactness.module_certain_float_divisions(module) == ()


def test_tool_cli_routes_and_idle_parts(report):
    tool = tool_named("leech round")
    assert tool is not None
    assert tool.module == "reasoning.leech_round"
    assert Path(tool.study).exists()
    got = run_tool("tool leech round")
    assert got.ok, got.text
    assert got.text.startswith(
        "leech round: marks 4/8 met, missed R2, R4, R6, R7")
    assert "round answer" in got.text
    assert "round answer" not in run_tool("tool leech round files").text
    assert "folder: 25 files" in run_tool("tool leech round files").text
    assert "claimed port" in run_tool("tool leech round port").text
    assert "Lean half" in run_tool("tool leech round lean").text
    report_text = run_tool("tool leech round report").text
    assert "stored report" in report_text
    assert "questions answered 0/15" in \
        run_tool("tool leech round questions").text
    bad = run_tool("tool leech round nonsense")
    assert bad.ok is False and "refused" in bad.text
    assert len(LR.topic_lines(report, "port")) == 1
    assert len(LR.topic_lines(report, "")) == 9
    assert phrase_tool("show the leechlean round") == "tool leech round"
    assert phrase_tool("does the leechlean round stand") == "tool leech round"
    assert phrase_tool("is the leechlean port in the tree") == \
        "tool leech round port"
    assert phrase_tool("what are the leechlean round questions") == \
        "tool leech round questions"
    assert "leech round" not in ip.report()["idle_tools"]
