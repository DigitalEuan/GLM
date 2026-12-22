# Growing the derived count honestly, part 7: the two derivation census engines the ledger still omits

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring two new records for the two derivation census engines the ledger still omits (wheel derivability and the hypothesis engine) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** To be measured under marks N1–N8.

**Deciding figure.** To be measured under marks N1–N8.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 22 December 2026 by the development round of Phase 446 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 7, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 to 6 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439; [`DERIVED_COUNT_THREE_STUDY.md`](DERIVED_COUNT_THREE_STUDY.md), Phase 442; [`DERIVED_COUNT_FOUR_STUDY.md`](DERIVED_COUNT_FOUR_STUDY.md), Phase 443; [`DERIVED_COUNT_FIVE_STUDY.md`](DERIVED_COUNT_FIVE_STUDY.md), Phase 444; [`DERIVED_COUNT_SIX_STUDY.md`](DERIVED_COUNT_SIX_STUDY.md), Phase 445) raised the round ledger from derived 10 of 14 to **derived 57 of 61 (93.44 %)** and the derive rule to 49 of 49. The owner asked to continue Task 1 in the next small batch with fresh-interpreter records for the derivation census engines the ledger still omits.

The dashboard's live derivation census (`reasoning.derive_dashboard.census`) names five engines, and the ledger already has derived rows from three of them:

* **derivation planner** (`tool derivation`) — six task rows from `reasoning.derive_tasks` (`task-S1` to `task-S6`);
* **stepwise chain planner** — the row citing `stepwise-power-36` (36 W from 12 V and 4 ohm);
* **typed planner** (`semantic_plan`) — the rows for its declared laws (periodic eigenvalue, step transmission, FFT butterflies, uniform density, Kraft sum and the rate posterior).

The ledger still omits two engines the census names:

* **wheel derivability** (`engineering.wheels.is_derivable`) — span membership with an exact certificate;
* **hypothesis engine** (`tool conjecture` and `tool rule30`) — exact refutation and computation under its gates.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 57 of 61 (93.44 %) |
| derive rule | 49 of 49 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `cdccf782b2c0b138b920f382a14ec333187aa37b4a0bdebad7c7da8dae432ffd` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |
| census engines | five present: derivation planner 6/6 with 24/24 controls refused and PASSES; stepwise chain planner; typed planner; wheel derivability; hypothesis engine |

This round is **part 7** and adds two records, one for each engine the ledger still omits:

1. **Wheel derivability** (1): the W1 Ohm wheel's axioms `voltage = current * resistance` and `power = voltage * current` derive `power = current^2 * resistance` with certificate weights 1 and 1; evaluated at current 2 A and resistance 5 ohm, the exact power is **20 W**.
2. **Hypothesis engine** (1): the engine refutes "n^2 + n + 41 is prime for every n" at its least counterexample **n = 40** (where 40^2 + 40 + 41 = 1681 = 41^2 is not prime).

The table row and the three addressed rows stay recall and are not reclassified; the existing 61 rows keep their text, order and class.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the stored reach and scored reports are not retaken or edited.

## 1. Why these two rows, and why honesty allows them

Each answer is a derived result of an engine the ledger does not yet count, not a field read from a register row:

* **Wheel derivability** solves the axiom weights exactly and returns a certificate and a formula. For wheel W1 the target `power` from inputs `current` and `resistance` is the exact relation `power = current^2 * resistance`; `Spoke.evaluate` at current 2 and resistance 5 gives `(20, 1)` with no float. No register holds 20 W for this derivation.
* **Hypothesis engine** runs the exact predicate `isprime(n**2 + n + 41)` over its scales; it finds the counterexample at `n = 40` and records the reason `n = 40: 1681 is not prime` with the Lean name `GLM.HypothesisEngine.euler_not_prime_40`. No register holds the least counterexample 40 for this refutation.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 61 rows keep their text, order and class.

## 2. The questions

* **N1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **N2.** Do two new declared records exist, one for wheel derivability and one for the hypothesis engine — the values in §4.1 — and does each value match the live engine's own output?
* **N3.** Does `derive_rule.verify` return `derived` for all 51 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **N4.** Does the ledger now read derived 59 of 63 (93.65 %), with table 1 and addressed 3 unchanged, the existing 61 rows kept in class and order, and each new derived row naming its fresh-interpreter check and its engine?
* **N5.** Do the controls hold: a planted counterexample record with value 41 instead of 40 is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **N6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **N7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 59; no held check runs and no Lean verification is claimed?
* **N8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **N1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | — |
| **N2** | two new declared records from live engines | the two records exist with the exact values of §4.1; each matches the live engine's own output, formula and certificate or reason | — |
| **N3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 51 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing 49 values unchanged | — |
| **N4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 59 of 63 (93.65 %), each new derived row naming its fresh-interpreter check and its engine; existing 61 rows unchanged in class and order | — |
| **N5** | controls and refusals | planted counterexample value 41 refused, no-script record refused, float value refused, rule's own 4 checks hold | — |
| **N6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | — |
| **N7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 59; no held check or Lean claim | — |
| **N8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | — |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The two new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the engine that produced it and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | engine and live answer | exact value | premises |
|---|---|---|---|
| `wheel-ohm-power-current-2-resistance-5` | wheel derivability, W1: `derive_from("power", ("current", "resistance"), W1.axioms, "W1")` gives `power = current^2 * resistance` with certificate weights 1 and 1; at 2 A and 5 ohm `evaluate` gives `(20, 1)` | `20` | `current = 2`, `resistance = 5` |
| `conjecture-euler-least-counterexample-40` | hypothesis engine, `tool conjecture euler` (and the free wording `n^2 + n + 41 is prime for every n`): `answer` false, reason `n = 40: 1681 is not prime`, Lean `GLM.HypothesisEngine.euler_not_prime_40` | `40` | `a = 1`, `b = 1`, `c = 41`, `start = 0` |

The wheel re-derivation script computes `value = current^2 * resistance` from the two declared numbers. The hypothesis re-derivation script tests `n^2 + n + 41` for primality by exact trial division from the declared start and takes the first counterexample.

A focused test holds the wheel record to `wheels.derive_from` (formula, certificate weights and `Spoke.evaluate`), checks `is_derivable("power = current^2 * resistance", W1.axioms)` is true, and holds the hypothesis record to `hypothesis_tools.conjecture_text("euler")` (refutation answer, reason naming n = 40 and 1681 not prime, and the Lean theorem name).

### 4.2 The ledger, share and rule

`faculty_ledger()` gains two rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id and naming its engine. The existing 61 rows keep their text, order and class. The ledger then holds **63 rows: table 1, addressed 3, derived 59**; `derive_dashboard.share` reads `59/63` and `93.65` (truncated to two places). `derive_rule.verify` reads **51 of 51**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30. The docstring count in `blockers.py` moves from fifty-five to fifty-seven records under the rule.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted counterexample record with value 41 instead of 40 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 51 of 51; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 61 rows keep their classes and order; the 49 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_SEVEN_STUDY.md` — this study; `studies/DERIVED_COUNT_SEVEN_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the two new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — two new rows in `faculty_ledger` and the docstring count; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 51 records, their engine outputs, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures, and the two new record ids.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

To be measured and recorded after the pre-registration commit.

## 8. The next upcoming development tasks

After Task 1 part 7, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example outputs from the census engines beyond one record each), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
