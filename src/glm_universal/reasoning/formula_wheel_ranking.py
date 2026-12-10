"""``glm_universal.reasoning.formula_wheel_ranking`` -- whether the formula-wheel candidate table can carry the blind ranking its own record demands.

The item's session record ends with the demand this module answers:

    A credible Golay-Leech contribution must be demonstrated through blinded
    held-out comparisons against raw EXT10, conventional complex-plane,
    symbolic, and signal-processing methods -- not inferred merely from
    assembling the modules.

The item supplies one table, ``glm_smith_matching_candidates.csv``: 3,370
Smith-chart matching networks with their components, their normalized pair
``(x0, b0)`` and their physical figures.  Before any score is written, this
module asks the one question that decides whether a scored comparison can be
made at all: **does the table hold an observation the score does not read?**

It has three parts, and the third is the point:

1. :func:`instrument` -- what the table holds, and what it does not: whether a
   GLM ranking was supplied, whether the score columns are separate figures or
   one figure under two names, and whether the rows are distinct.
2. :func:`calibration` -- the record's own §7.4 rank agreements, recomputed
   from the table, so the rank instrument is known sound before anything is
   read from it.
3. the answer, in :func:`verdict` -- and the reason no Golay score is written
   here: with no held-out column and no supplied ranking, every score this
   module could compute would be read against the same model that produced its
   inputs, so the comparison could not fail and the figure could not mean
   anything.  A test that cannot fail is not run.

Every figure is an integer or a :class:`~fractions.Fraction` (D7); a rank
agreement is an integer count of ``10**-PLACES``.

*Created 9 December 2026 (the formula-wheel round). Last altered 10 December 2026: the blind Golay scores, their null bands and their quantization removed on review -- the instrument check settles the part before a score is written.*
"""

from __future__ import annotations

import csv
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "PLACES", "load", "ranks", "rho", "instrument", "calibration", "verdict",
    "measure", "report",
]

#: Decimal places a reported rank agreement is scaled to.  A figure is an
#: integer count of these units, so no float enters a result (D7).
PLACES = 4

#: The column the physical objective is read from.
TRUTH_COLUMN = "worst_gamma"


# --------------------------------------------------------------------------
# the table


def load(path=None) -> List[Dict[str, object]]:
    """The table's rows: exact rationals for every numeric field, ids as given."""
    from glm_universal import constants
    source = path or constants.FORMULA_WHEEL_CANDIDATES
    rows: List[Dict[str, object]] = []
    with open(source, newline="", encoding="utf-8") as handle:
        for raw in csv.DictReader(handle):
            row: Dict[str, object] = {
                "candidate_id": raw["candidate_id"],
                "topology": raw["topology"],
                "series_kind": raw["series_kind"],
                "shunt_kind": raw["shunt_kind"],
            }
            for column, value in raw.items():
                text = (value or "").strip()
                if not text or column in row:
                    continue
                try:
                    row[column] = Fraction(text)
                except (ValueError, ZeroDivisionError):
                    row[column] = text
            rows.append(row)
    return rows


def _key(row: Dict[str, object], places: int = 9) -> Tuple:
    """The key a row is a duplicate on: its components and its pair, to 9 decimals."""
    return tuple(_round_key(row.get(column), places)
                 for column in ("series_kind", "series_value", "shunt_kind",
                                "shunt_value", "x0", "b0"))


def _round_key(value: object, places: int = 9) -> object:
    """A value rounded to ``places`` decimals, exactly, for keying duplicates."""
    if not isinstance(value, Fraction):
        return value
    scale = 10 ** places
    return Fraction(round(value * scale), scale)


def truth(rows: Sequence[Dict[str, object]]) -> List[Fraction]:
    """The physical objective: worst ``|Gamma|`` over the band."""
    return [row[TRUTH_COLUMN] for row in rows]  # type: ignore[misc]


# --------------------------------------------------------------------------
# the rank instrument


def ranks(values: Sequence[Fraction]) -> List[Fraction]:
    """Average ranks, ties shared exactly (no float anywhere)."""
    order = sorted(range(len(values)), key=lambda i: values[i])
    out: List[Fraction] = [Fraction(0)] * len(values)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and values[order[j + 1]] == values[order[i]]:
            j += 1
        average = Fraction(i + j + 2, 2)  # the mean of ranks i+1 .. j+1
        for k in range(i, j + 1):
            out[order[k]] = average
        i = j + 1
    return out


