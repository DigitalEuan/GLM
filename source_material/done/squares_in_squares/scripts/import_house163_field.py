#!/usr/bin/env python3
r"""import_house163_field.py — run 168: bank the three field-stated house records.

Run 163 banked 26 of the 30 catalogue rows in `target_audit.json` (plus one chain
row); the other four were refused.  Three of those four (n = 179, 202, 263) are
stated over an algebraic number field, not over Q: `side`, every centre
coordinate and every spinor component is an element of `Q(alpha)`, written as a
coefficient vector in the power basis `1, alpha, alpha^2, ...`, with `alpha` the
real root of `minimal_polynomial` inside `isolating_interval`.  `n = 260` is
rational and was refused by run 163 for a *side-margin* reason: its catalogue
side is 1.2927e-8 below ours, but run 163's 1+1e-9 render inflation put the
rendered side 2.733e-9 *above* ours, so C2 (a side margin, not a score floor)
failed.  `bank_n260.py` re-renders it at 2e-10 and banks it.

WHAT THIS ADDS.  `parse_witness` in `import_house163.py` refuses a field-stated
file by design.  This script parses it, evaluates every field element at 100
digits (bisection inside the producer's own isolating interval), checks the
geometry that makes the reading right -- each spinor on the circle, and the
pose's bounding box equal to the stated `side` -- and then hands the pose to the
**same** render-and-gate path as the rational import:

  1. scale the centres by `1 + 1e-9`, re-box, lift by `2e-9`;
  2. render `x, y` at 10 dp and the angle at 12 dp;
  3. rebuild the squares from the decimal strings and run the exact SAT test
     (4 axes a pair, `Fraction` only);
  4. accept only if `min_slack >= 0` and the rendered side is below the
     delivered one by more than the 1e-9 C2 floor.

The field evaluation is a *reading*, never the decision: the row is decided on
the bytes written.  The evaluation is exact to ~1e-95 at 100 digits, far below
the 1e-10 quantum; the bbox and circle assertions catch a wrong parse before
anything is rendered.

USAGE
    python3 scripts/import_house163_field.py --check     # decide, write nothing
    python3 scripts/import_house163_field.py --apply     # write submission.csv + table.json
"""
from __future__ import annotations

import csv
import json
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import import_house163 as H                           # noqa: E402
import sqscore as SQ                                  # noqa: E402
from provenance_repair import state_digest            # noqa: E402

getcontext().prec = 100
sys.set_int_max_str_digits(1_000_000)

SRC = ROOT / "workspace/sources/house163"
AUDIT = ROOT / "workspace/push/target_audit.json"
OUT = ROOT / "workspace/push/import_house163_field.json"
BACKUP = ROOT / "workspace/push/submission_before_field.csv"


# ------------------------------------------------------------------ parsing ---
def _num(raw: str) -> F:
    return F(raw.strip().strip("'").replace(" ", ""))


def _element(lines, i: int, indent: int):
    """One coordinate: a scalar, or a nested list of coefficients.

    The producer writes a nested list as `- <value>` per item, so the first
    line of a nested element carries a *second* `- ` that is the inner item's
    marker, never a sign: `- - 2131/178` is +2131/178 and `- -9/26` (no space
    after the inner dash) is -9/26.  The rule below is exactly that distinction.
    """
    assert lines[i].startswith(" " * indent + "- "), (i, lines[i])
    t = lines[i][indent + 2:]
    if t.startswith("- "):          # inner list marker, not a sign
        t = t[2:]
    v = [_num(t)]
    i += 1
    while i < len(lines) and lines[i].startswith(" " * (indent + 2) + "- "):
        v.append(_num(lines[i][indent + 4:]))
        i += 1
    return v, i


def parse_field(path: Path):
    """-> (n, poly, interval, side, squares) with Fractions; powers ascending."""
    lines = path.read_text().splitlines()
    n = poly = iv = side = None
    squares, i = [], 0
    while i < len(lines):
        s = lines[i]
        if s.startswith("  n: "):
            n = int(s.split(":", 1)[1])
        elif s.startswith("  side:"):
            v = []
            i += 1
            while i < len(lines) and lines[i].startswith("  - "):
                v.append(_num(lines[i][4:]))
                i += 1
            side = v
            continue
        elif s.startswith("    minimal_polynomial:"):
            v = []
            i += 1
            while i < len(lines) and lines[i].startswith("    - "):
                v.append(_num(lines[i][6:]))
                i += 1
            poly = v
            continue
        elif s.startswith("    isolating_interval:"):
            v = []
            i += 1
            while i < len(lines) and lines[i].startswith("    - "):
                v.append(_num(lines[i][6:]))
                i += 1
            iv = v
            continue
        elif s.startswith("  - id:"):
            sq = {}
            i += 1
            while i < len(lines) and lines[i].startswith("    "):
                if lines[i].startswith("    center:"):
                    e, i = _element(lines, i + 1, 4)
                    f, i = _element(lines, i, 4)
                    sq["center"] = [e, f]
                elif lines[i].startswith("    basis:"):
                    e, i = _element(lines, i + 1, 4)
                    f, i = _element(lines, i, 4)
                    sq["basis"] = [e, f]
                else:
                    i += 1
            squares.append(sq)
            continue
        i += 1
    assert n and poly and iv and side and len(squares) == n, (path.name, n, len(squares))
    return n, poly, iv, side, squares


