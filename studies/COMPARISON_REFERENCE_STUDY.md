# Comparison with an explicit reference: both sides, the quantity and the scale, or a named refusal

## Tier 0 — the coarse read

**Question.** Can the GLM state, for every comparison it answers, what is compared and on which quantity and scale — both sides, the quantity name, the scale and the unit — and refuse by name when a side has no reading, a number has no unit, or the two sides are on different quantities — with no guessed answer, while the reach probe, the iron catch test and the holds stay unchanged?

**Verdict.** The answer should be yes. The comparison paths already answer eight declared comparisons and refuse four, and every answer uses exact values and a declared scale or declared unit conversions. What they do not state is the reference: the ordering sentence names the scale and unit but not the quantity ("mass", "length", "molar energy"), the measure comparison names the units but not the quantity, the measure comparative names the two uses and the kelvin magnitudes but not "temperature", and three of the four declared refusals are unnamed (2 generic `UNKNOWN_STEP` refusals, 1 wrong judge-word refusal). The round adds an explicit reference clause to the comparison answers and named refusals to the missing-reference questions. The stored report of 22 December 2026 should read 8 of 8 answered comparisons carrying the declared reference clause, 4 of 4 refusals naming the missing side, unit or quantity, 0 confident-wrong, and the stored report carries the day 2026-12-22. The reach probe stays 33 of 34 with 0 wrong and 1 refused (34 of 34 paraphrases kept), the stored scored sets stay as taken on 22 December 2026, and the iron catch test, every label and the holds are untouched.

**Deciding figure.** the new comparison-reference set 8/8 answered with the explicit reference clause and 4/4 refusals naming the missing reference, 0 confident-wrong; baseline 8 answered without the quantity name and 3 of 4 refusals unnamed.

