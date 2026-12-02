#!/usr/bin/env python3
r"""wobble_exact.py — the exact read of the delta-sigma accumulator (Round 7 revisited).

Created 1 December 2026. Last altered 2 December 2026 (review pass: the stored
column's shape is validated and its rule re-derived from scratch, the decade sweep
now covers the last decade, the ledger records the input digest).

WHY THIS EXISTS.  `r7_wobble.py` reports the wobble as a set of milestone ratios —
`|D(n)|/sqrt(n)` at n = 100, 1e3, 1e4, 1e5, 1e6 — computed in float64 with
`np.sqrt`, and the Round 7 summary then quotes the *interval* "0.40 to 1.54" as if
it were a bound on the ratio. Both endpoints are point values at chosen milestones,
not bounds: 0.40 is |D(100)|/10 and 1.54 is |D(1e6)|/1000. The accumulator
D(n) = 2*sum(a(i)) - n is an exact integer at every n, so the supremum of
|D(n)|/sqrt(n) is exactly decidable — compare D_i^2 * n_j against D_j^2 * n_i in
integers, never a float — and so is a pointwise exponent claim
(|D| <= n^(a/b) iff |D|^b <= n^a).

This instrument reports:

  1. the window supremum of |D|/sqrt(n) as an exact Fraction D^2/n, with the n
     that attains it, for every window and every decade (the last one included) —
     so growth of the sup is visible rather than hidden by milestone sampling;
  2. the count of n at which the ratio exceeds each threshold, so a quoted
     interval can be checked against the sample it came from;
  3. exact pointwise exponent tests, which is what a growth-rate claim is;
  4. D(N)/N as an exact Fraction (the density, not a float);
  5. a regeneration check: the first K cells re-derived from Rule 30 itself and
     compared to the stored column (D20's "a stored file may be read only if a
     regenerator exists" applied to this study's one input).

    python3 scripts/wobble_exact.py --selftest
    python3 scripts/wobble_exact.py --check
    python3 scripts/wobble_exact.py            # --check, the historical default
"""
from __future__ import annotations

import hashlib
import json
import math
import os
import struct
import sys
from fractions import Fraction

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
NPY = os.path.join(ROOT, "data/cc_1M.npy")
LEDGER = os.path.join(ROOT, "data/r7_wobble_exact.json")

#: the five milestones `r7_wobble.py` samples, kept so its interval is reproducible
R7_MILESTONES = (100, 1000, 10_000, 100_000, 1_000_000)
#: cells re-derived from the rule in the regeneration check
REGEN_CELLS = 512


def _header(raw: bytes) -> tuple[int, tuple[int, ...], str]:
    """(data offset, shape, dtype descriptor) from a .npy header."""
    if raw[:6] != b"\x93NUMPY":
        raise ValueError("not a .npy file")
    major = raw[6]
    if major == 1:
        hlen = struct.unpack("<H", raw[8:10])[0]
        start = 10 + hlen
    else:
        hlen = struct.unpack("<I", raw[8:12])[0]
        start = 12 + hlen
    text = raw[8:start].decode("latin1")
    head = text.split("{", 1)[1].rsplit("}", 1)[0]
    descr = head.split("'descr':", 1)[1].split(",", 1)[0].strip().strip("'").strip('"')
    shape_txt = head.split("'shape':", 1)[1].split("(", 1)[1].split(")", 1)[0]
    shape = tuple(int(s) for s in shape_txt.replace(",", " ").split())
    return start, shape, descr


def load_center_column(path: str = NPY) -> list[int]:
    """Read the stored centre column without numpy, validating shape and dtype."""
    raw = open(path, "rb").read()
    start, shape, descr = _header(raw)
    if descr not in ("|u1", "<u1", "u1"):
        raise ValueError(f"expected uint8 data, header says {descr!r}")
    n = 1
    for s in shape:
        n *= s
    data = raw[start:start + n]
    if len(data) != n:
        raise ValueError(f"header promises {n} cells, file holds {len(data)}")
    return list(data)


def digest(path: str = NPY) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for block in iter(lambda: f.read(1 << 20), b""):
            h.update(block)
    return h.hexdigest()


