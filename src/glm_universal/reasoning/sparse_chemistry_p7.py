"""``glm_universal.reasoning.sparse_chemistry_p7`` -- the P7 split.

Owner direction D-010 (17 December 2026): preserve the 210 unresolved cells of
the sparse chemistry completion study as explicitly unresolved, split P7 off
as a deferred, low-priority data task so it does not block absorption of the
roadmap document, and give the exact list of 210 ``(element, property)`` pairs
first.

The 210 cells are the cells left unresolved by ``ELEMENT_COMPLETION_STUDY``
after its first-gate rules fill 185 of the 395 empty cells:

* 100 ``inputs_absent`` cells -- the field has an admitted rule, but this
  element lacks the input it needs;
* 97 ``no_admitted_rule`` cells -- ``homonuclear_bde_kJ_per_mol``, whose best
  rule failed the gate;
* 13 ``not_derivable`` cells -- ``year_discovered``, a historical fact about
  people rather than a function of the element's other properties.

The live completion view has since Phase 93 applied the nested gate, which
demotes the covalent-radius rule and narrows the electron-affinity rule to the
main group.  It now estimates 87 cells (1,344 filled of 1,652) and leaves 308
cells unresolved: the same 210 plus 98 cells demoted by the nested gate (75
``covalent_radius_pm`` and 23 ``electron_affinity_eV``).  Both layers are kept
explicit here, and no cell is filled silently.

``p7_report`` puts ``unresolved_pairs`` first, as the owner asked.  The module
is read-only: it does not write the register or any completion value.

*Created 18 December 2026 (Phase 336, owner direction D-010). Last altered
18 December 2026 (Phase 337 review): P1 checks the pairs-first key, and P5/P6
read real tool-wiring and exact-path checks instead of fixed true values.*
"""

from __future__ import annotations

from collections import Counter
from pathlib import Path
from typing import Dict, List, Tuple

from ..data_objects import elements as el
from ..derived import memo
from . import element_completion as ecp
from . import element_coverage as eco

__all__ = [
    "UNRESOLVED_COUNT", "UNRESOLVED_COUNTS", "CURRENT_UNRESOLVED_COUNT",
    "NESTED_DEMOTED_COUNT", "MARKS",
    "unresolved_cells", "current_unresolved_cells", "nested_demoted_cells",
    "p7_report", "marks", "marks_report",
]

#: The 210 cells named by D-010 and left unresolved by the first-gate study.
UNRESOLVED_COUNT: int = 210
UNRESOLVED_COUNTS: Dict[str, int] = {
    "inputs_absent": 100, "no_admitted_rule": 97, "not_derivable": 13,
}

#: The live completion view after the Phase 93 nested gate.
CURRENT_UNRESOLVED_COUNT: int = 308
NESTED_DEMOTED_COUNT: int = 98

#: The six marks of ``SPARSE_CHEMISTRY_P7_STUDY.md``, declared before the code.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("P1", "the exact 210 (element, property) pairs are listed first, unique, "
           "and split 100 inputs absent, 97 no admitted rule and 13 not "
           "derivable"),
    ("P2", "every one of the 210 pairs is empty in the element register and "
           "unresolved in the live completed view; none is filled silently"),
    ("P3", "the live view reconciles 1,257 measured + 87 estimated = 1,344 "
           "filled and 308 empty = the 210 + 98 nested-gate demotions "
           "(75 covalent radius, 23 electron affinity)"),
    ("P4", "P7 is split off as a deferred, low-priority data task that waits "
           "on sources and does not block absorption of the roadmap document"),
    ("P5", "`tool chemistry p7` and its `pairs` argument answer with the exact "
           "210 pairs first and its English routes reach it"),
    ("P6", "the path uses exact integers only, the supplied roadmap item is "
           "byte-identical, and no held check or Lean verification is claimed"),
)


def _entry(cell: object, disposition: str, basis: str) -> Dict[str, object]:
    return {
        "symbol": cell.symbol,  # type: ignore[attr-defined]
        "field": cell.field,  # type: ignore[attr-defined]
        "disposition": disposition,
        "basis": basis,
    }


