# Growing the derived count honestly, part 5: six Task 3 exact computed answers

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring six new records for exact computed answers of the Task 3 classes (temperature conversion, compound feet and inches, a measured comparison, a median, a rational square root and an isotope atomic mass) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** The ledger reads **table 1, addressed 3, derived 40 of 44 (90.90 %)**; the derive rule reads **32 of 32**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The six new records match live Task 3 answers (temperature 212, compound total inches 15000/127, 3 pounds 136077711/100000000 kg, median 5, square root 3/4 and carbon-14 mass 652196866358/46574705121 u). Reach is unchanged: question path 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

**Deciding figure.** The round ledger reads **derived 40 of 44 (90.90 %)** and the derive rule reads **32 of 32**, with 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**, all 32 records re-derived in fresh interpreters.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 444 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 5, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 to 4 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439; [`DERIVED_COUNT_THREE_STUDY.md`](DERIVED_COUNT_THREE_STUDY.md), Phase 442; [`DERIVED_COUNT_FOUR_STUDY.md`](DERIVED_COUNT_FOUR_STUDY.md), Phase 443) raised the round ledger from derived 10 of 14 to **derived 34 of 38 (89.47 %)** and the derive rule to 26 of 26. Task 3 is closed and pushed, and it added six calculated question classes whose answers are exact computed results. The owner asked to continue Task 1 in the next small batch with fresh-interpreter records for those new Task 3 answers.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 34 of 38 (89.47 %) |
| derive rule | 26 of 26 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `f3413713315c8955359817a2d96452360a98ce76417e6221dac467f7946ddb27` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |

This round is **part 5** and adds six declared records, one for each of the six calculated Task 3 classes:

1. `convert 100 degrees Celsius to Fahrenheit` → the temperature computation returns `100 degrees Celsius = 212 degrees Fahrenheit`; the declared record's exact value is **212**.
2. `convert 3 metres to feet and inches` → the compound-feet computation returns `9 feet 10.11 inches (9.8425 feet total)`; the declared record's exact value is the total inches **15000/127** (`9 feet plus 1284/127 inches`, rounded to 10.11 for display).
3. `which is heavier, 2 kilograms or 3 pounds?` → the measured comparison returns `2 kilograms is heavier than 3 pounds ... 3 pounds = 1.36077711 kilograms`; the declared record's exact value is the converted mass **136077711/100000000 kg**, which is less than 2 kg.
4. `find the median of 2, 4, 6, 8` → the median computation returns `5`; the declared record's exact value is **5**.
5. `what is the square root of 9/16 as a rational number?` → the rational square-root computation returns `3/4`; the declared record's exact value is **3/4**.
6. `what is the atomic weight of carbon-14?` → the isotope computation returns `atomic mass of 14C = 14.003242 u ... 14 + (3019.89328)/931494.10242`; the declared record's exact value is **652196866358/46574705121 u**.

The table row and the three addressed rows stay recall and are not reclassified; the existing 38 rows keep their text, order and class. The remaining answerable questions of these classes stay for a later part; this batch is one exact record per class.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the stored reach and scored reports are not retaken or edited.

## 1. Why these six rows, and why honesty allows them

Each answer is a computed result of a Task 3 class, not a field read from a register row:

* **Temperature conversion** is computed by `F = 9/5 C + 32` from the declared amount and the exact definition; no register holds 212.
* **Compound feet and inches** is computed from the exact 1959 yard-and-pound definitions: 3 metres times 1 / (254/10000) metre per inch gives the exact total inches 15000/127; the displayed 9 feet 10.11 inches and 9.8425 feet total follow by exact integer division and display rounding.
* **Measured quantity comparison** converts both sides to the shared canonical unit with the exact unit table: 3 pounds times 45359237/100000000 kg per pound gives 136077711/100000000 kg, which is less than 2 kg, so 2 kilograms is heavier.
* **Median** sorts the exact numbers and returns the mean of the two middle values, `(4 + 6)/2 = 5`.
* **Rational square root** takes the exact integer square roots of 9 and 16 and checks that they square back to the original numerator and denominator, giving `3/4`.
* **Isotope atomic mass** is derived, not recalled: `A + Delta / (1 u c^2)` with `A = 14`, the AME2020 mass excess `3019.89328 keV` and the CODATA 2018 constant `931494.10242 keV` gives the exact rational mass `652196866358/46574705121 u`, displayed as 14.003242 u.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 38 rows keep their text, order and class.

