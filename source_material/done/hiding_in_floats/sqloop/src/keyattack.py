"""Put the compute where the score is: work on the gadgets that limit the most rows.

    python3 -I src/keyattack.py RUNDIR KEYS.txt OUT.jsonl [--mode squeeze|hop] [--seconds S] [--top N]

RUNDIR holds donors.bin and library.txt; KEYS.txt comes from keystones.py.
squeeze: fixed-angle-and-position LP descent from the current crop (fast, every keystone).
hop:     basin hopping at slightly smaller bloat, time shared by weight.
"""
import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np

import rect
from evolve import births, crop, donors
from gaps import read

MOVES = ("jitter", "slide-rows", "relocate", "turn-block", "other")


def block_move(rng, z, w, h, target, kind):
    """Moves that respect the anatomy of a tilted-block rectangle: rows that can slide,
    upright frame squares that can change place, and a block that can turn."""
    q = z.copy()
    t = q[:, 2] - np.round(q[:, 2] / (math.pi / 2)) * (math.pi / 2)
    tilted = np.flatnonzero(np.abs(t) > 0.03)
    if len(tilted) < 3:
        return None
    a = float(np.median(t[tilted]))
    block = tilted[np.abs(t[tilted] - a) < 0.03]
    if len(block) < 3:
        return None
    c, s = math.cos(a), math.sin(a)
    if kind == 1:                                   # slide one to three whole rows along their length
        if rng.random() < 0.5:
            c, s = -s, c                            # columns instead of rows
        u = q[block, 0] * c + q[block, 1] * s
        v = -q[block, 0] * s + q[block, 1] * c
        for _ in range(int(rng.integers(1, 4))):
            row = block[np.abs(v - v[rng.integers(len(v))]) < 0.45]
            step = float(rng.choice([-1.0, 1.0])) * rng.uniform(0.05, 0.7)
            q[row, 0] += step * c
            q[row, 1] += step * s
    elif kind == 2:                                 # take a few squares out and drop them elsewhere
        for _ in range(int(rng.integers(1, 4))):
            i = int(rng.integers(len(q)))
            j = int(rng.integers(len(q)))
            q[i, :2] = q[j, :2] + rng.normal(0, 0.45, 2)
            q[i, 2] = q[j, 2] if rng.random() < 0.7 else rng.uniform(-0.78, 0.78)
    else:                                           # turn the whole block a little
        da = float(rng.choice([-1.0, 1.0])) * rng.uniform(0.004, 0.06)
        m = q[block, :2].mean(axis=0)
        p = q[block, :2] - m
        q[block, :2] = p @ np.array([[math.cos(da), math.sin(da)], [-math.sin(da), math.cos(da)]]) + m
        q[block, 2] += da
    half = (np.abs(np.cos(q[:, 2])) + np.abs(np.sin(q[:, 2]))) / 2
    q[:, 0] = np.clip(q[:, 0], half, w + target - half)
    q[:, 1] = np.clip(q[:, 1], half, h + target - half)
    return q


PROVEN = {(1, 1, 1), (1, 1, 2), (1, 1, 3), (2, 2, 1), (2, 2, 2), (3, 3, 1), (2, 2, 3), (2, 2, 4), (2, 2, 5)}


def work(job):
    k, weight, seeds, f0, mode, seconds, seed = job
    w, h, d = k
    t0 = time.time()
    best_q, best_f = seeds[0], f0
    z, f = rect.squeeze(best_q, w, h, max_iter=150, deadline=t0 + (20 if mode == "squeeze" else min(15, seconds)))
    if z is not None and f < best_f - 1e-9:
        best_q, best_f = z, f
    tries = 0
    wins = []
    if mode == "hop":
        rng = np.random.default_rng(seed)
        seeds = (best_q,) + seeds[1:]
        while time.time() - t0 < seconds:
            target = best_f - float(rng.choice([3e-5, 5e-4, 0.002, 0.008]))
            move = int(rng.choice(5, p=[0.2, 0.25, 0.2, 0.15, 0.2]))
            q = None
            if 1 <= move <= 3:
                q = block_move(rng, seeds[0], w, h, target, move)
            if q is None:
                move = 0 if move == 0 else 4
                q = births(rng, seeds, w, h, d, target, 0 if move == 0 else int(rng.choice([1, 2, 3, 5, 5, 6, 7])))
            hops = int(rng.integers(1, 12)) if 1 <= move <= 3 else int(rng.integers(5, 40))
            q, E = rect.hop(q, w, h, target, int(rng.integers(1, 2 ** 62)), hops, np.ones(8), iters=500)
            tries += 1
            if E < 2e-4:
                z, f = rect.squeeze(q, w, h, max_iter=80, deadline=time.time() + 8)
                if z is not None and f < best_f - 1e-9:
                    best_q, best_f = z, f
                    seeds = (z,) + seeds[1:]
                    wins.append((MOVES[move], round(best_f, 9)))
    return k, weight, f0, best_f, best_q, tries, wins


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("keys")
    ap.add_argument("out")
    ap.add_argument("--mode", default="squeeze")
    ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--top", type=int, default=1000)
    ap.add_argument("--skip", type=int, default=0)
    ap.add_argument("--max-area", type=int, default=600)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    D = donors(a.run + "/donors.bin")
    best, need = read(a.run)
    jobs = []
    for i, line in enumerate(open(a.keys)):
        r = line.split()
        k = (int(r[0]), int(r[1]), int(r[2]))
        if k in PROVEN or k not in best or k[0] * k[1] > a.max_area or k[0] < 2:
            continue
        w, h, d = k
        seeds = (crop(D, best, k), crop(D, best, (w, h, d + 1)),
                 crop(D, best, (w - 1, h, d)) if w - 1 <= h else None,
                 crop(D, best, (w, h - 1, d)) if w <= h - 1 else None)
        jobs.append((k, float(r[6]), seeds, best[k][0], a.mode, a.seconds, a.seed * 997 + i))
    jobs = jobs[a.skip: a.skip + a.top]
    print(len(jobs), "keystones,", a.mode, flush=True)
    total = 0.0
    won = 0
    with Pool(os.cpu_count()) as pool, open(a.out, "a") as fh:
        for k, weight, f0, f1, q, tries, wins in pool.imap_unordered(work, jobs):
            if f1 < f0 - 1e-7:
                won += 1
                total += weight * (f0 - f1)
                fh.write(json.dumps({"w": k[0], "h": k[1], "d": k[2], "f": f1, "old": f0, "weight": weight, "moves": wins, "state": q.tolist()}) + "\n")
                fh.flush()
                print("  (%d,%d,%d) %.9f -> %.9f  weight %.3f  worth %.6f  (%d tries)" % (k + (f0, f1, weight, weight * (f0 - f1), tries)), flush=True)
    print("%d of %d keystones tightened; first-order worth %.6f" % (won, len(jobs), total))


if __name__ == "__main__":
    main()
