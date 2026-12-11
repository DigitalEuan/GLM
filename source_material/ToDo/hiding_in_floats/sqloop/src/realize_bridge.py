#!/usr/bin/env python3
"""Run a real geometry realization pilot for the (11,19,+7)/(9,18,+6) bridge.

The script delegates geometry to the existing ``evolve.py`` implementation,
then applies the threshold-first alternative objective. It does not perform
donor enumeration, replay, promotion, or certificate export.
"""
import argparse
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--base", required=True, help="P7-augmented candidate-check directory")
    ap.add_argument("--out", required=True, help="bridge run directory")
    ap.add_argument("--seconds", type=float, default=30)
    ap.add_argument("--seed", type=int, default=20261211)
    a = ap.parse_args()
    out = Path(a.out).resolve()
    raw = out / "raw"
    raw.mkdir(parents=True, exist_ok=True)
    evolved = raw / "evolved.jsonl"
    log = raw / "evolve.log"
    families = "11,19,7;9,18,6"
    cmd = [sys.executable, "-I", str(HERE / "evolve.py"), str(Path(a.base).resolve()),
           "--only", families, "--seconds", str(a.seconds), "--max-area", "260",
           "--out", str(evolved), "--seed", str(a.seed)]
    with open(log, "w") as fh:
        subprocess.run(cmd, cwd=str(ROOT), stdout=fh, stderr=subprocess.STDOUT, check=True)
    objective = out / "alternative_objective.json"
    objective_cmd = [sys.executable, "-I", str(HERE / "alternative_topology_objective.py"),
                     str(evolved), "--need", str(Path(a.base).resolve() / "need.txt"),
                     "--out", str(objective)]
    with open(out / "objective.log", "w") as fh:
        subprocess.run(objective_cmd, cwd=str(ROOT), stdout=fh, stderr=subprocess.STDOUT, check=True)
    summary = json.load(open(objective))
    result = {"families": [[11, 19, 7], [9, 18, 6]], "seconds": a.seconds,
              "seed": a.seed, "records": summary["records"],
              "any_threshold_crossing": any(x["crosses_threshold"] for x in summary["records"])}
    json.dump(result, open(out / "bridge_summary.json", "w"), indent=2)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
