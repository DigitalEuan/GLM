"""``glm_universal.knowledge.definition_grade`` -- the measurement of Phase 208.

``studies/DEFINITION_GRADE_STUDY.md``: a definition's grade that predicts
whether the answer agrees with a gloss held out of the corpus.

* **The measure** (§1) is Phase 155's, unchanged: Appendix E's 27 entries, the
  hold-out of every sentence holding a gloss, agreement at two shared content
  words, and the first answer of ``define`` under the context ranking.
* **The score** (§2), declared before any answer of this round was read: one
  point each for ``strongest`` (pattern strength 0), ``written`` (a ``tier-0``
  or ``state document`` source), ``two`` (context support at least 2) and
  ``half`` (context support at least 6), so 0 to 4.  Bands: 0-1, 2, 3-4.
* **The marks** (§3): G1 a 25-point separation between the top and bottom
  bands; G2 two thirds agreement in the top band; G3 a strict order across the
  three bands; G4 the score and its four parts on every answered term; G5 the
  corpus-order control, whose own separation must stay at or below 10 points.

Nothing here writes: the stored measurement (``_data/definition_grade.json``)
is written only by ``tools definition-grade --write``.

*Created 12 December 2026 (the definition-grade round, from
studies/DEFINITION_GRADE_STUDY.md §§1-3 and the machinery of
knowledge/glossary.py and knowledge/confidence_curve.py).*
"""
from __future__ import annotations

import json
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import integrity
from . import glossary as gl
from . import model as mdl

__all__ = [
    "DATA_PATH", "_SOURCES", "PARTS", "BANDS", "SCORE_PARTS", "parts_of",
    "score_of", "band_of", "measure", "write_measurements", "measurements",
    "state", "current", "module_digest", "definition_grade_report",
]

_HERE = Path(__file__).resolve().parent
DATA_PATH = _HERE / "_data" / "definition_grade.json"

#: The four parts of §2, in the order the score adds them.
PARTS: Tuple[str, ...] = ("strongest", "written", "two", "half")

#: The bands of §2, as (name, lowest score).
BANDS: Tuple[Tuple[str, int], ...] = (("low", 0), ("middle", 2), ("top", 3))

#: The written tier of ``answer.source_of``: the sources a reader should trust
#: before a docstring, an archive copy or a data file.
WRITTEN_SOURCES: Tuple[str, ...] = ("tier-0", "state document")

#: The support a part asks for (§2): two context words, and half of twelve.
SUPPORT_TWO = 2
SUPPORT_HALF = 6

#: The marks' bars (§3), as fractions of the band.
SEPARATION = Fraction(25, 100)
TOP_RATE = Fraction(2, 3)
CONTROL_GAP = Fraction(10, 100)
BAND_FLOOR = 3

_SOURCES: Tuple[str, ...] = (
    "knowledge/definition_grade.py",
    "knowledge/answer.py",
    "knowledge/glossary.py",
    "knowledge/model.py",
    "knowledge/reader.py",
)

_cache: Optional[Dict[str, object]] = None


def _ratio(a: int, b: int) -> Fraction:
    return Fraction(a, b) if b else Fraction(0)


def parts_of(quality: Mapping[str, Any]) -> Dict[str, bool]:
    """The four parts of §2, read off an answer's own description."""
    strength = int(quality.get("strength", 99))
    source = str(quality.get("source", ""))
    support = int(quality.get("support", 0))
    return {"strongest": strength == 0,
            "written": source in WRITTEN_SOURCES,
            "two": support >= SUPPORT_TWO,
            "half": support >= SUPPORT_HALF}


def score_of(quality: Mapping[str, Any]) -> int:
    """The score: one point per satisfied part, 0 to 4."""
    return sum(1 for value in parts_of(quality).values() if value)


def band_of(score: int) -> str:
    """The band a score falls in: ``low`` (0-1), ``middle`` (2) or ``top`` (3-4)."""
    name = "low"
    for label, lowest in BANDS:
        if score >= lowest:
            name = label
    return name


# ---------------------------------------------------------------------------
#  The measurement
# ---------------------------------------------------------------------------

