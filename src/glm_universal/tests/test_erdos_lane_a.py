"""``erdos_lefttosolve_study`` Lane A: exact finite work and logged limits.

Created 17 December 2026 (Phase 330).  The marks are those of
``studies/ERDOS_LANE_A_STUDY.md`` §3, declared before the module and tool.
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.constants import source_material_item
from glm_universal.reasoning import erdos_lane_a as el
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool, tool_named


def test_survey_briefs_and_verdicts():
    report = el.lane_a_report()
    rows = report["briefs"]["rows"]
    assert [r["id"] for r in rows] == [
        "Erdos707", "Erdos672", "Erdos1084", "Erdos723"]
    for row in rows:
        assert row["brief_exists"] is True
        assert row["ok"] is True
        supplied = source_material_item(
            f"erdos_lefttosolve_study/raw/{row['raw']}")
        assert supplied.is_file()
        text = supplied.read_text(encoding="utf-8")
        assert ("STATUS: ALREADY SOLVED" in text) == (row["id"] != "Erdos723")
    assert [r["solved_upstream"] for r in el.SURVEY] == [True, True, True, False]
    assert rows[0]["pr"] == "5054" and rows[1]["pr"] == "902"
    assert rows[2]["pr"] == "7646" and rows[3]["pr"] == ""
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A1"] is True


def test_sidon_box_and_singer_sets():
    box = el.sidon_enumeration()
    assert box["counts"] == {"1": 9, "2": 36, "3": 68}
    assert box["total"] == 113
    assert el.is_sidon((0, 1, 3)) is True
    assert el.is_sidon((0, 1, 2)) is False
    assert el.perfect_difference_set(7, (0, 1, 3)) is True
    assert el.perfect_difference_set(7, (0, 1, 2)) is False
    singer = el.singer_checks()
    assert singer["all_ok"] is True
    assert [r["v"] for r in singer["rows"]] == [7, 13]
    assert [r["size"] for r in singer["rows"]] == [3, 4]
    report = el.lane_a_report()
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A2"] is True


def test_oblath_finite_products():
    report = el.lane_a_report()
    oblath = report["oblath"]
    assert len(oblath["pairs"]) == 4
    assert [p["checked"] for p in oblath["pairs"]] == [139, 139, 139, 139]
    assert oblath["total_checked"] == 556
    assert oblath["total_violations"] == 0
    assert all(not p["violations"] for p in oblath["pairs"])
    assert oblath["pairs"][0]["sample"]["product"] == 120
    assert oblath["pairs"][1]["sample"]["product"] == 6
    assert el.is_perfect_lth_power(64, 2) is True
    assert el.is_perfect_lth_power(120, 2) is False
    assert el.is_perfect_lth_power(27, 3) is True
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A3"] is True


def test_harborth_identity_and_lattice_cases():
    report = el.lane_a_report()
    harborth = report["harborth"]
    assert len(harborth["rows"]) == 12
    assert harborth["all_identity"] is True
    assert harborth["all_points_match"] is True
    assert harborth["all_edges_match"] is True
    first, last = harborth["rows"][0], harborth["rows"][-1]
    assert (first["n"], first["N"], first["edges"], first["value"]) == (
        1, 7, 12, 12)
    assert (last["n"], last["N"], last["edges"], last["value"]) == (
        12, 469, 1332, 1332)
    assert el.harborth_identity(12) is True
    assert el.hex_unit_edges(2) == 42
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A4"] is True


def test_prime_power_orders_logs_and_trap():
    report = el.lane_a_report()
    pp = report["prime_powers"]
    assert pp["prime_powers"] == [2, 3, 4, 5, 7, 8, 9, 11]
    assert pp["non_prime_powers"] == [6, 10]
    assert pp["bruck_ryser_excluded"] == [6]
    assert pp["stalled"] == [10]
    assert el.bruck_ryser_excludes(6) is True
    assert el.bruck_ryser_excludes(10) is False
    assert el.sum_of_two_squares(10) == (1, 3)
    assert el.sum_of_two_squares(6) is None
    logs = report["logs"]
    assert logs["counts"] == {
        "refusal": 4, "stall": 1, "trap": 1, "wrong_result": 0}
    assert logs["wrong_results"] == []
    kinds = [e["kind"] for e in logs["events"]]
    assert kinds.count("refusal") == 4
    assert kinds.count("stall") == 1 and kinds.count("trap") == 1
    assert any("Lam-Thiel-Swiercz" in e["what"] for e in logs["events"])
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A5"] is True


def test_tool_route_and_phrase():
    got = run_tool("tool erdos lane")
    assert got.ok, got.text
    assert "marks 6/6 met" in got.text
    assert "Erdos707" in got.text and "Erdos723" in got.text
    assert got.figures["marks"] == "6/6"
    assert got.figures["candidates"] == 4
    assert got.figures["sidon_sets"] == 113
    assert got.figures["ap_checks"] == 556
    assert got.figures["harborth_cases"] == 12
    assert got.figures["stalled_orders"] == [10]
    assert got.figures["wrong_results"] == 0
    assert tool_named("erdos lane") is not None
    refused = run_tool("tool erdos lane extra")
    assert not refused.ok and "refused" in refused.text
    assert phrase_tool("run the erdos lane a study") == "tool erdos lane"
    assert phrase_tool("erdos lane a") == "tool erdos lane"
    assert phrase_tool("run lane a on the erdos problems") == "tool erdos lane"


def test_failed_finite_check_is_logged_as_wrong_result(monkeypatch):
    real = el.is_perfect_lth_power

    def fake(value, degree):
        if (value, degree) == (120, 2):
            return True
        return real(value, degree)

    monkeypatch.setattr(el, "is_perfect_lth_power", fake)
    report = el.lane_a_report()
    assert report["oblath"]["total_violations"] == 1
    assert report["logs"]["counts"]["wrong_result"] == 1
    wrong = report["logs"]["wrong_results"]
    assert len(wrong) == 1
    assert wrong[0]["candidate"] == "Erdos672"
    assert wrong[0]["kind"] == "wrong_result"
    assert "120" in wrong[0]["what"]
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["A3"] is False and marks["A5"] is False
    assert report["holds"] is False


def test_report_holds_and_no_float_sites():
    report = el.lane_a_report()
    assert report["holds"] is True
    assert report["held"] == report["of"] == 6
    assert exactness.module_float_sites(Path(el.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(el.__file__))
