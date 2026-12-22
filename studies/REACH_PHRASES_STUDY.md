# Reach phrases: difference and quotient wordings, change/turn/write/put unit wordings, and relative atomic mass wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already has — arithmetic difference and quotient wordings such as "what is the difference of 10 and 4", unit conversion wordings such as "change 3 metres to feet", and relative atomic mass wordings such as "relative atomic mass of carbon-14" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the arithmetic rule accepts "subtract 4 from 10" and "divide 12 by 4" but not "what is the difference of 10 and 4", "the difference of 35 and 12", "what is the quotient of 12 and 4" or "compute the quotient of 24 by 6"; the convert rule accepts "convert 3 metres to feet" but not "change 3 metres to feet", "turn 3 feet into metres", "write 5 kilograms as grams" or "put 2 kilometres into metres"; the isotope frame accepts "what is the atomic mass of carbon-14?" but not "relative atomic mass of carbon-14", "what is the relative atomic mass of C-14", "relative atomic mass of carbon 14" or "what is the relative atomic mass of 14C". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-phrases set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_phrases.reach_phrases_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 464 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach phrase classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The terms round (`REACH_TERMS_STUDY.md`, Phase 463) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Difference and quotient wordings** go to the existing `arith` rule, which uses exact Fractions for subtraction and division.
* **Change, turn, write and put unit wordings** go to the existing `convert` rule over the declared exact unit table.
* **Relative atomic mass wordings** go to the existing `isotope-mass` rule, which derives the nuclide mass from the AME2020 mass excess and CODATA 2018.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| arith-wordings class | 0 correct, 4 refused, 0 wrong |
| convert-change-wordings class | 0 correct, 4 refused, 0 wrong |
| isotope-mass-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `a5635cc3` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | difference and quotient wordings | the arithmetic frame reads `(the )?difference of N and M` as N - M and `(the )?quotient of N and/by M` as N / M with the existing leading `what is`, `what's`, `compute`, `calculate`, `evaluate` and `work out`, through the existing `arith` plan, and the four declared questions answer with the exact result (0 wrong) | met (`what is the difference of 10 and 4` -> `10 - 4 = 6`, `the difference of 35 and 12` -> `35 - 12 = 23`, `what is the quotient of 12 and 4` -> `12 / 4 = 3`, `compute the quotient of 24 by 6` -> `24 / 6 = 4`) |
| **M3** | change, turn, write and put unit wordings | the convert frame reads `change N unit to/into unit`, `turn N unit to/into unit`, `write N unit as unit` and `put N unit in/into/to unit` through the existing `convert` plan over the declared exact unit table, and the four declared questions answer with the exact conversion (0 wrong) | met (`change 3 metres to feet` -> `3 metres = 1250/127 (= 9.8425 rounded to 4 places) feet -- 1 metre = 1 metre (the SI base unit) and 1 foot = 0.3048 metre (exact by the 1959 international yard and pound agreement)`, `turn 3 feet into metres` -> `3 feet = 0.9144 metres ...`, `write 5 kilograms as grams` -> `5 kilograms = 5000 grams ...`, `put 2 kilometres into metres` -> `2 kilometres = 2000 metres ...`) |
| **M4** | relative atomic mass wordings | the isotope frame reads the bare and prefixed `relative atomic mass of NUCLIDE` wordings with optional `what is`, `what's`, `give`, `find`, `state`, `tell me` and optional `the`, and the four declared questions answer with the exact derived nuclide mass (0 wrong) | met (`relative atomic mass of carbon-14`, `what is the relative atomic mass of C-14`, `relative atomic mass of carbon 14` and `what is the relative atomic mass of 14C` each -> `atomic mass of 14C = 14.003242 u -- derived from the AME2020 mass excess 3019.89328 keV and CODATA 2018: ...`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (arith-wordings, convert-change-wordings, isotope-mass-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_phrases_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `subtract 4 from 10`, `divide 12 by 4`, `convert 3 metres to feet`, `what is the atomic mass of carbon-14?` and `what is the atomic weight of water` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_phrases.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_phrases.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_phrases.py` each 0 float sites and 0 certain float divisions; `test_reach_phrases.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `6af33406...4f316f`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_arithmetic`, the patterns also accept `(the )?difference of N and M` (N - M) and `(the )?quotient of N and/by M` (N / M), with the existing leading words. The same exact `arith` computation is used.
* In `runtime/semantic_plan.frame_convert`, the patterns also accept `change N unit to/into unit`, `turn N unit to/into unit`, `write N unit as unit` and `put N unit in/into/to unit`. The same `convert` computation over the declared exact unit table is used.
* In `runtime/semantic_plan.frame_isotope`, the atomic mass pattern also accepts `relative atomic mass` and makes the leading words and `the` optional. The same `isotope-mass` computation and its AME2020 and CODATA 2018 derivation are used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| arith-wordings | `a-1` | what is the difference of 10 and 4 | `10 - 4 = 6` | derive |
| arith-wordings | `a-2` | the difference of 35 and 12 | `35 - 12 = 23` | derive |
| arith-wordings | `a-3` | what is the quotient of 12 and 4 | `12 / 4 = 3` | derive |
| arith-wordings | `a-4` | compute the quotient of 24 by 6 | `24 / 6 = 4` | derive |
| convert-change-wordings | `c-1` | change 3 metres to feet | `3 metres = 1250/127` | derive |
| convert-change-wordings | `c-2` | turn 3 feet into metres | `3 feet = 0.9144 metres` | derive |
| convert-change-wordings | `c-3` | write 5 kilograms as grams | `5 kilograms = 5000 grams` | derive |
| convert-change-wordings | `c-4` | put 2 kilometres into metres | `2 kilometres = 2000 metres` | derive |
| isotope-mass-wordings | `i-1` | relative atomic mass of carbon-14 | `atomic mass of 14c = 14.003242 u` | derive |
| isotope-mass-wordings | `i-2` | what is the relative atomic mass of C-14 | `atomic mass of 14c = 14.003242 u` | derive |
| isotope-mass-wordings | `i-3` | relative atomic mass of carbon 14 | `atomic mass of 14c = 14.003242 u` | derive |
| isotope-mass-wordings | `i-4` | what is the relative atomic mass of 14C | `atomic mass of 14c = 14.003242 u` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_phrases.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_terms.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_phrases_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_PHRASES_STUDY.md` — this study; `studies/REACH_PHRASES_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`frame_arithmetic`, `frame_convert`, `frame_isotope`).
* `src/glm_universal/evaluation/reach_phrases.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_phrases.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_phrases_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration commit `a5635cc3`, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules:

* `what is the difference of 10 and 4` -> `10 - 4 = 6`
* `the difference of 35 and 12` -> `35 - 12 = 23`
* `what is the quotient of 12 and 4` -> `12 / 4 = 3`
* `compute the quotient of 24 by 6` -> `24 / 6 = 4`
* `change 3 metres to feet` -> `3 metres = 1250/127 (= 9.8425 rounded to 4 places) feet -- 1 metre = 1 metre (the SI base unit) and 1 foot = 0.3048 metre (exact by the 1959 international yard and pound agreement)`
* `turn 3 feet into metres` -> `3 feet = 0.9144 metres -- 1 foot = 0.3048 metre (exact by the 1959 international yard and pound agreement) and 1 metre = 1 metre (the SI base unit)`
* `write 5 kilograms as grams` -> `5 kilograms = 5000 grams -- 1 kilogram = 1 kilogram (the SI base unit) and 1 gram = 0.001 kilogram (exact by the SI prefix definitions)`
* `put 2 kilometres into metres` -> `2 kilometres = 2000 metres -- 1 kilometre = 1000 metre (exact by the SI prefix definitions) and 1 metre = 1 metre (the SI base unit)`
* `relative atomic mass of carbon-14` -> `atomic mass of 14C = 14.003242 u -- derived from the AME2020 mass excess 3019.89328 keV and CODATA 2018: 1 u c^2 = 931.49410242 MeV ...`
* `what is the relative atomic mass of C-14` -> same
* `relative atomic mass of carbon 14` -> same
* `what is the relative atomic mass of 14C` -> same

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`subtract 4 from 10`, `12 minus 4`, `12 divided by 4`, `the sum of 2 and 3`, `multiply 6 by 7`, `convert 3 metres to feet`, `convert 3 feet to metres`, `what is the atomic mass of carbon-14?`, `what is the atomic weight of carbon-14?`, `what is the atomic weight of water`, `what is the half-life of 14C?`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_phrases --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_phrases_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| arith-wordings | 4/4 | 4 | 0 | yes |
| convert-change-wordings | 4/4 | 4 | 0 | yes |
| isotope-mass-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_phrases.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_phrases.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `6af33406da610ceb22988f6fa03c8feca140c40370afb1d3f6a0c9e0764f316f`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or table: the exact Fraction arithmetic rule, the declared unit table and the AME2020 and CODATA 2018 nuclide mass derivation. No label is guessed.
* **Exactness control.** The difference and quotient answers are exact integers or Fractions, the unit answers are exact rationals such as `1250/127`, and the nuclide mass is exact as derived.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: a difference or a quotient asked with the words "difference of" or "quotient of", a unit conversion with "change", "turn", "write" or "put", and a relative atomic mass question with a compact nuclide name with or without "what is". The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
