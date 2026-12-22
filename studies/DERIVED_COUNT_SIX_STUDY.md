# Growing the derived count honestly, part 6: the remaining Task 3 exact computed answers

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring seventeen new records for the remaining exact computed answers of the Task 3 classes (three temperature conversions, three compound-feet answers, three measured comparisons, three medians, three rational square roots and two isotope atomic masses) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** The ledger reads **table 1, addressed 3, derived 57 of 61 (93.44 %)**; the derive rule reads **49 of 49**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The seventeen new records match the remaining live Task 3 answers (temperature 32, 77 and 100; compound totals 10000/127, 9000/127 and 30 inches; measured comparison difference 0, 2667/1250 m and 603504/125 m; medians 7, 5 and 3; square roots 3, 12 and 5; oxygen-16 and uranium-235 masses). Reach is unchanged: question path 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

**Deciding figure.** The round ledger reads **derived 57 of 61 (93.44 %)** and the derive rule reads **49 of 49**, with 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**, all 49 records re-derived in fresh interpreters.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 445 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 6, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 to 5 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439; [`DERIVED_COUNT_THREE_STUDY.md`](DERIVED_COUNT_THREE_STUDY.md), Phase 442; [`DERIVED_COUNT_FOUR_STUDY.md`](DERIVED_COUNT_FOUR_STUDY.md), Phase 443; [`DERIVED_COUNT_FIVE_STUDY.md`](DERIVED_COUNT_FIVE_STUDY.md), Phase 444) raised the round ledger from derived 10 of 14 to **derived 40 of 44 (90.90 %)** and the derive rule to 32 of 32. Part 5 added one record for each of the six calculated Task 3 classes. The owner asked to continue Task 1 in the next small batch with fresh-interpreter records for the remaining Task 3 computed answers.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 40 of 44 (90.90 %) |
| derive rule | 32 of 32 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `d9f34e72298c428811714fe7409fc4862670f62606c8e072bb254054377747ba` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |

This round is **part 6** and adds seventeen records for the remaining distinct computed answers of the six calculated Task 3 classes:

1. **Temperature conversion** (3): 0 C in F = 32, 25 C in F = 77, and 212 F in C = 100.
2. **Compound feet and inches** (3): 2 metres = 6 feet 6.74 inches (exact total 10000/127 inches), 1.8 metres = 5 feet 10.87 inches (exact total 9000/127 inches), and 30 inches = 2 feet 6 inches (exact total 30 inches).
3. **Measured quantity comparison** (3): a kilogram of feathers and a kilogram of steel have difference 0 (the same weight); 7 feet = 2.1336 metres is longer than 2 metres (exact 2667/1250 m); 3 miles = 4828.032 metres is shorter than 5 kilometres (exact 603504/125 m).
4. **Median** (3): median of 3, 9, 7 = 7; median of 10, 2, 5 = 5; median of 1, 3, 3, 9 = 3.
5. **Rational square root** (3): square root of 9 = 3; square root of 144 = 12; square root of 25 = 5.
6. **Isotope atomic mass** (2): oxygen-16 = 1489916863655/93149410242 u = 15.994915 u; uranium-235 = 3649033880845/15524901707 u = 235.043928 u.

The second carbon-14 question of the isotope class ("what is the atomic mass of carbon-14?") is the same computation as the first and is already backed by the part 5 record `isotope-mass-carbon-14`; no duplicate record is added. After this batch all 24 answerable Task 3 computed questions are backed by fresh-interpreter records (23 distinct records, with the two carbon-14 questions sharing one).

The table row and the three addressed rows stay recall and are not reclassified; the existing 44 rows keep their text, order and class.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the stored reach and scored reports are not retaken or edited.

## 1. Why these seventeen rows, and why honesty allows them

Each answer is a computed result of a Task 3 class, not a field read from a register row:

* **Temperature conversions** apply the exact definitions `F = 9/5 C + 32` and `C = 5/9 (F - 32)`; no register holds 32, 77 or 100.
* **Compound feet and inches** divide the length by the exact 1959 inch factor 254/10000 metre and split whole feet and inches: 2 metres gives exact 10000/127 inches, 1.8 metres gives exact 9000/127 inches, and 30 inches gives exact 30 inches; the displayed 6 feet 6.74 inches, 5 feet 10.87 inches and 2 feet 6 inches follow from those exact totals.
* **Measured quantity comparisons** convert both sides to the shared canonical unit with the exact unit table: 1 kg minus 1 kg is 0, 7 feet times 3048/10000 m per foot is 2667/1250 m (greater than 2 m), and 3 miles times 1609344/1000 m per mile is 603504/125 m (less than 5000 m).
* **Medians** sort the exact numbers and return the middle value or the mean of the two middle values: 7, 5 and 3.
* **Rational square roots** take the exact integer square roots and check that each squares back to the original number: 3, 12 and 5.
* **Isotope atomic masses** are derived, not recalled: `A + Delta / (1 u c^2)` with the AME2020 mass excess and the CODATA 2018 constant `931494.10242 keV` gives the exact rational masses for oxygen-16 and uranium-235.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 44 rows keep their text, order and class.

