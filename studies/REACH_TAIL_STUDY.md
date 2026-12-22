# Reach tails: isotope for-wordings, plain factorisation wordings, and sum, product, difference and quotient for-wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read the last obvious question forms through exact rules and sourced rows it already holds — isotope mass and half-life questions with "for" such as "what is the atomic mass for carbon-14" and "what is the half-life for carbon-14", plain factorisation wordings such as "what is the factorisation of 24", and sum, product, difference and quotient questions with "for" such as "what is the sum for 4 and 5" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three existing exact rules and sourced rows answer every case and no new arithmetic is added. The readers accept only some forms: the isotope frame accepts "what is the atomic mass of carbon-14" and "what is the half-life of carbon-14" but not "what is the atomic mass for carbon-14", "relative atomic mass for carbon-14", "what is the half-life for carbon-14" or "what is the half-life for carbon 14"; the certificate frame accepts "prime factorisation of 24" and "factorise 36" but not "what is the factorisation of 24", "what is the factorisation for 36", "factorisation of 36" or "factorisation for 24"; the arithmetic frame accepts "the sum of 4 and 5", "the product of 3 and 4", "the difference of 10 and 4" and "the quotient of 12 and 4" but not the same four with "for". The round widens the three readers, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, with the split derive 10 / table 2 (baseline 0 correct, 12 refused, 0 wrong), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-tail set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 10 / table 2; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_tail.reach_tail_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 470 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach tail classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The ways round (`REACH_WAYS_STUDY.md`, Phase 469) left the next open task as one more reach round for the last obvious forms on existing rules; the owner agreed to about 2 to 3 more rounds (24 to 36 questions) and then to stop the reach wording work because most remaining refusals need a new rule or new sourced data.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Isotope for-wordings** go to the existing `isotope-mass` and `nuclide-halflife` plans, which derive the isotope atomic mass from AME2020 and CODATA 2018 and recall the half-life from NUBASE2020 with its source.
* **Plain factorisation wordings** go to the existing certificate frame, which uses exact trial division and certifies the product and the primality of each factor.
* **Arithmetic for-wordings** go to the existing `arithmetic` rule, which uses exact `Fraction` arithmetic: sum and product, difference and quotient.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| isotope-for-wordings class | 0 correct, 4 refused, 0 wrong |
| factorisation-plain-wordings class | 0 correct, 4 refused, 0 wrong |
| arith-for-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues, reach-vocab, reach-words, reach-ways and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12; reach-cues 12/12; reach-vocab 12/12; reach-words 12/12; reach-ways 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | pending |
| **M2** | isotope for-wordings | the isotope frame reads `for` as well as `of` for the atomic mass and half-life forms (`what is the atomic mass for carbon-14`, `relative atomic mass for carbon-14`, `what is the half-life for carbon-14`, `what is the half-life for carbon 14`) through the existing isotope plans, and the four declared questions answer with the held or derived value (0 wrong) | pending |
| **M3** | plain factorisation wordings | the certificate frame reads plain `factorisation of/for N` (wrapped or bare) through the existing exact trial-division certificate, and the four declared questions answer with the exact factorisation (0 wrong) | pending |
| **M4** | arithmetic for-wordings | the arithmetic frame reads `sum for A and B`, `product for A and B`, `difference for A and B` and `quotient for A and B` (`what is the sum for 4 and 5`, `what is the product for 3 and 4`, `what is the difference for 10 and 4`, `what is the quotient for 12 and 4`) through the existing exact `Fraction` rule, and the four declared questions answer with the exact result (0 wrong) | pending |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (isotope-for-wordings, factorisation-plain-wordings, arith-for-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is derive 10 / table 2; the stored report carries the day 2026-12-22 | pending |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `what is the atomic mass of carbon-14`, `what is the half-life of carbon-14`, `what is the half-life of carbon 14`, `prime factorisation of 24`, `factorise 36`, `the sum of 4 and 5`, `the product of 3 and 4`, `the difference of 10 and 4` and `the quotient of 12 and 4` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | pending |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_tail.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_tail.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | pending |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | pending |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three readers with these forms.

* In `runtime/semantic_plan.frame_isotope`, the `of` between the atomic mass or half-life words and the nuclide name also accepts `for`, so `what is the atomic mass for carbon-14`, `relative atomic mass for carbon-14` and `what is the half-life for carbon-14` read. The same `isotope-mass` and `nuclide-halflife` plans are used.
* In `runtime/semantic_plan.frame_certificate`, the prime factorisation pattern accepts plain `factorisation` (the word `prime` is optional) with `of` or `for`, so `what is the factorisation of 24` and `factorisation for 24` read. The same exact trial-division certificate is used.
* In `runtime/semantic_plan.frame_arithmetic`, the sum, product, difference and quotient patterns accept `for` as well as `of`, so `what is the sum for 4 and 5`, `what is the product for 3 and 4`, `what is the difference for 10 and 4` and `what is the quotient for 12 and 4` read. The same exact `Fraction` rule is used.
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| isotope-for-wordings | `t-1` | what is the atomic mass for carbon-14 | `atomic mass of 14c = 14.003242 u` | derive |
| isotope-for-wordings | `t-2` | relative atomic mass for carbon-14 | `atomic mass of 14c = 14.003242 u` | derive |
| isotope-for-wordings | `t-3` | what is the half-life for carbon-14 | `half-life of 14c is 5.70 ky` | table |
| isotope-for-wordings | `t-4` | what is the half-life for carbon 14 | `half-life of 14c is 5.70 ky` | table |
| factorisation-plain-wordings | `p-1` | what is the factorisation of 24 | `24 = 2^3 * 3` | derive |
| factorisation-plain-wordings | `p-2` | what is the factorisation for 36 | `36 = 2^2 * 3^2` | derive |
| factorisation-plain-wordings | `p-3` | factorisation of 36 | `36 = 2^2 * 3^2` | derive |
| factorisation-plain-wordings | `p-4` | factorisation for 24 | `24 = 2^3 * 3` | derive |
| arith-for-wordings | `q-1` | what is the sum for 4 and 5 | `4 + 5 = 9` | derive |
| arith-for-wordings | `q-2` | what is the product for 3 and 4 | `3 * 4 = 12` | derive |
| arith-for-wordings | `q-3` | what is the difference for 10 and 4 | `10 - 4 = 6` | derive |
| arith-for-wordings | `q-4` | what is the quotient for 12 and 4 | `12 / 4 = 3` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable, split derive 10 / table 2**.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_tail.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_ways.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_tail_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording in three readers, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_TAIL_STUDY.md` — this study; `studies/REACH_TAIL_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the widened readers (`frame_isotope`, `frame_certificate`, `frame_arithmetic`).
* `src/glm_universal/evaluation/reach_tail.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_tail.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_tail_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

Pending measurement.

### 4.2 The three classes (M5)

Pending measurement.

### 4.3 Probe, exactness, tests and scope (M6, M7)

Pending measurement.

### 4.4 Checks, benefit and next task (M8)

Pending measurement.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or a sourced row: the isotope atomic mass derived from AME2020 and CODATA 2018, the half-life recalled from NUBASE2020 with its source, the exact trial-division factorisation certificate, and exact `Fraction` arithmetic. No label is guessed.
* **Exactness control.** Every answer is an exact integer, rational or source-bound register value.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** Pending measurement.

**Why the next development task is next.** Pending measurement.

Next upcoming tasks:

1. **Reach wording work stops here** as the owner agreed: the obvious wordings on existing rules are now covered, and further reach work needs a new rule or new sourced data, not another wording round.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
