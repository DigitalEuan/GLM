"""``glm_universal.reasoning.prose_codeblocks`` -- definitions read from
fenced code blocks: a notation block and labelled equation blocks.

*Created 16 December 2026 (Phase 306; pre-registered in
``reasoning/prose_code_tasks.py`` and ``studies/PROSE_CODEBLOCKS_STUDY.md``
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
later-paragraph reader and its declared tasks, and the total check accepts the
later records while keeping the 1,510 baseline intact).*

This module adds two declared code-block prose shapes beyond the tables,
plain-term bullets and labelled sentences already harvested:

* a notation block inside a declared section, where each non-single-letter
  line gives a symbol and its gloss, separated by two or more spaces;
* a fenced ``text`` equation block inside a declared ``## Definition``
  section, introduced by a statement that names the term.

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
          "prose_codeblocks")

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from .. import constants, integrity
from ..knowledge import answer as kanswer
from . import prose_code_tasks as T
from .language_sources import _group, _structured_counts

__all__ = [
    "NOTATION_LINE_PATTERN", "DATA_PATH", "source_digest", "source_digests",
    "extract_notation_records", "extract_equation_records", "extract_records",
    "prose_code_report", "measure", "write_measurements", "measurements",
    "state", "current", "module_digest",
]

#: A notation-block line: symbol, two or more spaces, gloss.
NOTATION_LINE_PATTERN = re.compile(
    r"^(?P<term>\S.*?)\s{2,}(?P<body>.+)$")

#: A lead-in statement that names the term before a fenced block.
IS_TERM_PATTERN = re.compile(
    r"(?:^|\.\s+)(?:The|A|An)\s+(?:declared\s+)?(?P<term>.+?)\s+is\s*$",
    re.S)
USE_TERM_PATTERN = re.compile(
    r"\buse\s+the\s+(?P<term>.+?)\s*$", re.S)

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "prose_codeblocks_study.json")

_SOURCES: Tuple[str, ...] = (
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
    "reasoning/prose_shapes.py",
    "reasoning/prose_shape_tasks.py",
    "reasoning/language_sources.py",
    "reasoning/language_tasks.py",
    "reasoning/prose_definitions.py",
    "reasoning/prose_definition_tasks.py",
    "reasoning/nl_composition.py",
    "reasoning/nl_composition_tasks.py",
    "reasoning/definition_harvest.py",
    "knowledge/answer.py",
    "knowledge/reader.py",
    "runtime/router.py",
)


def _normalise(term: str) -> str:
    from .definition_harvest import normalise_term
    return normalise_term(term)


def _one_line(text: str) -> str:
    return kanswer.one_line(str(text))


def _fence_language(line: str) -> str:
    """The first info token of a fenced-block opening line, lower-cased."""
    stripped = line.strip()
    if not stripped.startswith("```"):
        return ""
    info = stripped[3:].strip()
    return info.split()[0].lower() if info else ""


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
    """The SHA-256 of each declared code-block source."""
    bresenham, nematic = T.EQUATION_SOURCES
    return {
        "notation": source_digest(T.NOTATION_SOURCE),
        "bresenham": source_digest(bresenham),
        "nematic": source_digest(nematic),
    }


def _notation_records() -> List[Dict[str, Any]]:
    path = _path(T.NOTATION_SOURCE)
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next((i for i, line in enumerate(lines)
                  if line.strip() == T.NOTATION_SECTION), None)
    if start is None:
        return []
    i = start + 1
    while i < len(lines) and not lines[i].strip().startswith("```"):
        if lines[i].startswith("#"):
            return []
        i += 1
    if i >= len(lines):
        return []
    i += 1
    rows: List[Dict[str, Any]] = []
    while i < len(lines) and not lines[i].strip().startswith("```"):
        match = NOTATION_LINE_PATTERN.match(lines[i].strip())
        if match is not None:
            raw_term = match.group("term").strip("` ")
            # A one-character notation symbol would shadow an element alias
            # (n is nitrogen, c is carbon); the declared terms are longer.
            if len(raw_term) > 1:
                term = _normalise(raw_term)
                gloss = _one_line(match.group("body"))
                address = f"{T.NOTATION_SOURCE}#l{i + 1}"
                if term and gloss:
                    rows.append({
                        "kind": "prose", "term": term, "gloss": gloss,
                        "says": f"{term}: {gloss}", "address": address,
                        "pattern": T.NOTATION_PATTERN,
                        "source": f"prose:{address}", "facets": (),
                        "complete": True,
                    })
        i += 1
    return rows


def _term_from_lead(lead: str) -> str:
    for pattern in (IS_TERM_PATTERN, USE_TERM_PATTERN):
        match = pattern.search(lead)
        if match is not None:
            return _normalise(match.group("term"))
    return ""


def _equation_records(relative: str) -> List[Dict[str, Any]]:
    path = _path(relative)
    if not path.is_file():
        return []
    lines = path.read_text(encoding="utf-8").splitlines()
    start = next((i for i, line in enumerate(lines)
                  if line.strip() == T.EQUATION_SECTION), None)
    if start is None:
        return []
    rows: List[Dict[str, Any]] = []
    current: List[str] = []
    previous: List[str] = []
    i = start + 1
    while i < len(lines):
        line = lines[i]
        if line.startswith("#"):
            break
        if line.strip().startswith("```"):
            language = _fence_language(line)
            source_lines = current if current else previous
            lead = " ".join(part.strip() for part in source_lines
                            if part.strip())
            term = _term_from_lead(lead)
            j = i + 1
            body: List[str] = []
            while j < len(lines) and not lines[j].strip().startswith("```"):
                if lines[j].strip():
                    body.append(lines[j].strip())
                j += 1
            if j >= len(lines):
                break
            gloss = _one_line(" ".join(body))
            address = f"{relative}#l{i + 1}"
            if language == T.EQUATION_FENCE and term and gloss:
                rows.append({
                    "kind": "prose", "term": term, "gloss": gloss,
                    "says": f"{term}: {gloss}", "address": address,
                    "pattern": T.EQUATION_PATTERN,
                    "source": f"prose:{address}", "facets": (),
                    "complete": True,
                })
            i = j + 1
            current = []
            previous = []
            continue
        if not line.strip():
            if current:
                previous = current
                current = []
        else:
            current.append(line)
        i += 1
    return rows


def extract_notation_records() -> Tuple[Dict[str, Any], ...]:
    """The declared notation-block lines, live from disk."""
    return tuple(_notation_records())


def extract_equation_records() -> Tuple[Dict[str, Any], ...]:
    """Every declared fenced equation-block definition, live from disk."""
    rows: List[Dict[str, Any]] = []
    for relative in T.EQUATION_SOURCES:
        rows.extend(_equation_records(relative))
    return tuple(rows)


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """Every Phase 306 code-block record, live from disk."""
    return extract_notation_records() + extract_equation_records()


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _expected_terms() -> Dict[str, Tuple[str, ...]]:
    return {
        T.NOTATION_PATTERN: T.NOTATION_TERMS,
        T.EQUATION_PATTERN: T.EQUATION_TERMS,
    }


def prose_code_report(session=None) -> Dict[str, object]:
    """The declared code-block shapes, their checks and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
    from . import language_sources as ls
    from . import language_tasks as l304
    from . import nl_composition as nc
    from . import nl_composition_tasks as nt
    from . import prose_definition_tasks as p303
    from . import prose_definitions as pd
    from . import prose_shape_tasks as p305
    from . import prose_shapes as ps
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
    c2 = (live_ok and len(fresh) == len(new_records)
          and len(fresh) == T.MINIMUM_NEW_RECORDS)

    structured = [r for r in all_records
                  if r.kind not in ("prose", "yaml")]
    structured_counts = _structured_counts(structured)
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)
    p305_patterns = (p305.OBJECT_TABLE_PATTERN, p305.TERM_TABLE_PATTERN,
                     p305.BULLET_PATTERN)
    codeblock_patterns = (T.NOTATION_PATTERN, T.EQUATION_PATTERN)
    old_prose_ok = (
        sum(1 for r in prose
            if r.source.startswith("prose:" + p303.SOURCE)
            and r.facet("pattern") not in codeblock_patterns) == 6
        and sum(1 for r in prose
                if r.source.startswith("prose:" + l304.BULLET_SOURCE)) == 6
        and sum(1 for r in prose
                if r.facet("pattern") in p305_patterns) == 15)
    old_yaml_ok = (
        len(yaml_records) >= p305.YAML_MINIMUM
        and len(studies) >= p305.STUDY_MINIMUM
        and len(witness) == 1
        and any(r.source == "yaml:studies/SQUARE_TABLE_STUDY.yaml#verdict"
                for r in studies))
    c1 = (
        shapes_ok and len(new_records) >= T.MINIMUM_NEW_RECORDS
        and len(prose) >= T.PROSE_MINIMUM
        and len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and structured_ok
        and len(all_records) >= T.TOTAL_RECORDS)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    c3 = all(row["passed"] for row in dialogue_rows)
    c4 = (
        structured_ok and old_prose_ok and old_yaml_ok
        and all(row["passed"] for row in refusal_rows)
        and all(row["passed"] for row in old_rows)
    )

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    c5 = float_sites == {}

    nc_report = nc.nl_composition_report(session)
    nc_stored = nc.current()
    pd_report = pd.prose_definition_report(session)
    pd_stored = pd.current()
    ls_report = ls.language_report(session)
    ls_stored = ls.current()
    ps_report = ps.prose_shape_report(session)
    ps_stored = ps.current()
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
        "phase_305": {
            "held": ps_report.get("held"), "of": ps_report.get("of"),
            "marks_missed": ps_report.get("marks_missed"),
            "stored_current": ps_stored is not None,
        },
    }
    c6 = all(
        row["held"] == row["of"] and row["marks_missed"] == []
        and row["stored_current"] is True
        for row in prior.values())

    marks = {"C1": c1, "C2": c2, "C3": c3, "C4": c4, "C5": c5, "C6": c6}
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
    return prose_code_report()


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
    from . import prose_shapes as ps
    stored = measurements()
    live_module = module_digest()
    live_sources = source_digests()
    prior_fresh = {
        "phase_302": bool(nc.state()["fresh"]),
        "phase_303": bool(pd.state()["fresh"]),
        "phase_304": bool(ls.state()["fresh"]),
        "phase_305": bool(ps.state()["fresh"]),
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
