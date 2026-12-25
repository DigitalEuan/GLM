"""``glm_universal.reasoning.prose_shapes`` -- definitions read from
markdown definition tables and plain-term colon bullets.

*Created 16 December 2026 (Phase 305; pre-registered in
``reasoning/prose_shape_tasks.py`` and ``studies/PROSE_SHAPES_STUDY.md``
before this module).*

*Last altered 17 December 2026 (Phase 319: the YAML tags census module and its
declared tasks join the digest sources; the stored measurement is re-taken
with this round's study manifest).*

*Last altered 17 December 2026 (Phase 316: the module digest also covers the
YAML anchors-and-aliases reader and its declared tasks; the stored measurement
is re-taken with the new slice records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 308: the module digest also covers the
general YAML reader and its declared tasks; the stored measurement is
re-taken with the new scalar-path records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 307: the module digest also covers the
later-paragraph reader and its declared tasks; the stored measurement is
re-taken with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 306: the module digest also covers the
code-block reader and its declared tasks, the total check accepts the later
Phase 306 records while keeping the 1,498 baseline intact, and the Phase 303
prose count is scoped to that extractor's own sources).*

This module adds three declared prose sources beyond the labelled
definitions and bold-term bullets already harvested:

* a markdown table whose header names the term, its definition and a third
  column (``object | definition | why it matters``);
* a second markdown table with a different header vocabulary
  (``Term | Meaning | Example``), whose first cell may carry a symbol after
  the bold term;
* a plain-term colon bullet list inside one declared section
  (``- term: gloss``), with wrapped continuation lines joined.

Nothing is written to a source file.  Every record carries a gloss, an
address, a pattern, a source and a live extraction from disk; exact and
float-free (D7).
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "prose_shapes")

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .. import constants, integrity
from ..knowledge import answer as kanswer
from . import prose_shape_tasks as T
from .language_sources import _group, _structured_counts

__all__ = [
    "TABLE_ROW_SEPARATOR", "PLAIN_BULLET_PATTERN", "DATA_PATH",
    "source_digest", "source_digests", "extract_table_records",
    "extract_bullet_records", "extract_records", "prose_shape_report",
    "measure", "write_measurements", "measurements", "state", "current",
    "module_digest",
]

#: A markdown table separator line.
TABLE_ROW_SEPARATOR = re.compile(r"^\s*\|[\s:|-]+\|\s*$")

#: A plain-term colon bullet, with no bold and no leading star in the term.
PLAIN_BULLET_PATTERN = re.compile(
    r"^\s*[-*]\s+(?P<term>[A-Za-z0-9][^*:]{0,80}?):\s+(?P<body>.*)$")

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "prose_shapes_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/prose_shapes.py",
    "reasoning/prose_shape_tasks.py",
    "reasoning/prose_codeblocks.py",
    "reasoning/prose_code_tasks.py",
    "reasoning/prose_paragraphs.py",
    "reasoning/prose_paragraph_tasks.py",
    "reasoning/yaml_grammar.py",
    "reasoning/yaml_grammar_tasks.py",
    "reasoning/yaml_aliases.py",
    "reasoning/yaml_alias_tasks.py",
    "reasoning/yaml_tags.py",
    "reasoning/yaml_tag_tasks.py",
    "reasoning/yaml_nodes.py",
    "reasoning/yaml_node_tasks.py",
    "reasoning/definition_harvest.py",
    "reasoning/language_sources.py",
    "reasoning/language_tasks.py",
    "reasoning/prose_definitions.py",
    "reasoning/prose_definition_tasks.py",
    "reasoning/nl_composition.py",
    "reasoning/nl_composition_tasks.py",
    "knowledge/answer.py",
    "knowledge/reader.py",
    "runtime/router.py",
)


def _normalise(term: str) -> str:
    from .definition_harvest import normalise_term
    return normalise_term(term)


def _one_line(text: str) -> str:
    return kanswer.one_line(str(text))


def _root() -> Path:
    return Path(constants.REPOSITORY_ROOT)


def _path(relative: str) -> Path:
    return _root() / relative


def source_digest(relative: str) -> str:
    """The SHA-256 of one declared source file, or ``""`` when absent."""
    path = _path(relative)
    if not path.is_file():
        return ""
    return integrity.sha256_hex(path.read_bytes())


def source_digests() -> Dict[str, str]:
    """The SHA-256 of each declared prose-shape source."""
    return {
        "object_table": source_digest(T.OBJECT_TABLE_SOURCE),
        "term_table": source_digest(T.TERM_TABLE_SOURCE),
        "plain_bullets": source_digest(T.BULLET_SOURCE),
    }


def _cells(line: str) -> List[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def _table_records(relative: str, header: Tuple[str, ...], pattern: str,
                   extra_fields: Tuple[str, ...]
                   ) -> List[Dict[str, Any]]:
    path = _path(relative)
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    wanted = [cell.lower() for cell in header]
    rows: List[Dict[str, Any]] = []
    i = 0
    while i < len(lines):
        if [cell.lower() for cell in _cells(lines[i])] != wanted:
            i += 1
            continue
        j = i + 1
        if j >= len(lines) or not TABLE_ROW_SEPARATOR.match(lines[j]):
            i += 1
            continue
        j += 1
        while j < len(lines) and lines[j].strip().startswith("|"):
            cells = _cells(lines[j])
            if len(cells) >= len(header):
                first = cells[0]
                bold = re.search(r"\*\*(?P<term>[^*]+)\*\*", first)
                if bold is not None:
                    term_text = bold.group("term").strip()
                    rest = (first[:bold.start()] + first[bold.end():]).strip()
                else:
                    term_text = first.strip("` ").strip()
                    rest = ""
                symbol = rest.strip("` ").strip()
                term = _normalise(term_text)
                gloss = _one_line(cells[1])
                extras: List[Tuple[str, str]] = []
                if symbol:
                    extras.append(("symbol", symbol))
                for offset, name in enumerate(extra_fields, start=2):
                    value = _one_line(cells[offset]) if offset < len(cells) else ""
                    if value:
                        extras.append((name, value))
                address = f"{relative}#l{j + 1}"
                if term and gloss:
                    rows.append({
                        "kind": "prose", "term": term, "gloss": gloss,
                        "says": f"{term}: {gloss}", "address": address,
                        "pattern": pattern, "source": f"prose:{address}",
                        "facets": tuple(extras), "complete": True,
                    })
            j += 1
        i = j
    return rows


def _bullet_records(relative: str, section: str, pattern: str
                    ) -> List[Dict[str, Any]]:
    path = _path(relative)
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: List[Dict[str, Any]] = []
    inside = False
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.strip() == section:
            inside = True
            i += 1
            continue
        if inside and line.startswith("#"):
            break
        if not inside:
            i += 1
            continue
        match = PLAIN_BULLET_PATTERN.match(line)
        if match is None:
            i += 1
            continue
        parts = [match.group("body").strip()]
        j = i + 1
        while j < len(lines):
            nxt = lines[j]
            if (not nxt.strip() or nxt.startswith("#")
                    or PLAIN_BULLET_PATTERN.match(nxt) is not None
                    or not (nxt.startswith("  ") or nxt.startswith("\t"))):
                break
            parts.append(nxt.strip())
            j += 1
        gloss = _one_line(" ".join(parts))
        term = _normalise(match.group("term"))
        address = f"{relative}#l{i + 1}"
        if term and gloss:
            rows.append({
                "kind": "prose", "term": term, "gloss": gloss,
                "says": f"{term}: {gloss}", "address": address,
                "pattern": pattern, "source": f"prose:{address}",
                "facets": (), "complete": True,
            })
        i = j
    return rows


def extract_table_records() -> Tuple[Dict[str, Any], ...]:
    """Every declared markdown definition-table row, live from disk."""
    rows: List[Dict[str, Any]] = []
    for relative, header, pattern, extra_fields in T.TABLE_SPECS:
        rows.extend(_table_records(relative, header, pattern, extra_fields))
    return tuple(rows)


def extract_bullet_records() -> Tuple[Dict[str, Any], ...]:
    """The declared plain-term colon bullets, live from disk."""
    return tuple(_bullet_records(T.BULLET_SOURCE, T.BULLET_SECTION,
                                 T.BULLET_PATTERN))


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """Every Phase 305 prose shape record, live from disk."""
    return extract_table_records() + extract_bullet_records()


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _expected_terms() -> Dict[str, Tuple[str, ...]]:
    return {
        T.OBJECT_TABLE_PATTERN: T.OBJECT_TABLE_TERMS,
        T.TERM_TABLE_PATTERN: T.TERM_TABLE_TERMS,
        T.BULLET_PATTERN: T.BULLET_TERMS,
    }


def prose_shape_report(session=None) -> Dict[str, object]:
    """The declared prose shapes, their checks and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
    from . import language_sources as ls
    from . import language_tasks as l304
    from . import nl_composition as nc
    from . import nl_composition_tasks as nt
    from . import prose_definition_tasks as p303
    from . import prose_definitions as pd
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()
    h = dh.harvest()
    verification = dh.verify_harvest(h)
    all_records = h.all_records()
    prose = [r for r in all_records if r.kind == "prose"]
    yaml_records = [r for r in all_records if r.kind == "yaml"]
    studies = [r for r in yaml_records
               if r.facet("pattern") == ls.STUDY_PATTERN]
    witness = [r for r in yaml_records
               if r.facet("pattern") == ls.WITNESS_PATTERN]
    expected = _expected_terms()
    new_records = [r for r in prose if r.facet("pattern") in expected]

    by_pattern: Dict[str, List[Any]] = {name: [] for name in expected}
    for record in new_records:
        by_pattern[record.facet("pattern")].append(record)
    shapes_ok = True
    for pattern, terms in expected.items():
        rows = by_pattern[pattern]
        if {r.term for r in rows} != {_normalise(t) for t in terms}:
            shapes_ok = False
        if len(rows) != len(terms):
            shapes_ok = False
        for record in rows:
            if not (record.complete and record.facet("gloss")
                    and record.facet("address") and record.facet("pattern")
                    and record.source == f"prose:{record.facet('address')}"
                    and record.ref == record.facet("address")):
                shapes_ok = False

    fresh = extract_records()
    fresh_by_source = {r["source"]: r for r in fresh}
    live_ok = bool(verification["ok"]) and (
        verification["checked"] == verification["records_total"]
        == verification["fresh_total"])
    for record in new_records:
        got = fresh_by_source.get(record.source)
        if got is None:
            live_ok = False
            break
        got_facets = (("gloss", got["gloss"]),
                      ("address", got["address"]),
                      ("pattern", got["pattern"])) + tuple(
                          got.get("facets", ()))
        if (got["term"] != record.term or got["gloss"] != record.facet("gloss")
                or got["says"] != record.says
                or got["pattern"] != record.facet("pattern")
                or got_facets != record.facets):
            live_ok = False
            break
    s2 = (live_ok and len(fresh) == len(new_records)
          and len(fresh) == T.MINIMUM_NEW_RECORDS)

    structured = [r for r in all_records
                  if r.kind not in ("prose", "yaml")]
    structured_counts = _structured_counts(structured)
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)
    p303_sources = {r["source"] for r in pd.extract_records()}
    old_prose_ok = (
        sum(1 for r in prose if r.source in p303_sources) == 6
        and sum(1 for r in prose
                if r.source.startswith("prose:" + l304.BULLET_SOURCE)) == 6)
    old_yaml_ok = (
        len(yaml_records) >= l304.LANGUAGE_MINIMUMS["yaml"]
        and len(studies) >= l304.STUDY_MINIMUM
        and len(witness) == 1
        and any(r.source == "yaml:studies/SQUARE_TABLE_STUDY.yaml#verdict"
                for r in studies))
    s1 = (
        shapes_ok and len(new_records) >= T.MINIMUM_NEW_RECORDS
        and len(prose) >= T.PROSE_MINIMUM
        and len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and structured_ok
        and len(all_records) >= T.TOTAL_RECORDS)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    s3 = all(row["passed"] for row in dialogue_rows)
    s4 = (
        structured_ok and old_prose_ok and old_yaml_ok
        and all(row["passed"] for row in refusal_rows)
        and all(row["passed"] for row in old_rows)
    )

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    s5 = float_sites == {}

    nc_report = nc.nl_composition_report(session)
    nc_stored = nc.current()
    pd_report = pd.prose_definition_report(session)
    pd_stored = pd.current()
    ls_report = ls.language_report(session)
    ls_stored = ls.current()
    prior = {
        "phase_302": {
            "held": nc_report.get("held"), "of": nc_report.get("of"),
            "marks_missed": nc_report.get("marks_missed"),
            "stored_current": nc_stored is not None,
        },
        "phase_303": {
            "held": pd_report.get("held"), "of": pd_report.get("of"),
            "marks_missed": pd_report.get("marks_missed"),
            "stored_current": pd_stored is not None,
        },
        "phase_304": {
            "held": ls_report.get("held"), "of": ls_report.get("of"),
            "marks_missed": ls_report.get("marks_missed"),
            "stored_current": ls_stored is not None,
        },
    }
    s6 = all(
        row["held"] == row["of"] and row["marks_missed"] == []
        and row["stored_current"] is True
        for row in prior.values())

    marks = {"S1": s1, "S2": s2, "S3": s3, "S4": s4, "S5": s5, "S6": s6}
    met = [mark for mark in T.MARKS if marks[mark]]
    missed = [mark for mark in T.MARKS if not marks[mark]]
    return {
        "phase": T.PHASE,
        "marks_declared": list(T.MARKS),
        "marks": marks,
        "marks_met": met,
        "marks_missed": missed,
        "held": len(met),
        "of": len(T.MARKS),
        "shapes": {
            "records": len(new_records),
            "by_pattern": {pattern: len(rows)
                           for pattern, rows in by_pattern.items()},
            "terms": sorted(r.term for r in new_records),
            "sources": source_digests(),
        },
        "language": {
            "counts": {"prose": len(prose), "yaml": len(yaml_records)},
            "minima": {"prose": T.PROSE_MINIMUM, "yaml": T.YAML_MINIMUM},
            "study_minimum": T.STUDY_MINIMUM,
            "yaml": {
                "studies": len(studies),
                "witness": len(witness),
                "yaml": len(yaml_records),
            },
            "fresh_records": len(fresh),
            "verification": verification,
        },
        "structured": {
            "records_total": len(structured),
            "counts": structured_counts,
            "expected": expected_counts,
            "intact": structured_ok,
        },
        "groups": {
            "dialogue": dialogue_rows,
            "refusal": refusal_rows,
            "old": old_rows,
        },
        "prior_studies": prior,
        "float_sites": dict(float_sites),
        "module_digest": module_digest(),
    }


