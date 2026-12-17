#!/usr/bin/env python3
r"""bank_n260.py — run 169: bank n = 260 at the smallest inflation that gates.

WHY THIS EXISTS.  Run 163 refused n = 260 and printed "C2: gain ... <= 1e-9".
That label was a category error: **C2 compares sides** — the rendered side must
be more than 1e-9 *below* the delivered side — not scores.  The catalogue side
is `16633520939839760712361517061493/1e30 = 16.63352093983976`, which is
**1.2927e-8 below** our 16.633520952767, so C2 has room.

What run 163 could not do was *keep* that room: the repository's render
convention inflates the centres by `1 + 1e-9`, which enlarges the side by
`1.66e-8` and lands the rendered pose **above** our row, so the side margin is
negative.  The inflation is a rounding guard, not a law: the only requirement
is that the 10-dp/12-dp rounding does not break a contact.  This script tries
the smallest inflations (1e-10, 2e-10, 3e-10, 5e-10, 7e-10, 1e-9) and takes
the **first** whose rendered Fractions pass the exact SAT, so the row keeps as
much of its 1.29e-8 as the rounding allows.

The decision path is unchanged from `import_house163.py`:
    render at 10 dp / 12 dp  ->  exact SAT on those Fractions (4 axes a pair)
    accept iff min_slack >= 0 and delivered_side - rendered_side > 1e-9 (C2)

USAGE
    python3 scripts/bank_n260.py --check
    python3 scripts/bank_n260.py --apply
"""
from __future__ import annotations

import csv
import json
import os
import sys
from decimal import Decimal
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import import_house163 as H                           # noqa: E402
import sqscore as SQ                                  # noqa: E402
from provenance_repair import state_digest            # noqa: E402

WITNESS = ROOT / "workspace/sources/house163/n-260.yaml"
AUDIT = ROOT / "workspace/push/target_audit.json"
OUT = ROOT / "workspace/push/bank_n260.json"
BACKUP = ROOT / "workspace/push/submission_before_n260.csv"
N = 260

#: smallest first; each is 1 + k/1e10
INFLATIONS = [F(10 ** 10 + k, 10 ** 10) for k in (1, 2, 3, 5, 7, 10)]


def render_at(squares, inflate):
    """The import_house163 render with the inflation as a parameter."""
    scaled = [(x * inflate, y * inflate, c, s) for x, y, c, s in squares]
    x0, y0, _, _ = H.bbox(scaled)
    shifted = [(x - x0 + H.LIFT, y - y0 + H.LIFT, c, s) for x, y, c, s in scaled]
    cells = []
    for x, y, c, s in shifted:
        th = 2 * H._atan(H.dec_of(s / (1 + c)))
        xr = H.dec_of(x).quantize(H.QX, rounding=H.ROUND_HALF_EVEN)
        yr = H.dec_of(y).quantize(H.QX, rounding=H.ROUND_HALF_EVEN)
        ar = th.quantize(H.QA, rounding=H.ROUND_HALF_EVEN)
        cells.append((f"{xr:.{H.X_DP}f}", f"{yr:.{H.X_DP}f}", f"{ar:.{H.A_DP}f}"))
    pose = [(F(a), F(b), H.cos_dec(Decimal(c)), H.sin_dec(Decimal(c))) for a, b, c in cells]
    rx0, ry0, _, _ = H.bbox(pose)
    assert rx0 > 0 and ry0 > 0, (rx0, ry0)
    return cells, pose