## 2. The questions

* **L1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **L2.** Do six new declared records exist for the live answers — temperature 212, compound total inches 15000/127, converted 3 pounds 136077711/100000000 kg, median 5, square root 3/4, and carbon-14 mass 652196866358/46574705121 u — and does each value match the live stack answer and its exact output?
* **L3.** Does `derive_rule.verify` return `derived` for all 32 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **L4.** Does the ledger now read derived 40 of 44 (90.90 %), with table 1 and addressed 3 unchanged, and does every derived row name its fresh-interpreter check?
* **L5.** Do the controls hold: a planted median record one away is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **L6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **L7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 40; no held check runs and no Lean verification is claimed?
* **L8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **L1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | met — committed as `6f951dbe` before code; baseline measured on the clean tree (ledger derived 34 of 38, rule 26 of 26, cache fresh digest `f3413713...6ddb27`) |
| **L2** | six new declared records from live answers | the six records exist with exact values 212, 15000/127, 136077711/100000000, 5, 3/4 and 652196866358/46574705121; each matches the live stack answer and exact output | met — the six records exist with those values and match the live answers (`212/1`; `9 feet 10.11 inches`; `2 kilograms` with `3 pounds = 1.36077711 kilograms`; `5/1`; `3/4`; `652196866358/46574705121` displayed as 14.003242) |
| **L3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 32 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing record values unchanged | met — `derive_rule.count()` reads 32 of 32 with 0 refused; all six new records returned `derived` with their exact values; `derive_tasks.tally()` stays 6 / 24 / 0 of 30; existing 26 values unchanged |
| **L4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 40 of 44 (90.90 %), each derived row naming its fresh-interpreter check; existing 38 rows unchanged in class and order | met — ledger table 1, addressed 3, derived 40 of 44 (90.90 %); the six new rows cite their records and the 38 earlier rows keep class and order |
| **L5** | controls and refusals | planted median value one away refused, no-script record refused, float value refused, rule's own 4 checks hold | met — `planted-median-one-away` refused with rederived 5 and `disagrees`; no-script and float controls refused; `derive_rule.check()` holds 4 of 4 marks |
| **L6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | met — question path 33 correct, 0 wrong, 1 refused, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong and 31 stable; typed planner 23; derive 14 / table 9; stored reach and scored reports and the iron catch test untouched |
| **L7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 40; no held check or Lean claim | met — 0 float sites and 0 certain float divisions in `derive_rule.py` and `blockers.py`; 48 tests pass; cache fresh at `faculty.derived_count` 40 (digest `d9f34e72...747ba`); no held check ran and no Lean claim |
| **L8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | met — study marks and §7, STATUS, WHITEBOARD, WORK, tests README and manifest updated; next tasks listed in §8; committed and pushed |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The six new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the live question and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | live answer | exact value | premises | re-derivation |
|---|---|---|---|---|
| `temperature-100c-to-fahrenheit-212` | `100 degrees Celsius = 212 degrees Fahrenheit` | `212` | `C = 100`, `F` formula `9/5 C + 32` | compute `100 * 9/5 + 32` |
| `compound-feet-3m-total-inches` | `3 metres = 9 feet 10.11 inches (9.8425 feet total)` | `15000/127` | `length = 3`, `metre = 1`, `inch = 254/10000` | divide the length in inches by the exact inch factor; assert the whole feet are 9 |
| `measured-compare-3lb-in-kg` | `2 kilograms is heavier than 3 pounds ... 3 pounds = 1.36077711 kilograms` | `136077711/100000000` | `pounds = 3`, `pound_in_kg = 45359237/100000000` | multiply pounds by the exact pound factor; assert the mass is less than 2 kg |
| `median-2-4-6-8` | `median of 2, 4, 6, 8 = 5` | `5` | `values = 2,4,6,8` | sort the values and take the mean of the two middle values |
| `sqrt-9-16` | `the square root of 0.5625 is 3/4` | `3/4` | `numerator = 9`, `denominator = 16` | take exact integer square roots of numerator and denominator, assert both square back, and assert the root squared equals 9/16 |
| `isotope-mass-carbon-14` | `atomic mass of 14C = 14.003242 u ... 14 + (3019.89328)/931494.10242` | `652196866358/46574705121` | `A = 14`, `mass_excess_keV = 301989328/100000`, `u_energy_keV = 93149410242/100000` | compute `A + mass_excess / u_energy` |

