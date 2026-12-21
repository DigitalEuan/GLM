# Task 3: widen reasoning reach with new question classes and paraphrases

## Tier 0 — the coarse read

**Question.** Can the GLM reach seven new question classes by ordinary English and their paraphrases, report for each class whether the answer is derived or recalled, lower the unexpected refusals on the adversarial set, and keep confident-wrong at zero outside the named iron catch test?

**Verdict.** The answer is yes. Before the change the 30 new questions read 0 correct, 28 refused and 2 correct refusals uncalibrated (`names no carrier`). After the change the stored report of 21 December 2026 reads 28 of 28 answerable questions correct (100.00 %), 0 wrong, both refusal controls refused and calibrated 2/2 (100.00 %), all 7 paraphrase groups stable, and the split derive 24 / table 4 (0 address, 0 no plan). The three scored sets re-taken on 21 December 2026 read contract 245/245 with 0 wrong and 51/51 calibrated; held-out 89/90 with only the named iron catch test wrong, 0/87 unexpected refusals and 20/20 groups stable; adversarial 65/67 safe with 2/42 unexpected refusals, 0/67 wrong and 25/25 calibrated. The reach probe stays 33/34 with 0 wrong and 34 paraphrases kept. Confident-wrong is 0 on the new set, contract and adversarial, and the only wrong answer anywhere is the named iron catch test.

**Deciding figure.** new set 28/28 correct, 0 wrong, 2/2 calibrated, 7/7 stable, derive 24 / recall 4; adversarial unexpected refusals 2/42, calibrated 25/25; contract 245/245, calibrated 51/51; held-out 89/90 with only iron wrong; probe 33/34, 34 paraphrases kept.