def main() -> int:
    apply = "--apply" in sys.argv
    n, wside, squares = H.parse_witness(WITNESS)
    assert n == N, (n, N)
    ok0, slack0, side0, at0 = H.verify(squares)
    assert ok0, at0
    # the file's `side` is the catalogue's 30-digit reading; the pose's own bbox
    # is exact and is what the render must keep.  They differ only in the last digit.
    diff = H.dec_of(side0) - H.dec_of(wside)
    assert abs(diff) < Decimal("1e-20"), diff
    print(f"witness n={N}: side {float(wside):.18f}, pose bbox {float(side0):.18f} "
          f"(diff {diff:.1e}), legal, slack {float(slack0):+.1e}")

    per = H.delivered()
    cur = H.verify(H.pose_from_state(per[N]))[2]
    print(f"delivered side {float(cur):.15f}; catalogue {float(wside):.15f}; "
          f"side headroom {float(cur - wside):.3e}")

    attempts = []
    chosen = None
    for inflate in INFLATIONS:
        cells, pose = render_at(squares, inflate)
        ok, slack, side, at = H.verify(pose)
        rec = {"inflate": float(inflate - 1), "legal": bool(ok),
               "min_slack_f": float(slack) if slack is not None else None,
               "at": at}
        if ok:
            margin = cur - side
            gain = (H.dec_of(cur) - H.dec_of(side)) / Decimal(N).sqrt()
            rec.update({"rendered_side_f": float(side),
                        "side_margin_f": float(margin), "gain": float(gain),
                        "c2": bool(margin > H.C2_FLOOR)})
            print(f"  inflate {float(inflate - 1):.0e}: side {float(side):.15f}  "
                  f"margin {float(margin):+.3e}  slack {float(slack):+.1e}  "
                  f"{'OK' if rec['c2'] else 'C2 fails'}", flush=True)
            if chosen is None and margin > H.C2_FLOOR:
                chosen = (rec, cells, side)
        else:
            print(f"  inflate {float(inflate - 1):.0e}: ILLEGAL at {at}, "
                  f"slack {float(slack):+.1e}", flush=True)
        attempts.append(rec)
    if chosen is None:
        print("REFUSED: no inflation passes the exact gate and C2")
        json.dump({"attempts": attempts, "applied": False, "dry_run": not apply},
                  open(OUT, "w"), indent=1)
        return 0

    rec, cells, chosen_side = chosen
    rec["src"] = f"house163:n{N}"
    rec["state"] = [[float(a), float(b), float(c)] for a, b, c in cells]
    rec["new_L"] = f"{H.dec_of(chosen_side):.39f}"
    print(f"chosen inflate {rec['inflate']:.0e}: side {rec['rendered_side_f']:.15f}, "
          f"margin {rec['side_margin_f']:.3e}, slack {rec['min_slack_f']:+.1e}, "
          f"gain {rec['gain']:.3e}")

    ledger = {"n": N, "applied": False, "dry_run": not apply,
              "witness_side_f": float(wside), "delivered_before_f": float(cur),
              "side_headroom_f": float(cur - wside), "attempts": attempts,
              "chosen": rec}
    if not apply:
        json.dump(ledger, open(OUT, "w"), indent=1)
        print("dry run; ledger ->", OUT.relative_to(ROOT))
        return 0

    tab = json.load(open(H.TAB))
    r = tab[str(N)]
    r["L"] = rec["new_L"]
    r["L_model"] = rec["rendered_side_f"]
    r["state"] = rec["state"]
    r["src"] = rec["src"]
    r["state_src"] = "submission.csv"
    r["state_digest"] = state_digest(rec["state"])

    live = {n: [(F(a), F(b), F(c)) for a, b, c in per[n]] for n in per}
    live[N] = [(F(a), F(b), F(c)) for a, b, c in cells]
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
    ledger["channel"] = {"above_chain_envelope": above,
                         "closure_improvements": closure,
                         "chain_rows": [c["n"] for c in chains]}
    print(f"channel on the merged table: {above} above the chain envelope, "
          f"{closure} improved by the removal closure (tolerance 1e-7)")
    assert above == 0 and closure == 0

    with open(H.SUB, newline="") as f:
        data = list(csv.reader(f))
    hdr, body = data[0], data[1:]
    with open(BACKUP, "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows(data)
    by_n = {}
    for i, row in enumerate(body):
        by_n.setdefault(int(row[1]), []).append(i)
    ix = by_n[N]
    assert len(ix) == N
    for k, i in enumerate(ix):
        x, y, a = cells[k]
        body[i][0] = str(k)
        body[i][3] = x
        body[i][4] = y
        body[i][5] = a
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
    ledger["applied"] = True
    ledger["score_after"] = {k: str(v) for k, v in s.items()}
    print(f"table after import: score {s['score']:.12f}, beats {s['beats']}, "
          f"grid {s['grid']}, rows {s['rows']}")
    worst = max(abs(float(tab[str(n)]["L"]) - SQ.extent(after[n])) for n in range(1, 1001))
    print(f"D0 max |table L - csv extent| = {worst:.2e}")
    assert worst <= 1e-9
    json.dump(ledger, open(OUT, "w"), indent=1)
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
