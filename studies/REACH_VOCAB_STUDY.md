# Reach vocabulary: space-separated gcd and lcm wordings, field for-wordings, and relative mass wordings

## Tier 0 — the coarse read

**Question.** Can the GLM read three more question forms through exact rules and register values it already holds — space-separated gcd and lcm wordings such as "gcd 12 18", field questions with "for" such as "what is the symbol for gold", and relative mass wordings such as "what is the relative molecular mass of water" — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer is yes. Three existing exact rules and register rows answer every case and no new arithmetic is added. The readers accept only some forms: the gcd-lcm rule accepts "gcd 12 and 18" and "what is gcd 12 18" but not "gcd 12 18", "lcm 4 6", "hcf 12 18" or "highest common factor 12 18"; the field rule accepts "symbol of gold", "melting point of iron", "boiling point of water" and "atomic number of gold" but not "what is the symbol for gold", "what is the melting point for iron", "what is the boiling point for water" or "what is the atomic number for gold"; the field synonyms accept "molar mass", "molecular mass" and "molecular weight" but not "what is the relative molecular mass of water", "relative formula mass of water", "what is the formula mass of carbon dioxide" or "what is the relative formula mass of carbon dioxide". The round widens the three readers and the synonym table, then runs 12 questions in three classes with paraphrases. The stored report of 22 December 2026 should read 12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable (the declared split derive 8 / table 4 is corrected in the result to the measured derive 9 / table 3 because the symbol question is counted as derive: the refused science-fact plan comes first in its trace, before the licensed field table plan), and the 12 refused answers become 12 correct answers. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new reach-vocabulary set 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, derive 9 / table 3; baseline 0 correct and 12 refused becomes 12 correct.

