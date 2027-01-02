"""``glm_universal.knowledge.definition_grade_two`` -- the second
definition-grade score (Phase 608, ``DEFINITION_GRADE_TWO_STUDY.md``).

The Phase 208 equal-weight score could not reach its top band: its four
parts never all fired on the 22 answered terms.  This module declares a
0-4 score built from the answer's own description:

* **two-way base**: 2 points when pattern strength is at most 2 and context
  support is at least 2 (the conjoined strong grade of Phase 168);
* **stronger pattern**: 1 point when pattern strength is at most 1;
* **written source**: 1 point when the source is the written tier.

The bands are low 0-1, middle 2 and top 3-4.  The marks H1-H5 mirror the
bars of Phase 208.  The measure is the same 22 rows of the fresh stored
measurement in ``knowledge/_data/definition_grade.json``; no file is written
and no fresh answer is asked.

Exact and float-free (D7).

*Created 2 January 2027 (Phase 608).*
"""
from __future__ import annotations

from fractions import Fraction
from typing import Any, Dict, List, Mapping, Sequence, Tuple

from . import definition_grade as dg

__all__ = [
    "STRONG_STRENGTH", "STRONG_SUPPORT", "STRONGER_STRENGTH", "BASE_POINTS",
    "PARTS", "BANDS", "parts_of", "score_of", "band_of", "measure", "marks",
    "definition_grade_two_report",
]

#: The declared thresholds and points of §2.
STRONG_STRENGTH = 2
STRONG_SUPPORT = 2
STRONGER_STRENGTH = 1
BASE_POINTS = 2

#: The three parts, in score order.
PARTS: Tuple[str, ...] = ("base", "stronger", "written")

#: The bands, as (name, lowest score).
BANDS: Tuple[Tuple[str, int], ...] = (
    ("low", 0), ("middle", 2), ("top", 3))

_cache: Dict[str, Any] | None = None


def _ratio(a: int, b: int) -> Fraction:
    return Fraction(a, b) if b else Fraction(0)


def parts_of(quality: Mapping[str, Any]) -> Dict[str, bool]:
    """The three declared parts, read off an answer's own description."""
    strength = int(quality.get("strength", 99))
    source = str(quality.get("source", ""))
    support = int(quality.get("support", 0))
    return {
        "base": strength <= STRONG_STRENGTH and support >= STRONG_SUPPORT,
        "stronger": strength <= STRONGER_STRENGTH,
        "written": source in dg.WRITTEN_SOURCES,
    }


def score_of(quality: Mapping[str, Any]) -> int:
    """The score 0-4: 2 for the two-way base and 1 for each extra part."""
    parts = parts_of(quality)
    return (BASE_POINTS * int(parts["base"]) + int(parts["stronger"])
            + int(parts["written"]))


def band_of(score: int) -> str:
    """The band a score falls in: low 0-1, middle 2 or top 3-4."""
    name = "low"
    for label, lowest in BANDS:
        if score >= lowest:
            name = label
    return name


def _bands(rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for label, _ in BANDS:
        rows_in = [r for r in rows if r["band"] == label]
        agree = sum(1 for r in rows_in if r["agrees"])
        out[label] = {"terms": len(rows_in), "agree": agree,
                      "rate": _ratio(agree, len(rows_in))}
    return out


def _control_bands(rows: Sequence[Mapping[str, Any]]) -> Dict[str, Any]:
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
        "H1": top["terms"] >= dg.BAND_FLOOR and low["terms"] >= dg.BAND_FLOOR
              and separation >= dg.SEPARATION,
        "H2": top["terms"] >= dg.BAND_FLOOR and top["rate"] >= dg.TOP_RATE,
        "H3": min(top["terms"], middle["terms"], low["terms"]) >= dg.BAND_FLOOR
              and top["rate"] > middle["rate"] > low["rate"],
        "H4": scored["answered"] == scored["described"] > 0,
        "H5": control["top"]["rate"] - control["low"]["rate"] <= dg.CONTROL_GAP,
    }


def measure() -> Dict[str, Any]:
    """Score the current fresh stored rows of Phase 208; no file is written."""
    stored = dg.measurements()
    fresh = dg.state()["fresh"]
    if stored is None or not stored.get("rows"):
        return {"available": False, "fresh": bool(fresh),
                "reason": "the Phase 208 stored measurement is absent"}
    rows: List[Dict[str, Any]] = []
    described = 0
    for row in stored["rows"]:
        if not row.get("answered", True):
            continue
        quality = {"strength": row["strength"], "source": row["source"],
                   "support": row["support"]}
        parts = parts_of(quality)
        if all(isinstance(v, bool) for v in parts.values()) and len(parts) == len(PARTS):
            described += 1
        score = score_of(quality)
        rows.append({
            "term": row["term"], "address": row["address"], "score": score,
            "band": band_of(score), "parts": parts,
            "strength": row["strength"], "source": row["source"],
            "support": row["support"], "agrees": bool(row["agrees"]),
        })
    scored: Dict[str, Any] = {
        "available": True, "fresh": bool(fresh),
        "terms": stored.get("terms", len(rows)),
        "answered": len(rows), "described": described,
        "refused": list(stored.get("refused", [])),
        "source_digest": stored.get("source_digest"),
        "rows": rows,
    }
    scored["bands"] = _bands(rows)
    scored["control"] = _control_bands(rows)
    scored["score_counts"] = {
        str(score): sum(1 for r in rows if r["score"] == score)
        for score in range(5)
    }
    marks = _marks(scored)
    scored["marks"] = marks
    scored["met"] = sum(1 for v in marks.values() if v)
    scored["taken"] = len(marks)
    return scored


def marks(report: Mapping[str, Any]) -> Dict[str, bool]:
    return dict(report.get("marks", {}))


def definition_grade_two_report() -> Dict[str, Any]:
    """The live second score over the current stored Phase 208 rows."""
    global _cache
    if _cache is None:
        _cache = measure()
    return dict(_cache)
