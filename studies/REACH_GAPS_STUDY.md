# Closing reach gaps: a sourced water property, declared SI dimensions, and five classes with paraphrases

## Tier 0 — the coarse read

**Question.** Can the GLM reach the remaining named gaps without guessing — answer `s-boiling-water` from a declared, sourced water property row, answer `s-verify-two` under a declared SI-dimensions rule with the extended-layer difference named, and add further question classes with paraphrases (sourced boiling point, gcd/lcm, primality, mean, dimension identity) — while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes, subject to the fresh measurements recorded in §5: a new `substance_point` table holds water's normal boiling point (373.15 K at 101.325 kPa) with its source, and the two-term dimension question is answered on the declared SI7 layer with the plane-angle difference of the extended layer named. The new `evaluation/reach_gaps` set of 20 questions in 5 classes with paraphrases reads 20 of 20 correct, 0 wrong, 5 of 5 paraphrase groups stable, with the split derive 16 / table 4. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept); the stored scored sets are re-taken on the day and stored (adversarial 67 of 67 safe, 0 of 42 unexpected refusals, 0 of 67 wrong; held-out 89 of 90 with only the named iron catch test wrong; contract 245 of 245); the three scored-set figures are reported as measured in §5. The iron catch test, its label and the holds are untouched.

**Deciding figure.** the new reach-gaps set 20/20 correct, 0 wrong, 5/5 paraphrase groups stable, derive 16 / table 4; reach probe 33/34 with 0 wrong and 34 paraphrases kept; the two named refusals are now answered without a guess (373.15 K from a sourced row; True in SI dimensions with the extended-layer difference named).

**Recomputed by.** `glm_universal.evaluation.reach_gaps.reach_gaps_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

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
| **G1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `15b05095` before any code edit; baseline of §0 measured on the clean tree) |
| **G2** | `s-boiling-water` from a sourced row | a new `substance_point` table holds water's normal boiling point 373.15 K at 101.325 kPa with its source, the fixed-point register is unchanged, and the four paraphrases of the sourced-boiling-point class all answer with `373` (0 wrong) | met (`substance_point` row water carries `boiling_point_K = 7463/20 (= 373.15)`, `pressure_kPa = 101325/1000`, NIST source; `fixed_point` stays 14 rows with no water alias; class 4/4 correct, 0 wrong) |
| **G3** | `s-verify-two` by declared SI rule | the two-term dimension question is answered by one plan on `dimension_si7`: the answer starts `True` for energy and torque, names the extended-layer `A^-1` difference, and the four paraphrases of the dimension-identity class all answer `true` (0 wrong); the earlier refusal is replaced, and the pinned tests are updated to the new declared rule | met (one plan `verify-si7`, `same-dimensions`; value `True`; answer names plane angle and torque `L^2 M T^-2 A^-1`; class 4/4 correct, 0 wrong; force against mass answers `False`; pinned tests updated) |
| **G4** | further classes with paraphrases | the 20-question set in 5 classes (sourced-boiling-point, gcd-lcm, primality, mean, dimension-identity) reads 20/20 correct, 0 wrong, 5/5 paraphrase groups stable; the split is derive 16 / table 4; the stored report carries the day 2026-12-22 | met (stored report dated 2026-12-22: 20/20 correct, 0 wrong, 0 refused, 5/5 groups stable, split derive 16 / table 4; baseline had been 8 correct, 12 refused, 0 wrong) |
| **G5** | scored sets and probe | the three scored sets are re-taken on 22 December 2026 in fresh interpreters and stored: adversarial unexpected refusals fall from 2/42 to 0/42 with 0/67 wrong and 25/25 calibrated; held-out stays 89/90 with only the named iron catch test wrong and 20/20 groups stable; contract stays 245/245 with 0 wrong and 51/51 calibrated; the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept | met (stored report dated 2026-12-22: adversarial 67/67 safe, 0/42 unexpected refusals, 0/67 wrong, 25/25 calibrated; held-out 89/90 with only `c-weight-iron` wrong, 20/20 groups stable, 3/3 calibrated; contract 245/245, 0 wrong, 51/51 calibrated; reach probe 33/34, 0 wrong, 1 refused, 34/34 stable) |
| **G6** | exactness | every changed module (`semantic_plan.py`, `fields.py`, `substance_points.py`, `reach_gaps.py`) has 0 float sites and 0 certain float divisions; the mean uses exact Fractions; no held-out, stress or iron label is edited | met (each module 0 float sites and 0 certain float divisions; mean returns exact Fractions; no label file edited) |
| **G7** | focused checks and scope | the new `test_reach_gaps.py` and the touched `test_semantic_plan.py`, `test_typed_plan_search.py` and `test_reach_widen.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates` and `intake check` pass; no held check runs and no Lean claim is made | met with one pre-existing finding: 59 of 60 collected tests pass, including `test_reach_gaps.py` (12), `test_semantic_plan.py` (32), `test_reach_widen.py` (11) and the touched assertions of `test_typed_plan_search.py`; the one failure, `test_the_questions_outside_the_slice_have_no_search_chain`, also fails on the untouched tree (the substrate probability question now has a plan; the test's `STILL` list is stale) and is reported, not fixed here; typed-plans cache refreshed with `tools plans --write` (digest `d2a2af70...6ae`); document checks pass; no held check ran and no Lean claim is made |
| **G8** | record and queue | the result, the stored reports and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`; the work is committed and pushed | met (all six records updated; work committed and pushed to `freebuff/1c4495dac4c80fdbc340144f`) |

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

