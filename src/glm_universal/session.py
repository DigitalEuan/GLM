"""``glm_universal.session`` -- the round's brief, read from the repository.

*Created 4 December 2026 (the agent-development round).*

*Last altered 17 December 2026 (Phase 317: ``WORK.yaml`` carries ``active_task``,
``decisions`` and ``open_questions``; :func:`task_card` builds the current
task card and :func:`brief` and :func:`render` show it).*

*Last altered 12 December 2026 (the owner's hold on the standing checks: while
it is held the brief's next action is the hold itself, no gate command is
printed with a line to take, and a stale measurement is reported as held rather
than owed).*

*Last altered 4 December 2026 (the same day, second pass: :func:`shelf`,
:func:`lean_matches`, :func:`context` and :func:`render_context`, because the
brief told a session what was open but not what the tree already held on it;
``brief --about`` is now the first command of the ``take`` action).*

*Last altered 5 December 2026 (the next day: the digest-ordering rule stated
below and in ``brief --help``, so a round meets it before it pays for it; and
the shelf, context and ``read:`` joins simplified to one pass each).*

Why it exists
-------------
The repository already holds everything a session needs to start, in three
faces that nothing joined:

* **``STATUS.md`` §2** -- what is open, in prose, sharpest first;
* **``studies/*.yaml``** -- what each study found: its question, its verdict,
  its marks, the files it names, and the Lean files it is still owed;
* **``source_material/INTAKE.yaml``** -- every supplied item and its stage.

A session had to read all three and hold them together in its head, which is
exactly the work that gets dropped.  This module reads them once and prints
the result, so the repository informs the round rather than the round
remembering the repository.

**``WORK.yaml``** (schema ``glm-work/v1``) is the join: one row per open
§2.1 line, naming the studies that state it and what is next.  The register is
the only hand-written part; everything else here is read from the tree.  It
also holds the active task card, the decisions and the open questions, so a
session reads them in the same file as the task rows.

What it reads, and nothing else
-------------------------------
* :mod:`glm_universal.corpus.study_index` -- the manifests, through the one
  loader the GLM's ``study`` query kind also reads, so machine and reader see
  one corpus;
* :func:`status_todo` -- §2.1, §2.2 and §2.3 of ``STATUS.md``, by rule;
* :func:`tree_state` -- the corpus gate record and the sign-off ledger, read
  from the files they are stored in (no digest is recomputed here);
* :func:`intake_state` -- the intake ledger, when PyYAML can read it;
* :func:`environment_state` -- which interpreter has PyYAML and pytest, and
  whether Lean is installed here.

It takes no measurement, runs no subprocess and writes nothing, so it costs a
second and can be run at every step of a round.  The gates it prints are the
ones a round must run; it never claims on their behalf that they passed.

Order of a round: render to a stable digest first, then measure
---------------------------------------------------------------
Every stored measurement is guarded by the digest of the corpus it read, so
one document edit stales all of them at once -- and a re-take made before the
render has settled is stale on arrival, paid for twice.  The order is forced,
not preferred:

1. write the documents and the code;
2. ``corpus --refresh``, and again if that render rewrote a document, so the
digest the gate records is the digest of the text on disk;
3. only then re-take the measurements the gate names, each with the command
   on its own line (``brief`` prints them, so the order is visible exactly
   where it is needed);
4. ``corpus --check``, which is the only statement that the tree is current.

It never re-takes a measurement itself: that is minutes of work and belongs
to the session.  The same sentence is the epilog of ``brief --help``
(:data:`glm_universal.constants.DIGEST_ORDER`), which is where a session that
reads no source still meets it.

    PYTHONPATH=src python3 -m glm_universal.tools brief
    PYTHONPATH=src python3 -m glm_universal.tools brief --about "the leech lattice"
    PYTHONPATH=src python3 -m glm_universal.tools brief --json
    PYTHONPATH=src python3 -m glm_universal.tools brief --check

Exit codes: ``0`` if what was asked for holds, ``1`` if ``--check`` found the
register, ``STATUS.md`` and the manifests out of step, ``2`` if the arguments
were not understood.

*Last altered 10 December 2026 (the owner's lock on the documents check): the
brief prints the lock where it printed the gate, and a locked gate is no next
action -- a session reading ``source_material/ToDo/`` does not spend the round
on it.*
"""
from __future__ import annotations

import argparse
import importlib.util
import json
import platform
import re
import shutil
import sys
from datetime import date
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from . import constants as C
from .corpus import caches as ca
from .corpus import gate as gt
from .corpus import study_index as si

__all__ = [
    "WORK_SCHEMA",
    "STAGES",
    "RegisterError",
    "load_register",
    "validate_register",
    "register_rows",
    "task_card",
    "QUESTION_STATUSES",
    "status_todo",
    "study_state",
    "tree_state",
    "environment_state",
    "intake_state",
    "shelf",
    "lean_matches",
    "context",
    "render_context",
    "register_problems",
    "brief",
    "render",
    "main",
]

#: The register's schema name, as ``WORK.yaml`` declares it.
WORK_SCHEMA = "glm-work/v1"

#: What a register row may say about the work (the one definition, D21).
STAGES: Tuple[str, ...] = tuple(C.WORK_STAGES)

#: The stage names a human reads, in the register's own vocabulary.
STAGE_WORDS: Mapping[str, str] = {
    "ready": "a round can take it now",
    "ongoing": "a standing programme, worked phase by phase",
    "blocked-owner": "waiting on the owner",
    "parked": "parked by the owner",
    "measured": "done, awaiting the close",
    "done": "done",
}

#: What an entry of ``WORK.yaml`` ``open_questions`` may say about its state.
QUESTION_STATUSES: Tuple[str, ...] = ("open", "answered", "closed")

#: The ``STATUS.md`` subsections the register is checked against.
_ITEM_SECTIONS: Tuple[str, ...] = ("2.1", "2.2", "2.3")

#: How many register rows, studies and intake items the text brief shows.
_SHOWN = 6

_H2 = re.compile(r"^##\s+(.*\S)\s*$")
_H3 = re.compile(r"^###\s+(.*\S)\s*$")
_SUBSECTION = re.compile(r"^\s*(2\.\d+)\b")
_ITEM_AFTER = re.compile(r"^\s*(\d+[a-z]?)\.\s+\*\*(.+?)\*\*\s*(.*)$")
_ITEM_BEFORE = re.compile(r"^\*\*(\d+[a-z]?)\.\s+(.+?)\*\*\s*(.*)$")
_BULLET = re.compile(r"^\s*[*-]\s+\*\*(.+?)\*\*\s*(.*)$")


class RegisterError(Exception):
    """``WORK.yaml`` is missing, unreadable, or not a register."""


# ---------------------------------------------------------------------------
# The register


def _yaml():
    """PyYAML, or a refusal that says how to get it (the manifests need it too)."""
    try:
        import yaml  # noqa: F401  (PyYAML)
    except ImportError as exc:  # pragma: no cover - environment dependent
        raise RegisterError(
            "PyYAML is needed to read WORK.yaml and the study manifests; "
            "run: python3 -m venv .venv && .venv/bin/pip install -q pyyaml"
        ) from exc
    return yaml


