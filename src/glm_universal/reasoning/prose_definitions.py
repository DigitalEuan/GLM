"""``glm_universal.reasoning.prose_definitions`` -- definitions read from prose.

*Created 16 December 2026 (Phase 303; pre-registered in
``reasoning/prose_definition_tasks.py`` and ``studies/PROSE_DEFINITIONS_STUDY.md``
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

*Last altered 16 December 2026 (Phase 306: the Phase 303 prose list is scoped
to the records its own extractor returns, so later code-block records from the
same canonical source leave the P1/P2 baseline intact).*

*Last altered 16 December 2026 (Phase 306: the module digest also covers the
code-block reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 305: the module digest also covers the
prose-shape reader and its declared tasks; the stored measurement is re-taken
with the new prose records and this round's study manifest).*

*Last altered 16 December 2026 (Phase 304: this study's report is scoped to
its own declared source and excludes YAML records from the structured total,
so the 6 of 6 marks stay true while later language sources join the harvest).*

*Last altered 16 December 2026 (the structured-count check maps raw count keys
to the declared display names before the stored measurement).*

Phase 302 harvested structured registers, units, laws, forms, facts, measure
words and derivations.  This module adds the missing source class: prose
definitions in a declared document.  One declared supplied document is read
with the corpus reader, so every record has the corpus address of its sentence;
two definition shapes are harvested:

* explicit labels ``**Definition N (term).** ...`` -- the label names the term,
  and the defining sentences of its paragraph carry the gloss;
* copula/opening definitions for a declared term list -- found by the reader's
  own :func:`glm_universal.knowledge.answer.match_pattern`.

The prose file is read as supplied and never written.  The live source check
rebuilds every prose record from that file, and the stored measurement carries
both the file's digest and the module digest so a stale reading is named.
Exact and float-free (D7).
"""

from __future__ import annotations

# Last altered 25 December 2026 (repository check: declares the module's
# command in RETAKE so the cache census no longer reports it without one).
#: The command that re-takes this cache.  It is a module CLI rather than a
#: ``tools`` sub-command; the cache census reads this name.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "prose_definitions")

import json
import re
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import constants, integrity
from ..knowledge import answer as kanswer
from ..knowledge import reader as kreader
from . import prose_definition_tasks as T

__all__ = [
    "LABEL_PATTERN", "DATA_PATH", "source_path", "source_digest",
    "extract_records", "prose_definition_report", "measure",
    "write_measurements", "measurements", "state", "current", "module_digest",
]

#: The explicit definition label shape of the declared source.
LABEL_PATTERN = re.compile(
    r"^\s*\*\*Definition\s+(?P<number>\d+)\s*\((?P<term>[^)]+)\)\.\*\*\s*"
    r"(?P<body>.*)$",
    re.S,
)

DATA_PATH = Path(__file__).resolve().parent / "_data" / "prose_definitions_study.json"

_SOURCES: Tuple[str, ...] = (
    "reasoning/prose_definitions.py",
    "reasoning/prose_definition_tasks.py",
    "reasoning/definition_harvest.py",
    "reasoning/nl_composition.py",
    "reasoning/nl_composition_tasks.py",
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
    "knowledge/reader.py",
    "knowledge/answer.py",
    "runtime/router.py",
)


def source_path() -> Path:
    """The declared prose source, relative to the repository root."""
    return constants.REPOSITORY_ROOT / T.SOURCE


def source_digest() -> str:
    """The SHA-256 of the declared prose source, or ``""`` when absent."""
    path = source_path()
    if not path.is_file():
        return ""
    return integrity.sha256_hex(path.read_bytes())


def _normalise(term: str) -> str:
    from .definition_harvest import normalise_term
    return normalise_term(term)


def _one_line(text: str) -> str:
    return kanswer.one_line(text)


def _record(term: str, gloss: str, address: str, pattern: str) -> Dict[str, str]:
    return {
        "term": _normalise(term),
        "gloss": _one_line(gloss),
        "says": f"{_normalise(term)}: {_one_line(gloss)}",
        "address": address,
        "pattern": pattern,
        "source": f"prose:{address}",
    }


def _labelled(doc: kreader.Document) -> Dict[str, Dict[str, str]]:
    found: Dict[str, Dict[str, str]] = {}
    for para in doc.paragraphs:
        sentences = para.sentences
        for i, sentence in enumerate(sentences):
            match = LABEL_PATTERN.match(sentence.text)
            if match is None:
                continue
            parts = [match.group("body")]
            for later in sentences[i + 1:]:
                if len(later.tokens) >= 4:
                    parts.append(later.text)
            gloss = " ".join(parts)
            term = _normalise(match.group("term"))
            if term and term not in found:
                found[term] = _record(
                    term, gloss, sentence.address,
                    f"label:Definition {match.group('number')}")
    return found


def _copula(doc: kreader.Document, term: str) -> Optional[Dict[str, str]]:
    tokens = kanswer.tokens_of(term)
    best: Optional[Tuple[int, int, kreader.Sentence, Tuple[str, int]]] = None
    for index, sentence in enumerate(doc.sentences):
        hit = kanswer.match_pattern(sentence, tokens)
        if hit is None:
            continue
        candidate = (hit[1], index, sentence, hit)
        if best is None or candidate[:2] < best[:2]:
            best = candidate
    if best is None:
        return None
    _strength, _index, sentence, hit = best
    return _record(term, sentence.text, sentence.address, hit[0])