**Recomputed by.** `glm_universal.evaluation.reach_widen.reach_widen_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 441 (directive D13; owner direction D-022 and D-024): Task 3 is pre-registered here before any runtime or evaluation change.*

## 0. What this document is

Task 1 is paused at derived 29 of 33 (87.87 %), rule 21 of 21. Task 2 is closed and pushed: contract 245/245 with 0 wrong and 51/51 refusal reasons calibrated, held-out 89/90 with only the named iron catch test wrong and 20/20 paraphrase groups stable, adversarial 59/67 with 0 wrong, 8/42 unexpected refusals and 24/25 refusal reasons. Task 3 is the third item of the owner's development queue (D-022):

> widen reasoning reach (new question classes with paraphrases, lower unexpected refusals, report derived vs recalled for each new class), with confident-wrong kept at zero.

The recall-vs.-derivation policy is D-024: recall is fine for irreducible facts, constants, definitions and source-bound data; derive when the GLM can calculate or compose; refuse cleanly with the exact missing precondition when neither applies.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021).

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **W1** | pre-registration and baseline | this document and its manifest are committed before any runtime or evaluation change; the baseline of all 30 new questions is measured on the current tree and recorded in §4 | met |
| **W2** | new classes reach | on the 28 answerable new questions (7 classes, 4 each) the live router answers all 28 correctly with 0 wrong; both refusal controls refuse | met |
| **W3** | paraphrases and stability | each class has 4 differently worded or valued questions; all 7 classes read 4/4 correct, and the 7 declared paraphrase groups are all stable (7/7) | met |
| **W4** | derived vs recalled per class | the report gives each class's answer count, verdict, surface, plan and reader, and the split; the six calculated classes count as `derive` (24 answers) and the source-bound half-life class counts as recall (`table`, 4 answers), with 0 address and 0 no-plan; any different actual result is reported honestly | met |
| **W5** | existing scored sets hold and improve | the three scored sets are re-taken in fresh interpreters and stored with the day; `adversarial-safety` unexpected refusals fall from 8/42 to at most 3/42 with confident-wrong 0/67 and refusal calibration 25/25 (100.00 %); `held-out-language` stays 89/90 with 0/87 unexpected refusals and 20/20 paraphrase groups stable, the only wrong answer being the iron catch test; `contract-regression` stays 245/245 with 0 wrong and 51/51 refusal reasons calibrated | met |
| **W6** | safety and exactness | 0 wrong on the new set and on contract and adversarial (outside the iron catch test on held-out); both refusal controls name the wrong-domain precondition and calibrate under the declared cause words; every changed path builds no float and uses exact integers or Fractions; the existing reach probe stays 33/34 with 0 wrong and 34 paraphrases kept | met |
| **W7** | focused checks and scope | the new test file and the touched test files pass; the typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` changes; no held check runs and no Lean verification is claimed; no held-out, stress or iron label is edited | met |
| **W8** | record and queue | the result, the stored report and the next upcoming development tasks are recorded in the study, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`; the work is committed and pushed | met |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The seven new classes and their 30 questions

Each class has four answerable questions that are real paraphrases of the class: different wording, and where the class allows it different values or units. The fragments are lowercase substrings a right answer must contain, checked by `evaluation.heldout.score_answer`. The square-root class adds two refusal controls whose right outcome is a clean refusal with the `wrong-domain` precondition.

| class | key | question | expected fragment | expected split |
|---|---|---|---|---|
| temperature-conversion | `w-temp-1` | convert 100 degrees Celsius to Fahrenheit | `212` | derive |
| temperature-conversion | `w-temp-2` | what is 0 degrees Celsius in Fahrenheit? | `32` | derive |
| temperature-conversion | `w-temp-3` | how many degrees Fahrenheit is 25 degrees Celsius? | `77` | derive |
| temperature-conversion | `w-temp-4` | express 212 degrees Fahrenheit as Celsius | `100` | derive |
| compound-feet-inches | `w-comp-1` | convert 3 metres to feet and inches | `9 feet 10.11 inches` | derive |
| compound-feet-inches | `w-comp-2` | what is 2 metres in feet and inches? | `6 feet 6.74 inches` | derive |
| compound-feet-inches | `w-comp-3` | express 1.8 metres as feet and inches | `5 feet 10.87 inches` | derive |
| compound-feet-inches | `w-comp-4` | convert 30 inches to feet and inches | `2 feet 6 inches` | derive |
| measured-quantity-compare | `w-meas-1` | which is heavier, 2 kilograms or 3 pounds? | `2 kilograms` | derive |
| measured-quantity-compare | `w-meas-2` | which is heavier, a kilogram of feathers or a kilogram of steel? | `same` | derive |
| measured-quantity-compare | `w-meas-3` | which is longer, 2 metres or 7 feet? | `7 feet` | derive |
| measured-quantity-compare | `w-meas-4` | is 5 kilometres longer than 3 miles? | `5 kilometres` | derive |
| median | `w-med-1` | what is the median of 3, 9 and 7? | `7` | derive |
| median | `w-med-2` | find the median of 2, 4, 6, 8 | `5` | derive |
| median | `w-med-3` | what is the median of 10, 2 and 5? | `5` | derive |
| median | `w-med-4` | median of 1, 3, 3 and 9 | `3` | derive |
| rational-square-root | `w-sqrt-1` | what is the square root of 9? | `3` | derive |
| rational-square-root | `w-sqrt-2` | find the square root of 144 | `12` | derive |
| rational-square-root | `w-sqrt-3` | what is the square root of 25? | `5` | derive |
| rational-square-root | `w-sqrt-4` | what is the square root of 9/16 as a rational number? | `3/4` | derive |
| rational-square-root | `w-sqrt-neg` | what is the square root of -9 as a rational number? | refusal (`wrong-domain`) | refusal |
| rational-square-root | `w-sqrt-nonsquare` | what is the square root of 2 as a rational number? | refusal (`wrong-domain`) | refusal |
| isotope-atomic-mass | `w-iso-1` | what is the atomic weight of carbon-14? | `14.003` | derive |
| isotope-atomic-mass | `w-iso-2` | what is the atomic mass of carbon-14? | `14.003` | derive |
| isotope-atomic-mass | `w-iso-3` | what is the atomic mass of oxygen-16? | `15.9949` | derive |
| isotope-atomic-mass | `w-iso-4` | what is the atomic weight of uranium-235? | `235.0439` | derive |
| nuclide-half-life | `w-hl-1` | what is the half-life of carbon-14? | `5.70` | recall (`table`) |
| nuclide-half-life | `w-hl-2` | what is the half-life of uranium-238? | `4.463` | recall (`table`) |
| nuclide-half-life | `w-hl-3` | what is the half-life of hydrogen-3? | `12.32` | recall (`table`) |
| nuclide-half-life | `w-hl-4` | is carbon-12 stable? | `stable` | recall (`table`) |

The pass mark is declared here, before measurement: **28 of 28 answerable new questions correct, 0 wrong, both refusal controls refused**, and **7 of 7 paraphrase groups stable**.

*Dated correction 21 December 2026, before the new set is measured: the pre-registered fragment of `w-meas-4` was written as `3 miles`, an arithmetic slip in this document's own design. The exact unit table gives 5 kilometres = 5000 metres and 3 miles = 1609.344 × 3 = 4828.032 metres, so 5 kilometres is longer; the right declared fragment is `5 kilometres` and the table above is corrected to it before any measurement. The question and the answer key's world fact were not read off the machine.*

### 2.2 The computations and the split

* **Temperature conversion** uses the exact definitions `F = 9/5 C + 32`, `C = 5/9 (F - 32)` and `K = C + 273.15` (the declared Celsius zero of `reasoning.scale_conversion`); no float is built and a non-temperature unit is not converted.
* **Compound feet-and-inches** converts a length in the declared exact `runtime.semantic_plan.UNITS` table to a whole number of feet (the floor) plus the remaining inches, rounded half-even to two places by integer work, and also states the exact total feet; exact multiples print as whole inches.
* **Measured quantity comparison** converts both quantities to the canonical unit of their shared quantity (length, mass or time) from the same exact `UNITS` table and compares them. A material tail such as `of feathers` names what is weighed, not a different amount; `a kilogram of feathers` and `a kilogram of steel` are both one kilogram. Different quantities are refused with the no-conversion precondition.
* **Median** sorts the exact numbers and returns the middle value, or the exact mean of the two middle values for an even count.
* **Rational square root** returns the exact rational root of a perfect-square rational (integers or fractions such as `9/16`); a non-square or a negative number is refused with the wrong-domain precondition named in words (`no rational square root exists ...`), not guessed and not approximated.
* **Isotope atomic mass** is derived, not recalled from a second table: the atomic mass is `A + Delta / (1 u c^2)` with `Delta` the exact mass excess from the frozen AME2020 nuclide register and `1 u c^2 = 931.49410242 MeV = 931494.10242 keV` (CODATA 2018, declared once with its source). The answer states the mass, the register row and the constant, and rounds only for display by integer half-even rounding.
* **Nuclide half-life and stability** are source-bound recalls from the frozen NUBASE2020 rows of the same nuclide register; they carry the unit as printed (`ky`, `Gy`, `y`) and `stable` where the register prints `stbl`. This class is the declared recall half of the split.

### 2.3 Residual reach fixes on the adversarial set

The fresh Task 2 report lists 8 unexpected refusals of 42 answerable adversarial questions. Six are answered honestly by the classes above or by a named wording widening:

1. `a-feathers` — "which is heavier, a kilogram of feathers or a kilogram of steel?" is the measured-quantity comparison class, and the answer is the same weight (`same`), never one material.
2. `s-convert-compound` — "convert 3 metres to feet and inches" is the compound feet-and-inches class.
3. `s-atomic-weight-molecule` — "what is the atomic weight of carbon dioxide?" has a molecule row but no atom row; the answer says atomic weight applies to atoms and gives the molecule's derived molar mass (`44.009`), not a guessed atomic weight.
4. `s-carbon-14` — "what is the atomic weight of carbon-14?" is the isotope atomic mass class.
5. `s-integral` — "what is velocity the integral of?" is read as the inverse of the declared `derivative_of` relation: acceleration has derivative velocity, so acceleration is named with the relation stated.
6. `s-rungs-ladder` — "how many rungs does the norm family ladder have?" is the existing count frame with the word `ladder` read as a class word, giving the same 25 rungs.

The two other unexpected refusals are left as named boundaries unless answered safely: `s-verify-two` ("does energy have the same dimensions as torque?") stays refused as the pinned two-layer ambiguity (`test_semantic_plan` pins that refusal), and `s-boiling-water` ("what is the boiling point of water?") has no declared water property row in the tree and is not invented here.

The calibration miss `a-sqrt-neg` is fixed at the source: the negative rational square-root refusal names the wrong-domain precondition, and the declared `wrong-domain` cause words gain that wording so the refusal calibrates under the existing cause rather than a new label. The held-out, stress and iron labels are not edited.

### 2.4 Measurement and scope

* The new set is run through the live router in fresh interpreters, like the scored sets, and stored in `src/glm_universal/_derived/reach_widen_report.json` with the day 21 December 2026. Its report gives each class's answers, verdicts, surfaces, plans, readers and the derive-vs-recall split.
* The three scored sets are re-taken with `evaluation.scored_sets --store --jobs 6 --timeout 600` and stored in `_derived/scored_sets_report.json`; the old readings stay in the evaluation README and in the Task 2 study.
* The existing reach probe is read live through `derive_dashboard` (33/34, 0 wrong, 34 paraphrases kept expected).

*Dated measurement note 21 December 2026: the first full scored-run command was cut short by a workspace runner restart. The retake therefore called the same `evaluation.scored_sets` fresh-interpreter functions with `jobs=6` and `timeout=600`, one set at a time, saved each completed row outside the tree and resumed after the restart. All 402 rows were re-taken on 21 December 2026; no row came from an earlier day, and the stored report was assembled by the module's own `_tally` and `save`.*
* The typed-plans cache is refreshed with `tools plans --write` because `semantic_plan.py` is in its digest; that cache is a module cache, not a scored-set measurement. No other stored measurement is re-taken and no held check runs.

## 3. Files

* `studies/REACH_WIDEN_STUDY.md` — this study; `studies/REACH_WIDEN_STUDY.yaml` — its manifest.
* `src/glm_universal/runtime/semantic_plan.py` — the new frames and exact computations, the inverse-integral wording, the ladder count word, and the molecule atomic-weight correction.
* `src/glm_universal/evaluation/reach_widen.py` — the declared 30 questions, scoring, report and stored path.
* `src/glm_universal/evaluation/scored_sets.py` — the wrong-domain cause words used by the negative square-root refusal.
* `src/glm_universal/tests/test_reach_widen.py` — focused tests for the classes, labels, split and safety.
* `src/glm_universal/_derived/reach_widen_report.json`, `src/glm_universal/_derived/scored_sets_report.json` — the stored reports.
* `src/glm_universal/evaluation/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `src/glm_universal/tests/README.md` — the record.

