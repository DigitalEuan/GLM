"""``glm_universal.reasoning.yaml_grammar`` -- scalar paths read from a
supplied YAML document by a general grammar.

*Created 16 December 2026 (Phase 308; pre-registered in
``reasoning/yaml_grammar_tasks.py`` and ``studies/YAML_GRAMMAR_STUDY.md``
before this module).*

*Last altered 17 December 2026 (Phase 319: the YAML tags census module and its
declared tasks join the digest sources; the stored measurement is re-taken
with this round's study manifest).*

*Last altered 17 December 2026 (Phase 316: the module digest also covers the
YAML anchors-and-aliases reader and its declared tasks; the stored measurement
is re-taken with the new slice records and this round's study manifest).*

This module adds the language-source shape named before it: a general YAML
grammar that reads nested mappings, sequences and scalar leaves, with the YAML
path as each record's term and address.  It uses ``yaml.BaseLoader`` so every
scalar is kept as exact text and no float is built (D7).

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
          "yaml_grammar")

import json
from pathlib import Path
from typing import Any, Dict, Iterator, List, Optional, Tuple

import yaml

from .. import constants, integrity
from ..knowledge import answer as kanswer
from . import yaml_grammar_tasks as T
from .language_sources import _group, _structured_counts

__all__ = [
    "DATA_PATH", "source_digest", "source_digests", "extract_records",
    "yaml_grammar_report", "measure", "write_measurements", "measurements",
    "state", "current", "module_digest",
]

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "yaml_grammar_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/yaml_grammar.py",
    "reasoning/yaml_grammar_tasks.py",
    "reasoning/yaml_aliases.py",
    "reasoning/yaml_alias_tasks.py",
    "reasoning/yaml_tags.py",
    "reasoning/yaml_tag_tasks.py",
    "reasoning/yaml_nodes.py",
    "reasoning/yaml_node_tasks.py",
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


def _normalise(term: str) -> str:
    from .definition_harvest import normalise_term
    return normalise_term(term)


def _one_line(text: str) -> str:
    return kanswer.one_line(str(text))


def _root() -> Path:
    return Path(constants.REPOSITORY_ROOT)


def _path(relative: str) -> Path:
    return _root() / relative


def source_digest() -> str:
    """The SHA-256 of the declared YAML document, or ``""`` when absent."""
    path = _path(T.SOURCE)
    if not path.is_file():
        return ""
    return integrity.sha256_hex(path.read_bytes())


def source_digests() -> Dict[str, str]:
    """The SHA-256 of the declared YAML source."""
    return {"yaml_grammar": source_digest()}


def _walk(node: Any, prefix: str = "") -> Iterator[Tuple[str, Any]]:
    """Yield ``(path, scalar)`` for every scalar leaf in document order."""
    if isinstance(node, dict):
        for key, value in node.items():
            key_text = str(key)
            path = f"{prefix}.{key_text}" if prefix else key_text
            yield from _walk(value, path)
    elif isinstance(node, list):
        for index, value in enumerate(node):
            path = f"{prefix}[{index}]"
            yield from _walk(value, path)
    else:
        if prefix:
            yield prefix, node


def _scalar_text(value: Any) -> str:
    """Exact text for a YAML scalar; an empty scalar is shown as ``""``."""
    if value is None:
        return "null"
    if isinstance(value, bool):
        return "true" if value else "false"
    if isinstance(value, int):
        return str(value)
    text = _one_line(str(value))
    return text if text else '""'


def _leaf_records() -> List[Dict[str, Any]]:
    path = _path(T.SOURCE)
    if not path.is_file():
        return []
    try:
        data = yaml.load(path.read_text(encoding="utf-8"),
                         Loader=yaml.BaseLoader)
    except (OSError, yaml.YAMLError):
        return []
    if data is None:
        return []
    rows: List[Dict[str, Any]] = []
    for yaml_path, value in _walk(data):
        term = _normalise(yaml_path)
        gloss = _scalar_text(value)
        if not term or not gloss:
            continue
        address = f"{T.SOURCE}#{yaml_path}"
        rows.append({
            "kind": "yaml", "term": term, "gloss": gloss,
            "says": f"{term}: {gloss}", "address": address,
            "pattern": T.PATTERN, "source": f"yaml:{address}",
            "facets": (("yaml_path", yaml_path), ("yaml_type", "scalar")),
            "complete": True,
        })
    return rows


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """Every declared scalar-path record, live from disk."""
    return tuple(_leaf_records())


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def yaml_grammar_report(session=None) -> Dict[str, object]:
    """The declared YAML grammar, its checks and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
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
    expected = {_normalise(term) for term in T.TERMS}
    new_records = [r for r in yaml_records
                   if r.facet("pattern") == T.PATTERN]
    shapes_ok = ({r.term for r in new_records} == expected
                 and len(new_records) == len(T.TERMS))
    for record in new_records:
        path = record.facet("yaml_path")
        if not (record.complete and record.facet("gloss")
                and record.facet("address") and record.facet("pattern")
                and record.facet("yaml_type") == "scalar"
                and record.facet("address") == f"{T.SOURCE}#{path}"
                and record.source == f"yaml:{record.facet('address')}"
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
        if (got["term"] != record.term
                or got["gloss"] != record.facet("gloss")
                or got["says"] != record.says
                or got["pattern"] != record.facet("pattern")
                or got_facets != record.facets):
            live_ok = False
            break
    y2 = (live_ok and len(fresh) == len(new_records)
          and len(fresh) == T.MINIMUM_NEW_RECORDS)

    structured = [r for r in all_records
                  if r.kind not in ("prose", "yaml")]
    structured_counts = _structured_counts(structured)
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)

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
        len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and len(witness) == 1
        and any(r.source == "yaml:studies/SQUARE_TABLE_STUDY.yaml#verdict"
                for r in studies))
    y1 = (
        shapes_ok and len(new_records) >= T.MINIMUM_NEW_RECORDS
        and len(prose) >= T.PROSE_MINIMUM
        and len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and structured_ok
        and len(all_records) >= T.TOTAL_RECORDS)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    y3 = all(row["passed"] for row in dialogue_rows)
    y4 = (
        structured_ok and old_prose_ok and old_yaml_ok
        and all(row["passed"] for row in refusal_rows)
        and all(row["passed"] for row in old_rows)
    )

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    y5 = float_sites == {}

    nc_report = nc.nl_composition_report(session)
    nc_stored = nc.current()
    pd_report = pd.prose_definition_report(session)
    pd_stored = pd.current()
    ls_report = ls.language_report(session)
    ls_stored = ls.current()
    ps_report = ps.prose_shape_report(session)
    ps_stored = ps.current()
    pc_report = pc.prose_code_report(session)
    pc_stored = pc.current()
    pp_report = pp.prose_paragraph_report(session)
    pp_stored = pp.current()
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
        "phase_306": {
            "held": pc_report.get("held"), "of": pc_report.get("of"),
            "marks_missed": pc_report.get("marks_missed"),
            "stored_current": pc_stored is not None,
        },
        "phase_307": {
            "held": pp_report.get("held"), "of": pp_report.get("of"),
            "marks_missed": pp_report.get("marks_missed"),
            "stored_current": pp_stored is not None,
        },
    }
    y6 = all(
        row["held"] == row["of"] and row["marks_missed"] == []
        and row["stored_current"] is True
        for row in prior.values())

    marks = {"Y1": y1, "Y2": y2, "Y3": y3, "Y4": y4,
             "Y5": y5, "Y6": y6}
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
            "by_pattern": {T.PATTERN: len(new_records)},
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
    return yaml_grammar_report()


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
    from . import prose_codeblocks as pc
    from . import prose_definitions as pd
    from . import prose_paragraphs as pp
    from . import prose_shapes as ps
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
