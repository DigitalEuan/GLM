#!/usr/bin/env python3
r"""import_house163.py — run 163A: bank the 30 published house records.

WHY THIS EXISTS.  `target_audit.py` finds 30 rows where the Squares Project's
verified upper bound is below our delivered side, worth `0.008891` of score.  That
audit could only *list* them.  This script takes them: each case page names a
retained packet, and every packet's certificate is the repository's
`witnesses/known-best/n-NNN.yaml` — a rational side and, per square, a rational
centre and a rational **spinor** `(c, s)` with `c^2 + s^2 = 1` exactly.  A rational
spinor means the rotation is rational, so corners, separations and the bounding
box are exact `Fraction`s: the same arithmetic `import_n090.py` used for row 90.

THE ONE DIFFERENCE FROM A RECORD COPY.  A certificate touches at ~1e-58, and the
delivered CSV carries 10-decimal centres and 12-decimal angles, so the *rendered*
pose is not the certificate's.  This script therefore decides the row on the bytes
it writes, never on the certificate:

  1. scale the centres by `1 + 1e-9` (the repository's frame convention), re-box to
     the origin, and lift the whole pose by `2e-9` so no coordinate is negative;
  2. render `x, y` at 10 dp and the angle at 12 dp -- the table's own precision;
  3. rebuild the squares from those decimal *strings* and run the exact SAT test on
     them (4 axes a pair, `Fraction` only), and measure the bbox from exact corners;
  4. accept only if `min_slack >= 0` and the measured side is strictly below the
     delivered one by more than the 1e-9 C2 floor.

`theta = 2*arctan(t)` with `t = s/(1+c)` is evaluated in `Decimal` at 70 digits and
the rendered angle is turned back into an exact rational frame by its cos/sin
series there — no binary float on any decision path.

The mandatory channel is *checked*, not run: `cascade3`, `closure_apply` and
`final_assembly` raise `TypeError` on the table's string-`L` format (defect recorded
in doc 119 §6), so the two laws they implement are evaluated on the merged table
here, at the repo's 1e-7 tolerance, and reported.

USAGE
    python3 scripts/import_house163.py --check     # decide every row, write nothing
    python3 scripts/import_house163.py --apply     # write submission.csv + table.json
"""
from __future__ import annotations

import csv
import json
import math
import os
import sys
from decimal import Decimal, getcontext, ROUND_HALF_EVEN
from fractions import Fraction as F
from pathlib import Path

sys.set_int_max_str_digits(1_000_000)
getcontext().prec = 70

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
sys.path.insert(0, str(HERE))
import sqscore as SQ                                    # noqa: E402
import packlib as P                                     # noqa: E402
from provenance_repair import state_digest               # noqa: E402

SUB = ROOT / "workspace/submission/submission.csv"
TAB = ROOT / "workspace/submission/table.json"
SRC = ROOT / "workspace/sources/house163"
AUDIT = ROOT / "workspace/push/target_audit.json"
OUT = ROOT / "workspace/push/import_house163.json"
BACKUP = ROOT / "workspace/push/submission_before_house163.csv"

X_DP, A_DP = 10, 12
QX, QA = Decimal(1).scaleb(-X_DP), Decimal(1).scaleb(-A_DP)
INFLATE = F(1000000001, 1000000000)      # 1 + 1e-9
LIFT = F(2, 10 ** 9)                     # 2e-9, a multiple of 1e-10
C2_FLOOR = F(1, 10 ** 9)
TOL = 1e-7

PI = Decimal("3.141592653589793238462643383279502884197169399375105820974944592307816")


# ------------------------------------------------------------------ parsing ---
class FieldWitness(Exception):
    """The witness is stated over an algebraic number field, not over Q."""


def parse_witness(path: Path):
    """-> (n, side, [(x, y, c, s)]) with every value an exact Fraction."""
    if "kind: algebraic-number-field" in path.read_text():
        raise FieldWitness(path.name)
    n = side = None
    squares, in_sq, i = [], False, 0
    lines = path.read_text().splitlines()
    while i < len(lines):
        s = lines[i].rstrip()
        if s.startswith("  side: "):
            side = F(s.split(":", 1)[1].strip().strip("'"))
        elif s.startswith("  n: "):
            n = int(s.split(":", 1)[1])
        elif s.startswith("  squares:"):
            in_sq = True
        elif in_sq and s.startswith("  - id:"):
            vals, j = [], i + 1
            while j < len(lines) and len(vals) < 4:
                t = lines[j].strip()
                if t.startswith("- id:"):
                    break
                if t.startswith("- "):
                    # the producer writes a negative rational as `- - 2131/178`
                    vals.append(t[2:].strip().strip("'").replace(" ", ""))
                j += 1
            assert len(vals) == 4, f"{path.name}: square at line {i} gave {vals}"
            x, y, c, sn = (F(v) for v in vals)
            assert c * c + sn * sn == 1, f"{path.name}: basis not on the circle"
            squares.append((x, y, c, sn))
            i = j - 1
        elif in_sq and s.startswith("  ") and not s.startswith("   ") and ":" in s:
            in_sq = False
        i += 1
    assert n and side and len(squares) == n, (path.name, n, len(squares))
    return n, side, squares