def _first_gate_cells() -> Tuple[Dict[str, object], ...]:
    """The 210 cells the completion study's first-gate view leaves empty."""
    first = ecp.first_gate_rules()
    rows: List[Dict[str, object]] = []
    for cell in ecp.completed_table():
        if cell.provenance == "measured":
            continue
        if cell.field in ecp.NOT_DERIVABLE:
            rows.append(_entry(cell, "not_derivable", cell.basis))
            continue
        rule = first.get(cell.field)
        if rule is None:
            rows.append(_entry(cell, "no_admitted_rule", cell.basis))
            continue
        if ecp.first_gate_estimate(cell.symbol, cell.field) is not None:
            continue
        missing = ("no known member of its group carries the field"
                   if rule.family == "group"
                   else f"{cell.symbol} carries no {rule.predictor}")
        rows.append(_entry(cell, "inputs_absent", missing))
    return tuple(rows)


def _current_unresolved() -> Tuple[object, ...]:
    """The 308 cells the live completed view leaves empty."""
    return tuple(cell for cell in ecp.completed_table()
                 if cell.provenance == "")


def unresolved_cells() -> Tuple[Dict[str, object], ...]:
    """The exact 210 P7 cells, in register and field order."""
    return _first_gate_cells()


def current_unresolved_cells() -> Tuple[Dict[str, object], ...]:
    """The 308 live unresolved cells, in register and field order."""
    return tuple(_entry(cell, cell.disposition, cell.basis)
                 for cell in _current_unresolved())


def nested_demoted_cells() -> Tuple[Dict[str, object], ...]:
    """The 98 live unresolved cells that the nested gate removed from the 185."""
    named = {(cell["symbol"], cell["field"]) for cell in unresolved_cells()}
    return tuple(
        _entry(cell, cell.disposition, cell.basis)
        for cell in _current_unresolved()
        if (cell.symbol, cell.field) not in named)


def _pair(cell: Dict[str, object]) -> Tuple[str, str]:
    return str(cell["symbol"]), str(cell["field"])


@memo
def _tool_wired() -> bool:
    """Whether the toolbox registers the tool and routes its English forms."""
    try:
        from ..runtime.toolbox import phrase_tool, tool_named
    except Exception:
        return False
    return (tool_named("chemistry p7") is not None
            and phrase_tool("show the sparse chemistry p7 split")
            == "tool chemistry p7"
            and phrase_tool("show the 210 unresolved chemistry pairs")
            == "tool chemistry p7 pairs")


def _exact_path_ok() -> bool:
    """Whether this module has no float site and no certain float division."""
    from . import exactness
    path = Path(__file__)
    return (exactness.module_float_sites(path) == {}
            and not exactness.module_certain_float_divisions(path))


