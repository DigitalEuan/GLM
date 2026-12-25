# Growing the derived count honestly: Task 1 part 1, counting what the stack already derives

## Tier 0 — the coarse read

**Question.** Can the round ledger's derived count grow honestly — by listing three derivations the rule already re-derives but the ledger does not count, and declaring six new records for answers the live question path already returns with a `derive` plan — with every value re-derived in a fresh interpreter before it counts?

**Verdict.** The round ledger grows from derived 10 of 14 to 19 of 23 (82.60 %) and the derive rule reads 17 of 17, re-derived in a fresh interpreter with 0 refused: the three declared records the ledger did not list gain their rows, and six new records match the live question path's own `derive` answers (the molar mass of water, a definite integral, a sine limit, a projectile height, a photon energy and metres in feet). The four non-derived rows stay table (1) and addressed (3), so 100 % of the old 14 rows is not possible; reach and confident-wrong are unchanged.

**Deciding figure.** derived 19 of 23 rows (82.60 %) and 17 of 17 declared records re-derived; question path 33 of 34 correct, 0 wrong, 1 refused, 34 of 34 paraphrases stable; grammar alone 2 of 34 with 1 wrong; plan split derive 14 / table 9.

**Recomputed by.** `glm_universal.reasoning.blockers.faculty_ledger`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 21 December 2026 by the development round of Phase 438 (directives D7 and D13; owner direction D-022): the pre-registration of Task 1 part 1, written before any record or ledger row is added.*

*Last altered 21 December 2026 (Phase 439: §9 added, the plain-English explanation of the one table row and the three addressed rows and the walls there).*
*Last altered 21 December 2026 (Phase 438: the result, the tables and the marks are recorded in §8).*

## 0. What this document is

Task 1 of the owner's active development queue of 21 December 2026 is **grow the derived count honestly**. `AIM.md` names the aim: grow `derive`, widen `reach`, never `confident-wrong`. The round ledger (`reasoning.blockers.faculty_ledger`) classes every measured result by its mechanism: `table` (the register holds the answer), `addressed` (geometry recovers a label the register still holds) and `derived` (no register holds the answer; the system composes it from premises). Only `derived` counts toward the aim.

The ledger on 21 December 2026 reads **1 table, 3 addressed and 10 derived of 14 rows** — 10/14 = 71.42 %. The four non-derived rows are classed by mechanism and are recall: they cannot become `derived` without changing what they are. **100 % of these 14 rows is therefore not possible.** The count grows instead by adding honest `derived` rows, each backed by a declared derivation record that a fresh interpreter re-derives from its declared premises alone (`reasoning.derive_rule`). A record counts only when `derive_rule.verify` returns `derived`; a value with no re-derivation, a wrong value or a float is refused.

The tree already holds 11 declared records and all 11 verify as `derived`, but the ledger lists only the 8 that arrived with the laws of 14 and 15 December 2026. Three verified records — `stepwise-power-36`, `thermal-voltage-300` and `fb-trace-resistance` — are not listed in the ledger at all. And several answers the live question path already returns with a `derive` plan are not yet declared records. This round is **part 1** and takes two small steps:

1. list the three already-declared, already-verified derivations in the ledger;
2. declare six new records for derivations the question path already performs on the 34-question probe, and list them in the ledger only after the fresh interpreter re-derives each value.

Later parts of Task 1 remain queued: the typed derivation planner's six solvable benchmark tasks, the school operations that are not a single exact number (like terms, quadratic roots, derivative), the arithmetic/gcd/prime examples, and further stack outputs. Task 2 (scored-set failures and refusal reasons) and Task 3 (reach) stay queued.

## 1. Why these nine rows, and why honesty allows them

