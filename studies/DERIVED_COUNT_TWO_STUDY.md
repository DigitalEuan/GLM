# Growing the derived count honestly, part 2: the planner's six tasks and the symbolic school forms

## Tier 0 — the coarse read

**Question.** Can the derived count grow further without weakening the rule — by listing the typed derivation planner's six solvable tasks (whose records `reasoning.derive_tasks` already puts under the derive rule) and by declaring four new records for the symbolic school answers the question path already returns — with every value re-derived in a fresh interpreter and reach unchanged?

**Verdict.** To be measured under marks H1–H8.

**Deciding figure.** To be measured under marks H1–H8.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the development round of Phase 439 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 2, written before any record or ledger row is added.*

## 0. What this document is

Task 1 part 1 ([`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md), Phase 438) raised the round ledger from derived 10 of 14 to **derived 19 of 23 (82.60 %)** by listing three already-declared records and declaring six new records for live `derive` answers. Part 2 continues the same task in one small batch:

1. the **typed derivation planner's six solvable benchmark tasks** (`task-S1` to `task-S6` in `reasoning.derive_tasks`) already carry records the shared rule checks; they are not listed in the ledger. Each gains a ledger row classed `derived`, citing its record id;
2. **four symbolic school forms** (like terms, quadratic roots, derivative, indefinite integral) already answer with a `derive` plan on the live question path. Their answers are polynomials, roots and a constant of integration, not a single number, so each new record states the symbolic answer and claims its exact value at a declared point (or the sum of its roots): `3`, `5`, `15` and `2`. Each value is re-derived in a fresh interpreter from the declared coefficients alone.

Task 2 (fix scored-set failures and refusal reasons) and Task 3 (widen reach) stay queued. The explanation the owner asked for — what the one table row and three addressed rows mean and where the walls are — is added to [`DERIVED_COUNT_STUDY.md`](DERIVED_COUNT_STUDY.md) §9.

## 1. Why these ten rows, and why honesty allows them

* **The planner's six tasks** are the values the typed derivation planner already computes from declared premises (speed 6 m/s, density 8 g/cm³, 2.5 km in metres 2500 m, the greatest height 8/5 m, the molar mass 18 g/mol, and the oxygen mass fraction 8/9). `reasoning.derive_tasks.records()` builds one `Derivation` per task and `derive_rule.verify` re-derives the six solvable values in fresh interpreters today: the rule tally is `6 derived, 24 held, 0 refused of 30`. The 24 controls are refusals; a held refusal is not a derive and never enters the ledger.
* **The four symbolic school forms** are the answers the live question path already returns with a `derive` plan for `like-terms`, `quadratic-roots`, `derivative` and `indefinite-integral`. A `Derivation` value is an exact `Fraction`, so each record claims a numeric consequence of the stack's symbolic answer, checked against the live answer in a focused test:
  * `2(3x - 4) + 5x` simplifies to `11x - 8`; at `x = 1` it is `3`;
  * `x^2 - 5x + 6 = 0` has roots `x = 2` and `x = 3`; their sum is `5`;
  * the derivative of `4x^3 - 2x^2 + 7x - 9` is `12x^2 - 4x + 7`; at `x = 1` it is `15`;
  * the indefinite integral of `3x^2 + 2x` is `x^3 + x^2 + C`; with `C = 0` at `x = 1` it is `2`.
* **No existing row changes class.** The table row and the three addressed rows stay recall; they are explained in `DERIVED_COUNT_STUDY.md` §9 and are not reclassified.

## 2. The questions

* **H1.** Do the planner's six solvable tasks (`task-S1` to `task-S6`) each gain a ledger row classed `derived` citing its record id, with the existing 23 rows unchanged?
* **H2.** Do four new declared records exist for the symbolic school answers — like terms `3`, quadratic roots `5`, derivative `15`, indefinite integral `2` — and does each value match the live stack's symbolic answer at the declared point (or the sum of its roots)?
* **H3.** Does `derive_rule.verify` return `derived` for all 21 declared records and for the planner's six solvable task records, with 0 refused (rule `21 of 21`, tasks `6 derived / 24 held / 0 refused of 30`)?
* **H4.** Does the ledger now read `derived` 29 of 33 (87.87 %), with `table` 1 and `addressed` 3, and does every derived row name its fresh-interpreter check?
* **H5.** Do the controls hold: a planted derivative value one away is refused by `verify`, a record with no script is refused, a float value is refused, and the rule's own four checks still pass?
* **H6.** Is reach unchanged: question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9; no confident-wrong?
* **H7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken and fresh at derived_count 29; no held check runs and no Lean verification is claimed?
* **H8.** Is the explanation of the one table row and three addressed rows recorded in `DERIVED_COUNT_STUDY.md` §9, with no class changed and Task 2 and Task 3 still queued?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **H1** | the planner's six task rows | each of `task-S1` to `task-S6` has a ledger row classed `derived` citing its record id; the existing 23 rows keep their classes and order | — |
| **H2** | four symbolic school records | the four records exist with the four values `3`, `5`, `15`, `2`, and each equals the live stack's symbolic answer evaluated at the declared point (or the root sum) | — |
| **H3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for all 21 declared records and the six solvable task records, 0 refused | — |
| **H4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 29 of 33 (87.87 %), every derived row naming its fresh-interpreter check | — |
| **H5** | controls and refusals | planted one-away derivative refused, no-script record refused, float value refused, rule's own 4 checks hold | — |
| **H6** | reach unchanged | question path 33 / 34, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; derive 14 / table 9 | — |
| **H7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` fresh at derived_count 29; no held check or Lean claim | — |
| **H8** | explanation and queue | the §9 explanation of the four non-derived rows is recorded; no class changed; Task 2 and Task 3 stay queued | — |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The planner's six ledger rows

`faculty_ledger()` gains six rows classed `derived`, `measured_in` `glm_universal.reasoning.derive_tasks`, each citing its record id and its value: `task-S1` 6 m/s, `task-S2` 8 g/cm³, `task-S3` 2500 m, `task-S4` 8/5 m, `task-S5` 18 g/mol, `task-S6` 8/9. The existing 23 rows keep their text, order and class.

### 4.2 The four new declared records

| record id | live symbolic answer | exact value | premises | re-derivation |
|---|---|---|---|---|
| `like-terms-2-3x-4-5x` | `2(3x - 4) + 5x = 11x - 8` | `3` | `a=2`, `b=3`, `c=4`, `d=5`, point `1` | `a*b*x - a*c + d*x` |
| `quadratic-roots-2-3` | `b^2 - 4ac = 1; the roots are x = 2, x = 3` | `5` | `a=1`, `b=-5`, `c=6` | roots from the discriminant; sum |
| `derivative-4x3-2x2-7x-9` | `12x^2 - 4x + 7` | `15` | `a3=4`, `a2=-2`, `a1=7`, `a0=-9`, point `1` | derivative coefficients; value at 1 |
| `indefinite-integral-3x2-2x` | `x^3 + x^2 + C` | `2` | `a2=3`, `a1=2`, point `1` (C = 0) | antiderivative with C = 0; value at 1 |

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` with exact `Fraction` value, text premises, `produced_by` naming the live question and a plain-Python `rederive` script using `Fraction` (and `math.isqrt` for the root) only.

### 4.3 The ledger and the share

`faculty_ledger()` then holds 33 rows: 1 `table`, 3 `addressed`, 29 `derived`. The dashboard share is `29/33` = `87.87` (truncated to two places). The rule reads `21 of 21`, and the task tally stays `6 derived, 24 held, 0 refused of 30`.

### 4.4 The cached blockers measurement

`reasoning/blockers.py` changes again, so its cached measurement `reasoning/_data/blockers.json` is re-taken with its own command (`tools blockers --write`) and recorded. The probe questions, paraphrases, pass mark and scoring rule are unchanged, so the grammar figures stay 2 correct / 1 wrong / 31 refused and 31 stable of 34.

## 5. Controls and refusals

* **Wrong-value control.** The derivative record with value `14` instead of `15` is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` reports 4 of 4 marks and its count equals 21 of 21; `derive_tasks.tally()` stays 6 / 24 / 0 of 30.
* **No-change control.** The existing 23 rows keep their classes (table 1, addressed 3, the original 19 derived); the probe is unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; Task 2 and Task 3 stay queued.

## 6. What is left for later parts of Task 1

The arithmetic, gcd-lcm, prime and conversion answers of the probe that are not yet declared; other stack derivations with exact values; the remaining stack outputs; and the explanation of the four non-derived rows for the owner to consider (recorded in `DERIVED_COUNT_STUDY.md` §9).

## 7. Files

* `studies/DERIVED_COUNT_TWO_STUDY.md` — this study; `studies/DERIVED_COUNT_TWO_STUDY.yaml` — its manifest.
* `studies/DERIVED_COUNT_STUDY.md` — §9, the explanation of the four non-derived rows and the walls.
* `src/glm_universal/reasoning/derive_rule.py` — the four new declared records and the updated docstring.
* `src/glm_universal/reasoning/blockers.py` — six rows for the planner's tasks and four for the symbolic school records; `blockers.json` re-taken.
* `src/glm_universal/tests/test_derive_rule.py` — the 21 records, the symbolic stack answers and the new control.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures, the task rows cited.
* `src/glm_universal/tests/README.md` — the row notes for the two test files.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

To be written after the implementation is measured.
