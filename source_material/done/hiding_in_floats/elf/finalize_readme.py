"""finalize_readme.py -- refresh the v10 numbers in the package README line by line
(score rows, engine mix, Result paragraph, reproduce estimate) from
validation_report.txt, per_puzzle.csv and out_v10.jsonl.  Re-runnable.
"""
import collections
import csv
import json
import re

PKG = "/home/z/my-project/download/santa2026_resonant"
OUT = "/home/z/my-project/scripts/arc/v10/out_v10.jsonl"

rep = open(f"{PKG}/validation_report.txt").read()
mt = re.search(r"^total instructions: (\d+) \(checkpoint before v10 merge: (\d+)\)", rep, re.M)
total, prev = int(mt.group(1)), int(mt.group(2))
m = re.search(r"^v10 alone: (\d+)/(\d+) puzzles valid, (\d+) instructions; better than checkpoint on (\d+), "
              r"equal on (\d+), worse on (\d+)", rep, re.M)
cov, npz, v10tot, wins, ties, worse = map(int, m.groups())
recs = [json.loads(x) for x in open(OUT)]
secs = sum(r.get("seconds", 0) for r in recs)
kinds = {k: sum(r.get(k, 0) for r in recs) for k in ("h", "d", "v", "rail", "pruned", "multi", "wires")}
waves = sum(r.get("waves", 0) for r in recs)
mix = collections.Counter(r["engine"] for r in csv.DictReader(open(f"{PKG}/per_puzzle.csv")))
mixstr = ", ".join(f"{e} {n}" for e, n in mix.most_common())

lines = open(f"{PKG}/README.md").read().split("\n")
out, i, done = [], 0, set()
while i < len(lines):
    ln = lines[i]
    if ln.startswith("| v10 Spatial-Substrate Computer alone |"):
        out.append(f"| v10 Spatial-Substrate Computer alone | {v10tot:,} on the {cov} scored puzzles it solved "
                   f"(better than the 254,461 checkpoint on {wins}, equal on {ties}, worse on {worse}) |")
        out.append(f"| **This package (best per puzzle, v10 merged)** | **{total:,}** — 331,488 → {total:,} is "
                   f"**{100 * (total - 331488) / 331488:.1f}%**; the v10 merge moved it by {total - prev:+,} |")
        i += 2
        done.add("score")
        continue
    if ln.startswith("Merged engine mix"):
        out.append(f"Merged engine mix (best per puzzle): {mixstr}. 1000/1000 re-validated.")
        i += 1
        done.add("mix")
        continue
    if ln.startswith("**Result.**"):
        while i < len(lines) and lines[i].strip():
            i += 1
        out += [
            "**Result.** The benchmark run covered " + f"{cov} of {npz} scored puzzles (all {cov} valid) and used",
            f"{v10tot:,} instructions ({secs:,.0f} s of solver time, {waves:,} waves,",
            f"{kinds['multi']:,} multi-layer targets; {kinds['pruned']:,} wires pruned of {kinds['wires']:,} fired).",
            f"It beats the 254,461 checkpoint on {wins} puzzles, ties {ties} and is longer on {worse}: v9 shares",
            "atoms across 44 registers, whereas the substrate reserves columns 3–5 for harvest cells, leaving",
            "about eleven free rail cells, so most layers pay one extra rail wire per value loaded. v10 is",
            f"therefore merged only where it is shorter; the merged package is {total:,} (was {prev:,}).",
        ]
        done.add("result")
        continue
    if "# v10 Spatial-Substrate Computer (~" in ln:
        out.append(f"    # v10 Spatial-Substrate Computer (~{secs * npz / max(cov, 1) / 2:,.0f} s on 2 workers for "
                   "1000 puzzles; add --skip-done to resume):")
        i += 1
        done.add("repro")
        continue
    out.append(ln)
    i += 1
assert done == {"score", "mix", "result", "repro"}, done
open(f"{PKG}/README.md", "w").write("\n".join(out))
print(f"README refreshed: total {total} (was {prev}), v10 {v10tot} on {cov}/{npz}, wins {wins} ties {ties} worse {worse}")
