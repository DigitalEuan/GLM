"""``glm_universal.reasoning.language_sources`` -- definitions read from prose
lists and from YAML data.

*Created 16 December 2026 (Phase 304; pre-registered in
``reasoning/language_tasks.py`` and ``studies/LANGUAGE_SOURCES_STUDY.md``
before this module).*

*Last altered 17 December 2026 (Phase 319: the YAML tags census module and its
declared tasks join the digest sources; the stored measurement is re-taken
with this round's study manifest).*

*Last altered 17 December 2026 (Phase 316: the module digest also covers the
YAML anchors-and-aliases reader and its declared tasks; the stored measurement
is re-taken with the new slice records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 308: the module digest also covers the
general YAML reader and its declared tasks, and the Phase 304 live check is
scoped to the study and witness records that this extractor returns; the
stored measurement is re-taken with the new scalar-path records and this
round's study manifest).*

*Last altered 16 December 2026 (Phase 307: the module digest also covers the
later-paragraph reader and its declared tasks; the stored measurement is
re-taken with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 306: the module digest also covers the
code-block reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 305: the module digest also covers the
prose-shape reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (review: the study reader uses the declared
``YAML_STUDY_FIELDS`` list, the address and witness counts come from the
declared constants, the report freshness includes the earlier studies, and
the module digest covers the reader module).*

Phase 303 read one declared prose document with sentence-level definitions.
This module adds three declared source families so the harvest reads more
kinds of data as language:

* a second supplied prose document whose definitions are bold-term bullets
  (``- **term:** gloss``), read with its line addresses;
* every study manifest ``studies/*.yaml``, read by its declared fields
  (``id``, ``title``, ``question``, ``verdict``, ``deciding_figure``) with the
  address ``studies/<ID>.yaml#verdict``;
* one supplied packing-witness YAML, read with exact ``Fraction`` arithmetic
  for its declared ``n``, ``side``, ``square_size`` and square count.

Nothing is written to a source file.  Every language record carries a gloss,
an address, a pattern, a source and a live extraction from disk; exact and
float-free (D7).
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "language_sources")

import json
import re
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

import yaml

from .. import constants, integrity
from ..knowledge import answer as kanswer
from . import language_tasks as T

__all__ = [
    "BULLET_PATTERN", "STUDY_PATTERN", "WITNESS_PATTERN", "DATA_PATH",
    "extract_prose_records",
    "extract_yaml_records", "extract_records", "bullet_source_digest",
    "yaml_source_digest", "language_report", "measure", "write_measurements",
    "measurements", "state", "current", "module_digest",
]

#: The bold-term bullet shape of the second declared prose source.
BULLET_PATTERN = re.compile(
    r"^\s*[-*]\s+\*\*(?P<term>[^*]+?):\*\*\s*(?P<body>.*)$")

#: The pattern names of the YAML language records.
STUDY_PATTERN = f"yaml:{T.STUDY_ADDRESS_FIELD}"
WITNESS_PATTERN = "yaml:witness"

DATA_PATH = (Path(__file__).resolve().parent / "_data"
             / "language_sources_study.json")

_SOURCES: Tuple[str, ...] = (
    "reasoning/language_sources.py",
    "reasoning/language_tasks.py",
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


def bullet_source_digest() -> str:
    """The SHA-256 of the declared bullet-prose source, or ``""``."""
    path = _path(T.BULLET_SOURCE)
    if not path.is_file():
        return ""
    return integrity.sha256_hex(path.read_bytes())


def _yaml_paths() -> List[Path]:
    root = _root()
    paths = sorted(root.glob(T.YAML_STUDY_GLOB))
    witness = _path(T.YAML_WITNESS)
    if witness.is_file():
        paths.append(witness)
    return paths


def yaml_source_digest() -> str:
    """The SHA-256 of the declared YAML source set, or ``""`` when empty."""
    paths = _yaml_paths()
    if not paths:
        return ""
    return integrity.tree_digest(paths, _root())


def extract_prose_records() -> Tuple[Dict[str, Any], ...]:
    """Bold-term bullet definitions of the declared prose source, live."""
    path = _path(T.BULLET_SOURCE)
    if not path.is_file():
        return ()
    lines = path.read_text(encoding="utf-8").splitlines()
    rows: List[Dict[str, Any]] = []
    i = 0
    while i < len(lines):
        match = BULLET_PATTERN.match(lines[i])
        if match is None:
            i += 1
            continue
        parts = [match.group("body").strip()]
        j = i + 1
        while j < len(lines):
            nxt = lines[j]
            if (not nxt.strip() or BULLET_PATTERN.match(nxt) is not None
                    or not (nxt.startswith("  ") or nxt.startswith("\t"))):
                break
            parts.append(nxt.strip())
            j += 1
        gloss = _one_line(" ".join(parts))
        term = _normalise(match.group("term"))
        address = f"{T.BULLET_SOURCE}#l{i + 1}"
        if term and gloss:
            rows.append({
                "kind": "prose", "term": term, "gloss": gloss,
                "says": f"{term}: {gloss}", "address": address,
                "pattern": "bullet:bold-term",
                "source": f"prose:{address}", "facets": (),
                "complete": True,
            })
        i = j
    return tuple(rows)


def _study_record(path: Path, data: Dict[str, Any]) -> Optional[Dict[str, Any]]:
    if not all(isinstance(data.get(key), str) and data[key].strip()
               for key in T.YAML_STUDY_FIELDS):
        return None
    fields = {key: _one_line(data[key]) for key in T.YAML_STUDY_FIELDS}
    study_id = data["id"].strip()
    term = _normalise(study_id)
    title = fields["title"]
    verdict = fields[T.STUDY_ADDRESS_FIELD]
    try:
        relative = str(path.resolve().relative_to(_root().resolve()))
    except ValueError:                          # pragma: no cover
        relative = path.name
    relative = relative.replace("\\", "/")
    address = f"{relative}#{T.STUDY_ADDRESS_FIELD}"
    facets = tuple((key, fields[key]) for key in T.YAML_STUDY_FIELDS
                   if key != "id")
    return {
        "kind": "yaml", "term": term, "gloss": verdict,
        "says": f"{term} ({title}): {verdict}",
        "address": address, "pattern": STUDY_PATTERN,
        "source": f"yaml:{address}", "facets": facets,
        "complete": True, "study_id": study_id,
    }


def _study_records() -> List[Dict[str, Any]]:
    root = _root()
    rows: List[Dict[str, Any]] = []
    for path in sorted(root.glob(T.YAML_STUDY_GLOB)):
        try:
            data = yaml.safe_load(path.read_text(encoding="utf-8"))
        except (OSError, yaml.YAMLError):
            continue
        if isinstance(data, dict):
            row = _study_record(path, data)
            if row is not None:
                rows.append(row)
    return rows


def _witness_record() -> Optional[Dict[str, Any]]:
    path = _path(T.YAML_WITNESS)
    if not path.is_file():
        return None
    try:
        data = yaml.safe_load(path.read_text(encoding="utf-8"))
    except (OSError, yaml.YAMLError):
        return None
    if not isinstance(data, dict) or not isinstance(data.get("witness"), dict):
        return None
    witness = data["witness"]
    try:
        witness_id = str(witness["id"]).strip()
        n = int(witness["n"])
        side = Fraction(str(witness["side"]))
        size = Fraction(str(witness["square_size"]))
        squares = list(witness.get("squares") or [])
        representation = str(witness.get("representation", "")).strip()
        scalar = str((witness.get("scalar") or {}).get("kind", "")).strip()
        coordinates = witness.get("coordinates") or {}
        origin = str(coordinates.get("origin", "")).strip()
        axes = str(coordinates.get("axes", "")).strip()
    except (KeyError, TypeError, ValueError, ZeroDivisionError):
        return None
    term = _normalise(witness_id)
    if not term or n < 1 or side <= 0 or not squares:
        return None
    gloss = (
        f"packing witness {witness_id}: {n} unit squares in a box of side "
        f"{side}; {len(squares)} squares; representation {representation}; "
        f"scalar {scalar}; origin {origin}; axes {axes}")
    address = f"{T.YAML_WITNESS}#witness"
    facets = (
        ("witness_id", witness_id), ("n", str(n)), ("side", str(side)),
        ("square_size", str(size)), ("squares", str(len(squares))),
        ("representation", representation), ("scalar", scalar),
        ("origin", origin), ("axes", axes),
    )
    complete = bool(
        representation and scalar and origin and axes
        and size == 1 and len(squares) == n)
    return {
        "kind": "yaml", "term": term, "gloss": gloss, "says": gloss,
        "address": address, "pattern": WITNESS_PATTERN,
        "source": f"yaml:{address}", "facets": facets,
        "complete": complete,
    }


def extract_yaml_records() -> Tuple[Dict[str, Any], ...]:
    """Study manifests and the packing witness, live from disk."""
    rows = _study_records()
    witness = _witness_record()
    if witness is not None:
        rows.append(witness)
    return tuple(rows)


def extract_records() -> Tuple[Dict[str, Any], ...]:
    """Every Phase 304 language record, live from disk."""
    return extract_prose_records() + extract_yaml_records()


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _has(text: str, fragment: str) -> bool:
    if any(ch.isupper() for ch in fragment):
        return fragment in text
    return fragment.lower() in text.lower()


def _group(session, rows, expected_ok: bool) -> List[Dict[str, Any]]:
    from ..runtime import router
    out: List[Dict[str, Any]] = []
    for row in rows:
        rid, question = row[0], row[1]
        if expected_ok:
            fragments = (row[2],) if isinstance(row[2], str) else tuple(row[2])
            marker = ""
        else:
            marker, fragments = row[2], tuple(row[3])
        routed = router.route(session, question)
        text = routed.text or ""
        missing = [f for f in fragments if not _has(text, f)]
        if expected_ok:
            passed = bool(routed.answered) and not missing
            failure = "" if passed else (
                "answered but missing fragments" if routed.answered
                else "not answered")
        else:
            reason_ok = marker.lower() in text.lower()
            passed = (not routed.answered) and not missing and reason_ok
            if routed.answered:
                failure = "answered"
            elif not reason_ok:
                failure = f"missing reason marker {marker!r}"
            elif missing:
                failure = "missing fragments"
            else:
                failure = ""
        out.append({
            "id": rid, "question": question, "answered": bool(routed.answered),
            "passed": passed, "missing": missing, "failure": failure,
            "text": text,
        })
    return out


def _structured_counts(records: Sequence[Any]) -> Dict[str, int]:
    raw_counts: Dict[str, int] = {}
    for record in records:
        key = record.register if record.register else record.kind
        raw_counts[key] = raw_counts.get(key, 0) + 1
    return {
        "physics": raw_counts.get("physics", 0),
        "chemistry": raw_counts.get("chemistry", 0),
        "molecules": raw_counts.get("molecules", 0),
        "mathematics": raw_counts.get("mathematics", 0),
        "harmonics": raw_counts.get("harmonics", 0),
        "lexicon": raw_counts.get("lexicon", 0),
        "units": raw_counts.get("units", 0),
        "laws": raw_counts.get("law", 0),
        "forms": raw_counts.get("form", 0),
        "facts": raw_counts.get("fact", 0),
        "measure_words": raw_counts.get("measure", 0),
        "derivations": raw_counts.get("derivation", 0),
    }


def language_report(session=None) -> Dict[str, object]:
    """The declared language sources, their checks and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
    from . import nl_composition as nc
    from . import nl_composition_tasks as nt
    from . import prose_definitions as pd
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()
    h = dh.harvest()
    verification = dh.verify_harvest(h)
    all_records = h.all_records()
    prose = [r for r in all_records if r.kind == "prose"]
    bullet_prose = [r for r in prose
                    if r.source.startswith("prose:" + T.BULLET_SOURCE)]
    yaml_records = [r for r in all_records if r.kind == "yaml"]
    studies = [r for r in yaml_records
               if r.facet("pattern") == STUDY_PATTERN]
    witness = [r for r in yaml_records
               if r.facet("pattern") == WITNESS_PATTERN]

    own_yaml = [r for r in yaml_records
                if r.facet("pattern") in (STUDY_PATTERN, WITNESS_PATTERN)]
    new_records = bullet_prose + own_yaml
    new_ok = all(
        r.complete and r.facet("gloss") and r.facet("address")
        and r.facet("pattern")
        and r.source.startswith(("prose:", "yaml:"))
        and r.ref == r.facet("address")
        for r in new_records)
    terms_ok = all(
        dh.normalise_term(term) in {r.term for r in bullet_prose}
        for term in T.BULLET_TERMS)
    witness_ok = False
    if len(witness) == 1:
        side_text = witness[0].facet("side")
        try:
            side_exact = str(Fraction(side_text)) == side_text
        except (ValueError, ZeroDivisionError):
            side_exact = False
        witness_ok = (
            witness[0].term == dh.normalise_term(T.YAML_WITNESS_TERM)
            and witness[0].facet("n") == str(T.YAML_WITNESS_N)
            and witness[0].facet("squares") == str(T.YAML_WITNESS_SQUARES)
            and side_exact and witness[0].complete)
    l1 = (
        len(prose) >= T.LANGUAGE_MINIMUMS["prose"]
        and len(yaml_records) >= T.LANGUAGE_MINIMUMS["yaml"]
        and len(studies) >= T.STUDY_MINIMUM
        and len(bullet_prose) >= len(T.BULLET_TERMS)
        and terms_ok and new_ok and witness_ok)

    fresh = extract_records()
    fresh_by_source = {r["source"]: r for r in fresh}
    live_ok = bool(verification["ok"]) and (
        verification["checked"] == verification["records_total"]
        == verification["fresh_total"])
    for record in new_records:
        got = fresh_by_source.get(record.source)
        if got is None or got["term"] != record.term or \
                got["gloss"] != record.facet("gloss") or \
                got["says"] != record.says or \
                got["pattern"] != record.facet("pattern"):
            live_ok = False
            break
    l2 = live_ok and len(fresh) == len(new_records)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    l3 = all(row["passed"] for row in dialogue_rows)

    structured = [r for r in all_records
                  if r.kind not in ("prose", "yaml")]
    structured_counts = _structured_counts(structured)
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)
    l4 = (structured_ok and all(row["passed"] for row in refusal_rows)
          and all(row["passed"] for row in old_rows))

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    l5 = float_sites == {}

    prior_pd = pd.prose_definition_report(session)
    prior_nc_stored = nc.current()
    prior_pd_stored = pd.current()
    prior = prior_pd.get("prior_benchmark") or {}
    l6 = (
        prior_pd.get("held") == prior_pd.get("of") == 6
        and prior_pd.get("marks_missed") == []
        and prior.get("held") == prior.get("of") == 8
        and prior.get("marks_missed") == []
        and prior.get("stored_current") is True
        and prior_pd_stored is not None
        and prior_pd_stored.get("held") == 6
        and prior_nc_stored is not None
        and prior_nc_stored.get("held") == 8)

    marks = {"L1": l1, "L2": l2, "L3": l3, "L4": l4, "L5": l5, "L6": l6}
    met = [mark for mark in T.MARKS if marks[mark]]
    missed = [mark for mark in T.MARKS if not marks[mark]]
    sources = {
        "prose_canonical": pd.source_digest(),
        "prose_bullet": bullet_source_digest(),
        "yaml": yaml_source_digest(),
    }
    return {
        "phase": T.PHASE,
        "marks_declared": list(T.MARKS),
        "marks": marks,
        "marks_met": met,
        "marks_missed": missed,
        "held": len(met),
        "of": len(T.MARKS),
        "language": {
            "prose": {
                "source": T.BULLET_SOURCE,
                "counts": {"prose": len(bullet_prose)},
                "terms": sorted(r.term for r in bullet_prose),
            },
            "yaml": {
                "study_glob": T.YAML_STUDY_GLOB,
                "witness_source": T.YAML_WITNESS,
                "counts": {"studies": len(studies),
                           "witness": len(witness),
                           "yaml": len(yaml_records)},
                "witness": (
                    [{"term": r.term, "source": r.source,
                      "address": r.facet("address"),
                      "pattern": r.facet("pattern"),
                      "n": r.facet("n"), "side": r.facet("side"),
                      "squares": r.facet("squares")}
                     for r in witness]),
                "fresh_records": len(fresh),
            },
            "minima": dict(T.LANGUAGE_MINIMUMS),
            "study_minimum": T.STUDY_MINIMUM,
            "counts": {"prose": len(prose),
                       "yaml": len(yaml_records)},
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
        "prior_studies": {
            "phase_302": {
                "held": prior.get("held"), "of": prior.get("of"),
                "marks_missed": prior.get("marks_missed"),
                "stored_current": prior.get("stored_current"),
            },
            "phase_303": {
                "held": prior_pd.get("held"), "of": prior_pd.get("of"),
                "marks_missed": prior_pd.get("marks_missed"),
                "stored_current": prior_pd_stored is not None,
            },
        },
        "float_sites": dict(float_sites),
        "sources": sources,
        "module_digest": module_digest(),
    }


def measure() -> Dict[str, object]:
    return language_report()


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
    from . import nl_composition as nc
    from . import prose_definitions as pd
    stored = measurements()
    live_module = module_digest()
    live_sources = {
        "prose_canonical": pd.source_digest(),
        "prose_bullet": bullet_source_digest(),
        "yaml": yaml_source_digest(),
    }
    fresh = stored is not None and stored.get("module_digest") == live_module
    same_sources = stored is not None and stored.get("sources") == live_sources
    prior_fresh = {
        "phase_302": bool(nc.state()["fresh"]),
        "phase_303": bool(pd.state()["fresh"]),
    }
    if stored is None:
        return {"present": False, "fresh": False,
                "live_module_digest": live_module,
                "stored_module_digest": None,
                "live_sources": live_sources, "stored_sources": None,
                "prior_studies_fresh": prior_fresh,
                "verdict": "absent"}
    is_fresh = bool(fresh and same_sources and all(prior_fresh.values()))
    return {
        "present": True, "fresh": is_fresh,
        "live_module_digest": live_module,
        "stored_module_digest": stored.get("module_digest"),
        "live_sources": live_sources,
        "stored_sources": stored.get("sources"),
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
