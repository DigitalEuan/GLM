# Santa 2026 Elf Calculator — project closeout

## Final canonical state

The repository’s canonical `submission.csv` contains **180,961 instructions** across 1,000 puzzles. The exact local validator accepts all 1,000 programs.

| Measure | Final value |
|---|---:|
| Valid programs | 1,000 / 1,000 |
| Total instructions | 180,961 |
| Historical verified baseline | 181,379 |
| Net reduction | 418 |
| Minimum row length | 2 |
| Maximum row length | 448 |
| Average row length | 180.961 |

The canonical report is generated from `puzzles.csv` and `submission.csv`. Its submission SHA256 is recorded in `validation_report.txt`. The repository branch used for this work is `manus/elf-hygiene-phase4`.

## What the system does

Each puzzle supplies positive integer seeds, target values, a value limit, and 48 physical registers. A program is a sequence of four-element instructions:

```text
[operation, source_register_a, source_register_b, destination_register]
```

The operations are exact `+`, `-`, `*`, and `/`. Subtraction must remain positive. Division must be exact. Every computed value must remain within the puzzle’s limit. Programs must initialize every read register and produce every target value.

`elf_validation.py` is the authoritative local implementation of these rules. It also checks register bounds, instruction shape, target coverage, and complete program validity. Any optimizer or pilot is secondary to this validator.

## Main optimization result

The safe optimization path started from the verified 181,379-instruction submission and accepted only strict per-puzzle improvements that passed exact validation. The final 418-instruction reduction was assembled from local improvements while preserving all unchanged rows.

The most important safety rule is monotone per-puzzle promotion:

1. Start from the current canonical row for the same puzzle.
2. Keep a candidate only when it is strictly shorter.
3. Validate the candidate independently.
4. Leave all other rows unchanged.
5. Revalidate the merged 1,000-row corpus.

This rule prevents the failure seen in the earlier 185,191-instruction candidate, which contained local improvements but worsened hundreds of rows and regressed overall.

## Phase findings

### Phase 18: local producer-cone search

Bounded two-step producer-cone alternatives reduced the corpus from 180,965 to 180,962 instructions. The accepted changes affected only two rows. The saturated `scored_0780` row showed that enumerating more equivalent two-step routes was unlikely to solve the remaining wall.

### Phase 19: target-directed three-step search

Exact backward target derivation produced three-step routes from live register values. The pilot evaluated 1,200 routes. It found one strict improvement on `scored_0844`, reducing the corpus from 180,962 to 180,961 instructions. The existing pressure schedule remained the best schedule in every evaluated case.

### Phase 20: diversity-aware route families

The first Phase 20 runner grouped routes by operation signature, intermediate orientation, source-register pair, magnitude band, and reuse pattern. It also added structured scratch/lifetime certificates.

The first run was inconclusive because it used the Phase 19 three-step enumerator with the older Phase 11 two-operation mutation helper. The helper silently ignored the third route operation. Its 2,384 mutation-invalid results therefore measured a harness wiring defect rather than a route-construction wall.

The corrected design separates route enumeration, route arithmetic, physical materialization, exact validation, and scheduling. It requires strict route-length and insertion-length assertions. The six-root smoke test passed:

- six deterministic roots tested;
- every route contained three operations;
- every materialized block contained three instructions;
- every raw mutation had a net `+2` instruction delta before scheduling;
- the independent route oracle matched all intermediate and final values;
- all six mutated rows passed the exact validator;
- all 24 schedule records were valid;
- the merged raw smoke corpus passed at 1,000/1,000 valid programs.

The raw smoke corpus totalled 180,967 instructions and was not promoted. The full diversity pilot was not run after the corrected smoke test because the project was closed at this point.

## Corrected Phase 20 invariants

A three-operation route must satisfy:

```text
route_len == len(ops) == 3
len(intermediates) == route_len - 1
materialized_block_len == route_len
len(mutated) == len(original) + route_len - 1
```

The materializer must also preserve the original prefix and suffix, write intermediate values to a legal dead scratch register, and restore the original root destination on the final route operation.

A route reaches scheduling only after both checks agree:

1. an independent exact route oracle computes the declared intermediates and original root value;
2. `validate_program` accepts the complete materialized program.

Harness defects must be reported separately from candidate invalidity, no-legal-scratch outcomes, and schedule saturation.

## Reusable GLM workflow

For future optimization work on this system:

1. **Freeze the baseline.** Hash the canonical submission and record its full validation summary.
2. **Use isolated experiments.** Write scripts, logs, JSON results, and candidate CSVs outside the canonical repository tree.
3. **Make contracts explicit.** Record route length, inserted block length, net instruction delta, source and destination registers, and exact intermediate values.
4. **Test the harness first.** Run small deterministic smoke tests before increasing quotas or search caps.
5. **Use exact validation twice.** Validate local route arithmetic and then validate the full mutated program.
6. **Keep schedule results subordinate.** A schedule cannot rescue an invalid materialization.
7. **Promote monotonically.** Accept only strict per-puzzle reductions against the current canonical row.
8. **Revalidate the merged corpus.** Run the validator across all 1,000 puzzles after every candidate merge.
9. **Regenerate reports.** Never hand-edit validation totals or hashes.
10. **Record negative results.** A failed pilot is useful only when its failure certificate distinguishes a real search wall from a harness defect.

## Final validation commands

Run these commands from this directory before treating the canonical release as valid:

```bash
python3 -m unittest -v test_elf_validation.py
python3 validate_submission.py --submission submission.csv
python3 regenerate_validation_report.py
python3 -m compileall -q .
git diff --check
git status --short
```

The expected canonical total is 180,961 instructions. The repository-local README and `NEXT_PUSH_PLAN.md` provide the operational entry points. Detailed Phase 18–20 exploratory JSON, CSV, logs, findings, and corrected smoke-test artifacts remain outside the repository under `/home/ubuntu/elf-phase18-results/`, `/home/ubuntu/elf-phase19-results/`, and `/home/ubuntu/elf-phase20-results/` for reproducibility in the current Manus environment.
