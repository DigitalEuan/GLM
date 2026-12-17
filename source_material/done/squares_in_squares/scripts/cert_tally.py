#!/usr/bin/env python3
r"""cert_tally.py — doc 121 D3: the certificate ledger, re-tallied after runs 168–169.

The D3 sentence read "231 of 555 beats carry a frozen-angle certificate and 27
carry an imported exact one; 324 beating rows rest on the decimal CSV".  That
framing double-counts: the 27 imported rows were themselves part of the 231
(they had been certified at their *pre-import* sides), so the two sources
overlap and the union was 232, not 258.

A frozen-angle certificate is issued for the declared angles **at a side**: it
says the LP is infeasible at `L0 - eps` for that declaration.  When an import
replaces the pose and the side, the old certificate no longer speaks about the
delivered row.  After runs 168–169, 30 of the 231 are stale — the 26 house rows
of run 163 plus n = 179, 202, 263 (run 168) and n = 260 (run 169) — and every
one of the 30 carries an imported exact certificate instead.

The tally over the current table:
  * frozen-valid   `frozen_opt.json` certified, and `|L0 - L| <= 1e-9`
  * frozen-stale   certified, but the delivered side has moved
  * imported-exact the catalogue batch: 26 house rows + the chain row n = 332 +
                   the three field rows + n = 260, each checked against its own
                   import ledger (all are beats, all sides match)
  * union / rest    over the 555 current beats

    python3 scripts/cert_tally.py [--write]

Writes `workspace/push/cert_tally.json` only with --write.
"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
TAB = ROOT / "workspace/submission/table.json"
FROZEN = ROOT / "workspace/push/frozen_opt.json"
HOUSE = ROOT / "workspace/push/import_house163.json"
FIELD = ROOT / "workspace/push/import_house163_field.json"
N260 = ROOT / "workspace/push/bank_n260.json"
OUT = ROOT / "workspace/push/cert_tally.json"

TOL = 1e-9


def tally() -> dict:
    """The certificate ledger record, computed from the delivered table.

    Separated from `main()` in run 177 so `record_guard`'s regime rule can read the
    union without parsing printed text.  The assertions and the arithmetic are the
    run-170 ones, unchanged; this function prints nothing.
    """
    tab = json.load(open(TAB))
    L = {int(k): float(v["L"]) for k, v in tab.items()}
    K = {n: math.ceil(math.sqrt(n)) for n in L}
    beats = {n for n in L if L[n] < K[n]}

    frozen = json.load(open(FROZEN))
    issued = [r for r in frozen["rows"] if r.get("certified")]
    valid = {r["n"] for r in issued if abs(r["L0"] - L[r["n"]]) <= TOL}
    stale = [r for r in issued if abs(r["L0"] - L[r["n"]]) > TOL]

    imported = {}
    house = json.load(open(HOUSE))
    for r in house["rows"]:
        if r.get("applied"):
            imported[r["n"]] = r["new_L"]
    field = json.load(open(FIELD))
    for r in field["rows"]:
        if r.get("applied"):
            imported[r["n"]] = r["new_L"]
    n260 = json.load(open(N260))
    assert n260.get("applied"), "n = 260 is not banked"
    imported[260] = n260["chosen"]["new_L"]

    for n, new_L in imported.items():
        assert n in beats, f"imported row {n} is not a beat"
        assert abs(L[n] - float(new_L)) <= TOL, (n, L[n], new_L)
    assert all(n in imported for n in (r["n"] for r in stale)), \
        "a stale frozen certificate is not covered by an import"

    union = valid | set(imported)
    rest = beats - union
    assert len(valid) + len(imported) == len(union), "the sources overlap"
    return {"beats": len(beats), "frozen_issued": len(issued),
            "frozen_valid": sorted(valid), "frozen_stale": sorted(
                ({"n": r["n"], "L0": r["L0"], "L_now": L[r["n"]]} for r in stale),
                key=lambda r: r["n"]),
            "imported": sorted(imported), "union": len(union),
            "rest": len(rest), "max_n_frozen": max(valid),
            "max_n_imported": max(imported)}


def main() -> int:
    rec = tally()
    print(f"beats {rec['beats']}")
    print(f"frozen certificates issued {rec['frozen_issued']}; "
          f"valid {len(rec['frozen_valid'])}; stale {len(rec['frozen_stale'])}")
    print("  stale: " + ", ".join(f"n={r['n']} ({r['L0']:.6f} -> {r['L_now']:.6f})"
                                  for r in rec["frozen_stale"]))
    print(f"imported exact {len(rec['imported'])}: "
          + ", ".join(str(n) for n in rec["imported"]))
    print(f"union {rec['union']} of {rec['beats']} beats; {rec['rest']} rest on "
          f"the decimal CSV")
    print(f"max n: frozen {rec['max_n_frozen']}; imported {rec['max_n_imported']}")
    if "--write" in sys.argv:
        json.dump(rec, open(OUT, "w"), indent=1)
        print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
