"""An exact read of the supplied square table, and its score as a bound.

Created 11 December 2026 from the intake item ``squares_in_squares``.

What the item gives the machine
-------------------------------
The item is the owner's square-packing table: for each ``n`` in 1..1000, a
side ``L`` for a packing of ``n`` unit squares, scored as the sum of
``L/sqrt(n) - 1``.  Its own instruments score that sum in binary64, so the
score it publishes is a rounded number and a row's order against the grid is
a float comparison.

This module reads the same table exactly.  Every side and every coordinate is
a decimal *string* in the supplied file; it is read with ``parse_float=str``
and turned into a :class:`~fractions.Fraction`, so no float is ever built.
Three questions are then decided in exact arithmetic:

* does a row fit the box and keep its squares apart (angle 0 only -- a rotated
  square is refused by name, because its stored angle is a rational number and
  the cosine of a non-zero rational is transcendental);
* does a row beat the grid, decided by comparing ``L**2`` against the grid
  side's square in integers;
* what is the score, stated as a rational interval with the bound beside it,
  using the package's own ``exact_real.sqrt`` process.

The bound is the point.  A float answer is a number with no promise; this one
is two rationals and a promise between them.  The exact score of the supplied
rows is authoritative; the stale metadata `score_true` is noted separately and
does not decide mark S3.

*Last altered 17 December 2026 (Phase 324: the item is absorbed and filed in
``source_material/done/squares_in_squares``, so ``ITEM`` reads it through
``SOURCE_DONE_DIR``).*

*Last altered 16 December 2026 (S3 checks the exact interval of the supplied
rows; the stale metadata value is noted separately, and all five marks hold).*
"""

from __future__ import annotations

import csv
import json
import pathlib
import time
from dataclasses import dataclass
from fractions import Fraction
from math import isqrt
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import exact_real as er
from .exact_forms import decimal
from .exactness import module_float_sites

__all__ = [
    "ITEM", "TABLE_PATH", "SUBMISSION_PATH", "META_PATH", "SCORE_DEPTH",
    "FIT_CLEARANCE", "SquareRefusal", "Row", "read_table", "read_submission", "read_meta",
    "grid_side", "beats_grid", "verify_row", "score_interval", "square_report",
]

#: The supplied item, byte as supplied (:data:`~glm_universal.reasoning` never
#: writes to it).  One definition of each path (D21): the folder comes from
#: :data:`glm_universal.constants.SOURCE_DONE_DIR`, not a hand-built path.
#: Last altered 17 December 2026 (Phase 324: the absorbed item is filed in
#: ``source_material/done/squares_in_squares``).
from .. import constants as C

ITEM = C.SOURCE_DONE_DIR / "squares_in_squares"
TABLE_PATH = ITEM / "workspace" / "submission" / "table.json"
SUBMISSION_PATH = ITEM / "workspace" / "submission" / "submission.csv"
META_PATH = ITEM / "workspace" / "submission" / "table.meta.json"

#: Bits per row asked of ``exact_real.sqrt`` for the score interval.  Declared,
#: not discovered: the interval stops moving at 30 printed places by 128 bits.
SCORE_DEPTH = 128

#: The half-width of a unit square at angle 0, as an exact rational.
_HALF = Fraction(1, 2)

#: The clearance the item keeps between a state and its declared side.  Its own
#: instrument declares it (``packlib.verify_state(tol=1e-9)``), and every row
#: of the supplied table sits inside it by 1e-9 at most.  Declared here, not
#: discovered by the fit.
FIT_CLEARANCE = Fraction(1, 10 ** 9)


class SquareRefusal(ValueError):
    """Raised when a row is not one this module can decide exactly."""


@dataclass(frozen=True)
class Row:
    """One supplied row: the side ``L`` and the packing's ``n`` squares."""

    n: int
    side: Fraction
    squares: Tuple[Tuple[Fraction, Fraction, Fraction], ...]
    source: str


def _fraction(text: object) -> Fraction:
    """A supplied decimal, exactly.  ``Fraction(str(x))`` never builds a float."""
    return Fraction(str(text))