## 2. The questions

* **M1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **M2.** Do seventeen new declared records exist for the remaining Task 3 exact computed answers — the values in §4.1 — and does each value match the live stack answer and its exact output?
* **M3.** Does `derive_rule.verify` return `derived` for all 49 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **M4.** Does the ledger now read derived 57 of 61 (93.44 %), with table 1 and addressed 3 unchanged, and does every derived row name its fresh-interpreter check?
* **M5.** Do the controls hold: a planted square-root record with value 13 instead of 12 is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **M6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **M7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 57; no held check runs and no Lean verification is claimed?
* **M8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **M1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | met — committed as `c00f41df` before code; baseline measured on the clean tree (ledger derived 40 of 44, rule 32 of 32, cache fresh digest `d9f34e72...747ba`) |
| **M2** | seventeen new declared records from live answers | the seventeen records exist with the exact values of §4.1; each matches the live stack answer and exact output; the duplicate carbon-14 wording shares its existing record | met — all seventeen records exist with the values in §4.1 and match the live answers and exact expected values; the second carbon-14 wording uses the single existing `isotope-mass-carbon-14` record |
| **M3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 49 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing record values unchanged | met — `derive_rule.count()` reads 49 of 49 with 0 refused; all seventeen new records returned `derived` with their exact values; `derive_tasks.tally()` stays 6 / 24 / 0 of 30; existing 32 values unchanged |
| **M4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 57 of 61 (93.44 %), each derived row naming its fresh-interpreter check; existing 44 rows unchanged in class and order | met — ledger table 1, addressed 3, derived 57 of 61 (93.44 %); the seventeen new rows cite their records and the 44 earlier rows keep class and order |
| **M5** | controls and refusals | planted square-root value 13 refused, no-script record refused, float value refused, rule's own 4 checks hold | met — `planted-sqrt-one-away` refused with rederived 12 and `disagrees`; no-script and float controls refused; `derive_rule.check()` holds 4 of 4 marks |
| **M6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | met — question path 33 correct, 0 wrong, 1 refused, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong and 31 stable; typed planner 23; derive 14 / table 9; stored reach and scored reports and the iron catch test untouched |
| **M7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 57; no held check or Lean claim | met — 0 float sites and 0 certain float divisions in `derive_rule.py` and `blockers.py`; 50 tests pass; cache fresh at `faculty.derived_count` 57 (digest `cdccf782...432ffd`); no held check ran and no Lean claim |
| **M8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | met — study marks and §7, STATUS, WHITEBOARD, WORK, tests README and manifest updated; next tasks listed in §8; committed and pushed |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The seventeen new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the live question and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | live answer | exact value | premises |
|---|---|---|---|
| `temperature-0c-to-fahrenheit-32` | `0 degrees Celsius = 32 degrees Fahrenheit` | `32` | `C = 0` |
| `temperature-25c-to-fahrenheit-77` | `25 degrees Celsius = 77 degrees Fahrenheit` | `77` | `C = 25` |
| `temperature-212f-to-celsius-100` | `212 degrees Fahrenheit = 100 degrees Celsius` | `100` | `F = 212` |
| `compound-feet-2m-total-inches` | `2 metres = 6 feet 6.74 inches (6.5617 feet total)` | `10000/127` | `length = 2`, `metre = 1`, `inch = 254/10000` |
| `compound-feet-1-8m-total-inches` | `1.8 metres = 5 feet 10.87 inches (5.9055 feet total)` | `9000/127` | `length = 9/5`, `metre = 1`, `inch = 254/10000` |
| `compound-feet-30in-total-inches` | `30 inches = 2 feet 6 inches (2.5000 feet total)` | `30` | `inches = 30` |
| `measured-compare-feathers-steel-difference-0` | `the same weight: a kilogram of feathers and a kilogram of steel are equal` | `0` | `feathers = 1`, `steel = 1`, `kg_factor = 1` |
| `measured-compare-7ft-in-m` | `7 feet is longer than 2 metres ... 7 feet = 2.1336 metres` | `2667/1250` | `feet = 7`, `foot_in_metres = 3048/10000`, `metre = 1` |
| `measured-compare-3mi-in-m` | `yes, 5 kilometres is longer than 3 miles ... 3 miles = 4828.032 metres` | `603504/125` | `miles = 3`, `mile_in_metres = 1609344/1000`, `metre = 1` |
| `median-3-9-7` | `median of 3, 9, 7 = 7` | `7` | `values = 3,9,7` |
| `median-10-2-5` | `median of 10, 2, 5 = 5` | `5` | `values = 10,2,5` |
| `median-1-3-3-9` | `median of 1, 3, 3, 9 = 3` | `3` | `values = 1,3,3,9` |
| `sqrt-9` | `the square root of 9 is 3` | `3` | `numerator = 9`, `denominator = 1` |
| `sqrt-144` | `the square root of 144 is 12` | `12` | `numerator = 144`, `denominator = 1` |
| `sqrt-25` | `the square root of 25 is 5` | `5` | `numerator = 25`, `denominator = 1` |
| `isotope-mass-oxygen-16` | `atomic mass of 16O = 15.994915 u ... 16 + (-4737.00217)/931494.10242` | `1489916863655/93149410242` | `A = 16`, `mass_excess_keV = -473700217/100000`, `u_energy_keV = 93149410242/100000` |
| `isotope-mass-uranium-235` | `atomic mass of 235U = 235.043928 u ... 235 + (40918.782)/931494.10242` | `3649033880845/15524901707` | `A = 235`, `mass_excess_keV = 40918782/1000`, `u_energy_keV = 93149410242/100000` |