# ------------------------------------------------------- exact trig (Decimal) ---
def _atan_small(u: Decimal) -> Decimal:
    total, term, u2, k = Decimal(0), u, u * u, 0
    while True:
        add = term / (2 * k + 1)
        total += add if k % 2 == 0 else -add
        term *= u2
        k += 1
        if abs(add) < Decimal(10) ** (-getcontext().prec + 5):
            return total


def _atan(u: Decimal) -> Decimal:
    if u < 0:
        return -_atan(-u)
    if u > 1:
        return PI / 2 - _atan(1 / u)
    for _ in range(2):
        u = u / (1 + (1 + u * u).sqrt())
    return 4 * _atan_small(u)


TRIG_EPS = Decimal(10) ** -30     # the frame is exact to 1e-30; the slack is 1e-9


def cos_dec(a: Decimal) -> F:
    total, term, k = Decimal(0), Decimal(1), 0
    while True:
        total += term
        k += 2
        term = -term * a * a / (k * (k - 1))
        if abs(term) < TRIG_EPS:
            return F(total)


def sin_dec(a: Decimal) -> F:
    total, term, k = Decimal(0), a, 1
    while True:
        total += term
        k += 2
        term = -term * a * a / (k * (k - 1))
        if abs(term) < TRIG_EPS:
            return F(total)


def frac_of_dec_input(s: str) -> F:
    return F(s)


def dec_of(fr: F) -> Decimal:
    return Decimal(fr.numerator) / Decimal(fr.denominator)


# ------------------------------------------------------------------ geometry ---
def corners(x, y, c, s):
    for u, v in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
        u, v = F(u, 2), F(v, 2)
        yield x + u * c - v * s, y + u * s + v * c


def bbox(pose):
    xs, ys = [], []
    for x, y, c, s in pose:
        for cx, cy in corners(x, y, c, s):
            xs.append(cx)
            ys.append(cy)
    return min(xs), min(ys), max(xs), max(ys)


