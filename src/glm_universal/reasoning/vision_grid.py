"""``glm_universal.reasoning.vision_grid`` -- the grid half at scale.

Phase 313, ``studies/VISION_INSPECTION_STUDY.md`` §8.  The ported
``reasoning/vision_faculties.py`` is applied unchanged to the 50 supplied
``ARC_AGI/ARC_50/data/training`` tasks: every task's training pairs are read,
``understand`` proposes candidates, the eight-dimension look keeps or cuts
them, and ``verify`` accepts only a candidate that reproduces every training
pair.  The report keeps the exact counts, the filter's cut share and false
cuts, the verified tasks, and the test predictions checked against the 53
stored test outputs.

*Created 17 December 2026 (Phase 313; declared before code in
``reasoning/vision_grid_tasks.py`` and the study §8).*
"""

from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ..constants import source_material_item
from . import exactness
from . import vision_faculties as vf
from . import vision_grid_tasks as T

__all__ = [
    "DATA_PATH", "measure_vision_grid", "vision_grid_report",
    "grid_tool_text", "write_measurement", "stored_current",
]

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "vision_grid_study.json")

Grid = vf.Grid


def _valid_grid(value: object) -> Optional[Grid]:
    if not isinstance(value, list) or not value:
        return None
    width: Optional[int] = None
    rows: List[Tuple[int, ...]] = []
    for row in value:
        if not isinstance(row, list) or not row:
            return None
        if width is None:
            width = len(row)
        elif len(row) != width:
            return None
        cells: List[int] = []
        for cell in row:
            if type(cell) is not int or not 0 <= cell <= 9:
                return None
            cells.append(cell)
        rows.append(tuple(cells))
    return tuple(rows)


def _read_tasks() -> Tuple[List[Dict[str, Any]], int, List[str], int]:
    """Read the supplied tasks, reporting invalid files rather than guessing."""
    directory = source_material_item(T.DATA_REL)
    paths = sorted(directory.glob("*.json")) if directory.is_dir() else []
    tasks: List[Dict[str, Any]] = []
    errors: List[str] = []
    test_pairs = 0
    for path in paths:
        try:
            data = json.loads(path.read_text(encoding="utf-8"),
                              parse_float=Fraction)
        except Exception as exc:                       # a bad file is named
            errors.append(f"{path.stem}: {type(exc).__name__}: {exc}")
            continue
        train_raw = data.get("train")
        test_raw = data.get("test")
        if not isinstance(train_raw, list) or not isinstance(test_raw, list):
            errors.append(f"{path.stem}: train/test is not a list")
            continue
        train: List[Tuple[Grid, Grid]] = []
        ok = True
        for index, pair in enumerate(train_raw):
            if not isinstance(pair, dict) or "input" not in pair \
                    or "output" not in pair:
                errors.append(f"{path.stem}: train[{index}] misses input/output")
                ok = False
                break
            inp = _valid_grid(pair["input"])
            out = _valid_grid(pair["output"])
            if inp is None or out is None:
                errors.append(f"{path.stem}: train[{index}] has a bad grid")
                ok = False
                break
            train.append((inp, out))
        if not ok:
            continue
        tests: List[Tuple[Grid, Grid]] = []
        for index, pair in enumerate(test_raw):
            if not isinstance(pair, dict) or "input" not in pair \
                    or "output" not in pair:
                errors.append(f"{path.stem}: test[{index}] misses input/output")
                ok = False
                break
            inp = _valid_grid(pair["input"])
            out = _valid_grid(pair["output"])
            if inp is None or out is None:
                errors.append(f"{path.stem}: test[{index}] has a bad grid")
                ok = False
                break
            tests.append((inp, out))
        if not ok:
            continue
        if not train:
            errors.append(f"{path.stem}: no training pair")
            continue
        if not tests:
            errors.append(f"{path.stem}: no test entry")
            continue
        test_pairs += len(tests)
        tasks.append({"name": path.stem, "train": tuple(train),
                      "test": tuple(tests)})
    return tasks, len(paths), errors, test_pairs