def _bands(rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """Agreement by band, with the counts the marks read."""
    out: Dict[str, Any] = {}
    for label, _ in BANDS:
        rows_in = [r for r in rows if r["band"] == label]
        agree = sum(1 for r in rows_in if r["agrees"])
        out[label] = {"terms": len(rows_in), "agree": agree,
                      "rate": _ratio(agree, len(rows_in))}
    return out


def _control_bands(rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    """The same three bands cut by the answer's address: the order control."""
    ordered = sorted(rows, key=lambda r: str(r["address"]))
    third = max(1, len(ordered) // 3) if ordered else 0
    cut = {"low": ordered[:third], "middle": ordered[third:2 * third],
           "top": ordered[2 * third:]}
    out: Dict[str, Any] = {}
    for label in ("low", "middle", "top"):
        rows_in = cut[label]
        agree = sum(1 for r in rows_in if r["agrees"])
        out[label] = {"terms": len(rows_in), "agree": agree,
                      "rate": _ratio(agree, len(rows_in))}
    return out


def _marks(scored: Mapping[str, Any]) -> Dict[str, bool]:
    bands, control = scored["bands"], scored["control"]
    top, middle, low = bands["top"], bands["middle"], bands["low"]
    separation = top["rate"] - low["rate"]
    return {
        "G1": top["terms"] >= BAND_FLOOR and low["terms"] >= BAND_FLOOR
              and separation >= SEPARATION,
        "G2": top["terms"] >= BAND_FLOOR and top["rate"] >= TOP_RATE,
        "G3": min(top["terms"], middle["terms"], low["terms"]) >= BAND_FLOOR
              and top["rate"] > middle["rate"] > low["rate"],
        "G4": scored["answered"] == scored["described"] > 0,
        "G5": control["top"]["rate"] - control["low"]["rate"] <= CONTROL_GAP,
    }


def measure(knowledge: Any = None) -> Dict[str, Any]:
    """Take the measurement from the corpus as it now is (§1-§3)."""
    knowledge = mdl.load() if knowledge is None else knowledge
    held = gl.hold_out(knowledge)
    graded = gl.grade_definitions(held, "context")
    rows: List[Dict[str, Any]] = []
    answered = described = 0
    for row in graded["rows"]:
        if not row.get("answered"):
            continue
        answered += 1
        quality = row["quality"]
        parts = parts_of(quality)
        if all(isinstance(v, bool) for v in parts.values()) and len(parts) == len(PARTS):
            described += 1
        score = sum(1 for v in parts.values() if v)
        rows.append({"term": row["term"], "address": row["address"],
                     "score": score, "band": band_of(score), "parts": parts,
                     "strength": quality["strength"], "source": quality["source"],
                     "support": quality["support"], "agrees": bool(row["agrees"]),
                     "grade": row["grade"]})
    scored: Dict[str, Any] = {"terms": graded["terms"], "answered": answered,
                              "described": described, "rows": rows}
    scored["bands"] = _bands(rows)
    scored["control"] = _control_bands(rows)
    scored["refused"] = [{"term": r["term"], "refusal": r.get("refusal", "")}
                         for r in graded["rows"] if not r.get("answered")]
    marks = _marks(scored)
    # The grade Phase 168 measured, on the same terms, for the comparison G3
    # makes in prose: strong is strength at most 2 and support at least 2.
    strong = [r for r in rows if r["strength"] <= 2 and r["support"] >= 2]
    weak = [r for r in rows if not (r["strength"] <= 2 and r["support"] >= 2)]
    scored["two_way"] = {
        "strong": {"terms": len(strong),
                   "agree": sum(1 for r in strong if r["agrees"]),
                   "rate": _ratio(sum(1 for r in strong if r["agrees"]), len(strong))},
        "weak": {"terms": len(weak),
                 "agree": sum(1 for r in weak if r["agrees"]),
                 "rate": _ratio(sum(1 for r in weak if r["agrees"]), len(weak))},
    }
    scored["marks"] = marks
    scored["met"] = sum(1 for v in marks.values() if v)
    scored["taken"] = len(marks)
    return scored


# ---------------------------------------------------------------------------
#  The stored measurement (written only by ``tools definition-grade --write``)
# ---------------------------------------------------------------------------

def _plain(x: Any) -> Any:
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {k: _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def module_digest() -> str:
    root = _HERE.parent
    return integrity.tree_digest([root / n for n in sorted(set(_SOURCES))], root)


def write_measurements(path: Optional[Path] = None) -> Path:
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    report = measure()
    report["source_digest"] = module_digest()
    out.write_text(json.dumps(_plain(report), indent=1, sort_keys=True,
                              ensure_ascii=False) + "\n", encoding="utf-8")
    global _cache
    _cache = None
    return out


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    try:
        _cache = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        _cache = None
    return _cache


def state() -> Dict[str, object]:
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    stored_digest = stored.get("source_digest")
    return {"present": True, "fresh": stored_digest == live,
            "verdict": "current" if stored_digest == live else "stale",
            "live_digest": live, "stored_digest": stored_digest}


def current() -> Optional[Dict[str, object]]:
    if state()["fresh"]:
        return measurements()
    return None


def definition_grade_report() -> Dict[str, object]:
    """If fresh: the stored measurement with ``available=True``.  Else: why not."""
    stored = current()
    if stored is not None:
        out = dict(stored)
        out["available"] = True
        return out
    verdict = state()["verdict"]
    return {"available": False, "verdict": verdict,
            "reason": (f"the stored measurement is {verdict}; re-take it with "
                       f"python3 -m glm_universal.tools definition-grade --write")}
