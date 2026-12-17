"""Which rectangle gadgets set the side of the most rows?

    python3 -I src/keystones.py POOL.pkl [--top 30]

Every row a chain can explain is re-derived (targets a hair above the current
sides).  A chain's side is K + max(f), so only the gadget with the largest bloat
matters.  Weight of a gadget = sum of 1/sqrt(n) over the rows it limits.
Lowering it by delta lowers the score by about weight * delta, until the next
gadget in those chains becomes the limit.
"""
import argparse
import glob
import json
import math
import os
import pickle
import subprocess
import sys
from collections import defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths
import sources


def donor_set(pool, gadget_files, public=True):
    d = [pool[n]["state"] for n in range(1, 1001)]
    p = os.path.join(paths.DATA, "public.pkl")
    if public and os.path.exists(p):
        P = pickle.load(open(p, "rb"))
        d += [P[k] for k in sorted(P)]
    for f in gadget_files:
        d += [sources.norm(json.loads(line)["state"]) for line in open(f)]
    return d


def default_gadget_files():
    return sorted(glob.glob(os.path.join(paths.DATA, "*.jsonl")))


def prepare(run, pool, gadget_files):
    """Writes donors.bin, targets.txt, library.txt, need.txt, rechains.jsonl into run."""
    from loop import write_donors
    os.makedirs(run, exist_ok=True)
    write_donors(run + "/donors.bin", donor_set(pool, gadget_files))
    with open(run + "/targets.txt", "w") as a, open(run + "/targets_re.txt", "w") as b:
        for n in range(2, 1001):
            a.write("%d %.15f\n" % (n, pool[n]["side"]))
            b.write("%d %.15f\n" % (n, pool[n]["side"] + 5e-7))
    exe = paths.binary("gadgets")
    env = dict(os.environ, NEED=run + "/need.txt", DUMP=run + "/library.txt")
    subprocess.run([exe, run + "/donors.bin", run + "/targets.txt", os.devnull, "0"], env=env, check=True)
    subprocess.run([exe, run + "/donors.bin", run + "/targets_re.txt", run + "/rechains.jsonl", "0"], check=True)


def analyse(run, pool):
    chain = {}
    for line in open(run + "/rechains.jsonl"):
        r = json.loads(line)
        if r["K"] + r["F"] <= pool[r["n"]]["side"] + 6e-7:
            chain[r["n"]] = r
    parent = {n: n for n in chain}       # rows derived by removal (same side) or unit L-strip
    for _ in range(60):
        for n in range(999, 0, -1):
            if n not in parent and n + 1 in parent and abs(pool[n + 1]["side"] - pool[n]["side"]) < 1e-6:
                parent[n] = parent[n + 1]
        for n in range(1, 1000):
            m = n + 2 * int(math.floor(pool[n]["side"] + 1e-9)) + 1
            if m <= 1000 and n in parent and m not in parent and abs(pool[n]["side"] + 1 - pool[m]["side"]) < 1e-6:
                parent[m] = parent[n]
    weight, rows = defaultdict(float), defaultdict(int)
    for n, p in parent.items():
        c = chain[p]["chain"]
        top = max(g["f"] for g in c)
        lim = {(min(g["w"], g["h"]), max(g["w"], g["h"]), g["d"], round(g["f"], 9)) for g in c if g["f"] >= top - 2e-6}
        for k in lim:
            weight[k] += 1 / math.sqrt(n) / len(lim)
            rows[k] += 1
    grid = sum(1 for n in range(1, 1001) if pool[n]["side"] >= math.ceil(math.sqrt(n)) - 1e-9)
    keys = [(k, weight[k], rows[k]) for k in sorted(weight, key=lambda k: -weight[k])]
    return keys, grid, len(parent)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pool")
    ap.add_argument("--top", type=int, default=30)
    ap.add_argument("--run", default=os.path.join(paths.OUT, "keys"))
    a = ap.parse_args()
    pool = pickle.load(open(a.pool, "rb"))
    prepare(a.run, pool, default_gadget_files())
    keys, grid, explained = analyse(a.run, pool)
    print("rows: %d plain grid, %d explained by a chain (directly or by closure), %d other" % (grid, explained, 1000 - grid - explained))
    total = sum(w for _, w, _ in keys)
    print("%d limiting gadgets, total weight %.2f" % (len(keys), total))
    acc = 0.0
    for i, (k, w, r) in enumerate(keys[: a.top]):
        acc += w
        print("%3d  (%2d,%2d,%2d) f=%.9f  rows %3d  weight %.3f  cumulative %4.1f%%" % (i + 1, k[0], k[1], k[2], k[3], r, w, 100 * acc / total))


if __name__ == "__main__":
    main()
