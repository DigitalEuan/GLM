"""Evolve rectangle gadgets: lower the bloat f of (w, h, d) by squeeze and basin hopping."""
import argparse
import json
import math
import os
import struct
import sys
import time
from multiprocessing import Pool

os.environ["OMP_NUM_THREADS"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

import numpy as np

import rect
from compose import gadget
from gaps import read


def donors(path):
    d = open(path, "rb").read()
    c = struct.unpack_from("<i", d)[0]
    o, out = 4, []
    for _ in range(c):
        n = struct.unpack_from("<i", d, o)[0]
        o += 4
        out.append(np.frombuffer(d, np.float64, 3 * n, o).reshape(n, 3).copy())
        o += 24 * n
    return out


def crop(D, best, k):
    if k not in best:
        return None
    f, (did, sym, ox, oy), swap = best[k]
    w, h, d = k
    if swap:
        w, h = h, w
    q = gadget(D[did], dict(sym=sym, ox=ox, oy=oy, w=w, h=h, d=d, f=f))
    if swap:
        q = np.c_[q[:, 1], q[:, 0], math.pi / 2 - q[:, 2]]
    return q


BIRTHS = ["jitter", "remove-from-d+1", "add-column", "add-row", "scatter", "tilted-patch", "stretch-x", "stretch-y"]


def births(rng, seeds, w, h, d, target, kind):
    n = w * h + d
    own, more, narrow, short = seeds
    if kind == 1 and more is not None:
        q = np.delete(more, rng.integers(len(more)), axis=0)
    elif kind == 2 and narrow is not None:
        col = np.c_[np.full(h, w - 0.5), np.arange(h) + 0.5, np.zeros(h)]
        q = np.vstack([narrow, col])
    elif kind == 3 and short is not None:
        row = np.c_[np.arange(w) + 0.5, np.full(w, h - 0.5), np.zeros(w)]
        q = np.vstack([short, row])
    elif kind == 6 and narrow is not None:      # stretch: open a unit slot anywhere and fill it
        c = rng.uniform(0.5, max(0.6, w - 1.5))
        p = narrow.copy()
        p[p[:, 0] > c, 0] += 1
        col = np.c_[np.full(h, c + 0.5), np.arange(h) + 0.5, np.zeros(h)]
        q = np.vstack([p, col])
    elif kind == 7 and short is not None:
        c = rng.uniform(0.5, max(0.6, h - 1.5))
        p = short.copy()
        p[p[:, 1] > c, 1] += 1
        row = np.c_[np.arange(w) + 0.5, np.full(w, c + 0.5), np.zeros(w)]
        q = np.vstack([p, row])
    elif kind == 4 or own is None:
        q = np.c_[rng.uniform(0.5, w + target - 0.5, n), rng.uniform(0.5, h + target - 0.5, n),
                  rng.choice([0, math.pi / 4, 0.3], n) + rng.normal(0, 0.15, n)]
    elif kind == 5:                       # a tilted lattice block in a frame of axis squares
        a = rng.uniform(0.15, math.pi / 4)
        q = own.copy()
        c = rng.uniform((1, 1), (max(1.01, w - 1), max(1.01, h - 1)))
        near = np.hypot(q[:, 0] - c[0], q[:, 1] - c[1]) < rng.uniform(1.5, max(2.0, min(w, h) / 1.5))
        p = q[near, :2] - c
        q[near, :2] = p @ np.array([[math.cos(a), math.sin(a)], [-math.sin(a), math.cos(a)]]) + c
        q[near, 2] = a
    else:
        q = own.copy()
        q[:, :2] += rng.normal(0, rng.uniform(0.02, 0.25), (len(q), 2))
        q[:, 2] += rng.normal(0, 0.05, len(q))
    assert len(q) == n
    q = q.copy()
    h_ = (np.abs(np.cos(q[:, 2])) + np.abs(np.sin(q[:, 2]))) / 2
    ex, ey = (q[:, 0] + h_).max(), (q[:, 1] + h_).max()
    q[:, 0] *= (w + target) / ex
    q[:, 1] *= (h + target) / ey
    return q


def work(job):
    k, seeds, start_f, seconds, seed, prior = job
    w, h, d = k
    rng = np.random.default_rng(seed)
    t0 = time.time()
    best_f, best_q = start_f, seeds[0]
    if best_q is not None:
        z, f = rect.squeeze(best_q, w, h, deadline=t0 + seconds)
        if f < best_f - 1e-10:
            best_f, best_q = f, z
    tries = 0
    used = np.zeros(8, int)
    won_by = np.zeros(8, int)
    weight = (prior[1] + 0.3) / (prior[0] + 30.0)          # which births have paid off so far
    weight = 0.7 * weight / weight.sum() + 0.3 / 8
    while time.time() - t0 < seconds:
        target = min(best_f, 0.999) - float(rng.choice([1e-4, 0.002, 0.008, 0.025]))
        kind = int(rng.choice(8, p=weight))
        used[kind] += 1
        q = births(rng, seeds, w, h, d, target, kind)
        q, E = rect.hop(q, w, h, target, int(rng.integers(1, 2 ** 62)), int(rng.integers(5, 60)),
                        np.ones(8), iters=400)
        tries += 1
        if E < 2e-4:                     # nearly legal: let the squeeze finish the job
            z, f = rect.squeeze(q, w, h, max_iter=80, deadline=time.time() + 8)
            if z is not None and f < best_f - 1e-9:
                best_f, best_q = f, z
                seeds = (z,) + seeds[1:]
                won_by[kind] += 1
    return k, start_f, best_f, None if best_q is None else best_q, tries, used, won_by


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run", help="loop output directory holding donors.bin, library.txt, need.txt")
    ap.add_argument("--seconds", type=float, default=6)
    ap.add_argument("--max-area", type=int, default=80)
    ap.add_argument("--gap", type=float, default=0.02)
    ap.add_argument("--limit", type=int, default=100)
    ap.add_argument("--only", help="w,h,d;w,h,d")
    ap.add_argument("--out", default="evolved.jsonl")
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--tried", help="json registry of gadgets already worked on")
    a = ap.parse_args()
    D = donors(a.run + "/donors.bin")
    best, need = read(a.run)
    if a.only:
        keys = [tuple(map(int, s.split(","))) for s in a.only.split(";")]
    else:
        cand = [(best[k][0] - u, k, c) for k, (u, c) in need.items()
                if k in best and k[0] * k[1] <= a.max_area and best[k][0] - u <= a.gap and k[0] >= 2]
        # most rows helped per square optimised, nearest first
        tried = json.load(open(a.tried)) if a.tried and os.path.exists(a.tried) else {}

        def rank(r):
            gap, k, rows = r
            t = tried.get("%d,%d,%d" % k)
            again = 1 + 4 * t["times"] if t and abs(t["f"] - best[k][0]) < 1e-7 else 1
            return (gap + 0.001) * (k[0] * k[1]) * again / rows

        cand.sort(key=rank)
        keys = [r[1] for r in cand[:a.limit]]
        if a.tried:
            for k in keys:
                key = "%d,%d,%d" % k
                t = tried.get(key)
                tried[key] = {"f": best[k][0], "times": (t["times"] + 1 if t and abs(t["f"] - best[k][0]) < 1e-7 else 1)}
            json.dump(tried, open(a.tried, "w"))
    stats = os.path.join(os.path.dirname(HERE), "data", "births.json")
    prior = np.array(json.load(open(stats))) if os.path.exists(stats) else np.zeros((2, 8))
    jobs = []
    for i, k in enumerate(keys):
        w, h, d = k
        seeds = (crop(D, best, k), crop(D, best, (w, h, d + 1)),
                 crop(D, best, (w - 1, h, d)) if w - 1 <= h else None,
                 crop(D, best, (w, h - 1, d)) if w <= h - 1 else None)
        f = best[k][0] if k in best else 0.999
        jobs.append((k, seeds, f, a.seconds, a.seed * 1000 + i, prior.copy()))
    won = 0
    with Pool(os.cpu_count()) as pool, open(os.path.join(a.run, a.out), "a") as fh:
        for k, f0, f1, q, tries, used, won_by in pool.imap_unordered(work, jobs):
            prior[0] += used
            prior[1] += won_by
            if f1 < f0 - 1e-7:
                won += 1
                fh.write(json.dumps({"w": k[0], "h": k[1], "d": k[2], "f": f1, "old": f0, "state": q.tolist()}) + "\n")
                fh.flush()
                print("  gadget %s: f %.6f -> %.6f  (%d tries)" % (k, f0, f1, tries), flush=True)
    json.dump(prior.tolist(), open(stats, "w"))
    print("%d of %d gadgets tightened" % (won, len(jobs)))
    print("  births that paid: " + ", ".join("%s %d/%d" % (b, w_, u) for b, u, w_ in zip(BIRTHS, prior[0], prior[1])))


if __name__ == "__main__":
    main()