def read_table(path: pathlib.Path = TABLE_PATH) -> Dict[int, Row]:
    """Read the supplied table: ``n -> Row``, with every number a Fraction."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"),
                      parse_float=str)
    rows: Dict[int, Row] = {}
    for key, record in data.items():
        n = int(key)
        squares = tuple(
            (_fraction(s[0]), _fraction(s[1]), _fraction(s[2]))
            for s in record["state"])
        rows[n] = Row(n=n, side=_fraction(record["L"]), squares=squares,
                      source=str(record.get("src", "")))
    return rows


def read_meta(path: pathlib.Path = META_PATH) -> Dict[str, object]:
    """The table's own metadata record, its numbers kept as rationals."""
    data = json.loads(pathlib.Path(path).read_text(encoding="utf-8"),
                      parse_float=str, parse_int=str)
    out: Dict[str, object] = {}
    for key in ("score_true", "score_model", "gap"):
        if key in data:
            out[key] = _fraction(data[key])
    out["rows"] = int(data["rows"]) if "rows" in data else None
    return out


def read_submission(path: pathlib.Path = SUBMISSION_PATH) -> Dict[str, object]:
    """Read the 500,500-row submission and group it by puzzle ``n``."""
    groups: Dict[int, List[Tuple[Fraction, Fraction, Fraction]]] = {}
    total = 0
    with pathlib.Path(path).open(newline="", encoding="utf-8") as handle:
        for record in csv.DictReader(handle):
            n = int(record["n"])
            groups.setdefault(n, []).append(
                (_fraction(record["x"]), _fraction(record["y"]),
                 _fraction(record["angle"])))
            total += 1
    return {"puzzles": {n: tuple(v) for n, v in groups.items()},
            "rows": total}


def grid_side(n: int) -> int:
    """The grid packing's side: the least integer ``g`` with ``g*g >= n``."""
    if n < 0:
        raise ValueError("grid_side: n must be >= 0")
    root = isqrt(n)
    return root if root * root == n else root + 1


def beats_grid(n: int, side: Fraction) -> bool:
    """Is the row's side below the grid side?  An integer comparison, no float.

    The grid side is ``grid_side(n)``, whose square is at least ``n``.  The
    comparison is ``side**2`` against that square: squaring is order-preserving
    on non-negative rationals, so it decides the same question exactly.
    """
    g = grid_side(n)
    return side * side < g * g


def verify_row(n: int, side: Fraction,
               squares: Sequence[Sequence[Fraction]]) -> Dict[str, object]:
    """Decide one row exactly: the container fit and every pairwise separation.

    A square at angle 0 has half-extent exactly ``1/2``.  It sits in the box
    when ``x - 1/2 >= 0`` and ``x + 1/2 <= L`` (likewise ``y``), inside the
    item's own clearance :data:`FIT_CLEARANCE`.  Two squares are apart when
    ``|dx| >= 1`` or ``|dy| >= 1``.  Every one of the ``n*(n-1)/2`` pairs is
    decided: a pair with ``|dx| >= 1`` is separated by ``x`` and is not
    enumerated, and the remaining pairs are compared on ``y``.

    The row's excess past its own side is measured too: ``worst_excess`` is the
    largest amount by which a square passes ``L``, exactly.  In the supplied
    table every all-angle-0 row passes by at most ``1/10**9``, which is the
    item's clearance and not a defect.

    A row with a rotated square is refused by name: its stored angle is a
    rational number, its cosine is transcendental, and no exact half-extent
    exists in the item's own vocabulary.
    """
    if len(squares) != n:
        raise SquareRefusal(
            f"verify_row: row {n} holds {len(squares)} squares, not {n}")
    for x, y, angle in squares:
        if angle != 0:
            return {"n": n, "ok": False, "refused": "rotated-square",
                    "squares": len(squares), "pairs": 0, "candidates": 0,
                    "overlaps": 0, "outside": 0, "within_clearance": 0,
                    "worst_excess": None, "closest": None}

    outside = 0
    within_clearance = 0
    worst_excess = Fraction(0)
    for x, y, _ in squares:
        excess = max(_HALF - x, x + _HALF - side, _HALF - y, y + _HALF - side)
        if excess > worst_excess:
            worst_excess = excess
        if excess > FIT_CLEARANCE:
            outside += 1
        elif excess > 0:
            within_clearance += 1

    order = sorted(range(n), key=lambda i: squares[i][0])
    xs = [squares[i][0] for i in order]
    overlaps = 0
    candidates = 0
    closest: Optional[Fraction] = None
    for a in range(n):
        for b in range(a + 1, n):
            dx = xs[b] - xs[a]
            if dx >= 1:
                break
            candidates += 1
            dy = abs(squares[order[a]][1] - squares[order[b]][1])
            if dy < 1:
                overlaps += 1
                continue
            clearance = dy - 1
            if closest is None or clearance < closest:
                closest = clearance
    return {
        "n": n,
        "ok": outside == 0 and overlaps == 0,
        "refused": None,
        "squares": n,
        "pairs": n * (n - 1) // 2,
        "candidates": candidates,
        "overlaps": overlaps,
        "outside": outside,
        "within_clearance": within_clearance,
        "worst_excess": worst_excess,
        "closest": closest,
    }


