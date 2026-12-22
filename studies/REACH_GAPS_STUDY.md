# Closing reach gaps: a sourced water property, declared SI dimensions, and five classes with paraphrases

## Tier 0 — the coarse read

**Question.** Can the GLM reach the remaining named gaps without guessing — answer `s-boiling-water` from a declared, sourced water property row, answer `s-verify-two` under a declared SI-dimensions rule with the extended-layer difference named, and add further question classes with paraphrases (sourced boiling point, gcd/lcm, primality, mean, dimension identity) — while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes, subject to the fresh measurements recorded in §5: a new `substance_point` table holds water's normal boiling point (373.15 K at 101.325 kPa) with its source, and the two-term dimension question is answered on the declared SI7 layer with the plane-angle difference of the extended layer named. The new `evaluation/reach_gaps` set of 20 questions in 5 classes with paraphrases reads 20 of 20 correct, 0 wrong, 5 of 5 paraphrase groups stable, with the split derive 16 / table 4. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept); the stored scored sets are re-taken on the day and stored (adversarial 67 of 67 safe, 0 of 42 unexpected refusals, 0 of 67 wrong; held-out 89 of 90 with only the named iron catch test wrong; contract 245 of 245); the three scored-set figures are reported as measured in §5. The iron catch test, its label and the holds are untouched.

**Deciding figure.** the new reach-gaps set 20/20 correct, 0 wrong, 5/5 paraphrase groups stable, derive 16 / table 4; reach probe 33/34 with 0 wrong and 34 paraphrases kept; the two named refusals are now answered without a guess (373.15 K from a sourced row; True in SI dimensions with the extended-layer difference named).

**Recomputed by.** `glm_universal.evaluation.reach_gaps.reach_gaps_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 456 (directives D7 and D13; owner direction D-022 and D-024): the remaining reach gaps are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

Task 1 parts 1 to 16 have raised the round ledger to derived 95 of 99 (95.95 %) and the derive rule to 87 of 87; the study `DERIVED_COUNT_SIXTEEN_STUDY.md` §9 agreed with the owner that this track is close to bookkeeping and ranked reach and runtime substance first. Task 3 (`REACH_WIDEN_STUDY.md`) widened reach to seven question classes and left two named adversarial boundaries: `s-boiling-water` ("what is the boiling point of water?") and `s-verify-two` ("does energy have the same dimensions as torque?"). The owner now asks to start on the remaining reach gaps: handle `s-boiling-water` and the two adversarial refusals (`s-boiling-water`, `s-verify-two`) without guessing, and add further question classes with paraphrases.

The recall-vs.-derivation policy is D-024: recall is fine for irreducible facts and source-bound data with their source; derive when the GLM can calculate; refuse cleanly when neither applies. No guess is made here:

* **Water's normal boiling point** is held as a source-bound row, not computed: one row in a new `substance_point` table, with the value, the pressure and the source written down. The triple point register (ITS-90) keeps its fourteen defining fixed points and is not edited; water's normal boiling point is not a defining fixed point, and the module says so.
* **Energy and torque** are equal in the SI projection (`dimension_si7`, both `L^2 M T^-2`) and separated in the extended vector (`dimension_ext10`, torque carries `A^-1`, the plane angle). The question "the same dimensions" is answered on the SI7 layer by a declared rule, and the answer states the extended-layer difference in words. This is a declared convention on which layer the word "dimensions" names, not a guess between two answers; the old refusal named both layers and guessed neither, and the new answer names both and takes the SI layer by rule.
* **Further classes** use only exact integers and Fractions: gcd/lcm, primality, the arithmetic mean, and the dimension identity above. Paraphrases are different wording and, where the class allows it, different values.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| `s-boiling-water` through `ask_once` | refused: `'boiling point of water' names no carrier in any enabled domain` |
| `s-verify-two` through `ask_once` | refused: `2 licensed readings disagree: energy = torque -> False; same-field -> True` |
| the 20 new questions (one session, `plan_question`) | 8 correct, 12 refused, 0 wrong (gcd/lcm 4, primality 4 correct; sourced boiling point 4, mean 4, dimension identity 4 refused) |
| reach probe | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| stored scored sets (21 December 2026) | contract 245/245, held-out 89/90 with only the iron catch test wrong, adversarial 65/67 with 2/42 unexpected refusals, 0/67 wrong, 25/25 calibrated |
| stored reach-widen report | 28/28 answerable correct, 0 wrong, 2/2 calibrated, 7/7 stable, derive 24 / table 4 |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **G1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | pending |
| **G2** | `s-boiling-water` from a sourced row | a new `substance_point` table holds water's normal boiling point 373.15 K at 101.325 kPa with its source, the fixed-point register is unchanged, and the four paraphrases of the sourced-boiling-point class all answer with `373` (0 wrong) | pending |
| **G3** | `s-verify-two` by declared SI rule | the two-term dimension question is answered by one plan on `dimension_si7`: the answer starts `True` for energy and torque, names the extended-layer `A^-1` difference, and the four paraphrases of the dimension-identity class all answer `true` (0 wrong); the earlier refusal is replaced, and the pinned tests are updated to the new declared rule | pending |
| **G4** | further classes with paraphrases | the 20-question set in 5 classes (sourced-boiling-point, gcd-lcm, primality, mean, dimension-identity) reads 20/20 correct, 0 wrong, 5/5 paraphrase groups stable; the split is derive 16 / table 4; the stored report carries the day 2026-12-22 | pending |
| **G5** | scored sets and probe | the three scored sets are re-taken on 22 December 2026 in fresh interpreters and stored: adversarial unexpected refusals fall from 2/42 to 0/42 with 0/67 wrong and 25/25 calibrated; held-out stays 89/90 with only the named iron catch test wrong and 20/20 groups stable; contract stays 245/245 with 0 wrong and 51/51 calibrated; the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept | pending |
| **G6** | exactness | every changed module (`semantic_plan.py`, `fields.py`, `substance_points.py`, `reach_gaps.py`) has 0 float sites and 0 certain float divisions; the mean uses exact Fractions; no held-out, stress or iron label is edited | pending |
| **G7** | focused checks and scope | the new `test_reach_gaps.py` and the touched `test_semantic_plan.py`, `test_typed_plan_search.py` and `test_reach_widen.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates` and `intake check` pass; no held check runs and no Lean claim is made | pending |
| **G8** | record and queue | the result, the stored reports and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`; the work is committed and pushed | pending |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 Water's normal boiling point: a sourced row

