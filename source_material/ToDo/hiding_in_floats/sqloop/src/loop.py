"""The discovery loop: gadgets -> composition -> exact check -> closure -> repeat.

    python3 -I src/loop.py [--rounds 12] [--offset 0] [--public] [--name run1]

Every accepted packing has an exact Fraction certificate (packbody.certify).
"""
import argparse
import json
import math
import os
import pickle
import struct
import subprocess
import sys
import time
from fractions import Fraction as F
from multiprocessing import Pool

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, HERE)
import paths

import numpy as np

import imports
import sources
from compose import compose
from packbody.certify import certify, verify_certificate

MIN_GAIN = 2e-8


def score(pool):
    return sum(pool[n]["side"] / math.sqrt(n) - 1 for n in range(1, 1001))


def state_of(cert):
    return np.array([(float(F(x)), float(F(y)), 2 * math.atan(float(F(t)))) for x, y, t in cert["squares_x_y_tanhalf"]])


def entry(state, src):
    c = certify(state, clearance=1e-13)
    return {"side": float(c["side_upper_bound"]), "state": sources.norm(state_of(c)), "cert": c, "src": src}


def closure(pool, log):
    """Removal (s(n) <= s(n+1)) and the unit L-strip (n + 2 floor(s) + 1 at s + 1), to a fixpoint."""
    changed = 0
    while True:
        moved = 0
        for n in range(999, 0, -1):
            if pool[n + 1]["side"] < pool[n]["side"] - MIN_GAIN:
                pool[n] = entry(pool[n + 1]["state"][:n], "drop<-%d" % (n + 1))
                moved += 1
        for n in range(1, 1000):
            s = pool[n]["side"]
            k = int(math.floor(s + 1e-9))
            m = n + 2 * k + 1
            if m <= 1000 and s + 1 < pool[m]["side"] - MIN_GAIN:
                a = pool[n]["state"]
                S = s + 1
                extra = [(S - 0.5, j + 0.5, 0.0) for j in range(k + 1) if j + 1 <= S + 1e-9]
                extra += [(j + 0.5, S - 0.5, 0.0) for j in range(k)]
                st = np.vstack([a, np.array(extra[:m - n])])
                if len(st) == m:
                    pool[m] = entry(st, "strip<-%d" % n)
                    moved += 1
        changed += moved
        if not moved:
            return changed


def write_donors(path, donors):
    with open(path, "wb") as fh:
        fh.write(struct.pack("<i", len(donors)))
        for a in donors:
            fh.write(struct.pack("<i", len(a)))
            fh.write(np.ascontiguousarray(a, dtype=np.float64).tobytes())


