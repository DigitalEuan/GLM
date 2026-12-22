# Growing the derived count honestly, part 4: the prefix-code Kraft sum and the abstraction comparison

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring two new records for the remaining computed probe answers that are not yet backed by a declared record (the prefix-code Kraft sum `1` and the exact abstraction difference `3/4` between energy and water) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** The ledger reads **table 1, addressed 3, derived 34 of 38 (89.47 %)**; the derive rule reads **26 of 26**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The two new records match live stack answers (prefix-code Kraft sum 1 and abstraction difference 3/4). Reach is unchanged: the question path reads 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

**Deciding figure.** The round ledger reads **derived 34 of 38 (89.47 %)** and the derive rule reads **26 of 26**, with 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**, all 26 records re-derived in fresh interpreters.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 443 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 4, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 to 3 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439; [`DERIVED_COUNT_THREE_STUDY.md`](DERIVED_COUNT_THREE_STUDY.md), Phase 442) raised the round ledger from derived 10 of 14 to **derived 32 of 36 (88.88 %)** and the derive rule to 24 of 24. Task 3 is closed and pushed. The owner asked to continue Task 1 in the next small batch with the next honest declared derivations.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 32 of 36 (88.88 %) |
| derive rule | 24 of 24 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `3dee1264f76d27cb69ff0e03b8fbe39be52d5a13a27ec29b8ab4dc3ef5bfc12c` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |

This round is **part 4** and adds two declared records for the two remaining computed answers of the 34-question probe that are not yet backed by a declared record:

1. `construct prefix code with lengths 1, 2, 3, 3` → the prefix-code frame returns `prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1)`; the declared record's exact value is the Kraft sum **1** (`1/2 + 1/4 + 1/8 + 1/8`);
2. `is energy more abstract than water?` → the order plan returns `yes, energy is more abstract than water -- abstract_concrete of energy = 1/4 is below abstract_concrete of water = 1/1, by an exact 3/4 ... the register declares 0 = abstract`; the declared record's exact value is the difference **3/4**.

After this batch every one of the fourteen probe answers whose typed plan carries `derive` is backed either by a declared record or by the existing equation-checking row, and each of the seven law questions has a declared record: `law-prefix` was the last law without one. The table row and the three addressed rows stay recall and are not reclassified; the existing 36 rows keep their text, order and class.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the stored reach and scored reports are not retaken or edited.

## 1. Why these two rows, and why honesty allows them

* **The prefix-code answer** `Kraft sum 1` is computed by the prefix-code frame from the declared lengths 1, 2, 3, 3 and binary alphabet; no register holds the Kraft sum. A fresh interpreter re-derives `1/2 + 1/4 + 1/8 + 1/8 = 1` from the declared lengths and alphabet size alone and checks the Kraft inequality.
* **The abstraction comparison answer** `energy is more abstract than water ... by an exact 3/4` is computed by the order plan over the stored `abstract_concrete` values 1/4 for energy and 1/1 for water, with the register's pole 0 meaning abstract; no register holds the comparison or the difference. A fresh interpreter re-derives `1 - 1/4 = 3/4` from the declared two values alone and confirms the ordering.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 36 rows keep their text, order and class.

## 2. The questions

* **K1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **K2.** Do two new declared records exist for the live answers — prefix-code Kraft sum `1` and abstraction difference `3/4` — and does each value match the live stack answer and its exact output?
* **K3.** Does `derive_rule.verify` return `derived` for all 26 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **K4.** Does the ledger now read derived 34 of 38 (89.47 %), with table 1 and addressed 3 unchanged, and does every derived row name its fresh-interpreter check?
* **K5.** Do the controls hold: a planted prefix record with value 0 instead of 1 is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **K6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **K7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 34; no held check runs and no Lean verification is claimed?
* **K8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **K1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | met — committed as `01f4c586` before code; baseline measured on the clean tree (ledger derived 32 of 36, rule 24 of 24, cache fresh digest `3dee1264...c12c`) |
| **K2** | two new declared records from live answers | the prefix-code and abstraction-comparison records exist with values 1 and 3/4; each matches the live stack answer and exact output | met — `prefix-kraft-1-2-3-3` value 1 and `abstract-concrete-energy-water-3-4` value 3/4 match the live answers (`Kraft sum 1 <= 1`; `by an exact 3/4` with plan faculty `derive`, difference `3/4`, value `winner=energy`) |
| **K3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 26 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing record values unchanged | met — `derive_rule.count()` reads 26 of 26 with 0 refused; both new records returned `derived` with rederived values 1 and 3/4; `derive_tasks.tally()` stays 6 / 24 / 0 of 30; existing 24 values unchanged |
| **K4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 34 of 38 (89.47 %), each derived row naming its fresh-interpreter check; existing 36 rows unchanged in class and order | met — ledger table 1, addressed 3, derived 34 of 38 (89.47 %); the two new rows cite the records and the 36 earlier rows keep class and order |
| **K5** | controls and refusals | planted prefix value 0 refused, no-script record refused, float value refused, rule's own 4 checks hold | met — `planted-prefix-one-away` refused with rederived 1 and `disagrees`; no-script and float controls refused; `derive_rule.check()` holds 4 of 4 marks |
| **K6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | met — question path 33 correct, 0 wrong, 1 refused, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong and 31 stable; typed planner 23; derive 14 / table 9; stored reach and scored reports and the iron catch test untouched |
| **K7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 34; no held check or Lean claim | met — 0 float sites and 0 certain float divisions in `derive_rule.py` and `blockers.py`; 46 tests pass; cache fresh at `faculty.derived_count` 34 (digest `f3413713...6ddb27`); no held check ran and no Lean claim |
| **K8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | met — study marks and §7, STATUS, WHITEBOARD, WORK, tests README and manifest updated; next tasks listed in §8; committed and pushed |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The two new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the live question and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | live answer | exact value | premises | re-derivation |
|---|---|---|---|---|
| `prefix-kraft-1-2-3-3` | `prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1)` | `1` | `lengths = 1,2,3,3`, `d = 2` | sum `1/d^k` over the declared lengths; assert every length is at least 1 and the Kraft sum is at most 1 |
| `abstract-concrete-energy-water-3-4` | `energy is more abstract than water ... by an exact 3/4` | `3/4` | `left = 1/4` (energy), `right = 1/1` (water) | assert `left < right` and value `right - left` |