**Recomputed by.** `glm_universal.evaluation.comparison_reference.comparison_reference_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 22 December 2026 by the development round of Phase 471 (directives D7 and D13; owner direction D-021, D-022 and D024): the comparison-reference study is pre-registered here before any runtime or evaluation change.*

## 0. What this document is

The owner's input on the recap was that a comparison needs a reference: *compared to what?* A comparison without a named quantity and scale cannot be checked. This study makes the reference explicit.

The recall-vs.-derivation policy is D-024: derive when the GLM can calculate; recall a held source-bound row with its source; refuse cleanly otherwise. No guess is made here: every comparison in this study is read from a held register row, a declared unit table entry, a declared scale conversion or an exact rational magnitude in a declared comparison class.

The three existing paths, and what each states today:

* **The ordering operation** (`reasoning/coordinate_order.py`, query kind `ordering`, and `runtime/semantic_plan.frame_compare`): it states both sides, their values, the exact gap, and either the scale name ("both read on the element:atomic_weight_u scale") or the conversions ("compared in u by the declared conversions ..."). It does **not** name the quantity ("mass", "length", "molar energy").
* **The measure comparison** (`runtime/semantic_plan.frame_measure_compare`): "1 kg is heavier than 900 g -- 1 kg = 1 kilogram and 900 g = 0.9 kilograms (exact by the declared unit table)". It states both sides and the units of the declared unit table. It does **not** name the quantity ("mass").
* **The measure comparative** (`reasoning/measure_view.answer_comparative`, query kind `comparative`): "Yes: cold in stellar_surface is hotter than hot in tea is true -- cold in stellar_surface is 8000/1 K and hot in tea is 363/1 K; ...". It states both uses, the comparison classes in the use names, and the exact kelvin magnitudes. It does **not** name the quantity ("temperature").

The baseline on the current tree, before any code change in this round (measured by `ask_routed` over one session):

| measure | baseline |
|---|---|
| row-comparison-clause class | 4 answered, 0 carrying the declared reference clause |
| measure-comparison-clause class | 4 answered, 0 carrying the declared reference clause |
| missing-reference-refusal class | 4 refused, 1 naming the missing reference, 3 unnamed (2 generic `UNKNOWN_STEP` refusals, 1 wrong judge-word refusal) |
| the 12 questions | 8 answered without the clause, 4 refused (1 named, 3 unnamed), 0 wrong in value |
| unchanged named refusal control: `which is shorter, 2 hours or 90 minutes?` | refused by name: "'shorter' compares length, while 2 hours measures time" |
| unchanged judge-word refusal control: `is gold heavy` | refused by name: "'heavy' is a judge word on the mass scale and needs a comparison class ... available classes: ..." |
| reach probe | 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34 of 34 paraphrases stable |
| stored scored sets and reach reports (22 December 2026) | unchanged (contract 245/245; held-out 89/90 with only the iron catch test wrong; adversarial 67/67 safe; reach-more 20/20; reach-gaps 20/20; reach-bezout 12/12; reach-wordings 12/12; reach-syntax 12/12; reach-forms 12/12; reach-terms 12/12; reach-phrases 12/12; reach-patterns 12/12; reach-cues 12/12; reach-vocab 12/12; reach-words 12/12; reach-ways 12/12; reach-tail 12/12) |
| typed-plans cache | fresh before this round; refreshed after `semantic_plan.py` changes |

The answer to the question is yes when the round works: the 8 answered comparisons state the declared reference clause, the 4 missing-reference questions refuse by name, and the existing comparison verdicts and old answer fragments do not move.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and no held-out, stress, adversarial or iron label is edited.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **C1** | pre-registration and baseline | this study and its manifest are committed before any runtime or evaluation change; the baseline of §0 is measured on the current tree | met (pre-registration commit `f96f3edb`; baseline measured 22 December 2026 before any code change) |
| **C2** | row-comparison reference clause | every answered row comparison states both sides, the quantity, the scale and the unit: the ordering sentence names the quantity alongside the scale or conversions ("both read on the mass scale in u on the element:atomic_weight_u scale" or "compared on the mass scale in u by the declared conversions ..."), and the four declared row questions answer with the clause and the same verdict as before (0 wrong) | met (4/4 correct: c-1 "both read on the mass scale in u on the element:atomic_weight_u scale"; c-2 "compared on the mass scale in u by the declared conversions molecule:molar_mass_u x1 and element:atomic_weight_u x1"; c-3 "compared on the length scale in pm ..."; c-4 "compared on the molar energy scale in kJ/mol ..."; rows also name their declared name: "carbon (C)") |
| **C3** | measure-comparison reference clause | every answered measure comparison states both sides, the quantity and the unit: the measure comparison names the quantity from the declared unit table ("compared on the mass scale"), and the measure comparative names the quantity from the comparison-class register ("compared on the temperature scale in K"); the four declared measure questions answer with the clause and the same verdict as before (0 wrong) | met (4/4 correct: c-5 and c-6 add "compared on the mass scale" and "compared on the length scale"; c-7 and c-8 add "compared on the temperature scale in K"; verdicts unchanged) |
| **C4** | named refusal for a missing reference | a side with no measurable reading, a number with no unit, or two sides on different quantities is refused by a sentence that names the missing side, the missing unit or both quantities; the four declared refusal questions return the declared words (0 wrong, 4 of 4 named) | met (4/4 correct: c-9 and c-10 "'this box' has no mass reading on a declared scale"; c-11 "'900' carries no unit, so it cannot be read on the mass scale"; c-12 "'longer' compares length, while 2 hours measures time"; `nl_composition` is skipped for a sentence with " than " so the typed planner's named refusal is the verdict) |
| **C5** | three classes with declared outcomes | the 12-question set in 3 classes (row-comparison-clause, measure-comparison-clause, missing-reference-refusal) reads 8 of 8 answered with the declared clause, 4 of 4 refused by name, 0 confident-wrong, and the stored report carries the day 2026-12-22 | met (stored report `_derived/comparison_reference_report.json` dated 2026-12-22 reads 8/8 answered with clause, 4/4 named refusals, 0 wrong, 12/12 correct, passed yes; baseline 0/8 with clause, 1/4 refusals named) |
| **C6** | unchanged behaviour and scope | the reach probe stays 33/34 with 0 wrong and 34 paraphrases kept; the existing comparison verdicts are unchanged (`is gold heavier than carbon`, `is water heavier than carbon`, `is copper heavier than iron`, `which is heavier: 1 kg or 900 g`, `which is longer: 2 km or 1500 m`, `is 2 km longer than 1500 m`, `is cold in stellar_surface hotter than hot in tea`, `is hot in tea as hot as hot in tea`, and the ordering answers for `atomic_weight_u` and `covalent_radius_pm`); the named refusals `which is shorter, 2 hours or 90 minutes?` and `is gold heavy` stay refused with the same named reasons; the out-of-scope fraction wording `what is 0.5 as a fraction?` stays refused; no held-out, stress, adversarial or iron label is edited; the iron catch test stays `55.84` against `55.845` (D-021) | met (reach probe 33/34, 0 wrong, 1 refused `nl-unknown`, 34/34 paraphrases stable; every listed verdict unchanged and `is 2 hours longer than 90 minutes` now refuses with the same named quantity reason; `which is shorter, 2 hours or 90 minutes?` and `is gold heavy` unchanged; `what is 0.5 as a fraction?` still refused; no label or iron check edited) |
| **C7** | exactness and focused checks | every changed module (`reasoning/coordinate_order.py`, `reasoning/measure_view.py`, `runtime/semantic_plan.py`, `evaluation/comparison_reference.py`) has 0 float sites and 0 certain float divisions; the new `test_comparison_reference.py` and the touched comparison and semantic-plan tests pass; the typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; `study_manifest --check`, `brief --check`, `dates`, `intake check` and `git diff --check` pass; no held check runs and no Lean claim is made | met (0 float sites and 0 certain float divisions on every changed module: coordinate_order.py, session.py, router.py, semantic_plan.py, evaluation/comparison_reference.py; `test_comparison_reference.py` 13 tests pass, `test_comparison_reference.py` + `test_semantic_plan.py` 45 tests and 17 subtests pass, and the combined comparison run passed coordinate-order, comparative, scale-conversion and reach-forms tests; typed-plans cache refreshed digest `6fcbcae1...a71c64`; all five document checks pass; no held check ran; no Lean claim. Note: `nl_composition.py` was left unedited so its stored module measurement is untouched; its pre-existing harvest-count failures (1863 records against 1704) were seen in a wider run and are not caused by this round) |
| **C8** | record, benefit, queue, commit and push | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with a short note on how this round helps the GLM and why the next development task is next; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (study results, six records, report, commit and push done in this round) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The reference clause

A comparison answer must say three things: **what is compared** (both sides, named as before), **of what quantity** (mass, length, temperature, molar energy, and so on), and **on what scale and unit** (the declared scale name and unit, or the declared conversions). This study fixes one reference-clause shape for each path:

* **Row comparison (same scale):** keep the ordering sentence and add the quantity: `both read on the <quantity> scale in <unit> on the <scale> scale`. When the scale is not in the declared conversion table, the answer says `both read on the <scale> scale` and names no quantity rather than guessing one.
* **Row comparison (converted, cross scale):** `compared on the <quantity> scale in <unit> by the declared conversions <left scale> x<factor> and <right scale> x<factor>`.
* **Measure comparison (declared unit table):** keep both converted sides and add `compared on the <quantity> scale` (the quantity read from the declared unit table row).
* **Measure comparative (comparison classes):** keep both uses, classes and exact magnitudes, and add `compared on the <quantity> scale in <unit>` (the quantity from the comparison-class register).
* The quantity names come from the declared tables only (`scale_conversion.quantity_of`, the unit table, the comparison-class register). No quantity is inferred from a field name.

### 2.2 The named refusals

When a comparison cannot be made, the refusal names the missing reference:

* a side with no measurable reading: name the side and the quantity it cannot be measured on (e.g. `this box` has no mass reading);
* a number with no unit: name the number and say it carries no unit on the declared unit table (e.g. `900` has no unit);
* two sides on different quantities: name both quantities (e.g. `longer` compares length, while `2 hours` measures time), for both the "which is longer" form and the "is A longer than B" form.

The existing named refusals (`which is shorter, 2 hours or 90 minutes?` and `is gold heavy`) stay as they are.

### 2.3 The three classes and their 12 questions

Each class has four differently worded questions. Scoring checks the declared words in the answer (lowercase substrings) and the declared verdict (answered with the clause, or refused with the named words).

| class | key | question | declared outcome | required words |
|---|---|---|---|---|
| row-comparison-clause | `c-1` | is gold heavier than carbon | answered | `gold`, `carbon`, `mass scale`, `u`, `element:atomic_weight_u` |
| row-comparison-clause | `c-2` | is water heavier than carbon | answered | `water`, `carbon`, `mass scale`, `u`, `molecule:molar_mass_u`, `element:atomic_weight_u` |
| row-comparison-clause | `c-3` | order atomic_radius_pm of carbon and covalent_radius_pm of carbon | answered | `carbon`, `length scale`, `pm`, both field names |
| row-comparison-clause | `c-4` | order ionization_energy_eV of H and homonuclear_bde_kJ_per_mol of H | answered | `H`, `molar energy scale`, `kJ/mol`, both field names |
| measure-comparison-clause | `c-5` | which is heavier: 1 kg or 900 g | answered | `1 kg`, `900 g`, `mass scale`, `kilogram`, `gram` |
| measure-comparison-clause | `c-6` | which is longer: 2 km or 1500 m | answered | `2 km`, `1500 m`, `length scale`, `metre` |
| measure-comparison-clause | `c-7` | is cold in stellar_surface hotter than hot in tea | answered | `cold in stellar_surface`, `hot in tea`, `temperature scale`, `K` |
| measure-comparison-clause | `c-8` | is hot in tea as hot as hot in tea | answered | `hot in tea`, `temperature scale`, `K` |
| missing-reference-refusal | `c-9` | which is heavier, gold or this box | refused by name | `box`, `mass` |
| missing-reference-refusal | `c-10` | is this box heavier than gold | refused by name | `box`, `mass` |
| missing-reference-refusal | `c-11` | is 1 kg heavier than 900 | refused by name | `900`, `unit` |
| missing-reference-refusal | `c-12` | is 2 hours longer than 90 minutes | refused by name | `length`, `time` |

The pass mark is declared before measurement: **8 of 8 answered comparisons carry the declared reference clause, 4 of 4 refusals name the missing reference, 0 confident-wrong**.

### 2.4 Measurement and stored report

* New module `glm_universal/evaluation/comparison_reference.py` declares the three classes, the 12 questions, the pass mark, the scoring, the tally and the render, in the shape of `evaluation/reach_tail.py`. Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`; the stored report goes to `src/glm_universal/_derived/comparison_reference_report.json` with the day 2026-12-22. The render prints the baseline reading beside the stored reading so the gain is visible.
* The reach probe is read live through `derive_dashboard.reach_on_the_question_path`. The stored scored sets are not re-taken unless a changed answer affects them; the added clause and the named refusals are checked against the existing fragments, and a changed old answer is reported as a finding.
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; that cache is a module cache, not a scored-set measurement.
* No held check runs; no Lean verification is claimed.