The re-derivation scripts compute each value from these premises alone: temperature by the exact conversion formula, compound feet by exact division by the inch factor and whole-feet assertion, measured comparison by exact canonical conversion and the ordering assertion, median by sorting and the middle rule, square root by exact integer square roots and the square-back assertion, and isotope mass by `A + Delta / u_energy`.

A focused test asks all seventeen questions through `ask_routed`, checks the answer fragments, and holds each record to the live answer's exact output; it also checks each plan's `faculty` is `derive`, and that the second carbon-14 question shares `isotope-mass-carbon-14`.

### 4.2 The ledger, share and rule

`faculty_ledger()` gains seventeen rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id. The existing 44 rows keep their text, order and class. The ledger then holds **61 rows: table 1, addressed 3, derived 57**; `derive_dashboard.share` reads `57/61` and `93.44` (truncated to two places). `derive_rule.verify` reads **49 of 49**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted square-root record with value 13 instead of 12 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 49 of 49; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 44 rows keep their classes and order; the 32 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_SIX_STUDY.md` — this study; `studies/DERIVED_COUNT_SIX_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the seventeen new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — seventeen new rows in `faculty_ledger`; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 49 records, their values against the live stack, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

The seventeen records were added after the pre-registration commit, and all 8 marks M1–M8 are met. The ledger reads **table 1, addressed 3, derived 57 of 61 (93.44 %)**; the derive rule reads **49 of 49**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The seventeen new records match the remaining live Task 3 answers (temperature 32, 77 and 100; compound totals 10000/127, 9000/127 and 30 inches; measured comparison difference 0, 2667/1250 m and 603504/125 m; medians 7, 5 and 3; square roots 3, 12 and 5; oxygen-16 and uranium-235 masses). Reach is unchanged: the question path reads 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

* **Pre-registration.** `DERIVED_COUNT_SIX_STUDY.md` and its manifest were committed as `c00f41df` before any code change, with the baseline of §0 measured on the clean tree at ledger derived 40 of 44 (90.90 %), rule 32 of 32 and the fresh cache digest `d9f34e72...747ba`.
* **The seventeen records.** Each record re-derived its exact value in a fresh interpreter from the premises in §4.1: the three temperature conversions (32, 77, 100); the three compound-feet exact totals (10000/127, 9000/127 and 30 inches) with the whole-feet checks (6, 5 and 2); the three measured comparisons (difference 0 for 1 kg and 1 kg; 2667/1250 m greater than 2 m; 603504/125 m less than 5000 m); the three medians (7, 5, 3); the three rational square roots (3, 12, 5) with the square-back checks; and the two isotope masses from `A + Delta/(1 u c^2)` (oxygen-16 1489916863655/93149410242 u and uranium-235 3649033880845/15524901707 u). The live question path returned all the declared answers and exact expected values, each with plan faculty `derive`; the second carbon-14 wording returned the same expected value and shares the existing `isotope-mass-carbon-14` record.
* **Rule, ledger and tasks.** `derive_rule.count()` reads 49 of 49 with 0 refused; `faculty_ledger()` holds 61 rows: table 1, addressed 3, derived 57; `share` reads `57/61` and `93.44` (truncated to two places); `derive_tasks.tally()` stays 6 derived / 24 held / 0 refused of 30. The existing 32 records and 44 rows keep their values, class and order.
* **Controls.** A planted square-root record with value 13 instead of 12 is refused with rederived 12; the no-script record and the float value are refused; `derive_rule.check()` holds 4 of 4 marks.
* **Cache and tests.** The blockers cache was re-taken with `tools blockers --write`; its digest is `cdccf782b2c0b138b920f382a14ec333187aa37b4a0bdebad7c7da8dae432ffd`, fresh, at `faculty.derived_count` 57. Focused tests `test_derive_rule.py` (24), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **50 tests** in 162.62 s. Both touched modules have 0 float sites and 0 certain float divisions.
* **Reach and holds.** Live reach is unchanged: question path 33 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable; grammar alone 2 correct, 1 wrong, 31 refused, 31 stable; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched. No held check ran, and no Lean verification is claimed.
* **Scope.** Changed modules: `derive_rule.py`, `blockers.py`, `_data/blockers.json`, two test files, tests README, this study and its manifest, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`. No runtime module and no probe question or pass mark changed.

## 8. The next upcoming development tasks

After Task 1 part 6, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example the derivation census engine by engine), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
