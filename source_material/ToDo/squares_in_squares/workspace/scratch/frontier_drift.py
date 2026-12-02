#!/usr/bin/env python3
"""Diff the live Squares-Project STATUS.md table against our stored frontier.json.

Prices the watch channel: how many rows moved since the stored snapshot, and how much score
those moves are worth at our delivered sides.
"""
import json
import re
import sys
from decimal import Decimal, getcontext

getcontext().prec = 40
CAT = "workspace/catalogue/frontier.json"
SUB = "workspace/submission/submission.csv"

ROW = re.compile(r"^\|\s*\[`(\d+)`\]")
TICK = re.compile(r"`([^`]*)`")
NUM = re.compile(r"-?\d+(?:\.\d+)?")


def value(cell):
    """Best-effort exact-ish value of a bound cell, or None if it is algebraic/root form."""
    if cell is None:
        return None
    s = cell.strip()
    if "root(" in s:
        s = s.rsplit(",", 1)[-1].rstrip(")")
    if "/" in s and re.fullmatch(r"-?\d+/\d+", s.replace(" ", "")):
        a, b = s.replace(" ", "").split("/")
        return Decimal(a) / Decimal(b)
    m = NUM.fullmatch(s)
    if m:
        return Decimal(s)
    return None


def delivered():
    per = {}
    with open(SUB) as f:
        names = [h.strip() for h in f.readline().split(",")]
        ix = {h: i for i, h in enumerate(names)}
        import true_geom as TG
        for line in f:
            p = line.rstrip("\n").split(",")
            if len(p) < len(names):
                continue
            per.setdefault(int(p[ix["n"]]), []).append(
                (Decimal(p[ix["x"]].strip()), Decimal(p[ix["y"]].strip()),
                 Decimal(p[ix["angle"]].strip())))
    return {n: Decimal(str(TG.side(c))) for n, c in per.items()}


def main(path):
    cat = json.load(open(CAT))["cases"]
    deliv = delivered()
    moved, better, worse, skipped, seen = [], [], [], 0, 0
    newest = ""
    for line in open(path):
        if not ROW.match(line):
            continue
        ticks = TICK.findall(line)
        n = int(ROW.match(line).group(1))
        seen += 1
        if len(ticks) < 4:
            continue
        up_new = value(ticks[1])          # verified upper
        up_old = None
        c = cat.get(str(n), {})
        if c.get("upper", {}).get("value"):
            up_old = Decimal(c["upper"]["value"])
        if up_new is None:
            skipped += 1
            continue
        if up_old is not None and up_new != up_old:
            d = up_old - up_new
            moved.append((n, up_old, up_new, d))
            if up_new < deliv[n] - Decimal("1e-8"):
                better.append((n, deliv[n], up_new, (deliv[n] - up_new) / Decimal(n).sqrt()))
            elif up_new > up_old:
                worse.append((n, up_old, up_new))
        m = re.search(r"\|\s*(\d{4}-\d\d-\d\d)\s*\|\s*$", line.strip())
        if m and m.group(1) > newest:
            newest = m.group(1)
    print(f"rows parsed {seen}, skipped (algebraic form) {skipped}")
    print(f"upper bounds moved since the snapshot: {len(moved)}")
    for n, o, nw, d in sorted(moved, key=lambda t: -abs(t[3]))[:20]:
        print(f"   n={n:4d}  {o} -> {nw}   delta {d:+}")
    print(f"\nnewly below our delivered side (score gain): {len(better)}")
    tot = Decimal(0)
    for n, L, nw, gain in sorted(better, key=lambda t: -t[3]):
        print(f"   n={n:4d} ours {L} -> {nw}  gain {gain:+.6f}")
        tot += gain
    print(f"   total {tot:+.6f}")
    print(f"\nraises (world got worse / correction): {len(worse)}")
    for n, o, nw in worse[:10]:
        print(f"   n={n:4d}  {o} -> {nw}")
    print(f"\nnewest reviewed date in the table: {newest}")


if __name__ == "__main__":
    sys.path.insert(0, "scripts")
    main(sys.argv[1])
