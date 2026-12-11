#!/usr/bin/env python3
"""Validate an elf submission using repository-local puzzle data.

Examples:
  python3 validate_submission.py
  python3 validate_submission.py --submission 1_submission.csv --json report.json
  python3 validate_submission.py --puzzles puzzles.csv --submission submission.csv --csv report.csv
"""
from __future__ import annotations

import argparse
import csv
import json
from pathlib import Path

from elf_validation import load_puzzles, load_submission, summarize, validate_submission

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "puzzles.csv")
    parser.add_argument("--submission", type=Path, default=ROOT / "submission.csv")
    parser.add_argument("--json", type=Path, help="write a structured report")
    parser.add_argument("--csv", type=Path, help="write one validation row per puzzle")
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    programs = load_submission(args.submission)
    results = validate_submission(puzzles, programs)
    summary = summarize(results)
    print(json.dumps(summary, indent=2))

    if args.json:
        report = {
            "puzzles_path": str(args.puzzles.resolve()),
            "submission_path": str(args.submission.resolve()),
            "summary": summary,
            "results": [r.as_dict() for r in results],
        }
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    if args.csv:
        args.csv.parent.mkdir(parents=True, exist_ok=True)
        with args.csv.open("w", newline="", encoding="utf-8") as handle:
            writer = csv.DictWriter(handle, fieldnames=["id", "valid", "instructions", "error", "missing_targets"])
            writer.writeheader()
            for result in results:
                row = result.as_dict()
                row["missing_targets"] = json.dumps(row["missing_targets"], separators=(",", ":"))
                writer.writerow(row)

    return 0 if summary["invalid"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