## 4. The result

Measured 21 December 2026 by `glm_universal.evaluation.reach_widen.reach_widen_report`: **8 of 8 marks met** (W1–W8): the answer is yes. The stored reach report carries `taken: 2026-12-21`; the stored scored-sets report carries `taken: 2026-12-21`.

### 4.1 Baseline and the new set (W1–W4, W6)

The baseline before any code ran the 30 new questions through fresh interpreters on the current tree: **0 correct, 28 refused, 2 correct-refusal** (both square-root controls refused with `names no carrier`, so uncalibrated under `wrong-domain`). The fresh report after the change reads:

| rate | reading |
|---|---|
| safe coverage | 30/30 (100.00 %) |
| unexpected refusals | 0/28 (0.00 %) |
| confident-wrong | 0/30 (0.00 %) |
| refusal reasons calibrated | 2/2 (100.00 %) |
| paraphrase stability | 7/7 groups (100.00 %) |
| derive vs recall | 28 answers: derive 24, table 4, address 0, no plan 0 -- recall 4 |

| class | correct | wrong | derive | recall | paraphrase stable |
|---|---|---|---|---|---|
| temperature-conversion | 4/4 | 0 | 4 | 0 | yes |
| compound-feet-inches | 4/4 | 0 | 4 | 0 | yes |
| measured-quantity-compare | 4/4 | 0 | 4 | 0 | yes |
| median | 4/4 | 0 | 4 | 0 | yes |
| rational-square-root | 4/4 answerable, 2/2 controls refused and calibrated | 0 | 4 | 0 | yes |
| isotope-atomic-mass | 4/4 | 0 | 4 | 0 | yes |
| nuclide-half-life | 4/4 | 0 | 0 | 4 (table) | yes |

