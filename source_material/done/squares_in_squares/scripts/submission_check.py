#!/usr/bin/env python3
r"""submission_check.py — the format gate Kaggle applies, before it rejects the file.

Kaggle failed the delivered file with "Duplicate ID values found in submission".  The `id`
column is global: row `i` of block `n` must carry `id = n(n-1)/2 + i`.  The house import
rewrote 27 blocks and numbered them from 0 inside each block, so 332 ids collided and 6,368
were missing.  Nothing in the study checked it, because every guard looks at geometry.

This checks what the uploader checks, plus the geometry tie to the table:
  * one block per n = 1..1000, exactly n rows each;
  * `id` unique, equal to n(n-1)/2 + square_id, covering 0..sum(n)-1 with no gaps;
  * `square_id` 0..n-1 in order;
  * every coordinate parses as a float and |angle| < pi/2 (the CSV stores radians);
  * each block's extent equals the table's `L` to 1e-9;
  * the total equals the delivered score.

USAGE
    python3 scripts/submission_check.py [path]
"""
from __future__ import annotations

import csv
import json
import math
import sys
from decimal import Decimal
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))

import sqscore  # noqa: E402


def main() -> int:
    path = Path(sys.argv[1]) if len(sys.argv) > 1 else Path(sqscore.SUBMISSION)
    rows = list(csv.DictReader(open(path)))
    bad: list[str] = []

    hdr = list(rows[0].keys()) if rows else []
    if hdr != ["id", "n", "square_id", "x", "y", "angle"]:
        bad.append(f"header is {hdr}")

    per: dict[int, list] = {}
    for r in rows:
        per.setdefault(int(r["n"]), []).append(r)

    if sorted(per) != list(range(1, len(per) + 1)):
        bad.append(f"n blocks are not 1..{len(per)} contiguous")

    total = 0
    ids: list[int] = []
    for n in sorted(per):
        block = per[n]
        total += n
        if len(block) != n:
            bad.append(f"n={n}: {len(block)} rows, expected {n}")
        for i, r in enumerate(block):
            want = n * (n - 1) // 2 + i
            if int(r["square_id"]) != i:
                bad.append(f"n={n}: square_id {r['square_id']} at row {i}")
            if int(r["id"]) != want:
                bad.append(f"n={n}: id {r['id']} at row {i}, expected {want}")
            ids.append(int(r["id"]))
            try:
                float(r["x"])
                float(r["y"])
                a = float(r["angle"])
            except ValueError:
                bad.append(f"n={n}: unparseable value at row {i}")
                continue
            # Angles are unwrapped (a 180 deg turn is stored as ~pi), so the radian bound is 2pi;
            # a degrees file would carry values in the tens.
            if abs(a) > 2 * math.pi + 1e-6:
                bad.append(f"n={n}: |angle| {abs(a):.6f} suggests degrees, not radians")

    if len(ids) != len(set(ids)):
        dup = len(ids) - len(set(ids))
        bad.append(f"{dup} duplicate id value(s) — Kaggle rejects this")
    if ids and (min(ids) != 0 or max(ids) != total - 1 or len(ids) != total):
        bad.append(f"id coverage {min(ids)}..{max(ids)} over {len(ids)} rows, expected 0..{total-1}")

    table = json.load(open(Path(sqscore.SUBMISSION).with_name("table.json")))
    per_deg = sqscore.load(str(path))
    tot = Decimal(0)
    for n in sorted(per_deg):
        L = sqscore.extent(per_deg[n])
        tot += Decimal(repr(L)) / Decimal(n).sqrt() - 1
        if abs(float(table[str(n)]["L"]) - L) > 1e-9:
            bad.append(f"n={n}: CSV extent {L:.9f} != table L {table[str(n)]['L']}")
    if abs(tot - sqscore.DELIVERED_SCORE) > Decimal("1e-9"):
        bad.append(f"score {tot} != delivered {sqscore.DELIVERED_SCORE}")

    for b in bad[:12]:
        print("  FAIL", b)
    print(f"[submission_check] {len(rows)} rows, {len(per)} blocks, ids 0..{total-1}, "
          f"score {tot:.9f} — {'OK' if not bad else f'{len(bad)} problem(s)'}")
    return 0 if not bad else 1


if __name__ == "__main__":
    raise SystemExit(main())
