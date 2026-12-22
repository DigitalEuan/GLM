# Bezout reach: coefficient, identity and extended-Euclidean wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read more Bezout coefficient, Bezout identity and extended-Euclidean wordings through its existing exact certificate engine, with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes: the existing exact engine answers Bezout coefficient and Bezout identity questions for two numbers and states the answer with its certificate. It reads only the bare `bezout coefficients/identity of|for a and b` forms. The round accepts the question wrapper (what is, what are, find, give, state, write) and the extended-Euclidean coefficient and identity wording in the frame, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 reads 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 2 correct, 10 refused, 0 wrong). The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-bezout set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 2 correct and 10 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_bezout.reach_bezout_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 459 (directives D7 and D13; owner direction D-021, D-022 and D-024): the Bezout reach wordings are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The previous reach round (`REACH_MORE_STUDY.md`, Phase 457) left the next open task as further reach classes only where a computed or sourced answer exists, starting with Bezout coefficient and Bezout identity wordings. The stale plan-search tests are green after `STALE_PLAN_SEARCH_STUDY.md` (Phase 458).

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Bezout coefficients** are computed by the existing exact certificate engine `_cert.bezout`; the combination evaluates to the gcd and the gcd divides both inputs, and the answer states that certificate.
* **A Bezout identity** is the same exact computation and the same answer (`gcd(a, b) = g = a*x + b*y`).
* **Extended-Euclidean coefficients** are the same object as the Bezout coefficients; the wording is a common name for the coefficients the extended Euclidean algorithm returns. It goes to the same `bezout` plan and the same certificate. The word "algorithm" alone is not read, because a method question is not a number question.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| bezout-coefficients class | 1 correct, 3 refused, 0 wrong |
| bezout-identity class | 1 correct, 3 refused, 0 wrong |
| extended-euclidean class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 2 correct, 10 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **L1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `f83f6ca3` before any code edit; baseline 2 correct, 10 refused, 0 wrong) |
| **L2** | Bezout coefficient and identity wrappings | the certificate frame reads the wrapped `bezout coefficients` and `bezout identity` wordings through the existing `bezout` certificate engine, and every one answers with the exact combination (0 wrong) | met (`what are the bezout coefficients of 12 and 18?` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1`, `find the bezout coefficients of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2)`, `give the bezout coefficients for 24 and 36` -> `gcd(24, 36) = 12 = 24*(-1) + 36*1`, `what is the bezout identity of 7 and 0?` -> `gcd(7, 0) = 7 = 7*1 + 0*0`, `state the bezout identity of 24 and 36` -> `12 = 24*(-1) + 36*1`, `write the bezout identity of 12 and 18` -> `6 = 12*(-1) + 18*1`, each with the certificate) |
| **L3** | extended-Euclidean wordings | the certificate frame reads the `extended euclidean` and `extended euclid` coefficient and identity wordings through the same `bezout` engine, and every one answers with the exact combination (0 wrong) | met (`the extended euclidean coefficients of 12 and 18` -> `6 = 12*(-1) + 18*1`, `find the extended euclid coefficients of 35 and 15` -> `5 = 35*1 + 15*(-2)`, `what are the extended euclidean coefficients of 24 and 36?` -> `12 = 24*(-1) + 36*1`, `give the extended euclid identity of 270 and 192` -> `6 = 270*5 + 192*(-7)`, each with the certificate; the method question `the extended euclidean algorithm of 12 and 18` is refused) |
| **L4** | three classes with paraphrases | the 12-question set in 3 classes (bezout-coefficients, bezout-identity, extended-euclidean) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (stored `_derived/reach_bezout_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **L5** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the old `the bezout coefficients of 12 and 18`, `bezout coefficients of 0 and 0` and linear-equation answers do not move; `the extended gcd of 12 and 18` still answers as plain gcd `6`; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans canonical and 24 paraphrased; old bare Bezout answers unchanged; `the extended gcd of 12 and 18` still `gcd(12, 18) = 6` as plan `gcd`; no label file edited) |
| **L6** | exactness | every changed module (`semantic_plan.py`, `evaluation/reach_bezout.py`) has 0 float sites and 0 certain float divisions; no float is introduced on a changed path | met (`semantic_plan.py` and `evaluation/reach_bezout.py` each 0 float sites and 0 certain float divisions) |
| **L7** | focused checks | the new `test_reach_bezout.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`test_reach_bezout.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `9376ccc4...5fc0`; all five document checks pass; no held check ran and no Lean claim is made) |
| **L8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wordings