def load_register(path: Optional[Path] = None) -> Dict[str, Any]:
    """Read ``WORK.yaml`` (the register) as a mapping."""
    target = Path(path) if path is not None else C.WORK_REGISTER
    try:
        text = target.read_text(encoding="utf-8")
    except OSError as exc:
        raise RegisterError(f"no register at {target}: {exc}") from exc
    try:
        parsed = _yaml().safe_load(text)
    except Exception as exc:  # pragma: no cover - malformed YAML
        raise RegisterError(f"{target} is not YAML: {exc}") from exc
    if not isinstance(parsed, Mapping):
        raise RegisterError(f"{target} must hold a mapping, not {type(parsed).__name__}")
    return dict(parsed)


def _rows(entries: Any) -> List[Dict[str, Any]]:
    """Normalise register entries, filling the defaults a row may leave out."""
    out: List[Dict[str, Any]] = []
    for entry in entries or []:
        if not isinstance(entry, Mapping):
            continue
        studies = entry.get("studies") or []
        if isinstance(studies, str):
            studies = [studies]
        out.append({
            "id": str(entry.get("id") or ""),
            "marker": str(entry.get("marker") or ""),
            "title": str(entry.get("title") or ""),
            "section": str(entry.get("section") or "2.1"),
            "stage": str(entry.get("stage") or "ready"),
            "studies": tuple(str(s) for s in studies),
            "read": str(entry.get("read") or ""),
            "next": str(entry.get("next") or ""),
            "way": str(entry.get("way") or ""),
        })
    return out


def register_rows(register: Mapping[str, Any], *,
                  waiting: bool = False) -> List[Dict[str, Any]]:
    """The register's rows, in the order they are written."""
    return _rows(register.get("waiting") if waiting else register.get("items"))


