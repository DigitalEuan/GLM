# History recorded in the now v4 — the self-contained parts

## Tier 0 — the coarse read

**Question.** Under owner direction D-009, what do the two self-contained parts of `HISTORY_RECORDED_NOW_V4_STUDY` deliver when re-implemented exactly and wired into the live GLM: the Phase 3 four-node network and the Phase 5 256-tick zero-storage rollback?

**Verdict.** Both self-contained parts work exactly within their stated boundaries. Phase 5's supplied figures identify the exact level-64 dyadic surrogate of `sqrt(2)/2`: replayed from zero, it gives the supplied final state and 181 emitted bits, recovers 181 exactly, audits the state against `fract(target*ticks)`, and replays to tick 100 to give the supplied state and 70 emitted bits in 100 steps with 0 stored ticks. The controls separate: tick 99 gives a different state and the level-53 surrogate gives a different final state. Phase 3's supplied graph and update rule are re-implemented with declared 24-coordinate seeds: total network TAX is non-decreasing and strictly increases over three steps from `4127542935/268435456` to `68561797758543/4194304000000`, with the Hamming topology unchanged, while the zero-seed control stays flat at 0. The supplied Phase 3 TAX table cannot be recomputed from the document alone because the document gives no initial compositions and no dyadic read quantum, and its rationals are truncated; the study records that boundary and does not claim those fractions.

**Deciding figure.** 6 of 6 marks P1-P6 met: the exact level-64 Phase 5 target reproduces the supplied 256-tick state and 181 emitted bits and the tick-100 state and 70 emitted bits; recovery and audit match; replay keeps 0 stored ticks; the four-node network total TAX strictly increases over 3 steps and the zero-seed control is flat; 10 tests pass.