* In `runtime/semantic_plan.frame_certificate`, the Bezout branch accepts an optional leading question wrapper (`what is`, `what's`, `what are`, `find`, `give`, `state`, `write`, `express`, `show`) and the optional `the`, on the existing `bezout (coefficients|identity) (of|for) <a> and <b>` form, and on the `extended euclid(?:ean)? (coefficients|identity) (of|for) <a> and <b>` form.
* The matched numbers go to the existing `Plan("certificate", "compute", ..., compute="bezout", args=(a, b))`, so `_compute_bezout` and `_cert.bezout` stay the one computation and one certificate (D21). No new arithmetic and no new table are added.
* The bare forms keep their answers, and `the extended gcd of <a> and <b>` keeps its plain gcd answer `6` because the gcd frame owns it; the new pattern does not read `extended gcd`.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| bezout-coefficients | `bz-coef-1` | what are the bezout coefficients of 12 and 18? | `6 = 12*(-1) + 18*1` | derive |
| bezout-coefficients | `bz-coef-2` | find the bezout coefficients of 35 and 15 | `5 = 35*1 + 15*(-2)` | derive |
| bezout-coefficients | `bz-coef-3` | give the bezout coefficients for 24 and 36 | `12 = 24*(-1) + 36*1` | derive |
| bezout-coefficients | `bz-coef-4` | bezout coefficients of 270 and 192 | `6 = 270*5 + 192*(-7)` | derive |
| bezout-identity | `bz-id-1` | what is the bezout identity of 7 and 0? | `7 = 7*1 + 0*0` | derive |
| bezout-identity | `bz-id-2` | state the bezout identity of 24 and 36 | `12 = 24*(-1) + 36*1` | derive |
| bezout-identity | `bz-id-3` | write the bezout identity of 12 and 18 | `6 = 12*(-1) + 18*1` | derive |
| bezout-identity | `bz-id-4` | the bezout identity of 35 and 15 | `5 = 35*1 + 15*(-2)` | derive |
| extended-euclidean | `bz-ext-1` | the extended euclidean coefficients of 12 and 18 | `6 = 12*(-1) + 18*1` | derive |
| extended-euclidean | `bz-ext-2` | find the extended euclid coefficients of 35 and 15 | `5 = 35*1 + 15*(-2)` | derive |
| extended-euclidean | `bz-ext-3` | what are the extended euclidean coefficients of 24 and 36? | `12 = 24*(-1) + 36*1` | derive |
| extended-euclidean | `bz-ext-4` | give the extended euclid identity of 270 and 192 | `6 = 270*5 + 192*(-7)` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_bezout.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_more.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_bezout_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reach-gaps, reach-more and scored-set reports are not re-taken unless a changed answer affects them; the change is additive wording in the certificate frame, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/BEZOUT_REACH_STUDY.md` — this study; `studies/BEZOUT_REACH_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the Bezout and extended-Euclidean wording reader in `frame_certificate`.
* `src/glm_universal/evaluation/reach_bezout.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_bezout.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_bezout_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration commit `f83f6ca3`, before this work is committed.

### 4.1 The wordings (L2, L3)

`frame_certificate` now reads the wrapped `bezout coefficients` and `bezout identity` wordings and the `extended euclid(?:ean)? coefficients/identity` wordings through the existing `bezout` certificate engine. The twelve live answers are:

* `what are the bezout coefficients of 12 and 18?` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1 -- certificate: ...`
* `find the bezout coefficients of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2) -- certificate: ...`
* `give the bezout coefficients for 24 and 36` -> `gcd(24, 36) = 12 = 24*(-1) + 36*1 -- certificate: ...`
* `bezout coefficients of 270 and 192` -> `gcd(270, 192) = 6 = 270*5 + 192*(-7) -- certificate: ...`
* `what is the bezout identity of 7 and 0?` -> `gcd(7, 0) = 7 = 7*1 + 0*0 -- certificate: ...`
* `state the bezout identity of 24 and 36` -> `gcd(24, 36) = 12 = 24*(-1) + 36*1 -- certificate: ...`
* `write the bezout identity of 12 and 18` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1 -- certificate: ...`
* `the bezout identity of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2) -- certificate: ...`
* `the extended euclidean coefficients of 12 and 18` -> `gcd(12, 18) = 6 = 12*(-1) + 18*1 -- certificate: ...`
* `find the extended euclid coefficients of 35 and 15` -> `gcd(35, 15) = 5 = 35*1 + 15*(-2) -- certificate: ...`
* `what are the extended euclidean coefficients of 24 and 36?` -> `gcd(24, 36) = 12 = 24*(-1) + 36*1 -- certificate: ...`
* `give the extended euclid identity of 270 and 192` -> `gcd(270, 192) = 6 = 270*5 + 192*(-7) -- certificate: ...`

The baseline for the 12 questions was 2 correct, 10 refused, 0 wrong. The method question `the extended euclidean algorithm of 12 and 18` is refused (not answered as a number), and `the extended gcd of 12 and 18` keeps its plain gcd answer `gcd(12, 18) = 6`.

### 4.2 The three classes (L4)

`python -m glm_universal.evaluation.reach_bezout --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_bezout_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 2/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 10/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 1/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| bezout-coefficients | 4/4 | 4 | 0 | yes |
| bezout-identity | 4/4 | 4 | 0 | yes |
| extended-euclidean | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0.

### 4.3 Probe, exactness, tests and scope (L5-L7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_bezout.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_bezout.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**. The old `the bezout coefficients of 12 and 18` answer stays `gcd(12, 18) = 6 = 12*(-1) + 18*1`, and `bezout coefficients of -12 and 18` stays `6 = -12*1 + 18*1`.
* The typed-plans cache was refreshed with `tools plans --write` (digest `9376ccc44d8d0a8d6fcc8e317015b5343f40062c717c49155fb22c9f851a5fc0`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (L8)

All eight marks L1-L8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer is the exact `_cert.bezout` computation, whose certificate checks the combination evaluates to the gcd and that the gcd divides both inputs. No label is guessed.
* **Certificate control.** Each answer states the combination and the certificate; the old `bezout coefficients of 12 and 18` answer stays `gcd(12, 18) = 6 = 12*(-1) + 18*1`.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets the exact Bezout certificate answer the common ways a person asks for Bezout coefficients, a Bezout identity or the extended-Euclidean coefficients. The gain is measured on three paraphrase groups of four questions, with the exact combination and its certificate, so the machine derives the answer and does not guess. The certificate still says why the answer is right, and the old bare forms and the plain gcd answer stay unchanged.

**Why the next development task is next.** With the Bezout wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