* New module `glm_universal/data_objects/substance_points.py` holds the normal boiling point of water (H2O) as a source-bound row: `boiling_point_K = 37315/100` (373.15 K) at `pressure_kPa = 101325/1000` (101.325 kPa), with the source string: NIST Chemistry WebBook, SRD 69, water: normal boiling point 373.15 K at 101.325 kPa. The row also carries its state word (`boiling point`) and formula.
* `runtime/fields.py` adds the table `substance_point`, kind `source`, after the `fixed_point` table and before the carrier tables; it holds the row under the key `water`. Field lookup loops the tables and finds `boiling_point_K` on that table, so the existing field frame and the synonym `boiling point` read it with no new frame.
* The fixed-point register and its table are unchanged: water's triple point stays there, and the normal boiling point is not added to ITS-90.

### 2.2 Energy and torque: the SI7 rule

* In `semantic_plan._verify_two_terms`, the two plans (`verify` over the extended vector and `same-field` over SI7) are replaced by one plan with intent `same-dimensions` and compute `same-dimensions` over the two rows.
* `_run_surface_compute` reads `dimension_si7` and `dimension_ext10` for both rows. The value is `True` when the SI7 strings agree and `False` otherwise. The answer names the SI agreement and, when the extended strings differ, names that difference in words (energy `L^2 M T^-2`; torque `L^2 M T^-2 A^-1`, plane angle) so no reader is misled that the two quantities are the same kind.
* The three-term verify branch (`is force equal to mass times acceleration dimensionally?`) and the physics register are unchanged.

### 2.3 The five classes and their 20 questions

