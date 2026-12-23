"""The supplied ``ARC_AGI/ARC_50`` colour-relation graph, read exactly.

*Last altered 23 December 2026 (Phase 494: G6 restated live to 10 right, 0
wrong and 40 refused after the line-drawing operator ``lines_to_hub`` of
``COLOUR_INDUCTION_STUDY.md`` §17 adds ``d43fd935``).*

*Last altered 23 December 2026 (Phase 488: G6 restated live to 8 right, 0
wrong and 42 refused after the three new colour-induction families of
``COLOUR_INDUCTION_STUDY.md`` §11).*

Created 16 December 2026 (Phase 312) for the supplied intake item ``ARC_AGI``
and ``studies/ARC_AGI_STUDY.md`` §3 before the tool route was wired.

``data/crg_state.json`` holds 161 colour-vector nodes, 140 weighted edges,
seven transform types, a global colour mapping and numeric position/size
fields written as JSON decimals.  :func:`load_relation_graph` passes
``parse_float=Fraction`` to :func:`json.loads`, so no float is constructed;
:func:`relation_graph_report` recomputes marks G1-G6 of the study, including
the byte-for-byte comparison with the existing ``arc_agi_17`` task set and
the existing colour solver's tally.
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from ..constants import source_material_item
from . import exactness

__all__ = ["load_relation_graph", "relation_graph_report", "graph_tool_text"]

_MARKS = ("G1", "G2", "G3", "G4", "G5", "G6")


def load_relation_graph(path: Optional[Path] = None) -> Dict[str, object]:
    """Read the supplied colour-relation graph with every JSON float exact."""
    target = Path(path) if path is not None else source_material_item(
        "ARC_AGI/ARC_50/data/crg_state.json")
    return json.loads(target.read_text(encoding="utf-8"),
                      parse_float=Fraction)


def _hex_node(value: object) -> bool:
    return (isinstance(value, str) and len(value) == 7 and value[0] == "#"
            and all(ch in "0123456789abcdef" for ch in value[1:]))


def _is_rational(value: object) -> bool:
    return isinstance(value, (int, Fraction))


def _task_evidence() -> Dict[str, object]:
    new_dir = source_material_item("ARC_AGI/ARC_50/data/training")
    old_dir = source_material_item("arc_agi_17/data/training")
    new_files = sorted(new_dir.glob("*.json"))
    old_names = {p.name for p in old_dir.glob("*.json")}
    identical = 0
    for path in new_files:
        other = old_dir / path.name
        if other.is_file() and path.read_bytes() == other.read_bytes():
            identical += 1
    right: List[str] = []
    wrong: List[str] = []
    refused: List[str] = []
    from . import colour_induction as ci
    for path in new_files:
        result = ci.arc_solve(json.loads(path.read_text(encoding="utf-8")))
        if result["status"] == "right":
            right.append(path.stem)
        elif result["status"] == "wrong":
            wrong.append(path.stem)
        else:
            refused.append(path.stem)
    loader_dir = new_dir.parent.parent / "arc_loader"
    return {
        "new_tasks": len(new_files),
        "old_tasks": len(old_names),
        "overlap": sum(1 for p in new_files if p.name in old_names),
        "identical": identical,
        "right": len(right),
        "wrong": len(wrong),
        "refused": len(refused),
        "right_tasks": right,
        "wrong_tasks": wrong,
        "loader_files": sum(1 for p in (loader_dir / "loader.py",
                                        loader_dir / "__init__.py")
                            if p.is_file()),
    }


def _folder_04_evidence() -> Dict[str, object]:
    base = source_material_item("ARC_AGI/04")
    def count(rel: str, key: str) -> int:
        return int(json.loads((base / rel).read_text(encoding="utf-8"),
                              parse_float=Fraction)[key])
    link = base / "scripts" / "ubp_unified_v5.py"
    spec = (base / "scripts" / "encoding_spec.py").read_text(
        encoding="utf-8")
    return {
        "files": sum(1 for p in base.rglob("*") if p.is_file()
                     and "__pycache__" not in p.parts),
        "elements": count("data/element_encodings.json", "n_elements"),
        "molecules": count("data/molecule_encodings.json", "n_molecules"),
        "bonds": count("data/bond_encodings.json", "n_bonds"),
        "gmhgl_link_missing": bool(link.is_symlink() and not link.exists()),
        "encoding_uses_float": "float(" in spec,
        "mog_cube_missing": not (base / "mog_cube_1").exists(),
    }


def graph_tool_text(graph: Dict[str, object],
                    tasks: Dict[str, object]) -> Dict[str, object]:
    """The text and figures of ``tool arc graph``, from the report's data."""
    text = (
        f"arc graph: the supplied ARC_50 colour-relation graph holds "
        f"{graph['nodes']} unique nodes and {graph['edges']} edges across "
        f"{graph['transform_types']} transform types; edge weights total "
        f"{graph['total_weight']:,} and reconcile with transform_type_counts; "
        f"{graph['colour_pairs']} colour pairs; "
        f"{graph['global_mapping_entries']} global colour mappings with "
        f"{graph['global_mapping_distinct_values']} distinct values; position "
        f"deltas and size ratios are exact Fractions; the 50 ARC_50 tasks are "
        f"byte-identical to arc_agi_17 (identical {tasks['identical']} of "
        f"{tasks['overlap']}) and the existing solver reads {tasks['right']} "
        f"right, {tasks['wrong']} wrong and {tasks['refused']} refused.")
    return {
        "text": text,
        "figures": {
            "nodes": graph["nodes"], "edges": graph["edges"],
            "total_weight": graph["total_weight"],
            "transform_types": graph["transform_types"],
            "colour_pairs": graph["colour_pairs"],
        },
    }