def _test_verdict(kept_verified: Sequence[vf.Candidate],
                  tests: Sequence[Tuple[Grid, Grid]]
                  ) -> Tuple[str, int, int, int, int]:
    """Compare kept verified candidates' predictions with the stored tests.

    Returns ``(status, correct, wrong, ambiguous, refused)`` over test pairs.
    A pair with no kept verified candidate is refused; two disagreeing
    predictions are ambiguous; a unique wrong prediction is a wrong count.
    """
    if not kept_verified:
        return "refused", 0, 0, 0, len(tests)
    correct = wrong = ambiguous = 0
    for inp, out in tests:
        outputs: List[Grid] = []
        for candidate in kept_verified:
            try:
                produced = candidate(inp)
            except Exception:
                produced = None
            outputs.append(produced)
        distinct: List[Grid] = []
        for produced in outputs:
            if produced not in distinct:
                distinct.append(produced)
        if len(distinct) > 1:
            ambiguous += 1
        elif distinct[0] == out:
            correct += 1
        else:
            wrong += 1
    if ambiguous:
        return "ambiguous", correct, wrong, ambiguous, 0
    if wrong:
        return "wrong", correct, wrong, 0, 0
    return "solved", correct, wrong, 0, 0


def measure_vision_grid() -> Dict[str, Any]:
    """The exact grid-half measurement over the supplied ARC_50 tasks."""
    tasks, files, errors, test_pairs = _read_tasks()
    rows: List[Dict[str, Any]] = []
    proposed_total = kept_total = cut_total = 0
    train_pairs = verified_total = verified_kept_total = 0
    false_cuts = replay_mismatches = cut_without_reason = 0
    test_correct = test_wrong = test_ambiguous = test_refused = 0
    statuses: Dict[str, List[str]] = {
        "solved": [], "wrong": [], "ambiguous": [], "refused": [],
    }
    verified_tasks: List[str] = []
    kept_verified_tasks: List[str] = []
    false_cut_tasks: List[str] = []

    for task in tasks:
        name = task["name"]
        train = task["train"]
        tests = task["test"]
        train_pairs += len(train)
        proposed = vf.understand(train)
        kept_pairs, cut_pairs = vf.filter_candidates(train)
        kept = tuple(candidate for candidate, _ in kept_pairs)
        cut = tuple(candidate for candidate, _ in cut_pairs)
        kept_looks = tuple(look for _, look in kept_pairs)
        cut_looks = tuple(look for _, look in cut_pairs)

        proposed_total += len(proposed)
        kept_total += len(kept)
        cut_total += len(cut)

        missing_reasons = sum(1 for look in cut_looks if not look.reasons)
        cut_without_reason += missing_reasons

        verified_all = tuple(c for c in proposed if vf.verify(c, train))
        verified_kept = tuple(c for c in kept if vf.verify(c, train))
        verified_cut = tuple(c for c in cut if vf.verify(c, train))
        verified_total += len(verified_all)
        verified_kept_total += len(verified_kept)
        false_cuts += len(verified_cut)
        if verified_all:
            verified_tasks.append(name)
        if verified_kept:
            kept_verified_tasks.append(name)
        if verified_cut:
            false_cut_tasks.append(name)

        for candidate in verified_all:
            for inp, expected in train:
                try:
                    produced = candidate(inp)
                except Exception:
                    produced = None
                if produced != expected:
                    replay_mismatches += 1

        status, correct, wrong, ambiguous, refused = _test_verdict(
            verified_kept, tests)
        test_correct += correct
        test_wrong += wrong
        test_ambiguous += ambiguous
        test_refused += refused
        statuses[status].append(name)

        rows.append({
            "task": name,
            "train_pairs": len(train),
            "test_pairs": len(tests),
            "proposed": len(proposed),
            "kept": len(kept),
            "cut": len(cut),
            "kept_names": [c.name for c in kept],
            "cut_names": [c.name for c in cut],
            "look_dimensions_ok": all(
                look.n_passes == sum(1 for flag in (
                    look.palette, look.size, look.structure, look.aspect,
                    look.components, look.symmetry, look.density,
                    look.colours) if flag)
                and 0 <= look.n_passes <= 8
                for look in kept_looks + cut_looks),
            "cut_reasons_missing": missing_reasons,
            "verified": [c.name for c in verified_all],
            "verified_kept": [c.name for c in verified_kept],
            "false_cuts": [c.name for c in verified_cut],
            "test_status": status,
            "test_correct": correct,
            "test_wrong": wrong,
            "test_ambiguous": ambiguous,
            "test_refused": refused,
        })

    return {
        "phase": T.PHASE,
        "data_rel": T.DATA_REL,
        "files": files,
        "tasks": len(tasks),
        "errors": errors,
        "train_pairs": train_pairs,
        "test_pairs": test_pairs,
        "proposed": proposed_total,
        "kept": kept_total,
        "cut": cut_total,
        "cut_share": str(Fraction(cut_total, proposed_total)
                         if proposed_total else Fraction(0)),
        "looks_ok": all(row["look_dimensions_ok"] for row in rows)
        and proposed_total == kept_total + cut_total,
        "cut_without_reason": cut_without_reason,
        "verified_total": verified_total,
        "verified_kept_total": verified_kept_total,
        "false_cuts": false_cuts,
        "false_cut_tasks": false_cut_tasks,
        "replay_mismatches": replay_mismatches,
        "verified_tasks": verified_tasks,
        "kept_verified_tasks": kept_verified_tasks,
        "test_correct": test_correct,
        "test_wrong": test_wrong,
        "test_ambiguous": test_ambiguous,
        "test_refused": test_refused,
        "test_solved": statuses["solved"],
        "test_wrong_tasks": statuses["wrong"],
        "test_ambiguous_tasks": statuses["ambiguous"],
        "test_refused_tasks": statuses["refused"],
        "rows": rows,
    }