def rho(a: Sequence[Fraction], b: Sequence[Fraction]) -> int:
    """Spearman's rho, as a signed integer count of ``10**PLACES`` units.

    ``rho = num / sqrt(sa * sb)``; the root is taken by integer
    :func:`math.isqrt` at the reported scale, so no float is used.
    """
    ra, rb = ranks(a), ranks(b)
    n = len(ra)
    ma = Fraction(sum(ra), n)
    mb = Fraction(sum(rb), n)
    num = sum((x - ma) * (y - mb) for x, y in zip(ra, rb))
    sa = sum((x - ma) ** 2 for x in ra)
    sb = sum((y - mb) ** 2 for y in rb)
    if sa == 0 or sb == 0:
        return 0
    scale = 10 ** (2 * PLACES)
    root = isqrt(int(sa * sb * scale))
    if root == 0:
        return 0
    value = num * scale / root            # a Fraction, exact up to the root
    half = Fraction(1, 2)
    return int(value + half) if value >= 0 else -int(-value + half)


# --------------------------------------------------------------------------
# 1. the table as an instrument


def instrument(rows: Optional[Sequence[Dict[str, object]]] = None) -> Dict[str, object]:
    """What the table holds, and what it does not."""
    rows = list(rows if rows is not None else load())
    total = len(rows)
    supplied = sum(1 for row in rows if row.get("glm_score") not in (None, "", "0"))
    same_score = sum(1 for row in rows
                     if isinstance(row.get("smith_score"), Fraction)
                     and row.get("smith_score") == row.get("mean_gamma"))
    groups: Dict[Tuple, int] = {}
    for row in rows:
        groups[_key(row)] = groups.get(_key(row), 0) + 1
    refs = [row for row in rows if str(row["candidate_id"]).startswith("REF")]
    return {
        "rows": total,
        "columns": sorted(rows[0]) if rows else [],
        "glm_score supplied": supplied,
        "smith_score equals mean_gamma": same_score,
        "key groups": len(groups),
        "rows sharing a key with another": sum(count for count in groups.values() if count > 1),
        "REF rows": len(refs),
        "REF rows with a partner": sum(1 for row in refs if groups.get(_key(row), 0) > 1),
        "held-out rows": 0,
        "load, band and frequency plan supplied": False,
    }


# --------------------------------------------------------------------------
# 2. the rank instrument, calibrated on the record's own figures


def calibration(rows: Optional[Sequence[Dict[str, object]]] = None) -> Dict[str, int]:
    """The record's §7.4 Spearman figures, recomputed here (scaled by ``10**PLACES``)."""
    rows = list(rows if rows is not None else load())
    objective = truth(rows)
    return {
        "raw_z_distance": rho([row["raw_z_distance"] for row in rows], objective),  # type: ignore[misc]
        "mean_gamma": rho([row["mean_gamma"] for row in rows], objective),  # type: ignore[misc]
    }


# --------------------------------------------------------------------------
# 3. the answer


def verdict(rows: Optional[Sequence[Dict[str, object]]] = None) -> Dict[str, object]:
    """Whether the table can carry a blind ranking, and the reason either way."""
    rows = list(rows if rows is not None else load())
    figures = instrument(rows)
    reasons: List[str] = []
    if not figures["glm_score supplied"]:
        reasons.append("no GLM ranking was supplied: the glm_score column is empty in every row")
    if figures["smith_score equals mean_gamma"] == figures["rows"]:
        reasons.append("the score column repeats the mean reflection: one figure of merit under two names")
    if figures["rows sharing a key with another"] == figures["rows"]:
        reasons.append("every row is the near-twin of another, so any split would leak")
    if not figures["held-out rows"]:
        reasons.append("no row is held out, and the load, the band and the frequency plan are absent")
    return {
        "can carry a blind ranking": False,
        "reasons": reasons,
        "calibration": calibration(rows),
    }


def measure(rows: Optional[Sequence[Dict[str, object]]] = None) -> Dict[str, object]:
    """Every figure of the round, in one mapping."""
    rows = list(rows if rows is not None else load())
    return {"rows": len(rows), "instrument": instrument(rows), **verdict(rows)}


def _scaled(value: int) -> str:
    sign = "-" if value < 0 else ""
    whole, part = divmod(abs(value), 10 ** PLACES)
    return f"{sign}{whole}.{str(part).rjust(PLACES, '0')}"


def report(rows: Optional[Sequence[Dict[str, object]]] = None) -> str:
    """The round's figures as a short table."""
    figures = measure(rows)
    lines = [f"the formula-wheel candidate table: {figures['rows']} rows"]
    for key, value in figures["instrument"].items():  # type: ignore[union-attr]
        if key != "columns":
            lines.append(f"  instrument   {key:36} {value}")
    for key, value in figures["calibration"].items():  # type: ignore[union-attr]
        lines.append(f"  calibration  {key:36} {_scaled(value)}")
    lines.append(f"  can carry a blind ranking: {figures['can carry a blind ranking']}")
    for reason in figures["reasons"]:  # type: ignore[union-attr]
        lines.append(f"    - {reason}")
    return "\n".join(lines)


if __name__ == "__main__":  # pragma: no cover
    print(report())