def _all_rows(register: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """Every row, the ones waiting on the owner included (the checked set)."""
    return register_rows(register) + register_rows(register, waiting=True)


def validate_register(register: Mapping[str, Any]) -> List[str]:
    """Every defect the register can show by itself, as plain sentences."""
    problems: List[str] = []
    if register.get("schema") != WORK_SCHEMA:
        problems.append(
            f"register schema is {register.get('schema')!r}, "
            f"not {WORK_SCHEMA!r}")
    if not str(register.get("last_altered") or "").strip():
        problems.append("register has no last_altered date (directive D17)")
    ids: Dict[str, int] = {}
    for row in _all_rows(register):
        if not row["id"]:
            problems.append(f"register row with no id: {row['title']!r}")
        else:
            ids[row["id"]] = ids.get(row["id"], 0) + 1
        if row["stage"] not in STAGES:
            problems.append(
                f"row {row['id']} has stage {row['stage']!r}, "
                f"not one of {', '.join(STAGES)}")
        if not row["title"]:
            problems.append(f"row {row['id']} has no title")
        if not row["next"]:
            problems.append(f"row {row['id']} says nothing about what is next")
    for row_id, count in sorted(ids.items()):
        if count > 1:
            problems.append(f"register id {row_id!r} is used {count} times")
    row_ids = {row["id"] for row in _all_rows(register) if row["id"]}
    active = register.get("active_task")
    if active is not None:
        if not isinstance(active, Mapping):
            problems.append("field active_task must be a mapping")
        else:
            active_row = str(active.get("row") or "").strip()
            if not active_row:
                problems.append("active_task has no row")
            elif active_row not in row_ids:
                problems.append(
                    f"active_task row {active_row!r} is not a register row")
            if not str(active.get("phase") or "").strip():
                problems.append("active_task has no phase")
            for key in ("focus", "next_action"):
                if not str(active.get(key) or "").strip():
                    problems.append(f"active_task has no {key}")
            for key in ("files", "checks"):
                value = active.get(key)
                if value is not None and (
                        not isinstance(value, list)
                        or any(not isinstance(item, str)
                               or not item.strip() for item in value)):
                    problems.append(
                        f"active_task {key} must be a list of names or commands")
    for section, kind in (("decisions", "decision"),
                          ("open_questions", "question")):
        entries = register.get(section)
        if entries is None:
            continue
        if not isinstance(entries, list):
            problems.append(f"field {section} must be a list")
            continue
        seen_entries: Dict[str, int] = {}
        for index, entry in enumerate(entries):
            if not isinstance(entry, Mapping):
                problems.append(f"{section}[{index}] must be a mapping")
                continue
            entry_id = str(entry.get("id") or "").strip()
            if not entry_id:
                problems.append(f"{section}[{index}] has no id")
            else:
                seen_entries[entry_id] = seen_entries.get(entry_id, 0) + 1
            if not str(entry.get(kind) or "").strip():
                problems.append(f"{section}[{index}] has no {kind}")
            if not str(entry.get("date") or "").strip():
                problems.append(f"{section}[{index}] has no date")
            row_id = str(entry.get("row") or "").strip()
            if row_id and row_id not in row_ids:
                problems.append(
                    f"{section}[{index}] row {row_id!r} is not a register row")
            if section == "open_questions":
                status = str(entry.get("status") or "").strip()
                if not status:
                    problems.append(f"{section}[{index}] has no status")
                elif status not in QUESTION_STATUSES:
                    problems.append(
                        f"{section}[{index}] status {status!r} is not one of "
                        f"{', '.join(QUESTION_STATUSES)}")
                if not str(entry.get("needs") or "").strip():
                    problems.append(f"{section}[{index}] has no needs")
        for entry_id, count in sorted(seen_entries.items()):
            if count > 1:
                problems.append(
                    f"{section} id {entry_id!r} is used {count} times")
    return problems


def _task_entries(entries: Any, kind: str) -> List[Dict[str, Any]]:
    """Normalise the decisions or open questions of ``WORK.yaml``."""
    out: List[Dict[str, Any]] = []
    for entry in entries or []:
        if not isinstance(entry, Mapping):
            continue
        if kind == "decisions":
            out.append({
                "id": str(entry.get("id") or ""),
                "date": str(entry.get("date") or ""),
                "row": str(entry.get("row") or ""),
                "decision": str(entry.get("decision") or ""),
                "why": str(entry.get("why") or ""),
            })
        else:
            out.append({
                "id": str(entry.get("id") or ""),
                "date": str(entry.get("date") or ""),
                "row": str(entry.get("row") or ""),
                "question": str(entry.get("question") or ""),
                "needs": str(entry.get("needs") or ""),
                "status": str(entry.get("status") or "open"),
            })
    return out


def task_card(register: Mapping[str, Any],
              rows: Sequence[Mapping[str, Any]],
              waiting: Sequence[Mapping[str, Any]] = ()) -> Dict[str, Any]:
    """The current task card: active row, focus, next step, decisions and questions."""
    if not isinstance(register, Mapping):
        return {}
    active = register.get("active_task")
    active = active if isinstance(active, Mapping) else {}
    every = list(rows) + list(waiting)
    by_id = {row["id"]: row for row in every if row.get("id")}
    row = by_id.get(str(active.get("row") or "").strip())
    if row is None:
        row = next((item for item in rows if item.get("stage") == "ready"), None)
    if row is None and not active:
        return {}
    decisions = _task_entries(register.get("decisions"), "decisions")
    questions = [entry for entry in _task_entries(
        register.get("open_questions"), "open_questions")
        if entry["status"] == "open"]
    files = active.get("files") or []
    checks = active.get("checks") or []
    return {
        "row": row["id"] if row else "",
        "title": row["title"] if row else "",
        "stage": row["stage"] if row else "",
        "marker": row["marker"] if row else "",
        "section": row["section"] if row else "",
        "studies": list(row["studies"]) if row else [],
        "read": row["read"] if row else "",
        "phase": active.get("phase", ""),
        "focus": str(active.get("focus") or ""),
        "next_action": str(active.get("next_action")
                           or (row["next"] if row else "")),
        "files": [str(item) for item in files]
        if isinstance(files, list) else [],
        "checks": [str(item) for item in checks]
        if isinstance(checks, list) else [],
        "decisions": decisions,
        "open_questions": questions,
    }


def _norm_title(text: Any) -> str:
    """A title reduced to what survives punctuation and line wrapping."""
    return re.sub(r"[^a-z0-9]+", " ", str(text).lower()).strip()


# ---------------------------------------------------------------------------
# STATUS.md, by rule


def _item(line: str, section: str, number: int) -> Optional[Dict[str, Any]]:
    """One To-Do item, if the line starts one."""
    for pattern in (_ITEM_BEFORE, _ITEM_AFTER):
        match = pattern.match(line)
        if match:
            return {
                "marker": match.group(1),
                "title": match.group(2).strip(),
                "lead": match.group(3).strip(),
                "section": section,
                "line": number,
            }
    match = _BULLET.match(line)
    if match:
        return {
            "marker": "",
            "title": match.group(1).strip(),
            "lead": match.group(2).strip(),
            "section": section,
            "line": number,
        }
    return None


def status_todo(text: Optional[str] = None,
                path: Optional[Path] = None) -> Dict[str, Any]:
    """§2 of ``STATUS.md``: its subsections, and the items under them.

    Only the *lead* of an item is read -- its number and bold title, or the
    bold lead of a §2.2/§2.3 bullet.  The body of an item is prose a round
    reads, not a field, and pretending to parse it would be a claim the text
    does not support.
    """
    target = Path(path) if path is not None else C.STATUS_DOCUMENT
    if text is None:
        text = target.read_text(encoding="utf-8")
    items: List[Dict[str, Any]] = []
    counts: Dict[str, int] = {}
    inside = False
    section = ""
    for number, line in enumerate(text.splitlines(), 1):
        heading = _H2.match(line)
        if heading:
            title = heading.group(1).strip()
            inside = title.startswith("2.")
            section = ""
            continue
        if not inside:
            continue
        sub = _H3.match(line)
        if sub:
            label = _SUBSECTION.match(sub.group(1).strip())
            section = label.group(1) if label else ""
            continue
        if section not in _ITEM_SECTIONS:
            continue
        found = _item(line, section, number)
        if found:
            items.append(found)
            counts[section] = counts.get(section, 0) + 1
    return {
        "document": str(target),
        "items": items,
        "counts": counts,
        "questions": [i for i in items if i["section"] == "2.1"],
        "waiting": [i for i in items if i["section"] == "2.3"],
    }


# ---------------------------------------------------------------------------
# The manifests, the tree, the intake, the environment


def study_state(index: Optional[si.StudyIndex] = None) -> Dict[str, Any]:
    """What the study manifests say the system holds and is still owed."""
    idx = index if index is not None else si.study_index()
    ids = list(idx.ids)
    if not ids:
        return {"available": False, "studies": 0, "reason":
                "no manifest could be read (PyYAML absent, or studies/ empty)"}
    statuses: Dict[str, int] = {}
    faculties: Dict[str, int] = {}
    missed: List[Tuple[str, Tuple[str, ...]]] = []
    declared = met = 0
    for sid in ids:
        data = idx.get(sid) or {}
        status = str(data.get("status") or "unknown")
        statuses[status] = statuses.get(status, 0) + 1
        faculty = str(data.get("faculty") or "unknown")
        faculties[faculty] = faculties.get(faculty, 0) + 1
        marks = idx.marks(sid)
        declared += len(marks["declared"])
        met += len(marks["met"])
        if marks["missed"]:
            missed.append((sid, tuple(marks["missed"])))
    gaps = idx.lean_gaps()
    by_lean: Dict[str, List[Tuple[str, str]]] = {}
    for sid, ref, kind in gaps:
        by_lean.setdefault(ref, []).append((sid, kind))
    missed.sort(key=lambda pair: (-len(pair[1]), pair[0]))
    return {
        "available": True,
        "studies": len(ids),
        "statuses": statuses,
        "faculties": faculties,
        "marks_declared": declared,
        "marks_met": met,
        "with_missed_marks": len(missed),
        "missed": [(sid, list(marks)) for sid, marks in missed],
        "lean_owed": len(gaps),
        "lean_files": {ref: [list(pair) for pair in pairs]
                       for ref, pairs in sorted(by_lean.items())},
    }


def environment_state() -> Dict[str, Any]:
    """Which interpreter has what, and what this workspace cannot run."""
    venv = C.VENV_PYTHON
    return {
        "python": platform.python_version(),
        "interpreter": sys.executable,
        "yaml": importlib.util.find_spec("yaml") is not None,
        "pytest": importlib.util.find_spec("pytest") is not None,
        "lean": shutil.which("lake") is not None,
        "venv": venv.exists(),
        "venv_python": str(venv) if venv.exists() else "",
    }


def tree_state() -> Dict[str, Any]:
    """The corpus gate record and the sign-off ledger, as they are stored."""
    stored = gt.stored()
    held = gt.locked()
    unchanged = gt.unchanged_since_pass()
    if held is not None:
        #  The owner's lock (10 December 2026) outranks the record: while it is
        #  held the check is not run, so no verdict on this tree is claimed.
        corpus = {"state": "locked", "at": str(held.get("at") or ""),
                  "by": str(held.get("by") or ""),
                  "why": str(held.get("why") or "")}
    elif unchanged is not None:
        corpus = {"state": "unchanged", "at": str(unchanged.get("at") or "")}
    elif stored:
        corpus = {"state": "moved", "at": str(stored.get("at") or "")}
    else:
        corpus = {"state": "never", "at": ""}
    signoff: Dict[str, Any] = {}
    try:
        from .signoff import ledger as sl
        book = sl.load_ledger()
        units = book.get("units") or {}
        statuses: Dict[str, int] = {}
        for row in units.values():
            status = str(row.get("status") or "unknown")
            statuses[status] = statuses.get(status, 0) + 1
        signed = [str(row.get("signed_at") or "") for row in units.values()]
        signoff = {
            "schema": book.get("schema"),
            "units": len(units),
            "statuses": statuses,
            "last_signed": max(signed) if signed else "",
        }
        #  A ledger written under an older schema signs nothing now: the
        #  loader returns an empty book, and saying so is more useful than
        #  reporting "0 units" as if the tree had no tests.
        if book.get("superseded_schema") is not None:
            signoff["superseded_schema"] = book["superseded_schema"]
    except Exception as exc:  # pragma: no cover - a damaged ledger
        signoff = {"error": str(exc)}
    return {"corpus": corpus, "signoff": signoff}


def intake_state() -> Dict[str, Any]:
    """The intake ledger: what is in ``ToDo/`` and what each item still needs."""
    try:
        from .intake import actions as ia
        rows = ia.status_rows()
    except Exception as exc:
        return {"available": False, "reason": str(exc), "todo": []}
    todo = [row for row in rows if row.get("folder") == "ToDo"]
    stages: Dict[str, int] = {}
    for row in todo:
        stages[row["stage"]] = stages.get(row["stage"], 0) + 1
    return {
        "available": True,
        "items": len(rows),
        "stages": stages,
        #  13 December 2026 (Phase 249): the open items no `glm_use` reaches.
        #  The count is pinned by `constants.INTAKE_NEVER_RUN`; `brief`
        #  prints it each round so an item taken for the list rather than for
        #  the machine is read where the next step is read.
        "never_run": [row["id"] for row in todo
                      if not row.get("glm_use")],
        "todo": [
            {"id": row["id"], "stage": row["stage"],
             "next": row.get("next_step") or "",
             "lean_owed": bool(row.get("lean_owed"))}
            for row in todo
        ],
    }


# ---------------------------------------------------------------------------
# What the repository already holds

#: How many files a manifest kind shows before it is counted rather than named.
_FILES_SHOWN = 4

#: How many declarations a context names.
_LEAN_SHOWN = 8

#: The stages a register row cannot be picked up from: nothing is left to read.
_CLOSED_STAGES: Tuple[str, ...] = ("done", "measured")

#: Words a question carries that name nothing (the addresses are built from
#: content words; a context match must not be made of grammar).
_STOP = frozenset(
    "the a an of and or to in on for with by is are be was were it its this "
    "that these those as at from how what why does do can into not no one two "
    "we us our i you your there their they them then than so if when which "
    "who whom whose all any each every more most some such only also just "
    "about again against between both but did have has had he she his her"
    .split())

#: A word inside a name: ``GLM.HeadSet.mono_2`` -> head, set, mono, 2.
_NAME_WORD = re.compile(r"[A-Z]+(?![a-z])|[A-Z]?[a-z]+|\d+")


def _query_words(text: Any) -> List[str]:
    """The content words of a question, in order, without duplicates."""
    out: List[str] = []
    for raw in _NAME_WORD.findall(str(text)):
        word = raw.lower()
        if len(word) > 2 and word not in _STOP and word not in out:
            out.append(word)
    return out


def _manifest_files(index: si.StudyIndex, sid: str) -> Dict[str, Tuple[str, ...]]:
    """The files a study's manifest says it wrote, and the Lean it still owes."""
    refs = (index.get(sid) or {}).get("file_refs") or {}
    out: Dict[str, Tuple[str, ...]] = {}
    for kind in ("code", "test", "lean", "lean_held", "lean_missing", "wheel"):
        values = tuple(str(v) for v in refs.get(kind) or [])
        if values:
            out[kind] = values
    return out


def _in_place(files: Mapping[str, Any]) -> Dict[str, List[str]]:
    """The files a manifest says a study wrote, clipped to what the text names."""
    return {kind: list(files.get(kind) or ())[:_FILES_SHOWN]
            for kind in ("lean", "code", "test") if files.get(kind)}


def _lean_owed(files: Mapping[str, Any]) -> List[str]:
    """The Lean a study cites that the tree does not hold (missing or held)."""
    return ([str(name) for name in files.get("lean_missing") or ()]
            + [str(name) for name in files.get("lean_held") or ()])


def shelf(rows: Sequence[Mapping[str, Any]], index: si.StudyIndex,
          *, limit: int = 4) -> List[Dict[str, Any]]:
    """What each open register line already has in the tree.

    The register names studies; each manifest names the prose, the code, the
    tests and the Lean the study wrote, and the Lean it is still owed.  Read
    together they answer the question a session asks before it starts -- *is
    this already done somewhere?* -- from the tree rather than from memory.
    That is the join ``WORK.yaml`` exists for, and it costs nothing extra: the
    manifests are already loaded for the brief.
    """
    out: List[Dict[str, Any]] = []
    for row in rows:
        if str(row.get("stage")) in _CLOSED_STAGES:
            continue
        studies: List[Dict[str, Any]] = []
        for sid in row.get("studies") or ():
            data = index.get(sid) or {}
            if not data:
                continue
            files = _manifest_files(index, sid)
            marks = index.marks(sid)
            studies.append({
                "id": sid,
                "title": str(data.get("title") or ""),
                "status": str(data.get("status") or "unknown"),
                "verdict": str(data.get("verdict") or ""),
                "files": {kind: len(values) for kind, values in files.items()},
                "in_place": _in_place(files),
                "lean_owed": _lean_owed(files),
                "marks": f"{len(marks['met'])}/{len(marks['declared'])}",
            })
        if studies:
            out.append({"id": row["id"], "title": row["title"],
                        "stage": row["stage"], "studies": studies})
        if len(out) >= limit:
            break
    return out


def lean_matches(text: Any, *, limit: int = _LEAN_SHOWN,
                 declarations: Optional[Sequence[Any]] = None
                 ) -> Tuple[List[Dict[str, Any]], int]:
    """Declarations already in the Lean tree whose names carry the words.

    Proved facts are the most reusable thing in the repository and the least
    discoverable: 9,847 declarations across the development, and nothing told
    a session which of them already states what it is about to prove.  This
    reads the stored address book (not the tree) and returns the names that
    match, with the file and line to read.

    """
    words = _query_words(text)
    if not words:
        return [], 0
    if declarations is None:
        try:
            from .reasoning import lean_address as la
            declarations = la.declarations()
        except Exception:  # pragma: no cover - no Lean tree, no addresses
            return [], 0
    wanted = set(words)
    need = max(1, min(len(wanted), 2))
    scored: List[Tuple[int, int, Any]] = []
    for decl in declarations:
        tokens = {w.lower() for w in _NAME_WORD.findall(str(decl.name))}
        hit = len(tokens & wanted)
        if hit >= need:
            scored.append((hit, len(str(decl.name)), decl))
    scored.sort(key=lambda item: (-item[0], item[1], str(item[2].name)))
    found = [
        {"name": str(d.name), "kind": str(getattr(d, "kind", "")),
         "file": str(getattr(d, "file", "")),
         "line": int(getattr(d, "line", 0) or 0),
         "statement": _clip(getattr(d, "statement", ""), 140)}
        for _, _, d in scored[:limit]
    ]
    return found, len(scored)


def context(text: Any, *, index: Optional[si.StudyIndex] = None,
            nav: Optional[Mapping[str, Any]] = None,
            register: Optional[Mapping[str, Any]] = None,
            declarations: Optional[Sequence[Any]] = None,
            intake: bool = True,
            intake_seen: Optional[Mapping[str, Any]] = None,
            limit: int = 6) -> Dict[str, Any]:
    """Everything the repository already holds that bears on one subject.

    This is the join a session needs mid-round, when the subject is a thing it
    is working on rather than a line of the register: the studies whose titles
    claim it (and the files they wrote), the document sections that share its
    words, the Lean declarations already stated, the supplied items in the
    intake, and the open register rows that cover it.  ``navigate`` supplies
    the first two, the stored Lean addresses the third, and nothing here is
    computed twice: ``intake_seen`` is the intake state a caller has already
    read, so the brief reads that ledger once rather than twice.
    """
    question = " ".join(str(text).split())
    idx = index if index is not None else si.study_index()
    if nav is None:
        from .corpus import navigate as nv
        books = nv.navigate(question, index=idx)
    else:
        books = nav
    words = _query_words(question)
    wanted = set(words)

    studies: List[Dict[str, Any]] = []
    for card in (books.get("studies") or [])[:limit]:
        files = card.get("files") or {}
        studies.append({
            "id": card.get("id"),
            "title": str(card.get("title") or ""),
            "status": str(card.get("status") or ""),
            "verdict": _clip(card.get("verdict"), 200),
            "covering": bool(card.get("covering")),
            "shared": str(card.get("shared") or ""),
            "in_place": _in_place(files),
            "lean_owed": _lean_owed(files),
        })

    lean, lean_total = lean_matches(question, declarations=declarations)

    rows: List[Dict[str, Any]] = []
    loaded = register
    if loaded is None:
        try:
            loaded = load_register()
        except RegisterError:
            loaded = None
    if loaded is not None:
        named_ids = {str(study["id"]) for study in studies}
        for row in register_rows(loaded):
            shared = len(set(_query_words(row["title"])) & wanted)
            named = [sid for sid in row["studies"] if sid in named_ids]
            if named or shared >= 2:
                rows.append({"id": row["id"], "title": row["title"],
                             "stage": row["stage"], "section": row["section"],
                             "marker": row["marker"], "named": named,
                             "shared": shared})

    if intake_seen is not None:
        seen = intake_seen.get("todo") or ()
    else:
        seen = (intake_state().get("todo") or ()) if intake else ()
    intake_rows: List[Dict[str, Any]] = []
    for item in seen:
        if set(_query_words(item.get("id", ""))) & wanted:
            intake_rows.append({"id": item["id"], "stage": item["stage"],
                                "next": _clip(item.get("next"), 120)})

    return {
        "text": question,
        "words": sorted(words),
        "studies": studies,
        "studies_matched": books.get("studies_matched", len(studies)),
        "covering": [s["id"] for s in studies if s["covering"]],
        "sections": list(books.get("sections") or ())[:limit],
        "sections_matched": books.get("sections_matched", 0),
        "sections_shared": books.get("sections_shared", 0),
        "sections_complete": bool(books.get("sections_complete", False)),
        "lean": lean,
        "lean_matched": lean_total,
        "register": rows,
        "intake": intake_rows,
        "reuse": books.get("reuse") or {},
        "gaps": list(books.get("gaps") or ())[:limit],
    }


def render_context(about: Mapping[str, Any]) -> str:
    """The context as text: what exists, where, and what it still owes."""
    out: List[str] = []
    out.append(f"WHAT ALREADY EXISTS  {about.get('text', '')}")
    out.append(f"  words      {' '.join(about.get('words') or []) or '(none)'}")

    studies = about.get("studies") or []
    matched = about.get("studies_matched", len(studies))
    covering = about.get("covering") or []
    if studies:
        out.append(f"  studies    {matched} bear on it"
                   + (f"; the title claims it: {', '.join(covering)}"
                      if covering else ""))
        for study in studies:
            out.append(f"    - {study['id']} [{study['status']}] "
                       f"{_clip(study['title'], 72)}")
            if study.get("verdict"):
                out.append(f"      verdict: {study['verdict']}")
            in_place = study.get("in_place") or {}
            if in_place:
                bits = []
                for kind, values in in_place.items():
                    shown = ", ".join(values)
                    more = " …" if len(values) >= _FILES_SHOWN else ""
                    bits.append(f"{kind} {shown}{more}")
                out.append(f"      in place: {'; '.join(bits)}")
            if study.get("lean_owed"):
                out.append(f"      Lean owed: "
                           f"{', '.join(study['lean_owed'][:_FILES_SHOWN])}")
    else:
        out.append("  studies    none of the 208 manifests bears on it")

    sections = about.get("sections") or []
    shared = about.get("sections_shared", 0)
    if sections:
        #  The shortlist is by address distance and is certified; a section
        #  that also shares a word with the question is listed first, and the
        #  count says which of the two readings each line is.
        if shared:
            out.append(f"  documents  {shared} sections share a word "
                       f"({about.get('sections_matched', shared)} within the radius)")
        else:
            out.append(f"  documents  no section shares a word with it; "
                       f"{about.get('sections_matched', len(sections))} sections "
                       f"lie within the radius, nearest first")
        for section in sections:
            mark = f"overlap {section['overlap']}"
            out.append(f"    - {section['address']} ({mark})")

    lean = about.get("lean") or []
    if lean:
        out.append(f"  Lean       {about.get('lean_matched', len(lean))} "
                   f"declarations carry the words, already in the tree")
        for decl in lean:
            where = f"{decl['file']}:{decl['line']}" if decl.get("file") else ""
            out.append(f"    - {decl['name']} ({where})")
            if decl.get("statement"):
                out.append(f"      {decl['statement']}")

    rows = about.get("register") or []
    if rows:
        out.append(f"  register   {len(rows)} open row(s) already cover it")
        for row in rows:
            marker = (f"§{row['section']} item {row['marker']}"
                      if row.get("marker") else f"§{row['section']}")
            out.append(f"    - {row['id']} [{row['stage']}] {marker}"
                       f"{('; names ' + ', '.join(row['named'])) if row.get('named') else ''}")

    intake = about.get("intake") or []
    if intake:
        out.append(f"  intake     {len(intake)} supplied item(s) in ToDo")
        for item in intake:
            out.append(f"    - {item['id']} [{item['stage']}] {item['next']}")
    return "\n".join(out)


# ---------------------------------------------------------------------------
# The join, and the next action


#: Where a ``read:`` field's file may live: the repository root, or ``studies/``
#: where every study document is (a row usually names the study bare).
_READ_DIRS: Tuple[str, ...] = ("", "studies")

#: What ends a file name in a ``read:`` field; the rest of the field is a
#: section reference (``§7.4``), which is prose and not checked.
_READ_END = re.compile(r"\s*§|\s+item\s+|,")


def _read_paths(read: str) -> List[str]:
    """The file names a register row's ``read:`` field points at."""
    out: List[str] = []
    for piece in str(read or "").split(";"):
        name = _READ_END.split(piece.strip())[0].strip()
        if name and ("." in name or "/" in name) and name not in out:
            out.append(name)
    return out


def _read_missing(read: str, root: Path) -> List[str]:
    """The files a ``read:`` field names that are not in the tree."""
    missing: List[str] = []
    for name in _read_paths(read):
        if not any((root / folder / name).exists() for folder in _READ_DIRS):
            missing.append(name)
    return missing


def register_problems(register: Mapping[str, Any],
                      status: Optional[Mapping[str, Any]] = None,
                      index: Optional[si.StudyIndex] = None,
                      root: Optional[Path] = None) -> List[str]:
    """The register, ``STATUS.md`` and the manifests, checked against each other.

    Three joins, and each one is a way the two faces drift apart:

    * the register is well formed (:func:`validate_register`);
    * every §2.1 item has a row, and every §2.1 row has its item -- taking a
      line means deleting it in both, in one edit;
    * every study a row names has a manifest.
    """
    problems = validate_register(register)
    doc = status if status is not None else status_todo()
    rows = [row for row in register_rows(register) if row["section"] == "2.1"]
    listed = {_norm_title(item["title"]): item
              for item in doc.get("items", []) if item["section"] == "2.1"}
    registered = {_norm_title(row["title"]): row for row in rows}
    for row in rows:
        if _norm_title(row["title"]) not in listed:
            problems.append(
                f"register row {row['id']} is not an item of STATUS.md 2.1 "
                f"({row['title']!r}); close it in both places")
    for key, item in sorted(listed.items()):
        if key not in registered:
            problems.append(
                f"STATUS.md 2.1 item {item['marker']} has no register row "
                f"({item['title']!r}); add it to WORK.yaml")
    every = _all_rows(register)
    known = set(index.ids) if index is not None else set()
    if known:
        for row in every:
            for sid in row["studies"]:
                if sid not in known:
                    problems.append(
                        f"register row {row['id']} names {sid}, which has no "
                        f"manifest in studies/")
    #  A row says what to read before it starts.  A document that has moved
    #  (or was retired) leaves the row pointing at nothing, and a session that
    #  followed it would read a file that is not there -- so that is a
    #  disagreement between the register and the tree, like the other three.
    base = Path(root) if root is not None else C.REPOSITORY_ROOT
    for row in every:
        for name in _read_missing(row.get("read") or "", base):
            problems.append(
                f"register row {row['id']} says read {name!r}, which is not "
                f"in the tree (root or studies/); repoint it or drop it")
    return problems


def _run_prefix(env: Mapping[str, Any]) -> str:
    """The interpreter a gate should be run with, as a command prefix."""
    if env.get("venv"):
        return "PYTHONPATH=src .venv/bin/python"
    return "PYTHONPATH=src python3"


def _actions(env: Mapping[str, Any], tree: Mapping[str, Any],
             items: Sequence[Mapping[str, Any]],
             waiting: Sequence[Mapping[str, Any]],
             studies: Mapping[str, Any],
             caches: Sequence[str] = ()) -> List[Dict[str, Any]]:
    """What to do next, in the order the repository says it must be done.

    The order is forced, not chosen: nothing read from the manifests is true
    until PyYAML is there, nothing measured is true until the corpus is
    current, and only then is a To-Do line worth taking.
    """
    run = _run_prefix(env)
    actions: List[Dict[str, Any]] = []
    if not env.get("yaml"):
        actions.append({
            "kind": "setup",
            "why": "PyYAML is missing, so the study manifests, the intake "
                   "ledger and WORK.yaml cannot be read: the GLM answers "
                   "nothing from the studies and the register is invisible.",
            "commands": [
                "python3 -m venv .venv && .venv/bin/pip install -q pyyaml pytest",
            ],
        })
        return actions
    if not env.get("pytest"):
        actions.append({
            "kind": "setup",
            "why": "pytest is missing, so no test gate and no sign-off can run.",
            "commands": [
                ".venv/bin/pip install -q pytest"
                if env.get("venv") else
                "python3 -m venv .venv && .venv/bin/pip install -q pyyaml pytest",
            ],
        })
    #  The owner's hold (12 December 2026): while the standing checks are
    #  halted, no gate and no re-take is the round's next action.  The hold is
    #  the action, printed before anything else, so a session meets it before
    #  it meets a command it must not run.
    corpus = tree.get("corpus") or {}
    held = corpus.get("state") == "locked"
    if held:
        actions.append({
            "kind": "held",
            "why": "the owner holds every standing check: corpus --check, "
                   "--refresh, --write and --remeasure, the cache census, the "
                   "pinned takes and the sign-off gate are halted until the "
                   "owner releases them in words. Ask before running one.",
            "commands": [],
        })
    #  A stale stored measurement is the reason the gate is not current, and a
    #  refresh does not re-take one: the cache names its own command, so that
    #  is the first action, ahead of the gate that reads it.
    if caches and not held:
        commands = [command for command in (_command_in(line) for line in caches)
                    if command]
        actions.append({
            "kind": "caches",
            "why": f"{len(caches)} stored measurements were taken against a "
                   f"tree that has moved since, so the corpus gate is not "
                   f"current; each line below names its own re-take",
            "commands": commands[:6],
        })
    if corpus.get("state") not in ("unchanged", "locked"):
        why = ("the corpus gate has not passed on this tree"
               if corpus.get("state") == "never" else
               f"the corpus gate last passed at {corpus.get('at')}; files have "
               f"moved since")
        actions.append({
            "kind": "gate",
            "why": why + ". Nothing measured before the refresh is this tree's.",
            "warn": "do not edit a document while --refresh runs (ITERATE.md "
                    "§0.1, hazard 1)",
            "commands": [f"{run} -m glm_universal.corpus --refresh",
                         f"{run} -m glm_universal.corpus --check"],
        })
    ready = [row for row in items if row["stage"] == "ready"]
    if ready:
        row = ready[0]
        commands = []
        if row["title"]:
            #  Before the line is taken: what the repository already has on
            #  it, then the wider navigation of studies and sections.
            commands.append(
                f'{run} -m glm_universal.tools brief --about "{row["title"]}"')
            commands.append(
                f'{run} -m glm_universal.corpus.navigate "{row["title"]}"')
        if not held:
            commands.extend([
                f"{run} -m glm_universal.tools brief --check",
                f"{run} -m glm_universal.corpus --check",
                f"{run} -m glm_universal.signoff --verify",
            ])
        actions.append({
            "kind": "take",
            "why": f"the first ready line of the work register "
                   f"(STATUS.md §{row['section']} item {row['marker'] or row['id']})",
            "id": row["id"],
            "title": row["title"],
            "studies": list(row["studies"]),
            "read": row["read"],
            "next": row["next"],
            "commands": commands,
        })
    elif waiting:
        actions.append({
            "kind": "owner",
            "why": "no line of the register is a round's to take; what is left "
                   "waits on the owner",
            "items": [row["title"] for row in waiting],
            "commands": [],
        })
    else:
        actions.append({
            "kind": "none",
            "why": "the register holds no open line: a new round starts by "
                   "writing one (STATUS.md §2.1 and WORK.yaml in one edit)",
            "commands": [],
        })
    if not env.get("lean"):
        actions.append({
            "kind": "limit",
            "why": "Lean is not installed in this workspace: `lake build` and "
                   "scripts/rebuild_lean.sh run on the owner's machine, and no "
                   "item is Lean verified here (ITERATE.md §0.4).",
            "commands": [f"{run} -m glm_universal.lean_check"],
        })
    if studies.get("available") and studies.get("lean_owed"):
        actions.append({
            "kind": "debt",
            "why": f"{studies['lean_owed']} Lean files the studies cite are "
                   f"missing or held; each study that cites one reports its "
                   f"Lean mark as not met",
            "commands": ["cat studies/_lean_files_needed.md"],
        })
    return actions


def brief(*, index: Optional[si.StudyIndex] = None,
          register: Optional[Mapping[str, Any]] = None,
          status: Optional[Mapping[str, Any]] = None,
          tree: Optional[Mapping[str, Any]] = None,
          env: Optional[Mapping[str, Any]] = None,
          intake: bool = True,
          about: Optional[str] = None,
          nav: Optional[Mapping[str, Any]] = None,
          declarations: Optional[Sequence[Any]] = None) -> Dict[str, Any]:
    """The round's brief: what the repository holds, and what to do next.

    Every part is injectable so the brief can be checked without the real
    tree (the tests do that); by default each part is read from the
    repository.
    """
    environment = dict(env) if env is not None else environment_state()
    tree_state_now = dict(tree) if tree is not None else tree_state()
    doc = dict(status) if status is not None else status_todo()

    problems: List[str] = []
    rows: List[Dict[str, Any]] = []
    waiting: List[Dict[str, Any]] = []
    #  Read the register once.  ``register_problems`` below begins with
    #  :func:`validate_register`, so validating here too would report every
    #  defect twice, and a second ``load_register`` would parse the file twice.
    loaded: Optional[Mapping[str, Any]] = register
    if loaded is None:
        if environment.get("yaml"):
            try:
                loaded = load_register()
            except RegisterError as exc:
                problems = [str(exc)]
        else:
            problems = ["WORK.yaml could not be read: PyYAML is missing"]

    studies = (study_state(index) if environment.get("yaml")
               else {"available": False, "studies": 0,
                     "reason": "PyYAML is missing"})
    idx = index if index is not None else (
        si.study_index() if environment.get("yaml") else None)
    if loaded is not None:
        rows = register_rows(loaded)
        waiting = register_rows(loaded, waiting=True)
        problems.extend(register_problems(loaded, status=doc, index=idx))

    #  The stored measurements, and the command each one names to re-take
    #  itself: the corpus gate's own words, read without running the gate.
    stale: List[str] = []
    if environment.get("yaml"):
        try:
            stale = list(ca.describe(ca.cache_census()))
        except Exception:  # pragma: no cover - a damaged cache directory
            stale = []

    actions = _actions(environment, tree_state_now, rows, waiting, studies,
                       stale)
    #  What the lines below can read before they start: the studies each row
    #  names, and the files those studies already put in the tree.
    in_place = shelf(rows, idx) if idx is not None else []
    #  The intake ledger is read once per brief: ``--about`` reads the same
    #  state the brief prints below, rather than walking it a second time.
    intake_now = (intake_state() if (intake and environment.get("yaml"))
                  else {"available": False, "reason": "not read", "todo": []})
    about_now = (context(about, index=idx, nav=nav,
                         register=loaded, declarations=declarations,
                         intake=intake, intake_seen=intake_now, limit=6)
                 if about else {})
    card = task_card(loaded, rows, waiting) if loaded is not None else {}
    return {
        "schema": WORK_SCHEMA,
        "date": date.today().isoformat(),
        "status_document": doc.get("document", ""),
        "environment": environment,
        "tree": tree_state_now,
        "task_card": card,
        "work": {
            "rows": rows,
            "waiting": waiting,
            "counts": _count_stages(rows),
            "waiting_counts": _count_stages(waiting),
        },
        "todo": {
            "counts": doc.get("counts", {}),
            "questions": len(doc.get("questions", [])),
            "waiting": len(doc.get("waiting", [])),
        },
        "studies": studies,
        "shelf": in_place,
        "about": about_now,
        "caches": stale,
        "intake": intake_now,
        "problems": problems,
        "actions": actions,
    }


def _count_stages(rows: Sequence[Mapping[str, Any]]) -> Dict[str, int]:
    counts: Dict[str, int] = {}
    for row in rows:
        stage = str(row.get("stage") or "")
        counts[stage] = counts.get(stage, 0) + 1
    return counts


def _clip(text: Any, limit: int) -> str:
    """One line, no longer than ``limit``."""
    flat = " ".join(str(text).split())
    return flat if len(flat) <= limit else flat[: limit - 1].rstrip() + "…"


_COMMAND = re.compile(r"`([^`]+)`")


def _command_in(line: str) -> str:
    """The command a ``caches.describe`` line names, or the empty string."""
    match = _COMMAND.search(line)
    return match.group(1).strip() if match else ""


# ---------------------------------------------------------------------------
# The text


def render(data: Mapping[str, Any]) -> str:
    """The brief as text: environment, tree, register, manifests, next."""
    out: List[str] = []
    env = data["environment"]
    out.append(f"GLM BRIEF  {data['date']}")
    about = data.get("about") or {}
    if about:
        out.append("")
        out.append(render_context(about))
    out.append("")
    out.append("ENVIRONMENT")
    out.append(f"  python {env['python']} at {env['interpreter']}")
    out.append(f"  venv: {'yes' if env['venv'] else 'no'}"
               f"  PyYAML: {'yes' if env['yaml'] else 'MISSING'}"
               f"  pytest: {'yes' if env['pytest'] else 'MISSING'}"
               f"  Lean: {'yes' if env['lean'] else 'no (owner machine)'}")
    if not env["yaml"]:
        out.append("  the study manifests and the work register cannot be read "
                   "until PyYAML is installed: see NEXT ACTION")

    tree = data["tree"]
    corpus = tree.get("corpus") or {}
    signoff = tree.get("signoff") or {}
    out.append("")
    out.append("TREE")
    if corpus.get("state") == "locked":
        #  The owner's hold (12 December 2026, widened from the documents
        #  check of 10 December 2026): every standing check is deferred, so no
        #  verdict on this tree is claimed here.
        out.append(f"  corpus gate   held at {corpus.get('at')} by "
                   f"{corpus.get('by') or 'the owner'}: "
                   f"{_clip(corpus.get('why'), 120)}")
        out.append("                deferred, not passed -- the tree is not "
                   "claimed current; the standing checks are halted and "
                   "`corpus --unlock` releases them")
    elif corpus.get("state") == "unchanged":
        out.append(f"  corpus gate   unchanged since {corpus.get('at')}")
    elif corpus.get("state") == "moved":
        out.append(f"  corpus gate   last passed {corpus.get('at')}, files have "
                   f"moved since")
    else:
        out.append("  corpus gate   never run on this tree")
    if signoff.get("error"):
        out.append(f"  sign-off      unreadable: {_clip(signoff['error'], 90)}")
    else:
        statuses = ", ".join(f"{k} {v}"
                             for k, v in sorted(signoff.get("statuses", {}).items()))
        caches = data.get("caches") or []
        if caches:
            if corpus.get("state") == "locked":
                out.append(f"  measurements  {len(caches)} stored measurement(s) "
                           f"stale; the re-take is held with the rest -- ask "
                           f"the owner before taking one")
            else:
                out.append(f"  measurements  {len(caches)} stored measurement(s) "
                           f"stale: the corpus gate is not current until each "
                           f"is re-taken (NEXT ACTION names them)")
        out.append(f"  sign-off      {signoff.get('units', 0)} units recorded"
                   f" ({statuses or 'none'}); last signed "
                   f"{signoff.get('last_signed') or 'never'}")
        if signoff.get("superseded_schema") is not None:
            out.append(f"                the stored ledger was written under "
                       f"schema {signoff['superseded_schema']} and signs "
                       f"nothing under schema {signoff.get('schema')}: the "
                       f"tree arrived unclosed (signoff --close re-takes it)")

    card = data.get("task_card") or {}
    if card.get("row") or card.get("focus"):
        out.append("")
        out.append("CURRENT TASK CARD  WORK.yaml (active task, decisions, "
                   "open questions)")
        if card.get("row"):
            marker = (f"§{card['section']} item {card['marker']}"
                      if card.get("marker") else f"§{card.get('section', '')}")
            out.append(f"  active: {card['row']} [{card['stage']}] "
                       f"{_clip(card.get('title', ''), 80)}")
            out.append(f"    {marker}; studies: "
                       f"{', '.join(card.get('studies') or []) or '(none)'}")
        if str(card.get("phase") or "").strip():
            out.append(f"    phase: {card['phase']}")
        if card.get("focus"):
            out.append(f"    focus: {_clip(card['focus'], 180)}")
        if card.get("next_action"):
            out.append(f"    next: {_clip(card['next_action'], 180)}")
        if card.get("files"):
            shown = card["files"][:6]
            more = " …" if len(card["files"]) > len(shown) else ""
            out.append(f"    files: {', '.join(shown)}{more}")
        for check in (card.get("checks") or [])[:4]:
            out.append(f"    check: {check}")
        decisions = card.get("decisions") or []
        if decisions:
            out.append(f"  decisions ({len(decisions)})")
            for entry in decisions[:4]:
                out.append(f"    - [{entry['id']}] {entry['date']}: "
                           f"{_clip(entry['decision'], 140)}")
            if len(decisions) > 4:
                out.append(f"    ... and {len(decisions) - 4} more")
        questions = card.get("open_questions") or []
        if questions:
            out.append(f"  open questions ({len(questions)})")
            for entry in questions[:4]:
                out.append(f"    - [{entry['id']}] "
                           f"{_clip(entry['question'], 140)}"
                           f" (needs {entry['needs']}; {entry['status']})")
            if len(questions) > 4:
                out.append(f"    ... and {len(questions) - 4} more")

    work = data["work"]
    rows = work["rows"]
    counts = ", ".join(f"{stage} {count}" for stage, count in work["counts"].items())
    out.append("")
    out.append(f"WORK REGISTER  WORK.yaml ({data['schema']})  "
               f"{len(rows)} rows: {counts or 'empty'}")
    shown = [row for row in rows if row["stage"] != "done"][: _SHOWN]
    for index, row in enumerate(shown, 1):
        marker = f"§2.1 item {row['marker']}" if row["marker"] else f"§{row['section']}"
        out.append(f"  {index}. [{row['stage']}] {_clip(row['title'], 84)}")
        out.append(f"     {marker}; studies: {', '.join(row['studies']) or '(none)'}")
        if row["read"]:
            out.append(f"     read: {_clip(row['read'], 96)}")
        out.append(f"     next: {_clip(row['next'], 150)}")
    if len(rows) > len(shown):
        out.append(f"  ... and {len(rows) - len(shown)} more (brief --json)")
    if work["waiting"]:
        out.append(f"  waiting on the owner: {len(work['waiting'])} "
                   f"(brief --json lists them; WORK.yaml says why)")

    #  The automatic part: a row named a study, and the study's manifest names
    #  what is already in the tree.  A session reading the line is told, before
    #  it starts, that documents and Lean for it may already exist.
    in_place = data.get("shelf") or []
    if in_place:
        out.append("")
        out.append("ALREADY IN PLACE  what the register's lines can read first "
                   "(manifest file refs)")
        for entry in in_place[:2]:
            out.append(f"  {entry['id']} [{entry['stage']}]: "
                       f"{_clip(entry['title'], 68)}")
            for study in entry["studies"][:3]:
                bits = ", ".join(f"{kind} {count}" for kind, count
                                 in sorted(study["files"].items()))
                out.append(f"    - {study['id']} [{study['status']}] "
                           f"{_clip(study['title'], 58)}")
                out.append(f"      marks {study['marks']}; "
                           f"files: {bits or 'none named'}")
                if study["lean_owed"]:
                    out.append(f"      Lean owed: "
                               f"{', '.join(study['lean_owed'][:_FILES_SHOWN])}")

    studies = data["studies"]
    out.append("")
    if studies.get("available"):
        statuses = ", ".join(f"{k} {v}" for k, v in
                             sorted(studies["statuses"].items()))
        out.append(f"THE MANIFESTS  studies/*.yaml  {studies['studies']} studies: "
                   f"{statuses}")
        out.append(f"  marks         {studies['marks_met']} met of "
                   f"{studies['marks_declared']} declared; "
                   f"{studies['with_missed_marks']} studies left a mark missed")
        if studies["lean_owed"]:
            named = sorted(studies["lean_files"])[:6]
            out.append(f"  Lean owed     {studies['lean_owed']} citations "
                       f"missing or held: {', '.join(named)}"
                       f"{' …' if len(studies['lean_files']) > 6 else ''}")
        for sid, marks in studies["missed"][: _SHOWN]:
            out.append(f"  missed        {sid}: {', '.join(marks)}")
    else:
        out.append(f"THE MANIFESTS  {studies.get('reason', 'not readable')}")

    intake = data["intake"]
    out.append("")
    if intake.get("available"):
        stages = ", ".join(f"{k} {v}" for k, v in sorted(intake["stages"].items()))
        out.append(f"THE INTAKE  source_material/INTAKE.yaml  "
                   f"{len(intake['todo'])} in ToDo: {stages or 'none'}")
        never = intake.get("never_run") or []
        out.append(f"  never run through the GLM  {len(never)} "
                   f"(pinned {C.INTAKE_NEVER_RUN}; an item is taken "
                   "for what the machine gains)"
                   + (f": {', '.join(never)} " if never else ""))
        for row in intake["todo"][: _SHOWN]:
            out.append(f"  - {row['id']} [{row['stage']}] "
                       f"{_clip(row['next'], 110)}")
        if len(intake["todo"]) > _SHOWN:
            out.append(f"  ... and {len(intake['todo']) - _SHOWN} more")
    else:
        out.append(f"THE INTAKE  {intake.get('reason', 'not read')}")

    out.append("")
    action = data["actions"][0] if data["actions"] else {}
    out.append(f"NEXT ACTION  {action.get('kind', 'none')}")
    if action.get("title"):
        out.append(f"  take: {action['title']}")
    if action.get("why"):
        out.append(f"  why: {_clip(action['why'], 200)}")
    if action.get("warn"):
        out.append(f"  care: {action['warn']}")
    for command in action.get("commands", [])[:4]:
        out.append(f"  $ {command}")
    for extra in data["actions"][1:]:
        if extra.get("kind") in ("limit", "debt"):
            out.append(f"  {extra['kind']}: {_clip(extra['why'], 150)}")

    if data["problems"]:
        out.append("")
        out.append(f"REGISTER VS STATUS  {len(data['problems'])} problem(s)")
        for problem in data["problems"][: _SHOWN]:
            out.append(f"  - {problem}")
        if len(data["problems"]) > _SHOWN:
            out.append(f"  ... and {len(data['problems']) - _SHOWN} more")
    out.append("")
    out.append("RULES  AGENTS.md is the standing instruction; ITERATE.md §0.6 is "
               "the loop; D13 declares before measuring. The standing checks "
               "are held (AGENTS.md §0) -- ask the owner before running one.")
    return "\n".join(out)


def _parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="python3 -m glm_universal.tools brief",
        description="The round's brief: the work register, the study manifests, "
                    "the stored gates and the next action, read from the "
                    "repository itself.",
        epilog=C.DIGEST_ORDER)
    parser.add_argument("--json", action="store_true",
                        help="emit the brief as JSON")
    parser.add_argument("--check", action="store_true",
                        help="fail if WORK.yaml, STATUS.md §2.1 and the "
                             "manifests are out of step")
    parser.add_argument("--no-intake", action="store_true",
                        help="do not read the intake ledger")
    parser.add_argument("--about", metavar="TEXT", default=None,
                        help="what the repository already holds on a subject: "
                             "the studies whose titles claim it and the files "
                             "they wrote, the document sections that share "
                             "its words, the Lean declarations already stated, "
                             "the intake items and the register rows that "
                             "cover it")
    return parser


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = _parser().parse_args(list(argv) if argv is not None else None)
    data = brief(intake=not args.no_intake, about=args.about)
    if args.check:
        if data["problems"]:
            print("the register does not hold:")
            for problem in data["problems"]:
                print(f"  - {problem}")
            return 1
        print(f"the register holds: {len(data['work']['rows'])} rows, "
              f"{len(data['work']['waiting'])} waiting on the owner, "
              f"{data['studies'].get('studies', 0)} study manifests")
        return 0
    if args.json:
        json.dump(data, sys.stdout, indent=2, sort_keys=True)
        sys.stdout.write("\n")
        return 0
    print(render(data))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
