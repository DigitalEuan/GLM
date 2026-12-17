#!/usr/bin/env python3
r"""cert_tranche.py — D3B: pick the next certification tranche and run it.

The 323 CSV-only beats have no certificate.  This selects the next slice the
director asked for — the uncertified two-class (c = 2) rows and the lowest-n
uncertified beats — writes the selection to `workspace/push/cert_tranche.json`,
and prints the row list that `frozen_opt.py --rows` should take.  The LP itself
stays in `frozen_opt.py` (one instrument, one ledger).

    python3 scripts/cert_tranche.py            # write the selection, print it
    python3 scripts/cert_tranche.py --n 16     # cap the tranche
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent

TALLY = ROOT / "workspace/push/cert_tally.json"
REVIEW = ROOT / "workspace/push/fivek_review.json"
CENSUS = ROOT / "workspace/push/row_census.json"
OUT = ROOT / "workspace/push/cert_tranche.json"


def main() -> int:
    cap = 12
    if "--n" in sys.argv:
        cap = int(sys.argv[sys.argv.index("--n") + 1])
    tally = json.load(open(TALLY))
    review = json.load(open(REVIEW))
    rows = {r["n"]: r for r in review["census"]["rows"]}
    census = {r["n"]: r for r in json.load(open(CENSUS))["rows"]}
    certified = set(tally["frozen_valid"]) | set(tally["imported"])
    open_beats = sorted(n for n, r in census.items()
                        if r["beat"] and n not in certified)
    two = [n for n in open_beats if rows[n].get("c") == 2]
    picks = []
    for n in two[: cap // 2]:                        # the two-class half
        picks.append(n)
    for n in open_beats:                             # then lowest n, any class
        if len(picks) >= cap:
            break
        if n not in picks:
            picks.append(n)
    picks = sorted(picks)
    missing = [n for n in picks if not census[n]["beat"]]
    assert not missing, missing

    ledger = {
        "note": "next D3 slice: uncertified c = 2 rows first, then the lowest-n "
                "uncertified beats; run frozen_opt.py --rows with `rows`",
        "certified_before": {"frozen_valid": len(tally["frozen_valid"]),
                             "imported": len(tally["imported"]),
                             "union": len(certified),
                             "rest": len(open_beats)},
        "open_two_class": len(two), "open_beats": len(open_beats),
        "rows": picks,
        "classes": {str(n): rows[n].get("c") for n in picks},
        "command": "python3 scripts/frozen_opt.py --rows " +
                   ",".join(str(n) for n in picks),
    }
    json.dump(ledger, open(OUT, "w"), indent=1)
    print(f"uncertified beats {len(open_beats)}; of them two-class {len(two)}")
    print("tranche:", picks)
    print("classes:", {n: rows[n].get("c") for n in picks})
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
