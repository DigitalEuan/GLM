"""trace_puzzle.py -- run the v10 engine verbosely on one puzzle and summarise
where its wires go (by kind and by destination cell), plus per-wave sizes.

usage: python3 trace_puzzle.py practice_0001 [--src practice|scored] [--raw]
"""
import argparse
import collections
import csv
import json
import re
import subprocess

BIN = "/home/z/my-project/scripts/arc/v10/ssc10"
MOTIFS = "/home/z/my-project/scripts/arc/v9/motifs.json"
UP = "/home/z/my-project/upload"
WIRE = re.compile(r"w(\d+)\s+(\w+)(\d+) \((\d),(\d)\)[+*/-]\((\d),(\d)\) -> \((\d),(\d)\) = (\d+)")

ap = argparse.ArgumentParser()
ap.add_argument("pid")
ap.add_argument("--src", default="practice")
ap.add_argument("--raw", action="store_true")
a = ap.parse_args()
rows = list(csv.DictReader(open(f"{UP}/{'practice_puzzles' if a.src == 'practice' else 'puzzles'}.csv")))
row = next(r for r in rows if r["id"] == a.pid)
seeds, targets, limit = json.loads(row["starting_values"]), json.loads(row["targets"]), int(row["value_limit"])
line = " ".join([a.pid, str(limit), str(len(seeds)), str(len(targets))] + [str(x) for x in seeds] + [str(x) for x in targets])
p = subprocess.run([BIN, "--motifs", MOTIFS, "--verbose"], input=line + "\n", capture_output=True, text=True)
res = json.loads(p.stdout)
print("seeds", seeds, "limit", limit, "targets", len(targets))
print("len", res["len"], "waves", res["waves"], "wires", res["wires"], "pruned", res["pruned"],
      "H", res["h"], "D", res["d"], "V", res["v"], "rail", res["rail"])
wires = WIRE.findall(p.stderr)
by, bywave = collections.Counter(), collections.Counter()
bank = 0
for w in wires:
    kind, wr, wc = w[1], int(w[7]), int(w[8])
    if wr == 0:
        role = "seed-line"
    elif wc == 0 and wr <= 2:
        role = "spine(row%d)" % wr
    elif wc == 1 and wr <= 2:
        role = "stride(row%d)" % wr
    elif wc == 2 and wr <= 2:
        role = "offset(row%d)" % wr
    elif wc <= 2:
        role = "scratch/temp/outer-rails"
    else:
        role = "harvest-op"
    by[(kind, role)] += 1
    bywave[int(w[0])] += 1
    if w[0] == "0":
        bank += 1
for k, v in sorted(by.items(), key=lambda kv: -kv[1]):
    print(f"  {k[0]:5s} -> {k[1]:11s} {v}")
print("wave sizes", [bywave[i] for i in range(0, res["waves"] + 1)], "bank(wave0) wires", bank)
if a.raw:
    i = p.stderr.find("w0 ")
    print(p.stderr[i:][:6000])
