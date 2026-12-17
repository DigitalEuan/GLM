# Repository-local validation workflow

All validation commands in this directory use paths relative to the script location by default. They do not require the historical external checkout.

## Validate the checked-in submission

```bash
python3 validate_submission.py \
  --json ../validation-results/submission_validation.json \
  --csv ../validation-results/submission_validation.csv
```

The default inputs are `puzzles.csv` and `submission.csv`. Override them with `--puzzles` and `--submission`. The command exits zero only when every puzzle row has a valid submission program.

## Compare submission artifacts

```bash
python3 benchmark_submissions.py \
  --json ../validation-results/submission_comparison.json \
  submission.csv 1_submission.csv submission_ID_header.csv
```

This computes each total from its actual program JSON rather than trusting a hand-edited report.

## Check an existing submission or a solver

```bash
python3 check_public.py
python3 check_public.py --submission candidate.csv
python3 check_public.py --binary ./bin/ssc10 --motifs ./motifs.json
```

Without `--binary`, `check_public.py` validates an existing CSV only. With `--binary`, it sends the local `puzzles.csv` rows to the configured solver and independently validates the returned programs.

## Run the v10 driver

```bash
python3 run_v10.py --out ../validation-results/v10.jsonl
python3 run_v10.py --binary /path/to/ssc10 --motifs /path/to/motifs.json \
  --puzzles puzzles.csv --out ../validation-results/v10.jsonl
```

The solver defaults to `./bin/ssc10`; the motifs file defaults to `./motifs.json`. These can also be set with `ELF_SOLVER` and `ELF_MOTIFS`. The runner remains compatible with the solver's line-oriented JSON protocol, but validation is performed by `elf_validation.py`.

## Tests

```bash
python3 -m unittest -v test_elf_validation.py
python3 -m compileall -q .
```