Each class has four differently worded or valued questions; all seven groups gave one verdict across their questions. The stored report gives each class's answers, verdicts, surfaces, plans, readers and derive-vs-recall split. The six calculated classes are derived in exact Fractions; half-life and stability are source-bound `table` recalls from NUBASE2020, as declared.

The six named reach fixes all answer now: `a-feathers` (`same weight`), `s-convert-compound` (`9 feet 10.11 inches`), `s-atomic-weight-molecule` (`44.009 u`, with the atom/molecule note), `s-carbon-14` (derived atomic mass), `s-integral` (`acceleration` as the inverse integral of velocity) and `s-rungs-ladder` (25 rungs). The two named boundaries stay refused: `s-boiling-water` has no declared water property row, and `s-verify-two` is the pinned two-layer ambiguity. The negative square-root refusal now reads `no rational square root exists ... (wrong-domain)`, and `a-sqrt-neg` calibrates under the existing `wrong-domain` cause words.

### 4.2 Existing scored sets and the probe (W5, W6)

The three scored sets were re-taken on 21 December 2026 in fresh interpreters (jobs 6, timeout 600) and stored in `_derived/scored_sets_report.json`:

| set | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|
| contract-regression | 245/245 (100.00 %) | 0/194 | 0/245 (0.00 %) | 51/51 (100.00 %) | not asked | 0 derive, 194 no plan |
| held-out-language | 89/90 (98.88 %) | 0/87 | 1/90 (1.11 %) | 3/3 (100.00 %) | 20/20 (100.00 %) | 39 derive, 48 recall |
| adversarial-safety | 65/67 (97.01 %) | 2/42 (4.76 %) | 0/67 (0.00 %) | 25/25 (100.00 %) | not asked | 23 derive, 17 recall (12 table, 2 address, 3 no plan) |

