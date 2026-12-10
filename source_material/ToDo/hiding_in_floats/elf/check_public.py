"""check_public.py -- run the v10 engine (and, for reference, the v9 binary) on
the practice puzzles, validate every program with the independent rule checker
and report the per-puzzle comparison.  Prints only failures + a summary.

usage: python3 check_public.py [--limit N] [--all] [--skip-v9]
"""
import argparse
import csv
import json
import subprocess
import sys

sys.path.insert(0, "/home/z/my-project/scripts/arc")
from validate_submission import validate_program  # noqa: E402

BIN10 = "/home/z/my-project/scripts/arc/v10/ssc10"
BIN9 = "/home/z/my-project/scripts/arc/v9/orbit9"
MOTIFS = "/home/z/my-project/scripts/arc/v9/motifs.json"
PUZ = "/home/z/my-project/upload/practice_puzzles.csv"


def run(binary, lines, extra):
    out = subprocess.run([binary] + extra, input="\n".join(lines) + "\n", capture_output=True, text=True)
    return [json.loads(x) for x in out.stdout.strip().split("\n")]


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--all", action="store_true")
    ap.add_argument("--skip-v9", action="store_true")
    a = ap.parse_args()
    rows = list(csv.DictReader(open(PUZ)))
    if a.limit:
        rows = rows[: a.limit]
    lines, meta = [], []
    for r in rows:
        seeds, targets, limit = json.loads(r["starting_values"]), json.loads(r["targets"]), int(r["value_limit"])
        lines.append(" ".join([r["id"], str(limit), str(len(seeds)), str(len(targets))]
                              + [str(x) for x in seeds] + [str(x) for x in targets]))
        meta.append((r["id"], seeds, targets, limit))
    r10 = run(BIN10, lines, ["--motifs", MOTIFS])
    r9 = [None] * len(lines) if a.skip_v9 else run(BIN9, lines, ["--motifs", MOTIFS])
    t10 = t9 = wins = ties = worse = 0
    bad = 0
    kinds = {"h": 0, "d": 0, "v": 0, "rail": 0, "two": 0}
    waves = pruned = 0
    for (pid, seeds, targets, limit), x10, x9 in zip(meta, r10, r9):
        n, err = validate_program(seeds, x10.get("program") or [], limit, targets, 48)
        if err is not None or n is None:
            bad += 1
            print(f"{pid}: v10 INVALID {err} engine_error={x10.get('error')}")
            continue
        n9, err9 = (validate_program(seeds, x9.get("program") or [], limit, targets, 48) if x9 else (0, None))
        if err9 is not None:
            n9 = None
        t10 += n
        if n9:
            t9 += n9
            wins += n < n9
            ties += n == n9
            worse += n > n9
        waves += x10.get("waves", 0)
        pruned += x10.get("pruned", 0)
        for k in kinds:
            kinds[k] += x10.get(k, 0)
        if a.all:
            print(f"{pid:15s} v10 {n:4d}  v9 {n9}  waves {x10.get('waves')}  pruned {x10.get('pruned')}")
    k = len(meta)
    print(f"practice set: {k} puzzles, v10 invalid {bad}; v10 total {t10}, v9 total {t9}; "
          f"v10 better on {wins}, equal on {ties}, worse on {worse}")
    print(f"v10 waves {waves}, live wires H {kinds['h']} D {kinds['d']} V {kinds['v']} rail {kinds['rail']}, "
          f"pruned {pruned}")


if __name__ == "__main__":
    main()