**Recomputed by.** `glm_universal.reasoning.now_v4_parts.v4_parts_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 18 December 2026 (Phase 334, owner direction D-009).*

## 1. What D-009 takes

The supplied `HISTORY_RECORDED_NOW_V4_STUDY` (`source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md`) offers five phases. An earlier audit (`NOWMOMENT_V4_STUDY`) checked Phase 1's rule and table, and `NOW_RECEIPT_STUDY` settled the receipt and differential-tax claims. Owner direction D-009 (17 December 2026) limits this round to the self-contained parts that can be tested, fixed and re-implemented: Phase 3's four-node network and Phase 5's 256-tick zero-storage rollback, wired into the live GLM. Phase 1's query loop and Phase 2's 32D/48D escalation stay open in the intake record. Both self-contained parts work exactly within their stated boundaries.

## 2. Phase 5: the exact target and zero-storage rollback

The supplied Phase 5 figures are exact rationals: the final state `348326116956449/18014398509481984`, the emitted count 181, the tick-100 state `819356085850600505/1152921504606846976` and the tick-100 count 70. The target is `sqrt(2)/2` in `[0, 1)`. The supplied figures identify the exact level-64 dyadic surrogate of `sqrt(2)/2`: replayed from zero, level 64 reproduces both supplied states and both counts exactly; level 53 does not (it emits 181 bits but ends in a different state). The module therefore fixes the exact surrogate at level 64 and uses `Fraction` throughout.

`replay_loop` keeps only the accumulator and the emitted count; no trajectory is stored. It takes k steps for tick k, so the rollback is O(k) in time and O(1) in storage. The recovery `recover_count` computes `ticks*target - state` exactly, recovers 181 for the supplied case, and refuses unless that value is a non-negative integer; the module audits the final state against `fract(target*ticks)` and the emitted count against `floor(target*ticks)`. It replays to tick 100 to give the supplied state and 70 emitted bits in 100 steps with 0 stored ticks. The supplied recipe's rounding is replaced by exactness.

The honest boundary stays as `NOW_RECEIPT_STUDY` states it: the state plus the program determines the count, and the target and tick count alone determine it too; this rollback is deterministic replay, not instant rollback and not proof that the state identifies the history. The controls confirm that the comparisons discriminate: replaying to tick 99 gives a different state, and the level-53 surrogate gives a different final state.

## 3. Phase 3: the four-node network and the declared seeds

The supplied graph is four nodes A, B, C, D with four directed edges and weights: A → B (1/10), B → C (1/10), C → D (1/10) and A → D (1/20). At each step a node's next composition is its current 24-coordinate composition plus the weighted compositions of its incoming neighbours, all taken from the previous step. This update rule is re-implemented exactly, and the Hamming topology of the four-node graph is unchanged across the steps.

The supplied document gives no initial compositions, no dyadic surrogate for the read quantum `Y`, and truncates its TAX rationals with `...`. So the supplied table cannot be recomputed from the document alone. The study records that boundary and does not claim those fractions. This round declares four constant 24-coordinate seeds (A = 1/2, B = 1/4, C = 1/8, D = 3/4 in every coordinate) and reuses `now_receipt.tax_of`, and measures the qualitative claim on that declared instance. Total TAX is `4127542935/268435456` at step 0, `105041407167/6710886400` at step 1, `535978008507/33554432000` at step 2 and `68561797758543/4194304000000` at step 3: non-decreasing, and strictly increases over three steps, with pairwise Hamming distances unchanged across the steps. The all-zero seed control gives total TAX 0 at every step, so strict monotonicity needs an active state; the claim that the tax is "conserved" in a flat sense is not made. The exact arithmetic is conserved, not the total.

No other seed or graph is claimed to reproduce the supplied truncated fractions.

## 4. The marks, declared before the code

| mark | what must hold | how it is read |
|---|---|---|
| **P1** | the level-64 target reproduces the supplied Phase 5 final state and 181 emitted bits, and the tick-100 state and 70 emitted bits | `rollback_report` supplied-state and supplied-count matches |
| **P2** | recovery gives 181 and the audit matches the state and count exactly | `recover_count`, `audit_matches` |
| **P3** | zero-storage replay to tick 100 matches in 100 steps with 0 stored ticks, and the controls separate | `rollback_matches`, `stored_ticks`, `rollback_steps`, wrong-tick and wrong-target controls |
| **P4** | the Phase 3 graph is the supplied one and active total TAX is non-decreasing and strictly increasing over 3 steps, with the zero-seed control flat | `network_report`, `network_report(zero=True)` |
| **P5** | the parts are wired into the live GLM as `tool nowmoment v4` with network and rollback arguments and English routes | `run_tool`, `phrase_tool`, `tool_named` |
| **P6** | exact arithmetic on the path; supplied item unchanged; the absent Phase 3 seeds and boundary recorded; no Lean verification or held check claimed | `module_float_sites`, read-only bytes check, this study |

All six marks hold: P1-P6 met.

## 5. Files and checks

* The module: `src/glm_universal/reasoning/now_v4_parts.py`.
* The tool: `src/glm_universal/runtime/toolbox.py` (`tool nowmoment v4` and its English routes).
* The tests: `src/glm_universal/tests/test_now_v4_parts.py` (10 tests); `tests/test_connected_machine.py` names the tool module in its set.
* The study: `studies/NOWMOMENT_V4_PARTS_STUDY.md` and `studies/NOWMOMENT_V4_PARTS_STUDY.yaml`.
* The intake record: `source_material/INTAKE.yaml`, id `HISTORY_RECORDED_NOW_V4_STUDY`.

`v4_parts_report()` recomputes both parts and the zero-seed control. Focused checks: `test_now_v4_parts.py` 10/10, `test_nowmoment_ladder.py`, `test_connected_machine.py` tool-set check; `run the nowmoment v4 parts` at the GLM surface; `study_manifest --check`, `brief --check`, `intake check`, `tools dates` and `git diff --check`.

*Last altered 18 December 2026 (Phase 334).*
