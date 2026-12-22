# Growing the derived count honestly, part 14: a seventh round of census engine records

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring four more records from the same four derivation census engines (another stepwise cross-wheel chain, another radix-2 FFT size, another capacitor energy from the wheel engine and the Rule 30 centre share for a longer prefix) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** The ledger reads **table 1, addressed 3, derived 87 of 91 (95.60 %)**; the derive rule reads **79 of 79**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The four new records match live outputs of four derivation census engines: the stepwise chain at pressure 9, area 4 and velocity 3 (108 W), the radix-2 FFT of size 1024 (5120 butterflies), the W3 capacitor energy at capacitance 10 and voltage 1/5 (1/5 J), and the Rule 30 centre column first 44 cells (25 black cells, share 25/44). Reach is unchanged: question path 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

**Deciding figure.** The round ledger reads **derived 87 of 91 (95.60 %)** and the derive rule reads **79 of 79**, with 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**, all 79 records re-derived in fresh interpreters.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 453 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 14, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 to 13 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439; [`DERIVED_COUNT_THREE_STUDY.md`](DERIVED_COUNT_THREE_STUDY.md), Phase 442; [`DERIVED_COUNT_FOUR_STUDY.md`](DERIVED_COUNT_FOUR_STUDY.md), Phase 443; [`DERIVED_COUNT_FIVE_STUDY.md`](DERIVED_COUNT_FIVE_STUDY.md), Phase 444; [`DERIVED_COUNT_SIX_STUDY.md`](DERIVED_COUNT_SIX_STUDY.md), Phase 445; [`DERIVED_COUNT_SEVEN_STUDY.md`](DERIVED_COUNT_SEVEN_STUDY.md), Phase 446; [`DERIVED_COUNT_EIGHT_STUDY.md`](DERIVED_COUNT_EIGHT_STUDY.md), Phase 447; [`DERIVED_COUNT_NINE_STUDY.md`](DERIVED_COUNT_NINE_STUDY.md), Phase 448; [`DERIVED_COUNT_TEN_STUDY.md`](DERIVED_COUNT_TEN_STUDY.md), Phase 449; [`DERIVED_COUNT_ELEVEN_STUDY.md`](DERIVED_COUNT_ELEVEN_STUDY.md), Phase 450; [`DERIVED_COUNT_TWELVE_STUDY.md`](DERIVED_COUNT_TWELVE_STUDY.md), Phase 451; [`DERIVED_COUNT_THIRTEEN_STUDY.md`](DERIVED_COUNT_THIRTEEN_STUDY.md), Phase 452) raised the round ledger from derived 10 of 14 to **derived 83 of 87 (95.40 %)** and the derive rule to 75 of 75. Part 13 added a fourth record for each of the four census engines that have room for another exact answer. The owner asked to continue Task 1 in another small batch with further fresh-interpreter records from the derivation census engines.

The dashboard's live derivation census (`reasoning.derive_dashboard.census`) names five engines. All five have ledger rows, and the derivation planner's six solvable tasks are all already backed (`task-S1` to `task-S6`), so this round adds no duplicate for it. The other four engines can each yield another honest exact result at new inputs:

* **stepwise chain planner** — another cross-wheel goal that stitches W6 and W5;
* **typed planner** (`semantic_plan`) — the next radix-2 FFT size under the already declared butterfly law;
* **wheel derivability** (`engineering.wheels`) — the W3 capacitor energy at new exact inputs;
* **hypothesis engine** (`tool rule30`) — the black-cell share of the first 44 cells of Rule 30's centre column.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 83 of 87 (95.40 %) |
| derive rule | 75 of 75 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `8316d4327c1b03962e3886d640de6c369be412baac19b3c54197cb5d88dae927` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |
| census engines | five present: derivation planner 6/6 with 24/24 controls refused and PASSES; stepwise chain planner; typed planner; wheel derivability; hypothesis engine |

This round is **part 14** and adds four records, one from each of the four engines that have room for another exact answer:

1. **Stepwise chain planner** (1): given pressure 9, area 4 and velocity 3, the chain derives force = pressure * area = 36 by W6 and then power = force * velocity = **108 W** by W5.
2. **Typed planner** (1): the radix-2 FFT of size 1024 has (N/2) * log2(N) = **5120 butterflies** in 10 stages of 512.
3. **Wheel derivability** (1): the W3 electrostatics wheel derives `energy = 1/2 * capacitance * voltage^2`; at capacitance 10 and voltage 1/5, the exact energy is **1/5 J**.
4. **Hypothesis engine** (1): the first 44 cells of Rule 30's centre column have **25** black cells, an exact share of **25/44**.

The table row and the three addressed rows stay recall and are not reclassified; the existing 87 rows keep their text, order and class.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the stored reach and scored reports are not retaken or edited.

## 1. Why these four rows, and why honesty allows them

Each answer is a computed result of an engine the ledger already counts, not a field read from a register row:

* **Stepwise chain** stitches two wheel axioms over declared givens: W6 gives `force = pressure * area = 9 * 4 = 36`, and W5 gives `power = force * velocity = 36 * 3 = 108`. The live stepwise planner returns 108 with the two axiom steps named. No register holds 108 W for this question.
* **FFT butterflies** applies the exact count `(N/2) * log2(N)` to a power of two: size 1024 has `512 * 10 = 5120` butterflies in 10 stages. No register holds 5120.
* **Wheel energy** derives `energy = 1/2 * capacitance * voltage^2` from W3's axioms with certificate weight 0 on the charge axiom and 1 on the energy axiom; `Spoke.evaluate` at capacitance 10 and voltage 1/5 gives `(1/5, 1)` with no float.
* **Rule 30 centre share** computes the first 44 cells from the Rule 30 update `new[i] = left XOR (centre OR right)` starting from one black cell; the live `tool rule30 centre 44` counts 25 black cells and reports the exact share `25/44`.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 87 rows keep their text, order and class.

## 2. The questions

* **Q1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **Q2.** Do four new declared records exist, one for the stepwise chain planner, one for the typed planner, one for wheel derivability and one for the hypothesis engine — the values in §4.1 — and does each value match the live engine's own output?
* **Q3.** Does `derive_rule.verify` return `derived` for all 79 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **Q4.** Does the ledger now read derived 87 of 91 (95.60 %), with table 1 and addressed 3 unchanged, the existing 87 rows kept in class and order, and each new derived row naming its fresh-interpreter check and its engine?
* **Q5.** Do the controls hold: a planted Rule 30 share record with value 24/44 instead of 25/44 is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **Q6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **Q7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 87; no held check runs and no Lean verification is claimed?
* **Q8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **Q1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | met — committed as `3f84624c` before code; baseline measured on the clean tree (ledger derived 83 of 87, rule 75 of 75, cache fresh digest `8316d432...dae927`) |
| **Q2** | four new declared records from live engines | the four records exist with the exact values of §4.1; each matches the live engine's own output | met — stepwise answer 108 with axioms W6 then W5; `ask_fft` gives `10 stages, 5120 butterflies`; W3 `derive_from` gives formula `1/2 * capacitance * voltage^2`, weights 0 and 1 and `evaluate` `(1/5, 1)`; `rule30 centre 44` gives 44 cells, 25 black and share `25/44` |
| **Q3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 79 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing 75 values unchanged | met — `derive_rule.count()` reads 79 of 79 with 0 refused; all four new records returned `derived` with their exact values; `derive_tasks.tally()` stays 6 / 24 / 0 of 30; existing 75 values unchanged |
| **Q4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 87 of 91 (95.60 %), each new derived row naming its fresh-interpreter check and its engine; existing 87 rows unchanged in class and order | met — ledger table 1, addressed 3, derived 87 of 91 (95.60 %); the four new rows cite their record ids and name the stepwise, typed planner, wheel and hypothesis engines; the existing 87 rows keep class and order; the docstring reads eighty-five |
| **Q5** | controls and refusals | planted Rule 30 share value 24/44 refused, no-script record refused, float value refused, rule's own 4 checks hold | met — `planted-rule30-44-share-one-away` refused with rederived 25/44 and `disagrees`; no-script and float controls refused; `derive_rule.check()` holds 4 of 4 marks |
| **Q6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | met — question path 33 correct, 0 wrong, 1 refused, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong and 31 stable; typed planner 23; derive 14 / table 9; stored reach and scored reports and the iron catch test untouched |
| **Q7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 87; no held check or Lean claim | met — 0 float sites and 0 certain float divisions in `derive_rule.py` and `blockers.py`; 60 tests pass; cache fresh at `faculty.derived_count` 87 (digest `deec3315...196282`); no held check ran and no Lean claim |
| **Q8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | met — study marks and §7, STATUS, WHITEBOARD, WORK, tests README and manifest updated; next tasks listed in §8; committed and pushed |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The four new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the engine that produced it and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | engine and live answer | exact value | premises |
|---|---|---|---|
| `stepwise-power-pressure-9-area-4-velocity-3` | stepwise chain planner: `given pressure = 9, area = 4 and velocity = 3, what is the power` gives `108` with W6 then W5 | `108` | `pressure = 9`, `area = 4`, `velocity = 3` |
| `fft-1024-butterflies` | typed planner FFT law: `derive decimation-in-frequency fft for N = 1024` gives `10 stages, 5120 butterflies` | `5120` | `N = 1024` |
| `wheel-capacitor-energy-capacitance-10-voltage-one-fifth` | wheel derivability, W3: `derive_from("energy", ("capacitance", "voltage"), W3.axioms, "W3")` gives `1/2 * capacitance * voltage^2` with certificate weights 0 and 1; at capacitance 10 and voltage 1/5 `evaluate` gives `(1/5, 1)` | `1/5` | `capacitance = 10`, `voltage = 1/5` |
| `rule30-centre-44-share-25-44` | hypothesis engine, `tool rule30 centre 44`: 44 cells, `black` 25, `share` `25/44`, prefix the 44 cells | `25/44` | `cells = 44`, `rule = 30`, `seed = 1` |

