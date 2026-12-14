#!/usr/bin/env python3
"""Regenerate the canonical validation report from local CSV artifacts."""
from __future__ import annotations

import argparse
import hashlib
import json
from pathlib import Path

from elf_validation import load_puzzles, load_submission, summarize, validate_submission

ROOT = Path(__file__).resolve().parent


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "puzzles.csv")
    parser.add_argument("--submission", type=Path, default=ROOT / "submission.csv")
    parser.add_argument("--output", type=Path, default=ROOT / "validation_report.txt")
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    programs = load_submission(args.submission)
    results = validate_submission(puzzles, programs)
    summary = summarize(results)
    lower_bound = sum(len(set(p.targets) - set(p.seeds)) for p in puzzles.values())
    lines = [
        "Santa 2026 Elf Calculator -- canonical local validation report",
        "",
        f"puzzles: {summary['puzzles']}",
        f"valid programs: {summary['valid']} of {summary['puzzles']}",
        f"invalid programs: {summary['invalid']}",
        f"total instructions: {summary['instruction_total']}",
        f"minimum instructions: {summary['instruction_min']}",
        f"maximum instructions: {summary['instruction_max']}",
        f"average instructions: {summary['instruction_avg']:.3f}",
        f"sum of lower bounds (distinct targets not in seeds): {lower_bound}",
        f"puzzles sha256: {sha256(args.puzzles)}",
        f"submission sha256: {sha256(args.submission)}",
    ]
    if summary["invalid"]:
        lines += ["", "invalid rows:", *[f"  {r['id']}: {r['error']}" for r in summary["invalid_rows"]]]
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    return 0 if summary["invalid"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
