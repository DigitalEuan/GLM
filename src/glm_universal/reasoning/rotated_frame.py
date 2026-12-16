"""An exact float-free frame for the 555 rotated rows of the square table.

Created 16 December 2026 from the ``rotated-rows-frame`` follow-up.

A rotated square in the supplied table has a rational angle ``theta`` in
radians.  Its cosine is transcendental, so no exact field word of the kind
``placement.spinor`` accepts exists.  This module gives each cell a frame of
exact rational intervals:

* ``c = [c_lo, c_hi]`` encloses ``cos theta`` and ``s = [s_lo, s_hi]``
  encloses ``sin theta``, each from the tree's rational series at the declared
  depth (no float is built);
* ``u = (c, s)`` and ``v = (-s, c)`` are the frame axes, and the exact
  quadratic checks confirm that ``c**2 + s**2`` contains 1 and ``u . v``
  contains 0;
* ``h = (|c| + |s|) / 2`` is the half-extent, so containment and the
  separating-axis tests are rational interval comparisons over the exact
  stored coordinates and side.

A pair is apart when the lower bound of its best axis gap is non-negative,
overlapping when the upper bound is below zero, and ambiguous otherwise.
Pairs whose axis-aligned boxes are apart are skipped by an exact inequality;
sorted by x, the sweep breaks once no later square can overlap in x.

*Last altered 16 December 2026 (created: the exact float-free frame for the
555 rotated rows).*
"""

from __future__ import annotations

import os
import time
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from math import lcm
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import placement as pl
from . import square_table as st
from .exact_forms import decimal
from .exactness import module_float_sites

__all__ = [
    "Frame", "RowFrame", "quadratic_checks", "frame_spinor", "build_row_frame",
    "frame_row", "verify_row_frame", "frame_report", "frame_census_row_text",
]

_HALF = Fraction(1, 2)
_ONE = Fraction(1)


@dataclass(frozen=True)
class Frame:
    """One square's exact rotation frame: centre, angle and rational bounds."""

    x: Fraction
    y: Fraction
    angle: Fraction
    c: pl.Interval
    s: pl.Interval
    half: pl.Interval
    norm_contains_one: bool
    dot_contains_zero: bool

    @property
    def quadratic_ok(self) -> bool:
        return self.norm_contains_one and self.dot_contains_zero

    def u(self) -> Tuple[pl.Interval, pl.Interval]:
        return self.c, self.s

    def v(self) -> Tuple[pl.Interval, pl.Interval]:
        return -self.s, self.c


@dataclass(frozen=True)
class RowFrame:
    """One supplied row with a frame for every square and its side."""

    n: int
    side: Fraction
    frames: Tuple[Frame, ...]
    depth: int
    rotated_cells: int


def quadratic_checks(c: pl.Interval, s: pl.Interval) -> Dict[str, object]:
    """The exact quadratic checks of one rotation frame.

    The unit-circle identity is ``c**2 + s**2 == 1`` and the two axes
    ``u = (c, s)`` and ``v = (-s, c)`` are orthogonal when
    ``u . v = (-s)c + c s == 0``.  Interval arithmetic encloses both; the
    checks ask whether the true value must lie in the stated interval.
    """
    norm = c * c + s * s
    dot = (-s) * c + c * s
    return {
        "norm": norm,
        "norm_contains_one": norm.lo <= _ONE <= norm.hi,
        "dot": dot,
        "dot_contains_zero": dot.lo <= 0 <= dot.hi,
    }


