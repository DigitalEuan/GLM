# Growing the derived count honestly, part 3: the arithmetic, gcd and prime derivations

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow further without weakening the rule — by declaring three new records for answers the live question path already returns with a `derive` plan (2 + 2 = 4, gcd(12, 18) = 6, and 91 is not prime because 7 divides it) — with every value re-derived in a fresh interpreter, no existing row reclassified, and reach unchanged?

**Verdict.** To be measured under marks J1–J8.

**Deciding figure.** To be measured under marks J1–J8.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 442 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 3, written before any record or ledger row is added.*

## 0. What this document is

Task 1 parts 1 and 2 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438; [`DERIVED_COUNT_TWO_STUDY.md`](DERIVED_COUNT_TWO_STUDY.md), Phase 439) raised the round ledger from derived 10 of 14 to **derived 29 of 33 (87.87 %)** and the derive rule to 21 of 21. Task 3 (Phase 441) is closed and pushed. The owner asked to resume Task 1 in a small batch and grow the derived count honestly from 29 of 33 by adding the remaining declared derivations.

The baseline on the current tree, before any code change in this round:

| measure | baseline |
|---|---|
| round ledger | table 1, addressed 3, derived 29 of 33 (87.87 %) |
| derive rule | 21 of 21 records derived, 0 refused |
| derivation planner tasks | 6 derived / 24 held / 0 refused of 30 |
| blockers cache | fresh, digest `3c5b38e1160c6e8ac431fd6799c629d859770a0968ad5b8ad44151ff5eeee4b9` |
| reach probe, question path | 33 correct, 0 wrong, 1 refused of 34; 34 of 34 paraphrases stable |
| reach probe, grammar alone (cached) | 2 correct, 1 wrong, 31 refused of 34; 31 stable |
| typed planner and split | 23 canonical plans; derive 14 / table 9 |
| stored Task 3 reports | reach_widen_report 21 December 2026; scored_sets_report 21 December 2026 |

This round is **part 3** and adds three declared records for the remaining computed mathematics answers of the 34-question probe that the live router returns with a `derive` plan but the ledger does not yet count:

1. `what is 2 + 2?` → `2 + 2 = 4`;
2. `what is the greatest common divisor of 12 and 18?` → `gcd(12, 18) = 6`;
3. `is 91 prime?` → `no, 91 is not prime: 91 = 7 x 13` (the exact witness value is the least divisor greater than 1, 7).

The other probe derivations are already declared: 3 metres in feet, the molar mass of water, all seven school operations, the seven derivation-law records, the six planner tasks, and the equation-checking row already in the ledger. The prime-limit probe question is a `table` plan (the harmonics register holds it), so it is not a derivation and is not counted. No existing row changes class: the table row and the three addressed rows stay recall and are not reclassified.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (D-021), and the reach sets and their stored reports are not retaken or edited.

## 1. Why these three rows, and why honesty allows them

* **The arithmetic answer** `2 + 2 = 4` is computed by the typed planner's `arith` plan from the two parsed operands; no register holds the sum. A fresh interpreter re-derives 4 from the declared operands alone.
* **The gcd answer** `gcd(12, 18) = 6` is computed by the typed planner's `gcd` plan by Euclid's algorithm; no register holds the greatest common divisor. A fresh interpreter re-derives 6 from the declared pair alone.
* **The prime answer** `91 is not prime: 91 = 7 x 13` is computed by the typed planner's `prime` plan by trial division; no register holds the verdict or the factor. The record's exact `Fraction` value is the least divisor greater than 1, **7**, and a fresh interpreter re-derives 7 from the declared number alone and confirms that it divides 91 and is least.
* **No existing row changes class.** The table row and the three addressed rows stay recall; the existing 33 rows keep their text, order and class.

## 2. The questions

