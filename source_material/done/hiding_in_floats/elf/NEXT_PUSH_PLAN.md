# Next push plan — post-180,961 roadmap

_Last updated: 2026-12-11_

## Current release state

The repository now contains the verified canonical Santa 2026 Elf Calculator submission:

- `submission.csv`: **180,961 instructions**
- 1,000/1,000 programs valid under the exact local validator
- Minimum row length: 2
- Maximum row length: 448
- Average row length: 180.961
- Improvement from the verified historical 181,379 baseline: **418 instructions**
- Current pushed branch: `manus/elf-hygiene-phase4`
- Current release: Phase 19 promotion on `manus/elf-hygiene-phase4`

The branch contains the repository-local validator, tests, optimizer integrations, documentation, canonical submission, and generated validation report. Phase 19 is now promoted: its bounded target-directed three-step pilot improved `scored_0844` by 1 additional instruction without changing any other row. The working tree should remain clean after each release push.

This optimization study is now closed at the verified 180,961-instruction release. The remaining Phase 20 quota restoration is preserved as a reproducible future experiment, not as an unfinished canonical change. The durable findings and operating rules are summarized in `PROJECT_CLOSEOUT.md`.

## Non-negotiable optimization rule

Every future experiment must start from the current canonical corpus, not from an attractive but weaker experimental submission. Candidate rows may be promoted only when all of the following hold:

1. The candidate is generated from the current canonical row for that same puzzle.
2. The candidate is strictly shorter than the current canonical row.
3. The candidate passes exact validation independently.
4. All non-improved rows remain byte-for-byte or semantically unchanged from the canonical corpus.
5. The merged corpus is revalidated across all 1,000 puzzles before any promotion.

This monotone per-puzzle acceptance rule is mandatory because the earlier 185,191 branch worsened 694 rows and produced a net regression despite containing several local improvements.

## Completed Phase 18: targeted top-three producer-cone search

The first post-180,965 pilot tested 12 high-yield target-producing roots across `scored_0780`, `scored_0844`, and `scored_0312`, covering 227 exact two-step alternatives. It improved `scored_0844` from 436 to 435 and `scored_0312` from 425 to 423. `scored_0780` remained at 448 after 84 alternatives. The merged result changed only two rows, introduced no regressions, and reduced the corpus from 180,965 to **180,962**.

The complete diagnostic artifacts remain outside the repository under `/home/ubuntu/elf-phase18-results/`, including the runnable script, full JSON trace, candidate CSV, execution log, and findings report. The repository candidate and report were regenerated from the promoted CSV, and the unit-test expected total was updated to 180,962.

The Phase 18 result changes the next search priority: `scored_0780` is now a confirmed two-step saturation case, so further work there should alter the mutation vocabulary or physical lifetime/schedule conditions rather than simply enumerate more equivalent two-step routes.

## Completed Phase 19: bounded target-directed three-step search

The Phase 19 pilot used exact backward target derivation to construct three-step producer-cone routes from real live register values. It evaluated 1,200 deterministic routes: 800 across four roots in `scored_0780`, 200 at `scored_0844` root 27, and 200 at `scored_0312` root 385. All six root enumerations were truncated at 200 routes, so this is a productivity result rather than an exhaustive saturation proof.

`scored_0780` remained at 448 after 800 evaluated routes. `scored_0312` remained at 423 after 200 routes. `scored_0844` improved from 435 to 434 through one accepted three-step route. The merged corpus changed only one row, introduced no regressions, and improved from 180,962 to **180,961**. All evaluated candidates selected the existing `pressure` schedule; no new schedule/recolouring mechanism was exposed.

The full Phase 19 script, JSON trace, candidate CSV, execution log, and findings report remain outside the repository under `/home/ubuntu/elf-phase19-results/`. The canonical report and unit-test assertion were regenerated for 180,961.

## Next research phase: diversity-aware route families and lifetime search

Broad cap-32 spill harvesting is now nearly exhausted. The fresh 180,965 profile, followed by Phase 18 and Phase 19 results, identifies the following priority rows:

1. `scored_0780` — 448 instructions, gap 140
2. `scored_0844` — 434 instructions, gap 131
3. `scored_0312` — 423 instructions, gap 124
4. `scored_0974` — 388 instructions, gap 105
5. `scored_0610` — 391 instructions, gap 67
6. `scored_0258` — 390 instructions, gap 66
7. `scored_0762` — 389 instructions, gap 63
8. `scored_0774` — 390 instructions, gap 63
9. `scored_0729` — 389 instructions, gap 54

The next pilot should be small and diagnostic rather than a full-corpus rewrite:

- inspect target cones and live-out obligations for the top three rows;
- continue the three-step search using the explicit route-family partition below rather than only the first deterministic routes;
- test bounded one-, two-, and three-hop alternatives using only available values and legal scratch registers;
- evaluate every mutation through all supported schedules, recolouring, spill lookahead, cone cleanup, and exact validation;
- measure scratch/lifetime blockers for the saturated `scored_0780` roots and keep separate counts for candidate scarcity, physical-register blocking, and schedule saturation;

The purpose is to determine whether the remaining wall is caused primarily by producer-cone shape, physical-register lifetime pressure, target ordering, or an insufficient mutation vocabulary. Do not promote a pilot merely because it improves an isolated row; merge only strict per-row wins against the current `submission.csv` at 180,961.

### Phase 20 route-family definition and sampling contract

Every generated route must be assigned a deterministic family key with these dimensions:

1. `operation_signature`: ordered operations, for example `"*->*->*"`, `"+->-->/"`, or `"/->+->*"`.
2. `orientation_signature`: `"N"` for the first producer, then `"L"` or `"R"` for each later operation according to whether the synthesized intermediate is the left or right operand, for example `"NLR"`.
3. `source_register_pair`: the ordered pair of source registers used by the first one-step producer; use the sorted pair only as an additional canonical grouping field, not as a replacement for the ordered pair.
4. `intermediate_magnitude_band`: `"small"` for values up to 1,000, `"medium"` for 1,001 through 10^9, and `"large"` above 10^9, always using absolute exact integer values.
5. `intermediate_reuse_pattern`: `"fresh-fresh"`, `"fresh-existing"`, or `"existing-existing"`, describing whether each later operation consumes a newly synthesized intermediate or a value already live at the root.

The pilot must enumerate all available route families before evaluation, then select a deterministic quota per family (default: at most 8 candidates per family per root, with a global cap of 400 evaluated candidates per root). Selection is by canonical route key, not discovery order. The JSON must record total family counts, evaluated family counts, quota, global cap, and whether any family was truncated.

### Phase 20 scratch/lifetime failure certificate

Every evaluated candidate must include the following structured fields in the Phase 20 JSON result, validated by `/home/ubuntu/elf-phase20-results/validate_phase20_schema.py` against `/home/ubuntu/elf-phase20-results/phase20_pilot_schema.json`:

- `route_family`: all five family dimensions above plus a canonical `key`;
- `scratch_analysis`: `available_dead_scratch_count`, `dead_scratch_registers`, `chosen_scratch_register`, `operand_conflict_registers`, `live_out_conflict_registers`, `live_interval_overlap_count`, `live_interval_overlap_span`, and `blocking_registers`;
- `raw_status`: `accepted_raw`, `no_legal_scratch`, `mutation_invalid`, or `candidate_scarcity`;
- `pipeline`: one record for each tested schedule mode with recolouring status, recoloured length, lookahead events, final length, and validity;
- `failure_classification`: exactly one of `productive`, `candidate_scarcity`, `scratch_lifetime_blocked`, `schedule_saturated`, or `mutation_invalid`;
- `failure_evidence`: a short machine-readable reason code and explanatory text;
- `accepted_global`: whether the candidate strictly shortened the current canonical row.

The schema validator must run before interpreting results:

```bash
python3 /home/ubuntu/elf-phase20-results/validate_phase20_schema.py \
  --schema /home/ubuntu/elf-phase20-results/phase20_pilot_schema.json \
  --result /home/ubuntu/elf-phase20-results/phase20_result.json
```

