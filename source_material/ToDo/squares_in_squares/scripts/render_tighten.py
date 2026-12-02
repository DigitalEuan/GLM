#!/usr/bin/env python3
r"""render_tighten.py — D3A: re-render the imported exact rows at the smallest
inflation that passes the exact gate.

WHY THIS EXISTS.  Run 169 found that n = 260's refusal was the repository's
`1 + 1e-9` render inflation, which enlarged the catalogue pose by 1.66e-8 and
put the rendered side 2.733e-9 *above* ours (C2 is a side margin, not a score
floor).  At `1 + 2e-10` the same certificate passes with a 9.767e-9 margin.
Every other imported row was rendered at `1 + 1e-9`; this script asks whether
the same tightening is available to them.

The certificate is unchanged: the witness squares are the same Fractions, and
the render is only a decimal rounding guard.  For each row the smallest
inflation in the ladder is taken whose 10-dp/12-dp render passes the exact SAT
**and** improves the delivered side by more than 1e-9.  A row is promoted only
if both hold; the gate is run again on the merged table (channel + closure).

USAGE
    python3 scripts/render_tighten.py --check
    python3 scripts/render_tighten.py --apply
"""
from __future__ import annotations

import csv
import json
import os
import sys
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import import_house163 as H                           # noqa: E402
import import_house163_field as FH                    # noqa: E402
import sqscore as SQ                                  # noqa: E402
from bank_n260 import render_at                       # noqa: E402
from provenance_repair import state_digest            # noqa: E402

SRC = ROOT / "workspace/sources/house163"
OUT = ROOT / "workspace/push/render_tighten.json"
BACKUP = ROOT / "workspace/push/submission_before_tighten.csv"
C2 = H.C2_FLOOR                                        # 1e-9, a *side* margin

#: smallest first; each is 1 + k/1e10.  n = 260 showed 1e-10 can break a
#: contact, so the ladder starts at 2e-10, the first passing value there.
INFLATIONS = [F(10 ** 10 + k, 10 ** 10) for k in (2, 3, 5, 7, 10)]


def imported_rows():
    """(n, src) of every imported exact row that has a witness file."""
    out = []
    h = json.load(open(ROOT / "workspace/push/import_house163.json"))
    for r in h["rows"]:
        if r.get("applied") and not str(r.get("src", "")).startswith("chain3"):
            out.append((r["n"], r["src"]))
    f = json.load(open(ROOT / "workspace/push/import_house163_field.json"))
    for r in f["rows"]:
        if r.get("applied"):
            out.append((r["n"], r["src"]))
    return sorted(out)


def witness_squares(n: int):
    path = SRC / f"n-{n}.yaml"
    text = path.read_text()
    if "kind: algebraic-number-field" in text:
        parsed = FH.parse_field(path)
        a = FH.real_root(parsed[1], parsed[2])
        squares, diag = FH.read_squares(parsed, a)
        return squares, diag
    _, _, squares = H.parse_witness(path)
    return squares, None