@lru_cache(maxsize=65536)
def _spinor_data(angle: Fraction, depth: int
                 ) -> Tuple[pl.Interval, pl.Interval, pl.Interval, bool, bool]:
    if not isinstance(angle, Fraction):
        raise pl.PlacementRefusal(
            "not-a-rational", f"the angle {angle!r} is not a Fraction")
    if not isinstance(depth, int) or isinstance(depth, bool) or depth < 0:
        raise ValueError("frame_spinor: depth must be an int >= 0")
    if angle == 0:
        c = pl.Interval(_ONE, _ONE)
        s = pl.Interval(Fraction(0), Fraction(0))
    else:
        c, s = pl.bracket_spinor(angle, depth)
    half = (abs(c) + abs(s)) * _HALF
    checks = quadratic_checks(c, s)
    return (c, s, half, bool(checks["norm_contains_one"]),
            bool(checks["dot_contains_zero"]))


def frame_spinor(angle: Fraction, depth: int = pl.BRACKET_DEPTH
                 ) -> Tuple[pl.Interval, pl.Interval, pl.Interval, bool, bool]:
    """The bounds and quadratic checks of one angle: ``(c, s, half, norm, dot)``."""
    return _spinor_data(angle, depth)


def build_row_frame(row: st.Row, depth: int = pl.BRACKET_DEPTH) -> RowFrame:
    """Build the exact frame for every square of one supplied row."""
    if len(row.squares) != row.n:
        raise pl.PlacementRefusal(
            "row", f"row {row.n} holds {len(row.squares)} squares, not {row.n}")
    frames: List[Frame] = []
    rotated = 0
    for x, y, angle in row.squares:
        c, s, half, norm_ok, dot_ok = _spinor_data(angle, depth)
        if angle != 0:
            rotated += 1
        frames.append(Frame(x=x, y=y, angle=angle, c=c, s=s, half=half,
                            norm_contains_one=norm_ok,
                            dot_contains_zero=dot_ok))
    return RowFrame(n=row.n, side=row.side, frames=tuple(frames),
                    depth=depth, rotated_cells=rotated)


def frame_row(n: int, table: Optional[Mapping[int, st.Row]] = None,
              depth: int = pl.BRACKET_DEPTH) -> RowFrame:
    """Build one row's frame, reading the supplied table when not given."""
    table = st.read_table() if table is None else table
    if n not in table:
        raise pl.PlacementRefusal(
            "row", f"the supplied table holds no row {n}; its rows run from 1 to 1000")
    return build_row_frame(table[n], depth)


def _gap_on_axis(qx: pl.Interval, qy: pl.Interval,
                 dx: Fraction, dy: Fraction,
                 fi: Frame, fj: Frame, own_i: bool) -> pl.Interval:
    """The interval gap of a pair on one candidate separating axis."""
    proj = qx * dx + qy * dy
    if own_i:
        shrink_i: object = _HALF
        shrink_j = (abs(fj.c * qx + fj.s * qy)
                    + abs(-fj.s * qx + fj.c * qy)) * _HALF
    else:
        shrink_i = (abs(fi.c * qx + fi.s * qy)
                    + abs(-fi.s * qx + fi.c * qy)) * _HALF
        shrink_j = _HALF
    return abs(proj) - shrink_i - shrink_j  # type: ignore[operator]


def _floor_scaled(value: Fraction, scale: int) -> int:
    return (value.numerator * scale) // value.denominator