A focused test asks both questions through `ask_routed`, checks the answer fragments, and holds each record to the live answer's exact output; for the comparison it also checks the plan's `faculty` is `derive` and its `difference` is `3/4`.

### 4.2 The ledger, share and rule

`faculty_ledger()` gains two rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id. The existing 36 rows keep their text, order and class. The ledger then holds **38 rows: table 1, addressed 3, derived 34**; `derive_dashboard.share` reads `34/38` and `89.47` (truncated to two places). `derive_rule.verify` reads **26 of 26**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted prefix record with value 0 instead of 1 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 26 of 26; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 36 rows keep their classes and order; the 24 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_FOUR_STUDY.md` — this study; `studies/DERIVED_COUNT_FOUR_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the two new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — two new rows in `faculty_ledger`; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 26 records, their values against the live stack, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

The two records were added after the pre-registration commit, and all 8 marks K1–K8 are met. The ledger reads **table 1, addressed 3, derived 34 of 38 (89.47 %)**; the derive rule reads **26 of 26**, 0 refused; the planner's tasks stay **6 derived / 24 held / 0 refused of 30**. The two new records match live stack answers (prefix-code Kraft sum 1 and abstraction difference 3/4). Reach is unchanged: the question path reads 33 of 34 correct with 0 wrong, 1 refusal and 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; typed planner 23; split derive 14 / table 9. The iron catch test, the stored reach and scored reports, and the holds are untouched.

* **Pre-registration.** `DERIVED_COUNT_FOUR_STUDY.md` and its manifest were committed as `01f4c586` before any code change, with the baseline of §0 measured on the clean tree at ledger derived 32 of 36 (88.88 %), rule 24 of 24 and the fresh cache digest `3dee1264...c12c`.
* **The two records.** `prefix-kraft-1-2-3-3` (value 1; premises `lengths = 1,2,3,3`, `d = 2`) re-derived 1/2 + 1/4 + 1/8 + 1/8 = 1 and checked the Kraft inequality in a fresh interpreter. `abstract-concrete-energy-water-3-4` (value 3/4; premises `left = 1/4`, `right = 1/1`) re-derived 1 - 1/4 = 3/4 and confirmed `left < right` in a fresh interpreter. The live question path returned `prefix code 0, 10, 110, 111 (Kraft sum 1 <= 1)` and `yes, energy is more abstract than water ... by an exact 3/4`, with plan faculty `derive`, difference `3/4` and value `winner=energy`.
* **Rule, ledger and tasks.** `derive_rule.count()` reads 26 of 26 with 0 refused; `faculty_ledger()` holds 38 rows: table 1, addressed 3, derived 34; `share` reads `34/38` and `89.47` (truncated to two places); `derive_tasks.tally()` stays 6 derived / 24 held / 0 refused of 30. The existing 24 records and 36 rows keep their values, class and order.
* **Controls.** A planted prefix record with value 0 instead of 1 is refused with rederived 1; the no-script record and the float value are refused; `derive_rule.check()` holds 4 of 4 marks.
* **Cache and tests.** The blockers cache was re-taken with `tools blockers --write`; its digest is `f3413713315c8955359817a2d96452360a98ce76417e6221dac467f7946ddb27`, fresh, at `faculty.derived_count` 34. Focused tests `test_derive_rule.py` (20), `test_derive_dashboard.py` (12) and `test_blockers.py` (14) pass **46 tests** in 74.14 s. Both touched modules have 0 float sites and 0 certain float divisions.
* **Reach and holds.** Live reach is unchanged: question path 33 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable; grammar alone 2 correct, 1 wrong, 31 refused, 31 stable; typed planner 23; split derive 14 / table 9. The stored reach and scored reports and the named iron catch test (55.84 against 55.845, D-021) are untouched. No held check ran, and no Lean verification is claimed.
* **Scope.** Changed modules: `derive_rule.py`, `blockers.py`, `_data/blockers.json`, two test files, tests README, this study and its manifest, `STATUS.md`, `WHITEBOARD.md` and `WORK.yaml`. No runtime module and no probe question or pass mark changed.

## 8. The next upcoming development tasks

After Task 1 part 4, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example the new Task 3 computed classes and the derivation census engine by engine), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