def main() -> int:
    apply = "--apply" in sys.argv
    per = H.delivered()
    rows, promote = [], {}

    for n, src in imported_rows():
        squares, diag = witness_squares(n)
        cur = H.verify(H.pose_from_state(per[n]))[2]
        rec = {"n": n, "src": src, "delivered_f": float(cur),
               "witness_ok": True, "attempts": []}
        chosen = None
        for inflate in INFLATIONS:
            cells, pose = render_at(squares, inflate)
            ok, slack, side, at = H.verify(pose)
            a = {"inflate": float(inflate - 1), "legal": bool(ok),
                 "min_slack_f": float(slack) if slack is not None else None,
                 "at": at}
            if ok:
                margin = cur - side
                a.update({"rendered_side_f": float(side),
                          "side_margin_f": float(margin),
                          "c2": bool(margin > C2)})
            rec["attempts"].append(a)
            if ok and (cur - side) > C2:
                chosen = (cells, side, a)
                break
        if chosen is None:
            best = [a for a in rec["attempts"] if a["legal"]]
            rec["applied"] = False
            rec["why"] = ("no inflation passes the exact gate" if not best else
                          "best C2 side margin <= 1e-9: no genuine side gain")
            print(f"  n={n:4d}: keep {float(cur):.9f}  "
                  f"({rec['why']})", flush=True)
        else:
            cells, side, a = chosen
            gain = (H.dec_of(cur) - H.dec_of(side)) / H.dec_of(n).sqrt()
            rec.update({"applied": True, "cells": cells,
                        "rendered_side_f": float(side),
                        "side_gain_f": float(cur - side),
                        "gain": float(gain),
                        "new_L": f"{H.dec_of(side):.39f}"})
            promote[n] = rec
            print(f"  n={n:4d}: {float(cur):.15f} -> {float(side):.15f}  "
                  f"side gain {float(cur - side):+.3e}  "
                  f"slack {a['min_slack_f']:+.1e}  score {float(gain):+.3e}",
                  flush=True)
        rows.append(rec)

    print(f"\n{len(promote)} of {len(rows)} witnessed imported rows improve; "
          f"score +{sum(r['gain'] for r in promote.values()):.3e}")
    ledger = {"rows": rows, "promoted": sorted(promote),
              "score_gain_f": sum(r["gain"] for r in promote.values()),
              "dry_run": not apply}
    if not apply or not promote:
        json.dump(ledger, open(OUT, "w"), indent=1)
        print("ledger ->", OUT.relative_to(ROOT))
        return 0

    tab = json.load(open(H.TAB))
    for n, rec in promote.items():
        r = tab[str(n)]
        r["L"] = rec["new_L"]
        r["L_model"] = rec["rendered_side_f"]
        r["state"] = [[float(a), float(b), float(c)] for a, b, c in rec["cells"]]
        r["state_src"] = "submission.csv"
        r["state_digest"] = state_digest(r["state"])

    live = {m: [(F(a), F(b), F(c)) for a, b, c in per[m]] for m in per}
    for n, rec in promote.items():
        live[n] = [(F(a), F(b), F(c)) for a, b, c in rec["cells"]]
    chains = []
    for _ in range(4):
        vs = H.violations(tab)
        if not vs:
            break
        for target, base in vs:
            c = H.chain_convert(live, base, target, float(tab[str(target)]["L"]))
            if c is None:
                continue
            chains.append(c)
            tab[str(target)] = {"L": c["new_L"], "L_model": c["rendered_side_f"],
                                "state": c["state"], "src": c["src"],
                                "state_src": "submission.csv",
                                "state_digest": state_digest(c["state"])}
            live[target] = [(F(a), F(b), F(c)) for a, b, c in c["cells"]]
    above = len(H.violations(tab))
    closure = H.closure_count(tab)
    print(f"channel: {above} above the chain envelope, {closure} closed")
    assert above == 0 and closure == 0

    with open(H.SUB, newline="") as f:
        data = list(csv.reader(f))
    hdr, body = data[0], data[1:]
    with open(BACKUP, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(data)
    by_n = {}
    for i, row in enumerate(body):
        by_n.setdefault(int(row[1]), []).append(i)
    for n, rec in promote.items():
        ix = by_n[n]
        assert len(ix) == n
        for k, i in enumerate(ix):
            x, y, a = rec["cells"][k]
            body[i][0] = str(k)
            body[i][3], body[i][4], body[i][5] = x, y, a
    tmp = H.SUB.with_suffix(".csv.tmp")
    with open(tmp, "w", newline="") as f:
        w = csv.writer(f, lineterminator="\n")
        w.writerow(hdr)
        w.writerows(body)
    os.replace(tmp, H.SUB)
    tmp = H.TAB.with_suffix(".json.tmp")
    json.dump(tab, open(tmp, "w"), indent=1)
    os.replace(tmp, H.TAB)

    after = SQ.load()
    s = SQ.summarise(after)
    worst = max(abs(float(tab[str(m)]["L"]) - SQ.extent(after[m]))
                for m in range(1, 1001))
    ledger["channel"] = {"above_chain_envelope": above,
                         "closure_improvements": closure,
                         "chain_rows": [c["n"] for c in chains]}
    # keep the import ledgers' applied sides current, so cert_tally's import
    # check stays a statement about the row now in the table (run 170)
    for name in ("import_house163.json", "import_house163_field.json"):
        path = ROOT / "workspace/push" / name
        led = json.load(open(path))
        hit = 0
        for r in led["rows"]:
            if r.get("applied") and r["n"] in promote:
                r["new_L"] = promote[r["n"]]["new_L"]
                r["rendered_side_f"] = promote[r["n"]]["rendered_side_f"]
                r["tightened"] = "re-rendered at 2e-10 by render_tighten.py"
                hit += 1
        led["note_tighten"] = (f"{hit} rows re-rendered at 1+2e-10 by "
                               f"render_tighten.py; new_L updated to the applied side")
        json.dump(led, open(path, "w"), indent=1)
    ledger["score_after"] = {k: str(v) for k, v in s.items()}
    ledger["d0_max"] = worst
    print(f"table: score {s['score']:.12f}, beats {s['beats']}, grid {s['grid']}, "
          f"rows {s['rows']}, D0 {worst:.2e}")
    assert worst <= 1e-9
    json.dump(ledger, open(OUT, "w"), indent=1)
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
