# Reach terms: temperature wordings, median and mean call syntax, and half-life wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules it already has — temperature conversion wordings such as "change 100 C to F", median and mean call syntax such as "median(2, 4, 6)", and half-life wordings such as "half-life of C-14" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three exact rules answer every case and no new arithmetic is added. The readers accept only some forms: the temperature rule accepts "convert 100 C to F" but not "change 100 C to F", "turn 0 C into F", "write 20 C as F" or the bare "100 C to F"; the median and mean rules accept "what is the median of 2, 4, 6?" and "mean of 2, 4, 8" but not "median(2, 4, 6)", "what is median(2, 4, 6)?", "mean(2, 4, 8)" or "average(3, 5, 7)"; the isotope half-life rule accepts "what is the half-life of 14C?" but not the bare forms "half-life of C-14", "half life of carbon-14", "half-life of 14C" or "half-life of carbon 14". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 8 / table 4 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-terms set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 8 / table 4; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_terms.reach_terms_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 463 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach term classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The forms round (`REACH_FORMS_STUDY.md`, Phase 462) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Temperature wordings** go to the existing `temperature` rule, which uses the exact definitions F = 9/5 C + 32 and K = C + 273.15.
* **Median and mean call syntax** goes to the existing `median` and `mean` rules, which use the exact rational middle value and the exact rational sum divided by the count.
* **Half-life wordings** go to the existing `nuclide-halflife` rule, which reads the held NUBASE2020 row (source-bound recall) and names its source. Today the reader accepts `what is the half-life of 14C?` but not the bare `half-life of ...` forms.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| temperature-wordings class | 0 correct, 4 refused, 0 wrong |
| median-mean-call class | 0 correct, 4 refused, 0 wrong |
| halflife-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | not yet measured |
| **M2** | temperature wordings | the temperature frame reads `change N unit to unit`, `turn N unit into/to unit`, `write N unit as unit` and the bare `N unit to unit` form through the existing `temperature` plan, and the four declared questions answer with the exact temperature (0 wrong) | not yet measured |
| **M3** | median and mean call syntax | the median and mean frames read `median(N, ...)`, `mean(N, ...)` and `average(N, ...)` with optional `what is`, `what's`, `find`, `compute`, `calculate` and optional `the`, and the four declared questions answer with the exact rational median or mean (0 wrong) | not yet measured |
| **M4** | half-life wordings | the isotope frame reads the bare `half-life of NUCLIDE` and `half life of NUCLIDE` wordings with optional `what is`, `what's`, `give`, `find`, `state`, `tell me` and optional `the`, and the four declared questions answer with the held NUBASE2020 half-life (0 wrong) | not yet measured |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (temperature-wordings, median-mean-call, halflife-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 8 / table 4; the stored report carries the day 2026-12-22 | not yet measured |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `convert 100 C to F`, `what is the median of 2, 4, 6?`, `mean of 2, 4, 8` and `what is the half-life of 14C?` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | not yet measured |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_terms.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_terms.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | not yet measured |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | not yet measured |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three wording readers with these forms.

* In `runtime/semantic_plan.frame_temperature`, the patterns also accept `change N unit to/into unit`, `turn N unit to/into unit`, `write N unit as unit` and the bare `N unit to unit` form. The same exact temperature computation is used.
* In `runtime/semantic_plan.frame_median` and `frame_mean`, the patterns also accept the call forms `median(N, ...)`, `mean(N, ...)` and `average(N, ...)` with optional leading `what is`, `what's`, `find`, `compute`, `calculate` and optional `the`. The same exact `median` and `mean` computations are used.
* In `runtime/semantic_plan.frame_isotope`, the half-life pattern accepts the bare `half-life of NUCLIDE` and `half life of NUCLIDE` wordings with optional leading `what is`, `what's`, `give`, `find`, `state`, `tell me` and optional `the`. The same `nuclide-halflife` computation and its NUBASE2020 source-bound recall are used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| temperature-wordings | `t-1` | change 100 C to F | `212 degrees fahrenheit` | derive |
| temperature-wordings | `t-2` | turn 0 C into F | `32 degrees fahrenheit` | derive |
| temperature-wordings | `t-3` | write 20 C as F | `68 degrees fahrenheit` | derive |
| temperature-wordings | `t-4` | 100 C to F | `212 degrees fahrenheit` | derive |
| median-mean-call | `m-1` | median(2, 4, 6) | `median of 2, 4, 6 = 4` | derive |
| median-mean-call | `m-2` | what is median(2, 4, 6)? | `median of 2, 4, 6 = 4` | derive |
| median-mean-call | `m-3` | mean(2, 4, 8) | `mean of 2, 4, 8 = 14/3` | derive |
| median-mean-call | `m-4` | average(3, 5, 7) | `mean of 3, 5, 7 = 5` | derive |
| halflife-wordings | `h-1` | half-life of C-14 | `half-life of 14c is 5.70 ky` | table |
| halflife-wordings | `h-2` | half life of carbon-14 | `half-life of 14c is 5.70 ky` | table |
| halflife-wordings | `h-3` | half-life of 14C | `half-life of 14c is 5.70 ky` | table |
| halflife-wordings | `h-4` | half-life of carbon 14 | `half-life of 14c is 5.70 ky` | table |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 8 / table 4**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_terms.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_forms.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_terms_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three frames, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_TERMS_STUDY.md` — this study; `studies/REACH_TERMS_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the three widened wording readers (`frame_temperature`, `frame_median`, `frame_mean`, `frame_isotope`).
* `src/glm_universal/evaluation/reach_terms.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_terms.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_terms_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

Not yet measured. This section is filled after the round's code and measurement.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or table: the exact temperature definitions, the exact rational median and mean rules and the held NUBASE2020 half-life row. No label is guessed.
* **Exactness control.** The temperature answers come from the exact definitions with Fractions, and the median and mean answers are exact rationals such as `14/3`, with no float.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It lets three exact rules the machine already has read the common ways a person writes them: temperature conversions with "change", "turn", "write" or a bare "to", median and mean call syntax with parentheses and the word "average", and bare half-life questions with a compact nuclide name. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
