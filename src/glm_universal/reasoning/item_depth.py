"""D23's census: every folder of a supplied item, and the verdict on it.

A supplied item is read folder by folder (D23).  The item's study carries a
register -- a table in a section headed *The folders, one at a time* -- with one
row per folder: what it holds and a verdict.  This module reads that register
for every intake record whose item has folders, and holds the gate:

* an item at ``measured`` or later may not carry an ``unread`` folder, and may
  not carry a folder that has no row at all;
* an item before that stage may, and the count is reported as open work.

The verdicts are a closed set (:data:`VERDICTS`).  ``unread`` is the honest one
for a folder the study never names; ``named`` is the next one up, for a folder
the study mentions but does not read.  The difference is what the census
counts, so "it was mentioned" cannot pass for "it was read".

Created 13 December 2026 (Phase 257, the owner's instruction).
"""

import re
from pathlib import Path
from typing import Dict, List, Optional, Tuple

import yaml

from ..constants import SOURCE_MATERIAL_DIR, STUDIES_DIR

__all__ = [
    "LEDGER", "VERDICTS", "GATE_STAGES", "HEADING", "register", "verdict_of",
    "records", "report", "marks_report",
]

LEDGER = SOURCE_MATERIAL_DIR / "INTAKE.yaml"

#: The owner's cut-off, 10 December 2026: the register is held for every item
#: taken on or after this day.  An older item with folders and no register is
#: counted as the earlier backlog, not failed -- it predates the rule.
CUTOFF = (2026, 12, 10)

#: The verdict words a register row may carry, in the order of a reading.
VERDICTS: Tuple[str, ...] = (
    "taken", "named", "no code", "unread", "not taken yet", "moved out",
)

#: A record at one of these stages is finished enough that no folder may be
#: unread.  This is the gate the owner's instruction asks for.
GATE_STAGES: Tuple[str, ...] = ("measured", "absorbed", "closed", "done")

#: The register's heading, as every study now writes it.
HEADING = "The folders, one at a time"

#: Names on disk that are not folders of the item: they are made by running
#: the item's code here, and a register cannot name what was not supplied.
NOT_FOLDERS = ("__pycache__", ".git")


def verdict_of(cell: str) -> Optional[str]:
    """The verdict a last cell carries, or ``None`` when it carries none.

    The cell is read for the longest verdict phrase it starts with, so
    "**taken in §15**" reads as ``taken`` and "named in §4, not read" as
    ``named``; emphasis and backquotes are not part of the verdict.
    """
    text = cell.strip().strip("`*_ ").lower()
    for word in sorted(VERDICTS, key=len, reverse=True):
        if text.startswith(word):
            return word
    return None


def register(text: str) -> Dict[str, str]:
    """The register: folder name -> verdict word, from the study's own table."""
    out: Dict[str, str] = {}
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.startswith("## ") and HEADING.lower() in line.lower():
            start = i + 1
            break
    if start is None:
        return out
    for line in lines[start:]:
        if line.startswith("## "):
            break
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) < 3:
            continue
        name = cells[0].strip("`").rstrip("/")
        if name.lower() == "folder" or set(name) <= {"-", ":"}:
            continue
        verdict = verdict_of(cells[-1])
        if name and verdict is not None:
            out[name] = verdict
    return out


_MONTHS = {name: i for i, name in enumerate(
    ("January", "February", "March", "April", "May", "June", "July",
     "August", "September", "October", "November", "December"), 1)}
_DATE = re.compile(r"(\d{1,2})\s+(" + "|".join(_MONTHS) + r")\s+(\d{4})")


def _last_date(text: str) -> Optional[Tuple[int, int, int]]:
    """The latest ``D Month YYYY`` in a ledger field, as a comparable tuple."""
    found = [(int(year), _MONTHS[month], int(day))
             for day, month, year in _DATE.findall(str(text))]
    return max(found) if found else None


def date_of(record: Dict[str, object]) -> Optional[Tuple[int, int, int]]:
    """The record's own date: its last action, else its disposition's."""
    disposition = record.get("disposition") or {}
    for field in (record.get("last_action"),
                  disposition.get("date") if isinstance(disposition, dict) else None,
                  record.get("received")):
        found = _last_date(str(field)) if field else None
        if found:
            return found
    return None