# ------------------------------------------------------------ field reading ---
def real_root(poly, interval) -> Decimal:
    """The real root inside the producer's isolating interval (bisection)."""

    def f(x: Decimal) -> Decimal:
        return sum(Decimal(c.numerator) / Decimal(c.denominator) * x ** (len(poly) - 1 - k)
                   for k, c in enumerate(poly))

    lo = Decimal(interval[0].numerator) / Decimal(interval[0].denominator)
    hi = Decimal(interval[1].numerator) / Decimal(interval[1].denominator)
    assert f(lo) * f(hi) < 0, (f(lo), f(hi))
    for _ in range(400):
        mid = (lo + hi) / 2
        if f(lo) * f(mid) <= 0:
            hi = mid
        else:
            lo = mid
    return (lo + hi) / 2


def evaluate(coeffs, a: Decimal) -> Decimal:
    """Sum coeffs[k] * a^k (the power basis, ascending)."""
    return sum(Decimal(c.numerator) / Decimal(c.denominator) * a ** k
               for k, c in enumerate(coeffs))


def read_squares(parsed, a: Decimal):
    """-> ([(x, y, c, s)] as Fractions of the 100-digit readings, diagnostics)."""
    _, _, _, side, squares = parsed
    pose, worst_circle = [], Decimal(0)
    xs, ys = [], []
    for sq in squares:
        x = evaluate(sq["center"][0], a)
        y = evaluate(sq["center"][1], a)
        c = evaluate(sq["basis"][0], a)
        s = evaluate(sq["basis"][1], a)
        worst_circle = max(worst_circle, abs(c * c + s * s - 1))
        for u, v in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            uu, vv = Decimal(u) / 2, Decimal(v) / 2
            xs.append(x + uu * c - vv * s)
            ys.append(y + uu * s + vv * c)
        pose.append((F(x), F(y), F(c), F(s)))
    bbox_side = max(max(xs) - min(xs), max(ys) - min(ys))
    stated = evaluate(side, a)
    return pose, {"circle_residual": float(worst_circle),
                  "bbox_minus_side": float(bbox_side - stated),
                  "bbox_side_f": float(bbox_side),
                  "stated_side_f": float(stated)}


