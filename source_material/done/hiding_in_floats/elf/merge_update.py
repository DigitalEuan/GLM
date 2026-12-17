"""merge_update.py -- fold the v10 Spatial-Substrate Computer programs into the
submission package: best program per puzzle over the 254,461 checkpoint and
the v10 benchmark (out_v10.jsonl).  Writes submission.csv,
submission_ID_header.csv, engine_checkpoint.jsonl, per_puzzle.csv and
validation_report.txt; every merged program is re-validated against the rules.
"""
import collections
import csv
import json
import os
import sys

sys.path.insert(0, "/home/z/my-project/scripts/arc")
from validate_submission import validate_program  # noqa: E402

PKG = "/home/z/my-project/download/santa2026_resonant"
PUZ = "/home/z/my-project/upload/puzzles.csv"
PRE_V10_TOTAL = 254461   # package total before any v10 program was merged (v9 checkpoint)

SOURCES = [
    "/home/z/my-project/download/santa2026_resonant/engine_checkpoint.jsonl",
    "/home/z/my-project/scripts/arc/v10/out_v10.jsonl",
]


def load_best():
    best = {}   # id -> dict(len, program, engine, stats)
    for path in SOURCES:
        for line in open(path):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if not r.get("valid") or not r.get("_program"):
                continue
            pid = r["id"]
            n = r["instructions"]
            if pid not in best or n < best[pid]["n"]:
                best[pid] = {"n": n, "prog": r["_program"], "engine": r.get("engine", "unknown"),
                             "waves": r.get("waves"), "wires": r.get("wires"),
                             "pruned": r.get("pruned"), "multi": r.get("multi")}
    return best


def main():
    puzzles = {}
    for row in csv.DictReader(open(PUZ)):
        puzzles[row["id"]] = (json.loads(row["starting_values"]),
                              json.loads(row["targets"]),
                              int(row["value_limit"]),
                              int(row.get("registers", 48)))
    # baseline = the records of every earlier engine; a spatial-v10 record is never
    # its own baseline (the package checkpoint already contains merged v10 wins)
    prev = {}
    for line in open(SOURCES[0]):
        r = json.loads(line)
        if r.get("valid") and r.get("engine") != "spatial-v10":
            prev[r["id"]] = r["instructions"]
    prev_total = PRE_V10_TOTAL

    v10 = {}
    if os.path.exists(SOURCES[1]):
        for line in open(SOURCES[1]):
            try:
                r = json.loads(line)
            except json.JSONDecodeError:
                continue
            if r.get("valid") and r.get("_program"):
                v10[r["id"]] = r
    v10_total = sum(r["instructions"] for r in v10.values())
    wins = sum(1 for pid, r in v10.items() if r["instructions"] < prev.get(pid, 10 ** 9))
    ties = sum(1 for pid, r in v10.items() if r["instructions"] == prev.get(pid))

    best = load_best()
    total = 0
    valid_n = 0
    engines = collections.Counter()
    rows, recs = [], []
    for pid in sorted(puzzles):
        seeds, targets, limit, regs = puzzles[pid]
        if pid not in best:
            print(f"MISSING {pid}", file=sys.stderr)
            continue
        b = best[pid]
        vn, err = validate_program(seeds, b["prog"], limit, targets, regs)
        if err is not None:
            print(f"INVALID {pid}: {err}", file=sys.stderr)
            continue
        total += vn
        valid_n += 1
        engines[b["engine"]] += 1
        rec = {"id": pid, "n_targets": len(targets), "instructions": vn, "valid": True,
               "engine": b["engine"]}
        if b["engine"] == "spatial-v10":
            rec.update({"waves": b["waves"], "wires": b["wires"], "pruned": b["pruned"],
                        "multi": b["multi"]})
        rec["_program"] = b["prog"]
        recs.append(rec)
        rows.append((pid, vn, b["engine"], json.dumps(b["prog"], separators=(",", ":"))))
    with open(f"{PKG}/engine_checkpoint.jsonl", "w") as ckpt:
        for rec in recs:
            ckpt.write(json.dumps(rec) + "\n")

    # submission.csv (compact JSON, CRLF, quoted) and the ID-header variant
    with open(f"{PKG}/submission.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n", quoting=csv.QUOTE_ALL)
        w.writerow(["id", "program"])
        for pid, vn, engine, pj in rows:
            w.writerow([pid, pj])
    with open(f"{PKG}/submission_ID_header.csv", "w", newline="") as f:
        w = csv.writer(f, lineterminator="\r\n", quoting=csv.QUOTE_ALL)
        w.writerow(["ID", "program"])
        for pid, vn, engine, pj in rows:
            w.writerow([pid, pj])

    with open(f"{PKG}/per_puzzle.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["id", "instructions", "engine"])
        for pid, vn, engine, pj in rows:
            w.writerow([pid, vn, engine])

    with open(f"{PKG}/validation_report.txt", "w") as f:
        f.write(f"merged submission validation: {valid_n}/{len(puzzles)} valid\n")
        f.write(f"total instructions: {total} (checkpoint before v10 merge: {prev_total})\n")
        f.write(f"v10 alone: {len(v10)}/{len(puzzles)} puzzles valid, {v10_total} instructions; "
                f"better than checkpoint on {wins}, equal on {ties}, "
                f"worse on {len(v10) - wins - ties}\n")
        f.write("merged engine mix: " + ", ".join(f"{e} {n}" for e, n in engines.most_common()) + "\n")
        f.write(f"sources: {', '.join(SOURCES)}\n")

    print(f"valid {valid_n}/{len(puzzles)}  total {total} (was {prev_total})")
    print(f"v10 alone: {len(v10)} valid, {v10_total}; wins {wins}, ties {ties}")
    print("engine mix:", dict(engines.most_common()))


if __name__ == "__main__":
    main()