The four re-derivation scripts compute each value from these premises alone: stepwise power as pressure * area * velocity; FFT butterflies as (N/2) * log2(N) with an exact integer log2 assertion; capacitor energy as 1/2 * capacitance * voltage^2; and the Rule 30 centre share by an exact integer simulation of the Rule 30 update from one black cell.

A focused test holds the stepwise record to the live stepwise chain (answer 108 and W6 then W5 steps), the FFT record to `derivation_planner.ask_fft`, the wheel record to `wheels.derive_from` (formula, certificate weights and `Spoke.evaluate`), and the Rule 30 record to `hypothesis_tools.rule30_text("centre 44")` (cells, black count, exact share and prefix).

### 4.2 The ledger, share and rule

`faculty_ledger()` gains four rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id and naming its engine. The existing 87 rows keep their text, order and class. The ledger then holds **91 rows: table 1, addressed 3, derived 87**; `derive_dashboard.share` reads `87/91` and `95.60` (truncated to two places). `derive_rule.verify` reads **79 of 79**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30. The docstring count in `blockers.py` moves from eighty-one to eighty-five records under the rule.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted Rule 30 share record with value 24/44 instead of 25/44 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 79 of 79; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 87 rows keep their classes and order; the 75 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_FOURTEEN_STUDY.md` — this study; `studies/DERIVED_COUNT_FOURTEEN_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the four new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — four new rows in `faculty_ledger` and the docstring count; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 79 records, their engine outputs, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures, and the four new record ids.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

The four records were added after the pre-registration commit, and all 8 marks Q1–Q8 are met. The ledger reads **table 1, addressed 3, derived 87 of 91 (95.60 %)**; the derive rule reads **79 of 79**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The four new records match live outputs of four derivation census engines: the stepwise chain at pressure 9, area 4 and velocity 3 (108 W), the radix-2 FFT of size 1024 (5120 butterflies), the W3 capacitor energy at capacitance 10 and voltage 1/5 (1/5 J), and the Rule 30 centre column first 44 cells (25 black cells, share 25/44). Reach is unchanged: question path 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

* **Pre-registration.** `DERIVED_COUNT_FOURTEEN_STUDY.md` and its manifest were committed as `3f84624c` before any code change, with the baseline of §0 measured on the clean tree at ledger derived 83 of 87 (95.40 %), rule 75 of 75 and the fresh cache digest `8316d432...dae927`.
* **The four records.** `stepwise-power-pressure-9-area-4-velocity-3` matches the live stepwise chain: it derives force = 36 by W6 and power = 108 W by W5, and its fresh interpreter re-derived 108 from the three declared numbers alone. `fft-1024-butterflies` matches the typed planner's FFT law, which returns `10 stages, 5120 butterflies` for size 1024, and its fresh interpreter re-derived 5120 as (N/2)*log2(N). `wheel-capacitor-energy-capacitance-10-voltage-one-fifth` matches the W3 wheel's derived formula `1/2 * capacitance * voltage^2`, certificate weights 0 and 1 and `Spoke.evaluate` `(1/5, 1)`, and its fresh interpreter re-derived 1/5 from capacitance 10 and voltage 1/5. `rule30-centre-44-share-25-44` matches `tool rule30 centre 44`, whose 44 cells hold 25 black cells and exact share `25/44`, and its fresh interpreter re-derived the share by an integer simulation of the Rule 30 update from one black cell.
* **Rule, ledger and tasks.** `derive_rule.count()` reads 79 of 79 with 0 refused; `faculty_ledger()` holds 91 rows: table 1, addressed 3, derived 87; `share` reads `87/91` and `95.60` (truncated to two places); `derive_tasks.tally()` stays 6 derived / 24 held / 0 refused of 30. The existing 87 rows and 75 existing records keep their values, class and order.
* **Controls.** A planted Rule 30 share record with value 24/44 instead of 25/44 is refused with rederived 25/44; the no-script record and the float value are refused; `derive_rule.check()` holds 4 of 4 marks.
* **Cache and tests.** The blockers cache was re-taken with `tools blockers --write`; its digest is `deec33153bfbffe05177388edbe7f57a8abfb5a6f4aa9b9a88b1be08b8196282`, fresh, at `faculty.derived_count` 87. Focused tests `test_derive_rule.py` (34), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **60 tests** in 213.32 s. Both touched modules have 0 float sites and 0 certain float divisions.
* **Reach and holds.** Live reach is unchanged: question path 33 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable; grammar alone 2 correct, 1 wrong, 31 refused, 31 stable; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched. No held check ran, and no Lean verification is claimed.
* **Scope.** Changed modules: `derive_rule.py`, `blockers.py`, `_data/blockers.json`, two test files, tests README, this study and its manifest, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`. No runtime module and no probe question or pass mark changed.

## 8. The next upcoming development tasks

After Task 1 part 14, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example more inputs under the census engines' laws), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