A focused test asks all six questions through `ask_routed`, checks the answer fragments, and holds each record to the live answer's exact output; it also checks each plan's `faculty` is `derive`.

### 4.2 The ledger, share and rule

`faculty_ledger()` gains six rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id. The existing 38 rows keep their text, order and class. The ledger then holds **44 rows: table 1, addressed 3, derived 40**; `derive_dashboard.share` reads `40/44` and `90.90` (truncated to two places). `derive_rule.verify` reads **32 of 32**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted median record with value 6 instead of 5 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 32 of 32; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 38 rows keep their classes and order; the 26 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_FIVE_STUDY.md` — this study; `studies/DERIVED_COUNT_FIVE_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the six new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — six new rows in `faculty_ledger`; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 32 records, their values against the live stack, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

The six records were added after the pre-registration commit, and all 8 marks L1–L8 are met. The ledger reads **table 1, addressed 3, derived 40 of 44 (90.90 %)**; the derive rule reads **32 of 32**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The six new records match live Task 3 answers (temperature 212, compound total inches 15000/127, 3 pounds 136077711/100000000 kg, median 5, square root 3/4 and carbon-14 mass 652196866358/46574705121 u). Reach is unchanged: the question path reads 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

* **Pre-registration.** `DERIVED_COUNT_FIVE_STUDY.md` and its manifest were committed as `6f951dbe` before any code change, with the baseline of §0 measured on the clean tree at ledger derived 34 of 38 (89.47 %), rule 26 of 26 and the fresh cache digest `f3413713...6ddb27`.
* **The six records.** `temperature-100c-to-fahrenheit-212` (value 212; premises `C = 100`) re-derived `100 * 9/5 + 32 = 212` in a fresh interpreter. `compound-feet-3m-total-inches` (value 15000/127; premises `length = 3`, `metre = 1`, `inch = 254/10000`) re-derived the exact total inches from 3 metres and confirmed the whole feet are 9. `measured-compare-3lb-in-kg` (value 136077711/100000000; premises `pounds = 3`, `pound_in_kg = 45359237/100000000`) re-derived the exact mass of 3 pounds in kilograms and confirmed it is less than 2 kg. `median-2-4-6-8` (value 5; premises `values = 2,4,6,8`) sorted the list and took the mean of the two middle values. `sqrt-9-16` (value 3/4; premises `numerator = 9`, `denominator = 16`) took the exact integer square roots and checked the square back to 9/16. `isotope-mass-carbon-14` (value 652196866358/46574705121; premises `A = 14`, `mass_excess_keV = 301989328/100000`, `u_energy_keV = 93149410242/100000`) re-derived `A + Delta/(1 u c^2)` exactly. The live question path returned the declared answers and exact expected values (`212/1`; `9 feet 10.11 inches`; `2 kilograms`; `5/1`; `3/4`; `652196866358/46574705121`), each with plan faculty `derive`.
* **Rule, ledger and tasks.** `derive_rule.count()` reads 32 of 32 with 0 refused; `faculty_ledger()` holds 44 rows: table 1, addressed 3, derived 40; `share` reads `40/44` and `90.90` (truncated to two places); `derive_tasks.tally()` stays 6 derived / 24 held / 0 refused of 30. The existing 26 records and 38 rows keep their values, class and order.
* **Controls.** A planted median record with value 6 instead of 5 is refused with rederived 5; the no-script record and the float value are refused; `derive_rule.check()` holds 4 of 4 marks.
* **Cache and tests.** The blockers cache was re-taken with `tools blockers --write`; its digest is `d9f34e72298c428811714fe7409fc4862670f62606c8e072bb254054377747ba`, fresh, at `faculty.derived_count` 40. Focused tests `test_derive_rule.py` (22), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **48 tests** in 102.91 s. Both touched modules have 0 float sites and 0 certain float divisions.
* **Reach and holds.** Live reach is unchanged: question path 33 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable; grammar alone 2 correct, 1 wrong, 31 refused, 31 stable; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched. No held check ran, and no Lean verification is claimed.
* **Scope.** Changed modules: `derive_rule.py`, `blockers.py`, `_data/blockers.json`, two test files, tests README, this study and its manifest, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`. No runtime module and no probe question or pass mark changed.

## 8. The next upcoming development tasks

After Task 1 part 5, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example the remaining Task 3 computed answers and the derivation census engine by engine), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
