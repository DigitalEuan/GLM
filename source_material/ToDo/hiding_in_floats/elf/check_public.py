"""Check elf programs locally.

By default this validates the checked-in submission against local puzzles.csv.
Use --binary to additionally run a configured solver on the same puzzles and
compare instruction totals. No external workstation paths are required.
"""
from __future__ import annotations

import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))
from elf_validation import load_puzzles, load_submission, summarize, validate_program  # noqa: E402


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--puzzles", type=Path, default=ROOT / "puzzles.csv")
    parser.add_argument("--submission", type=Path, default=ROOT / "submission.csv")
    parser.add_argument("--binary", type=Path, help="optional solver executable")
    parser.add_argument("--motifs", type=Path, help="optional motifs file passed to solver")
    parser.add_argument("--json", type=Path, help="write a structured report")
    args = parser.parse_args()

    puzzles = load_puzzles(args.puzzles)
    programs = load_submission(args.submission)
    baseline_results = [validate_program(puzzles[pid], programs[pid]) for pid in sorted(puzzles) if pid in programs]
    baseline = summarize(baseline_results)
    missing = sorted(set(puzzles) - set(programs))
    unknown = sorted(set(programs) - set(puzzles))
    report = {"puzzles": str(args.puzzles.resolve()), "submission": str(args.submission.resolve()),
              "submission_summary": baseline, "missing_ids": missing, "unknown_ids": unknown}
    print(f"submission: {baseline['valid']}/{len(puzzles)} valid; {baseline['instruction_total']} instructions")
    if missing or unknown:
        print(f"row mismatch: missing={len(missing)} unknown={len(unknown)}")

    if args.binary:
        lines = []
        for puzzle in puzzles.values():
            lines.append(" ".join([puzzle.id, str(puzzle.value_limit), str(len(puzzle.seeds)),
                                    str(len(puzzle.targets))] + [str(x) for x in puzzle.seeds]
                                   + [str(x) for x in puzzle.targets]))
        command = [str(args.binary)]
        if args.motifs:
            command += ["--motifs", str(args.motifs)]
        process = subprocess.run(command, input="\n".join(lines) + "\n", text=True,
                                 capture_output=True, check=False)
        if process.returncode:
            print(process.stderr, file=sys.stderr)
            return process.returncode
        solver_results = [json.loads(line) for line in process.stdout.splitlines() if line.strip()]
        generated = {pid: result.get("program") or [] for pid, result in zip(sorted(puzzles), solver_results)}
        generated_summary = summarize(validate_program(puzzles[pid], generated[pid]) for pid in sorted(generated))
        report["solver_summary"] = generated_summary
        print(f"solver: {generated_summary['valid']}/{len(generated)} valid; "
              f"{generated_summary['instruction_total']} instructions")

    if args.json:
        args.json.parent.mkdir(parents=True, exist_ok=True)
        args.json.write_text(json.dumps(report, indent=2) + "\n", encoding="utf-8")
    return 0 if baseline["invalid"] == 0 and not missing and not unknown else 1


if __name__ == "__main__":
    raise SystemExit(main())
