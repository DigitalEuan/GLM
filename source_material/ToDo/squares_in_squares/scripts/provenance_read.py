#!/usr/bin/env python3
r"""provenance_read.py — the exact read of the delivered table (doc 118).

Created 1 December 2026. Last altered 2 December 2026 (review pass: the decision
digits are now counted in integers, not read off a float; the ledger records the
input digest and the `sqscore` cross-check; `--selftest` is hermetic and the table
read is `--check`).

WHY THIS EXISTS.  `sqscore.py` answers "what is the score" with a float64 sum and
a `1e-12` beat tolerance; `provenance_repair.py` answers "is the state the CSV
state".  Neither answers the question this instrument asks: **which of the
delivered numbers are decided by the table, and which are decided by the
arithmetic that materialised them?**

It reads `workspace/submission/submission.csv` and nothing else, and reports five
things, each as a *process* (a bound, a count, or a census) rather than a single
scalar:

  1. beat / tie margin — `min over rows of (grid(n) - L)`, and how many beats
     have a gain below the repository's `MIN_GAIN` (1e-7), so the 554 / 446 split
     can be read as a claim about geometry rather than about tolerance;
  2. a certified score enclosure — `sum L/sqrt(n) - 1` with `sqrt` enclosed by
     `isqrt` on scaled integers, so `[lo, hi]` are `Fraction`s and the quoted
     decimals are either inside the enclosure or not;
  3. the score's sensitivity to `L` — `sum delta/sqrt(n)` for a stated `delta`,
     i.e. how far the score can move if every stored `L` is off by `delta`, which
     is what decides how many quoted digits are justified;
  4. the cost of the finalize clearance — `sum over tie rows of (L - grid)/sqrt(n)`,
     which is the amount the deliberate `+2e-9` scale adds to the score, plus the
     ladder of tie offsets and the fit `2e-9*(k-1)/k` it follows;
  5. the word census — which cells are exact words under `exact_words.classify`,
     and which rows carry a cell that is not a word (the rows C1 cannot judge).

Nothing here writes anything except `--check`'s ledger, and nothing here decides a
count with a float: the only floats are the stored `L` and the beat test `sqscore`
itself uses.

    python3 scripts/provenance_read.py --selftest   # hermetic, no table needed
    python3 scripts/provenance_read.py --check      # the full read + ledger
    python3 scripts/provenance_read.py              # --check, the historical default
"""
from __future__ import annotations

import csv
import hashlib
import importlib.util
import json
import math
import os
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
SUBMISSION = os.path.join(ROOT, "workspace/submission/submission.csv")
LEDGER = os.path.join(ROOT, "workspace/push/provenance_read.json")

#: the repository's anti-churn threshold: a new side must beat the old by this much
#: (`import_busyaprime38.MIN_GAIN`, the MIN_GAIN convention of doc 116)
MIN_GAIN = Fraction(1, 10 ** 7)
#: `sqscore.is_beat`'s tolerance, reproduced here rather than imported
BEAT_TOL = 1e-12
#: what counts as a rotated cell when the census asks how much of the table turns
ROTATED_EPS = 1e-6
#: the finalize clearance the tie ladder is fitted against (doc 05 §4, doc 118 §2)
CLEARANCE = 2e-9
#: score-enclosure digits; the width is far below any decision this file makes
ENCLOSURE_DIGITS = 30


# ---------------------------------------------------------------- geometry
def load(path: str | None = None) -> dict:
    """n -> list of (x, y, angle) as the *strings* the CSV carries."""
    per: dict = {}
    with open(path or SUBMISSION) as f:
        rd = csv.reader(f)
        hdr = next(rd)
        ix = {h: i for i, h in enumerate(hdr)}
        for r in rd:
            per.setdefault(int(r[ix["n"]]), []).append(
                (r[ix["x"]], r[ix["y"]], r[ix["angle"]]))
    return per