def build(job):
    rec, parts = job
    try:
        state, S = compose(rec, parts)
        if len(state) < rec["n"]:
            return rec["n"], None, "short"
        e = entry(state[-rec["n"]:] if len(state) == rec["n"] else state[len(state) - rec["n"]:], "gadgets")
        e["chain"] = [(g["w"], g["h"], g["d"], g["mode"], round(g["f"], 6)) for g in rec["chain"]]
        return rec["n"], e, None
    except Exception as err:                                     # noqa: BLE001
        return rec["n"], None, "%s: %s" % (type(err).__name__, str(err)[:200])


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--rounds", type=int, default=12)
    ap.add_argument("--offset", type=int, default=0)
    ap.add_argument("--public", action="store_true", help="also use public witnesses/certificates as donors")
    ap.add_argument("--name", default="run1")
    ap.add_argument("--table", default=None, help="table.json (default: found via paths.py / $SQ_REPO)")
    ap.add_argument("--extra", nargs="*", default=[], help="pickles of earlier pools to start from / donate")
    ap.add_argument("--gadgets", nargs="*", default=[], help="evolved rectangle gadgets (jsonl) to donate")
    ap.add_argument("--csv", nargs="*", default=[], help="other submission CSVs: better rows are imported, all rows donate")
    a = ap.parse_args()
    out = os.path.join(ROOT, "out", a.name)
    os.makedirs(out, exist_ok=True)
    t0 = time.time()

    def log(msg):
        line = "[%6.0fs] %s" % (time.time() - t0, msg)
        print(line, flush=True)
        with open(os.path.join(out, "log.txt"), "a") as fh:
            fh.write(line + "\n")

    lib = paths.binary("gadgets")
    table = sources.table(a.table)
    pool = {n: {"side": sources.side(s), "state": s, "src": "table"} for n, s in table.items()}
    older = []
    for p in a.extra:
        for n, e in pickle.load(open(p, "rb")).items():
            older.append(e["state"])
            if e["side"] < pool[n]["side"] - MIN_GAIN:
                pool[n] = e
    public = []
    if a.public:
        P = pickle.load(open(os.path.join(ROOT, "data", "public.pkl"), "rb"))
        public = [P[k] for k in sorted(P)]
    evolved = []
    for p in a.gadgets:
        for line in open(p):
            evolved.append(sources.norm(json.loads(line)["state"]))
    public += evolved
    log("%d evolved gadgets donated" % len(evolved))
    for path in a.csv:
        found = imports.read(path)
        took, refused, gain = 0, 0, 0.0
        for n, st in sorted(found.items()):
            older.append(st)
            if 1 <= n <= 1000 and sources.side(st) < pool[n]["side"] - MIN_GAIN:
                e = entry(st, "import:" + os.path.basename(path))
                if e["side"] < pool[n]["side"] - MIN_GAIN:
                    gain += (pool[n]["side"] - e["side"]) / math.sqrt(n)
                    pool[n] = e
                    took += 1
                else:
                    refused += 1
        public += found.values()
        log("%s: %d packings read, %d rows imported (gain %.6f), %d not better once made exact"
            % (os.path.basename(path), len(found), took, gain, refused))
    base = score(pool)
    log("start score %.9f" % base)
    c = closure(pool, log)
    log("closure on the start table: %d rows, score %.9f" % (c, score(pool)))
    seen = set()
    history = []
    for rnd in range(1, a.rounds + 1):
        donors = [pool[n]["state"] for n in range(1, 1001)]
        if rnd == 1:
            donors += public + older
        else:
            donors += public
        write_donors(os.path.join(out, "donors.bin"), donors)
        with open(os.path.join(out, "targets.txt"), "w") as fh:
            for n in range(2, 1001):
                fh.write("%d %.15f\n" % (n, pool[n]["side"]))
        subprocess.run([lib, os.path.join(out, "donors.bin"), os.path.join(out, "targets.txt"),
                        os.path.join(out, "chains_%02d.jsonl" % rnd), str(a.offset)], check=True)
        recs = [json.loads(l) for l in open(os.path.join(out, "chains_%02d.jsonl" % rnd))]
        before = score(pool)
        jobs = [(r, {g["donor"]: donors[g["donor"]] for g in r["chain"]}) for r in recs]
        direct, bad = 0, []
        with Pool(os.cpu_count()) as mp:
            for n, e, err in mp.imap_unordered(build, jobs, chunksize=2):
                if err:
                    bad.append((n, err))
                elif e["side"] < pool[n]["side"] - MIN_GAIN:
                    pool[n] = e
                    direct += 1
        c = closure(pool, log)
        now = score(pool)
        history.append(now)
        log("round %d: %d chains, %d rows built and certified, %d by closure, %d failed; score %.9f (round gain %.6f)"
            % (rnd, len(recs), direct, c, len(bad), now, before - now))
        if bad:
            log("  first failures: %s" % bad[:3])
        pickle.dump(pool, open(os.path.join(out, "pool.pkl"), "wb"))
        if before - now < 2e-6:
            break
    log("done: score %.9f, total gain %.6f" % (score(pool), base - score(pool)))


if __name__ == "__main__":
    main()
