# Reach words: square-root for and bare wordings, relative atomic mass wordings, and prime factorisation for-wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules and register values it already holds — square-root questions with "for" or a bare number such as "what is the square root for 144", "square root 196" and "sqrt 169", relative atomic mass questions such as "what is the relative atomic mass of carbon", and prime factorisation questions with "for" such as "what is the prime factorisation for 24" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three existing exact rules and register rows answer every case and no new arithmetic is added. The readers accept only some forms: the square-root rule accepts "what is the square root of 144", "square root of 144", "sqrt(144)" and "what is sqrt(81)?" but not "what is the square root for 144", "square root for 169", "square root 196" or "sqrt 169"; the field rule accepts "what is the atomic weight of carbon" and "what is the standard atomic weight of carbon" but not "what is the relative atomic mass of carbon", "relative atomic mass of gold", "what is the relative atomic mass for oxygen" or "relative atomic mass for gold"; the certificate rule accepts "prime factorisation of 24" and "factorise 24" but not "what is the prime factorisation for 24", "prime factorisation for 36", "what is the prime factorization for 36" or "prime factorization for 24". The round widens the three readers and the synonym table, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 reads 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers became 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-words set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_words.reach_words_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 22 December 2026 by the development round of Phase 468 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach word classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The vocabulary round (`REACH_VOCAB_STUDY.md`, Phase 467) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Square-root for and bare wordings** go to the existing `sqrt` rule, which uses the exact rational square-root engine (the answer states the exact square).
* **Relative atomic mass wordings** go to the existing field surface, which reads the element register rows the tree already holds with their source. Relative atomic mass is the declared chemistry name for the same element standard atomic weight the `atomic_weight_u` field holds; isotope questions such as "relative atomic mass of carbon-14" stay with the isotope frame.
* **Prime factorisation for-wordings** go to the existing certificate frame, which uses exact trial division and certifies the product and the primality of each factor.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| sqrt-for-wordings class | 0 correct, 4 refused, 0 wrong |
| relative-atomic-mass-wordings class | 0 correct, 4 refused, 0 wrong |
| factorisation-for-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues, reach-vocab and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12; reach-cues 12/12; reach-vocab 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `a23b559b` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | square-root for and bare wordings | the square-root frame reads `for` and the bare number after `square root` and `sqrt` (`what is the square root for 144`, `square root for 169`, `square root 196`, `sqrt 169`) through the existing exact `sqrt` rule, and the four declared questions answer with the exact result (0 wrong) | met (`what is the square root for 144` -> `the square root of 144 is 12`, `square root for 169` -> `the square root of 169 is 13`, `square root 196` -> `the square root of 196 is 14`, `sqrt 169` -> `the square root of 169 is 13`, each with `-- exact: N squared equals M`) |
| **M3** | relative atomic mass wordings | the field synonym table maps `relative atomic mass` to the existing held `atomic_weight_u` field of the element register, and the four declared questions answer with the held value and its source (0 wrong) | met (`what is the relative atomic mass of carbon` -> `atomic_weight_u of C = 12011/1000 (= 12.011) -- from the element table (source) ...`, `relative atomic mass of gold` -> `atomic_weight_u of Au = 19696657/100000 (= 196.96657) ...`, `what is the relative atomic mass for oxygen` -> `atomic_weight_u of O = 15999/1000 (= 15.999) ...`, `relative atomic mass for gold` -> `atomic_weight_u of Au = 19696657/100000 ...`) |
| **M4** | prime factorisation for-wordings | the certificate frame reads `prime factorisation for N` (both spellings, wrapped or bare) through the existing exact trial-division certificate, and the four declared questions answer with the exact factorisation (0 wrong) | met (`what is the prime factorisation for 24` -> `24 = 2^3 * 3 -- certificate ...`, `prime factorisation for 36` -> `36 = 2^2 * 3^2 ...`, `what is the prime factorization for 36` -> `36 = 2^2 * 3^2 ...`, `prime factorization for 24` -> `24 = 2^3 * 3 ...`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (sqrt-for-wordings, relative-atomic-mass-wordings, factorisation-for-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 8 / table 4; the stored report carries the day 2026-12-22 | met (`_derived/reach_words_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 8 / table 4) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `what is the square root of 144`, `sqrt(144)`, `what is the atomic weight of carbon`, `what is the standard atomic weight of carbon`, `what is the atomic weight of water`, `what is the relative atomic mass of carbon-14`, `prime factorisation of 24`, `factorise 36` and `factor 24` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged through the router, including the carbon-14 isotope answer `atomic mass of 14C = 14.003242 u`; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_words.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_words.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_words.py` each 0 float sites and 0 certain float divisions; `test_reach_words.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `32bcfab0...a41043`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three readers with these forms.

* In `runtime/semantic_plan.frame_square_root`, the square-root pattern accepts `for` between the function words and the number, and a bare number follows `square root` or `sqrt` with an optional question prefix: `what is the square root for 144`, `square root for 169`, `square root 196`, `sqrt 169`. The same exact `sqrt` computation is used.
* In `runtime/semantic_plan.FIELD_SYNONYMS`, the phrase `relative atomic mass` maps to the existing field `atomic_weight_u`. The same element register row is read with its source. A nuclide name with a mass number (such as `carbon-14`) stays with the isotope frame.
* In `runtime/semantic_plan.frame_certificate`, the prime factorisation pattern accepts `for` as well as `of` (`prime factorisation for N`, both British and American spellings, with or without a question prefix). The same exact trial-division certificate is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| sqrt-for-wordings | `s-1` | what is the square root for 144 | `the square root of 144 is 12` | derive |
| sqrt-for-wordings | `s-2` | square root for 169 | `the square root of 169 is 13` | derive |
| sqrt-for-wordings | `s-3` | square root 196 | `the square root of 196 is 14` | derive |
| sqrt-for-wordings | `s-4` | sqrt 169 | `the square root of 169 is 13` | derive |
| relative-atomic-mass-wordings | `r-1` | what is the relative atomic mass of carbon | `atomic_weight_u of C = 12011/1000` | table |
| relative-atomic-mass-wordings | `r-2` | relative atomic mass of gold | `atomic_weight_u of Au = 19696657/100000` | table |
| relative-atomic-mass-wordings | `r-3` | what is the relative atomic mass for oxygen | `atomic_weight_u of O = 15999/1000` | table |
| relative-atomic-mass-wordings | `r-4` | relative atomic mass for gold | `atomic_weight_u of Au = 19696657/100000` | table |
| factorisation-for-wordings | `f-1` | what is the prime factorisation for 24 | `24 = 2^3 * 3` | derive |
| factorisation-for-wordings | `f-2` | prime factorisation for 36 | `36 = 2^2 * 3^2` | derive |
| factorisation-for-wordings | `f-3` | what is the prime factorization for 36 | `36 = 2^2 * 3^2` | derive |
| factorisation-for-wordings | `f-4` | prime factorization for 24 | `24 = 2^3 * 3` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 8 / table 4**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_words.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_vocab.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_words_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording and synonyms in three readers, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_WORDS_STUDY.md` — this study; `studies/REACH_WORDS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the widened readers (`frame_square_root`, `FIELD_SYNONYMS`, `frame_certificate`).
* `src/glm_universal/evaluation/reach_words.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_words.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_words_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules and register values:

* `what is the square root for 144` -> `the square root of 144 is 12 -- exact: 12 squared equals 144`
* `square root for 169` -> `the square root of 169 is 13 -- exact: 13 squared equals 169`
* `square root 196` -> `the square root of 196 is 14 -- exact: 14 squared equals 196`
* `sqrt 169` -> `the square root of 169 is 13 -- exact: 13 squared equals 169`
* `what is the relative atomic mass of carbon` -> `atomic_weight_u of C = 12011/1000 (= 12.011) -- from the element table (source), read as it is held; nothing on this path computes it`
* `relative atomic mass of gold` -> `atomic_weight_u of Au = 19696657/100000 (= 196.96657) -- from the element table (source), read as it is held; nothing on this path computes it`
* `what is the relative atomic mass for oxygen` -> `atomic_weight_u of O = 15999/1000 (= 15.999) -- from the element table (source), read as it is held; nothing on this path computes it`
* `relative atomic mass for gold` -> `atomic_weight_u of Au = 19696657/100000 (= 196.96657) -- from the element table (source), read as it is held; nothing on this path computes it`
* `what is the prime factorisation for 24` -> `24 = 2^3 * 3 -- certificate: the product multiplies back to 24 and each factor is prime by trial division`
* `prime factorisation for 36` -> `36 = 2^2 * 3^2 -- certificate: the product multiplies back to 36 and each factor is prime by trial division`
* `what is the prime factorization for 36` -> `36 = 2^2 * 3^2 -- certificate: the product multiplies back to 36 and each factor is prime by trial division`
* `prime factorization for 24` -> `24 = 2^3 * 3 -- certificate: the product multiplies back to 24 and each factor is prime by trial division`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`what is the square root of 144`, `sqrt(144)`, `what is the atomic weight of carbon`, `what is the standard atomic weight of carbon`, `what is the atomic weight of water`, `what is the relative atomic mass of carbon-14`, `prime factorisation of 24`, `factorise 36`, `factor 24`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_words --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_words_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 8, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| sqrt-for-wordings | 4/4 | 4 | 0 | yes |
| relative-atomic-mass-wordings | 4/4 | 0 | 4 | yes |
| factorisation-for-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 8 / table 4. The 12 refused answers became 12 correct answers and the old wordings did not move.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_words.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_words.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `32bcfab0b2287a3de3f1a49ad36ae1545d3d4695c601bca2d3cc00f773a41043`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues, reach-vocab and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or a held register row: the exact rational square-root rule that states the exact square, the element register's standard atomic weight row with its source, and the exact trial-division factorisation certificate. No label is guessed.
* **Exactness control.** The square-root and factorisation answers are exact integers and prime powers, and the element answers carry their held rational value and source.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused. A nuclide question with a mass number keeps its isotope answer.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It turns exact work the repository already holds into usable vocabulary: a square root asked with "for" or with only the words and the number (`square root 196`, `sqrt 169`), the chemistry name "relative atomic mass" for the element register's standard atomic weight (with the isotope frames for named nuclides untouched), and a prime factorisation asked with "for" in either spelling now reach the exact square-root rule, the held element row with its source, and the exact trial-division certificate. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; a probe of further common wordings still shows refused forms on existing rules (median and mean with "for", gcd and lcm with "for", arithmetic "take away", "total of" and "increase by", isotope and plain factorisation "for" forms), so further reach classes remain worthwhile. Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