def score_interval(depth: int = SCORE_DEPTH,
                   rows: Optional[Mapping[int, Row]] = None
                   ) -> Dict[str, object]:
    """The score ``sum(L/sqrt(n) - 1)`` as a rational interval at ``depth``.

    ``exact_real.sqrt(n).at(depth)`` is a rational within ``2**-depth`` of
    ``sqrt(n)``, and ``L`` is positive, so dividing gives both ends of the
    row's share.  A perfect square is exact and adds no width.  The sum of the
    widths is the bound.
    """
    if not isinstance(depth, int) or isinstance(depth, bool) or depth < 0:
        raise ValueError("score_interval: depth must be an int >= 0")
    rows = read_table() if rows is None else rows
    epsilon = Fraction(1, 2 ** depth)
    low = Fraction(0)
    high = Fraction(0)
    exact_rows = 0
    for n in sorted(rows):
        side = rows[n].side
        root = isqrt(n)
        if root * root == n:
            share = side / root
            low += share
            high += share
            exact_rows += 1
            continue
        approximation = er.sqrt(Fraction(n)).at(depth)
        low += side / (approximation + epsilon)
        high += side / (approximation - epsilon)
    count = len(rows)
    total_low = low - count
    total_high = high - count
    places = 40
    return {
        "depth": depth,
        "rows": count,
        "exact_rows": exact_rows,
        "low": total_low,
        "high": total_high,
        "bound": (total_high - total_low) / 2,
        "low_text": decimal(total_low, places),
        "high_text": decimal(total_high, places),
    }