The failure certificate is incomplete if it reports only a final instruction length. It must preserve enough evidence to distinguish no generated route, no legal scratch, liveness/physical-register blocking, and a valid route that every schedule returns to the same length.

### Phase 20 execution certificate — no promotion

The first schema-driven Phase 20 pilot completed against the 180,961 canonical submission. It evaluated 2,400 candidates: 1,600 across four roots of `scored_0780`, 400 at `scored_0844` root 27, and 400 at `scored_0312` root 385. The generated candidate CSV remained exact-valid on 1,000/1,000 puzzles and retained the total at 180,961, so the canonical `submission.csv`, validation report, and unit-test expectation were not changed.

The result JSON passed the Phase 20 schema and failure-certificate validator after correcting the validator to allow repeated source operands in a two-register source pair. The initial aggregate classifications were 2,384 `mutation_invalid`, 16 `schedule_saturated`, and 0 `productive`. A subsequent helper audit found that the runner imported the three-step enumerator but called the older Phase 11 `apply_candidate` implementation. That helper inserts only the first two route operations and ignores the third operation. The dominant `mutation_invalid` count therefore measures a runner wiring defect, not a construction wall in the route families.

Phase 20 is consequently **inconclusive and not a saturation result**. Its candidate CSV remains exact-valid at 1,000/1,000 and 180,961 instructions, but its route-level failure classifications must not guide search priorities until the mutation path is corrected. The external artifacts remain useful as a reproducibility record of the defective run. The next pilot must use an explicit three-step mutation helper, assert that the number of inserted operations equals the route length, independently simulate the route’s intermediate values, and run a one-candidate-per-root smoke test before restoring the 8-per-family and 400-per-root quotas.

The scratch certificate also needs refinement. The current `operand_conflict_registers` and `live_out_conflict_registers` fields record broad register sets, so their non-empty counts are observations of the current instrumentation rather than proof of causal blocking. The corrected pilot must distinguish the selected scratch register’s actual operand collision, live-out collision, and interval overlap from registers that are merely live elsewhere. Full reproducible artifacts remain outside the repository under `/home/ubuntu/elf-phase20-results/`.

### Fresh standing after the Phase 20 audit

The canonical release remains 180,961 instructions, with 1,000/1,000 exact-valid programs and no repository submission change. Phase 18 and Phase 19 remain the only promoted optimization evidence. Phase 20 demonstrated that the schema, family partition, quota mechanism, and artifact workflow can run, but it did not yet test the intended three-step mutation semantics.

The immediate priority for any future continuation would be correctness of the experimental harness. Do not expand the route vocabulary, increase enumeration caps, or infer saturation until the corrected three-step path produces independently traceable valid mutations. The six-root smoke test passed that gate. The bounded diversity pilot was therefore authorized to restore its 8-per-family and 400-per-root quotas, but the full quota run was not started before project closeout.

The detailed corrected design is recorded outside the repository at `/home/ubuntu/elf-phase20-results/PHASE20_CORRECTED_HARNESS_DESIGN.md`. Its hard invariants are: `route_len == len(ops)`, `len(intermediates) == route_len - 1`, `materialized_block_len == route_len`, `len(mutated) == len(original) + route_len - 1`, exact prefix/suffix preservation, final destination preservation, and agreement between an independent route-value oracle and the full exact validator. Harness defects must be classified separately from candidate invalidity and schedule saturation.

### Six-root corrected smoke test — gate passed

The isolated smoke runner tested one deterministic route at each of the six required roots. All routes had `route_len = 3`, all materialized blocks had length 3, and every raw row had the expected `+2` instruction delta before scheduling. The independent route oracle matched the declared intermediate and target values at every root. The full exact validator accepted all six mutated rows, and all 24 schedule records were valid with the required fields. The merged raw smoke CSV remained valid on 1,000/1,000 puzzles and totalled 180,967 instructions, so it was not promoted.