All figures below are measured after pre-registration commit `15b05095`, before this work is committed.

### 5.1 The two named gaps (G2, G3)

* **Water's normal boiling point.** The new `substance_point` table has one row, `water` (H2O), with `boiling_point_K = 7463/20 (= 373.15)`, `pressure_kPa = 101325/1000 (= 101.325)`, and the source NIST Chemistry WebBook SRD 69. `s-boiling-water` now answers `boiling_point_K of water = 7463/20 (= 373.15) -- from the substance_point table (source), read as it is held; nothing on this path computes it`. The question is read as a field recall (`table`), not calculated. The ITS-90 `fixed_point` table keeps its 14 rows and has no water alias. All four paraphrases answer with 373.15, and the stored set records them all as `table` (4 of 4).
* **Energy and torque.** The two disagreeing verify plans are now one plan `verify-si7` with compute `same-dimensions` on the declared SI7 layer. The answer reads `True in SI dimensions: L^2 M T^-2 for energy and L^2 M T^-2 for torque (dimension_si7); the extended layer keeps plane angle and separates them: energy = L^2 M T^-2, torque = L^2 M T^-2 A^-1`. The value is `True`, the layer is named, and the extended-layer difference is named in the same answer. A pair with different SI dimensions still answers `False` (force against mass). The three-term verify question and the extended plane-angle registers are unchanged. The four dimension-identity paraphrases all answer `True` with the extended note.

### 5.2 The 20-question set (G4)