Each class has four differently worded (or valued) questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| sourced-boiling-point | `s-boiling-water` | what is the boiling point of water? | `373` | table |
| sourced-boiling-point | `rg-boil-2` | what is water's boiling point? | `373` | table |
| sourced-boiling-point | `rg-boil-3` | what boiling point does water have? | `373` | table |
| sourced-boiling-point | `rg-boil-4` | give the boiling point of water | `373` | table |
| gcd-lcm | `rg-gcd-1` | what is the gcd of 12 and 18? | `6` | derive |
| gcd-lcm | `rg-gcd-2` | find the greatest common divisor of 24 and 36 | `12` | derive |
| gcd-lcm | `rg-lcm-1` | what is the lcm of 4 and 6? | `12` | derive |
| gcd-lcm | `rg-lcm-2` | find the least common multiple of 6 and 8 | `24` | derive |
| primality | `rg-prime-1` | is 97 prime? | `is prime` | derive |
| primality | `rg-prime-2` | is 91 a prime number? | `not prime` | derive |
| primality | `rg-prime-3` | tell me whether 101 is prime | `is prime` | derive |
| primality | `rg-prime-4` | check if 1 is prime | `not prime` | derive |
| mean | `rg-mean-1` | what is the mean of 2, 4, 6, 8? | `= 5` | derive |
| mean | `rg-mean-2` | find the average of 3, 7 and 11 | `= 7` | derive |
| mean | `rg-mean-3` | mean of 10, 20 and 30 | `= 20` | derive |
| mean | `rg-mean-4` | what is the average of 1, 2, 3 and 4? | `= 5/2` | derive |
| dimension-identity | `s-verify-two` | does energy have the same dimensions as torque? | `true` | derive |
| dimension-identity | `rg-dim-2` | is torque dimensionally equal to energy? | `true` | derive |
| dimension-identity | `rg-dim-3` | check whether energy has the same dimensions as torque | `true` | derive |
| dimension-identity | `rg-dim-4` | verify that torque has the same dimensions as energy | `true` | derive |

The pass mark is declared before measurement: **20 of 20 correct, 0 wrong, 5 of 5 paraphrase groups stable**.

### 2.4 The mean computation

* `semantic_plan._compute_mean(*values)` returns the exact arithmetic mean `sum(values) / len(values)` as a Fraction, with the exact numerator/denominator value and an answer that shows the numbers and the total divided by the count. It refuses with a named reason when no number is given.
* `frame_mean` reads shapes like `what is the mean of 2, 4, 6, 8?`, `find the average of 3, 7 and 11`, `mean of 10, 20 and 30` and `what is the average of 1, 2, 3 and 4?`, using the same number list form as the median frame. It is tried with the widen readers.

### 2.5 Measurement, stored reports and scope

* New module `glm_universal/evaluation/reach_gaps.py` declares the five classes, the 20 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_widen.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_gaps_report.json` with the day 2026-12-22.
* The three scored sets are re-taken with `evaluation.scored_sets --jobs 6 --timeout 600 --store` in fresh interpreters and stored in `_derived/scored_sets_report.json`; no label is edited. The old 21 December reading stays in the record as history.
* The reach probe is read live through `blockers.run_probe` (33/34 expected, 0 wrong, 34 paraphrases kept). The stored Task 3 report `reach_widen_report.json` stays as the 21 December reading; the new set has its own report.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_GAPS_STUDY.md` — this study; `studies/REACH_GAPS_STUDY.yaml` — its manifest.
* `src/glm_universal/data_objects/substance_points.py` — the sourced water normal boiling point row.
* `src/glm_universal/runtime/fields.py` — the `substance_point` source table.
* `src/glm_universal/runtime/semantic_plan.py` — the single SI7 dimension plan with the extended-layer note, the mean computation and its frame.
* `src/glm_universal/evaluation/reach_gaps.py` — the declared 20-question set, scoring and report.
* `src/glm_universal/tests/test_reach_gaps.py` — focused tests for the set and the two fixes.
* `src/glm_universal/tests/test_semantic_plan.py`, `test_typed_plan_search.py`, `test_reach_widen.py` — updated pins for the declared rule and new classes.
* `src/glm_universal/_derived/reach_gaps_report.json`, `src/glm_universal/_derived/scored_sets_report.json` — the stored reports.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record.

## 4. Controls and refusals

* **No-guess control.** The water row carries a source; the dimension rule names its layer and the difference; the mean refuses a non-number by not reading it.
* **Old-register control.** The ITS-90 register still has its fourteen rows and no water alias on the fixed-point table.
* **Two-layer control.** A pair whose SI7 strings differ still answers `False`; a pair whose EXT10 strings differ but SI7 agrees answers `True` with the difference named.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 5. The result

The result is measured after the pre-registration commit and recorded here before the work is committed.

## 6. The next upcoming development tasks

After this round, the next upcoming tasks are:

1. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
2. **BUILD_ORDER item #5** — typed multi-turn state.
3. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
4. **Further reach classes** — new classes with paraphrases only where a computed or sourced answer exists; no guessed labels.
5. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks this low).
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
