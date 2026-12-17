"""Squeeze (and optionally shake) rectangle gadgets from a jsonl file.

    python3 -I src/polish_rects.py IN.jsonl OUT.jsonl [--margin 0.03] [--hops 0]

Only gadgets whose bloat is within --margin of their usefulness threshold are worked on.
"""
import argparse
import json
import os
import sys
import time
from multiprocessing import Pool

os.environ["OMP_NUM_THREADS"] = "1"
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import numpy as np

import rect


def work(job):
    g, hops, seed = job
    w, h = g["w"], g["h"]
    t0 = time.time()
    z = np.array(g["state"])
    f = g["f"]
    q, f1 = rect.squeeze(z, w, h, max_iter=100, deadline=t0 + 6)
    if q is not None and f1 < f:
        z, f = q, f1
    rng = np.random.default_rng(seed)
    end = time.time() + hops
    while time.time() < end and f >= g.get("useful", 0):
        target = f - float(rng.choice([1e-4, 0.003, 0.012]))
        p = z.copy()
        p[:, :2] *= np.array([(w + target) / (w + f), (h + target) / (h + f)])
        p, E = rect.hop(p, w, h, target, int(rng.integers(1, 2 ** 62)), int(rng.integers(5, 40)), np.ones(8), iters=400)
        if E < 2e-4:
            q, f1 = rect.squeeze(p, w, h, max_iter=80, deadline=time.time() + 5)
            if q is not None and f1 < f - 1e-9:
                z, f = q, f1
    return dict(g, f=f, state=z.tolist(), before=g["f"])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("inp")
    ap.add_argument("out")
    ap.add_argument("--margin", type=float, default=0.03)
    ap.add_argument("--hops", type=float, default=0)
    a = ap.parse_args()
    G = [json.loads(l) for l in open(a.inp)]
    G = [g for g in G if g["f"] - g.get("useful", 0) <= a.margin or "useful" not in g]
    print(len(G), "gadgets to squeeze")
    useful = 0
    with Pool(os.cpu_count()) as pool, open(a.out, "a") as fh:
        for g in pool.imap_unordered(work, [(g, a.hops, i) for i, g in enumerate(G)]):
            fh.write(json.dumps(g) + "\n")
            fh.flush()
            if "useful" in g and g["f"] < g["useful"]:
                useful += 1
                print("  USEFUL (%d,%d,%d) %.6f < %.6f" % (g["w"], g["h"], g["d"], g["f"], g["useful"]), flush=True)
            elif "useful" not in g:
                print("  (%d,%d,%d) %.6f -> %.6f" % (g["w"], g["h"], g["d"], g["before"], g["f"]), flush=True)
    print(useful, "now below the usefulness threshold")


if __name__ == "__main__":
    main()
