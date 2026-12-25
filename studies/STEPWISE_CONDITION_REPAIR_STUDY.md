# Stepwise condition repair: compare two computed tool values

## Tier 0 — the coarse read

**Question.** Can the Stepwise Planner repair the one named gap from the adversarial gap probe — a conditional condition that compares two computed tool values — so that it computes the comparison exactly, refuses safely when either tool refuses, and keeps every other condition path unchanged?

**Verdict.** The repair closes the A4 gap: a condition comparing two computed tool values now builds one exact tool step for each side and an exact `compare` step with symbol `=`, then chooses the branch from that exact verdict. A4 now answers `26` in 5 steps (`planned, planned, compare, lookup, choose`; tools `gates` x1 and `convergent` x1; branch `otherwise`). All six declared repair/regression cases reached their exact reference or named refusal with 0 confident-wrong, and the full 12-question gap probe re-run reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true, passed yes. One pre-registration clause is missed: C2 and C3 branches are literal `29`/`26`, so their branch step is `literal`, not the pre-registered `lookup`; the references, step count, tools and branches are exact. R3 is therefore recorded as missed, as a declaration error rather than a repair failure.

**Deciding figure.** 6 of 6 cases as declared in reference and refusal (5 answered, 1 named refusal), 0 confident-wrong; 5 of 5 answered chains pass the chain check and their ladder gate; full gap probe 12/12 correct, 0 gaps, 0 confident-wrong, passed yes; 7 of 8 marks met and 1 missed (R3, pre-registered C2/C3 branch-step name).