def _ceil_scaled(value: Fraction, scale: int) -> int:
    numerator = value.numerator * scale
    return -((-numerator) // value.denominator)


def _imul_iv(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    products = (a[0] * b[0], a[0] * b[1], a[1] * b[0], a[1] * b[1])
    return min(products), max(products)


def _imul_scalar(a: Tuple[int, int], k: int) -> Tuple[int, int]:
    first, second = a[0] * k, a[1] * k
    return (first, second) if first <= second else (second, first)


def _iadd_iv(a: Tuple[int, int], b: Tuple[int, int]) -> Tuple[int, int]:
    return a[0] + b[0], a[1] + b[1]


def _iabs_iv(a: Tuple[int, int]) -> Tuple[int, int]:
    if a[0] >= 0:
        return a
    if a[1] <= 0:
        return -a[1], -a[0]
    return 0, max(-a[0], a[1])


def _ihalf_iv(a: Tuple[int, int]) -> Tuple[int, int]:
    return a[0] // 2, -((-a[1]) // 2)


def _ishrink_on_axis(cj: Tuple[int, int], sj: Tuple[int, int],
                     qx: Tuple[int, int], qy: Tuple[int, int]) -> Tuple[int, int]:
    """Interval of ``(|u_j . q| + |v_j . q|) / 2``, scaled by S squared."""
    u_dot = _iadd_iv(_imul_iv(cj, qx), _imul_iv(sj, qy))
    neg_sj = (-sj[1], -sj[0])
    v_dot = _iadd_iv(_imul_iv(neg_sj, qx), _imul_iv(cj, qy))
    total = _iadd_iv(_iabs_iv(u_dot), _iabs_iv(v_dot))
    return _ihalf_iv(total)


def verify_row_frame(rf: RowFrame) -> Dict[str, object]:
    """Verify containment and every pair of one row from its exact frame."""
    frames = sorted(rf.frames, key=lambda f: f.x)
    n = len(frames)
    side = rf.side
    tolerance = st.FIT_CLEARANCE

    quadratic_failures = [i for i, f in enumerate(frames)
                          if not f.quadratic_ok]
    inside = True
    definite_outside = 0
    wall_ambiguous = 0
    for f in frames:
        h_lo, h_hi = f.half.lo, f.half.hi
        fits = (f.x - h_hi >= -tolerance
                and f.x + h_hi <= side + tolerance
                and f.y - h_hi >= -tolerance
                and f.y + h_hi <= side + tolerance)
        if fits:
            continue
        inside = False
        proven = (f.x + h_lo > side + tolerance
                  or f.x - h_lo < -tolerance
                  or f.y + h_lo > side + tolerance
                  or f.y - h_lo < -tolerance)
        if proven:
            definite_outside += 1
        else:
            wall_ambiguous += 1
    containment = ("inside" if inside else
                   ("outside" if definite_outside else "ambiguous"))

    x_hi = max(f.x + f.half.hi for f in frames) - min(
        f.x - f.half.hi for f in frames)
    x_lo = max(f.x + f.half.lo for f in frames) - min(
        f.x - f.half.lo for f in frames)
    y_hi = max(f.y + f.half.hi for f in frames) - min(
        f.y - f.half.hi for f in frames)
    y_lo = max(f.y + f.half.lo for f in frames) - min(
        f.y - f.half.lo for f in frames)
    extent_lo = max(x_lo, y_lo)
    extent_hi = max(x_hi, y_hi)
    side_gap = side - extent_hi

    #  The inner pair loop uses exact integers scaled by S: no Fraction
    #  normalisation per comparison, and every bound is rounded outward.
    denom = 1
    for f in frames:
        denom = lcm(denom, f.x.denominator, f.y.denominator)
    denom = lcm(denom, side.denominator)
    scale = denom * (1 << (rf.depth + 1))
    scale2 = scale * scale
    half_scale2 = scale2 // 2

    rows: List[Tuple[int, int, Tuple[int, int], Tuple[int, int],
                     Tuple[int, int], int, int]] = []
    for f in frames:
        x_s = f.x.numerator * scale // f.x.denominator
        y_s = f.y.numerator * scale // f.y.denominator
        c_iv = (_floor_scaled(f.c.lo, scale), _ceil_scaled(f.c.hi, scale))
        s_iv = (_floor_scaled(f.s.lo, scale), _ceil_scaled(f.s.hi, scale))
        h_iv = (_floor_scaled(f.half.lo, scale),
                _ceil_scaled(f.half.hi, scale))
        rows.append((x_s, y_s, c_iv, s_iv, h_iv, h_iv[0], h_iv[1]))
    max_h = max((row[6] for row in rows), default=0)
    pairs = n * (n - 1) // 2
    candidates = 0
    y_pruned = 0
    x_pruned = 0
    x_sweep = 0
    violations = 0
    ambiguous = 0
    contacts = 0
    clearance_lo_int: Optional[int] = None

    for i in range(n):
        xi, yi, ci, si, _hi_iv, _h_lo_i, h_i = rows[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj, _hj_iv, _h_lo_j, h_j = rows[j]
            dx = xj - xi
            if dx - h_i - max_h > 0:
                skip_lo = (dx - h_i - max_h) * scale
                clearance_lo_int = (skip_lo if clearance_lo_int is None
                                    else min(clearance_lo_int, skip_lo))
                x_sweep += (n - j)
                break
            candidates += 1
            dy = yj - yi
            if dx - h_i - h_j > 0:
                pair_lo_int = (dx - h_i - h_j) * scale
                x_pruned += 1
                verdict_pair = 1
            elif abs(dy) - h_i - h_j > 0:
                pair_lo_int = (abs(dy) - h_i - h_j) * scale
                y_pruned += 1
                verdict_pair = 1
            else:
                axes = ((ci, si, True), ((-si[1], -si[0]), ci, True),
                        (cj, sj, False), ((-sj[1], -sj[0]), cj, False))
                pair_lo_int = None
                pair_hi_int = None
                for qx, qy, own_i in axes:
                    proj = _iadd_iv(_imul_scalar(qx, dx),
                                    _imul_scalar(qy, dy))
                    abs_proj = _iabs_iv(proj)
                    if own_i:
                        shrink_i_lo = shrink_i_hi = half_scale2
                        shrink_j = _ishrink_on_axis(cj, sj, qx, qy)
                        shrink_j_lo, shrink_j_hi = shrink_j
                    else:
                        shrink_j_lo = shrink_j_hi = half_scale2
                        shrink_i = _ishrink_on_axis(ci, si, qx, qy)
                        shrink_i_lo, shrink_i_hi = shrink_i
                    gap_lo = abs_proj[0] - shrink_i_hi - shrink_j_hi
                    gap_hi = abs_proj[1] - shrink_i_lo - shrink_j_lo
                    pair_lo_int = (gap_lo if pair_lo_int is None
                                   else max(pair_lo_int, gap_lo))
                    pair_hi_int = (gap_hi if pair_hi_int is None
                                   else max(pair_hi_int, gap_hi))
                if pair_hi_int is not None and pair_hi_int < 0:
                    verdict_pair = -1
                elif pair_lo_int is not None and pair_lo_int < 0:
                    verdict_pair = 0
                else:
                    verdict_pair = 1
                    if pair_lo_int == 0:
                        contacts += 1
            if verdict_pair < 0:
                violations += 1
            elif verdict_pair == 0:
                ambiguous += 1
            clearance_lo_int = (pair_lo_int if clearance_lo_int is None
                                else min(clearance_lo_int, pair_lo_int))

    clearance_lo = (Fraction(clearance_lo_int, scale2)
                    if clearance_lo_int is not None else None)
    separation = ("overlap" if violations else
                  ("ambiguous" if ambiguous else "ok"))
    return {
        "n": rf.n,
        "verdict": separation,
        "separation": separation,
        "containment": containment,
        "inside": inside,
        "translation_needed": not inside,
        "fits_after_translation": extent_hi <= side + tolerance,
        "tolerance": tolerance,
        "definite_outside": definite_outside,
        "wall_ambiguous": wall_ambiguous,
        "quadratic_ok": not quadratic_failures,
        "quadratic_failures": quadratic_failures,
        "squares": n,
        "pairs": pairs,
        "candidates": candidates,
        "x_pruned": x_pruned,
        "x_sweep": x_sweep,
        "y_pruned": y_pruned,
        "violations": violations,
        "overlaps": violations,
        "ambiguous": ambiguous,
        "contacts": contacts,
        "clearance_lower": clearance_lo,
        "extent": (extent_lo, extent_hi),
        "extent_lo": extent_lo,
        "extent_hi": extent_hi,
        "side_gap": side_gap,
        "side": side,
        "density": Fraction(n) / (side * side),
        "rotated_cells": rf.rotated_cells,
        "depth": rf.depth,
    }


_WORKER_TABLE: Optional[Mapping[int, st.Row]] = None


def _measure_one(args: Tuple[int, int]) -> Dict[str, object]:
    global _WORKER_TABLE
    if _WORKER_TABLE is None:
        _WORKER_TABLE = st.read_table()
    n, depth = args
    rf = build_row_frame(_WORKER_TABLE[n], depth)
    return verify_row_frame(rf)


def _rotated_row_numbers(table: Mapping[int, st.Row]) -> List[int]:
    return [n for n in sorted(table)
            if any(angle != 0 for _x, _y, angle in table[n].squares)]


def frame_report(rows: Optional[Sequence[int]] = None,
                 depth: int = pl.BRACKET_DEPTH,
                 workers: int = 0) -> Dict[str, object]:
    """Measure the frame over the 555 rotated rows, or a named subset.

    ``workers=0`` uses up to eight processes for a full census and one process
    for a small named subset.  The report is a dictionary of counts and the
    declared marks F1-F5 (F6 is the tool route, tested separately).
    """
    started = time.monotonic_ns()
    table = st.read_table()
    wanted = (list(rows) if rows is not None
              else _rotated_row_numbers(table))
    if workers <= 0:
        workers = min(8, os.cpu_count() or 1) if rows is None and len(wanted) > 32 else 1
    if workers > 1 and len(wanted) > 1:
        import multiprocessing
        with multiprocessing.Pool(processes=workers) as pool:
            results = pool.map(_measure_one, [(n, depth) for n in wanted])
    else:
        results = [_measure_one((n, depth)) for n in wanted]

    total_rows = len(results)
    all_cells = sum(int(r["squares"]) for r in results)
    rotated_cells = sum(int(r["rotated_cells"]) for r in results)
    pairs = sum(int(r["pairs"]) for r in results)
    candidates = sum(int(r["candidates"]) for r in results)
    x_pruned = sum(int(r["x_pruned"]) for r in results)
    x_sweep = sum(int(r["x_sweep"]) for r in results)
    y_pruned = sum(int(r["y_pruned"]) for r in results)
    sat_pairs = candidates - x_pruned - y_pruned
    violations = sum(int(r["violations"]) for r in results)
    ambiguous_pairs = sum(int(r["ambiguous"]) for r in results)
    contacts = sum(int(r["contacts"]) for r in results)
    quadratic_failures = [r["n"] for r in results if not r["quadratic_ok"]]
    overlap_rows = [r["n"] for r in results if r["separation"] == "overlap"]
    ambiguous_rows = [r["n"] for r in results if r["separation"] == "ambiguous"]
    outside_rows = [r["n"] for r in results if r["containment"] == "outside"]
    wall_ambiguous_rows = [r["n"] for r in results if r["containment"] == "ambiguous"]
    translated_rows = [r["n"] for r in results if r["translation_needed"]]
    width_exceeds = [r["n"] for r in results
                     if not r["fits_after_translation"]]
    gap_rows = [(r["n"], r["side_gap"]) for r in results]
    gap_min = min((g for _n, g in gap_rows), default=None)
    gap_max = max((g for _n, g in gap_rows), default=None)
    below = sorted(n for n, g in gap_rows if g < -st.FIT_CLEARANCE)
    clearance_lowers = [r["clearance_lower"] for r in results
                        if r["clearance_lower"] is not None]
    worst_lower = min(clearance_lowers) if clearance_lowers else None

    full = rows is None
    holds_f1 = (total_rows > 0 and all_cells > 0 and total_rows == len(wanted)
                and rotated_cells > 0
                and (not full or (total_rows == 555 and all_cells == 295465
                                  and rotated_cells == 176654)))
    holds_f2 = not quadratic_failures
    holds_f3 = (violations == 0 and ambiguous_pairs == 0 and sat_pairs >= 0
                and pairs == candidates + x_sweep
                and (not full or pairs == 100834333))
    holds_f4 = (gap_min is not None and gap_max is not None
                and all(row["extent_lo"] <= row["extent_hi"]
                        for row in results)
                and not width_exceeds)
    sites = module_float_sites(Path(__file__))
    holds_f5 = not sites
    marks = [
        {"mark": "F1", "holds": bool(holds_f1),
         "measured": {"rows": total_rows, "cells": all_cells,
                      "rotated_cells": rotated_cells}},
        {"mark": "F2", "holds": bool(holds_f2),
         "measured": {"cells_checked": all_cells,
                      "failures": quadratic_failures}},
        {"mark": "F3", "holds": bool(holds_f3),
         "measured": {"rows": total_rows, "pairs": pairs,
                      "candidates": candidates, "x_sweep": x_sweep,
                      "x_pruned": x_pruned, "y_pruned": y_pruned,
                      "sat_pairs": sat_pairs, "violations": violations,
                      "ambiguous_pairs": ambiguous_pairs,
                      "overlap_rows": overlap_rows,
                      "ambiguous_rows": ambiguous_rows}},
        {"mark": "F4", "holds": bool(holds_f4),
         "measured": {"rows": total_rows,
                      "inside_rows": total_rows - len(translated_rows),
                      "translated_rows": translated_rows,
                      "outside_rows": outside_rows,
                      "wall_ambiguous_rows": wall_ambiguous_rows,
                      "width_exceeds_side": below,
                      "side_gap_min": gap_min, "side_gap_max": gap_max}},
        {"mark": "F5", "holds": bool(holds_f5),
         "measured": {"float_sites": sites}},
    ]
    return {
        "rows": total_rows,
        "cells": all_cells,
        "rotated_cells": rotated_cells,
        "pairs": pairs,
        "candidates": candidates,
        "x_pruned": x_pruned,
        "x_sweep": x_sweep,
        "y_pruned": y_pruned,
        "sat_pairs": sat_pairs,
        "contacts": contacts,
        "violations": violations,
        "ambiguous_pairs": ambiguous_pairs,
        "quadratic_ok": not quadratic_failures,
        "quadratic_failures": quadratic_failures,
        "overlap_rows": overlap_rows,
        "ambiguous_rows": ambiguous_rows,
        "outside_rows": outside_rows,
        "wall_ambiguous_rows": wall_ambiguous_rows,
        "translated_rows": translated_rows,
        "width_exceeds_side": width_exceeds,
        "stored_side_below": below,
        "side_gap_min": gap_min,
        "side_gap_max": gap_max,
        "worst_clearance_lower": worst_lower,
        "depth": depth,
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "milliseconds": (time.monotonic_ns() - started) // 1_000_000,
    }


def frame_census_row_text(rf: RowFrame, verdict: Optional[Mapping[str, object]] = None
                          ) -> str:
    """A short sentence for one row's frame, used by the tool."""
    if verdict is None:
        verdict = verify_row_frame(rf)
    return (f"row {rf.n}: {rf.rotated_cells} rotated cells in {len(rf.frames)} "
            f"squares, frame at {rf.depth} bits; separation {verdict['separation']}, "
            f"stored-box containment {verdict['containment']} "
            f"(translation needed: {verdict['translation_needed']}), width gap "
            f"{decimal(verdict['side_gap'], 12)}, quadratic "
            f"{'ok' if verdict['quadratic_ok'] else 'FAILS'}")


if __name__ == "__main__":  # pragma: no cover
    report = frame_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['measured']}")
    print(f"{report['held']} of {report['of']} marks hold, "
          f"{report['rows']} rotated rows, {report['rows']} rows, "
          f"{report['milliseconds']} ms")
