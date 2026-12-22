# Reach wordings: same-dimensions questions, bare temperature and bare unit conversion

## Tier 0 — the coarse read

**Question.** Can the GLM read three more common question wordings through rules it already has — a "do X and Y have the same dimensions?" question on the declared SI7 layer, a bare temperature conversion such as "100 degrees celsius in fahrenheit", and a bare unit conversion such as "3 metres in feet" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The wording readers accept only some forms: the same-dimensions rule accepts "does X have the same dimensions as Y" but not "do X and Y have the same dimensions?", "are the dimensions of X and Y the same?" or "is the dimension of X the same as the dimension of Y?"; the temperature rule accepts "what is 100 degrees celsius in fahrenheit" but not the bare form or "express 25 celsius in kelvin"; the unit rule accepts "what is 3 metres in feet" and "convert 3 metres to feet" but not the bare "3 metres in feet". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong). The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-wordings set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_wordings.reach_wordings_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 460 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach wording classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The Bezout round (`BEZOUT_REACH_STUDY.md`, Phase 459) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Same-dimensions wordings** go to the existing `verify-si7` plan, which compares the declared `dimension_si7` layer for two rows and names the extended-layer plane-angle difference. The value is True when the two SI7 dimensions agree and False when they differ.
* **Temperature wordings** go to the existing `temperature` rule, which uses the exact definitions F = 9/5 C + 32 and K = C + 273.15.
* **Unit conversion wordings** go to the existing `convert` rule over the unit table (exact definitions such as 1 foot = 0.3048 metre by the 1959 international yard and pound agreement).

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| same-dimensions-question class | 0 correct, 4 refused, 0 wrong |
| temperature-wordings class | 0 correct, 4 refused, 0 wrong |
| convert-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `8fadd741` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | same-dimensions wordings | the verify frame reads `do X and Y have the same dimensions?`, `are the dimensions of X and Y the same?` and `is the dimension of X the same as the dimension of Y?` through the existing `verify-si7` plan, and the four declared questions answer True or False on the SI7 layer with the extended-layer note (0 wrong) | met (`do energy and torque have the same dimensions?` -> `True in SI dimensions: L^2 M T^-2 ...`, `do force and mass have the same dimensions?` -> `False in SI dimensions: L M T^-2 for force and M for mass`, `is the dimension of energy the same as the dimension of torque?` -> `True ...`, `are the dimensions of energy and torque the same?` -> `True ...`, each with the extended-layer note) |
| **M3** | temperature wordings | the temperature frame reads the bare `N degrees C in F` form, the bare `N C in F` form and `express N C in/in/to F`, and the four declared questions answer with the exact temperature values (0 wrong) | met (`100 degrees celsius in fahrenheit` -> `212 degrees Fahrenheit`, `0 degrees fahrenheit in celsius` -> `-160/9 (= -17.7778 rounded to 4 places) degrees Celsius`, `express 25 celsius in kelvin` -> `298.15 degrees Kelvin`, `300 kelvin in celsius` -> `26.85 degrees Celsius`) |
| **M4** | convert wordings | the convert frame reads the bare `N unit in unit` form through the existing unit table, and the four declared questions answer with the exact unit values (0 wrong) | met (`3 metres in feet` -> `1250/127 (= 9.8425 rounded to 4 places) feet`, `3 feet in metres` -> `0.9144 metres`, `5 kilograms in grams` -> `5000 grams`, `2 kilometres in metres` -> `2000 metres`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (same-dimensions-question, temperature-wordings, convert-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_wordings_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `does energy have the same dimensions as torque?`, `what is 100 c in fahrenheit?`, `convert 3 metres to feet` and `how many feet in 3 metres?` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans canonical and 24 paraphrased; old wordings unchanged; `what is 0.5 as a fraction?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_wordings.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_wordings.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_wordings.py` each 0 float sites and 0 certain float divisions; `test_reach_wordings.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `bdef0d70...a05b`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan._verify_two_terms`, three more question shapes go to the existing `Plan("verify-si7", "same-dimensions", ...)` with `compute="same-dimensions", args=(a, b)`: `do <a> and <b> have the same dimensions?`, `are the dimensions of <a> and <b> the same?` and `is the dimension of <a> the same as the dimension of <b>?`. The existing shapes stay; both rows must ground uniquely or no plan is made.
* In `runtime/semantic_plan.frame_temperature`, the `what is ... in/as ...` branch also accepts the bare `N scale in/as scale` form, and the `express N scale as scale` branch also accepts `in` and `to`. The same `Plan("widen", "temperature", ..., compute="temperature")` is made, so the one temperature rule is used.
* In `runtime/semantic_plan.frame_convert`, the `convert` branch also accepts the bare `N unit in/to/as unit` form. The same `Plan("convert", "compute", ..., compute="convert")` is made, so the one unit table and render are used. The temperature words are not unit-table names, so the temperature frame keeps them.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| same-dimensions-question | `sd-1` | do energy and torque have the same dimensions? | `true in si dimensions` | derive |
| same-dimensions-question | `sd-2` | do force and mass have the same dimensions? | `false in si dimensions` | derive |
| same-dimensions-question | `sd-3` | is the dimension of energy the same as the dimension of torque? | `true in si dimensions` | derive |
| same-dimensions-question | `sd-4` | are the dimensions of energy and torque the same? | `true in si dimensions` | derive |
| temperature-wordings | `tw-1` | 100 degrees celsius in fahrenheit | `212 degrees fahrenheit` | derive |
| temperature-wordings | `tw-2` | 0 degrees fahrenheit in celsius | `-160/9` | derive |
| temperature-wordings | `tw-3` | express 25 celsius in kelvin | `298.15 degrees kelvin` | derive |
| temperature-wordings | `tw-4` | 300 kelvin in celsius | `26.85 degrees celsius` | derive |
| convert-wordings | `cw-1` | 3 metres in feet | `1250/127` | derive |
| convert-wordings | `cw-2` | 3 feet in metres | `0.9144 metres` | derive |
| convert-wordings | `cw-3` | 5 kilograms in grams | `5000 grams` | derive |
| convert-wordings | `cw-4` | 2 kilometres in metres | `2000 metres` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_wordings.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_bezout.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_wordings_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_WORDINGS_STUDY.md` — this study; `studies/REACH_WORDINGS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`_verify_two_terms`, `frame_temperature`, `frame_convert`).
* `src/glm_universal/evaluation/reach_wordings.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_wordings.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_wordings_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration commit `8fadd741`, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules:

* `do energy and torque have the same dimensions?` -> `True in SI dimensions: L^2 M T^-2 for energy and L^2 M T^-2 for torque (dimension_si7); ...`
* `do force and mass have the same dimensions?` -> `False in SI dimensions: L M T^-2 for force and M for mass (dimension_si7); ...`
* `is the dimension of energy the same as the dimension of torque?` -> `True in SI dimensions: ...`
* `are the dimensions of energy and torque the same?` -> `True in SI dimensions: ...`
* `100 degrees celsius in fahrenheit` -> `100 degrees Celsius = 212 degrees Fahrenheit`
* `0 degrees fahrenheit in celsius` -> `0 degrees Fahrenheit = -160/9 (= -17.7778 rounded to 4 places) degrees Celsius`
* `express 25 celsius in kelvin` -> `25 degrees Celsius = 298.15 degrees Kelvin`
* `300 kelvin in celsius` -> `300 degrees Kelvin = 26.85 degrees Celsius`
* `3 metres in feet` -> `3 metres = 1250/127 (= 9.8425 rounded to 4 places) feet`
* `3 feet in metres` -> `3 feet = 0.9144 metres`
* `5 kilograms in grams` -> `5 kilograms = 5000 grams`
* `2 kilometres in metres` -> `2 kilometres = 2000 metres`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`does energy have the same dimensions as torque?`, `does force have the same dimensions as mass?`, `what is 100 c in fahrenheit?`, `convert 3 metres to feet`, `how many feet in 3 metres?`), and the out-of-scope wording `what is 0.5 as a fraction?` stays refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_wordings --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_wordings_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| same-dimensions-question | 4/4 | 4 | 0 | yes |
| temperature-wordings | 4/4 | 4 | 0 | yes |
| convert-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_wordings.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_wordings.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `bdef0d7057ed3ec52cbded32087231dd1cfc53883f61502b47d773e2c8aca05b`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or table: the SI7 layer comparison, the exact temperature definitions and the exact unit table. No label is guessed.
* **Extended-layer control.** The two same-dimensions answers that are True name the extended-layer plane-angle difference; a differing pair answers False.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **Out-of-scope control.** A wording outside the three readers, such as `what is 0.5 as a fraction?`, stays refused.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has answer the common ways a person asks: whether two quantities have the same dimensions, a bare temperature conversion and a bare unit conversion. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
