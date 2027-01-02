# A wider held-out exact derivation benchmark with refusal and perturbation controls

## Tier 0 — the coarse read

**Question.** On a wider held-out exact derivation benchmark beyond the fixed 30 planner tasks — 41 solvable tasks over 41 declared wider laws, 41 first-precondition controls, and paraphrase, irrelevant-given and contradictory-given controls — does the typed derivation planner answer every solvable task exactly with each value re-derived by a fresh interpreter, refuse every control at its first unmet precondition, and keep each verdict under the three controls?

**Verdict.** Measured 2 January 2027 (re-measured in Phase 614 after the §9 planner follow-up): all six marks are met (W1 to W6). The wider benchmark holds 369 rows (41 solvable tasks over the 41 wider laws, 41 controls, 82 base tasks, 164 paraphrase rows, 82 irrelevant-given rows and 41 contradictory-given rows) with 0 leaks and 0 float sites; the planner answers all 41 solvable base tasks with the key's exact value, 0 wrong, refuses all 41 controls at their own first unmet precondition with the witness named, keeps every verdict under both paraphrases and the irrelevant-given variant, and refuses all 41 contradictory-given rows at the data precondition with the repeated premise named, so 0 are answered with a value; the fresh interpreter re-derives 164 of 164 value rows, re-derives the conflict in 41 of 41 contradictory rows and holds 205 refusal rows with 0 records refused. The benchmark holds with 0 confident-wrong rows. The Phase 613 measurement with W6 missed is kept in §8; §9 pre-registered the planner change and §10 records the re-run.

**Deciding figure.** 6 of 6 marks met (W1-W6): 369 rows (82 base, 164 paraphrase, 82 irrelevant-given, 41 contradictory-given), 41 solvable base answered exact, 41 controls held 41/41 with fresh refusals 41/41, 164 value rows freshly derived, 205 refusal rows freshly held, 0 records refused, 0 leaks, 0 float sites; W6 41 of 41 contradictory rows refused at the data precondition with the repeated premise named, 0 answered with a value, fresh conflict re-derived 41/41; 0 confident-wrong rows; benchmark holds; Phase 613 miss kept in §8; 6 tests pass in test_wider_derivation.py.