def extract_records() -> Tuple[Dict[str, str], ...]:
    """The prose definitions of the declared source, live from disk."""
    path = source_path()
    if not path.is_file():
        return ()
    doc = kreader.read_bytes(T.SOURCE, path.read_bytes())
    if doc is None:
        return ()
    labelled = _labelled(doc)
    rows: List[Dict[str, str]] = []
    used = set()
    for term in T.TERMS:
        key = _normalise(term)
        if key in labelled:
            rows.append(labelled[key])
            used.add(key)
        elif term in T.COPULA_TERMS:
            found = _copula(doc, term)
            if found is not None:
                rows.append(found)
                used.add(key)
    for key in sorted(set(labelled) - used):
        rows.append(labelled[key])
    return tuple(rows)


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def _has(text: str, fragment: str) -> bool:
    if any(ch.isupper() for ch in fragment):
        return fragment in text
    return fragment.lower() in text.lower()


def _group(session, rows, expected_ok: bool,
           marker: str = "") -> List[Dict[str, Any]]:
    from ..runtime import router
    out: List[Dict[str, Any]] = []
    for row in rows:
        rid, question = row[0], row[1]
        if expected_ok:
            fragments = (row[2],) if isinstance(row[2], str) else tuple(row[2])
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


def prose_definition_report(session=None) -> Dict[str, object]:
    """The declared prose harvest, its compositions and the six marks."""
    from . import definition_harvest as dh
    from . import exactness
    from . import nl_composition as nc
    from . import nl_composition_tasks as nt
    if session is None:
        from ..runtime.session import GeometricSession
        session = GeometricSession()
    h = dh.harvest()
    verification = dh.verify_harvest(h)
    fresh = extract_records()
    fresh_by_source = {r["source"]: r for r in fresh}
    prose = [r for r in h.all_records()
             if r.kind == "prose" and r.source.startswith("prose:" + T.SOURCE)
             and r.source in fresh_by_source]
    prose_terms = sorted(r.term for r in prose)
    p1 = (
        all(term in prose_terms for term in T.TERMS)
        and len(prose) >= T.PROSE_MINIMUMS["prose"]
        and all(r.complete and r.facet("gloss") and r.facet("address")
                and r.facet("pattern") and r.source.startswith("prose:")
                and r.ref == r.facet("address") for r in prose)
    )
    live_ok = bool(verification["ok"]) and (
        verification["checked"] == verification["records_total"]
        == verification["fresh_total"])
    for record in prose:
        got = fresh_by_source.get(record.source)
        if got is None or got["term"] != record.term or \
                got["gloss"] != record.facet("gloss") or \
                got["says"] != record.says or \
                got["pattern"] != record.facet("pattern"):
            live_ok = False
            break
    p2 = live_ok and len(fresh) == len(prose)

    dialogue_rows = _group(session, T.DIALOGUES, True)
    refusal_rows = _group(session, T.REFUSAL_CONTROLS, False)
    old_rows = _group(session, T.OLD_CONTROLS, True)
    p3 = all(row["passed"] for row in dialogue_rows)

    structured = [r for r in h.all_records()
                  if r.kind not in ("prose", "yaml")]
    raw_counts: Dict[str, int] = {}
    for record in structured:
        key = record.register if record.register else record.kind
        raw_counts[key] = raw_counts.get(key, 0) + 1
    structured_counts = {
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
    expected_counts = {k: v for k, v in nt.HARVEST_MINIMUMS.items()
                       if k not in ("prose", "yaml")}
    structured_ok = (len(structured) == T.STRUCTURED_TOTAL
                     and structured_counts == expected_counts)
    p4 = structured_ok and all(row["passed"] for row in old_rows)

    float_sites = exactness.module_float_sites(Path(__file__))
    float_sites.update(exactness.module_float_sites(Path(T.__file__)))
    p5 = float_sites == {}

    prior_report = nc.nl_composition_report(session)
    prior_stored = nc.current()
    p6 = (
        prior_report["held"] == prior_report["of"] == 8
        and prior_report["marks_missed"] == []
        and prior_stored is not None
        and prior_stored.get("held") == 8
        and prior_stored.get("of") == 8
    )

    marks = {"P1": p1, "P2": p2, "P3": p3, "P4": p4, "P5": p5, "P6": p6}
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
        "prose": {
            "source": T.SOURCE,
            "source_digest": source_digest(),
            "counts": {"prose": len(prose)},
            "minima": dict(T.PROSE_MINIMUMS),
            "terms": prose_terms,
            "records": [
                {"term": r.term, "source": r.source,
                 "address": r.facet("address"), "pattern": r.facet("pattern"),
                 "gloss": r.facet("gloss")}
                for r in sorted(prose, key=lambda x: x.term)
            ],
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
        "prior_benchmark": {
            "held": prior_report["held"],
            "of": prior_report["of"],
            "marks_missed": prior_report["marks_missed"],
            "stored_current": prior_stored is not None,
        },
        "float_sites": dict(float_sites),
        "module_digest": module_digest(),
    }


def measure() -> Dict[str, object]:
    return prose_definition_report()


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
    stored = measurements()
    live_module = module_digest()
    live_source = source_digest()
    if stored is None:
        return {"present": False, "fresh": False,
                "live_module_digest": live_module,
                "stored_module_digest": None,
                "live_source_digest": live_source,
                "stored_source_digest": None, "verdict": "absent"}
    same_module = stored.get("module_digest") == live_module
    same_source = ((stored.get("prose") or {}).get("source_digest")
                   == live_source)
    return {
        "present": True, "fresh": same_module and same_source,
        "live_module_digest": live_module,
        "stored_module_digest": stored.get("module_digest"),
        "live_source_digest": live_source,
        "stored_source_digest": (stored.get("prose") or {}).get("source_digest"),
        "verdict": "fresh" if same_module and same_source else "stale",
    }


def current() -> Optional[Dict[str, object]]:
    stored = measurements()
    if stored is None or not state()["fresh"]:
        return None
    return stored


if __name__ == "__main__":          # pragma: no cover
    print(f"wrote {write_measurements()}")
