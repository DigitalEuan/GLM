#!/usr/bin/env python3
"""Compare one or more elf submission CSVs against the local puzzle set."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from elf_validation import load_puzzles, load_submission, summarize, validate_submission

ROOT = Path(__file__).resolve().parent


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("submissions", nargs="+", type=Path)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "puzzles.csv")
    parser.add_argument("--json", type=Path)
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    report = {"puzzles_path": str(args.puzzles.resolve()), "submissions": {}}
    for path in args.submissions:
        programs = load_submission(path)
        summary = summarize(validate_submission(puzzles, programs))
        report["submissions"][str(path)] = summary
        print(f"{path}: {summary['valid']}/{summary['puzzles']} valid; "
              f"{summary['instruction_total']} instructions; {summary['invalid']} invalid")
    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if all(x["invalid"] == 0 for x in report["submissions"].values()) else 1


if __name__ == "__main__":
    raise SystemExit(main())