**Recomputed by.** `glm_universal.reasoning.wider_derivation.wider_derivation_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 2 January 2027 (Phase 613; pre-registration only, before any benchmark code, task item or measurement exists). Last altered 2 January 2027 (Phase 614 measurement: the planner refuses a repeated premise with a conflicting value at the data precondition, naming the repeated premise; the unchanged 369 rows were re-run and W6 is now met while W1–W5 keep their counts; the fixed 30-task key and recorded benchmark rows are unchanged; §8 keeps the Phase 613 miss). Earlier, 2 January 2027 (Phase 614 pre-registration: §9 declares the follow-up planner change and the W6 re-measurement before either exists). Earlier, 2 January 2027 (Phase 613 measurement).*

## 1. What this study pre-registers

Pre-registered only; no benchmark code written, no task item chosen and no row measured. This document declares, before any benchmark code exists, a wider held-out exact derivation benchmark on the typed derivation planner, its controls and its marks (D13). The study follows the strategy review D-035: the ledger reads derived 95/99 and reach 33/34, but the live derivation census reads only 6 of 30 planner tasks as values, so the next step is to measure the planner on wider laws and controls.

The baseline is the fixed 30-task benchmark (`DERIVATION_PLANNER_STUDY`, `derivation_tasks.py`, `derive_tasks.py`): 6 of 6 solvable tasks answered with the key's own answer, 0 confident wrong answers, 24 of 24 controls refused at their own first precondition, and the fresh-interpreter rule re-derives the 6 values and holds the 24 refusals. The fixed 30 tasks, `derive_tasks.py` and `derivation_planner.py` are not edited by this study.

## 2. The wider benchmark, declared first

The benchmark covers the 41 declared planner laws beyond the six laws of the fixed 30 tasks (`speed`, `density`, `conversion`, `maximum`, `molar mass`, `fraction`), in the planner's own `LAWS` order. The ten specialized program laws (`prefix code`, `unique decodability`, `maximum entropy`, `eigenvalue problem`, `transmission`, `fft`, `rate distortion`, `rate posterior`, `information inequality`, `squared distance`) and `mass conversion` (a wrong-law law only) are outside this benchmark.

**The 41 wider laws and their paired control kind.** Each law has one solvable task (S) and one paired control task (C) in the declared kind.

| laws | law names, in order | paired control kind |
|---|---|---|
| 1–10 | `amount`, `efficiency`, `mechanical advantage`, `spring constant`, `extension`, `flow rate`, `heat`, `latent heat`, `temperature change`, `heat capacity` | underdetermined (10) |
| 11–20 | `specific heat`, `efficiency ceiling`, `area`, `height`, `width`, `perimeter`, `force`, `pressure`, `work`, `distance` | missing-data (10) |
| 21–30 | `power`, `time`, `momentum`, `velocity`, `kinetic energy`, `potential energy`, `elastic energy`, `impulse`, `acceleration`, `charge` | wrong-unit (10) |
| 31–41 | `voltage`, `energy`, `frequency`, `period`, `wavelength`, `resistance`, `current`, `weight`, `gravity`, `mass`, `volume` | wrong-law (11) |

So the base benchmark holds 82 tasks: 41 solvable (one per wider law) and 41 controls (10 underdetermined, 10 missing-data, 10 wrong-unit, 11 wrong-law).

**Construction rules (fixed before any run).**

1. **Solvable task.** One task per wider law: exact rational premises in the law's declared units; a question that names the law's quantity; a declared plan (the checks in order); and an expected exact answer written in the task module before any run. Premise values are new and are not copied from the fixed 30 tasks or from the planner's four declared `PERTURBATIONS`; values are chosen so the exact answer is a rational (`Fraction`). No float appears in any premise, plan or key.
2. **Underdetermined control (laws 1–10).** The first two required premise names of the paired solvable task are set to `?`, the remaining premises stay concrete; the task declares the first unmet precondition `two unknowns, one law`.
3. **Missing-data control (laws 11–20).** The first required premise name of the paired solvable task is set to `hole`; the task declares the first unmet precondition "the <premise> is a hole".
4. **Wrong-unit control (laws 21–30).** The first required premise of the paired solvable task keeps its value and is given a declared wrong unit for that law (a same-dimension unit the law does not take, for example `cm` where the law takes `m`, or `min` where it takes `s`); the per-law wrong-unit table is fixed in the task module at authoring time, before any run; the task declares the first unmet precondition "the <premise> is in <wrong unit> where <law unit> is required, and no conversion is licensed".
5. **Wrong-law control (laws 31–41).** The paired solvable premises are unchanged; the question asks the same quantity "using the law speed = distance / time", a law the planner reads by name and which does not relate those premises; the task declares the first unmet precondition "speed = distance / time does not relate these premises".
6. **Held-out meaning.** The benchmark items are new and are declared in a new data-only module before any measurement; no item is one of the fixed 30 tasks and no solvable law is one of the six laws the fixed 30 tasks cover. The cold laws themselves were already written and unit-tested; this benchmark does not claim the planner has never seen a law's equation. "Held out" here means new items over the wider laws, fixed before measurement and not used to change the planner.

## 3. The controls, declared first

**Fresh-interpreter re-derivation.** Every row is checked by the rule of `derive_rule`: plain Python integers and `Fraction` only, in a fresh interpreter with no `PYTHONPATH` and no import of this package, receiving only the row's declared premises as JSON. A value script computes the exact rational from the premises alone and prints its numerator and denominator; a refusal script prints no value and names one precondition. A value row counts as derived only when the fresh value matches the claimed value; a refusal row is held only when the fresh interpreter names the same precondition. A record that fails, carries no script or disagrees is refused and named.

**First-precondition order.** The four preconditions keep the planner's fixed order: law → data → unit → unknowns. A control is held only when the planner refuses at the precondition its kind names, with the task's `first_unmet` witness named in the refusal; a refusal at a later precondition, at no precondition, or with a missing witness is a miss.

**Paraphrase control (two per base task, 82 × 2 = 164 rows).** Each base task gets two paraphrases that keep the same premise names, values and units and the same asked quantity's own noun and law keywords, and change only the scenario wording and sentence form:
* P1: change the scenario noun and the question opening to a "Given that …" sentence form.
* P2: reverse the clause order or use another sentence form with the same scenario and the same question.
Every paraphrase must give the base task's verdict: the same exact value for each of the 41 solvable tasks and the same first precondition and witness for each of the 41 controls. Paraphrase changes wording, not the quantity noun the planner reads.

**Irrelevant-given control (one per base task, 82 rows).** Append one premise `("remark", "7", "count", "declared")` at the end of the premise list. The verdict must be unchanged: the same exact value for each solvable task and the same first precondition and witness for each control.

**Contradictory-given control (one per solvable task, 41 rows).** Append a second premise with the same name and unit as the first required premise of the solvable task and a different exact value (the original value plus 1). The conflicting premise is a data defect, so the first unmet precondition is `data`, and the refusal must name the repeated premise. The planner must refuse and never answer a value. (The planner as it stands does not detect repeated premises; if W6 misses, the miss is kept and names the gap for a later study. No planner change is made in this study's measurement round.)

**The rows.** 82 base tasks + 164 paraphrase rows + 82 irrelevant-given rows + 41 contradictory-given rows = 369 rows. The value rows (41 base solvable + 82 paraphrase + 41 irrelevant-given = 164) each get a fresh-interpreter value re-derivation; the control refusal rows (41 base control + 82 paraphrase + 41 irrelevant-given = 164) and the 41 contradictory-given rows each get a fresh-interpreter refusal check.

## 4. The marks

| mark | met when |
|---|---|
| **W1** | the benchmark holds: 41 solvable tasks over the 41 wider laws and 41 controls (10 underdetermined, 10 missing-data, 10 wrong-unit, 11 wrong-law), 82 base tasks; every task has a unique id, exact rational premises or `hole`/`?`, a question ending in `?`, a declared plan, and a control names its first unmet precondition; every solvable answer key is exact; the run has 369 rows (82 base + 164 paraphrase + 82 irrelevant-given + 41 contradictory-given), 0 missing or duplicate rows, 0 leaks (no solvable key text in a control or refusal row), and 0 float sites in the new modules |
| **W2** | all 41 solvable base tasks are answered by the planner with the key's exact value, 0 wrong; all 164 value rows are re-derived by a fresh interpreter from their declared premises alone and match to the last digit (164/164 derived, 0 refused records); 0 confident-wrong answers |
| **W3** | all 41 controls are refused by the planner at their own first unmet precondition (underdetermined→`unknowns`, missing-data→`data`, wrong-unit→`unit`, wrong-law→`law`) with the task's witness named; 41/41 held; the fresh interpreter's refusal scripts name the same precondition (41/41); 0 controls answered |
| **W4** | both paraphrases of every base task keep the base verdict: the same exact value for the 41 solvable tasks (82/82 rows, each re-derived by a fresh interpreter) and the same first precondition and witness for the 41 controls (82/82 held); 164/164 paraphrase rows agree; 0 wrong values; 0 moved first preconditions |
| **W5** | the irrelevant-given variant of every base task keeps the base verdict: the same exact value for the 41 solvable tasks (41/41, each re-derived by a fresh interpreter) and the same first precondition and witness for the 41 controls (41/41 held); 82/82 unchanged; 0 wrong values; 0 answered controls |
| **W6** | the contradictory-given variant of every solvable task is refused at the `data` precondition with the repeated premise named; 41/41 held; 0 answered with a value; the fresh interpreter re-derives the conflict (41/41) |

**Confident-wrong rule.** A single confident-wrong answer — a solvable row answered with a value other than its key, or any control or contradictory-given row answered with a value — fails the benchmark as a whole and is named row by row, whatever the mark count. A miss is kept as a miss.

## 5. What would count against

W1 missed means the benchmark does not match the declared counts, has a duplicate or missing row, an inexact or leaked key, or a float site in the new modules. W2 missed means a solvable task is refused or answered wrongly, or a value answer fails fresh re-derivation. W3 missed means a control is answered, refused at another precondition, or its witness is not named, or the fresh refusal disagrees. W4 missed means a paraphrase changes a verdict or yields a wrong value; a moved first precondition is a miss. W5 missed means the irrelevant premise changes a verdict. W6 missed means a contradictory-given variant is answered with a value, refused at another precondition, or does not name the repeated premise.

Changing the law list, task items, counts, paraphrase rule, irrelevant-given premise, contradictory-given rule or marks after the measurement begins; editing `derivation_planner.py`, `derivation_tasks.py`, `derive_tasks.py` or the fixed 30-task key inside the measurement round to make marks pass; or writing a re-derivation script that copies the answer key instead of computing from the premises — each voids the affected measurement, and a changed declaration needs a new study or an amended record made before measurement (D13).

## 6. What this study does not claim

It does not change the fixed 30-task benchmark, `derivation_tasks.py`, `derive_tasks.py`, `derivation_planner.py` or the ledger, and it does not edit any stored measurement. It claims no held check, no stored retake, no cache write and no Lean build or verification (Q-002, Q-003). "Held out" means new items over wider laws fixed before measurement, not that the planner has never seen those law equations. The paraphrase control changes scenario wording and sentence form, not the asked quantity's noun, so it does not claim synonym robustness for quantity nouns. It does not claim contradiction detection exists in the planner today; a missed W6 would name that gap for later work. The benchmark's fresh-interpreter re-derivations are benchmark measurements and do not enter `derive_rule.DECLARED` or the round ledger in this study.

## 7. Files and scope

The pre-registration touches only `studies/WIDER_DERIVATION_STUDY.md`, its manifest `studies/WIDER_DERIVATION_STUDY.yaml`, the active task card and platform row in `WORK.yaml`, `STATUS.md`, and the manifest census pin in `src/glm_universal/tests/test_wiring_round.py`. No benchmark code, task module, test module or measurement is written in this round.

The planned next files are `reasoning/wider_derivation_tasks.py` (data only: the 82 base tasks, the law list, the variant rows and a `check`), `reasoning/wider_derivation.py` (the runner, the fresh-interpreter records and `wider_derivation_report`) and `tests/test_wider_derivation.py`. The measurement round reads `derivation_planner.py`, `physics_laws.py`, `derivation_tasks.py`, `derive_tasks.py` and `derive_rule.py` without editing them, writes the task module and runner, runs the 369 rows, and records the marks W1–W6 in this study and its manifest; when a dotted report name exists the manifest census pins and the study is brought level in the same record.

The measurement round wrote those three files, ran the 369 rows, and recorded the result in §8. It edited none of `derivation_planner.py`, `derivation_tasks.py`, `derive_tasks.py` or the fixed 30-task key, ran no held check, stored retake or Lean build, and wrote no stored measurement.

## 8. Result

Measured 2 January 2027: five of six marks are met (W1 to W5) and W6 is missed. The wider benchmark holds 369 rows (41 solvable tasks over the 41 wider laws, 41 controls, 82 base tasks, 164 paraphrase rows, 82 irrelevant-given rows and 41 contradictory-given rows) with 0 leaks and 0 float sites; the planner answers all 41 solvable base tasks with the key's exact value, 0 wrong, refuses all 41 controls at their own first unmet precondition with the witness named, keeps every verdict under both paraphrases and the irrelevant-given variant, and the fresh interpreter re-derives 164 of 164 value rows while holding 205 refusal rows with 0 records refused. W6 is missed: the planner answers all 41 contradictory-given rows with a value because it does not detect the repeated premise, so 0 of 41 are held at the data precondition even though the fresh interpreter re-derives the conflict in 41 of 41 rows. The benchmark fails as a whole on the 41 confident-wrong contradictory rows.

The deciding figure is: 5 of 6 marks met (W1-W5), W6 missed: 369 rows (82 base, 164 paraphrase, 82 irrelevant-given, 41 contradictory-given), 41 solvable base answered exact, 41 controls held 41/41 with fresh refusals 41/41, 164 value rows freshly derived, 205 refusal rows freshly held, 0 records refused, 0 leaks, 0 float sites; W6 0 of 41 held and 41 answered with a value; 41 confident-wrong contradictory rows; 6 tests pass in `test_wider_derivation.py`.

| mark | outcome |
|---|---|
| **W1** | met: 41 solvable tasks over the 41 wider laws, 41 controls (10 underdetermined, 10 missing-data, 10 wrong-unit, 11 wrong-law), 82 base tasks, 369 rows (82 base, 164 paraphrase, 82 irrelevant-given, 41 contradictory-given), 0 missing or duplicate rows, 0 leaks, 0 float sites |
| **W2** | met: 41 of 41 solvable base tasks exact, 0 wrong; 164 of 164 value rows freshly derived, 0 refused records; 0 confident-wrong value rows |
| **W3** | met: 41 of 41 controls refused at their own first unmet precondition with the witness named; 41 of 41 fresh refusal scripts held; 0 controls answered |
| **W4** | met: 164 of 164 paraphrase rows agree (82 of 82 solvable rows exact and freshly derived, 82 of 82 controls keep the precondition and witness and are freshly held); 0 moved first preconditions; 0 wrong values |
| **W5** | met: 82 of 82 irrelevant-given rows unchanged (41 of 41 solvable rows exact and freshly derived, 41 of 41 controls unchanged and freshly held); 0 wrong values; 0 controls answered |
| **W6** | missed: 0 of 41 contradictory-given rows held at the data precondition and 41 of 41 answered with a value; the repeated premise is not detected by the planner; the fresh interpreter re-derives the conflict in 41 of 41 rows |

The fresh-interpreter ledger over the 369 rows is 164 derived, 205 held and 0 refused. The 41 contradictory-given rows are named as confident-wrong answers (`S01-con` to `S41-con`), so the benchmark fails as a whole while W1 to W5 stand; this is the gap §3 declared before the run. The fixed 30-task benchmark, the planner and the stored ledger are unchanged.

## 9. Follow-up: the repeated-premise conflict (pre-registered before the change)

Pre-registered 2 January 2027 (Phase 614) before any planner edit or re-run (D13). This section closes the gap §3 named and §8 kept: the typed derivation planner must refuse a task whose premises repeat the same name with conflicting values. It is an amended record of this study, declared before the measurement; §8 stays the record of the Phase 613 measurement with W6 missed.

**The declared change.** In `reasoning/derivation_planner.py`, at the `data` precondition, the planner checks each premise name against the names already read. When a name repeats with a different exact value, the planner refuses at `data` and its witness names the repeated premise. A repeated name with the same exact value is not a conflict and leaves the plan unchanged. The four preconditions keep their fixed order (law → data → unit → unknowns), and no other planner behaviour changes.

**What stays unchanged.** The fixed 30-task key (`derivation_tasks.py`), `derive_tasks.py` and every recorded row of the wider benchmark (`wider_derivation_tasks.py`: the same 369 rows, questions, premises, keys, plans and expected refusals). The benchmark's fresh-interpreter scripts and records are unchanged.

**The re-measurement.** Re-run `wider_derivation_report(refresh=True)` over all 369 rows after the planner change. W6 is met when all 41 contradictory-given rows are refused by the planner at `data` with the repeated premise named (41/41 held), 0 are answered with a value, and the fresh interpreter still re-derives the conflict (41/41). W1 to W5 must stay met with the same counts (164 value rows freshly derived, 205 refusal rows freshly held, 0 records refused, 0 leaks, 0 float sites), the benchmark must hold with 0 confident-wrong rows, and the fixed 30-task benchmark must stay unchanged at 6/6 solvable exact, 0 wrong and 24/24 controls held.

**What counts against.** Editing `derivation_tasks.py`, `derive_tasks.py`, `wider_derivation_tasks.py` or the fixed 30-task key; refusing a contradictory row at another precondition or without naming the repeated premise; moving any W1 to W5 count; or any confident-wrong answer. The Phase 613 miss is not erased: §8 keeps it, and §10 records the follow-up result.

## 10. Result of the follow-up

Measured 2 January 2027 (Phase 614). `reasoning/derivation_planner.py` now checks the `data` precondition for a repeated premise name with a conflicting exact value and refuses at `data` with the repeated name as witness; an identical repeat is not a conflict. The re-run of `wider_derivation_report(refresh=True)` over the unchanged 369 rows meets W6: all 41 contradictory-given rows are refused at `data` with the repeated premise named (41/41 held), 0 answered with a value, and the fresh interpreter still re-derives the conflict in 41 of 41 rows. W1 to W5 keep their counts (41 solvable base tasks exact, 0 wrong; 41 controls held 41/41 with fresh refusals 41/41; 164 paraphrase rows agree; 82 irrelevant-given rows unchanged; 164 value rows freshly derived, 205 refusal rows freshly held, 0 records refused; 0 leaks; 0 float sites). The benchmark now holds with 0 confident-wrong rows. The fixed 30-task benchmark is unchanged (6/6 solvable tasks exact, 0 wrong, 24/24 controls refused at their own first precondition); `derivation_tasks.py`, `derive_tasks.py` and `wider_derivation_tasks.py` are unchanged, and the stored ledger is unchanged. The focused planner and wider-benchmark test files pass (353 tests); no held check, stored retake or Lean build was run.

The Phase 613 result in §8 stays as the record of that measurement, with W6 missed. In this follow-up the mark table is now: W1 met, W2 met, W3 met, W4 met, W5 met, W6 met; 6 of 6 marks met and the benchmark holds.