def records() -> List[Dict[str, object]]:
    """The intake ledger's records, each with the folders its item holds."""
    data = yaml.safe_load(LEDGER.read_text(encoding="utf-8"))
    out: List[Dict[str, object]] = []
    for record in data["items"]:
        base = SOURCE_MATERIAL_DIR / str(record.get("path", ""))
        folders = sorted(p.name for p in base.iterdir()
                         if p.is_dir() and p.name not in NOT_FOLDERS) \
            if base.is_dir() else []
        ids = record.get("studies") or []
        study = STUDIES_DIR / (str(ids[0]) + ".md") if ids else None
        names = register(study.read_text(encoding="utf-8")) \
            if study is not None and study.exists() else {}
        taken = date_of(record)
        out.append({
            "id": record["id"],
            "stage": record.get("stage", ""),
            "study": study.name if study is not None and study.exists() else None,
            "folders": folders,
            "register": names,
            "in_scope": taken is not None and taken >= CUTOFF,
        })
    return out


def item_report(record: Dict[str, object]) -> Dict[str, object]:
    """One item's folders with the verdict each carries, or ``None`` for no row."""
    folders = list(record["folders"])  # type: ignore[arg-type]
    names = dict(record["register"])  # type: ignore[arg-type]
    rows = [{"folder": name, "verdict": names.get(name)} for name in folders]
    unread = [row["folder"] for row in rows if row["verdict"] == "unread"]
    named = [row["folder"] for row in rows if row["verdict"] == "named"]
    missing = [row["folder"] for row in rows if row["verdict"] is None]
    taken = [row["folder"] for row in rows if row["verdict"] == "taken"]
    quiet = [row["folder"] for row in rows if row["verdict"] == "no code"]
    moved = [row["folder"] for row in rows if row["verdict"] == "moved out"]
    gated = str(record["stage"]) in GATE_STAGES
    return {
        "id": record["id"],
        "stage": record["stage"],
        "study": record["study"],
        "folders": len(folders),
        "register": len(names),
        "rows": rows,
        "taken": taken, "named": named, "no_code": quiet,
        "unread": unread, "missing": missing, "moved_out": moved,
        "gated": gated,
        "in_scope": bool(record.get("in_scope")),
        "holds": (not (unread or missing)
                  if gated and record.get("in_scope") else True),
    }


def report() -> Dict[str, object]:
    """Every item with folders, and the totals the census is read for."""
    items = [item_report(r) for r in records() if r["folders"]]
    recent = [i for i in items if i["in_scope"]]
    old = [i for i in items if not i["in_scope"]]
    return {
        "items": items,
        "recent": recent,
        "old": old,
        "with_folders": len(items),
        "recent_with_folders": len(recent),
        "recent_folders": sum(int(i["folders"]) for i in recent),
        "old_items": len(old),
        "old_without_register": sorted(
            i["id"] for i in items
            if not i["in_scope"] and (i["missing"] or i["study"] is None)),
        "recent_without_register": sorted(i["id"] for i in recent
                                          if i["missing"] or i["study"] is None),
        "folders": sum(int(i["folders"]) for i in items),
        "unread": sum(len(i["unread"]) for i in recent),  # type: ignore[arg-type]
        "named_not_read": sum(len(i["named"]) for i in recent),  # type: ignore[arg-type]
        "no_row": sum(len(i["missing"]) for i in recent  # type: ignore[arg-type]
                      if i["study"] is not None),
        "unregistered_folders": sum(len(i["missing"]) for i in recent
                                     if i["study"] is None),
        #: Both scopes, plainly: a row count and the part of it that no study
        #: could ever hold.  The scoped line and the scoped list come from the
        #: same records, so a headline cannot sit above a list that contradicts
        #: it.
        "old_no_row": sum(len(i["missing"]) for i in old
                          if i["study"] is not None),
        "old_unregistered": sum(len(i["missing"]) for i in old
                                if i["study"] is None),
        "taken": sum(len(i["taken"]) for i in recent),  # type: ignore[arg-type]
        "no_code": sum(len(i["no_code"]) for i in recent),  # type: ignore[arg-type]
        "no_study": sorted(i["id"] for i in recent if i["study"] is None),
        "gate_failures": sorted(i["id"] for i in recent if not i["holds"]),
    }

def _total_no_row(data: Dict[str, object]) -> int:
    """Every folder on disk with no row, counted once, in the four kinds."""
    return (int(data["no_row"]) + int(data["unregistered_folders"])
            + int(data["old_no_row"]) + int(data["old_unregistered"]))


def marks_report(data: Dict[str, object]) -> Dict[str, object]:
    """The two marks and the control, read from the census."""
    marks = {
        "I1": int(data["no_row"]) == 0
              and _total_no_row(data) == sum(len(i["missing"])  # type: ignore[arg-type]
                                             for i in data["items"]),  # type: ignore[union-attr]
        "I2": not data["gate_failures"],
        "I3": verdict_of("taken in §15") == "taken"
              and verdict_of("nothing said") is None,
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "missed": [name for name, ok in marks.items() if not ok],
    }
