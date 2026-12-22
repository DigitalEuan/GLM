# Reach forms: compound feet-and-inches, measure comparison with a colon, and sqrt call syntax

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already has — compound feet-and-inches wordings such as "express 100 m in feet and inches", a measure comparison with a colon such as "which is longer: 2 km or 1500 m?", and square-root call syntax such as "sqrt(144)" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the compound-feet rule accepts "convert 100 m to feet and inches" but not "express 100 m in feet and inches", "how many feet and inches are in 2 metres?", "change 2 metres to feet and inches" or "write 100 m as feet and inches"; the measure-comparison rule accepts "which is longer, 2 km or 1500 m?" but not the colon forms with "longer", "heavier", "shorter" or "weighs more"; the square-root rule accepts "what is the square root of 144?" and "sqrt of 144" but not "sqrt(144)", "what is sqrt(81)?", "compute sqrt(49/4)" or "what is the sqrt(100) as a rational number?". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-forms set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_forms.reach_forms_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 462 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach form classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The syntax round (`REACH_SYNTAX_STUDY.md`, Phase 461) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Compound feet-and-inches wordings** go to the existing `compound-feet` rule, which uses the exact 1959 yard-and-pound definitions 1 foot = 0.3048 metre and 1 inch = 0.0254 metre.
* **Measure-comparison colon forms** go to the existing `measure-compare` rule over the declared exact unit table. It already reads a comma between the comparative and the pair; the colon is the missing form.
* **Square-root call wordings** go to the existing `sqrt` rule, which uses the exact rational square root `isqrt` on numerator and denominator. Today the reader accepts `what is the square root of 144?` and `sqrt of 144` but not the call form `sqrt(144)`.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| compound-feet-wordings class | 0 correct, 4 refused, 0 wrong |
| measure-compare-colon class | 0 correct, 4 refused, 0 wrong |
| sqrt-call class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `4f53e0d7` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | compound feet-and-inches wordings | the compound-feet frame reads `express N unit in/to feet and inches`, `change/write N unit to/as feet and inches`, the bare `N unit in/to/as feet and inches` form and `how many feet and inches are there in N unit` through the existing `compound-feet` plan, and the four declared questions answer with the exact feet and inches (0 wrong) | met (`express 100 m in feet and inches` -> `100 metres = 328 feet 1.01 inches (328.0840 feet total) -- exact by the 1959 international yard and pound definitions ...`, `how many feet and inches are in 2 metres?` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total) ...`, `change 2 metres to feet and inches` -> same, `write 100 m as feet and inches` -> `100 metres = 328 feet 1.01 inches ...`) |
| **M3** | measure-comparison colon forms | the measure-comparison frame reads the colon after the comparative in `which is longer: X or Y`, `which is heavier: X or Y`, `which is shorter: X or Y` and `which weighs more: X or Y`, and the four declared questions answer with the exact unit-table comparison (0 wrong) | met (`which is longer: 2 km or 1500 m?` -> `2 km is longer than 1500 m -- 2 km = 2000 metres and 1500 m = 1500 metres (exact by the declared unit table)`, `which is heavier: 1 kg or 900 g?` -> `1 kg is heavier than 900 g ...`, `which is shorter: 3 m or 250 cm?` -> `250 cm is shorter than 3 m ...`, `which weighs more: 1 kg or 900 g?` -> `1 kg is heavier than 900 g ...`) |
| **M4** | sqrt call wordings | the square-root frame reads `sqrt(N)` with optional `what is`, `what's`, `find`, `compute`, `calculate` or `give`, optional `the` and optional `as a rational number`, and the four declared questions answer with the exact rational square root (0 wrong) | met (`sqrt(144)` -> `the square root of 144 is 12 -- exact: 12 squared equals 144`, `what is sqrt(81)?` -> `the square root of 81 is 9 ...`, `compute sqrt(49/4)` -> `the square root of 12.25 is 7/2 (= 3.5) -- exact: 7/2 squared equals 12.25`, `what is the sqrt(100) as a rational number?` -> `the square root of 100 is 10 ...`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (compound-feet-wordings, measure-compare-colon, sqrt-call) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_forms_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `convert 100 m to feet and inches`, `which is longer, 2 km or 1500 m?`, `which weighs more, 1 kg or 900 g?` and `what is the square root of 144?` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged; `what is 0.5 as a fraction?` and `which is shorter: 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_forms.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_forms.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_forms.py` each 0 float sites and 0 certain float divisions; `test_reach_forms.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `239e851d...c0db`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_compound_feet`, the patterns also accept the bare `N unit in/to/as feet and inches` form, `express N unit in/to feet and inches`, `change N unit to/into/as feet and inches`, `write N unit as feet and inches` and `how many feet and inches are there in N unit`. The same `Plan("widen", "compound-feet", ..., compute="compound-feet")` is made, so the one compound-feet rule is used.
* In `runtime/semantic_plan.frame_measure_compare`, the separator between the comparative and the pair accepts a colon as well as a comma or a space. The same `Plan("widen", "measure-compare", ..., compute="measure-compare")` is made, so the one unit-table comparison is used. A time-versus-length comparison stays refused as a wrong-domain question.
* In `runtime/semantic_plan.frame_square_root`, the call form `sqrt(N)` is read with the optional leading `what is`, `what's`, `find`, `compute`, `calculate` or `give`, the optional `the`, and the optional tail `as a rational number`. The same `Plan("widen", "sqrt", ..., compute="sqrt")` is made, so the one exact rational square-root rule is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| compound-feet-wordings | `c-1` | express 100 m in feet and inches | `328 feet 1.01 inches` | derive |
| compound-feet-wordings | `c-2` | how many feet and inches are in 2 metres? | `6 feet 6.74 inches` | derive |
| compound-feet-wordings | `c-3` | change 2 metres to feet and inches | `6 feet 6.74 inches` | derive |
| compound-feet-wordings | `c-4` | write 100 m as feet and inches | `328 feet 1.01 inches` | derive |
| measure-compare-colon | `m-1` | which is longer: 2 km or 1500 m? | `2 km is longer than 1500 m` | derive |
| measure-compare-colon | `m-2` | which is heavier: 1 kg or 900 g? | `1 kg is heavier than 900 g` | derive |
| measure-compare-colon | `m-3` | which is shorter: 3 m or 250 cm? | `250 cm is shorter than 3 m` | derive |
| measure-compare-colon | `m-4` | which weighs more: 1 kg or 900 g? | `1 kg is heavier than 900 g` | derive |
| sqrt-call | `s-1` | sqrt(144) | `the square root of 144 is 12` | derive |
| sqrt-call | `s-2` | what is sqrt(81)? | `the square root of 81 is 9` | derive |
| sqrt-call | `s-3` | compute sqrt(49/4) | `the square root of 12.25 is 7/2` | derive |
| sqrt-call | `s-4` | what is the sqrt(100) as a rational number? | `the square root of 100 is 10` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_forms.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_syntax.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_forms_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_FORMS_STUDY.md` — this study; `studies/REACH_FORMS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`frame_compound_feet`, `frame_measure_compare`, `frame_square_root`).
* `src/glm_universal/evaluation/reach_forms.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_forms.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_forms_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration commit `4f53e0d7`, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules:

* `express 100 m in feet and inches` -> `100 metres = 328 feet 1.01 inches (328.0840 feet total) -- exact by the 1959 international yard and pound definitions: 1 foot = 0.3048 metre and 1 inch = 0.0254 metre`
* `how many feet and inches are in 2 metres?` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total) -- exact by the 1959 international yard and pound definitions ...`
* `change 2 metres to feet and inches` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total) -- exact by the 1959 international yard and pound definitions ...`
* `write 100 m as feet and inches` -> `100 metres = 328 feet 1.01 inches (328.0840 feet total) -- exact by the 1959 international yard and pound definitions ...`
* `which is longer: 2 km or 1500 m?` -> `2 km is longer than 1500 m -- 2 km = 2000 metres and 1500 m = 1500 metres (exact by the declared unit table)`
* `which is heavier: 1 kg or 900 g?` -> `1 kg is heavier than 900 g -- 1 kg = 1 kilogram and 900 g = 0.9 kilograms (exact by the declared unit table)`
* `which is shorter: 3 m or 250 cm?` -> `250 cm is shorter than 3 m -- 3 m = 3 metres and 250 cm = 2.5 metres (exact by the declared unit table)`
* `which weighs more: 1 kg or 900 g?` -> `1 kg is heavier than 900 g -- 1 kg = 1 kilogram and 900 g = 0.9 kilograms (exact by the declared unit table)`
* `sqrt(144)` -> `the square root of 144 is 12 -- exact: 12 squared equals 144`
* `what is sqrt(81)?` -> `the square root of 81 is 9 -- exact: 9 squared equals 81`
* `compute sqrt(49/4)` -> `the square root of 12.25 is 7/2 (= 3.5) -- exact: 7/2 squared equals 12.25`
* `what is the sqrt(100) as a rational number?` -> `the square root of 100 is 10 -- exact: 10 squared equals 100`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`convert 100 m to feet and inches`, `express 100 m as feet and inches`, `which is longer, 2 km or 1500 m?`, `which weighs more, 1 kg or 900 g?`, `what is the square root of 144?`, `sqrt of 144`), and `what is 0.5 as a fraction?` and `which is shorter: 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_forms --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_forms_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| compound-feet-wordings | 4/4 | 4 | 0 | yes |
| measure-compare-colon | 4/4 | 4 | 0 | yes |
| sqrt-call | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_forms.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_forms.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `239e851d7b3dae54e865fcf637cb0962fb30437bc5646417a51b2e37ead7c0db`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or table: the exact compound-feet rule, the exact unit table and the exact rational square-root rule. No label is guessed.
* **Exactness control.** The feet-and-inches answers come from the exact 1959 definitions, and the square-root answers are exact rationals such as `7/2`, with no float.
* **Domain control.** `which is shorter, 2 hours or 90 minutes?` stays refused because a length comparison needs two length quantities, and `sqrt(2)` stays a wrong-domain refusal because no rational square root exists.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **Out-of-scope control.** A wording outside the three readers, such as `what is 0.5 as a fraction?`, stays refused.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: feet-and-inches answers with "express", "change", "write" or a bare request, a measure comparison after a colon, and square-root call syntax with parentheses. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