def relation_graph_report(path: Optional[Path] = None) -> Dict[str, object]:
    """Recompute marks G1-G6 of ``studies/ARC_AGI_STUDY.md`` §3."""
    graph = load_relation_graph(path)
    nodes = list(graph.get("nodes", []))
    edges = list(graph.get("edges", []))
    state_counts = dict(graph.get("transform_type_counts", {}))
    global_map = dict(graph.get("global_colour_mapping", {}))

    node_set = set(nodes)
    node_valid = all(_hex_node(n) for n in nodes)
    endpoints_ok = all(
        e.get("input_vector_hex") in node_set
        and e.get("output_vector_hex") in node_set for e in edges)
    weights_ok = all(
        isinstance(e.get("weight"), int) and e["weight"] > 0
        for e in edges)
    total_weight = sum(int(e.get("weight", 0)) for e in edges)

    edge_type_counts: Dict[str, int] = {}
    weight_by_type: Dict[str, int] = {}
    for edge in edges:
        kind = str(edge.get("transform_type"))
        edge_type_counts[kind] = edge_type_counts.get(kind, 0) + 1
        weight_by_type[kind] = (weight_by_type.get(kind, 0)
                                + int(edge.get("weight", 0)))
    types = sorted(weight_by_type)
    counts_reconcile = (
        set(weight_by_type) == set(state_counts)
        and all(weight_by_type[k] == state_counts[k] for k in types)
        and sum(state_counts.values()) == total_weight)

    colours_ok = all(
        isinstance(e.get("input_colour"), int)
        and isinstance(e.get("output_colour"), int)
        and 0 <= e["input_colour"] <= 9
        and 0 <= e["output_colour"] <= 9 for e in edges)
    colour_pairs = {(e["input_colour"], e["output_colour"])
                    for e in edges if colours_ok}
    global_keys_ok = set(global_map) == {str(i) for i in range(10)}
    global_values = list(global_map.values())
    global_values_ok = all(isinstance(v, int) and 0 <= v <= 9
                           for v in global_values)
    global_distinct = len(set(global_values))

    position_ok = all(
        isinstance(e.get("position_delta"), list)
        and len(e["position_delta"]) == 2
        and all(isinstance(x, Fraction) for x in e["position_delta"])
        for e in edges)
    size_ok = all(isinstance(e.get("size_ratio"), Fraction) for e in edges)
    position_unique = len({tuple(e["position_delta"]) for e in edges}) \
        if position_ok else 0
    size_unique = len({e["size_ratio"] for e in edges}) if size_ok else 0
    float_sites = exactness.module_float_sites(Path(__file__))
    bad_divisions = exactness.module_certain_float_divisions(Path(__file__))

    tasks = _task_evidence()
    folder_04 = _folder_04_evidence()
    graph_summary = {
        "nodes": len(nodes),
        "unique_nodes": len(node_set),
        "edges": len(edges),
        "total_weight": total_weight,
        "transform_types": len(types),
        "weight_by_type": weight_by_type,
        "edge_type_counts": edge_type_counts,
        "transform_type_counts": state_counts,
        "colour_pairs": len(colour_pairs),
        "global_mapping_entries": len(global_map),
        "global_mapping_distinct_values": global_distinct,
        "position_delta_distinct": position_unique,
        "size_ratio_distinct": size_unique,
    }
    tool_graph = graph_tool_text(graph_summary, tasks)

    from ..runtime import toolbox
    tool_list = toolbox.run_tool("tool arc")
    tool_right = toolbox.run_tool("tool arc 1e0a9b12")
    tool_unknown = toolbox.run_tool("tool arc 00000000")
    route = toolbox.phrase_tool("read the arc relation graph")

    marks: List[Dict[str, object]] = [
        {"mark": "G1",
         "says": "the supplied graph loads exactly: 161 unique hex nodes, "
                 "140 edges, endpoints in nodes, positive integer weights, "
                 "total edge weight 2,022",
         "holds": (len(nodes) == 161 and len(node_set) == 161 and node_valid
                   and len(edges) == 140 and endpoints_ok and weights_ok
                   and total_weight == 2022)},
        {"mark": "G2",
         "says": "the seven transform types reconcile: per-type weight sums "
                 "equal transform_type_counts and total 2,022",
         "holds": (len(types) == 7 and counts_reconcile
                   and sum(state_counts.values()) == 2022)},
        {"mark": "G3",
         "says": "colours lie in 0..9 with 92 distinct pairs; the global "
                 "mapping has 10 keys 0..9, values 0..9 and 7 distinct values",
         "holds": (colours_ok and len(colour_pairs) == 92
                   and len(global_map) == 10 and global_keys_ok
                   and global_values_ok and global_distinct == 7)},
        {"mark": "G4",
         "says": "position deltas and size ratios are exact Fractions (68 and "
                 "48 distinct values), with no float site or certain float "
                 "division in the module",
         "holds": (position_ok and size_ok and position_unique == 68
                   and size_unique == 48 and not float_sites
                   and not bad_divisions)},
        {"mark": "G5",
         "says": "tool arc graph answers the exact graph, tool arc still "
                 "lists 50 tasks and answers 1e0a9b12, the phrase route "
                 "reaches it, and an unknown task is refused",
         "holds": (toolbox.tool_named("arc") is not None
                   and "161" in tool_graph["text"]
                   and "140" in tool_graph["text"]
                   and tool_graph["figures"]["nodes"] == 161
                   and tool_graph["figures"]["edges"] == 140
                   and tool_list.ok
                   and tool_list.figures.get("count") == 50
                   and tool_right.ok and tool_right.figures.get("status") == "right"
                   and not tool_unknown.ok
                   and route == "tool arc graph")},
        {"mark": "G6",
         "says": "ARC_50 tasks are byte-identical to arc_agi_17 (10 right, 0 "
                 "wrong, 40 refused on the Phase 494 solver); 04 stores 118 "
                 "elements, 82 molecules and 36 bonds and needs absent "
                 "external files or float",
         "holds": (tasks["new_tasks"] == 50 and tasks["old_tasks"] == 50
                   and tasks["overlap"] == 50 and tasks["identical"] == 50
                   and tasks["loader_files"] == 2
                   and tasks["right"] == 10 and tasks["wrong"] == 0
                   and tasks["refused"] == 40
                   and tasks["right_tasks"] == ["00dbd492", "1e0a9b12",
                                                "45737921", "5521c0d9",
                                                "7953d61e", "a85d4709",
                                                "ae58858e", "b91ae062",
                                                "d43fd935", "d631b094"]
                   and folder_04["elements"] == 118
                   and folder_04["molecules"] == 82
                   and folder_04["bonds"] == 36
                   and folder_04["gmhgl_link_missing"] is True
                   and folder_04["encoding_uses_float"] is True
                   and folder_04["mog_cube_missing"] is True)},
    ]
    return {
        "marks": marks,
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "holds": all(m["holds"] for m in marks),
        "graph": graph_summary,
        "tasks": tasks,
        "folder_04": folder_04,
    }


if __name__ == "__main__":  # pragma: no cover
    report = relation_graph_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