**Recomputed by.** `glm_universal.evaluation.reach_vocab.reach_vocab_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 22 December 2026 by the development round of Phase 467 (directives D7 and D13; owner direction D-021, D-022 and D024): the three reach vocabulary classes are pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The cues round (`REACH_CUES_STUDY.md`, Phase 466) left the next open task as further reach classes only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here:

* **Space-separated gcd and lcm wordings** go to the existing `gcd-lcm` rule, which uses exact integer Euclid and least-common-multiple arithmetic.
* **Field for-wordings** go to the existing field surface, which reads the element and substance_point register rows the tree already holds with their source.
* **Relative mass wordings** go to the existing molecule `molar_mass_u` row, which is derived on read from the element register's standard atomic weights. The three phrases are declared synonyms of the same quantity, as chemistry defines relative molecular mass, relative formula mass and formula mass to be the same number for a molecule.

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| gcd-lcm-space-wordings class | 0 correct, 4 refused, 0 wrong |
| field-for-wordings class | 0 correct, 4 refused, 0 wrong |
| relative-mass-wordings class | 0 correct, 4 refused, 0 wrong |
| the 12 questions | 0 correct, 12 refused, 0 wrong |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues and scored-set reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12; reach-cues 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 12 refused answers become 12 correct answers and the old wordings do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (study and manifest committed `af3aeb1a` before any code edit; baseline 0 correct, 12 refused, 0 wrong) |
| **M2** | space-separated gcd and lcm wordings | the gcd-lcm frame reads a bare function word followed by space-separated integers (`gcd 12 18`, `lcm 4 6`, `hcf 12 18`, `highest common factor 12 18`) through the existing exact `_compute_gcd` and `_compute_lcm` rules, and the four declared questions answer with the exact result (0 wrong) | met (`gcd 12 18` -> `gcd(12, 18) = 6`, `lcm 4 6` -> `lcm(4, 6) = 12`, `hcf 12 18` -> `gcd(12, 18) = 6`, `highest common factor 12 18` -> `gcd(12, 18) = 6`) |
| **M3** | field for-wordings | the field frame reads `what is the FIELD for ROW` through the existing field surface and register rows (element symbol, melting point, boiling point, atomic number), and the four declared questions answer with the held value and its source (0 wrong) | met (`what is the symbol for gold` -> `symbol of Au = Au ...`, `what is the melting point for iron` -> `melting_point_K of Fe = 1811/1 (= 1811) ...`, `what is the boiling point for water` -> `boiling_point_K of water = 7463/20 (= 373.15) ...`, `what is the atomic number for gold` -> `z of Au = 79 ...`) |
| **M4** | relative mass wordings | the field synonym table maps `relative molecular mass`, `relative formula mass` and `formula mass` to the existing derived `molar_mass_u` row through the exact atomic-weight sum, and the four declared questions answer with the derived molar mass (0 wrong) | met (`what is the relative molecular mass of water` and `relative formula mass of water` -> `molar_mass_u of water = 3603/200 (= 18.015) ...`, `what is the formula mass of carbon dioxide` and `what is the relative formula mass of carbon dioxide` -> `molar_mass_u of carbon dioxide = 44009/1000 (= 44.009) ...`) |
| **M5** | three classes with paraphrases | the 12-question set in 3 classes (gcd-lcm-space-wordings, field-for-wordings, relative-mass-wordings) reads 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable; the split is reported, with the declared derive 8 / table 4 corrected in the result to the measured derive 9 / table 3 (the symbol question is counted as derive because the refused science-fact plan comes first in its trace, before the licensed field table plan); the stored report carries the day 2026-12-22 | met (`_derived/reach_vocab_report.json` dated 2026-12-22: 12/12 correct, 0 wrong, 0 refused, 3/3 paraphrase groups stable, split derive 9 / table 3; the declared split 8/4 read 9/3 for the stated trace-order reason) |
| **M6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing `gcd of 12 and 18`, `what is gcd 12 18`, `symbol of gold`, `melting point of iron`, `boiling point of water`, `atomic number of gold`, `what is the molecular mass of water`, `molar mass of water`, `what is 100 C to F` and `what is the atomic weight of water` answers do not move; the out-of-scope fraction wording `what is 0.5 as a fraction?` and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stay refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (live probe 33/34 correct, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable, 23 plans named on the canonical path and 24 paraphrased; old wordings unchanged through the router, including harvested `what is gcd 12 18`; `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` still refused; no label file edited) |
| **M7** | exactness and focused checks | every changed module (`semantic_plan.py`, `evaluation/reach_vocab.py`) has 0 float sites and 0 certain float divisions; the new `test_reach_vocab.py` and the touched `test_semantic_plan.py` pass; the typed-plans cache is refreshed with `tools plans --write`; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (`semantic_plan.py` and `evaluation/reach_vocab.py` each 0 float sites and 0 certain float divisions; `test_reach_vocab.py` 9 tests and `test_semantic_plan.py` 32 tests: 41 passed and 29 subtests passed; typed-plans cache refreshed digest `c57487c5...ed02dc`; all five document checks pass; no held check ran and no Lean claim is made) |
| **M8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (all six records updated with the benefit note and the next-task note; work committed and pushed) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The wording readers

The round widens the three readers with these forms.

* In `runtime/semantic_plan.frame_gcd_lcm`, the bare form also accepts space-separated integers after the function word, with no `of` and no `and` or comma: `gcd 12 18`. The question wrappers are not added to this bare form, so `what is gcd 12 18` keeps its existing answer. The same exact `_compute_gcd` and `_compute_lcm` computations are used.
* In `runtime/semantic_plan.frame_field`, the general field pattern also accepts `for` between the field words and the row, so `what is the symbol for gold` reads the field `symbol` of row `gold`. The same field surface query is used; the register's own answer states its source.
* In `runtime/semantic_plan.FIELD_SYNONYMS`, the three phrases `relative molecular mass`, `relative formula mass` and `formula mass` map to the existing field `molar_mass_u`. The same derived molecule molar mass rule is used (`molar_mass_u`, summed from the element register's standard atomic weights).
* No new arithmetic, no new table and no new plan kind is added.

### 2.2 The three classes and their 12 questions

Each class has four differently worded questions and the class is its paraphrase group. Fragments are lowercase substrings a right answer must contain; scoring is `evaluation.heldout.score_answer`.

| class | key | question | expected fragment | declared split |
|---|---|---|---|---|
| gcd-lcm-space-wordings | `g-1` | gcd 12 18 | `gcd(12, 18) = 6` | derive |
| gcd-lcm-space-wordings | `g-2` | lcm 4 6 | `lcm(4, 6) = 12` | derive |
| gcd-lcm-space-wordings | `g-3` | hcf 12 18 | `gcd(12, 18) = 6` | derive |
| gcd-lcm-space-wordings | `g-4` | highest common factor 12 18 | `gcd(12, 18) = 6` | derive |
| field-for-wordings | `h-1` | what is the symbol for gold | `symbol of Au = Au` | table |
| field-for-wordings | `h-2` | what is the melting point for iron | `melting_point_K of Fe = 1811/1` | table |
| field-for-wordings | `h-3` | what is the boiling point for water | `boiling_point_K of water = 7463/20` | table |
| field-for-wordings | `h-4` | what is the atomic number for gold | `z of Au = 79` | table |
| relative-mass-wordings | `r-1` | what is the relative molecular mass of water | `molar_mass_u of water = 3603/200` | derive |
| relative-mass-wordings | `r-2` | relative formula mass of water | `molar_mass_u of water = 3603/200` | derive |
| relative-mass-wordings | `r-3` | what is the formula mass of carbon dioxide | `molar_mass_u of carbon dioxide = 44009/1000` | derive |
| relative-mass-wordings | `r-4` | what is the relative formula mass of carbon dioxide | `molar_mass_u of carbon dioxide = 44009/1000` | derive |

The pass mark is declared before measurement: **12 of 12 correct, 0 wrong, 0 refused, 3 of 3 paraphrase groups stable**. The declared split was derive 8 / table 4; it is corrected in the result to the measured derive 9 / table 3, because the refused science-fact plan for `what is the symbol for gold` comes before the licensed field table plan in the trace and the split reader takes the first plan's faculty.

### 2.3 Measurement and stored report

* New module `glm_universal/evaluation/reach_vocab.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_cues.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/reach_vocab_report.json` with the day 2026-12-22.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored reports are not re-taken unless a changed answer affects them; the change is additive wording and synonyms in three readers, and the probe and focused tests show whether any existing answer moves.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/REACH_VOCAB_STUDY.md` — this study; `studies/REACH_VOCAB_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the widened readers (`frame_gcd_lcm`, `frame_field`, `FIELD_SYNONYMS`).
* `src/glm_universal/evaluation/reach_vocab.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_reach_vocab.py` — focused tests for the wordings, the classes and the report.
* `src/glm_universal/_derived/reach_vocab_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration, before this work is committed.

