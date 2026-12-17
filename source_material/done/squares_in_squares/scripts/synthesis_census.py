#!/usr/bin/env python3
r"""synthesis_census.py — the exact regime census behind `128-EXACT-SYSTEM-DEFINITION.md`.

This is the *measurement* the synthesis document quotes.  It reads the delivered
table (`workspace/submission/submission.csv` + `workspace/submission/table.json`),
decides every row's regime from the exact integers `K = ceil(sqrt n)` and
`r = K^2 - n`, partitions the pose's orientation classes with `tilt_audit`'s
gap rule (angles mod pi/2, tolerance TAU = 1e-6 rad, re-run at TAU/100 and
TAU*100 so no verdict rests on a tolerance knife-edge), and prints:

  * the three regimes and their beat / tie split,
  * the `c = 1` vs `c >= 2` census (the Multi-Class Necessity check),
  * the 45-degree / small-tilt class census over the beats,
  * the score decomposition (sum of L/sqrt(n) - 1) per regime.

Everything geometric here is Decimal / Fraction.  `float()` appears only in the
printed display of a fraction of the score; no decision reads it.

    python3 scripts/synthesis_census.py
    python3 scripts/synthesis_census.py --json     # also write the ledger
"""
from __future__ import annotations

import json
import math
import os
import sys
from decimal import Decimal, getcontext
from fractions import Fraction as F

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)

import tilt_audit as TA          # angle_data / class_partition / TAU (exact)
import sqscore as SQ             # grid() and the guard

getcontext().prec = 60
TABLE = os.path.join(ROOT, "workspace/submission/table.json")
LEDGER = os.path.join(ROOT, "workspace/push/synthesis_census.json")

TAU = TA.TAU
TAU_LO = TAU / 100
TAU_HI = TAU * 100
#: a class counts as tilted when |sin 2theta| > 1e-6, i.e. angle > ~0.5 microrad.
TILT = F(1, 10 ** 6)
#: a class counts as 45-degree when |sin 2theta| >= this.
FORTY_FIVE = F(999, 1000)
#: a row is a beat iff its side is below K by more than this (sqscore.is_beat's rule).
BEAT_TOL = Decimal("1e-12")
#: the catalogue's proved rows inside the frontier band, as a fallback (run 176).
PROVED_FALLBACK = (10, 11, 44, 59, 76, 95)
CATALOGUE = os.path.join(ROOT, "workspace/catalogue/frontier.json")

#: Doc 128's checkpoint.  A run that moves the table must update the doc and this
#: dict together; `record_guard` R5 compares them with the CSV on every run.
EXPECTED = {
    "score": "22.208484395",
    "beats": 555,
    "ties": 445,
    "grid_lock": 149,
    "frontier": 509,
    "saturated": 342,
    "grid_lock_beats": 1,
    "frontier_beats": 212,
    "saturated_beats": 342,
    "ties_locked": 152,
    "ties_open": 293,
    "certificates": 244,
}


def proved_rows():
    """Catalogue rows with `status: proved` (the fallback if the ledger is absent)."""
    try:
        cases = json.load(open(CATALOGUE))["cases"]
    except Exception:                                   # noqa: BLE001
        return set(PROVED_FALLBACK)
    return {int(k) for k, v in cases.items() if v.get("status") == "proved"}


def regime_counts():
    """Doc 128's regime counts, from `table.json` L against K — exact, no trigonometry.

    The table's L is the pose's own side to 3.56e-31 (D0 in doc 128), so this fast path
    agrees with the full `census()`; the census asserts that agreement rather than
    assuming it.  Used by `record_guard` R5, which runs on every guard call.
    """
    tab = json.load(open(TABLE))
    L = {n: Decimal(tab[str(n)]["L"]) for n in range(1, 1001)}
    proved = proved_rows()
    counts = {"grid_lock": 0, "frontier": 0, "saturated": 0,
              "grid_lock_beats": 0, "frontier_beats": 0, "saturated_beats": 0,
              "beats": 0, "ties": 0, "ties_locked": 0, "ties_open": 0}
    score = Decimal(0)
    for n in range(1, 1001):
        K = SQ.grid(n)
        r = K * K - n
        beat = L[n] < K - BEAT_TOL
        bucket = ("grid_lock" if r <= 4 else
                  "frontier" if r <= 26 else "saturated")
        counts[bucket] += 1
        counts[f"{bucket}_beats"] += 1 if beat else 0
        counts["beats" if beat else "ties"] += 1
        if not beat:
            locked = r <= 4 or n in proved
            counts["ties_locked" if locked else "ties_open"] += 1
        score += L[n] / Decimal(n).sqrt() - Decimal(1)
    import cert_tally
    counts["certificates"] = cert_tally.tally()["union"]
    counts["score"] = f"{score:.9f}"
    return counts


