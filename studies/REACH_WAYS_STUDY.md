# Reach ways: median and mean for-wordings, gcd and lcm for-wordings, and arithmetic total, take away, increase and fewer-than wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already holds — median, mean and average questions with "for" such as "what is the median for 1, 2, 3", gcd and lcm questions with "for" such as "what is the gcd for 12 and 18", and arithmetic wordings such as "what is the total of 3 and 4", "what is 12 take away 4", "increase 5 by 3" and "what is 3 fewer than 10" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three existing exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the median and mean rules accept "median of 1, 2, 3", "mean of 2, 4, 6" and "average of 2, 4, 6" but not "what is the median for 1, 2, 3", "median for 2, 4, 6, 8", "what is the mean for 2, 4, 6" or "what is the average for 2, 4, 6"; the gcd-lcm rule accepts "gcd of 12 and 18", "lcm of 4 and 6" and "what is the highest common factor of 12 and 18" but not "what is the gcd for 12 and 18", "what is the lcm for 4 and 6", "what is the hcf for 12 and 18" or "what is the highest common factor for 12 and 18"; the arithmetic rule accepts "the sum of 3 and 4", "subtract 4 from 12" and "10 less than 17" but not "what is the total of 3 and 4", "what is 12 take away 4", "increase 5 by 3" or "what is 3 fewer than 10". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 reads 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 12 / table 0 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers became 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-ways set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 12 / table 0; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_ways.reach_ways_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 22 December 2026 by the development round of Phase 469 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach way classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The words round (`REACH_WORDS_STUDY.md`, Phase 468) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class. The owner agreed to about 2 to 3 more rounds (24 to 36 questions) to cover the obvious remaining forms on existing rules.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Median and mean for-wordings** go to the existing `median` and `mean` rules, which use exact rational sorting and division.
* **gcd and lcm for-wordings** go to the existing `gcd-lcm` rule, which uses exact integer Euclid and least-common-multiple arithmetic.
* **Arithmetic wordings** go to the existing `arithmetic` rule, which uses exact `Fraction` arithmetic: "total of" is addition, "take away" is subtraction, "increase ... by" is addition, and "fewer than" is subtraction from the larger number.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| median-mean-for-wordings class | 0 correct, 4 refused, 0 wrong |
| gcd-lcm-for-wordings class | 0 correct, 4 refused, 0 wrong |
| arith-total-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues, reach-vocab, reach-words and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12; reach-cues 12/12; reach-vocab 12/12; reach-words 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `97779c42` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | median and mean for-wordings | the median and mean frames read `for` as well as `of` (`what is the median for 1, 2, 3`, `median for 2, 4, 6, 8`, `what is the mean for 2, 4, 6`, `what is the average for 2, 4, 6`) through the existing exact rational rules, and the four declared questions answer with the exact result (0 wrong) | met (`what is the median for 1, 2, 3` -> `median of 1, 2, 3 = 2`, `median for 2, 4, 6, 8` -> `median of 2, 4, 6, 8 = 5`, `what is the mean for 2, 4, 6` and `what is the average for 2, 4, 6` -> `mean of 2, 4, 6 = 4`) |
| **M3** | gcd and lcm for-wordings | the gcd-lcm frame reads `for` as well as `of` after the function word (`what is the gcd for 12 and 18`, `what is the lcm for 4 and 6`, `what is the hcf for 12 and 18`, `what is the highest common factor for 12 and 18`) through the existing exact integer rules, and the four declared questions answer with the exact result (0 wrong) | met (`what is the gcd for 12 and 18` and `what is the hcf for 12 and 18` -> `gcd(12, 18) = 6`, `what is the lcm for 4 and 6` -> `lcm(4, 6) = 12`, `what is the highest common factor for 12 and 18` -> `gcd(12, 18) = 6`) |
| **M4** | arithmetic wordings | the arithmetic frame reads `total of A and B`, `A take away B`, `increase A by B` and `A fewer than B` (`what is the total of 3 and 4`, `what is 12 take away 4`, `increase 5 by 3`, `what is 3 fewer than 10`) through the existing exact `Fraction` rule, and the four declared questions answer with the exact result (0 wrong) | met (`what is the total of 3 and 4` -> `3 + 4 = 7`, `what is 12 take away 4` -> `12 - 4 = 8`, `increase 5 by 3` -> `5 + 3 = 8`, `what is 3 fewer than 10` -> `10 - 3 = 7`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (median-mean-for-wordings, gcd-lcm-for-wordings, arith-total-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 12 / table 0; the stored report carries the day 2026-12-22 | met (`_derived/reach_ways_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 12 / table 0) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `median of 1, 2, 3`, `mean of 2, 4, 6`, `average of 2, 4, 6`, `median value of 2, 4, 6, 8`, `gcd of 12 and 18`, `what is gcd 12 18`, `lcm of 4 and 6`, `what is the highest common factor of 12 and 18`, `the sum of 3 and 4`, `subtract 4 from 12`, `what is 10 less than 17` and `what is 5 more than 12` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged through the router, including the harvested `what is gcd 12 18`; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_ways.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_ways.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_ways.py` each 0 float sites and 0 certain float divisions; `test_reach_ways.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `2a50158c...cc52`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three readers with these forms.

* In `runtime/semantic_plan.frame_median` and `frame_mean`, the `of` between the statistic word and the number list also accepts `for`, so `median for 1, 2, 3`, `median value for 1, 2, 3`, `mean for 2, 4, 6` and `average for 2, 4, 6` read. The same exact rational sorting and division are used.
* In `runtime/semantic_plan.frame_gcd_lcm`, the `of` between the function word and the number list also accepts `for`, so `gcd for 12 and 18`, `lcm for 4 and 6`, `hcf for 12 and 18` and `highest common factor for 12 and 18` read. The same exact integer Euclid and least-common-multiple rules are used.
* In `runtime/semantic_plan.frame_arithmetic`, four forms are added: `(the) total of A and B` as addition, `A take away B` as subtraction, `increase A by B` and `A increased by B` as addition, and `A fewer than B` as subtraction in the same order as `less than`. The same exact `Fraction` rule is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| median-mean-for-wordings | `m-1` | what is the median for 1, 2, 3 | `median of 1, 2, 3 = 2` | derive |
| median-mean-for-wordings | `m-2` | median for 2, 4, 6, 8 | `median of 2, 4, 6, 8 = 5` | derive |
| median-mean-for-wordings | `m-3` | what is the mean for 2, 4, 6 | `mean of 2, 4, 6 = 4` | derive |
| median-mean-for-wordings | `m-4` | what is the average for 2, 4, 6 | `mean of 2, 4, 6 = 4` | derive |
| gcd-lcm-for-wordings | `g-1` | what is the gcd for 12 and 18 | `gcd(12, 18) = 6` | derive |
| gcd-lcm-for-wordings | `g-2` | what is the lcm for 4 and 6 | `lcm(4, 6) = 12` | derive |
| gcd-lcm-for-wordings | `g-3` | what is the hcf for 12 and 18 | `gcd(12, 18) = 6` | derive |
| gcd-lcm-for-wordings | `g-4` | what is the highest common factor for 12 and 18 | `gcd(12, 18) = 6` | derive |
| arith-total-wordings | `a-1` | what is the total of 3 and 4 | `3 + 4 = 7` | derive |
| arith-total-wordings | `a-2` | what is 12 take away 4 | `12 - 4 = 8` | derive |
| arith-total-wordings | `a-3` | increase 5 by 3 | `5 + 3 = 8` | derive |
| arith-total-wordings | `a-4` | what is 3 fewer than 10 | `10 - 3 = 7` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 12 / table 0**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_ways.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_words.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_ways_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three readers, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_WAYS_STUDY.md` — this study; `studies/REACH_WAYS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the widened readers (`frame_median`, `frame_mean`, `frame_gcd_lcm`, `frame_arithmetic`).
* `src/glm_universal/evaluation/reach_ways.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_ways.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_ways_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules:

* `what is the median for 1, 2, 3` -> `median of 1, 2, 3 = 2 -- exact from the sorted values 1, 2, 3: the middle value`
* `median for 2, 4, 6, 8` -> `median of 2, 4, 6, 8 = 5 -- exact from the sorted values 2, 4, 6, 8: the mean of the two middle values`
* `what is the mean for 2, 4, 6` -> `mean of 2, 4, 6 = 4 -- exact: the sum 12 divided by the count 3`
* `what is the average for 2, 4, 6` -> `mean of 2, 4, 6 = 4 -- exact: the sum 12 divided by the count 3`
* `what is the gcd for 12 and 18` -> `gcd(12, 18) = 6`
* `what is the lcm for 4 and 6` -> `lcm(4, 6) = 12`
* `what is the hcf for 12 and 18` -> `gcd(12, 18) = 6`
* `what is the highest common factor for 12 and 18` -> `gcd(12, 18) = 6`
* `what is the total of 3 and 4` -> `3 + 4 = 7`
* `what is 12 take away 4` -> `12 - 4 = 8`
* `increase 5 by 3` -> `5 + 3 = 8`
* `what is 3 fewer than 10` -> `10 - 3 = 7`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`median of 1, 2, 3`, `mean of 2, 4, 6`, `average of 2, 4, 6`, `median value of 2, 4, 6, 8`, `gcd of 12 and 18`, `what is gcd 12 18`, `lcm of 4 and 6`, `what is the highest common factor of 12 and 18`, `the sum of 3 and 4`, `subtract 4 from 12`, `what is 10 less than 17`, `what is 5 more than 12`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_ways --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_ways_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 12, table 0, address 0, no plan 0 -- recall 0 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| median-mean-for-wordings | 4/4 | 4 | 0 | yes |
| gcd-lcm-for-wordings | 4/4 | 4 | 0 | yes |
| arith-total-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable, split derive 12 / table 0. The 12 refused answers became 12 correct answers and the old wordings did not move.

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_ways.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_ways.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `2a50158cfe3ef73f02269e21a92ab955ba0f29d9a4fd8c96dc8fc01ea496cc52`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues, reach-vocab, reach-words and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule: exact rational median and mean over the declared numbers, exact integer gcd and lcm, and exact `Fraction` arithmetic. No label is guessed.
* **Exactness control.** Every answer is an exact integer or rational and uses `Fraction` arithmetic only.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It turns exact work the repository already holds into usable vocabulary: a median, mean or average asked with "for", a gcd, lcm or hcf asked with "for" (in one common phrasing for each function word), and four common arithmetic wordings ("total of", "take away", "increase ... by" and "fewer than") now reach the exact rational, integer and Fraction rules the tree already runs. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is one more reach round for the last obvious forms on existing rules; a probe still shows refused forms for isotope questions with "for" (`what is the atomic mass for carbon-14`, `what is the half-life for carbon-14`), plain `factorisation of/for N` wordings, and sum, product, difference and quotient with "for" (`what is the sum for 4 and 5`). After that round, the obvious wordings on existing rules are covered and most refusals need a new rule or new sourced data, so the reach wording work can stop there as the owner agreed. Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
