"""``glm_universal.knowledge.wide_glossary`` -- widening the definition
glossary (Phase 609, ``WIDE_GLOSSARY_STUDY.md``).

The wider list has 37 entries: the 27 held-out entries of Appendix E
(``glossary.GLOSSARY``) followed by 10 supplied glossary entries:

* 5 thermomechanical friction terms from the declared block of
  ``source_material/done/GLM_19OCT26_1.md``;
* 5 dimension terms from the declared vocabulary block of
  ``source_material/ToDo/spatial_arithmetic_study/aristotle/05/DIMENSION_MAP.md``.

Every gloss of the wider list is held out of the corpus, ``define`` is asked
for every term under the context ranking, and each answer is graded by the
Phase 155 rule (2 shared content words).  The marks W1-W5 check the list,
answering beyond the 22 terms already answered, keeping the old 22, a clean
hold-out and complete rows.  Nothing is written and no held check or stored
retake runs.

Exact and float-free (D7).

*Created 2 January 2027 (Phase 609).*
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants
from . import glossary as gl
from . import model as mdl

__all__ = [
    "FRICTION_SOURCE", "DIMENSION_SOURCE", "FRICTION_HEADING", "DIMENSION_HEADING",
    "APPENDIX_COUNT", "ADDED_COUNT", "WIDER_COUNT", "OLD_ANSWERED",
    "parse_block", "added_glossary", "wider_glossary", "measure", "marks",
    "wide_glossary_report",
]

#: The two supplied glossary sources and their declared section headings.
FRICTION_SOURCE = constants.SOURCE_DONE_DIR / "GLM_19OCT26_1.md"
DIMENSION_SOURCE = (constants.SOURCE_TODO_DIR / "spatial_arithmetic_study"
                    / "aristotle" / "05" / "DIMENSION_MAP.md")
FRICTION_HEADING = "## Part I — Thermomechanical Friction extension"
DIMENSION_HEADING = "## Vocabulary"

APPENDIX_COUNT = 27
ADDED_COUNT = 10
WIDER_COUNT = APPENDIX_COUNT + ADDED_COUNT

#: The 22 terms answered under Phase 208 (the stored measurement's answered set).
OLD_ANSWERED: Tuple[str, ...] = (
    "Carrier", "MOG", "NRCI", "TAX", "TCT", "UBP", "GLM", "Delta-Sigma",
    "Golay code", "Leech lattice", "Griess algebra", "Wobble signature",
    "Escalation", "Refinement", "Deep hole", "Register", "Named refusal",
    "Faculty", "Tier 0", "Inline figure", "Sign-off ledger", "Sandbox",
)

_ENTRY = re.compile(r"^\s*-\s+\*\*(?P<term>[^*]+?):\*\*\s*(?P<gloss>.+?)\s*$")

_cache: Optional[Dict[str, Any]] = None


def parse_block(text: str, heading: str) -> Tuple[Tuple[str, str], ...]:
    """The first contiguous run of ``- **Term:** gloss`` bullets after
    ``heading`` in ``text``, with indented continuation lines joined to the
    gloss; empty when the heading or a bullet is absent."""
    lines = text.splitlines()
    start = None
    for i, line in enumerate(lines):
        if line.strip() == heading.strip():
            start = i + 1
            break
    if start is None:
        return ()
    out: List[Tuple[str, str]] = []
    been = False
    term: Optional[str] = None
    gloss = ""
    for line in lines[start:]:
        m = _ENTRY.match(line)
        if m:
            if term is not None:
                out.append((term, gloss))
            term = m.group("term").strip()
            gloss = m.group("gloss").strip()
            been = True
            continue
        if term is not None:
            if line[:1].isspace() and line.strip() and not line.lstrip().startswith("#"):
                gloss = gloss + " " + line.strip()
                continue
            out.append((term, gloss))
            term = None
            break
        if been or line.strip().startswith("#"):
            break
    if term is not None:
        out.append((term, gloss))
    return tuple(out)


def _read_block(path: Any, heading: str) -> Tuple[Tuple[str, str], ...]:
    try:
        return parse_block(path.read_text(encoding="utf-8"), heading)
    except OSError:
        return ()


def added_glossary() -> Tuple[Tuple[str, str], ...]:
    """The 10 supplied entries: five friction terms, then five dimension terms."""
    friction = _read_block(FRICTION_SOURCE, FRICTION_HEADING)
    dimension = _read_block(DIMENSION_SOURCE, DIMENSION_HEADING)
    return tuple(friction) + tuple(dimension)


def wider_glossary() -> Tuple[Tuple[str, str], ...]:
    """The 37 declared entries: Appendix E then the 10 supplied entries."""
    return tuple(gl.GLOSSARY) + added_glossary()


def _grouped(entries: Sequence[Tuple[str, str]]) -> Dict[str, str]:
    groups: Dict[str, str] = {}
    for i, (term, _) in enumerate(entries):
        if i < APPENDIX_COUNT:
            groups[term] = "appendix"
        elif i < APPENDIX_COUNT + 5:
            groups[term] = "friction"
        else:
            groups[term] = "dimension"
    return groups


def _group_summary(rows: Sequence[Dict[str, Any]], group: str) -> Dict[str, Any]:
    picked = [r for r in rows if r.get("group") == group]
    answered = [r for r in picked if r.get("answered")]
    agree = sum(1 for r in answered if r.get("agrees"))
    return {"terms": len(picked), "answered": len(answered), "agree": agree,
            "refused": [r["term"] for r in picked if not r.get("answered")]}


def _row_complete(row: Dict[str, Any]) -> bool:
    if not row.get("answered"):
        return (bool(row.get("refusal"))
                and isinstance(row.get("mentions"), int))
    quality = row.get("quality")
    return (bool(row.get("address"))
            and isinstance(row.get("grade"), int)
            and isinstance(row.get("agrees"), bool)
            and isinstance(quality, dict)
            and all(k in quality for k in ("strength", "source", "support")))


def _marks(report: Dict[str, Any]) -> Dict[str, bool]:
    rows = report.get("rows", [])
    answered_terms = {r["term"] for r in rows if r.get("answered")}
    counts = report.get("group_counts", {})
    return {
        "W1": (report.get("terms") == WIDER_COUNT
               and counts.get("appendix") == APPENDIX_COUNT
               and counts.get("friction") == 5
               and counts.get("dimension") == 5
               and not report.get("duplicates")),
        "W2": report.get("answered", 0) > len(OLD_ANSWERED),
        "W3": all(t in answered_terms for t in OLD_ANSWERED),
        "W4": (report.get("leaks") == 0
               and report.get("held_out", 0) > 0),
        "W5": (len(rows) == WIDER_COUNT
               and report.get("described") == report.get("answered")
               and all(_row_complete(r) for r in rows)),
    }


def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Ask ``define`` for every wider entry on the held-out corpus; no write."""
    knowledge = mdl.load() if knowledge is None else knowledge
    entries = wider_glossary()
    entries_present = [(t, g) for t, g in entries if t and g]
    groups = _grouped(entries_present)
    terms = [t for t, _ in entries_present]
    duplicates = sorted({t for t in terms if terms.count(t) > 1})
    removed = gl.held_out_ids(knowledge, entries_present)
    held = gl.hold_out(knowledge, entries_present)
    graded = gl.grade_definitions(held, "context", entries=entries_present)
    rows: List[Dict[str, Any]] = []
    described = 0
    for row in graded["rows"]:
        item = dict(row)
        item["group"] = groups.get(item["term"], "")
        if item.get("answered") and isinstance(item.get("quality"), dict):
            described += 1
        rows.append(item)
    report: Dict[str, Any] = {
        "available": True,
        "fresh": True,
        "terms": len(entries_present),
        "appendix": APPENDIX_COUNT if len(entries_present) >= APPENDIX_COUNT else 0,
        "added": max(0, len(entries_present) - APPENDIX_COUNT),
        "entries": [{"term": t, "gloss": g, "group": groups[t]}
                    for t, g in entries_present],
        "duplicates": duplicates,
        "group_counts": {
            "appendix": sum(1 for g in groups.values() if g == "appendix"),
            "friction": sum(1 for g in groups.values() if g == "friction"),
            "dimension": sum(1 for g in groups.values() if g == "dimension"),
        },
        "answered": graded["answered"],
        "described": described,
        "agree": graded["agree"],
        "agree_top": graded["agree_top"],
        "total_grade": graded["total_grade"],
        "control_total": graded["control_total"],
        "mismatched_total": graded["mismatched_total"],
        "wins": graded["wins"],
        "losses": graded["losses"],
        "control_agree": graded["control_agree"],
        "refused": [r["term"] for r in rows if not r.get("answered")],
        "held_out": len(removed),
        "leaks": graded["leaks"],
        "corpus": {"documents": len(knowledge.documents),
                   "sentences": len(knowledge.sentences),
                   "held_sentences": len(held.sentences),
                   "digest": knowledge.digest},
        "rows": rows,
    }
    report["groups"] = {
        name: _group_summary(rows, name)
        for name in ("appendix", "friction", "dimension")}
    report["marks"] = _marks(report)
    report["met"] = sum(1 for v in report["marks"].values() if v)
    report["taken"] = len(report["marks"])
    return report


def marks(report: Dict[str, Any]) -> Dict[str, bool]:
    return dict(report.get("marks", {}))


def wide_glossary_report(refresh: bool = False) -> Dict[str, Any]:
    """The live wider-glossary report, cached until ``refresh`` is true."""
    global _cache
    if _cache is None or refresh:
        _cache = measure()
    return dict(_cache)