def check_expected():
    """[(key, expected, got)] for every drifted entry of doc 128's checkpoint."""
    got = regime_counts()
    return [(k, v, got[k]) for k, v in EXPECTED.items() if str(got[k]) != str(v)]


def load():
    """n -> [(Decimal x, Decimal y, angle text)] and n -> Decimal L."""
    poses = TA.load_poses()
    tab = json.load(open(TABLE))
    sides = {n: Decimal(tab[str(n)]["L"]) for n in range(1, 1001)}
    return poses, sides


def row_facts(n, pose, L):
    """Everything the census decides about one row, exactly."""
    K = SQ.grid(n)
    r = K * K - n
    dat = [TA.angle_data(a) for _, _, a in pose]
    res = [d[0] for d in dat]
    groups = TA.class_partition(res, TAU)
    classes = len(groups)
    classes_lo = len(TA.class_partition(res, TAU_LO))
    classes_hi = len(TA.class_partition(res, TAU_HI))
    # side enclosure from the same angle data the class census uses
    ex = [(d[1], d[2]) for d in dat]
    lo_x = min(x - e[0] for (x, _, _), e in zip(pose, ex))
    hi_x = max(x + e[1] for (x, _, _), e in zip(pose, ex))
    lo_y = min(y - e[0] for (_, y, _), e in zip(pose, ex))
    hi_y = max(y + e[1] for (_, y, _), e in zip(pose, ex))
    side_lo = max(hi_x - lo_x, hi_y - lo_y) - TA.EPS
    side_hi = max(hi_x - lo_x, hi_y - lo_y) + TA.EPS
    beat = side_hi < K
    tilted = 0
    for g in groups:
        x = max(dat[i][3] for i in g)          # upper |sin 2theta| in the class
        if x > TILT:
            tilted += 1
    # does any class sit at 45 degrees (|sin 2theta| ~ 1)?
    has45 = any(max(dat[i][3] for i in g) >= FORTY_FIVE for g in groups)
    return {
        "n": n, "K": K, "r": r, "L": L, "classes": classes,
        "classes_lo": classes_lo, "classes_hi": classes_hi,
        "tilted_classes": tilted, "beat": beat, "has45": has45,
        "side_lo": side_lo, "side_hi": side_hi,
    }


def regime(r):
    if r <= 4:
        return "grid_lock"          # proved s(k^2 - r) = k for r <= 4
    if r <= 26:
        return "frontier"           # the open competition band
    return "saturated"


def gain(n, L):
    """(K - L)/sqrt(n): the score value of the beat, exact-ish in Decimal."""
    K = SQ.grid(n)
    return (Decimal(K) - L) / Decimal(n).sqrt()


def row_score(n, L):
    return L / Decimal(n).sqrt() - Decimal(1)