def accumulator(cc: list[int]) -> list[int]:
    """D(n) = 2 * (number of ones in a(0..n-1)) - n, exact integers."""
    out = []
    s = 0
    for i, v in enumerate(cc, 1):
        s += v
        out.append(2 * s - i)
    return out


def rule30_center(k: int) -> list[int]:
    """The first `k` centre cells, from Rule 30 itself (a single black seed)."""
    width = 2 * k + 1
    mask = (1 << width) - 1
    row = 1 << k
    out = []
    for _ in range(k):
        out.append((row >> k) & 1)
        row = (((row << 1) ^ (row | (row >> 1))) & mask)
    return out


def sup_ratio(absD: list[int], lo: int, hi: int) -> tuple[int, int, Fraction]:
    """(n, |D(n)|, D^2/n) maximising |D|/sqrt(n) over lo..hi, in integers only.

    Strict `>` keeps the *first* argmax, so the witness is deterministic.
    """
    best, bestD = lo, absD[lo - 1]
    for n in range(lo, hi + 1):
        d = absD[n - 1]
        if d * d * best > bestD * bestD * n:      # d/sqrt(n) > bestD/sqrt(best)
            best, bestD = n, d
    return best, bestD, Fraction(bestD * bestD, best)


def count_above(absD: list[int], thr_num: int, thr_den: int) -> int:
    """|D(n)|/sqrt(n) > thr_num/thr_den  <=>  |D|^2 * den^2 > num^2 * n."""
    a, b = thr_num * thr_num, thr_den * thr_den
    return sum(1 for n, d in enumerate(absD, 1) if d * d * b > a * n)


def pointwise_power_holds(absD: list[int], a: int, b: int) -> int | None:
    """First n breaking |D(n)| <= n^(a/b), or None if it holds throughout."""
    for n, d in enumerate(absD, 1):
        if d ** b > n ** a:
            return n
    return None


def decades(n: int) -> list[tuple[int, int]]:
    """Every full decade plus the last partial one, so no n is left out."""
    out, lo = [], 1
    while lo <= n:
        hi = min(lo * 10 - 1, n)
        out.append((lo, hi))
        lo *= 10
    return out


def read(path: str = NPY) -> dict:
    cc = load_center_column(path)
    D = accumulator(cc)
    absD = [abs(x) for x in D]
    N = len(cc)
    windows = {}
    for hi in (10, 100, 1000, 10000, 100000, N):
        n, d, frac = sup_ratio(absD, 1, hi)
        windows[str(hi)] = {"argmax_n": n, "absD": d,
                            "sup_squared": f"{frac.numerator}/{frac.denominator}",
                            "sup_ratio": float(frac) ** 0.5}
    decs = {}
    for lo, hi in decades(N):
        n, d, frac = sup_ratio(absD, lo, hi)
        decs[f"[{lo},{hi}]"] = {"argmax_n": n, "absD": d,
                                "sup_ratio": float(frac) ** 0.5}
    sup_n, sup_d, sup_frac = sup_ratio(absD, 1, N)
    density = Fraction(sum(cc), N)
    regen = rule30_center(REGEN_CELLS)
    return {
        "instrument": "wobble_exact.py",
        "input": {"path": os.path.relpath(path, ROOT), "sha256": digest(path),
                  "cells": N},
        "regeneration": {"checked_cells": REGEN_CELLS,
                         "matches_rule30": regen == cc[:REGEN_CELLS]},
        "cells": N,
        "ones": sum(cc),
        "density": f"{density.numerator}/{density.denominator}",
        "density_minus_half": f"{(density - Fraction(1, 2)).numerator}/"
                              f"{(density - Fraction(1, 2)).denominator}",
        "D_at_N": D[-1],
        "window_sup": windows,
        "decade_sup": decs,
        "overall_sup": {"argmax_n": sup_n, "absD": sup_d,
                        "sup_squared": f"{sup_frac.numerator}/{sup_frac.denominator}",
                        "sup_ratio": float(sup_frac) ** 0.5},
        "attaining_sup": sum(1 for n in range(1, N + 1)
                             if absD[n - 1] * absD[n - 1] == sup_frac * n),
        "count_ratio_above": {
            "1.54": count_above(absD, 154, 100),
            "1.6": count_above(absD, 16, 10),
            "1.7": count_above(absD, 17, 10),
            "2.0": count_above(absD, 2, 1),
        },
        "pointwise_power": {f"{a}/{b}": pointwise_power_holds(absD, a, b)
                            for a, b in [(1, 2), (3, 4), (4, 5), (5, 6),
                                         (7, 8), (9, 10)]},
        "milestones_reported_by_r7": {
            str(m): {"ratio": absD[m - 1] / math.sqrt(m),
                     "running_sup": float(sup_ratio(absD, 1, m)[2]) ** 0.5}
            for m in R7_MILESTONES if m <= N},
    }