The quota restoration sequence is now explicit: first complete the passed six-root smoke gate; next run the corrected diversity selection at no more than 8 candidates per route family and 400 candidates per root; then validate the structured result and candidate CSV independently; finally review strict per-row gains before any canonical promotion. The smoke artifacts are `/home/ubuntu/elf-phase20-results/phase20_smoke_test.py`, `phase20_smoke_result.json`, `submission_phase20_smoke_raw.csv`, and `phase20_smoke_test.log`.

## Research priorities after the first pilot

Use the pilot results to select one of these bounded follow-ups:

### A. Expressive producer-cone expansion

If the top rows have useful values trapped behind long cones, extend the mutation vocabulary beyond the current two-step routes. Candidate forms should remain exact and small enough to audit, with explicit limits on intermediate values, source availability, and scratch-register lifetime.

### B. Local target ordering and recolouring

If producer alternatives exist but do not create a shorter schedule, test local topological target orderings and physical-register recolouring around the affected cone. Compare against the unchanged canonical row and retain only validated length reductions.

### C. Lifetime and scratch-pressure repair

If alternatives are blocked by register pressure, identify the precise live intervals preventing legal insertion. Test local dead-write removal, value-version recolouring, and short overwrite/retarget repairs. Extending lookahead alone is not the default strategy because the current profile shows that most remaining high-pressure rows have few legal cap-32 sites.

### D. Hard-wall structural analysis

For rows that remain unchanged after bounded producer-cone and local scheduling pilots, produce a failure certificate: tested roots, alternative counts, blocked scratch sites, schedule results, and the deepest unresolved live-out constraints. These certificates should guide the next architecture rather than trigger unbounded brute force.

## Artifact and reproducibility policy

Keep experiments outside the repository unless deliberately promoted. Current phase artifacts live under paths such as:

- `/home/ubuntu/elf-phase17-results/`
- `/home/ubuntu/elf-phase12-results/`
- `/home/ubuntu/elf-phase15-results/`
- `/home/ubuntu/elf-phase16-results/`
- `/home/ubuntu/elf-phase18-results/`
- `/home/ubuntu/elf-phase19-results/`
- `/home/ubuntu/elf-phase20-results/`

Each pilot should leave behind, at minimum:

- the runnable script;
- a JSON result file containing parameters, per-puzzle outcomes, and totals;
- the candidate CSV;
- a concise findings report describing gains, failures, and validation status.

Do not overwrite the canonical repository submission during exploration. Promote a candidate only after review of the per-puzzle merge and exact validation output.

## Promotion gates for the next repository push

Before a future push, run from this directory:

```bash
python3 -m unittest -v test_elf_validation.py
python3 validate_submission.py --submission submission.csv
python3 regenerate_validation_report.py
python3 -m compileall -q .
git diff --check
git status --short
```

For a candidate experiment, additionally run:

```bash
python3 validate_submission.py --submission /path/to/candidate.csv
```

Then verify:

- the candidate has 1,000 rows and 1,000 valid programs;
- the total is lower than 180,961, or clearly document that no promotion is made;
- every changed row is strictly shorter than its canonical predecessor;
- unchanged rows remain unchanged;
- `validation_report.txt` is regenerated rather than hand-edited;
- the report’s submission SHA256 equals the actual `submission.csv` SHA256;
- only files below `source_material/ToDo/hiding_in_floats/elf/` are staged.

## Expected scope of the next push

A future optimization push should normally contain only the deliberately reviewed items from one phase:

- the improved `submission.csv`, if a strict monotone gain is found;
- the regenerated `validation_report.txt`;
- updated tests if the canonical expected total changes;
- a focused optimizer or pilot integration only when it is reproducible and repository-local;
- a short findings or workflow-documentation update explaining the method and result.

Large exploratory JSON, intermediate candidate CSVs, spreadsheets, plots, and external phase directories should remain outside the repository unless they are explicitly needed as stable provenance artifacts.

No further commit or push should be made solely because a pilot completed. The next release should follow a reviewed phase result and the promotion gates above.