def census(write_json=False):
    poses, sides = load()
    rows = [row_facts(n, poses[n], sides[n]) for n in range(1, 1001)]
    # D0 consistency: the table's L must be the pose's side to 1e-9
    worst_d0 = max(abs(r["L"] - (r["side_lo"] + r["side_hi"]) / 2) for r in rows)
    assert worst_d0 <= Decimal("1e-9"), worst_d0
    s = SQ.guard(quiet=True)
    # the fast path (table L only) must agree with this trigonometric census
    fast = regime_counts()
    assert fast["beats"] == s["beats"] and fast["ties"] == s["grid"], (fast, s)
    assert fast["score"] == f"{s['score']:.9f}", (fast["score"], s["score"])

    buckets = {"grid_lock": [], "frontier": [], "saturated": []}
    for row in rows:
        buckets[regime(row["r"])].append(row)

    print(f"delivered: score {s['score']:.9f}, beats {s['beats']}, "
          f"grid ties {s['grid']}, rows {s['rows']}")
    print(f"D0: max |table L - pose side| = {worst_d0:.3e} (<= 1e-9)\n")
    print(f"{'regime':<11}{'rows':>6}{'beats':>7}{'ties':>6}{'c=1':>6}"
          f"{'c>=2':>6}{'gain':>12}{'rowscore':>13}")
    ledger = {"tau": str(TAU), "worst_d0": str(worst_d0), "regimes": {}}
    for name in ("grid_lock", "frontier", "saturated"):
        b = buckets[name]
        beats = [r for r in b if r["beat"]]
        ties = [r for r in b if not r["beat"]]
        c1 = [r for r in b if r["classes"] == 1]
        c2 = [r for r in b if r["classes"] >= 2]
        g = sum(gain(r["n"], r["L"]) for r in beats)
        rs = sum(row_score(r["n"], r["L"]) for r in b)
        print(f"{name:<11}{len(b):>6}{len(beats):>7}{len(ties):>6}{len(c1):>6}"
              f"{len(c2):>6}{float(g):>12.6f}{float(rs):>13.6f}")
        ledger["regimes"][name] = {
            "rows": len(b), "beats": len(beats), "ties": len(ties),
            "c1": len(c1), "cgeq2": len(c2),
            "gain": str(g), "rowscore": str(rs),
            "r_min": min(r["r"] for r in b), "r_max": max(r["r"] for r in b),
            "class_unstable": sum(1 for r in b
                                  if r["classes_lo"] != r["classes"]
                                  or r["classes_hi"] != r["classes"]),
        }
        assert len(b) == len(beats) + len(ties)
        assert len(b) == len(c1) + len(c2)
    proved = proved_rows()
    locked = sum(1 for r in rows if not r["beat"]
                 and (r["r"] <= 4 or r["n"] in proved))
    open_ties = sum(1 for r in rows if not r["beat"]) - locked
    ledger["ties_locked"] = locked
    ledger["ties_open"] = open_ties
    print(f"ties: {locked} locked by proof (r <= 4 or catalogue), {open_ties} open")

    # ---- the three laws, decided on the delivered table -------------------
    print()
    multi = [r for r in rows if r["classes"] == 1 and r["beat"]]
    print(f"law 1 (multi-class necessity): c = 1 rows {sum(1 for r in rows if r['classes'] == 1)}, "
          f"of which beats {len(multi)}"
          f"  -> {'PASS' if not multi else 'FAIL'}")
    print(f"  every beat has c >= 2: {all(r['classes'] >= 2 for r in rows if r['beat'])}")
    min_c_beat = min(r["classes"] for r in rows if r["beat"])
    print(f"  min classes over the {s['beats']} beats: {min_c_beat}")
    unstable = [r["n"] for r in rows
                if r["classes_lo"] != r["classes"] or r["classes_hi"] != r["classes"]]
    print(f"law 1 sensitivity: class count stable at TAU/100 and TAU*100 on "
          f"{1000 - len(unstable)}/1000 rows"
          + (f"; unstable: {unstable[:12]}" if unstable else ""))
    ledger["law1"] = {"c1_beats": len(multi), "min_classes_beat": min_c_beat,
                      "unstable": unstable}

    beats = [r for r in rows if r["beat"]]
    print(f"\nbeat class census: " + ", ".join(
        f"c={c}: {sum(1 for r in beats if r['classes'] == c)}"
        for c in sorted({r['classes'] for r in beats})))
    print(f"beat rows with a 45-degree class: {sum(1 for r in beats if r['has45'])}"
          f" / {len(beats)}; with >= 1 tilted class: "
          f"{sum(1 for r in beats if r['tilted_classes'] >= 1)}")
    print(f"tie rows with any tilted class: "
          f"{sum(1 for r in rows if not r['beat'] and r['tilted_classes'] >= 1)}")
    ledger["beats"] = {
        "class_hist": {str(c): sum(1 for r in beats if r["classes"] == c)
                       for c in sorted({r["classes"] for r in beats})},
        "has45": sum(1 for r in beats if r["has45"]),
        "tilted_any": sum(1 for r in beats if r["tilted_classes"] >= 1),
        "tie_tilted_any": sum(1 for r in rows if not r["beat"]
                              and r["tilted_classes"] >= 1),
    }

    # ---- the cheap showcase rows: a high-n multi-class winner -------------
    cand = [r for r in beats if 2 <= r["classes"] <= 4 and r["n"] >= 700]
    if cand:
        best = max(cand, key=lambda r: gain(r["n"], r["L"]))
        print(f"\nhigh-n showcase (2..4 classes, n >= 700): n={best['n']} "
              f"c={best['classes']} L={best['L']} K={best['K']} "
              f"gain={float(gain(best['n'], best['L'])):+.6f}")
        ledger["showcase_high"] = {"n": best["n"], "classes": best["classes"],
                                   "L": str(best["L"])}

    # ---- the r-band table the document prints ---------------------------
    print("\nper-K regime ledger (rows where the band opens):")
    print(f"{'K':>3}{'n_lo':>6}{'n_hi':>6}{'rows':>6}{'beats':>7}{'ties':>6}")
    for K in range(1, 33):
        ns = [r for r in rows if r["K"] == K]
        if not ns:
            continue
        beats_k = sum(1 for r in ns if r["beat"])
        print(f"{K:>3}{min(r['n'] for r in ns):>6}{max(r['n'] for r in ns):>6}"
              f"{len(ns):>6}{beats_k:>7}{len(ns) - beats_k:>6}")

    if write_json:
        os.makedirs(os.path.dirname(LEDGER), exist_ok=True)
        with open(LEDGER, "w") as f:
            json.dump(ledger, f, indent=1)
        print(f"\nwrote {os.path.relpath(LEDGER, ROOT)}")
    return ledger


def main():
    census(write_json="--json" in sys.argv)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