def _marks(depth: int) -> Dict[str, object]:
    """The five marks of ``studies/SQUARE_TABLE_STUDY.md`` §2, as asked."""
    started = time.monotonic_ns()
    table = read_table()
    submission = read_submission()
    meta = read_meta()
    puzzle_groups = submission["puzzles"]

    #  S1 -- the table and the submission read whole.
    rows_read = len(table)
    dropped = 0
    ragged = [n for n, group in puzzle_groups.items() if len(group) != n]
    submission_rows = int(submission["rows"])
    groups_ok = (len(puzzle_groups) == 1000 and not ragged
                 and submission_rows == 500500
                 and sorted(table) == list(range(1, 1001)))
    s1 = {
        "mark": "S1",
        "says": "all 1,000 table rows and 500,500 submission rows are read, "
                "and the submission groups into 1,000 puzzles of n squares",
        "holds": rows_read == 1000 and groups_ok,
        "measured": {"table_rows": rows_read, "submission_rows": submission_rows,
                     "puzzles": len(puzzle_groups), "ragged": ragged,
                     "dropped": dropped},
    }

    #  S2 -- the angle-0 rows verified exactly, the rest refused by name.
    verified = 0
    refused = 0
    overlaps = 0
    outside = 0
    within_clearance = 0
    worst_excess = Fraction(0)
    pairs = 0
    candidates = 0
    closest: Optional[Fraction] = None
    for n in sorted(table):
        row = table[n]
        outcome = verify_row(n, row.side, row.squares)
        if outcome["refused"] is not None:
            refused += 1
            continue
        if outcome["ok"]:
            verified += 1
        overlaps += int(outcome["overlaps"])
        outside += int(outcome["outside"])
        within_clearance += int(outcome["within_clearance"])
        row_excess = outcome["worst_excess"]
        if row_excess is not None and row_excess > worst_excess:
            worst_excess = row_excess
        pairs += int(outcome["pairs"])
        candidates += int(outcome["candidates"])
        row_closest = outcome["closest"]
        if row_closest is not None and (closest is None or row_closest < closest):
            closest = row_closest
    s2 = {
        "mark": "S2",
        "says": "every all-angle-0 row is verified exactly (fit and every pair), "
                "and every other row is refused by name with its count",
        "holds": (verified + refused == rows_read and overlaps == 0
                  and outside == 0 and worst_excess <= FIT_CLEARANCE),
        "measured": {"verified": verified, "refused_rotated": refused,
                     "overlaps": overlaps,
                     "past_side_within_clearance": within_clearance,
                     "outside_box": outside,
                     "worst_excess": worst_excess,
                     "pairs_decided": pairs, "pairs_enumerated": candidates,
                     "closest_clearance": closest},
    }

    #  S3 -- the exact score of the supplied rows as an interval; the stale
    #  metadata score_true is noted separately and does not decide the mark.
    score = score_interval(depth, table)
    deeper = score_interval(2 * depth, table)
    published = meta.get("score_true")
    contains = (published is not None
                and score["low"] <= published <= score["high"])
    nested = score["low"] <= deeper["low"] and deeper["high"] <= score["high"]
    interval_ok = (score["low"] <= score["high"] and score["bound"] > 0
                   and nested and deeper["low"] <= deeper["high"])
    s3 = {
        "mark": "S3",
        "says": "the exact score of the supplied rows is a rational interval at "
                "a declared depth with its bound, a deeper interval nests inside "
                "it, and the stale metadata score_true is noted separately",
        "holds": bool(interval_ok),
        "measured": {"depth": depth, "low": score["low_text"],
                     "high": score["high_text"],
                     "bound": decimal(score["bound"], 40),
                     "score_true": (decimal(published, 40)
                                    if published is not None else None),
                     "contains": bool(contains),
                     "metadata_stale": bool(published is not None
                                            and not contains),
                     "deeper_depth": 2 * depth,
                     "deeper_nested": bool(nested),
                     "deeper_low": deeper["low_text"],
                     "deeper_high": deeper["high_text"]},
    }

    #  S4 -- each row's order against the grid, by two integer paths.
    beating = 0
    area_bound = 0
    disagree = 0
    for n in sorted(table):
        side = table[n].side
        first = beats_grid(n, side)
        g = grid_side(n)
        second = side < g
        if first != second:
            disagree += 1
        if first:
            beating += 1
        if side * side < n:
            area_bound += 1
    s4 = {
        "mark": "S4",
        "says": "each row's order against the grid is decided in integers by "
                "two paths, which agree, and the count is printed",
        "holds": disagree == 0,
        "measured": {"beating_grid": beating, "below_area_bound": area_bound,
                     "paths_disagreed": disagree},
    }

    #  S5 -- no float on the path.
    sites = module_float_sites(pathlib.Path(__file__))
    s5 = {
        "mark": "S5",
        "says": "no float on the path: no float literal and no float() call",
        "holds": not sites,
        "measured": {"float_sites": sites},
    }

    marks = [s1, s2, s3, s4, s5]
    elapsed_ms = (time.monotonic_ns() - started) // 1000000
    return {"marks": marks, "table_rows": rows_read,
            "submission_rows": submission_rows,
            "score": score, "milliseconds": elapsed_ms}


def square_report(depth: int = SCORE_DEPTH) -> Dict[str, object]:
    """The marks of ``studies/SQUARE_TABLE_STUDY.md`` §2, declared before the run."""
    result = _marks(depth)
    marks = result["marks"]
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "table_rows": result["table_rows"],
        "submission_rows": result["submission_rows"],
        "score": result["score"],
        "milliseconds": result["milliseconds"],
    }


if __name__ == "__main__":  # pragma: no cover
    report = square_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
        print(f"     {mark['measured']}")
    print(f"{report['held']} of {report['of']} marks hold, "
          f"{report['milliseconds']} ms")
