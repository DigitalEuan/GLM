"""Carry a good tilted-block rectangle over to nearby, roomier shapes.

A rectangle (w,h,d,f) plus a columns and b rows of upright squares is a valid
(w+a, h+b, d, f).  With room in both directions the block can usually turn and
settle to a smaller f.  Each such seed is squeezed and hopped.

    python3 -I src/transfer.py RUNDIR OUT.jsonl SOURCES.jsonl [...] [--seconds 25] [--max 24]
"""
import argparse
import json
import math
import os
import sys
import time
from multiprocessing import Pool

os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

import rect
from gaps import read
from keyattack import block_move


def grow(rng, z, w, h, a, b):
    """Insert a columns and b rows of upright squares at random positions."""
    q = z.copy()
    for axis, extra, length in ((0, a, h), (1, b, None)):
        for _ in range(extra):
            width = w if axis == 0 else h
            other = h if axis == 0 else w
            c = float(rng.choice([0.0, width, rng.integers(0, width + 1)]))
            q[q[:, axis] > c, axis] += 1.0
            line = np.zeros((other, 3))
            line[:, axis] = c + 0.5
            line[:, 1 - axis] = np.arange(other) + 0.5
            q = np.vstack([q, line])
            if axis == 0:
                w += 1
            else:
                h += 1
    return q, w, h


def work(job):
    key, src, have, useful, seconds, seed = job
    w, h, d = key
    rng = np.random.default_rng(seed)
    t0 = time.time()
    sw, sh = src["w"], src["h"]
    base = np.array(src["state"])
    best_f, best_q = have, None
    tries = 0
    while time.time() - t0 < seconds and best_f >= useful - 0.004:
        q, gw, gh = grow(rng, base, sw, sh, w - sw, h - sh)
        assert (gw, gh) == (w, h) and len(q) == w * h + d
        target = min(best_f, src["f"]) - float(rng.choice([0.001, 0.004, 0.012]))
        p = block_move(rng, q, w, h, target, int(rng.choice([1, 2, 3, 3]))) if tries else None
        if p is None:
            p = q.copy()
        p[:, :2] *= np.array([(w + target) / (w + src["f"]), (h + target) / (h + src["f"])])
        p, E = rect.hop(p, w, h, target, int(rng.integers(1, 2 ** 62)), int(rng.integers(2, 20)), np.ones(8), iters=500)
        tries += 1
        start = p if E < 2e-4 else q
        z, f = rect.squeeze(start, w, h, max_iter=80, deadline=time.time() + 8)
        if z is not None and f < best_f - 1e-9:
            best_f, best_q = f, z
            base, sw, sh, src = z, w, h, dict(w=w, h=h, f=f)
    return key, have, useful, best_f, best_q, tries


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("run")
    ap.add_argument("out")
    ap.add_argument("sources", nargs="+")
    ap.add_argument("--seconds", type=float, default=25)
    ap.add_argument("--max", type=int, default=24)
    ap.add_argument("--seed", type=int, default=1)
    a = ap.parse_args()
    best, need = read(a.run)
    cand = {}
    for path in a.sources:
        if not os.path.exists(path):
            continue
        for line in open(path):
            g = json.loads(line)
            z = np.array(g["state"])
            w, h = g["w"], g["h"]
            if w > h:
                w, h = h, w
                z = np.c_[z[:, 1], z[:, 0], math.pi / 2 - z[:, 2]]
            t = z[:, 2] - np.round(z[:, 2] / (math.pi / 2)) * (math.pi / 2)
            if (np.abs(t) > 0.03).sum() < 3:
                continue
            for da in range(0, 4):
                for db in range(0, 4):
                    k = (w + da, h + db, g["d"])
                    if not (da or db) or k[0] > k[1] or k not in need or k[1] > 31 or k[0] * k[1] > 360:
                        continue
                    useful, rows = need[k]
                    have = best[k][0] if k in best else 0.999
                    room = useful - (g["f"] - 0.006 * (da + db))      # how far below the threshold we might get
                    if have <= useful or room < 0:
                        continue
                    pri = -rows * min(room, 0.01) / math.sqrt(k[0] * k[1])
                    if k not in cand or pri < cand[k][0]:
                        cand[k] = (pri, dict(w=w, h=h, f=g["f"], state=z.tolist()), have, useful)
    keys = sorted(cand, key=lambda k: cand[k][0])[: a.max]
    print(len(keys), "transfer targets of", len(cand), flush=True)
    jobs = [(k, cand[k][1], cand[k][2], cand[k][3], a.seconds, a.seed * 131 + i) for i, k in enumerate(keys)]
    won = good = 0
    with Pool(os.cpu_count()) as pool, open(a.out, "a") as fh:
        for k, have, useful, f, q, tries in pool.imap_unordered(work, jobs):
            if q is not None and f < have - 1e-7:
                won += 1
                good += f < useful
                fh.write(json.dumps({"w": k[0], "h": k[1], "d": k[2], "f": f, "old": have, "useful": useful, "state": q.tolist()}) + "\n")
                fh.flush()
                print("  (%d,%d,%d) %.6f -> %.6f  useful below %.6f%s" % (k + (have, f, useful, "  USEFUL" if f < useful else "")), flush=True)
    print("transfer: %d of %d tightened, %d useful" % (won, len(keys), good))


if __name__ == "__main__":
    main()
