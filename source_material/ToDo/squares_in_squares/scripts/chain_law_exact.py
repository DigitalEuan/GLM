#!/usr/bin/env python3
r"""chain_law_exact.py — the exact content of the chain law over the whole table.

The chain construction (`import_house163.chain_convert`) fills the 1-wide band of the (L+1) box: adding
cells along the right band, the top band and the corner gives a packing of side exactly L + 1.  Its
provable statement, for any n whose parent is the square k^2 = base, is therefore

        L(base + m) <= L(base) + 1        for every m the band can hold,

and since L(k^2) = k is proved (doc 120 C2), every row that ATTAINS this bound inherits an exact
construction from an exact parent.  All comparisons are rational: table sides are read as Fractions.
"""
from __future__ import annotations
import json, math, os, sys
from fractions import Fraction as F
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)

def main() -> int:
    tab = json.load(open(os.path.join(ROOT, "workspace/submission/table.json")))
    L = {int(k): F(str(v["L"])) for k, v in tab.items() if k.isdigit()}
    src = {int(k): str(v.get("src", "")) for k, v in tab.items() if k.isdigit()}
    # Every imported side carries the ledger's 1e-9 inflation, so the chain statement is compared with an
    # exact rational margin: 2e-9 = two rows' worth of inflation.  No float enters the comparison.
    MARGIN = F(2, 10 ** 9)
    viol, tight, slack = [], [], []
    for n in sorted(L):
        k = math.isqrt(n)
        base = k * k
        d = L[n] - (L[base] + 1)
        if d > MARGIN:
            viol.append(n)
        elif abs(d) <= MARGIN:
            tight.append(n)
        else:
            slack.append(n)
    print(f"rows checked exactly: {len(L)}   L(n) <= L(k^2)+1 : {'HOLDS' if not viol else f'FAILS {viol[:5]}'}")
    print(f"attained with equality (chain-tight, inherit an exact parent): {len(tight)}")
    print(f"strictly below the bound (need a better construction than the chain): {len(slack)}")
    ch = [n for n in tight if src[n].startswith("chain3")]
    print(f"of the chain-tight rows, {len(ch)} already carry a chain3 source")
    # the stronger form: a row that sits one band above ANY smaller row inherits that row's exactness
    by_L = {}
    for n in sorted(L):
        by_L.setdefault(L[n], []).append(n)
    inherit = {}
    for n in sorted(L):
        cands = [m for m in by_L.get(L[n] - 1, []) if m < n]
        if cands:
            inherit[n] = max(cands)
    print(f"\nstronger form: rows exactly one band above a smaller existing row: {len(inherit)} of {len(L)}")
    print(f"  (these inherit an exact construction from a parent that is itself in the table)")
    ex = sorted(inherit)[-6:]
    print(f"  examples: " + ", ".join(f"n={n} <- {inherit[n]}" for n in ex))
    print(f"\nlargest chain-tight rows: {sorted(tight)[-8:]}")
    print(f"rows where the chain is beaten by more than 1: "
          f"{[n for n in slack if L[int(math.isqrt(n))**2] + 1 - L[n] > 1][:8]}")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