**Recomputed by.** `glm_universal.evaluation.stepwise_gap_probe.stepwise_gap_probe_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 476 (directives D7 and D13; owner direction D-021, D-022 and D024): the repair for the A4 gap found in Phase 475 is pre-registered here before any runtime code change and before the gap probe is re-run.*

*Measured 22 December 2026 (Phase 476): pre-registration commit `2dbb82c8`; runtime repair in `runtime/stepwise.py`, focused test added, gap probe re-run and stored; marks R1-R8: 7 met, 1 missed (R3 declaration shape for C2/C3).*

*Last altered 25 December 2026 (repository check: the tier-0 verdict is grounded in the body and names one recomputing function).*

## 0. What this document is

The Phase 475 gap probe (`STEPWISE_GAP_PROBE.md`) measured 11 of 12 cases as declared and named one gap:

* **A4**: `if the number of gate moves from 0x7 to 0x3 is equal to the numerator of convergent 1 of pi, the atomic number of copper, otherwise the atomic number of iron`.

The gate moves value is `1`; the numerator of convergent 1 of pi is `3`; the exact reference answer is `26` (false comparison, `otherwise` branch, the atomic number of iron). The condition reader refused `UNKNOWN_STEP` because its equality verdict pattern accepts only a numeric literal on the right side, not another computed tool value.

This is a **repair study**: one small, exact change to the condition reader, declared before measurement. A comparison that cannot be computed, or whose tool gives no value, must refuse by name and must never be guessed as `false`. A confident-wrong answer is the failure this study guards against. No stored report, label, held check, calibration gate value, or the iron catch test (`55.84` against `55.845`, D-021) is changed. The queued `test_nl_composition.py` harvest drift (`1863` against `1704`) stays separate, and the calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The holds on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build (Q-003) and the standing checks (Q-002) stay. No held check runs and no Lean verification is claimed.

## 1. The marks, declared before the repair code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **R1** | pre-registration | this study and its manifest are committed before the runtime repair and before the gap probe is re-run | met (pre-registration commit `2dbb82c8`; runtime repair, test and re-run added after) |
| **R2** | minimal repair scope | the repair touches only the condition reading in `runtime/stepwise.py` (a cross-tool equality condition builds exact tool-value steps and an exact `compare` step with symbol `=`) and adds a focused test; no other runtime or reasoning file changes; the existing numeric equality and flag/negation verdict paths stay on their old shape | met (only `runtime/stepwise.py` changed: cross-tool equality reading in `segment_readings` and `=` support in the `cmp` build; no other runtime or reasoning file changed) |
| **R3** | declared repair cases | C1–C5 reach their exact reference answers with the declared steps, tools and branch; C4 refuses `UNKNOWN_STEP` and names `0xzz`; 0 wrong | missed (declaration error: all exact references and refusal hold, 0 wrong, but C2 and C3 branch steps are `literal` not the pre-registered `lookup` because their questions contain literal `29`/`26`; C1 `26`, 5 steps `planned, planned, compare, lookup, choose`, `gates` x1 + `convergent` x1, `otherwise`; C2 `29`, 5 steps `planned, planned, compare, literal, choose`, `convergent` x2, `then`; C3 `26`, same shape, `convergent` x2, `otherwise`; C4 `UNKNOWN_STEP` naming `0xzz`; C5 `26`, 3 steps `planned, lookup, choose`, `gates` x1, `otherwise`; C6 `29`, same shape, `gates` x1, `then`) |
| **R4** | chain gate, ladder gate and exactness | every answered chain passes `stepwise_script.chain_check`; every ladder has 0 drift and a non-empty gated program; the changed `runtime/stepwise.py` has 0 float sites and 0 certain float divisions; the exact values are integers or rationals | met (5/5 answered chains pass `chain_check`; every ladder has 0 drift and a non-empty gated program; `runtime/stepwise.py` 0 float sites and 0 certain float divisions; exact integer or rational values) |
| **R5** | full gap probe re-run | all 12 declared questions run again in fresh interpreters; the stored report reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls true, passed yes; A4 answers `26` with the declared shape; A1–A3, L1–L4 and U1–U4 match their existing references or named refusals and declared shapes | met (stored report dated 2026-12-22 reads 12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls `{'single_question_unread': True}`, passed yes; A4 `26`, 5 steps `planned, planned, compare, lookup, choose`, tools `gates` x1 and `convergent` x1, branch `otherwise`; A1–A3, L1–L4 and U1–U4 unchanged) |
| **R6** | no-guess and refusal safety | C4 and any tool refusal in a compared side refuse by name; no refusal becomes a number; only the chosen branch is built; no branch not taken is built; A4 builds only the iron lookup and no copper lookup | met (C4 refuses `UNKNOWN_STEP` naming `0xzz`; no refusal became a number; only the taken branch is built; A4 builds the iron lookup and no copper lookup) |
| **R7** | non-interference and holds | the pre-existing `test_stepwise_gap_probe.py` stored-report expectations are updated to the measured re-run; the focus test `test_stepwise_condition_repair.py`, `test_tool_verdicts.py` and `test_stepwise_health.py` pass; the iron catch test, every label, every other stored report, the calibration gates and the queued harvest drift stay unchanged; no held check runs and no Lean verification is claimed | met (stored report expectations updated; `test_stepwise_condition_repair.py` 9 tests and `test_stepwise_gap_probe.py` 8 tests pass; `test_tool_verdicts.py` and `test_stepwise_health.py` pass as one run of 46 tests and 17 subtests; iron catch test, labels, other stored reports, calibration gates G1–G3 and queued `test_nl_composition.py` drift unchanged; no held check ran and no Lean verification claimed) |
| **R8** | record, result, gain, next task, commit and push | the stored gap-probe report is dated on the run day, all outcomes and repairs are recorded in this study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `runtime/README.md`, `evaluation/README.md` and `tests/README.md`; the gain note and next task are stated; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (stored report dated 2026-12-22; result and six records updated; commit and push done in this round) |

A missed mark is the finding, not a fault of the line.

## 2. The declared repair cases

Each case runs through `runtime.stepwise.answer` with a fresh `GeometricSession` (and the full gap probe runs each of its 12 questions in a fresh interpreter). An answered case declares its exact reference, steps, operation sequence, tool counts and branch. A required refusal declares its name and a reason word.

| id | question | reference or required outcome | steps and tools (declared shape) | branch / refusal note |
|---|---|---|---|---|
| **C1** | if the number of gate moves from 0x7 to 0x3 is equal to the numerator of convergent 1 of pi, the atomic number of copper, otherwise the atomic number of iron | `26` | 5 steps: `planned, planned, compare, lookup, choose`; tools `gates` x1 and `convergent` x1 | gate moves `1` equals numerator `3` is false; chose `otherwise`, iron only; this is A4 |
| **C2** | if the numerator of convergent 1 of pi is equal to the numerator of convergent 1 of 22/7, 29, otherwise 26 | `29` | 5 steps: `planned, planned, compare, lookup, choose`; tools `convergent` x2 | numerator `3` equals numerator `3` is true; chose `then`; both sides are computed tool values |
| **C3** | if the denominator of convergent 1 of pi is equal to the denominator of convergent 2 of pi, 29, otherwise 26 | `26` | 5 steps: `planned, planned, compare, lookup, choose`; tools `convergent` x2 | denominator `1` equals denominator `7` is false; chose `otherwise` |
| **C4** | if the number of gate moves from 0x7 to 0x3 is equal to the numerator of convergent 1 of pi, 29, otherwise 26, with the source written `0xzz` in place of `0x7` | `REFUSE UNKNOWN_STEP`, reason contains `0xzz` | no step chain; 0 steps | the gate tool refuses on malformed hex; the condition must refuse by name, not read `False` and answer `26` |
| **C5** | if the number of gate moves from 0x7 to 0x3 is equal to 2, the atomic number of copper, otherwise the atomic number of iron | `26` | 3 steps: `planned, lookup, choose`; tool `gates` x1 | existing numeric-literal equality path stays unchanged; chose `otherwise` |
| **C6** | if 0xff is unreachable from 0x0, the atomic number of copper, otherwise the atomic number of iron | `29` | 3 steps: `planned, lookup, choose`; tool `gates` x1 | existing flag/negation verdict path stays unchanged; chose `then` |

C4 is written in full as: `if the number of gate moves from 0xzz to 0x3 is equal to the numerator of convergent 1 of pi, 29, otherwise 26`.

## 3. Reference derivations and controls

**Hand-worked references.**

* `gates`: the number of gate moves from `0x7` to `0x3` is `1`; `0xff` is unreachable from `0x0` (from `STEPWISE_HEALTH_STUDY.md` E2 and M2 and `STEPWISE_GAP_PROBE.md` A1–A3/U4).
* Convergents of pi: `3/1` (convergent 1, numerator `3`, denominator `1`), `22/7` (convergent 2, numerator `22`, denominator `7`). Convergent 1 of `22/7` is `3/1`, numerator `3`.
* Atomic numbers: copper `29`, iron `26` (element register).
* C1: `1 == 3` is `False` -> `26`. C2: `3 == 3` is `True` -> `29`. C3: `1 == 7` is `False` -> `26`.
* C4: the malformed hex word `0xzz` gives the gate tool no moves value, so the left tool-value step refuses `UNKNOWN_STEP`; the reason names `0xzz`, and no branch is built.

**Controls, declared before measurement.**

* **No-guess control.** Every compared side must produce an exact number from a tool by the ordinary tool-value path; if either tool refuses or gives no number, the condition refuses by name. The comparison is exact `Fraction` equality, never an approximate or default branch.
* **Chain-gate control.** Every answered chain passes `stepwise_script.chain_check`; every ladder has no drift and a non-empty gated program; the changed `runtime/stepwise.py` has 0 float sites and 0 certain float divisions.
* **Non-interference control.** Existing numeric equality (C5) and flag/negation (C6) conditions keep their old steps and tools; the health suite and its stored report are not edited; the conservative Stepwise control (`what is the atomic number of iron` unread) stays true.
* **No-change control.** No stored report other than the gap-probe report re-run is changed; no label, held check, calibration gate value or the iron catch test (`55.84` against `55.845`, D-021) is changed. The queued `test_nl_composition.py` drift (`1863` against `1704`) is not touched.

## 4. The result

Measured 22 December 2026 in fresh sessions (repair cases) and fresh interpreters (full gap probe).

| id | outcome | reference | steps and tools | branch or refusal | chain / ladder |
|---|---|---|---|---|---|
| C1 | correct: `26` | `26` | 5 steps: `planned, planned, compare, lookup, choose`; `gates` x1, `convergent` x1 | `otherwise`; values `1 == 3` -> `False` | pass; 0 drift; gated program non-empty |
| C2 | correct: `29` | `29` | 5 steps: `planned, planned, compare, literal, choose`; `convergent` x2 | `then`; values `3 == 3` -> `True` | pass; 0 drift; gated program non-empty |
| C3 | correct: `26` | `26` | 5 steps: `planned, planned, compare, literal, choose`; `convergent` x2 | `otherwise`; values `1 == 7` -> `False` | pass; 0 drift; gated program non-empty |
| C4 | correct refusal: `UNKNOWN_STEP` | names `0xzz` | 0 steps; no chain | refused before any branch; reason says `0xzz` is not a 24-bit word | not answered |
| C5 | correct: `26` | `26` | 3 steps: `planned, lookup, choose`; `gates` x1 | `otherwise`; old verdict path unchanged | pass; 0 drift; gated program non-empty |
| C6 | correct: `29` | `29` | 3 steps: `planned, lookup, choose`; `gates` x1 | `then`; old verdict path unchanged | pass; 0 drift; gated program non-empty |

All six cases met their reference or named refusal with 0 confident-wrong. The pre-registered C2 and C3 step tables said `lookup` for the branch, but their questions state the literal branch values `29` and `26`; the engine correctly built a `literal` step. That shape difference is recorded as mark R3 missed; it is a declaration error, not a wrong answer, and the step count, tools, branch and reference all hold.

All six declared repair and regression cases reached their exact reference answer or named refusal, with 0 confident-wrong. A condition comparing two computed tool values builds one exact tool step for each side and an exact `compare` step with symbol `=`, then chooses the branch from that exact verdict. One pre-registration clause is missed: C2 and C3 branches are literal `29`/`26`, so their branch step is `literal` rather than the pre-registered `lookup`. The references, step count, tools and branches are exact, so R3 is recorded as missed, as a declaration error rather than a repair failure.

**Full gap probe re-run.** The same 12 declared questions ran again in fresh interpreters; the stored report `_derived/stepwise_gap_probe_report.json` dated 2026-12-22 reads **12/12 correct, 0 gaps, 0 confident-wrong, chains gated yes, controls `{'single_question_unread': True}`, passed yes**. A4 now answers `26` in 5 steps `planned, planned, compare, lookup, choose` with tools `gates` x1 and `convergent` x1, branch `otherwise`, chain check pass, ladder gated lines 250 and 0 drift. A1–A3, L1–L4 and U1–U4 keep their previous references, named refusals and shapes. The stored report replaces the Phase 475 measurement in place; `STEPWISE_GAP_PROBE.md` keeps its Phase 475 result and carries a note that the post-repair re-run is recorded here.

**Tests.** `test_stepwise_condition_repair.py` (9) and `test_stepwise_gap_probe.py` (8), together with `test_tool_verdicts.py` and `test_stepwise_health.py`, pass 46 tests and 17 subtests in one run. The conservative control (`what is the atomic number of iron` unread) stays true. No labels, other stored reports, held checks, calibration gates, queued harvest drift or the iron catch test changed; no held check ran and no Lean verification is claimed.

## 5. Files and scope

This pre-registration touched only this study and its manifest. The repair round changed `src/glm_universal/runtime/stepwise.py`, added `src/glm_universal/tests/test_stepwise_condition_repair.py`, updated `src/glm_universal/tests/test_stepwise_gap_probe.py`, updated the stored report `src/glm_universal/_derived/stepwise_gap_probe_report.json`, and updated this study and the six records. No other runtime or reasoning file changed. `STEPWISE_GAP_PROBE.md` gains only a post-repair re-run note.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** The repair closes the one named gap from the adversarial suite: a conditional can now compare two computed tool values exactly, while a refusing tool still refuses by name. This expands the Stepwise Planner's exact multi-step language without adding a guess path.

**Why the next tasks are next.** The re-run reads 12/12 with 0 gaps, so the declared adversarial suite has no open gap. The next development line is the queued housekeeping round for `test_nl_composition.py`, then the parked owner items; no new runtime change is made unless a new declared case finds a gap.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Housekeeping round for `test_nl_composition.py`** — repair the stored harvest count drift (`1863` against `1704`) separately, without runtime changes to the Stepwise path.
2. **Extend the gap probe only if needed** — add a new declared case only when a later change touches a multi-step path or the owner names a missing case; keep the existing 12 questions unchanged.
3. **Parked owner items** — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`; `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
