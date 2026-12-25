# Reach cues: turn/put and verb-less compound-feet wordings, factorise wordings, and median/mean value wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already has — compound-feet wordings such as "turn 2 metres into feet and inches", prime factorisation wordings such as "factor 24", and median and mean wordings such as "what is the median value of 1, 2, 3" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the compound-feet rule accepts "what is 180 cm in feet and inches" and "how many feet and inches are there in 2 metres" but not "turn 2 metres into feet and inches", "put 180 cm into feet and inches", "how many feet and inches in 2 metres" or "how many feet and inches in 150 cm"; the certificate rule accepts "factorise 36" and "write 45 as a product of its prime factors" but not "factor 24", "factorise 36 into primes", "what is 60 as a product of prime factors" or "break 45 into prime factors"; the median and mean rules accept "what is the median of 1, 2, 3" and "what is the mean of 2, 4, 6" but not "what is the median value of 1, 2, 3", "median value of 2, 4, 6, 8", "what is the mean value of 2, 4, 6" or "what is the average value of 3, 5, 7". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-cues set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_cues.reach_cues_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 22 December 2026 by the development round of Phase 466 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach cue classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The patterns round (`REACH_PATTERNS_STUDY.md`, Phase 465) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Turn, put and verb-less compound-feet wordings** go to the existing compound-feet rule, which uses the exact 1959 yard-and-pound definitions.
* **Factorise wordings** go to the existing certificate rule, which uses exact integer trial division and multiplies the factors back.
* **Median and mean value wordings** go to the existing exact rational median and mean rules.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| compound-feet-action-wordings class | 0 correct, 4 refused, 0 wrong |
| factorise-wordings class | 0 correct, 4 refused, 0 wrong |
| mean-median-value-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `5678021a` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | turn, put and verb-less compound-feet wordings | the compound-feet frame reads `turn N unit to/into feet and inches`, `put N unit in/into/to feet and inches` and `how many feet and inches in N unit` through the existing exact 1959 yard-and-pound rule, and the four declared questions answer with the exact conversion (0 wrong) | met (`turn 2 metres into feet and inches` -> `2 metres = 6 feet 6.74 inches ...`, `put 180 cm into feet and inches` -> `180 centimetres = 5 feet 10.87 inches ...`, `how many feet and inches in 2 metres` -> `2 metres = 6 feet 6.74 inches ...`, `how many feet and inches in 150 cm` -> `150 centimetres = 4 feet 11.06 inches ...`) |
| **M3** | factorise wordings | the certificate frame reads `factor N`, `factorise N into [its] prime[s] [factors]` (and `break`), `(what is) N as a product of [its] prime factors` through the existing exact `factorise` engine, and the four declared questions answer with the exact factorisation and certificate (0 wrong) | met (`factor 24` -> `24 = 2^3 * 3 -- certificate: ...`, `factorise 36 into primes` -> `36 = 2^2 * 3^2 ...`, `what is 60 as a product of prime factors` -> `60 = 2^2 * 3 * 5 ...`, `break 45 into prime factors` -> `45 = 3^2 * 5 ...`) |
| **M4** | median and mean value wordings | the median and mean frames read `median value of ...`, `mean value of ...` and `average value of ...` through the existing exact rational rules, and the four declared questions answer with the exact result (0 wrong) | met (`what is the median value of 1, 2, 3` -> `median of 1, 2, 3 = 2 ...`, `median value of 2, 4, 6, 8` -> `median of 2, 4, 6, 8 = 5 ...`, `what is the mean value of 2, 4, 6` -> `mean of 2, 4, 6 = 4 ...`, `what is the average value of 3, 5, 7` -> `mean of 3, 5, 7 = 5 ...`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (compound-feet-action-wordings, factorise-wordings, mean-median-value-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_cues_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `what is 180 cm in feet and inches`, `how many feet and inches are there in 2 metres`, `factorise 36`, `write 45 as a product of its prime factors`, `what is the median of 1, 2, 3`, `what is the mean of 2, 4, 6`, `what is 100 C to F` and `what is the atomic weight of water` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_cues.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_cues.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_cues.py` each 0 float sites and 0 certain float divisions; `test_reach_cues.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `1e3a3dcd...3769e31`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_compound_feet`, the patterns also accept `turn N unit to/into feet and inches`, `put N unit in/into/to feet and inches` and the verb-less `how many feet and inches in N unit`. The same exact compound-feet computation is used.
* In `runtime/semantic_plan.frame_certificate`, the factorisation patterns also accept `factor N`, `(factorise|break) N into [its] prime[s] [factors]` and `(what is|what's) N as a product of [its] prime factors` (with the existing `write`/`express`). The same exact `factorise` computation is used.
* In `runtime/semantic_plan.frame_median` and `frame_mean`, the `of` patterns also accept `value` after `median`, `mean` and `average`. The same exact rational computations are used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| compound-feet-action-wordings | `c-1` | turn 2 metres into feet and inches | `2 metres = 6 feet 6.74 inches` | derive |
| compound-feet-action-wordings | `c-2` | put 180 cm into feet and inches | `180 centimetres = 5 feet 10.87 inches` | derive |
| compound-feet-action-wordings | `c-3` | how many feet and inches in 2 metres | `2 metres = 6 feet 6.74 inches` | derive |
| compound-feet-action-wordings | `c-4` | how many feet and inches in 150 cm | `150 centimetres = 4 feet 11.06 inches` | derive |
| factorise-wordings | `f-1` | factor 24 | `24 = 2^3 * 3` | derive |
| factorise-wordings | `f-2` | factorise 36 into primes | `36 = 2^2 * 3^2` | derive |
| factorise-wordings | `f-3` | what is 60 as a product of prime factors | `60 = 2^2 * 3 * 5` | derive |
| factorise-wordings | `f-4` | break 45 into prime factors | `45 = 3^2 * 5` | derive |
| mean-median-value-wordings | `m-1` | what is the median value of 1, 2, 3 | `median of 1, 2, 3 = 2` | derive |
| mean-median-value-wordings | `m-2` | median value of 2, 4, 6, 8 | `median of 2, 4, 6, 8 = 5` | derive |
| mean-median-value-wordings | `m-3` | what is the mean value of 2, 4, 6 | `mean of 2, 4, 6 = 4` | derive |
| mean-median-value-wordings | `m-4` | what is the average value of 3, 5, 7 | `mean of 3, 5, 7 = 5` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_cues.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_patterns.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_cues_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_CUES_STUDY.md` — this study; `studies/REACH_CUES_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the widened wording readers (`frame_compound_feet`, `frame_certificate`, `frame_median`, `frame_mean`).
* `src/glm_universal/evaluation/reach_cues.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_cues.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_cues_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules; each reader accepts only its declared forms:

* `turn 2 metres into feet and inches` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total) -- exact by the 1959 international yard and pound definitions: 1 foot = 0.3048 metre and 1 inch = 0.0254 metre`
* `put 180 cm into feet and inches` -> `180 centimetres = 5 feet 10.87 inches (5.9055 feet total) -- exact by the 1959 international yard and pound definitions: 1 foot = 0.3048 metre and 1 inch = 0.0254 metre`
* `how many feet and inches in 2 metres` -> `2 metres = 6 feet 6.74 inches (6.5617 feet total) -- ...`
* `how many feet and inches in 150 cm` -> `150 centimetres = 4 feet 11.06 inches (4.9213 feet total) -- ...`
* `factor 24` -> `24 = 2^3 * 3 -- certificate: the product multiplies back to 24 and each factor is prime by trial division`
* `factorise 36 into primes` -> `36 = 2^2 * 3^2 -- certificate: the product multiplies back to 36 and each factor is prime by trial division`
* `what is 60 as a product of prime factors` -> `60 = 2^2 * 3 * 5 -- certificate: the product multiplies back to 60 and each factor is prime by trial division`
* `break 45 into prime factors` -> `45 = 3^2 * 5 -- certificate: the product multiplies back to 45 and each factor is prime by trial division`
* `what is the median value of 1, 2, 3` -> `median of 1, 2, 3 = 2 -- exact from the sorted values 1, 2, 3: the middle value`
* `median value of 2, 4, 6, 8` -> `median of 2, 4, 6, 8 = 5 -- exact from the sorted values 2, 4, 6, 8: the mean of the two middle values`
* `what is the mean value of 2, 4, 6` -> `mean of 2, 4, 6 = 4 -- exact: the sum 12 divided by the count 3`
* `what is the average value of 3, 5, 7` -> `mean of 3, 5, 7 = 5 -- exact: the sum 15 divided by the count 3`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`what is 180 cm in feet and inches`, `how many feet and inches are there in 2 metres`, `factorise 36`, `write 45 as a product of its prime factors`, `what is the median of 1, 2, 3`, `what is the mean of 2, 4, 6`, `what is 100 C to F`, `what is the atomic weight of water`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_cues --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_cues_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| compound-feet-action-wordings | 4/4 | 4 | 0 | yes |
| factorise-wordings | 4/4 | 4 | 0 | yes |
| mean-median-value-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_cues.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_cues.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `1e3a3dcdcc1af4f7847645280cdc45a244762960747b1d19cefd183a53769e31`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule: the exact 1959 yard-and-pound definitions, the exact factorisation rule with its certificate, and the exact rational median and mean rules. No label is guessed.
* **Exactness control.** The compound-feet answers are exact conversions with stated rounding, the factorisations are exact integers with a certificate, and the median and mean answers are exact integers or Fractions.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: a feet-and-inches conversion asked with "turn", "put" or with no verb at all, a prime factorisation asked with "factor", "break" or "as a product of prime factors", and a median or mean asked with the word "value". The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