def _stored_payload() -> Optional[Dict[str, Any]]:
    if not DATA_PATH.is_file():
        return None
    try:
        return json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except Exception:
        return None


def stored_current(measured: Optional[Dict[str, Any]] = None) -> bool:
    """Whether the stored measurement equals a fresh measurement."""
    payload = _stored_payload()
    if payload is None:
        return False
    if measured is None:
        measured = measure_vision_grid()
    return payload == json.loads(json.dumps(measured))


def write_measurement() -> Dict[str, Any]:
    """Store the fresh measurement; return it."""
    measured = measure_vision_grid()
    DATA_PATH.write_text(json.dumps(measured, indent=2, sort_keys=True)
                         + "\n", encoding="utf-8")
    return measured


def grid_tool_text(measured: Dict[str, Any],
                   marks: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """The text and figures of ``tool vision grid``."""
    share = Fraction(measured["cut_share"])
    text = (
        f"vision grid: {measured['tasks']} of {T.TASKS} supplied ARC_50 tasks "
        f"read ({measured['train_pairs']} training pairs, "
        f"{measured['test_pairs']} test pairs); understand proposed "
        f"{measured['proposed']} candidates, the filter kept "
        f"{measured['kept']} and cut {measured['cut']} "
        f"(exact share {share.numerator}/{share.denominator}); "
        f"verified on training: {measured['verified_total']} total, "
        f"{measured['verified_kept_total']} kept, "
        f"{measured['false_cuts']} false cut(s); test results: "
        f"{len(measured['test_solved'])} solved, "
        f"{len(measured['test_wrong_tasks'])} wrong, "
        f"{len(measured['test_ambiguous_tasks'])} ambiguous, "
        f"{len(measured['test_refused_tasks'])} refused; "
        f"marks {sum(1 for m in marks if m['holds'])} of {len(marks)} hold."
    )
    return {
        "text": text,
        "figures": {
            "tasks": measured["tasks"],
            "train_pairs": measured["train_pairs"],
            "test_pairs": measured["test_pairs"],
            "proposed": measured["proposed"],
            "kept": measured["kept"],
            "cut": measured["cut"],
            "cut_share": measured["cut_share"],
            "verified_total": measured["verified_total"],
            "verified_kept_total": measured["verified_kept_total"],
            "false_cuts": measured["false_cuts"],
            "test_solved": len(measured["test_solved"]),
            "test_wrong": len(measured["test_wrong_tasks"]),
            "test_ambiguous": len(measured["test_ambiguous_tasks"]),
            "test_refused": len(measured["test_refused_tasks"]),
        },
    }


def vision_grid_report() -> Dict[str, Any]:
    """Recompute marks V1-V6 of ``studies/VISION_INSPECTION_STUDY.md`` §8."""
    measured = measure_vision_grid()
    stored_ok = stored_current(measured)

    from ..runtime import toolbox
    route = toolbox.phrase_tool(T.PHRASE)
    tool_present = toolbox.tool_named("vision") is not None
    paths = (Path(vf.__file__), Path(__file__), Path(T.__file__))
    float_sites: Dict[str, object] = {}
    bad_divisions: Dict[str, object] = {}
    for path in paths:
        float_sites.update(exactness.module_float_sites(path))
        if hasattr(exactness, "module_certain_float_divisions"):
            bad_divisions.update(
                exactness.module_certain_float_divisions(path))
    exact_ok = not float_sites and not bad_divisions
    share = Fraction(measured["cut_share"]) if measured["proposed"] else Fraction(0)

    marks: List[Dict[str, Any]] = [
        {"mark": "V1",
         "says": "all 50 supplied ARC_50 tasks are read, each with training "
                 "and test entries; 53 test pairs and valid rectangular grids "
                 "with colours 0..9",
         "holds": (measured["files"] == T.TASKS
                   and measured["tasks"] == T.TASKS
                   and not measured["errors"]
                   and measured["test_pairs"] == T.TEST_PAIRS
                   and all(row["train_pairs"] >= 1
                           and row["test_pairs"] >= 1
                           for row in measured["rows"]))},
        {"mark": "V2",
         "says": "every task proposes at least one candidate, all eight look "
                 "dimensions are recorded, and kept + cut = proposed on all "
                 "50 tasks",
         "holds": (all(row["proposed"] >= 1
                       and row["kept"] + row["cut"] == row["proposed"]
                       for row in measured["rows"])
                   and measured["looks_ok"])},
        {"mark": "V3",
         "says": "every cut candidate has a named look reason and every "
                 "verified candidate the filter cuts is counted and named",
         "holds": (measured["cut_without_reason"] == 0
                   and len(measured["false_cut_tasks"])
                   == sum(1 for row in measured["rows"]
                          if row["false_cuts"]))},
        {"mark": "V4",
         "says": "every accepted candidate replays every training pair with "
                 "0 mismatches, and every kept verified prediction is "
                 "compared with the 53 test outputs (solved only on unanimous "
                 "exact match)",
         "holds": (measured["replay_mismatches"] == 0
                   and measured["test_correct"] + measured["test_wrong"]
                   + measured["test_ambiguous"] + measured["test_refused"]
                   == measured["test_pairs"])},
        {"mark": "V5",
         "says": "the visual filter cuts more than half of all proposals "
                 "before verification (cut / proposed > 1/2), with counts "
                 "and exact rational share reported",
         "holds": (measured["proposed"] > 0
                   and share > T.CUT_BAR
                   and measured["cut"] == measured["proposed"]
                   - measured["kept"])},
        {"mark": "V6",
         "says": "tool vision grid and the English route answer, the stored "
                 "measurement is current, and no float site sits in the "
                 "three grid modules",
         "holds": (tool_present and route == "tool vision grid"
                   and stored_ok and exact_ok)},
    ]
    return {
        "marks": marks,
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "holds": all(m["holds"] for m in marks),
        "stored_current": stored_ok,
        "measurement": measured,
    }


if __name__ == "__main__":  # pragma: no cover
    report = vision_grid_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
