"""The ARC_AGI item: the exact ARC_50 relation graph and the 04 folder evidence.

Created 16 December 2026 (Phase 312).  The marks are those of
``studies/ARC_AGI_STUDY.md`` §3, declared before the module and tool existed.

*Last altered 23 December 2026 (Phase 494: the live solver tally over the 50 stored tasks is 10 right, 0 wrong and 40 refused after the line-drawing operator ``lines_to_hub`` of ``COLOUR_INDUCTION_STUDY.md`` §17 adds ``d43fd935``; mark G6's recorded tally is restated, dated).*

*Last altered 23 December 2026 (Phase 493: the live solver tally over the 50 stored tasks is 9 right, 0 wrong and 41 refused after the per-object operator ``lift_objects`` of ``COLOUR_INDUCTION_STUDY.md`` §16 adds ``5521c0d9``; mark G6's recorded tally is restated, dated).*

*Last altered 23 December 2026 (Phase 488: the live solver tally over the 50
stored tasks is 8 right, 0 wrong and 42 refused after the three new
colour-induction families of ``COLOUR_INDUCTION_STUDY.md`` §11; mark G6's
recorded tally is restated, dated).*
"""

from __future__ import annotations

from pathlib import Path

from glm_universal.reasoning import arc_relation_graph as arg
from glm_universal.reasoning import exactness
from glm_universal.runtime.toolbox import phrase_tool, run_tool


def test_graph_structure_and_weights():
    report = arg.relation_graph_report()
    graph = report["graph"]
    assert graph["nodes"] == graph["unique_nodes"] == 161
    assert graph["edges"] == 140
    assert graph["total_weight"] == 2022
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["G1"] is True


def test_transform_counts_reconcile():
    report = arg.relation_graph_report()
    graph = report["graph"]
    assert graph["transform_types"] == 7
    assert graph["weight_by_type"] == graph["transform_type_counts"]
    assert sum(graph["weight_by_type"].values()) == 2022
    assert graph["edge_type_counts"] == {
        "unchanged": 9, "appear": 9, "composite": 71, "disappear": 9,
        "resize": 6, "move": 9, "recolour": 27}
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["G2"] is True


def test_colour_relations_and_exact_numbers():
    report = arg.relation_graph_report()
    graph = report["graph"]
    assert graph["colour_pairs"] == 92
    assert graph["global_mapping_entries"] == 10
    assert graph["global_mapping_distinct_values"] == 7
    assert graph["position_delta_distinct"] == 68
    assert graph["size_ratio_distinct"] == 48
    assert exactness.module_float_sites(Path(arg.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(arg.__file__))
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["G3"] is True and marks["G4"] is True


def test_tool_arc_graph_and_routes():
    got = run_tool("tool arc graph")
    assert got.ok, got.text
    assert "161" in got.text and "140" in got.text and "2,022" in got.text
    assert got.figures["nodes"] == 161 and got.figures["edges"] == 140
    assert phrase_tool("read the arc relation graph") == "tool arc graph"
    tasks = run_tool("tool arc")
    assert tasks.ok and tasks.figures["count"] == 50
    right = run_tool("tool arc 1e0a9b12")
    assert right.ok and right.figures["status"] == "right"
    unknown = run_tool("tool arc 00000000")
    assert not unknown.ok
    report = arg.relation_graph_report()
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["G5"] is True


def test_arc50_tasks_identical_and_solver_tally():
    report = arg.relation_graph_report()
    tasks = report["tasks"]
    assert tasks["new_tasks"] == tasks["old_tasks"] == 50
    assert tasks["overlap"] == tasks["identical"] == 50
    assert tasks["loader_files"] == 2
    assert tasks["right"] == 10 and tasks["wrong"] == 0
    assert tasks["refused"] == 40
    assert tasks["right_tasks"] == ["00dbd492", "1e0a9b12", "45737921",
                                    "5521c0d9", "7953d61e", "a85d4709",
                                    "ae58858e", "b91ae062", "d43fd935",
                                    "d631b094"]
    folder = report["folder_04"]
    assert folder["elements"] == 118
    assert folder["molecules"] == 82
    assert folder["bonds"] == 36
    assert folder["gmhgl_link_missing"] is True
    assert folder["encoding_uses_float"] is True
    assert folder["mog_cube_missing"] is True
    marks = {m["mark"]: m["holds"] for m in report["marks"]}
    assert marks["G6"] is True


def test_report_holds_and_no_float_sites():
    report = arg.relation_graph_report()
    assert report["holds"], [m for m in report["marks"] if not m["holds"]]
    assert report["held"] == report["of"] == 6
    assert exactness.module_float_sites(Path(arg.__file__)) == {}
    assert not exactness.module_certain_float_divisions(Path(arg.__file__))