def _rule30_rows(k: int) -> list[int]:
    """The same centre column by the rule written as an index-addressed array.

    Independent of the bit-packed `rule30_center`, so the two together pin the
    orientation (which neighbour is `left`) rather than assuming it.
    """
    row = [0] * k + [1] + [0] * k
    out = []
    for _ in range(k):
        out.append(row[k])
        nxt = [0] * len(row)
        for i in range(1, len(row) - 1):
            nxt[i] = row[i - 1] ^ (row[i] | row[i + 1])
        row = nxt
    return out


def selftest() -> int:
    assert accumulator([1, 0, 1, 1]) == [1, 0, 1, 2]
    absD = [1, 0, 1, 2]
    n, d, frac = sup_ratio(absD, 1, 4)
    assert (n, d) == (1, 1) and frac == 1, (n, d, frac)   # 1/1 = 2/2 = 1, first wins
    assert pointwise_power_holds([1, 2], 1, 2) == 2       # 2 > sqrt(2)
    assert pointwise_power_holds([1, 1, 1, 1], 9, 10) is None
    assert count_above([1, 0, 1, 2], 1, 1) == 0           # no |D| > n, strict
    assert count_above([1, 0, 1, 2], 1, 2) == 3           # n = 1, 3, 4
    # the decade sweep covers the last partial decade
    assert decades(1000) == [(1, 9), (10, 99), (100, 999), (1000, 1000)], decades(1000)
    # the regeneration is the rule, not a table: the bit-packed and the
    # index-addressed implementations must agree (control on the orientation)
    assert rule30_center(12) == _rule30_rows(12), (rule30_center(12), _rule30_rows(12))
    print("wobble_exact selftest OK (9 controls, no data file read)")
    return 0


def main() -> int:
    if "--selftest" in sys.argv:
        return selftest()
    rep = read()
    if not rep["regeneration"]["matches_rule30"]:
        print("[wobble] REFUSED: the stored column does not match Rule 30 on its "
              f"first {REGEN_CELLS} cells")
        return 1
    os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
    with open(LEDGER, "w") as f:
        json.dump(rep, f, indent=1)
    s = rep["overall_sup"]
    print(f"[wobble] cells {rep['cells']}, ones {rep['ones']}, "
          f"density {rep['density']} = {rep['ones']/rep['cells']:.6f}, "
          f"regeneration OK on {REGEN_CELLS} cells")
    print(f"[wobble] sup |D|/sqrt(n) on [1,{rep['cells']}]: {s['sup_ratio']:.4f} "
          f"at n = {s['argmax_n']} (|D| = {s['absD']}, D^2/n = {s['sup_squared']}, "
          f"attained {rep['attaining_sup']}x)")
    for hi, w in rep["window_sup"].items():
        print(f"   window [1,{hi:>7}]: {w['sup_ratio']:.4f} at n={w['argmax_n']}")
    for k, v in rep["decade_sup"].items():
        print(f"   decade {k:>12}: {v['sup_ratio']:.4f} at n={v['argmax_n']}")
    for k, v in rep["count_ratio_above"].items():
        print(f"   n with |D|/sqrt(n) > {k}: {v}")
    for k, v in rep["pointwise_power"].items():
        print(f"   |D(n)| <= n^({k}) pointwise:", "holds" if v is None else f"fails at n={v}")
    r7 = rep["milestones_reported_by_r7"]
    print(f"   r7 milestones: ratio {[round(v['ratio'], 3) for v in r7.values()]}, "
          f"running sup {[round(v['running_sup'], 3) for v in r7.values()]}")
    print(f"[wobble] wrote {os.path.relpath(LEDGER, ROOT)}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
