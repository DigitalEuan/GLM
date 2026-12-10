"""dump_program.py -- print a checkpoint program (default) or the v10 program for
one scored puzzle, annotated with register values and target hits.

usage: python3 dump_program.py scored_0001 [--v10] [--max 400]
"""
import argparse
import csv
import json
import subprocess

BIN = "/home/z/my-project/scripts/arc/v10/ssc10"
MOTIFS = "/home/z/my-project/scripts/arc/v9/motifs.json"
CKPT = "/home/z/my-project/download/santa2026_resonant/engine_checkpoint.jsonl"
PUZ = "/home/z/my-project/upload/puzzles.csv"

ap = argparse.ArgumentParser()
ap.add_argument("pid")
ap.add_argument("--v10", action="store_true")
ap.add_argument("--max", type=int, default=400)
a = ap.parse_args()
row = next(r for r in csv.DictReader(open(PUZ)) if r["id"] == a.pid)
seeds, targets, limit = json.loads(row["starting_values"]), json.loads(row["targets"]), int(row["value_limit"])
if a.v10:
    line = " ".join([a.pid, str(limit), str(len(seeds)), str(len(targets))]
                    + [str(x) for x in seeds] + [str(x) for x in targets])
    res = json.loads(subprocess.run([BIN, "--motifs", MOTIFS], input=line + "\n", capture_output=True, text=True).stdout)
    prog, eng = res["program"], "v10"
else:
    rec = next(json.loads(x) for x in open(CKPT) if f'"id": "{a.pid}"' in x)
    prog, eng = rec["_program"], rec.get("engine")
print(a.pid, "seeds", seeds, "limit", limit, "targets", len(targets), "engine", eng, "len", len(prog))
tset = set(targets)
reg = list(seeds) + [0] * (48 - len(seeds))
hits = 0
for i, w in enumerate(prog[: a.max]):
    op, x_, y_, d = w
    x, y = reg[x_], reg[y_]
    v = x + y if op == "+" else x - y if op == "-" else x * y if op == "*" else x // y
    reg[d] = v
    tg = v in tset
    hits += tg
    print(f"{i:3d} {op} r{x_:2d}({x}) r{y_:2d}({y}) -> r{d:2d}{'*' if tg else ' '} = {v}")
print("target hits:", hits, "of", len(tset))
