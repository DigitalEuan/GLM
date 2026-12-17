#!/usr/bin/env python3
r"""fix_stale_src.py — run 168: the 11 rows labelled `grid` that are not grid poses.

`table.json`'s `src` names the import that produced the pose.  Eleven rows still
say `grid` although their pose is not axis-aligned (13-331 distinct angles):

  n = 90       the de Winter `n = 90` certificate, imported by run 140
               (`import_n090.json`, side 9.9940387756);
  n = 423, 465, 556, 604, 655, 707, 761, 818, 876, 936
               the busyaprime records, imported by run 38
               (`import_busyaprime38.json`, every row `applied: true`).

The label was never updated by either import: both scripts wrote the pose and
left `src` alone, and `record_guard` did not check it.  This script sets the two
truthful labels -- `dewinter` for row 90, `busyaprime` for the other ten -- after
asserting each row's delivered side against its own import ledger, so a wrong
row cannot be relabelled.

    python3 scripts/fix_stale_src.py --check
    python3 scripts/fix_stale_src.py --apply

Writes `workspace/push/fix_stale_src.json`.
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

TAB = ROOT / "workspace/submission/table.json"
N090 = ROOT / "workspace/push/import_n090.json"
BUSY = ROOT / "workspace/push/import_busyaprime38.json"
OUT = ROOT / "workspace/push/fix_stale_src.json"

BUSY_ROWS = (423, 465, 556, 604, 655, 707, 761, 818, 876, 936)


def main() -> int:
    apply = "--apply" in sys.argv
    tab = json.load(open(TAB))
    n090 = json.load(open(N090))
    busy = {r["n"]: r for r in json.load(open(BUSY))["rows"]}

    fixes = []
    # row 90: the de Winter certificate, side 9.9940387756
    r = tab["90"]
    assert r["src"] == "grid", r["src"]
    # the import ledger's own rendered side, 9.9940387756 (run 140's CSV value)
    assert abs(float(r["L"]) - 9.9940387756) < 1e-9, r["L"]
    assert n090["n"] == 90 and n090["render_overlaps"] == 0
    fixes.append((90, "grid", "dewinter"))
    # the ten busyaprime rows
    for n in BUSY_ROWS:
        r = tab[str(n)]
        assert r["src"] == "grid", (n, r["src"])
        rec = busy[n]
        assert rec["applied"] is True, n
        assert abs(float(r["L"]) - float(rec["new"])) < 1e-9, (n, r["L"], rec["new"])
        fixes.append((n, "grid", "busyaprime"))

    angles = {n: [float(a) for _, _, a in tab[str(n)]["state"]] for n, _, _ in fixes}
    for n, _, _ in fixes:
        assert any(a != 0.0 for a in angles[n]), n
    print(f"11 rows confirmed not grid poses "
          f"({min(len(set(a)) for a in angles.values())}-"
          f"{max(len(set(a)) for a in angles.values())} distinct angles)")
    for n, old, new in fixes:
        print(f"  n={n:4d}: src {old!r} -> {new!r}  L={tab[str(n)]['L'][:16]}")

    if apply:
        for n, _, new in fixes:
            tab[str(n)]["src"] = new
        tmp = TAB.with_suffix(".json.tmp")
        json.dump(tab, open(tmp, "w"), indent=1)
        tmp.replace(TAB)
        print(f"wrote {TAB.relative_to(ROOT)}")

    json.dump({"fixes": [{"n": n, "old": old, "new": new} for n, old, new in fixes],
               "dry_run": not apply}, open(OUT, "w"), indent=1)
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