## 3. Files

* `studies/COMPARISON_REFERENCE_STUDY.md` — this study; `studies/COMPARISON_REFERENCE_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/coordinate_order.py` — the quantity and unit clause in the ordering sentence.
* `src/glm_universal/reasoning/measure_view.py` — the quantity and unit clause in the comparative answer.
* `src/glm_universal/runtime/semantic_plan.py` — the measure-comparison clause, the named missing-reference refusals, and the "is A longer than B" form of the measure comparison.
* `src/glm_universal/evaluation/comparison_reference.py` — the declared 12-question set, scoring and report.
* `src/glm_universal/tests/test_comparison_reference.py` — focused tests for the clause, the named refusals and the report.
* `src/glm_universal/_derived/comparison_reference_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record, the benefit note and the next-task note.

## 4. The result

All figures below are measured after pre-registration on 22 December 2026.

### 4.1 The reference clause (C2, C3)

* `coordinate_order.Comparison.sentence` now names the declared quantity, unit and scale: same scale "both read on the mass scale in u on the element:atomic_weight_u scale"; converted or cross-scale "compared on the mass scale in u by the declared conversions ...". A scale the conversion table does not declare keeps the old sentence and names no guessed quantity. The ordering sentence also names a row by its declared name, as in "carbon (C)".
* `_compute_measure_compare` appends "; compared on the mass scale" (or length) from the declared unit table.
* `Session._solve_comparative` appends "; compared on the temperature scale in K" from the comparison-class register.
* Four row questions and four measure questions each answer with the clause and the same verdict as before; 8/8 correct.

### 4.2 The named refusals (C4)

* `frame_missing_reference` refuses a comparison with one readable side and one side that has no reading in the wanted quantity, naming the missing side and the quantity: "'this box' has no mass reading on a declared scale, so it cannot be compared with 'gold'".
* A bare number with no unit is refused by name: "'900' carries no unit, so it cannot be read on the mass scale and compared with '1 kg'".
* Two sides on different quantities already refuse with both quantities named ("'longer' compares length, while 2 hours measures time"); the router now skips `nl_composition` for a sentence with " than " so that named refusal is the verdict instead of a judge-word refusal about "minute". `nl_composition.py` is not edited.
* All 4 refusal questions return the declared words; `which is shorter, 2 hours or 90 minutes?` and `is gold heavy` give their existing named refusals unchanged.

### 4.3 The three classes (C5)

`evaluation/comparison_reference.py` declares the 12 questions and the pass mark. The stored `_derived/comparison_reference_report.json` dated 2026-12-22 reads:

| measure | baseline | stored |
|---|---|---|
| answered with the reference clause | 0/8 | 8/8 |
| refusals named | 1/4 | 4/4 |
| confident-wrong | 0/12 | 0/12 |
| classes | 0/4, 0/4, 1/4 | 4/4, 4/4, 4/4 |

Pass mark met: yes; mismatches: none.

### 4.4 Probe, exactness, tests and scope (C6, C7)

* Reach probe: 33 correct, 0 wrong, 1 refused (`nl-unknown`) of 34; 34/34 paraphrases stable.
* Every old wordings control and every old comparison verdict stays; `what is 0.5 as a fraction?` stays refused; the out-of-scope domain mismatch stays refused; no label or iron catch test record is edited. The iron catch test stays declared as `55.84` against `55.845` (D-021).
* Exactness: 0 float sites and 0 certain float divisions in `runtime/semantic_plan.py`, `runtime/session.py`, `runtime/router.py`, `reasoning/coordinate_order.py` and `evaluation/comparison_reference.py`.
* Focused tests: `test_comparison_reference.py` 13 pass; together with `test_semantic_plan.py` 45 tests and 17 subtests pass; the combined comparison run passed `test_coordinate_order.py`, `test_comparative.py`, `test_scale_conversion.py` and `test_reach_forms.py`. A wider run showed pre-existing `test_nl_composition.py` failures (harvest counts 1863 against the hard-coded 1704 and a stale stored module measurement); `nl_composition.py` has no diff this round.
* Typed-plans cache refreshed: digest `6fcbcae1...a71c64`.
* Document checks: `study_manifest --check` (349 studies, current), `brief --check`, `dates`, `intake check` (66 records, 0 errors, 17 notes) and `git diff --check` all pass. No held check ran and no Lean claim is made.

### 4.5 Checks, benefit and next task (C8)

All six records are updated: this study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`. The work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f`.

## 5. Controls and refusals

* **No-guess control.** Every answer comes from a held register row, the declared unit table, the declared scale-conversion table, or a comparison class's exact rational magnitude. A quantity is named only when a declared table names it. No label is guessed.
* **Exactness control.** Every value is an exact integer or rational and every gap is an exact rational; no float is built.
* **Reference control.** Every answered comparison in the set carries the declared clause; a comparison with no quantity or scale declared is not given a guessed quantity.
* **Named-refusal control.** Each of the four missing-reference questions must return its declared words; the two existing named refusals stay as they are.
* **No-change control.** The reach probe, the comparison verdicts, the stored reports, the iron catch test label and every held-out/stress/adversarial label are unchanged; no held check runs.

## 6. The next upcoming development tasks, and the benefit note

**How this round will help the GLM.** A comparison answer becomes checkable: a reader can see what is compared, of what quantity and on which scale and unit, and a refusal says which part of the reference is missing. It keeps the exact values and declared tables the tree already has and adds only the explicit reference. That closes the "compared to what?" gap named by the owner without adding a guess.

**Why the next development task is next.** After this study, a comparison answer carries its reference. The owner now asks whether the Stepwise Planner and the other multi-step processes are still sound after the recent changes. The GLM should work through questions that need more than one step, recall or an easy answer. It needs chain-of-thought loops and use of the tools the repository already gives it. A health check of those paths is therefore the next development task. Task 1 stays paused by the owner's review, and owner decisions Q-002 (standing-check release) and Q-003 (Lean build record) and the parked owner items stay parked.

Next upcoming development tasks (the held document and figures checks are not on this list):

1. **Stepwise Planner and multi-step health check** (next): pre-register a study that measures the Stepwise Planner and the other multi-step paths (planner loop, carried-read chain, typed ladder, tool routes) on declared multi-step questions: how many steps each takes, whether it uses the declared tools, whether a loop can recover from a wrong branch, and where it refuses. Report the current failure modes and the largest gap to chain-of-thought work.
2. **Scale and calibration pre-registration**: list candidate real measurements and what each would test, starting from the tick-budget question; only claims that can fail are admitted.
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
