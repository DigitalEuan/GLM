"""The whole spiral, aimed where the score is.

    python3 -I src/spiral.py --hours 4 [--start out/NAME/pool.pkl] [--name s]

Each turn:
  1 loop.py        chain gadgets into rows, certify exactly, apply closure
  2 keystones      find the rectangles that LIMIT the most rows
  3 keyattack      basin hopping on the heaviest ones not yet worked
  4 lattice        tilted-block search on the same, near their own angle, then squeeze
  5 evolve         neighbours of every rectangle that just got tighter
  6 harvest        keep what beats the library; go to 1
Stop it any time; everything kept so far is in data/ and the last out/<name>_NNN/pool.pkl.
"""
import argparse
import json
import math
import os
import pickle
import shutil
import subprocess
import sys
import time

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import paths
import numpy as np
from evolve import crop, donors
from gaps import read
from keystones import analyse, prepare
from keyattack import PROVEN


def run(script, *args):
    subprocess.run([sys.executable, "-I", os.path.join(HERE, script)] + [str(x) for x in args], check=True)


def score_of(pool):
    return sum(pool[n]["side"] / math.sqrt(n) - 1 for n in range(1, 1001))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--hours", type=float, default=1)
    ap.add_argument("--start", help="pool.pkl to continue from (default: data/best_pool.pkl if present)")
    ap.add_argument("--name", default="s")
    ap.add_argument("--table", help="table.json (default: found via $SQ_REPO)")
    ap.add_argument("--keys", type=int, default=24, help="keystones hopped per turn")
    ap.add_argument("--seconds", type=float, default=45, help="seconds per keystone")
    a = ap.parse_args()
    os.makedirs(paths.DATA, exist_ok=True)
    store = os.path.join(paths.DATA, "gadgets.jsonl")
    best_pool = os.path.join(paths.DATA, "best_pool.pkl")
    registry = os.path.join(paths.DATA, "tried_keys.json")
    open(store, "a").close()
    pool_path = a.start or (best_pool if os.path.exists(best_pool) else None)
    t0 = time.time()
    turn = 0
    while time.time() - t0 < a.hours * 3600:
        turn += 1
        name = "%s_%03d" % (a.name, turn)
        work = os.path.join(paths.OUT, name)
        gfiles = sorted(os.path.join(paths.DATA, f) for f in os.listdir(paths.DATA) if f.endswith(".jsonl"))
        cmd = ["--name", name, "--gadgets"] + gfiles
        if pool_path:
            cmd += ["--extra", pool_path]
        if a.table:
            cmd += ["--table", a.table]
        if os.path.exists(os.path.join(paths.DATA, "public.pkl")):
            cmd += ["--public"]
        run("loop.py", *cmd)
        pool_path = os.path.join(work, "pool.pkl")
        shutil.copy(pool_path, best_pool)
        pool = pickle.load(open(pool_path, "rb"))
        print("=== turn %d  score %.9f" % (turn, score_of(pool)), flush=True)

        prepare(work, pool, gfiles)
        keys, _, _ = analyse(work, pool)
        best, need = read(work)
        tried = json.load(open(registry)) if os.path.exists(registry) else {}

        def rank(item):
            (w, h, d, f), weight, rows = item
            t = tried.get("%d,%d,%d" % (w, h, d))
            again = 1 + 3 * t["times"] if t and abs(t["f"] - f) < 1e-6 else 1
            return -weight / again / math.sqrt(max(w * h, 40) / 100)

        open_keys = [k for k in keys if k[0][:3] not in PROVEN and k[0][:3] in best
                     and not (k[0][0] == k[0][1] and k[0][0] <= 10)       # famous small records: leave them
                     and 20 <= k[0][0] * k[0][1] <= 400]
        chosen = sorted(open_keys, key=rank)[: a.keys]
        D = donors(work + "/donors.bin")
        keyfile, latfile = work + "/keys.txt", work + "/lattice_targets.txt"
        with open(keyfile, "w") as kf, open(latfile, "w") as lf:
            for i, ((w, h, d, f), weight, rows) in enumerate(chosen):
                kf.write("%d %d %d %.12f %d %.12f %.6f\n" % (w, h, d, f, rows, f, weight))
                q = crop(D, best, (w, h, d))
                ang = np.abs(q[:, 2] - np.round(q[:, 2] / (math.pi / 2)) * (math.pi / 2))
                tilted = ang[ang > 0.03]
                if w * h <= 200 and i < 14:
                    lf.write("%d %d %d %.12f %d %.12f %.6f\n" % (w, h, d, f, rows, f + 0.03,
                                                                 float(np.median(tilted)) if len(tilted) else -1))
                key = "%d,%d,%d" % (w, h, d)
                t = tried.get(key)
                tried[key] = {"f": f, "times": t["times"] + 1 if t and abs(t["f"] - f) < 1e-6 else 1}
        json.dump(tried, open(registry, "w"))

        run("keyattack.py", work, keyfile, work + "/hop.jsonl", "--mode", "hop", "--seconds", a.seconds, "--seed", turn + int(t0) % 1000)
        lat = work + "/lattice.jsonl"
        subprocess.run([paths.binary("lattice"), latfile, lat, "20", str(turn)], check=True)
        if os.path.exists(lat) and os.path.getsize(lat):
            run("polish_rects.py", lat, work + "/lattice_sq.jsonl", "--margin", "0.04")
        found = [work + "/hop.jsonl", work + "/lattice_sq.jsonl"]
        run("harvest.py", work, store, *found)

        # neighbours of what just improved: same structure, one row / column / square more or less
        hot = []
        for p in found:
            if os.path.exists(p):
                for line in open(p):
                    g = json.loads(line)
                    k = (min(g["w"], g["h"]), max(g["w"], g["h"]), g["d"])
                    if k in best and g["f"] < best[k][0] - 1e-5:
                        hot.append(k)
        near = {}
        for (w, h, d) in hot:
            for dw in (-1, 0, 1):
                for dh in (-1, 0, 1):
                    for dd in (-1, 0, 1):
                        k = (min(w + dw, h + dh), max(w + dw, h + dh), d + dd)
                        if (dw or dh or dd) and k in need and k in best and k[0] * k[1] <= 360 and best[k][0] - need[k][0] < 0.04:
                            near[k] = (best[k][0] - need[k][0] + 0.001) / need[k][1]
        if near:
            prepare(work, pool, gfiles)                          # library now includes the new gadgets
            only = ";".join("%d,%d,%d" % k for k in sorted(near, key=near.get)[:20])
            run("evolve.py", work, "--only", only, "--seconds", 30, "--seed", turn, "--out", "near.jsonl")
            run("harvest.py", work, store, work + "/near.jsonl")
        for big in ("donors.bin", "library.txt", "need.txt"):
            if os.path.exists(os.path.join(work, big)):
                os.remove(os.path.join(work, big))
    run("loop.py", "--name", a.name + "_last", "--extra", pool_path, "--gadgets",
        *sorted(os.path.join(paths.DATA, f) for f in os.listdir(paths.DATA) if f.endswith(".jsonl")),
        *(["--table", a.table] if a.table else []))
    shutil.copy(os.path.join(paths.OUT, a.name + "_last", "pool.pkl"), best_pool)


if __name__ == "__main__":
    main()
