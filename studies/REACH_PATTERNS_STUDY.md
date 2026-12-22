# Reach patterns: bare temperature to-wordings, bare gcd and lcm wordings, and comparison arithmetic wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already has — temperature wordings such as "what is 100 C to F", gcd and lcm wordings such as "gcd 12 and 18", and comparison arithmetic wordings such as "what is 10 less than 17" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the temperature rule accepts the bare "100 C to F" and "what is 100 C in F" but not "what is 100 C to F", "what's 0 C to K", "what is 212 F to C" or "what is 300 K to C"; the gcd-lcm rule accepts "gcd of 12 and 18" and "gcd(12, 18)" but not "gcd 12 and 18", "lcm 4 and 6", "find gcd 12 and 18" or "greatest common divisor 12 and 18"; the arithmetic rule accepts "what is 17 - 10" and "subtract 4 from 10" but not "what is 10 less than 17", "what is 5 more than 12", "what is 3 added to 4" or "what is 10 decreased by 3". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-patterns set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_patterns.reach_patterns_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 465 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach pattern classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The phrases round (`REACH_PHRASES_STUDY.md`, Phase 464) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Bare temperature to-wordings** go to the existing temperature rule, which uses the exact scale definitions `F = 9/5 C + 32` and `K = C + 273.15`.
* **Bare gcd and lcm wordings** go to the existing exact integer rule over Fractions.
* **Comparison arithmetic wordings** go to the existing `arith` rule, which uses exact Fractions for addition and subtraction.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| temperature-to-wordings class | 0 correct, 4 refused, 0 wrong |
| gcd-bare-wordings class | 0 correct, 4 refused, 0 wrong |
| arith-comparison-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `a6d86ca1` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | bare temperature to-wordings | the temperature frame reads `(what is|what's) N scale to scale` through the existing exact temperature rule, and the four declared questions answer with the exact conversion (0 wrong) | met (`what is 100 C to F` -> `100 degrees Celsius = 212 degrees Fahrenheit ...`, `what's 0 C to K` -> `0 degrees Celsius = 273.15 degrees Kelvin ...`, `what is 212 F to C` -> `212 degrees Fahrenheit = 100 degrees Celsius ...`, `what is 300 K to C` -> `300 degrees Kelvin = 26.85 degrees Celsius ...`) |
| **M3** | bare gcd and lcm wordings | the gcd-lcm frame reads `[(what is|find) ]FUNCTION N and M` with the existing function words through the existing exact integer rules, and the four declared questions answer with the exact result (0 wrong) | met (`gcd 12 and 18` -> `gcd(12, 18) = 6`, `lcm 4 and 6` -> `lcm(4, 6) = 12`, `find gcd 12 and 18` -> `gcd(12, 18) = 6`, `greatest common divisor 12 and 18` -> `gcd(12, 18) = 6`) |
| **M4** | comparison arithmetic wordings | the arithmetic frame reads `N less than M` as M - N, `N more than M` as M + N, `N added to M` as M + N and `N decreased by M` as N - M with the existing leading `what is`, `what's`, `compute`, `calculate`, `evaluate` and `work out`, through the existing `arith` plan, and the four declared questions answer with the exact result (0 wrong) | met (`what is 10 less than 17` -> `17 - 10 = 7`, `what is 5 more than 12` -> `12 + 5 = 17`, `what is 3 added to 4` -> `4 + 3 = 7`, `what is 10 decreased by 3` -> `10 - 3 = 7`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (temperature-to-wordings, gcd-bare-wordings, arith-comparison-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_patterns_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `100 C to F`, `gcd of 12 and 18`, `gcd(12, 18)`, `what is 17 - 10`, `what is 100 C in F` and `what is the atomic weight of water` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_patterns.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_patterns.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_patterns.py` each 0 float sites and 0 certain float divisions; `test_reach_patterns.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `0c1230c9...bf4449`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_temperature`, the bare `N scale to scale` pattern also accepts the leading `what is` and `what's`. The same exact temperature computation is used.
* In `runtime/semantic_plan.frame_gcd_lcm`, the function-name patterns also accept a bare function name before the numbers, with optional `what is`, `what's`, `compute`, `calculate`, `find` and `the`, so `gcd 12 and 18` and `greatest common divisor 12 and 18` are read. The same exact integer computations are used.
* In `runtime/semantic_plan.frame_arithmetic`, the body patterns also accept `N less than M` (M - N), `N more than M` (M + N), `N added to M` (M + N) and `N decreased by M` (N - M). The same exact `arith` computation is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| temperature-to-wordings | `t-1` | what is 100 C to F | `100 degrees celsius = 212 degrees fahrenheit` | derive |
| temperature-to-wordings | `t-2` | what's 0 C to K | `0 degrees celsius = 273.15 degrees kelvin` | derive |
| temperature-to-wordings | `t-3` | what is 212 F to C | `212 degrees fahrenheit = 100 degrees celsius` | derive |
| temperature-to-wordings | `t-4` | what is 300 K to C | `300 degrees kelvin = 26.85 degrees celsius` | derive |
| gcd-bare-wordings | `g-1` | gcd 12 and 18 | `gcd(12, 18) = 6` | derive |
| gcd-bare-wordings | `g-2` | lcm 4 and 6 | `lcm(4, 6) = 12` | derive |
| gcd-bare-wordings | `g-3` | find gcd 12 and 18 | `gcd(12, 18) = 6` | derive |
| gcd-bare-wordings | `g-4` | greatest common divisor 12 and 18 | `gcd(12, 18) = 6` | derive |
| arith-comparison-wordings | `a-1` | what is 10 less than 17 | `17 - 10 = 7` | derive |
| arith-comparison-wordings | `a-2` | what is 5 more than 12 | `12 + 5 = 17` | derive |
| arith-comparison-wordings | `a-3` | what is 3 added to 4 | `4 + 3 = 7` | derive |
| arith-comparison-wordings | `a-4` | what is 10 decreased by 3 | `10 - 3 = 7` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_patterns.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_phrases.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_patterns_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_PATTERNS_STUDY.md` — this study; `studies/REACH_PATTERNS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`frame_temperature`, `frame_gcd_lcm`, `frame_arithmetic`).
* `src/glm_universal/evaluation/reach_patterns.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_patterns.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_patterns_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules:

* `what is 100 C to F` -> `100 degrees Celsius = 212 degrees Fahrenheit -- exact from F = 9/5 C + 32 and K = C + 273.15 (by definition)`
* `what's 0 C to K` -> `0 degrees Celsius = 273.15 degrees Kelvin -- exact from F = 9/5 C + 32 and K = C + 273.15 (by definition)`
* `what is 212 F to C` -> `212 degrees Fahrenheit = 100 degrees Celsius -- exact from F = 9/5 C + 32 and K = C + 273.15 (by definition)`
* `what is 300 K to C` -> `300 degrees Kelvin = 26.85 degrees Celsius -- exact from F = 9/5 C + 32 and K = C + 273.15 (by definition)`
* `gcd 12 and 18` -> `gcd(12, 18) = 6`
* `lcm 4 and 6` -> `lcm(4, 6) = 12`
* `find gcd 12 and 18` -> `gcd(12, 18) = 6`
* `greatest common divisor 12 and 18` -> `gcd(12, 18) = 6`
* `what is 10 less than 17` -> `17 - 10 = 7`
* `what is 5 more than 12` -> `12 + 5 = 17`
* `what is 3 added to 4` -> `4 + 3 = 7`
* `what is 10 decreased by 3` -> `10 - 3 = 7`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`100 C to F`, `what is 100 C in F`, `gcd of 12 and 18`, `gcd(12, 18)`, `what is 17 - 10`, `subtract 4 from 10`, `12 minus 4`, `12 divided by 4`, `the sum of 2 and 3`, `multiply 6 by 7`, `what is the difference of 10 and 4`, `what is the atomic mass of carbon-14?`, `what is the atomic weight of water`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_patterns --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_patterns_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| temperature-to-wordings | 4/4 | 4 | 0 | yes |
| gcd-bare-wordings | 4/4 | 4 | 0 | yes |
| arith-comparison-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_patterns.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_patterns.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `0c1230c9a636465861838c568e38cc3c556d4d66307306328f4272d829bf4449`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule: the exact temperature scale definitions, the exact integer gcd and lcm rules and the exact Fraction arithmetic rule. No label is guessed.
* **Exactness control.** The temperature answers are exact decimals from the definitions, the gcd and lcm answers are exact integers, and the arithmetic answers are exact integers or Fractions.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: a temperature question with "what is" and a bare `to`, a gcd or lcm asked with the function word and no "of", and an arithmetic comparison asked with "less than", "more than", "added to" or "decreased by". The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