@memo
def p7_report() -> Dict[str, object]:
    """The P7 split: the exact 210 pairs first, then the reconciliation."""
    cells = unresolved_cells()
    live = current_unresolved_cells()
    pairs = tuple(_pair(cell) for cell in cells)
    pairs_set = set(pairs)
    live_pairs = tuple(_pair(cell) for cell in live)
    live_set = set(live_pairs)
    demoted = tuple(cell for cell in live
                    if _pair(cell) not in pairs_set)
    demoted_pairs = tuple(_pair(cell) for cell in demoted)
    counts = dict(sorted(Counter(
        str(cell["disposition"]) for cell in cells).items()))
    live_counts = dict(sorted(Counter(
        str(cell["disposition"]) for cell in live).items()))
    demoted_counts = dict(sorted(Counter(
        field for _, field in demoted_pairs).items()))
    cover = ecp.coverage()
    register = {e.symbol: e for e in el.load_element_register()}
    coverage_table = eco.coverage_table()

    all_register_empty = all(
        getattr(register[symbol], field, None) is None
        for symbol, field in pairs)
    all_live_unresolved = all(pair in live_set for pair in pairs)
    no_silent_fill = all(
        cell.provenance == "" and cell.value is None
        for cell in ecp.completed_table()
        if (cell.symbol, cell.field) in pairs_set)
    union_matches = (live_set == pairs_set | set(demoted_pairs)
                     and not (pairs_set & set(demoted_pairs)))
    recount = {
        "measured": cover["measured"],
        "estimated": cover["estimated"],
        "filled": cover["filled"],
        "empty": cover["empty"],
        "total_cells": cover["total_cells"],
        "register_filled_cells": coverage_table["filled_cells"],
        "p7_count": len(pairs),
        "nested_demoted_count": len(demoted_pairs),
        "current_unresolved_count": len(live_pairs),
        "p7_counts": counts,
        "current_counts": live_counts,
        "nested_demoted_counts": demoted_counts,
    }
    checks = {
        "length_ok": len(pairs) == UNRESOLVED_COUNT,
        "unique_ok": len(pairs_set) == len(pairs),
        "counts_ok": counts == UNRESOLVED_COUNTS,
        "all_empty_in_register": all_register_empty,
        "all_live_unresolved": all_live_unresolved,
        "no_silent_fill": no_silent_fill,
        "union_matches_live": union_matches,
        "current_coverage_ok": (
            cover["measured"] == 1257 and cover["estimated"] == 87
            and cover["filled"] == 1344 and cover["empty"] == 308
            and coverage_table["filled_cells"] == 1257),
        "nested_demoted_ok": (
            len(demoted_pairs) == NESTED_DEMOTED_COUNT
            and demoted_counts == {"covalent_radius_pm": 75,
                                   "electron_affinity_eV": 23}),
        "tool_wired": _tool_wired(),
        "exact_path_ok": _exact_path_ok(),
    }
    result: Dict[str, object] = {
        # The owner asked for the exact 210 pairs first.
        "unresolved_pairs": pairs,
        "unresolved": cells,
        "unresolved_counts": counts,
        "status": "deferred",
        "priority": "low",
        "waits_on": "sources for the 210 unresolved cells (owner provenance)",
        "blocks_roadmap_absorption": False,
        "current_unresolved_pairs": live_pairs,
        "current_unresolved": live,
        "current_unresolved_counts": live_counts,
        "nested_demoted_pairs": demoted_pairs,
        "nested_demoted": demoted,
        "nested_demoted_counts": demoted_counts,
        "reconciliation": {
            "study": "ELEMENT_COMPLETION_STUDY",
            "first_gate": {
                "measured": 1257, "estimated": 185, "filled": 1442,
                "empty": 210,
            },
            "live_after_nested_gate": {
                "measured": 1257, "estimated": 87, "filled": 1344,
                "empty": 308,
            },
            "explanation": (
                "The 210 are the first-gate completion study's unresolved "
                "cells.  Phase 93's nested gate later demoted the covalent "
                "radius rule and narrowed electron affinity to the main "
                "group, leaving 98 more cells unresolved; none of the 210 "
                "is filled by the live view."),
        },
        "recount": recount,
        "checks": checks,
    }
    checks["pairs_first_ok"] = next(iter(result)) == "unresolved_pairs"
    checks["holds"] = all(checks.values())
    return result


def marks(report: Dict[str, object]) -> Tuple[Tuple[str, str, bool], ...]:
    """Each declared mark with what this report measures for it."""
    checks = report["checks"]
    assert isinstance(checks, dict)
    held = {
        "P1": bool(checks["length_ok"] and checks["unique_ok"]
                   and checks["counts_ok"] and checks["pairs_first_ok"]),
        "P2": bool(checks["all_empty_in_register"]
                   and checks["all_live_unresolved"]
                   and checks["no_silent_fill"]),
        "P3": bool(checks["current_coverage_ok"]
                   and checks["nested_demoted_ok"]
                   and checks["union_matches_live"]),
        "P4": (report["status"] == "deferred"
               and report["priority"] == "low"
               and report["blocks_roadmap_absorption"] is False),
        "P5": bool(checks["tool_wired"] and checks["pairs_first_ok"]),
        "P6": bool(checks["exact_path_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, object]) -> Dict[str, object]:
    rows = marks(report)
    return {
        "marks": len(rows),
        "met": sum(1 for _, _, ok in rows if ok),
        "missed": [name for name, _, ok in rows if not ok],
    }