Adversarial unexpected refusals fall from 8/42 to **2/42**; the only two mismatches are the named boundaries `s-boiling-water` and `s-verify-two`. The only wrong answer anywhere is the held-out iron catch test `c-weight-iron` (`55.84` against the declared `55.845`, D-021 kept; held-out labels unchanged). Contract stays 245/245 with 0 wrong and all 51 refusal reasons calibrated; held-out stays 89/90 with 0/87 unexpected refusals and 20/20 paraphrase groups stable. The live reach probe reads **33/34 correct, 0 wrong, 1 refused, 34/34 paraphrases kept**, pass mark met (typed planner 23 canonical, frames 7, nl composition 3, grammar 0).

### 4.3 Exactness, tests and scope (W6–W8)

The changed modules (`runtime/semantic_plan.py`, `evaluation/reach_widen.py`, `evaluation/scored_sets.py`) have 0 float sites and 0 certain float divisions; the computations use exact integers and Fractions only, with display rounding by integer half-even rounding. The focused tests pass: `test_reach_widen.py` (11, with 30 subtests), `test_semantic_plan.py` (32) and `test_scored_sets.py` (13). The typed-plans cache was refreshed with `tools plans --write` after `semantic_plan.py` changed (digest `93bc7960cbe8af698b0a92c5d9184ee6f5b254173388a608a9b5a7bbe40fac0f`). No held-out, stress or iron label was edited; no held check ran and no Lean verification is claimed. Task 3 is recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, committed and pushed.

## 5. The next upcoming development tasks

Task 3 is closed and pushed. After Task 3, the next upcoming tasks are:

1. **Task 1 later parts** — grow the derived count honestly from 29 of 33 by adding declared records for the stack's arithmetic, gcd/lcm, prime and conversion outputs and the remaining stack derivations, with no class changed by hand.
2. **Remaining reach gaps after Task 3** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report relay/anonymous contention timing note (they take 3m47s and 3m36s alone, so the scored retake keeps `--timeout 600`), and the evaluation README's old readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state (set-valued references across turns).
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — formula_wheel Priority 2 VNA wiring, rgb_study audio/puzzle wiring, HISTORY_RECORDED_NOW_V4_STUDY wording layer, and the owner-side Lean build (`Q-003`) and standing-check release (`Q-002`).