def digest(path: str | None = None) -> str:
    """SHA-256 of the CSV bytes: what the ledger's numbers are about (D4)."""
    h = hashlib.sha256()
    with open(path or SUBMISSION, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def extent(state) -> float:
    """`sqscore.extent`'s formula, without the numpy dependency.

    Identical arithmetic to `sqscore.extent` on purpose: the audit must read the
    same `L` the scorer reads, or it audits a different table. `cross_check()`
    compares the two when numpy is importable.
    """
    xs, ys = [], []
    for x, y, t in state:
        x, y, t = float(x), float(y), float(t)
        ex = (abs(math.cos(t)) + abs(math.sin(t))) / 2.0
        xs.append((x - ex, x + ex))
        ys.append((y - ex, y + ex))
    w = max(hi for lo, hi in xs) - min(lo for lo, hi in xs)
    h = max(hi for lo, hi in ys) - min(lo for lo, hi in ys)
    return max(w, h)


def grid(n: int) -> int:
    k = math.isqrt(n)
    return k if k * k == n else k + 1


def sqrt_bounds(n: int, digits: int = ENCLOSURE_DIGITS) -> tuple[Fraction, Fraction]:
    """lo <= sqrt(n) < hi, both Fractions, by isqrt on scaled integers."""
    s = 10 ** digits
    a = math.isqrt(n * s * s)
    return Fraction(a, s), Fraction(a + 1, s)


def dec(fr: Fraction, places: int = 18) -> str:
    """A Fraction as a fixed-place decimal string, truncated toward zero.

    The enclosure's denominator is the lcm of a thousand 10^30-scaled roots, so
    `str(Fraction)` is thousands of digits; this reads the same number without
    materialising that string.
    """
    neg = fr < 0
    f = -fr if neg else fr
    scaled = f.numerator * 10 ** places // f.denominator
    ip, fp = divmod(scaled, 10 ** places)
    return f"{'-' if neg else ''}{ip}.{str(fp).zfill(places)}"


# ---------------------------------------------------------------- the reads
def score_enclosure(L: dict, digits: int = ENCLOSURE_DIGITS) -> tuple[Fraction, Fraction]:
    lo = hi = Fraction(0)
    for n in sorted(L):
        a, b = sqrt_bounds(n, digits)
        r = Fraction(L[n])                      # the stored L, exactly
        lo += r / b - 1
        hi += r / a - 1
    return lo, hi


def determined_digits(lo: Fraction, hi: Fraction, maxd: int = 20) -> int:
    """How many decimals of the enclosure are decided, as an integer count.

    Exact: `d` is decided when `floor(lo*10**d) == floor(hi*10**d)`. No float is
    consulted, so a wide enclosure cannot be rounded into agreement.
    """
    for d in range(maxd, -1, -1):
        s = 10 ** d
        if math.floor(lo * s) == math.floor(hi * s):
            return d
    return -1


def score_sensitivity(L: dict, delta: Fraction) -> Fraction:
    """`sum delta/sqrt(n)`: the score's Lipschitz bound in the stored `L`.

    If every `L` carries an error of at most `delta`, the score cannot move by
    more than this, whatever the errors' signs. It is the honest precision of the
    quoted number, and it is not the enclosure width (which is conditional on `L`).
    """
    hi = Fraction(0)
    for n in sorted(L):
        _, b = sqrt_bounds(n)                   # 1/sqrt(n) <= 1/a, and b >= a
        hi += delta * Fraction(1) / b
    return hi


def clearance_cost(L: dict, ties: list[int], digits: int = ENCLOSURE_DIGITS) -> Fraction:
    """How much the tie rows' (L - grid) adds to the score, exactly bounded."""
    lo = Fraction(0)
    for n in ties:
        a, _ = sqrt_bounds(n, digits)           # (L-grid)/sqrt(n) >= (L-grid)/a
        lo += (Fraction(L[n]) - grid(n)) / a
    return lo


def tie_gap_ladder(L: dict, ties: list[int]) -> dict:
    """The tie offsets, their distinct count, and the fit CLEARANCE*(k-1)/k.

    The offset is k-dependent rather than a fixed pad; the fit is reported with its
    worst residual so the *fit* is measured and not assumed.
    """
    gaps = {n: L[n] - grid(n) for n in ties}
    distinct = sorted(set(round(g, 12) for g in gaps.values()))
    resid = max(abs(g - CLEARANCE * (grid(n) - 1) / grid(n))
                for n, g in gaps.items())
    return {"distinct": len(distinct),
            "smallest": f"{distinct[0]:.3e}",
            "largest": f"{distinct[-1]:.3e}",
            "fit": "2e-9*(k-1)/k",
            "worst_fit_residual": f"{resid:.3e}",
            "k_span": [min(grid(n) for n in ties), max(grid(n) for n in ties)]}


def _load_exact_words():
    spec = importlib.util.spec_from_file_location(
        "exact_words", os.path.join(HERE, "exact_words.py"))
    if spec is None or spec.loader is None:
        return None
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def word_census(per: dict) -> dict:
    """Classify every cell with the repository's own `exact_words.classify`."""
    ew = _load_exact_words()
    if ew is None:
        return {"available": False, "reason": "exact_words.py not importable"}
    from decimal import Decimal
    cells = words = 0
    blocked_rows = []
    for n in sorted(per):
        row_words = 0
        for _x, _y, t in per[n]:
            cells += 1
            if ew.classify(Decimal(t)) is not None:
                words += 1
                row_words += 1
        if row_words != len(per[n]):
            blocked_rows.append(n)
    return {"available": True, "cells": cells, "word_cells": words,
            "blocked_rows": len(blocked_rows),
            "blocked_examples": blocked_rows[:12]}


def cross_check(L: dict) -> dict:
    """Read the same table through `sqscore` itself, so the copy cannot drift.

    `sqscore` needs numpy. When it is absent the check is recorded as unavailable
    rather than skipped silently.
    """
    try:
        import numpy                                # noqa: F401
        import sqscore as SQ                        # noqa: E402
    except Exception as e:                          # noqa: BLE001
        return {"available": False, "reason": f"{e.__class__.__name__}: {e}"}
    per = SQ.load()
    other = {n: SQ.extent(v) for n, v in per.items()}
    worst = max(abs(other[n] - L[n]) for n in L)
    diff = [n for n in L if other[n] != L[n]]
    counts = SQ.summarise(per)
    return {"available": True, "worst_extent_delta": f"{worst:.3e}",
            "rows_differing": len(diff),
            "sqscore_beats": counts["beats"],
            "sqscore_score": str(counts["score"])[:24]}


def read(path: str | None = None) -> dict:
    per = load(path)
    L = {n: extent(v) for n, v in per.items()}
    rows = sorted(L)
    beats = [n for n in rows if L[n] < grid(n) - BEAT_TOL]
    beat_set = set(beats)
    ties = [n for n in rows if n not in beat_set]
    gaps = sorted((grid(n) - L[n], n) for n in beats)
    lo, hi = score_enclosure(L)
    census = word_census(per)
    rotated = sum(1 for n in rows for cell in per[n]
                  if abs(float(cell[2])) > ROTATED_EPS)
    cells = sum(len(per[n]) for n in rows)
    return {
        "instrument": "provenance_read.py",
        "input": {"path": os.path.relpath(path or SUBMISSION, ROOT),
                  "sha256": digest(path)},
        "params": {"beat_tol": BEAT_TOL, "min_gain": str(MIN_GAIN),
                   "rotated_eps": ROTATED_EPS, "clearance": CLEARANCE,
                   "enclosure_digits": ENCLOSURE_DIGITS},
        "rows": len(rows),
        "beats": len(beats),
        "ties": len(ties),
        "cells": cells,
        "rotated_cells": rotated,
        "tightest_beat_grid_minus_L": [
            {"n": n, "gap": g, "gain": g / math.sqrt(n)} for g, n in gaps[:6]],
        # gain = (grid-L)/sqrt(n) < 1e-7  <=>  (grid-L)^2 * 1e14 < n, exactly
        "beats_below_min_gain": sum(
            1 for g, n in gaps if Fraction(g) ** 2 * 10 ** 14 < n),
        "ties_not_exactly_grid": sum(
            1 for n in ties if L[n] != float(grid(n))),
        "tie_gap_min": min((L[n] - grid(n)) for n in ties),
        "tie_gap_max": max((L[n] - grid(n)) for n in ties),
        "tie_gap_ladder": tie_gap_ladder(L, ties),
        "score_lo": dec(lo, 24),
        "score_hi": dec(hi, 24),
        "score_width": dec(hi - lo, 24),
        "score_decided_digits": determined_digits(lo, hi),
        "score_sensitivity_1e-12": dec(score_sensitivity(L, Fraction(1, 10 ** 12)), 18),
        "clearance_cost": dec(clearance_cost(L, ties), 24),
        "word_census": census,
        "cross_check": cross_check(L),
    }


# ---------------------------------------------------------------- self-test
def selftest() -> int:
    """Hermetic: every control is a synthetic pose, no table is read."""
    st = [(0.5, 0.5, 0.0), (1.5, 0.5, 0.0), (0.5, 1.5, 0.0), (1.5, 1.5, 0.0)]
    assert extent(st) == 2.0, extent(st)
    # a 45-degree cell has half-extent sqrt(2)/2, i.e. the unit square's diagonal box
    one = extent([(0.0, 0.0, math.pi / 4)])
    assert abs(one - math.sqrt(2)) < 1e-15, one
    assert grid(4) == 2 and grid(5) == 3 and grid(9) == 3 and grid(1) == 1

    a, b = sqrt_bounds(2, 20)
    assert a * a < 2 < b * b, (a, b)
    lo, hi = score_enclosure({4: 2.0})
    assert lo <= 0 <= hi                      # L = sqrt(4) => row score 0
    lo2, hi2 = score_enclosure({2: 2.0})
    assert lo2 > 0                            # 2/sqrt(2) - 1 = sqrt(2) - 1 > 0

    # the digits are counted, not rounded: a width of 1e-13 decides 12, not 13
    assert determined_digits(Fraction(0), Fraction(1, 10 ** 13)) == 12
    assert determined_digits(Fraction(0), Fraction(1, 10 ** 25)) == 20
    assert determined_digits(Fraction(0), Fraction(9, 10)) == 0

    # sensitivity is a bound in L, and it is the reciprocal sum, not the width.
    # sqrt(4) is exact, so that row is an equality; sqrt(2) is bracketed, so its
    # contribution is a strict upper bound (1/b < 1/sqrt(2))
    # `sqrt_bounds` closes the bracket with a+1, so even a perfect square's row is a
    # strict bound (1/b < 1/sqrt(n)); it is exact by construction, never an equality
    d = Fraction(1, 1000)
    assert score_sensitivity({4: 2.0}, d) == d / sqrt_bounds(4)[1]
    assert score_sensitivity({4: 2.0}, d) <= Fraction(1, 2000)
    # a non-square uses the *upper* end of the bracket, so the bound is strict
    lo2, hi2 = sqrt_bounds(2)
    assert lo2 < hi2 < Fraction(1443, 1000)
    assert score_sensitivity({2: 2.0}, d) == d / hi2

    assert clearance_cost({4: 2.5}, [4]) == Fraction(1, 4)  # (2.5-2)/2
    lad = tie_gap_ladder({4: 2.0 + CLEARANCE / 2}, [4])
    assert lad["distinct"] == 1 and float(lad["worst_fit_residual"]) < 1e-15, lad
    print("provenance_read selftest OK (8 controls, no table read)")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    rep = read()
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(rep, f, indent=1)
    w = rep["word_census"]
    lad = rep["tie_gap_ladder"]
    print(f"[provenance] rows {rep['rows']}: {rep['beats']} beats / {rep['ties']} ties")
    print(f"[provenance] cells {rep['cells']}, rotated {rep['rotated_cells']} "
          f"({rep['rotated_cells']/rep['cells']:.1%})")
    print(f"[provenance] tightest beat: n={rep['tightest_beat_grid_minus_L'][0]['n']} "
          f"gap={rep['tightest_beat_grid_minus_L'][0]['gap']:.3e} "
          f"gain={rep['tightest_beat_grid_minus_L'][0]['gain']:.3e}; "
          f"beats below MIN_GAIN: {rep['beats_below_min_gain']}")
    print(f"[provenance] tie rows not exactly grid: {rep['ties_not_exactly_grid']} / {rep['ties']} "
          f"(L-grid in [{rep['tie_gap_min']:.3e}, {rep['tie_gap_max']:.3e}]); "
          f"{lad['distinct']} distinct over k in {lad['k_span']}, "
          f"fit {lad['fit']} residual {lad['worst_fit_residual']}")
    print(f"[provenance] score enclosure {rep['score_lo']} .. {rep['score_hi']}, "
          f"width {rep['score_width']}, decided {rep['score_decided_digits']} digits; "
          f"sensitivity to L at 1e-12: {rep['score_sensitivity_1e-12']}")
    print(f"[provenance] clearance cost on the score: {rep['clearance_cost']}")
    if w.get("available"):
        print(f"[provenance] word cells {w['word_cells']}/{w['cells']}; "
              f"rows with a non-word cell {w['blocked_rows']}/{rep['rows']}")
    else:
        print(f"[provenance] word census UNAVAILABLE: {w.get('reason')}")
    cc = rep["cross_check"]
    if cc.get("available"):
        print(f"[provenance] sqscore cross-check: {cc['rows_differing']} rows differ, "
              f"worst extent delta {cc['worst_extent_delta']}, "
              f"beats {cc['sqscore_beats']}, score {cc['sqscore_score']}")
    else:
        print(f"[provenance] sqscore cross-check UNAVAILABLE: {cc.get('reason')}")
    print(f"[provenance] wrote {os.path.relpath(LEDGER, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
