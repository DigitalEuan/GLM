"""sample_scored.py -- run v10 on a sample of scored puzzles and compare with the
best checkpoint program per puzzle.  Prints the ratio distribution and examples.

usage: python3 sample_scored.py [--n 50] [--start 0] [--show 5]
"""
import argparse
import collections
import csv
import json
import subprocess
import sys
import time

sys.path.insert(0, "/home/z/my-project/scripts/arc")
from validate_submission import validate_program  # noqa: E402

BIN = "/home/z/my-project/scripts/arc/v10/ssc10"
MOTIFS = "/home/z/my-project/scripts/arc/v9/motifs.json"
CKPT = "/home/z/my-project/download/santa2026_resonant/engine_checkpoint.jsonl"
PUZ = "/home/z/my-project/upload/puzzles.csv"

ap = argparse.ArgumentParser()
ap.add_argument("--n", type=int, default=50)
ap.add_argument("--start", type=int, default=0)
ap.add_argument("--show", type=int, default=5)
a = ap.parse_args()
ref = {}
for line in open(CKPT):
    r = json.loads(line)
    if r.get("valid"):
        ref[r["id"]] = r["instructions"]
rows = list(csv.DictReader(open(PUZ)))[a.start: a.start + a.n]
lines, meta = [], []
for r in rows:
    seeds, targets, limit = json.loads(r["starting_values"]), json.loads(r["targets"]), int(r["value_limit"])
    lines.append(" ".join([r["id"], str(limit), str(len(seeds)), str(len(targets))]
                          + [str(x) for x in seeds] + [str(x) for x in targets]))
    meta.append((r["id"], seeds, targets, limit))
t0 = time.time()
p = subprocess.run([BIN, "--motifs", MOTIFS], input="\n".join(lines) + "\n", capture_output=True, text=True)
dt = time.time() - t0
outs = [json.loads(x) for x in p.stdout.strip().split("\n")]
t10 = tref = wins = ties = 0
bad = 0
ratios = collections.Counter()
ex = []
for (pid, seeds, targets, limit), x in zip(meta, outs):
    n, err = validate_program(seeds, x.get("program") or [], limit, targets, 48)
    rf = ref.get(pid)
    if err is not None or n is None:
        bad += 1
        print(f"{pid}: INVALID {err} {x.get('error')}")
        continue
    t10 += n
    tref += rf or 0
    wins += n < (rf or 10 ** 9)
    ties += n == rf
    ratios[min(9, int(10 * n / max(rf, 1))) if rf else 0] += 1
    ex.append((n, rf, pid, x.get("waves"), x.get("multi"), len(targets)))
print(f"{len(meta)} puzzles in {dt:.0f}s; invalid {bad}; v10 {t10} vs best {tref}; v10 wins {wins}, ties {ties}")
print("ratio histogram (v10/best, tenths):", sorted(ratios.items()))
for e in ex[: a.show]:
    print("  ", e)