# -------------------------------------------------------------------- driver ---
def main() -> int:
    apply = "--apply" in sys.argv
    targets = sorted(r["n"] for r in json.load(open(AUDIT))["import"])
    per = H.delivered()
    tab = json.load(open(H.TAB))
    rows, applied, refused = [], 0, 0

    for n in targets:
        path = SRC / f"n-{n}.yaml"
        text = path.read_text()
        if "kind: algebraic-number-field" not in text:
            if n == 260:
                rec = {"n": n, "applied": False, "src": "house163:n260",
                       "why": "rational witness; run 163's 1+1e-9 render inflation "
                              "put the rendered side 2.733e-9 above ours (C2 is a "
                              "side margin, not a score floor); banked separately "
                              "by bank_n260.py at 2e-10"}
                refused += 1
                rows.append(rec)
                print(f"  n={n:4d}: rational; run 163's C2 miss was inflation, "
                      f"see bank_n260.py", flush=True)
            continue

        parsed = parse_field(path)
        wn = parsed[0]
        assert wn == n, (wn, n)
        a = real_root(parsed[1], parsed[2])
        squares, diag = read_squares(parsed, a)
        if abs(diag["bbox_minus_side"]) > 1e-40:
            refused += 1
            rows.append({"n": n, "applied": False, "why": f"parse check: bbox - side = "
                         f"{diag['bbox_minus_side']:.3e}", **diag})
            print(f"  n={n:4d}: REFUSED parse check bbox-side={diag['bbox_minus_side']:.3e}")
            continue
        if diag["circle_residual"] > 1e-60:
            refused += 1
            rows.append({"n": n, "applied": False, "why": f"parse check: spinor off the "
                         f"circle by {diag['circle_residual']:.3e}", **diag})
            print(f"  n={n:4d}: REFUSED parse check circle={diag['circle_residual']:.3e}")
            continue

        cells, pose = H.render(squares)
        ok, slack, side, at = H.verify(pose)
        cur = H.verify(H.pose_from_state(per[n]))[2]
        gain = (H.dec_of(cur) - H.dec_of(side)) / Decimal(n).sqrt()
        rec = {"n": n, "applied": bool(ok and (cur - side) > H.C2_FLOOR),
               "witness_side_f": diag["stated_side_f"],
               "bbox_side_f": diag["bbox_side_f"],
               "circle_residual": diag["circle_residual"],
               "rendered_side_f": float(side), "delivered_f": float(cur),
               "min_slack_f": float(slack) if slack is not None else None,
               "gain": float(gain), "src": f"house163:n{n}", "cells": cells}
        if rec["applied"]:
            applied += 1
            rec["state"] = [[float(a), float(b), float(c)] for a, b, c in cells]
            rec["new_L"] = f"{H.dec_of(side):.39f}"
        else:
            refused += 1
            rec["why"] = (f"rendered illegal at {at}") if not ok else \
                f"C2: gain {float(cur - side):.3e} <= 1e-9"
        rows.append(rec)
        print(f"  n={n:4d}: {float(cur):.9f} -> {float(side):.9f}  "
              f"gain {float(gain):+.6f}  slack {float(slack):+.1e}  "
              f"{'OK' if rec['applied'] else 'REFUSED ' + rec['why']}", flush=True)

    print(f"\napplied {applied} | refused {refused}")
    ledger = {"rows": rows, "applied": applied, "refused": refused, "dry_run": not apply}

    if apply and applied:
        for rec in rows:
            if rec["applied"]:
                r = tab[str(rec["n"])]
                r["L"] = rec["new_L"]
                r["L_model"] = rec["rendered_side_f"]
                r["state"] = rec["state"]
                r["src"] = rec["src"]
                r["state_src"] = "submission.csv"
                r["state_digest"] = state_digest(rec["state"])
        live = {n: [(F(a), F(b), F(c)) for a, b, c in per[n]] for n in per}
        for rec in rows:
            if rec["applied"]:
                live[rec["n"]] = [(F(a), F(b), F(c)) for a, b, c in rec["cells"]]
        chains = []
        for _ in range(4):
            vs = H.violations(tab)
            if not vs:
                break
            for target, base in vs:
                r = H.chain_convert(live, base, target, float(tab[str(target)]["L"]))
                if r is None:
                    continue
                rows.append(r)
                chains.append(r)
                tab[str(target)] = {"L": r["new_L"], "L_model": r["rendered_side_f"],
                                    "state": r["state"], "src": r["src"],
                                    "state_src": "submission.csv",
                                    "state_digest": state_digest(r["state"])}
                live[target] = [(F(a), F(b), F(c)) for a, b, c in r["cells"]]
                print(f"  chain: n={base} -> n={target}  {r['delivered_f']:.9f} -> "
                      f"{r['rendered_side_f']:.9f}  gain {r['gain']:+.7f}")
        above = len(H.violations(tab))
        closure = H.closure_count(tab)
        ledger["channel"] = {"above_chain_envelope": above,
                             "closure_improvements": closure,
                             "chain_rows": [r["n"] for r in chains]}
        print(f"channel on the merged table: {above} above the chain envelope, "
              f"{closure} improved by the removal closure (tolerance 1e-7)")
        assert above == 0 and closure == 0, "the channel has work: run it before writing"

        with open(H.SUB, newline="") as f:
            data = list(csv.reader(f))
        hdr, body = data[0], data[1:]
        # snapshot before the body is mutated: the file is named `before`
        with open(BACKUP, "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(data)
        by_n = {}
        for i, r in enumerate(body):
            by_n.setdefault(int(r[1]), []).append(i)
        for rec in rows:
            if not rec["applied"]:
                continue
            ix = by_n[rec["n"]]
            assert len(ix) == rec["n"]
            for k, i in enumerate(ix):
                x, y, ang = rec["cells"][k]
                body[i][0] = str(k)
                body[i][3] = x
                body[i][4] = y
                body[i][5] = ang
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
        ledger["score_after"] = {k: str(v) for k, v in s.items()}
        print(f"table after import: score {s['score']:.9f}, beats {s['beats']}, "
              f"grid {s['grid']}, rows {s['rows']}")
        worst = max(abs(float(tab[str(n)]["L"]) - SQ.extent(after[n])) for n in range(1, 1001))
        print(f"D0 max |table L - csv extent| = {worst:.2e}")
        assert worst <= 1e-9

    OUT.parent.mkdir(parents=True, exist_ok=True)
    json.dump(ledger, open(OUT, "w"), indent=1)
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
