"""``glm_universal.reasoning.yaml_aliases`` -- YAML anchors and aliases over a
declared slice.

*Created 17 December 2026 (Phase 316; pre-registered in
``reasoning/yaml_alias_tasks.py`` and ``studies/YAML_ALIASES_STUDY.md``
before this module).*

*Last altered 17 December 2026 (Phase 319: the YAML tags census module and its
declared tasks join the digest sources; the stored measurement is re-taken
with this round's study manifest).*

This module reads the declared two-record slice of the supplied
``INTAKE_snapshot.yaml`` with ``yaml.compose`` and ``yaml.BaseLoader`` so every
scalar is kept as exact text and no float is built (D7).  Each unique scalar
leaf becomes one record; each alias path becomes one alias record naming its
target path and anchor, and the traversal does not descend into the alias, so
the aliased scalars are recorded once under their target path.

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
          "yaml_aliases")

import json
from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

import yaml

from .. import constants, integrity
from ..knowledge import answer as kanswer
from . import yaml_alias_tasks as T
from .language_sources import _group, _structured_counts

__all__ = [
    "DATA_PATH", "source_digest", "source_digests", "extract_records",
    "yaml_aliases_report", "measure", "write_measurements", "measurements",
    "state", "current", "module_digest",
]

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "yaml_aliases_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/yaml_aliases.py",
    "reasoning/yaml_alias_tasks.py",
    "reasoning/yaml_grammar.py",
    "reasoning/yaml_grammar_tasks.py",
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
    return {"yaml_aliases": source_digest()}


def _anchor_names(text: str) -> Dict[Tuple[int, int], str]:
    """Map a 1-based line and column to the anchor name declared there."""
    names: Dict[Tuple[int, int], str] = {}
    try:
        for event in yaml.parse(text, Loader=yaml.BaseLoader):
            anchor = getattr(event, "anchor", None)
            if not anchor or isinstance(event, yaml.AliasEvent):
                continue
            mark = getattr(event, "start_mark", None)
            if mark is not None:
                names[(mark.line + 1, mark.column + 1)] = anchor
    except yaml.YAMLError:
        return {}
    return names


def _slice_nodes(root: Any) -> Dict[str, Any]:
    """The declared slice nodes from the composed document."""
    if not isinstance(root, yaml.MappingNode):
        return {}
    items = None
    for key, value in root.value:
        if key.value == "items":
            items = value
            break
    if not isinstance(items, yaml.SequenceNode):
        return {}
    out: Dict[str, Any] = {}
    for index in T.SLICE_INDICES:
        if index < len(items.value):
            out[f"items[{index}]"] = items.value[index]
    return out


def _walk_node(node: Any, path: str, seen: Dict[int, str],
               entries: List[Tuple[str, str, Any]],
               lines: Dict[str, Tuple[int, int]]) -> None:
    """Collect scalar leaves and alias paths in document order."""
    if node is None:
        return
    if id(node) in seen:
        entries.append(("alias", path, seen[id(node)]))
        return
    seen[id(node)] = path
    mark = getattr(node, "start_mark", None)
    if mark is not None:
        lines[path] = (mark.line + 1, mark.column + 1)
    if isinstance(node, yaml.MappingNode):
        for key, value in node.value:
            key_text = str(key.value)
            child = f"{path}.{key_text}" if path else key_text
            _walk_node(value, child, seen, entries, lines)
    elif isinstance(node, yaml.SequenceNode):
        for index, value in enumerate(node.value):
            _walk_node(value, f"{path}[{index}]", seen, entries, lines)
    else:
        entries.append(("scalar", path, node.value))


def _scalar_text(value: Any) -> str:
    """Exact text for a YAML scalar; an empty scalar is shown as ``""``."""
    if value is None:
        return "null"
    text = _one_line(str(value))
    return text if text else '\"\"'


def _slice_records() -> List[Dict[str, Any]]:
    path = _path(T.SOURCE)
    if not path.is_file():
        return []
    try:
        text = path.read_text(encoding="utf-8")
        root = yaml.compose(text, Loader=yaml.BaseLoader)
    except (OSError, yaml.YAMLError):
        return []
    if root is None:
        return []
    anchors = _anchor_names(text)
    nodes = _slice_nodes(root)
    seen: Dict[int, str] = {}
    entries: List[Tuple[str, str, Any]] = []
    lines: Dict[str, Tuple[int, int]] = {}
    for slice_path in T.SLICE:
        node = nodes.get(slice_path)
        if node is not None:
            _walk_node(node, slice_path, seen, entries, lines)
    rows: List[Dict[str, Any]] = []
    for kind, yaml_path, value in entries:
        term = _normalise(yaml_path)
        if not term:
            continue
        address = f"{T.SOURCE}#{yaml_path}"
        if kind == "scalar":
            gloss = _scalar_text(value)
            if not gloss:
                continue
            rows.append({
                "kind": "yaml", "term": term, "gloss": gloss,
                "says": f"{term}: {gloss}", "address": address,
                "pattern": T.SCALAR_PATTERN, "source": f"yaml:{address}",
                "facets": (("yaml_path", yaml_path),
                           ("yaml_type", "scalar")),
                "complete": True,
            })
        else:
            target = str(value)
            anchor = anchors.get(lines.get(target, (0, 0)), "")
            gloss = f"alias of {target}"
            rows.append({
                "kind": "yaml", "term": term, "gloss": gloss,
                "says": f"{term}: {gloss}", "address": address,
                "pattern": T.ALIAS_PATTERN, "source": f"yaml:{address}",
                "facets": (("yaml_path", yaml_path),
                           ("yaml_type", "alias"),
                           ("alias_of", target),
                           ("anchor", anchor)),
                "complete": bool(anchor),
            })
    return rows


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """Every declared slice record, live from disk."""
    return tuple(_slice_records())


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def yaml_aliases_report(session=None) -> Dict[str, object]:
    """The declared YAML anchors-and-aliases slice and the six marks."""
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
    from . import indefinite_integrals as ii
    from . import school_phrases as sp
    from . import yaml_grammar as yg
    from . import yaml_grammar_tasks as ygt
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
    scalar_records = [r for r in yaml_records
                      if r.facet("pattern") == T.SCALAR_PATTERN]
    alias_records = [r for r in yaml_records
                     if r.facet("pattern") == T.ALIAS_PATTERN]
    new_records = scalar_records + alias_records
    expected_scalars = {_normalise(term) for term in T.SCALAR_TERMS}
    expected_aliases = {_normalise(term) for term in T.ALIAS_TERMS}
    shapes_ok = (
        {r.term for r in scalar_records} == expected_scalars
        and len(scalar_records) == len(T.SCALAR_TERMS)
        and {r.term for r in alias_records} == expected_aliases
        and len(alias_records) == len(T.ALIASES))
    for record in scalar_records:
        path = record.facet("yaml_path")
        if not (record.complete and record.facet("gloss")
                and record.facet("address") and record.facet("pattern")
                and record.facet("yaml_type") == "scalar"
                and record.facet("address") == f"{T.SOURCE}#{path}"
                and record.source == f"yaml:{record.facet('address')}"
                and record.ref == record.facet("address")):
            shapes_ok = False
    declared_aliases = {
        _normalise(path): (target, anchor)
        for path, target, anchor in T.ALIASES
    }
    alias_paths = set()
    for record in alias_records:
        path = record.facet("yaml_path")
        alias_paths.add(path)
        if not (record.complete and record.facet("gloss")
                and record.facet("address") and record.facet("pattern")
                and record.facet("yaml_type") == "alias"
                and record.facet("alias_of") and record.facet("anchor")
                and record.facet("address") == f"{T.SOURCE}#{path}"
                and record.source == f"yaml:{record.facet('address')}"
                and record.ref == record.facet("address")
                and declared_aliases.get(record.term)
                == (record.facet("alias_of"), record.facet("anchor"))):
            shapes_ok = False
    for record in scalar_records:
        path = record.facet("yaml_path")
        if any(path == alias_path or path.startswith(alias_path + ".")
               or path.startswith(alias_path + "[")
               for alias_path in alias_paths):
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
    a2 = (live_ok and len(fresh) == len(new_records)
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
        len(yaml_records) >= T.PRIOR_YAML_MINIMUM
        and len(studies) >= T.PRIOR_STUDY_MINIMUM
        and len(witness) == 1
        and any(r.source == "yaml:studies/SQUARE_TABLE_STUDY.yaml#verdict"
                for r in studies)
        and sum(1 for r in yaml_records
                if r.facet("pattern") == ygt.PATTERN)
        == ygt.MINIMUM_NEW_RECORDS)
    a1 = (
        shapes_ok and len(scalar_records) >= T.MINIMUM_SCALARS
        and len(alias_records) >= T.MINIMUM_ALIASES
        and len(prose) >= T.PROSE_MINIMUM
        and len(yaml_records) >= T.YAML_MINIMUM
        and len(studies) >= T.STUDY_MINIMUM
        and structured_ok
        and len(all_records) >= T.TOTAL_RECORDS)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    a3 = all(row["passed"] for row in dialogue_rows)
    a4 = (
        structured_ok and old_prose_ok and old_yaml_ok
        and len(all_records) >= T.PRIOR_TOTAL_RECORDS
        and all(row["passed"] for row in refusal_rows)
        and all(row["passed"] for row in old_rows))

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    a5 = float_sites == {}

    prior = {}
    for key, module, expected in (
            ("phase_302", nc, 8), ("phase_303", pd, 6),
            ("phase_304", ls, 6), ("phase_305", ps, 6),
            ("phase_306", pc, 6), ("phase_307", pp, 6),
            ("phase_308", yg, 6), ("phase_309", sp, 6),
            ("phase_310", ii, 6)):
        stored = module.current()
        prior[key] = {
            "held": stored.get("held") if stored else None,
            "of": stored.get("of") if stored else None,
            "marks_missed": stored.get("marks_missed") if stored else None,
            "expected_held": expected,
            "stored_current": stored is not None,
        }
    a6 = all(
        row["held"] == row["of"] == row["expected_held"]
        and row["marks_missed"] == []
        and row["stored_current"] is True
        for row in prior.values())

    marks = {"A1": a1, "A2": a2, "A3": a3, "A4": a4,
             "A5": a5, "A6": a6}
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
            "by_pattern": {
                T.SCALAR_PATTERN: len(scalar_records),
                T.ALIAS_PATTERN: len(alias_records),
            },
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
    return yaml_aliases_report()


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
    from . import school_phrases as sp
    from . import indefinite_integrals as ii
    from . import yaml_grammar as yg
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