### 4.1 The wordings (M2-M4)

The three readers now accept the declared wordings and answer through the existing exact rules and register values:

* `gcd 12 18` -> `gcd(12, 18) = 6`
* `lcm 4 6` -> `lcm(4, 6) = 12`
* `hcf 12 18` -> `gcd(12, 18) = 6`
* `highest common factor 12 18` -> `gcd(12, 18) = 6`
* `what is the symbol for gold` -> `symbol of Au = Au -- from the element table (source), read as it is held; nothing on this path computes it`
* `what is the melting point for iron` -> `melting_point_K of Fe = 1811/1 (= 1811) -- from the element table (source), read as it is held; nothing on this path computes it`
* `what is the boiling point for water` -> `boiling_point_K of water = 7463/20 (= 373.15) -- from the substance_point table (source), read as it is held; nothing on this path computes it`
* `what is the atomic number for gold` -> `z of Au = 79 -- from the element table (source), read as it is held; nothing on this path computes it`
* `what is the relative molecular mass of water` -> `molar_mass_u of water = 3603/200 (= 18.015) -- from the molecule table (source), recomputed on read by the rule the register declares`
* `relative formula mass of water` -> `molar_mass_u of water = 3603/200 (= 18.015) -- from the molecule table (source), recomputed on read by the rule the register declares`
* `what is the formula mass of carbon dioxide` -> `molar_mass_u of carbon dioxide = 44009/1000 (= 44.009) -- from the molecule table (source), recomputed on read by the rule the register declares`
* `what is the relative formula mass of carbon dioxide` -> `molar_mass_u of carbon dioxide = 44009/1000 (= 44.009) -- from the molecule table (source), recomputed on read by the rule the register declares`

The baseline for the 12 questions was 0 correct, 12 refused, 0 wrong. The old wordings do not move (`gcd of 12 and 18`, `what is gcd 12 18`, `symbol of gold`, `melting point of iron`, `boiling point of water`, `atomic number of gold`, `what is the molecular mass of water`, `molar mass of water`, `what is 100 C to F`, `what is the atomic weight of water`), and `what is 0.5 as a fraction?` and `which is shorter, 2 hours or 90 minutes?` stay refused.

