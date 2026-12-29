"""``glm_universal.corpus.overview`` -- a read-only overview of the study
manifests, grouped by area and theme, with gap and overlap views.

The goal is one on-demand report that shows the YAML study system as a whole.
It reads ``studies/*.yaml`` through :func:`study_manifest.load_manifests` and
the item rows of ``WORK.yaml``.  It reads nothing else and writes nothing
unless the command line is given ``--write PATH``.  There is no
``DerivedStore``, no ``code_store``, no ``corpus.render``, no
``corpus --write``, no ``study_manifest --sync`` and no retake.  The functions
are pure: the same manifests and item rows give the same JSON payload and the
same Markdown.

Command line::

    PYTHONPATH=src python3 -m glm_universal.corpus.overview
    PYTHONPATH=src python3 -m glm_universal.corpus.overview --json
    PYTHONPATH=src python3 -m glm_universal.corpus.overview --write /tmp/overview.md

*Created 29 December 2026 (T13: a read-only YAML overview of the whole
system, by area and theme, with gap and overlap views).*
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, \
    Tuple

from ..constants import WORK_REGISTER
from .study_manifest import load_manifests

__all__ = [
    "SCHEMA_NAME",
    "TOP_SHARED",
    "CLOSE_QUESTION_MIN_WORDS",
    "CLOSE_QUESTION_SHARE_NUM",
    "CLOSE_QUESTION_SHARE_DEN",
    "load_inputs",
    "build_overview",
    "render_markdown",
    "main",
]

SCHEMA_NAME = "glm-study-overview/v1"

#: How many shared code modules and tests the overlap view lists.
TOP_SHARED = 20

#: Two questions are close when they share at least this many words and at
#: least nine tenths of the shorter question's words.  Integers only (D7).
CLOSE_QUESTION_MIN_WORDS = 4
CLOSE_QUESTION_SHARE_NUM = 9
CLOSE_QUESTION_SHARE_DEN = 10

#: Words ignored when two questions are compared.
_STOP = frozenset("""
a an the of on in to for and or by with from at as is are was were be been
being been which what who whom whose how why when where that this these those
it its it's study studies document documents bear bears bearing about concern
concerns concerning mention mentions cite cites use uses used any all some do
does did done me tell show find list give glm say says
can could should would may might will shall not no yes into than then there
their them they we our us i you your he she his her has have had having also
only more most less least such each every other another same different new
given gives shows shown do does did done
""".split())

_WORD = re.compile(r"[a-z0-9][a-z0-9'-]*")


def _int(value: Any) -> int:
    try:
        return int(value)
    except (TypeError, ValueError):
        return 0


def _refs(data: Mapping[str, Any], kind: str) -> Tuple[str, ...]:
    refs = data.get("file_refs") or {}
    values = refs.get(kind) or []
    return tuple(sorted({str(v) for v in values if str(v)}))


def _marks(data: Mapping[str, Any]) -> Dict[str, Any]:
    marks = data.get("marks") or {}
    declared = [str(m) for m in marks.get("declared") or []]
    amended = [str(m) for m in marks.get("amended") or []]
    met = [str(m) for m in marks.get("met") or []]
    missed = [str(m) for m in marks.get("missed") or []]
    total = len(set(declared) | set(amended))
    return {
        "declared": declared,
        "met": met,
        "missed": missed,
        "total": total,
    }


def _area_of(data: Mapping[str, Any]) -> str:
    """The package folder of the first cited code file; ``top-level`` for a
    file at the package root, ``no code`` when nothing is cited."""
    code = _refs(data, "code")
    if not code:
        return "no code"
    first = code[0]
    if "/" in first:
        return first.split("/", 1)[0]
    return "top-level"


def _phase_span(ids: Iterable[str],
                manifests: Mapping[str, Mapping[str, Any]]
                ) -> Dict[str, int]:
    phases = [_int((manifests[sid] or {}).get("phase")) for sid in ids]
    if not phases:
        return {"min": 0, "max": 0}
    return {"min": min(phases), "max": max(phases)}


def _status_counts(ids: Iterable[str],
                   manifests: Mapping[str, Mapping[str, Any]]
                   ) -> Dict[str, int]:
    counts: Counter = Counter()
    for sid in ids:
        status = str((manifests[sid] or {}).get("status") or "unknown")
        counts[status] += 1
    out = {"closed": counts.pop("closed", 0),
           "open": counts.pop("open", 0),
           "negative": counts.pop("negative", 0)}
    for name in sorted(counts):
        out[name] = counts[name]
    return out


def _summary(ids: Sequence[str],
             manifests: Mapping[str, Mapping[str, Any]]) -> Dict[str, Any]:
    mark_met = 0
    mark_missed = 0
    code: set = set()
    test: set = set()
    lean: set = set()
    for sid in ids:
        data = manifests[sid] or {}
        mark_met += len(_marks(data)["met"])
        mark_missed += len(_marks(data)["missed"])
        code.update(_refs(data, "code"))
        test.update(_refs(data, "test"))
        lean.update(_refs(data, "lean"))
    return {
        "studies": len(ids),
        "study_ids": sorted(ids),
        "phases": _phase_span(ids, manifests),
        "status": _status_counts(ids, manifests),
        "marks": {"met": mark_met, "missed": mark_missed},
        "unique": {"code": len(code), "test": len(test), "lean": len(lean)},
    }


def _theme_rows(manifests: Mapping[str, Mapping[str, Any]],
                work_rows: Sequence[Mapping[str, Any]]
                ) -> Tuple[List[Dict[str, Any]], Dict[str, str],
                           List[Dict[str, str]], List[Dict[str, str]]]:
    known = set(manifests)
    assigned: Dict[str, str] = {}
    rows: List[Dict[str, Any]] = []
    unknown: List[Dict[str, str]] = []
    overlaps: List[Dict[str, str]] = []
    for row in work_rows:
        theme_id = str(row.get("id") or "").strip()
        if not theme_id:
            continue
        title = str(row.get("title") or "")
        stage = str(row.get("stage") or "")
        ids: List[str] = []
        for raw in row.get("studies") or []:
            sid = str(raw)
            if sid not in known:
                unknown.append({"theme": theme_id, "study": sid})
                continue
            if sid in assigned:
                overlaps.append({"study": sid, "first": assigned[sid],
                                 "again": theme_id})
                continue
            assigned[sid] = theme_id
            ids.append(sid)
        rows.append({"id": theme_id, "title": title, "stage": stage,
                     "study_ids": sorted(ids)})
    unassigned = sorted(sid for sid in manifests if sid not in assigned)
    rows.append({"id": "unassigned",
                 "title": "Not named by a WORK.yaml item row",
                 "stage": "",
                 "study_ids": unassigned})
    return rows, assigned, unknown, overlaps


def _question_words(text: Any) -> frozenset:
    words = []
    for raw in _WORD.findall(str(text or "").lower()):
        word = raw.strip("'-")
        if len(word) >= 3 and word not in _STOP:
            words.append(word)
    return frozenset(words)


def _wrapped_ids(ids: Sequence[str], width: int = 100) -> List[str]:
    lines: List[str] = []
    line = ""
    for sid in ids:
        piece = sid if not line else ", " + sid
        if line and len(line) + len(piece) > width:
            lines.append(line + ",")
            line = sid
        else:
            line += piece
    if line:
        lines.append(line)
    return lines


def _cell(value: Any) -> str:
    text = str(value).replace("|", "\\|")
    return " ".join(text.split())


def build_overview(manifests: Mapping[str, Mapping[str, Any]],
                   work_rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """The overview payload: totals, areas, themes, studies, gaps and
    overlaps.  Pure: reads the mappings given and nothing else."""
    manifests = {str(k): (v or {}) for k, v in manifests.items()}
    ids = sorted(manifests)

    area_ids: Dict[str, List[str]] = defaultdict(list)
    for sid in ids:
        area_ids[_area_of(manifests[sid])].append(sid)
    areas: List[Dict[str, Any]] = []
    for name in sorted(area_ids, key=lambda a: (-len(area_ids[a]), a)):
        summary = _summary(area_ids[name], manifests)
        summary["area"] = name
        areas.append(summary)

    theme_rows, theme_of, unknown, theme_overlaps = _theme_rows(manifests,
                                                               work_rows)
    themes: List[Dict[str, Any]] = []
    for row in theme_rows:
        summary = _summary(row["study_ids"], manifests)
        summary.update({"id": row["id"], "title": row["title"],
                        "stage": row["stage"]})
        themes.append(summary)

    study_rows: List[Dict[str, Any]] = []
    for sid in ids:
        data = manifests[sid]
        marks = _marks(data)
        met = len(marks["met"])
        missed = len(marks["missed"])
        total = marks["total"]
        study_rows.append({
            "id": sid,
            "title": str(data.get("title") or ""),
            "phase": _int(data.get("phase")),
            "status": str(data.get("status") or "unknown"),
            "area": _area_of(data),
            "theme": theme_of.get(sid, "unassigned"),
            "marks": {
                "declared": total,
                "met": met,
                "missed": missed,
                "ratio": f"{met}/{total}",
            },
            "refs": {
                "code": len(_refs(data, "code")),
                "test": len(_refs(data, "test")),
                "lean": len(_refs(data, "lean")),
            },
        })
    study_rows.sort(key=lambda row: (row["phase"], row["id"]))

    mark_met = sum(row["marks"]["met"] for row in study_rows)
    mark_missed = sum(row["marks"]["missed"] for row in study_rows)
    mark_declared = sum(row["marks"]["declared"] for row in study_rows)
    unique_code = set()
    unique_test = set()
    unique_lean = set()
    for sid in ids:
        data = manifests[sid]
        unique_code.update(_refs(data, "code"))
        unique_test.update(_refs(data, "test"))
        unique_lean.update(_refs(data, "lean"))
    totals = {
        "studies": len(ids),
        "areas": len(areas),
        "themes": len(themes),
        "themed_studies": sum(1 for sid in ids if sid in theme_of),
        "unassigned_studies": sum(1 for sid in ids if sid not in theme_of),
        "phases": _phase_span(ids, manifests),
        "status": _status_counts(ids, manifests),
        "marks": {"declared": mark_declared, "met": mark_met,
                  "missed": mark_missed},
        "unique_refs": {"code": len(unique_code), "test": len(unique_test),
                        "lean": len(unique_lean)},
    }

    missed_marks = []
    open_studies = []
    negative_studies = []
    no_test = []
    no_code = []
    no_lean = []
    for sid in ids:
        data = manifests[sid]
        phase = _int(data.get("phase"))
        marks = _marks(data)
        if marks["missed"]:
            missed_marks.append({"id": sid, "phase": phase,
                                 "missed": marks["missed"]})
        status = str(data.get("status") or "")
        if status == "open":
            open_studies.append({"id": sid, "phase": phase,
                                 "title": str(data.get("title") or "")})
        if status == "negative":
            negative_studies.append({"id": sid, "phase": phase,
                                     "title": str(data.get("title") or "")})
        if not _refs(data, "test"):
            no_test.append(sid)
        if not _refs(data, "code"):
            no_code.append(sid)
        if not _refs(data, "lean"):
            no_lean.append(sid)
    gaps = {
        "missed_marks": missed_marks,
        "open": open_studies,
        "negative": negative_studies,
        "no_test_ref": no_test,
        "no_code_ref": no_code,
        "no_lean_ref": no_lean,
    }

    code_counts: Counter = Counter()
    test_counts: Counter = Counter()
    for sid in ids:
        data = manifests[sid]
        code_counts.update(set(_refs(data, "code")))
        test_counts.update(set(_refs(data, "test")))

    def _top(counts: Counter) -> List[Dict[str, Any]]:
        ordered = sorted(counts.items(), key=lambda item: (-item[1], item[0]))
        return [{"ref": ref, "studies": count}
                for ref, count in ordered[:TOP_SHARED]]

    def _same_sets(kind: str) -> List[Dict[str, Any]]:
        groups: Dict[Tuple[str, ...], List[str]] = defaultdict(list)
        for sid in ids:
            refs = _refs(manifests[sid], kind)
            if refs:
                groups[refs].append(sid)
        out = [{"refs": list(refs), "studies": sorted(group)}
               for refs, group in groups.items() if len(group) > 1]
        out.sort(key=lambda item: (-len(item["studies"]), item["refs"]))
        return out

    words = {sid: _question_words(manifests[sid].get("question"))
             for sid in ids}
    close_pairs: List[Dict[str, Any]] = []
    for left, right in combinations(ids, 2):
        a, b = words[left], words[right]
        if len(a) < CLOSE_QUESTION_MIN_WORDS \
                or len(b) < CLOSE_QUESTION_MIN_WORDS:
            continue
        shared = len(a & b)
        shorter = min(len(a), len(b))
        if shared >= CLOSE_QUESTION_MIN_WORDS and \
                shared * CLOSE_QUESTION_SHARE_DEN >= \
                CLOSE_QUESTION_SHARE_NUM * shorter:
            close_pairs.append({"a": left, "b": right, "shared": shared,
                                "shorter": shorter})
    close_pairs.sort(key=lambda item: (
        -(item["shared"] * 1000 // item["shorter"]),
        -item["shared"], item["a"], item["b"]))

    overlap_view = {
        "shared_code": _top(code_counts),
        "shared_test": _top(test_counts),
        "same_code": _same_sets("code"),
        "same_test": _same_sets("test"),
        "close_questions": close_pairs,
    }

    return {
        "schema": SCHEMA_NAME,
        "totals": totals,
        "areas": areas,
        "themes": themes,
        "studies": study_rows,
        "gaps": gaps,
        "overlaps": overlap_view,
        "work_unknown_studies": unknown,
        "work_theme_overlaps": theme_overlaps,
    }


def _markdown_category_table(rows: Sequence[Mapping[str, Any]],
                             first_header: str,
                             with_stage: bool = False) -> List[str]:
    if with_stage:
        lines = [f"| {first_header} | Stage | Studies | Phases | Closed | Open "
                 "| Negative | Marks met | Marks missed | Code | Test | Lean |",
                 "|---|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    else:
        lines = [f"| {first_header} | Studies | Phases | Closed | Open "
                 "| Negative | Marks met | Marks missed | Code | Test | Lean |",
                 "|---|---:|---|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for row in rows:
        phases = row["phases"]
        span = (str(phases["min"]) if phases["min"] == phases["max"]
                else f"{phases['min']}-{phases['max']}")
        status = row["status"]
        cells: List[str] = []
        if with_stage:
            label = f"{row['id']}: {row['title']}" if row["title"] else row["id"]
            cells.append(_cell(label))
            cells.append(_cell(row["stage"]))
        else:
            cells.append(_cell(row["area"]))
        cells.extend([
            str(row["studies"]),
            span,
            str(status.get("closed", 0)),
            str(status.get("open", 0)),
            str(status.get("negative", 0)),
            str(row["marks"]["met"]),
            str(row["marks"]["missed"]),
            str(row["unique"]["code"]),
            str(row["unique"]["test"]),
            str(row["unique"]["lean"]),
        ])
        lines.append("| " + " | ".join(cells) + " |")
    return lines


def render_markdown(payload: Mapping[str, Any]) -> str:
    """The overview as Markdown.  Pure: only the payload is read."""
    totals = payload["totals"]
    status = totals["status"]
    lines: List[str] = [
        "# GLM study overview",
        "",
        "Read-only: this report reads `studies/*.yaml` and `WORK.yaml` only.",
        "",
        f"- Studies: {totals['studies']}",
        f"- Phases: {totals['phases']['min']}-{totals['phases']['max']}",
        f"- Status: closed {status.get('closed', 0)}, open "
        f"{status.get('open', 0)}, negative {status.get('negative', 0)}",
        f"- Marks: {totals['marks']['met']} met, "
        f"{totals['marks']['missed']} missed of "
        f"{totals['marks']['declared']} declared",
        f"- Files cited: {totals['unique_refs']['code']} code, "
        f"{totals['unique_refs']['test']} test, "
        f"{totals['unique_refs']['lean']} Lean",
        f"- Themes: {totals['themes']} rows ({totals['themed_studies']} "
        f"studies in a WORK.yaml item row, "
        f"{totals['unassigned_studies']} unassigned)",
        "",
        "## By area",
        "",
        "Area is the package folder of the first cited code file; "
        "`top-level` is a file at the package root.",
        "",
    ]
    lines.extend(_markdown_category_table(payload["areas"], "Area"))
    lines.extend([
        "",
        "## By theme",
        "",
        "Theme comes from the `studies:` list of each `WORK.yaml` item row.",
        "",
    ])
    lines.extend(_markdown_category_table(payload["themes"], "Theme",
                                          with_stage=True))
    lines.extend([
        "",
        "## Studies",
        "",
        "| Study | Phase | Status | Marks | Code | Test | Lean | Title |",
        "|---|---:|---|---:|---:|---:|---:|---|",
    ])
    for row in payload["studies"]:
        lines.append(
            "| " + " | ".join([
                _cell(row["id"]),
                str(row["phase"]),
                _cell(row["status"]),
                _cell(row["marks"]["ratio"]),
                str(row["refs"]["code"]),
                str(row["refs"]["test"]),
                str(row["refs"]["lean"]),
                _cell(row["title"]),
            ]) + " |")

    gaps = payload["gaps"]
    lines.extend([
        "",
        "## Gaps",
        "",
        f"### Missed marks ({len(gaps['missed_marks'])} studies)",
        "",
        "| Study | Phase | Missed marks |",
        "|---|---:|---|",
    ])
    for row in gaps["missed_marks"]:
        lines.append(f"| {_cell(row['id'])} | {row['phase']} | "
                     f"{_cell(', '.join(row['missed']))} |")
    lines.extend([
        "",
        f"### Open studies ({len(gaps['open'])})",
        "",
    ])
    if gaps["open"]:
        lines.extend(["| Study | Phase | Title |", "|---|---:|---|"])
        for row in gaps["open"]:
            lines.append(f"| {_cell(row['id'])} | {row['phase']} | "
                         f"{_cell(row['title'])} |")
    else:
        lines.append("None.")
    lines.extend([
        "",
        f"### Negative studies ({len(gaps['negative'])})",
        "",
    ])
    if gaps["negative"]:
        lines.extend(["| Study | Phase | Title |", "|---|---:|---|"])
        for row in gaps["negative"]:
            lines.append(f"| {_cell(row['id'])} | {row['phase']} | "
                         f"{_cell(row['title'])} |")
    else:
        lines.append("None.")
    for title, key in (
            (f"No test reference ({len(gaps['no_test_ref'])})", "no_test_ref"),
            (f"No code reference ({len(gaps['no_code_ref'])})", "no_code_ref"),
            (f"No Lean reference ({len(gaps['no_lean_ref'])})", "no_lean_ref"),
    ):
        lines.extend(["", f"### {title}", ""])
        if gaps[key]:
            for line in _wrapped_ids(gaps[key]):
                lines.append(f"- {line}")
        else:
            lines.append("None.")

    overlaps = payload["overlaps"]
    lines.extend([
        "",
        "## Repetition and overlap",
        "",
        f"### Most shared code modules (top {TOP_SHARED})",
        "",
    ])
    if overlaps["shared_code"]:
        lines.extend(["| Module | Studies |", "|---|---:|"])
        for row in overlaps["shared_code"]:
            lines.append(f"| {_cell(row['ref'])} | {row['studies']} |")
    else:
        lines.append("None.")
    lines.extend([
        "",
        f"### Most shared tests (top {TOP_SHARED})",
        "",
    ])
    if overlaps["shared_test"]:
        lines.extend(["| Test | Studies |", "|---|---:|"])
        for row in overlaps["shared_test"]:
            lines.append(f"| {_cell(row['ref'])} | {row['studies']} |")
    else:
        lines.append("None.")

    for title, key, header in (
            (f"Same code set ({len(overlaps['same_code'])} groups)",
             "same_code", "Shared code"),
            (f"Same test set ({len(overlaps['same_test'])} groups)",
             "same_test", "Shared tests"),
    ):
        lines.extend(["", f"### {title}", ""])
        groups = overlaps[key]
        if groups:
            lines.extend([f"| {header} | Studies | Study ids |",
                          "|---|---:|---|"])
            for group in groups:
                refs_text = ", ".join(group["refs"])
                ids_text = ", ".join(group["studies"])
                lines.append(f"| {_cell(refs_text)} | "
                             f"{len(group['studies'])} | {_cell(ids_text)} |")
        else:
            lines.append("None.")

    pairs = overlaps["close_questions"]
    lines.extend([
        "",
        f"### Close questions ({len(pairs)} pairs)",
        "",
        f"Two questions are close when they share at least "
        f"{CLOSE_QUESTION_MIN_WORDS} words and at least "
        f"{CLOSE_QUESTION_SHARE_NUM}/{CLOSE_QUESTION_SHARE_DEN} of the "
        "shorter question's words.",
        "",
    ])
    if pairs:
        lines.extend(["| Study A | Study B | Shared words |", "|---|---|---:|"])
        for pair in pairs:
            lines.append(f"| {_cell(pair['a'])} | {_cell(pair['b'])} | "
                         f"{pair['shared']}/{pair['shorter']} |")
    else:
        lines.append("None.")
    return "\n".join(lines) + "\n"


def load_inputs(studies_dir: Optional[Path] = None,
                work_path: Optional[Path] = None
                ) -> Tuple[Dict[str, Dict[str, Any]],
                           List[Dict[str, Any]]]:
    """Read the manifests and the ``items`` rows of ``WORK.yaml``.

    Only those two kinds of file are read.  ``load_manifests`` keeps its own
    in-process cache keyed by file modification time; nothing is written.
    """
    manifests = load_manifests(studies_dir)
    path = Path(work_path) if work_path is not None else WORK_REGISTER
    raw = yaml_load(path.read_text(encoding="utf-8")) if path.is_file() else {}
    rows = raw.get("items") if isinstance(raw, dict) else None
    rows = [row for row in (rows or []) if isinstance(row, dict)]
    return manifests, rows


def yaml_load(text: str) -> Any:
    """Parse YAML with the same safe loader the manifests use."""
    import yaml as _yaml
    loader = getattr(_yaml, "CSafeLoader", _yaml.SafeLoader)
    return _yaml.load(text, Loader=loader)


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        prog="python3 -m glm_universal.corpus.overview",
        description="Read-only overview of the study manifests by area and "
                    "theme, with gap and overlap views.")
    parser.add_argument("--json", action="store_true",
                        help="print the payload as JSON instead of Markdown")
    parser.add_argument("--write", metavar="PATH",
                        help="write the report to PATH instead of stdout")
    args = parser.parse_args(argv)
    manifests, rows = load_inputs()
    payload = build_overview(manifests, rows)
    if args.json:
        text = json.dumps(payload, indent=1, sort_keys=True) + "\n"
    else:
        text = render_markdown(payload)
    if args.write:
        Path(args.write).write_text(text, encoding="utf-8")
    else:
        sys.stdout.write(text)
    return 0


if __name__ == "__main__":  # pragma: no cover
    sys.exit(main())