def measure() -> Dict[str, object]:
    return prose_shape_report()


def write_measurements(path: Optional[Path] = None) -> Path:
    target = Path(path) if path is not None else DATA_PATH
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(json.dumps(measure(), indent=1, sort_keys=True,
                                 ensure_ascii=False) + "\n",
                      encoding="utf-8")
    global _cache
    _cache = None
    return target


_cache: Optional[Dict[str, object]] = None


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    loaded = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    _cache = loaded if isinstance(loaded, dict) else None
    return _cache


def state() -> Dict[str, object]:
    from . import language_sources as ls
    from . import nl_composition as nc
    from . import prose_definitions as pd
    stored = measurements()
    live_module = module_digest()
    live_sources = source_digests()
    prior_fresh = {
        "phase_302": bool(nc.state()["fresh"]),
        "phase_303": bool(pd.state()["fresh"]),
        "phase_304": bool(ls.state()["fresh"]),
    }
    if stored is None:
        return {"present": False, "fresh": False,
                "live_module_digest": live_module,
                "stored_module_digest": None,
                "live_sources": live_sources, "stored_sources": None,
                "prior_studies_fresh": prior_fresh,
                "verdict": "absent"}
    same_module = stored.get("module_digest") == live_module
    same_sources = ((stored.get("shapes") or {}).get("sources")
                    == live_sources)
    is_fresh = bool(same_module and same_sources
                    and all(prior_fresh.values()))
    return {
        "present": True, "fresh": is_fresh,
        "live_module_digest": live_module,
        "stored_module_digest": stored.get("module_digest"),
        "live_sources": live_sources,
        "stored_sources": (stored.get("shapes") or {}).get("sources"),
        "prior_studies_fresh": prior_fresh,
        "verdict": "fresh" if is_fresh else "stale",
    }


def current() -> Optional[Dict[str, object]]:
    stored = measurements()
    if stored is None or not state()["fresh"]:
        return None
    return stored


if __name__ == "__main__":          # pragma: no cover
    print(f"wrote {write_measurements()}")