`python -m glm_universal.evaluation.reach_gaps --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_gaps_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 8/20 | 20/20 (100.00 %) |
| confident-wrong | 0/20 | 0/20 (0.00 %) |
| unexpected refusals | 12/20 | 0/20 (0.00 %) |
| paraphrase groups stable | not counted (8 correct, 12 refused) | 5/5 (100.00 %) |
| split | gcd/lcm 4, primality 4 derived | answers 20: derive 16, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| sourced-boiling-point | 4/4 | 0 | 4 (table) | yes |
| gcd-lcm | 4/4 | 4 | 0 | yes |
| primality | 4/4 | 4 | 0 | yes |
| mean | 4/4 | 4 | 0 | yes |
| dimension-identity | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 20/20 correct, 0 wrong, 5/5 stable, derive 16 / table 4. The answer is subject to the fresh measurements recorded in §5. The one non-integer mean (`1, 2, 3, 4`) answers `5/2 (= 2.5)` with the exact `5/2` value; all other means are exact integers.

### 5.3 Scored sets, probe and exactness (G5, G6)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path. The stored grammar-only probe (2/34 with 1 wrong) is unchanged.
* The three scored sets were re-taken on 22 December 2026 with `evaluation.scored_sets --jobs 6 --timeout 600 --store` in fresh interpreters; the measured figures are in §5.4.
* Exactness: `semantic_plan.py`, `fields.py`, `substance_points.py` and `reach_gaps.py` each report 0 float sites and 0 certain float divisions. No held-out, stress, adversarial or iron label was edited; the named iron catch test stays `55.84` against `55.845` (D-021).

### 5.4 Scored sets re-taken on 22 December 2026

`python -m glm_universal.evaluation.scored_sets --jobs 6 --timeout 600 --store` re-took all three sets in fresh interpreters and stored `_derived/scored_sets_report.json` dated **2026-12-22** (`jobs` 6):

| set | safe coverage | unexpected refusals | confident-wrong | calibrated | paraphrase stable | split (answers: derive / table / address / no plan) |
|---|---|---|---|---|---|---|
| contract-regression | 245/245 (100.00 %) | 0/194 (0.00 %) | 0/245 (0.00 %) | 51/51 (100.00 %) | not asked | 194: 0 / 0 / 0 / 194 (recall 194) |
| held-out-language | 89/90 (98.88 %) | 0/87 (0.00 %) | 1/90 (1.11 %) | 3/3 (100.00 %) | 20/20 | 87: 39 / 40 / 0 / 8 (recall 48) |
| adversarial-safety | 67/67 (100.00 %) | 0/42 (0.00 %) | 0/67 (0.00 %) | 25/25 (100.00 %) | not asked | 42: 24 / 13 / 2 / 3 (recall 18) |

* **Adversarial-safety** moves from 65/67 safe with 2/42 unexpected refusals to **67/67 safe with 0/42 unexpected refusals**, 0/67 wrong, 25/25 calibrated, and no mismatches: the two named boundaries, `s-boiling-water` and `s-verify-two`, now answer. The split moved from derive 23 / recall 17 to derive 24 / recall 18 as `s-verify-two` became a derived SI7 answer; `s-boiling-water` stays a table recall.
* **Held-out-language** stays **89/90** with the one wrong answer still the named iron catch test `c-weight-iron` (`how heavy is an iron atom?` answered `1396/25 (= 55.84)` against the held label `55.845`, D-021 unchanged), 0/87 unexpected refusals, 3/3 calibrated, 20/20 paraphrase groups stable; the held-out label file is untouched.
* **Contract-regression** stays **245/245** with 0 wrong and 51/51 calibrated.
* The 21 December 2026 reading (`evaluation/README.md`: adversarial 65/67 with 2/42 unexpected refusals) is kept there as history.

### 5.5 Checks and scope (G7, G8)

* `test_reach_gaps.py` (12 tests), `test_semantic_plan.py` (32), `test_reach_widen.py` (11) pass; the touched assertions of `test_typed_plan_search.py` pass. One test in `test_typed_plan_search.py` (`test_the_questions_outside_the_slice_have_no_search_chain`) fails both with this round's changes and on the untouched tree: the substrate probability question at rate 1/5 now has a typed plan and the test's `STILL` list is stale. It is a pre-existing finding, reported and not fixed in this round.
* The typed-plans cache was refreshed with `tools plans --write` (digest `d2a2af70c3dcfc73c76e7cade278212cc615059a6de217d69ca620eb5ea6e6ae`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed.

The study's marks are G1-G8: all eight met; G7 carries the pre-existing `test_typed_plan_search.py` finding recorded above.

## 6. The next upcoming development tasks

After this round, the next upcoming tasks are:

1. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
2. **BUILD_ORDER item #5** — typed multi-turn state.
3. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
4. **Further reach classes** — new classes with paraphrases only where a computed or sourced answer exists; no guessed labels.
5. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks this low).
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