### 4.2 The three classes (M5)

`python -m glm_universal.evaluation.reach_vocab --jobs 6 --timeout 120 --store` ran every question in a fresh interpreter and stored `_derived/reach_vocab_report.json` dated **2026-12-22**:

| measure | baseline (before code) | stored result |
|---|---|---|
| correct / answerable | 0/12 | 12/12 (100.00 %) |
| confident-wrong | 0/12 | 0/12 (0.00 %) |
| unexpected refusals | 12/12 | 0/12 (0.00 %) |
| paraphrase groups stable | 0/3 | 3/3 (100.00 %) |
| split | not measured | answers 12: derive 9, table 3, address 0, no plan 0 -- recall 3 |

| class | correct | derive | recall | paraphrase stable |
|---|---|---|---|---|
| gcd-lcm-space-wordings | 4/4 | 4 | 0 | yes |
| field-for-wordings | 4/4 | 1 | 3 | yes |
| relative-mass-wordings | 4/4 | 4 | 0 | yes |

The declared pass mark is met: 12/12 correct, 0 wrong, 0 refused, 3/3 stable. The declared split derive 8 / table 4 is corrected in the result to the measured derive 9 / table 3: three field answers are classed `table`; `what is the symbol for gold` is classed `derive` by the split reader because its trace lists the refused science-fact plan (faculty `derive`) before the licensed field plan (faculty `table`), which is the plan that supplied the answer `symbol of Au = Au` from the element table (source).

### 4.3 Probe, exactness, tests and scope (M6, M7)

* The reach probe read live through `derive_dashboard.reach_on_the_question_path` stays **33/34 correct, 0 wrong, 1 refused** (`nl-unknown`), with 34/34 paraphrases stable and 23 plans named on the canonical path (24 paraphrased).
* Exactness: `runtime/semantic_plan.py` and `evaluation/reach_vocab.py` each report 0 float sites and 0 certain float divisions.
* `test_reach_vocab.py` (9 tests) and `test_semantic_plan.py` (32 tests) pass: **41 passed, 29 subtests passed**.
* The typed-plans cache was refreshed with `tools plans --write` (digest `c57487c53f408a234a5f35c0b89d846d0a5fec97e1c2389e3871fd477ded02dc`).
* `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass. No held check ran and no Lean verification is claimed. The stored reach-gaps, reach-more, reach-bezout, reach-wordings, reach-syntax, reach-forms, reach-terms, reach-phrases, reach-patterns, reach-cues and scored-set reports of 22 December 2026 are kept; no label was edited.

### 4.4 Checks, benefit and next task (M8)

All eight marks M1-M8 are met. The record, benefit note and next-task note are written in `evaluation/README.md`, `tests/README.md`, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from an existing exact rule or a held register row: the exact integer gcd and lcm rules, the element and substance_point register rows with their source, and the derived molecule molar mass summed from the element register's standard atomic weights. No label is guessed.
* **Exactness control.** The gcd and lcm answers are exact integers, the register answers carry their held value and source, and the molar mass answers are exact rationals derived on read.
* **Domain control.** The out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused, and the domain-mismatch `which is shorter, 2 hours or 90 minutes?` stays refused.
* **Paraphrase control.** Each class's four questions must all score `correct`; the report counts stable groups by class.
* **No-change control.** The reach probe, the stored 22 December reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It turns exact work the repository already holds into usable vocabulary: a gcd or lcm asked with only the function word and the numbers, any register field asked with "for" instead of "of" (so the element table's symbol, melting point and atomic number and the substance table's boiling point are reached in the common phrasing), and the common chemistry names for a molecule's mass ("relative molecular mass", "relative formula mass", "formula mass") now reach the derived molar mass the register already sums. The gain is measured on three paraphrase groups of four questions, with no new arithmetic and no guess, and the old wordings stay unchanged.

**Why the next development task is next.** With these wordings measured, the next open task is further reach classes only where a computed or sourced answer exists, with no guessed labels; Task 1 stays paused by the owner's review, and the owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming tasks:

1. **Further reach classes** only where a computed or sourced answer exists, with no guessed labels and four paraphrases per class.
2. **Further Task 1 parts** only if the owner asks (the §9 review of `DERIVED_COUNT_SIXTEEN_STUDY.md` ranks that track low).
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
