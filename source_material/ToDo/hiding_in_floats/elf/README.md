# Hiding in Floats — Elf Calculator

This directory contains the Santa 2026 Elf Calculator work: puzzle data, candidate submissions, exact integer validators, optimizer experiments, and the historical Study 1–4 research material.

## Canonical artifacts

- `puzzles.csv` is the canonical 1,000-puzzle input.
- `submission.csv` is the current canonical submission. It validates on all 1,000 puzzles and contains **180,961 instructions**.
- `validation_report.txt` is generated from `puzzles.csv` and `submission.csv`; do not edit its totals by hand.
- `per_puzzle.csv` records historical source comparisons and is retained as provenance, not as the canonical score source.

## Final study record

Read [PROJECT_CLOSEOUT.md](PROJECT_CLOSEOUT.md) for the final 180,961-instruction result, the phase-by-phase findings, the safe promotion rules, the corrected Phase 20 harness design, and the reusable workflow for future GLM optimization work. The active roadmap is [NEXT_PUSH_PLAN.md](NEXT_PUSH_PLAN.md). It records why the first Phase 20 run was inconclusive, how the three-step materialization defect was corrected, and why the six-root smoke gate passed before diversity quotas were restored.

The files `1_submission.csv` and `submission_ID_header.csv` are historical submission variants. They currently contain 196,967 instructions and should not be confused with `submission.csv`.

## Local validation and optimization

From this directory:

```bash
python3 -m unittest -v test_elf_validation.py
python3 validate_submission.py
python3 regenerate_validation_report.py
python3 benchmark_submissions.py submission.csv 1_submission.csv submission_ID_header.csv
python3 study4_elf_puzzles_opt.py --output /tmp/submission_optimized.csv
python3 validate_submission.py --submission /tmp/submission_optimized.csv
```

The validator is repository-local and exact: it checks operation shape, register bounds, initialized reads, subtraction positivity, exact division, value limits, and complete target coverage. The optimizer validates every generated program before exporting it.

For solver integration, `run_v10.py` and `check_public.py` accept configurable `--puzzles`, `--binary`, and `--motifs` paths. They do not depend on the historical workstation layout.

## Directory map

- Root CSVs and Python tools: canonical inputs, submissions, validators, reports, and optimizers.
- `Exact-Arithmetic Visibility Atlas (TCT)/`: exact-arithmetic visibility experiments.
- `Process-Based Geometric Arithmetic (Study 2)/`: Study 2 source artifacts and formalization drafts.
- `Study 3_ Process-Based Arithmetic on the Elf Puzzle Set/`: Study 3 experiments and historical submissions.
- `Study 4_ Discrete-Tick Reachability & The Computable Wall/`: Study 4 analysis, solver experiments, certificates, and historical candidate outputs.

Historical `.docx`, `.xlsx`, and earlier solver files are retained for provenance. New work should use the repository-local validator and should place temporary/generated outputs outside this directory unless they are deliberately promoted to a named canonical artifact.

## Current development status

The canonical `submission.csv` starts from the verified 181,379 historical artifact and applies only strictly shorter, exactly validated per-puzzle replacements. It validates exactly on all 1,000 puzzles and contains **180,961 instructions**, with no regression against the historical baseline. Phase 16, Phase 17, Phase 18, and Phase 19 producer-cone pilots produced the current safe improvements; the broader 185,191 Phase 13/14 candidate remains isolated because it regressed hundreds of rows.

The project is closed at this canonical release. Phase 20 remains a documented experimental harness study rather than a promoted score change. Its corrected six-root smoke test passed all route-length, insertion-length, arithmetic, and exact-validation gates, but its raw smoke corpus was 180,967 instructions and was not promoted.