* **The three unlisted records** already sit in `reasoning.derive_rule.DECLARED`; `derive_rule.verify` re-derives each in a fresh interpreter today. They were measured before the ledger was built (the typed chain planner's power answer, the thermal voltage and the fb trace resistance) and were simply never given a ledger row. Listing them is not new capability; it is a fair count of what the rule already checks.
* **The six new records** are answers the live `ask_routed` path already returns with a `derive` plan on the probe questions: the molar mass of water (`theme` field frame recomputed on read), the definite integral, the sine limit, the projectile height, the photon energy and the conversion of 3 metres to feet. No register holds these answers; each is computed from premises. Each new record's value must equal the stack's own exact output, and each is re-derived in a fresh interpreter from its declared premises alone.
* **The ledger's `addressed` and `table` rows stay exactly as they are.** No class is changed to inflate the share.

## 2. The questions

* **G1.** Do the three already-declared records not listed (`stepwise-power-36`, `thermal-voltage-300`, `fb-trace-resistance`) each gain a ledger row classed `derived`, with the record id in the reason, and are the existing 14 rows unchanged?
* **G2.** Do six new declared records exist for derivations the live probe answers with a `derive` plan — molar mass of water `3603/200`, definite integral `12`, sine limit `5`, projectile height `5`, photon energy exact `1989/4000000000000000000000`, and 3 metres in feet `1250/127` — and does each value equal the stack's own exact output?
* **G3.** Does `derive_rule.verify` return `derived` for every one of the six new records and all declared records, from the declared premises alone in a fresh interpreter, with 0 refused?
* **G4.** Does the ledger now read `derived` 19 of 23 (82.60 %), with `table` 1 and `addressed` 3, and does every derived row name a fresh-interpreter check?
* **G5.** Do the controls hold: a planted wrong value is refused by `verify`, a record with no script is refused, a float value is refused, the rule's own four checks still pass, and a new record whose value differs by one from the stack output is refused?
* **G6.** Is reach unchanged: on the 34-question probe the question path reads 33 correct, 0 wrong, 1 refused, with 34 of 34 paraphrases stable; the grammar alone reads 2 correct, 1 wrong and 31 refused; the typed planner answers 23 canonical questions and the plan split stays `derive` 14 / `table` 9; no confident-wrong?
* **G7.** Is the change exact and scoped: `derive_rule.py` and `blockers.py` have 0 float sites and 0 certain float divisions; the focused tests pass; the blocked `blockers.json` cache is re-taken by its own command and recorded; no held check runs and no Lean verification is claimed?
* **G8.** Are the owner decisions D-017 to D-023 recorded in `WORK.yaml`, the three `.s1p` files and the `.mp3` file recorded with size and SHA-256 and unchanged, and `cent_compiler_v12/tests` left aside in the `CENT_WHEELS_STUDY` register, with no parked wiring done this round?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **G1** | the three unlisted declared records | each gains a ledger row classed `derived` citing its record id; the existing 14 rows keep their classes and order | met |
| **G2** | six new declared records from live `derive` answers | the six records exist with the six values named in §2; each value equals the live stack output exactly | met |
| **G3** | fresh-interpreter re-derivation | `derive_rule.verify` returns `derived` for each of the 17 records, 0 refused, and each value is re-derived from its declared premises alone | met |
| **G4** | the raised ledger | `faculty_ledger` reads table 1, addressed 3, derived 19 of 23 (82.60 %), each derived row naming its fresh-interpreter check | met |
| **G5** | controls and refusals | planted wrong value refused, no-script record refused, float value refused, rule's own 4 checks hold, and a new record one away from the stack output is refused | met |
| **G6** | reach unchanged | question path 33 / 34 correct, 0 wrong, 1 refusal, 34 / 34 paraphrases stable; grammar alone 2 / 34 with 1 wrong; typed planner 23; plan split derive 14 / table 9 | met |
| **G7** | exactness, tests and scope | the two touched modules have 0 float sites and 0 certain float divisions; focused tests pass; `blockers.json` is re-taken and fresh; no held check ran and no Lean verification is claimed | met |
| **G8** | decisions and parked data | D-017 to D-023 recorded; three `.s1p` files and the `.mp3` file recorded with size and SHA-256 and unchanged; `tests/` left aside in the register; no parked wiring done | met |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The three ledger rows for existing records

`faculty_ledger()` gains three rows, each `"class": "derived"`, `"measured_in": "glm_universal.reasoning.derive_rule"`, with a reason that names the record id: `stepwise-power-36`, `thermal-voltage-300` and `fb-trace-resistance`. The existing 14 rows keep their text, order and class.

### 4.2 The six new declared records

Each is a `Derivation` in `reasoning.derive_rule.DECLARED` whose `value` is an exact `Fraction`, whose `premises` are declared numbers as text, whose `produced_by` names the live command that produced the answer, and whose `rederive` is a plain-Python script over `Fraction` only (no import of this package).

| record id | live answer | exact value | premises | re-derivation |
|---|---|---|---|---|
| `molar-mass-water-3603-200` | `what is the molar mass of water?` → `3603/200 (= 18.015)` | `3603/200` | H `1008/1000`, O `15999/1000`, counts 2 and 1 | `2*H + 1*O` |
| `integral-3x2-2x-0-2` | `evaluate the definite integral: the integral from 0 to 2 of (3x^2 + 2x) dx` → `12` | `12` | coefficients `3` and `2`, lower `0`, upper `2` | `3*upper^3/3 + 2*upper^2/2 - F(lower)` |
| `sine-limit-5x-x` | `what is the value of the limit as x goes to 0 of sin(5x)/x` → `5` | `5` | `a = 5`, `b = 1` | `a / b` under `sin(t)/t -> 1` |
| `projectile-height-30-20-10` | projectile at 30°, 20 m/s, g = 10 m/s² → `5 m` | `5` | speed `20`, exact `sin(30°) = 1/2`, gravity `10` | `(speed * sin_angle)^2 / (2 * gravity)` |
| `photon-energy-400nm` | photon at 400 nm, h = 6.63e-34 J s, c = 3e8 m/s → `4.97e-19 J` rounded | `1989/4000000000000000000000` | h `6.63e-34`, c `3e8`, wavelength 400 nm = `1/2500000` m | `h * c / wavelength` (exact rational; the form's declared rounding gives 4.97e-19) |
| `metres-3-in-feet` | `convert 3 metres to feet` → `1250/127 (= 9.8425 rounded to 4 places)` | `1250/127` | length `3`, foot factor `381/1250` m | `length / foot_in_metres` |

Their ledger rows are added only when `derive_rule.verify` returns `derived` for each; each row's reason names its record id.

### 4.3 The ledger and the share

`faculty_ledger()` then holds 23 rows: 1 `table`, 3 `addressed`, 19 `derived`. The derived share is computed as a `Fraction` by `derive_dashboard.share` and printed as the exact fraction `19/23` and the decimal `82.60` (truncated to two places, as the dashboard already does). The rule reads `17 of 17` re-derived.

### 4.4 The cached blockers measurement

`reasoning/blockers.py` is in the digest of its own cached measurement `reasoning/_data/blockers.json`. Adding ledger rows changes that digest, so the cache is re-taken with its own command (`tools blockers --write`) so the cache stays fresh; the probe questions, their paraphrases, the pass mark and the scoring rule are unchanged, so the probe figures must stay 2 correct / 1 wrong / 31 refused on the grammar and 31 stable of 34. The re-take is recorded with its effect; it is not a corpus check or a pinned take.

## 5. Controls and refusals

* **Wrong-value control.** A new record whose value is one away from its re-derivation (for example `3604/200` for the water molar mass) is refused by `verify`.
* **Silent record control.** A record with no script is refused and never counts.
* **Float control.** A `Derivation` built with a float value raises `RuleError`.
* **Rule control.** `derive_rule.check()` still reports 4 of 4 marks and its count equals the declared 17 of 17.
* **No-change control.** The 14 existing ledger rows keep their classes (`table` 1, `addressed` 3, the original 10 `derived`) and the probe's 34 questions are unchanged.
* **Refusals.** No held check runs; no stored measurement other than the module's own `blockers.json` cache is re-taken; no Lean verification is claimed; the parked data is not wired.

## 6. What is left for later parts of Task 1

The typed derivation planner's six solvable benchmark tasks (its 24 controls are refusals, held not derived); the school operations whose answer is symbolic or a pair (like terms, quadratic roots, derivative); the arithmetic, gcd-lcm and prime examples; other stack derivations with exact values; and comparing the ledger's derived count against the live census engine by engine. Each later part declares before code and adds rows only after a fresh interpreter re-derives the value.

## 7. Files

* `studies/DERIVED_COUNT_STUDY.md` — this study; `studies/DERIVED_COUNT_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/derive_rule.py` — the six new declared records and the updated docstring.
* `src/glm_universal/reasoning/blockers.py` — three rows for the existing records and six for the new records; the cached measurement re-taken into `src/glm_universal/reasoning/_data/blockers.json`.
* `src/glm_universal/tests/test_derive_rule.py` — the 17 records, the six values against the stack, and the controls.
* `src/glm_universal/tests/test_derive_dashboard.py` — the raised ledger and share, the report and JSON figures.
* `src/glm_universal/tests/README.md` — the row notes for the two test files.
* `studies/CENT_WHEELS_STUDY.md` — the `tests/` register row and a dated note (D-020).
* `source_material/ToDo/formula_wheel/` — the three supplied `.s1p` files (read only); `source_material/ToDo/rgb_study/kittenstrike1-quothello-therequot-158832.mp3` — the supplied audio file (read only).
* `source_material/INTAKE.yaml` — the `formula_wheel` and `rgb_study` records updated with the parked data.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

Measured 21 December 2026 by `glm_universal.reasoning.blockers.faculty_ledger` and `glm_universal.reasoning.derive_rule.ledger`: **8 of 8 marks met** (G1–G8). The ledger reads **table 1, addressed 3, derived 19 of 23 (82.60 %)** and the derive rule reads **17 of 17**, 0 refused.

### 8.1 The three unlisted declared records (G1)

`faculty_ledger()` gains three rows classed `derived`, each `measured_in` `glm_universal.reasoning.derive_rule`, citing its record id: `stepwise-power-36` (the typed chain planner's 36 W from 12 V and 4 ohm), `thermal-voltage-300` (k_B T / q at 300 K) and `fb-trace-resistance` (687/15625000 ohm). The existing 14 rows keep their class, order and text. G1 is met.

### 8.2 The six new declared records (G2, G3)

Each new record in `derive_rule.DECLARED` is the live question path's own answer, and each value was re-derived in a fresh interpreter from the declared premises alone:

| record id | live answer | exact value | verify |
|---|---|---|---|
| `molar-mass-water-3603-200` | `3603/200 (= 18.015)` | `3603/200` | derived |
| `integral-3x2-2x-0-2` | `F(2) - F(0) = 12` | `12` | derived |
| `sine-limit-5x-x` | `sin(5x)/x -> 5` | `5` | derived |
| `projectile-height-30-20-10` | `... = 5 m` | `5` | derived |
| `photon-energy-400nm` | `4.97e-19 J` (rounded from the exact rational) | `1989/4000000000000000000000` | derived |
| `metres-3-in-feet` | `1250/127 (= 9.8425 rounded)` | `1250/127` | derived |

A focused test asks the six questions through `ask_routed` and checks each answer contains its fragment and its plan carries `faculty` `derive`; it passes. G2 and G3 are met.

### 8.3 The raised ledger (G4)

`faculty_ledger()` holds **23 rows: `table` 1, `addressed` 3, `derived` 19**. `derive_dashboard.share` reads the exact fraction `19/23` and the decimal `82.60` (truncated to two places). Every derived row is either one of the two measured results (equation checking and the norm family's containment order) or names a `derive_rule` record re-derived in a fresh interpreter. G4 is met.

### 8.4 Controls and refusals (G5)

A planted record for the water molar mass one step away (`3604/200`) is refused by `verify` with `rederived` `3603/200` and `disagrees` in its detail; a record with no script is refused; a `Derivation` built with a float value raises `RuleError`; `derive_rule.check()` reports 4 of 4 marks and its count equals `{"derived": 17, "of": 17}`. G5 is met.

### 8.5 Reach unchanged (G6)

On the 34-question probe the question path reads **33 correct, 0 wrong, 1 refused**, with **34 of 34 paraphrases stable**; the grammar alone reads **2 correct, 1 wrong and 31 refused**; the typed planner answers 23 canonical questions and the plan split is `derive` 14 / `table` 9 (frames 7, meaning composition 3, grammar 1 refusal). No confident-wrong. G6 is met.

### 8.6 Exactness, tests and scope (G7)

`derive_rule.py` and `blockers.py` each have `module_float_sites == {}` and `module_certain_float_divisions == ()`. The cached blockers measurement is re-taken by its own command (`tools blockers --write`), digest `8c110077b3828953c17c79e4bee48cce12415b951d8eb2f2d28874d035705145`, and reads `faculty.derived_count` 19 with the probe figures unchanged. The focused tests (`test_derive_rule.py`, `test_derive_dashboard.py`, `test_blockers.py`) pass: 40 passed in 53.36 s; `test_derive_rule.py` holds 14 tests now. No held check ran (the corpus checks, cache census, pinned takes and sign-off gates stay held by the owner) and no Lean verification is claimed. G7 is met.

### 8.7 Decisions and parked data (G8)

Owner decisions D-017 to D-023 are recorded in `WORK.yaml`. The three calibrated VNA files are in `source_material/ToDo/formula_wheel/` exactly as supplied (`ring slot measured.s1p` 10,103 B, SHA-256 `d916949b...0f4d`; `short.s1p` 14,037 B, SHA-256 `b1b77b24...9d78`; `delay_short.s1p` 18,331 B, SHA-256 `ddb0a75d...8e67`). The audio file is in `source_material/ToDo/rgb_study/kittenstrike1-quothello-therequot-158832.mp3` (43,467 B, SHA-256 `4fd527d1...b5cf5`). The `formula_wheel` and `rgb_study` intake records carry the parked notes; `CENT_WHEELS_STUDY.md` leaves `tests/` aside as named by D-020; `HISTORY_RECORDED_NOW_V4_STUDY` stays as-is; the iron answer stays 55.84; the ubp items, the Lean build and the standing checks stay on hold. No parked wiring is done this round. G8 is met.

### 8.8 What this means for the aim, and what comes next

The honest count moved without a new capability or a changed class: every new row is a derivation the stack already performs, checked by the existing rule. **100 % of the old 14 rows is not realistic** while the table and addressed rows are classed by mechanism — they are recall. The derived count can keep rising as more stack derivations get declared records: the typed derivation planner's six solvable benchmark tasks and its laws already re-derived elsewhere, the school forms with symbolic answers (like terms, quadratic roots, derivative), the arithmetic, gcd-lcm, prime and conversion answers, and further stack outputs. Task 1 later parts, Task 2 (fix scored-set failures and refusal reasons) and Task 3 (widen reach) remain queued in order.

## 9. What the one table row and the three addressed rows are, and the walls there

*(Added 21 December 2026, Phase 439, at the owner's request: a plain-English explanation of the sentence in §0.)*

The ledger sorts a result by **how** the system gets the answer, not by how hard the question sounds. Two of the three classes are recall:

* **table (1 row)** — "register lookup by exact name (the describe solver)". The solver reads the name in the question, matches it exactly against the register index, and returns the stored row. No geometry is used and no value is computed. The answer was already in the register, so this is recall by mechanism.
* **addressed (3 rows)** — retrieval of a perturbed carrier; classification of a perturbed carrier; dimensional exponent recovery. Here the question is not exactly the stored key: it is the key plus a small declared offset. The lattice geometry (the "address") works out **which** stored carrier was meant, and then the same register supplies the label or the exponents. Geometry recovers which row was meant; it does not build a new value from premises. The answer is still a label the register holds, so this too is recall by mechanism.

So the sentence "One table row and three addressed rows are recall by their mechanism; they cannot become derived without changing what they are." means: these four rows are not under-counted derivations, and they are not derivations that need one more feature. They describe four things the system does that are ways of finding stored values. A `derived` row in this ledger is one where no register holds the answer and the system composes it from premises (by rule, with a fresh interpreter able to work the value out again). The four rows cannot meet that test while they still do what their row describes. Relabelling them as derived would say something untrue about the mechanism, so the ledger does not do it.

The walls are:

1. **The mechanism wall.** For these four rows the answer (the label, or the exponents) is in the register. Fetching a stored value is recall even when geometry finds it or the label is read out of a cell. To become derived, the answer would have to stop being stored and start being computed from other facts. That is a different capability, not a relabel. If the stack gains such a computed result, it would be a **new** row with its own fresh-interpreter record (or measurement); the old retrieval row would remain, as the recall baseline.
2. **The ledger rule wall.** The share is a count of rows in declared classes. Each row's class is fixed by its measured mechanism and pinned by tests (`test_blockers.py`, `test_derive_dashboard.py`). Changing a class without changing the mechanism would make the share lie. The honest way to raise the share is the one Task 1 uses: add new derived rows for derivations that really are computed. That lowers the weight of the four recall rows in the percentage without pretending they are something else.
3. **What is not a wall.** The share is not capped at those four rows forever. The ledger can grow to any size by adding honest derived rows; the four rows stay as a small, permanent recall baseline. "Can it reach 100 %" depends on the denominator: it is 100 % of the declared ledger only if every row in it is derived, and these four rows are in it. The share can approach 100 % as derived rows are added, but the four rows never change class while they remain the same mechanism.

The sensible reading for the owner: the derived count measures how much the machine computes rather than looks up, on a fixed declared ledger. The two recall kinds are kept in the ledger on purpose, so the figure cannot hide the recall the machine still does.