def verify(pose):
    """Exact SAT. -> (ok, min_slack, side, at)."""
    n = len(pose)
    worst, at = None, None
    for i in range(n):
        xi, yi, ci, si = pose[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj = pose[j]
            dx, dy = xi - xj, yi - yj
            best = None
            for ux, uy in ((ci, si), (-si, ci), (cj, sj), (-sj, cj)):
                gap = abs(dx * ux + dy * uy) - (
                    (abs(ux * ci + uy * si) + abs(ux * -si + uy * ci)) / 2
                    + (abs(ux * cj + uy * sj) + abs(ux * -sj + uy * cj)) / 2)
                if best is None or gap > best:
                    best = gap
                if gap >= 0:
                    break
            if best < 0:
                return False, best, None, (i, j)
            if worst is None or best < worst:
                worst, at = best, (i, j)
    x0, y0, x1, y1 = bbox(pose)
    return True, worst, max(x1 - x0, y1 - y0), at


def delivered():
    """{n: [(x, y, angle)]} as exact Fractions from the CSV text."""
    per = {}
    with open(SUB) as f:
        names = [h.strip() for h in f.readline().split(",")]
        ix = {h: i for i, h in enumerate(names)}
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < len(names):
                continue
            per.setdefault(int(p[ix["n"]]), []).append(
                (F(p[ix["x"]]), F(p[ix["y"]]), F(p[ix["angle"]])))
    return per


def pose_from_state(state):
    return [(x, y, cos_dec(dec_of(a)), sin_dec(dec_of(a))) for x, y, a in state]


# -------------------------------------------------------------------- render ---
def render(squares):
    """Rebase, lift, and render to decimal strings.  -> (cells, pose)."""
    scaled = [(x * INFLATE, y * INFLATE, c, s) for x, y, c, s in squares]
    x0, y0, _, _ = bbox(scaled)
    shifted = [(x - x0 + LIFT, y - y0 + LIFT, c, s) for x, y, c, s in scaled]

    cells = []
    for x, y, c, s in shifted:
        th = 2 * _atan(dec_of(s / (1 + c)))
        xr = dec_of(x).quantize(QX, rounding=ROUND_HALF_EVEN)
        yr = dec_of(y).quantize(QX, rounding=ROUND_HALF_EVEN)
        ar = th.quantize(QA, rounding=ROUND_HALF_EVEN)
        cells.append((f"{xr:.{X_DP}f}", f"{yr:.{X_DP}f}", f"{ar:.{A_DP}f}"))

    pose = [(F(a), F(b), cos_dec(Decimal(c)), sin_dec(Decimal(c))) for a, b, c in cells]
    # rounding a centre moves a corner by at most 5e-11, so the box still clears 0
    rx0, ry0, _, _ = bbox(pose)
    assert rx0 > 0 and ry0 > 0, (rx0, ry0)
    return cells, pose


# ------------------------------------------------------------------- channel ---
def violations(tab):
    """Rows above the chain envelope, as (n, base) pairs, at the repo's 1e-7 tolerance."""
    L = {int(k): float(v["L"]) for k, v in tab.items()}
    diag = {}
    for n in range(1, 1001):
        K = math.ceil(math.sqrt(n))
        diag.setdefault(n - (K - 1) ** 2, []).append(n)
    out = []
    for _, ms in diag.items():
        rho, arg = None, None
        for n in ms:
            K = math.ceil(math.sqrt(n))
            if rho is not None and L[n] > rho + K + TOL:
                out.append((n, arg))
            r = L[n] - K
            if rho is None or r < rho:
                rho, arg = r, n
    return out


def closure_count(tab):
    L = {int(k): float(v["L"]) for k, v in tab.items()}
    suf, n_bad = 10 ** 9, 0
    for n in range(1000, 0, -1):
        suf = min(suf, L[n])
        if suf < L[n] - TOL:
            n_bad += 1
    return n_bad


def chain_convert(live, base_n, target_n, cur):
    """The chain law's own construction: fill the 1-wide band of the (L+1) box.

    cascade3's order -- right band, then top band, then the corner -- and only the
    first (target - base) cells, so the count is exact.  Verified through packlib
    (SAT + CSV round-trip) and then exactly on the rendered decimals.
    """
    st = [(float(x), float(y), float(a)) for x, y, a in live[base_n]]
    v = P.verify(st)
    if not v["ok"]:
        return None
    w, h, L = v["w"], v["h"], v["L"]
    cs = [(math.cos(t), math.sin(t)) for _, _, t in st]
    xs, ys = [], []
    for (x, y, _), (c, s) in zip(st, cs):
        for u, vv in ((1, 1), (-1, 1), (-1, -1), (1, -1)):
            u, vv = u / 2, vv / 2
            xs.append(x + u * c - vv * s)
            ys.append(y + u * s + vv * c)
    x0, y0, x1, y1 = min(xs), min(ys), max(xs), max(ys)
    nx, ny = int(L + 1 - w), int(L + 1 - h)
    cells = []
    for i in range(nx):
        for j in range(int(h)):
            cells.append((x1 + i + 0.5, y0 + j + 0.5))
    for i in range(int(w)):
        for j in range(ny):
            cells.append((x0 + i + 0.5, y1 + j + 0.5))
    for i in range(nx):
        for j in range(ny):
            cells.append((x1 + i + 0.5, y1 + j + 0.5))
    r = target_n - base_n
    if len(cells) < r:
        return None
    new = st + [(x, y, 0.0) for x, y in cells[:r]]
    stf, rf = P.finalize(new, gap=2e-9)
    if not (rf["ok"] and len(stf) == target_n):
        return None
    out = [(P.fmt(x), P.fmt(y), P.fmt(a)) for x, y, a in stf]
    pose = [(F(a), F(b), cos_dec(Decimal(c)), sin_dec(Decimal(c))) for a, b, c in out]
    ok, slack, side, at = verify(pose)
    if not ok or float(side) >= cur - 1e-9:
        return None
    return {"n": target_n, "applied": True, "src": f"chain3:house163:n{base_n}",
            "base": base_n, "rendered_side_f": float(side), "delivered_f": cur,
            "min_slack_f": float(slack),
            "gain": float((Decimal(cur) - dec_of(side)) / Decimal(target_n).sqrt()),
            "new_L": f"{dec_of(side):.39f}", "cells": out,
            "state": [[float(a), float(b), float(c)] for a, b, c in out]}


# -------------------------------------------------------------------- driver ---
def main() -> int:
    apply = "--apply" in sys.argv
    targets = sorted(r["n"] for r in json.load(open(AUDIT))["import"])
    per = delivered()
    tab = json.load(open(TAB))
    rows, applied, refused = [], 0, 0
    for n in targets:
        try:
            wn, wside, squares = parse_witness(SRC / f"n-{n}.yaml")
        except FieldWitness:
            refused += 1
            rows.append({"n": n, "applied": False,
                         "why": "field-stated witness (Q(alpha)); needs the packet's "
                                "rational .cert or number-field arithmetic"})
            print(f"  n={n:4d}: REFUSED field-stated witness (not in Q)")
            continue
        assert wn == n
        ok0, slack0, side0, at0 = verify(squares)
        if not ok0:
            refused += 1
            rows.append({"n": n, "applied": False, "why": f"witness illegal at {at0}"})
            print(f"  n={n:4d}: WITNESS ILLEGAL at {at0}")
            continue
        cells, pose = render(squares)
        ok, slack, side, at = verify(pose)
        cur = verify(pose_from_state(per[n]))[2]
        gain = (dec_of(cur) - dec_of(side)) / Decimal(n).sqrt()
        rec = {"n": n, "applied": bool(ok and (cur - side) > C2_FLOOR),
               "witness_side": str(wside), "witness_side_f": float(side0),
               "witness_slack_f": float(slack0),
               "rendered_side_f": float(side), "delivered_f": float(cur),
               "min_slack_f": float(slack) if slack is not None else None,
               "gain": float(gain), "src": f"house163:n{n}",
               "cells": cells}
        if rec["applied"]:
            applied += 1
            rec["state"] = [[float(a), float(b), float(c)] for a, b, c in cells]
            rec["new_L"] = f"{dec_of(side):.39f}"
        else:
            refused += 1
            rec["why"] = (f"rendered illegal at {at}") if not ok else \
                f"C2: side margin {float(cur - side):.3e} <= 1e-9"
        rows.append(rec)
        print(f"  n={n:4d}: {float(cur):.9f} -> {float(side):.9f}  "
              f"gain {float(gain):+.6f}  slack "
              f"{float(slack):+.1e}  {'OK' if rec['applied'] else 'REFUSED ' + rec['why']}",
              flush=True)

    print(f"\napplied {applied} | refused {refused}")
    ledger = {"rows": rows, "applied": applied, "refused": refused, "dry_run": not apply}
    
    # (chain rows are appended to `rows` during --apply)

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
            vs = violations(tab)
            if not vs:
                break
            for target, base in vs:
                r = chain_convert(live, base, target, float(tab[str(target)]["L"]))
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
        above = len(violations(tab))
        closure = closure_count(tab)
        ledger["channel"] = {"above_chain_envelope": above,
                             "closure_improvements": closure,
                             "chain_rows": [r["n"] for r in chains]}
        print(f"channel on the merged table: {above} above the chain envelope, "
              f"{closure} improved by the removal closure (tolerance 1e-7)")
        assert above == 0 and closure == 0, "the channel has work: run it before writing"

        with open(SUB, newline="") as f:
            data = list(csv.reader(f))
        hdr, body = data[0], data[1:]
        by_n = {}
        for i, r in enumerate(body):
            by_n.setdefault(int(r[1]), []).append(i)
        for rec in rows:
            if not rec["applied"]:
                continue
            ix = by_n[rec["n"]]
            assert len(ix) == rec["n"]
            for k, i in enumerate(ix):
                x, y, a = rec["cells"][k]
                body[i][0] = str(k)
                body[i][3] = x
                body[i][4] = y
                body[i][5] = a
        with open(BACKUP, "w", newline="") as f:
            csv.writer(f, lineterminator="\n").writerows(data)
        tmp = SUB.with_suffix(".csv.tmp")
        with open(tmp, "w", newline="") as f:
            w = csv.writer(f, lineterminator="\n")
            w.writerow(hdr)
            w.writerows(body)
        os.replace(tmp, SUB)
        tmp = TAB.with_suffix(".json.tmp")
        json.dump(tab, open(tmp, "w"), indent=1)
        os.replace(tmp, TAB)
        after = SQ.load()
        s = SQ.summarise(after)
        ledger["score_after"] = {k: str(v) for k, v in s.items()}
        print(f"table after import: score {s['score']:.9f}, beats {s['beats']}, "
              f"grid {s['grid']}, rows {s['rows']}")
        # D0: the table's L must be the CSV's own extent
        worst = max(abs(float(tab[str(n)]["L"]) - SQ.extent(after[n])) for n in range(1, 1001))
        print(f"D0 max |table L - csv extent| = {worst:.2e}")
        assert worst <= 1e-9

    OUT.parent.mkdir(parents=True, exist_ok=True)
    json.dump(ledger, open(OUT, "w"), indent=1)
    print("ledger ->", OUT.relative_to(ROOT))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