* **J1.** Are the rule and ledger pre-registered here, and is the current baseline measured and recorded before any code change?
* **J2.** Do three new declared records exist for the live `derive` answers — arithmetic `4`, gcd `6`, prime least divisor `7` — and does each value match the live stack answer and exact output?
* **J3.** Does `derive_rule.verify` return `derived` for all 24 declared records in fresh interpreters, 0 refused, while the planner's thirty tasks stay 6 derived / 24 held / 0 refused and no existing record's value changes?
* **J4.** Does the ledger now read derived 32 of 36 (88.88 %), with table 1 and addressed 3 unchanged, and does every derived row name its fresh-interpreter check?
* **J5.** Do the controls hold: a planted arithmetic value one away is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **J6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong, and the iron catch test and its stored report untouched?
* **J7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken by its own command and fresh at derived_count 32; no held check runs and no Lean verification is claimed?
* **J8.** Is the result recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `tests/README.md` and the study manifest, with the next upcoming tasks listed and the work committed and pushed?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **J1** | pre-registration and baseline | this study and its manifest are committed before any code change; the baseline of §0 is measured on the current tree | — |
| **J2** | three new declared records from live `derive` answers | the arithmetic, gcd and prime records exist with values 4, 6, 7; each matches the live stack answer and exact output | — |
| **J3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 24 records, 0 refused; tasks stay 6 / 24 / 0 of 30; existing record values unchanged | — |
| **J4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 32 of 36 (88.88 %), each derived row naming its fresh-interpreter check; existing 33 rows unchanged in class and order | — |
| **J5** | controls and refusals | planted arithmetic value one away refused, no-script record refused, float value refused, rule's own 4 checks hold | — |
| **J6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9; iron catch test and stored reports untouched | — |
| **J7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 32; no held check or Lean claim | — |
| **J8** | record and queue | study, STATUS, WHITEBOARD, WORK, tests README and manifest record the result and next tasks; work committed and pushed | — |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The three new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with an exact `Fraction` value, text premises, `produced_by` naming the live question and a plain-Python `rederive` script using `Fraction` and integers only:

| record id | live answer | exact value | premises | re-derivation |
|---|---|---|---|---|
| `arithmetic-add-2-2` | `2 + 2 = 4` | `4` | `a = 2`, `b = 2` | `a + b` |
| `gcd-12-18` | `gcd(12, 18) = 6` | `6` | `a = 12`, `b = 18` | Euclid's algorithm on the declared pair |
| `prime-91-factor-7` | `no, 91 is not prime: 91 = 7 x 13` | `7` | `n = 91` | least divisor greater than 1 by trial division; asserts it divides 91 and is least |

The live answer's plan carries `faculty` `derive` for each of the three, and a focused test asks each question through `ask_routed`, checks the answer fragment, the plan faculty and the value against the record.

### 4.2 The ledger, share and rule

`faculty_ledger()` gains three rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_rule`, each citing its record id. The existing 33 rows keep their text, order and class. The ledger then holds **36 rows: table 1, addressed 3, derived 32**; `derive_dashboard.share` reads `32/36` and `88.88` (truncated to two places). `derive_rule.verify` reads **24 of 24**, 0 refused; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.

### 4.3 The cached blockers measurement and reach

`reasoning/blockers.py` changes, so its own cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34. The live question path is read once for reach: 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable, typed planner 23, split derive 14 / table 9. No runtime module changes; the stored reach and scored reports and the iron catch test are left as they are.

## 5. Controls and refusals

* **Wrong-value control.** A planted arithmetic record with value 5 instead of 4 is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 24 of 24; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 33 rows keep their classes and order; the 21 existing records and six task records keep their values; the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the iron catch test and the stored scored/reach reports are not touched.

## 6. Files

* `studies/DERIVED_COUNT_THREE_STUDY.md` — this study; `studies/DERIVED_COUNT_THREE_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the three new declared records and the updated note.
* `src/glm_universal/reasoning/blockers.py` — three new rows in `faculty_ledger`; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — 24 records, their values against the live stack, and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures.
* `src/glm_universal/tests/README.md` — updated row notes for the two test files.
* `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the round's record and next tasks.

## 7. The result

To be written after the implementation is measured.

## 8. The next upcoming development tasks

After Task 1 part 3, the next upcoming tasks are:

1. **Further Task 1 parts** — declare further stack derivations with exact values (for example the remaining math/science outputs and the derivation census engine by engine), adding rows only after fresh-interpreter re-derivation and keeping the four recall rows unchanged.
2. **Remaining reach gaps** — `s-boiling-water` (needs a declared, sourced water property row or a clean refusal cause), any further question classes with paraphrases, and the two remaining adversarial refusals (`s-boiling-water`, `s-verify-two`) handled without guessing.
3. **Task 2 housekeeping** — the report timing note and the old evaluation readings kept as history.
4. **BUILD_ORDER item #5** — typed multi-turn state.
5. **BUILD_ORDER item #6** — external ground truth for trust, with the iron catch test kept named.
6. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
