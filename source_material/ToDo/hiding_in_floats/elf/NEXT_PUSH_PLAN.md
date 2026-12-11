# Next push plan

## Proposed branch

`manus/elf-hygiene-phase4`, based on `main` at commit `e93976c` (`hiding in floats add`). All intended changes are confined to this directory:

`source_material/ToDo/hiding_in_floats/elf/`

No parent-level project files, Lean files, or unrelated studies should be included in the push.

## Proposed commit boundary

Create one reviewable commit containing:

1. Repository-local exact validation tooling:
   - `elf_validation.py`
   - `validate_submission.py`
   - `benchmark_submissions.py`
   - `check_public.py`
   - `run_v10.py`
2. Integrated optimizer:
   - `study4_elf_puzzles_opt.py`
3. Reproducibility and regression coverage:
   - `test_elf_validation.py`
   - `regenerate_validation_report.py`
   - `VALIDATION_WORKFLOW.md`
4. Folder documentation:
   - `README.md`
   - this plan
5. Corrected generated metadata:
   - `validation_report.txt`

## Deliberately not included yet

`submission_optimized.csv` is not being added or promoted in this hygiene push. It is a generated 185,780-instruction candidate, while `submission.csv` remains the current canonical submission at 185,797 instructions. Promote it in a separate decision after reviewing the 15 changed puzzles and confirming the target platform’s expected submission filename/header.

The historical `1_submission.csv`, `submission_ID_header.csv`, Study 3 submissions, and Study 4 spreadsheets remain untouched. They are provenance artifacts, not part of the canonical validation workflow.

## Pre-push gates

From the elf directory:

```bash
python3 -m unittest -v test_elf_validation.py
python3 -m compileall -q .
python3 validate_submission.py
python3 regenerate_validation_report.py
python3 benchmark_submissions.py submission.csv 1_submission.csv submission_ID_header.csv
python3 study4_elf_puzzles_opt.py --output /tmp/submission_optimized.csv
python3 validate_submission.py --submission /tmp/submission_optimized.csv
```

Then verify:

```bash
git diff --check
git status --short
 git diff --name-only main...HEAD
```

The final path check must show only files below `source_material/ToDo/hiding_in_floats/elf/`. Do not push until the generated report, score choice, and candidate promotion decision are explicitly reviewed.
