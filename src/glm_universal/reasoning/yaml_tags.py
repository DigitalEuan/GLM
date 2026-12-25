"""``glm_universal.reasoning.yaml_tags`` -- YAML explicit tags census over the
supplied documents.

*Created 17 December 2026 (Phase 319; pre-registered in
``reasoning/yaml_tag_tasks.py`` and ``studies/YAML_TAGS_STUDY.md``
before this module).*

Every supplied ``.yaml`` and ``.yml`` file under ``source_material/`` is read
with ``yaml.parse`` and ``yaml.BaseLoader`` so every scalar stays exact text
and no float is built (D7).  Every parse event whose ``tag`` is not ``None``
is an explicit tag and is recorded with its file, line, column, event name and
tag.  The supplied documents carry no explicit tag, so this module adds no
record to the definition harvest: ``extract_records()`` is empty, and the
reserved pattern ``yaml:tag`` matches nothing.  The zero is measured with 7
positive controls and 5 negative controls.

Nothing is written to a source file.  The source digest covers the paths and
bytes of every supplied YAML file, so an edit to one names the stored
measurement stale.
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "yaml_tags")

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

from .. import constants, integrity
from . import yaml_tag_tasks as T
from .language_sources import _group, _structured_counts

__all__ = [
    "DATA_PATH", "source_digest", "source_digests", "explicit_tags",
    "scan_supplied", "extract_records", "yaml_tags_report", "measure",
    "write_measurements", "measurements", "state", "current",
    "module_digest",
]

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "yaml_tags_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/yaml_tags.py",
    "reasoning/yaml_tag_tasks.py",
    "reasoning/yaml_nodes.py",
    "reasoning/yaml_node_tasks.py",
    "reasoning/yaml_aliases.py",
    "reasoning/yaml_alias_tasks.py",
    "reasoning/yaml_grammar.py",
    "reasoning/yaml_grammar_tasks.py",
    "reasoning/prose_paragraphs.py",
    "reasoning/prose_paragraph_tasks.py",
    "reasoning/prose_codeblocks.py",
    "reasoning/prose_code_tasks.py",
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

_TAG_EVENTS = ("ScalarEvent", "SequenceStartEvent", "MappingStartEvent")


def _root() -> Path:
    return Path(constants.REPOSITORY_ROOT)


def _supplied_files() -> List[Path]:
    root = _root() / T.SOURCE_ROOT
    if not root.is_dir():
        return []
    found = set(root.rglob("*.yaml")) | set(root.rglob("*.yml"))
    return sorted(found, key=lambda p: p.relative_to(root).as_posix())


def _classify(relative: str) -> str:
    if relative == "INTAKE.yaml":
        return "ledger"
    if relative.startswith("ToDo/"):
        return "ToDo"
    if relative.startswith("done/"):
        return "done"
    return "other"


def explicit_tags(text: str) -> Tuple[Dict[str, Any], ...]:
    """Every explicit tag event of one YAML text, in event order."""
    rows: List[Dict[str, Any]] = []
    for event in yaml.parse(text, Loader=yaml.BaseLoader):
        tag = getattr(event, "tag", None)
        if tag is None:
            continue
        mark = getattr(event, "start_mark", None)
        rows.append({
            "line": int(mark.line) + 1 if mark is not None else 0,
            "column": int(mark.column) + 1 if mark is not None else 0,
            "event": type(event).__name__,
            "tag": str(tag),
        })
    return tuple(rows)


def _scan_one(path: Path, root: Path) -> Dict[str, Any]:
    relative = path.relative_to(root).as_posix()
    stored = f"{T.SOURCE_ROOT}/{relative}"
    raw = path.read_bytes()
    try:
        text = raw.decode("utf-8")
    except UnicodeDecodeError as exc:
        return {
            "path": stored, "bucket": _classify(relative),
            "lines": 0, "bytes": len(raw),
            "tags": [], "error": f"utf-8 decode: {exc}",
        }
    try:
        rows = list(explicit_tags(text))
        error = ""
    except yaml.YAMLError as exc:
        rows = []
        error = str(exc).splitlines()[0] if str(exc) else type(exc).__name__
    for row in rows:
        row["path"] = stored
    return {
        "path": stored, "bucket": _classify(relative),
        "lines": len(text.splitlines()), "bytes": len(raw),
        "tags": rows, "error": error,
    }


def scan_supplied() -> Dict[str, Any]:
    """Read every supplied YAML file and collect its explicit tags."""
    root = _root() / T.SOURCE_ROOT
    files: List[Path] = _supplied_files()
    rows = [_scan_one(path, root) for path in files]
    buckets = {"ToDo": 0, "done": 0, "ledger": 0, "other": 0}
    tag_events: List[Dict[str, Any]] = []
    files_with_tags: List[str] = []
    parse_errors: List[Dict[str, str]] = []
    file_rows: List[Dict[str, Any]] = []
    lines_total = 0
    bytes_total = 0
    for row in rows:
        buckets[row["bucket"]] += 1
        lines_total += row["lines"]
        bytes_total += row["bytes"]
        if row["error"]:
            parse_errors.append({"path": row["path"], "error": row["error"]})
        if row["tags"]:
            files_with_tags.append(row["path"])
            tag_events.extend(row["tags"])
        file_rows.append({
            "path": row["path"], "bucket": row["bucket"],
            "lines": row["lines"], "bytes": row["bytes"],
            "tags": len(row["tags"]),
        })
    return {
        "files": file_rows,
        "files_total": len(file_rows),
        "buckets": buckets,
        "lines_total": lines_total,
        "bytes_total": bytes_total,
        "tag_events": tag_events,
        "tag_count": len(tag_events),
        "files_with_tags": files_with_tags,
        "parse_errors": parse_errors,
    }


def source_digest() -> str:
    """The SHA-256 over the supplied YAML paths and bytes."""
    files = _supplied_files()
    if not files:
        return ""
    return integrity.tree_digest(files, _root())


def source_digests() -> Dict[str, str]:
    """The SHA-256 of the supplied YAML set."""
    return {"yaml_tags": source_digest()}


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """No record: the supplied YAML documents carry no explicit tag."""
    return ()


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _control_rows() -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    positive: List[Dict[str, Any]] = []
    for cid, name, text, expected in T.POSITIVE_CONTROLS:
        rows = explicit_tags(text)
        got = tuple(row["tag"] for row in rows)
        passed = (got == expected
                  and bool(rows)
                  and all(row["line"] >= 1 and row["column"] >= 1
                          and row["event"] in _TAG_EVENTS for row in rows))
        positive.append({
            "id": cid, "name": name, "expected": list(expected),
            "got": list(got), "passed": passed,
        })
    negative: List[Dict[str, Any]] = []
    for nid, name, text in T.NEGATIVE_CONTROLS:
        rows = explicit_tags(text)
        negative.append({
            "id": nid, "name": name, "tag_count": len(rows),
            "passed": rows == (),
        })
    return positive, negative


def yaml_tags_report(session=None) -> Dict[str, object]:
    """The declared YAML tags census and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
    from . import indefinite_integrals as ii
    from . import language_sources as ls
    from . import language_tasks as l304
    from . import nl_composition as nc
    from . import nl_composition_tasks as nt
    from . import prose_codeblocks as pc
    from . import prose_code_tasks as p306
    from . import prose_definition_tasks as p303
    from . import prose_definitions as pd
    from . import prose_paragraphs as pp
    from . import prose_paragraph_tasks as p307
    from . import prose_shapes as ps
    from . import prose_shape_tasks as p305
    from . import school_phrases as sp
    from . import yaml_alias_tasks as yat
    from . import yaml_aliases as ya
    from . import yaml_grammar as yg
    from . import yaml_grammar_tasks as ygt
    from . import yaml_nodes as yn
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()

    scan = scan_supplied()
    positive, negative = _control_rows()
    t3 = (len(positive) == len(T.POSITIVE_CONTROLS)
          and all(row["passed"] for row in positive)
          and len(negative) == len(T.NEGATIVE_CONTROLS)
          and all(row["passed"] for row in negative))

    h = dh.harvest()
    verification = dh.verify_harvest(h)
    all_records = h.all_records()
    prose = [r for r in all_records if r.kind == "prose"]
    yaml_records = [r for r in all_records if r.kind == "yaml"]
    studies = [r for r in yaml_records
               if r.facet("pattern") == ls.STUDY_PATTERN]
    witness = [r for r in yaml_records
               if r.facet("pattern") == ls.WITNESS_PATTERN]
    scalar_paths = [r for r in yaml_records
                    if r.facet("pattern") == ygt.PATTERN]
    slice_scalars = [r for r in yaml_records
                     if r.facet("pattern") == yat.SCALAR_PATTERN]
    slice_aliases = [r for r in yaml_records
                     if r.facet("pattern") == yat.ALIAS_PATTERN]
    node_records = [r for r in yaml_records
                    if r.facet("pattern") == yn.T.PATTERN]
    tag_records = [r for r in yaml_records
                   if r.facet("pattern") == T.PATTERN]

    fresh = extract_records()
    structured = [r for r in all_records
                  if r.kind not in ("prose", "yaml")]
    structured_counts = _structured_counts(structured)
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)

    t1 = (
        scan["files_total"] >= T.FILES_MINIMUM
        and scan["buckets"]["ToDo"] >= T.TODO_MINIMUM
        and scan["buckets"]["done"] >= T.DONE_MINIMUM
        and scan["buckets"]["ledger"] == 1
        and scan["buckets"]["other"] == 0
        and scan["lines_total"] >= T.LINE_MINIMUM
        and scan["parse_errors"] == []
        and bool(source_digests()["yaml_tags"])
    )
    shapes_ok = (not tag_records) and (not fresh)
    t2 = (
        scan["tag_count"] == 0
        and scan["files_with_tags"] == []
        and shapes_ok
        and len(prose) >= T.PROSE_MINIMUM
        and len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and len(scalar_paths) == 61
        and len(slice_scalars) == 75
        and len(slice_aliases) == 2
        and len(node_records) == 40
        and structured_ok
        and len(all_records) >= T.TOTAL_RECORDS
    )

    live_ok = bool(verification["ok"]) and (
        verification["checked"] == verification["records_total"]
        == verification["fresh_total"])
    p303_sources = {r["source"] for r in pd.extract_records()}
    p305_patterns = (p305.OBJECT_TABLE_PATTERN, p305.TERM_TABLE_PATTERN,
                     p305.BULLET_PATTERN)
    codeblock_patterns = (p306.NOTATION_PATTERN, p306.EQUATION_PATTERN)
    old_prose_ok = (
        len(prose) == T.PROSE_MINIMUM
        and sum(1 for r in prose if r.source in p303_sources) == 6
        and sum(1 for r in prose
                if r.source.startswith("prose:" + l304.BULLET_SOURCE)) == 6
        and sum(1 for r in prose
                if r.facet("pattern") in p305_patterns) == 15
        and sum(1 for r in prose
                if r.facet("pattern") in codeblock_patterns) == 11
        and sum(1 for r in prose
                if r.facet("pattern") == p307.PATTERN) == 7)
    old_yaml_ok = (
        len(yaml_records) >= T.PRIOR_YAML_MINIMUM
        and len(studies) >= T.PRIOR_STUDY_MINIMUM
        and len(witness) == 1
        and len(scalar_paths) == 61
        and len(slice_scalars) == 75
        and len(slice_aliases) == 2
        and len(node_records) == 40
        and any(r.source == "yaml:studies/YAML_NODES_STUDY.yaml#verdict"
                for r in studies)
    )
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    t4 = (
        structured_ok and old_prose_ok and old_yaml_ok
        and len(all_records) >= T.PRIOR_TOTAL_RECORDS
        and live_ok
        and all(row["passed"] for row in refusal_rows)
        and all(row["passed"] for row in old_rows)
    )

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    t5 = float_sites == {}

    prior = {}
    for key, module, expected_held in (
            ("phase_302", nc, 8), ("phase_303", pd, 6),
            ("phase_304", ls, 6), ("phase_305", ps, 6),
            ("phase_306", pc, 6), ("phase_307", pp, 6),
            ("phase_308", yg, 6), ("phase_309", sp, 6),
            ("phase_310", ii, 6), ("phase_316", ya, 6),
            ("phase_318", yn, 6)):
        stored = module.current()
        prior[key] = {
            "held": stored.get("held") if stored else None,
            "of": stored.get("of") if stored else None,
            "marks_missed": stored.get("marks_missed") if stored else None,
            "expected_held": expected_held,
            "stored_current": stored is not None,
        }
    t6 = all(
        row["held"] == row["of"] == row["expected_held"]
        and row["marks_missed"] == []
        and row["stored_current"] is True
        for row in prior.values())

    marks = {"T1": t1, "T2": t2, "T3": t3, "T4": t4, "T5": t5, "T6": t6}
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
        "scan": scan,
        "controls": {"positive": positive, "negative": negative},
        "shapes": {
            "records": len(fresh),
            "by_pattern": {},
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
                "scalar_paths": len(scalar_paths),
                "slice_scalars": len(slice_scalars),
                "slice_aliases": len(slice_aliases),
                "non_scalar": len(node_records),
                "tags": len(tag_records),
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
        "groups": {"refusal": refusal_rows, "old": old_rows},
        "prior_studies": prior,
        "float_sites": dict(float_sites),
        "module_digest": module_digest(),
    }


def measure() -> Dict[str, object]:
    return yaml_tags_report()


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
    from . import indefinite_integrals as ii
    from . import language_sources as ls
    from . import nl_composition as nc
    from . import prose_codeblocks as pc
    from . import prose_definitions as pd
    from . import prose_paragraphs as pp
    from . import prose_shapes as ps
    from . import school_phrases as sp
    from . import yaml_aliases as ya
    from . import yaml_grammar as yg
    from . import yaml_nodes as yn
    stored = measurements()
    live_module = module_digest()
    live_sources = source_digests()
    prior_fresh = {
        "phase_302": bool(nc.state()["fresh"]),
        "phase_303": bool(pd.state()["fresh"]),
        "phase_304": bool(ls.state()["fresh"]),
        "phase_305": bool(ps.state()["fresh"]),
        "phase_306": bool(pc.state()["fresh"]),
        "phase_307": bool(pp.state()["fresh"]),
        "phase_308": bool(yg.state()["fresh"]),
        "phase_309": bool(sp.state()["fresh"]),
        "phase_310": bool(ii.state()["fresh"]),
        "phase_316": bool(ya.state()["fresh"]),
        "phase_318": bool(yn.state()["fresh"]),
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
