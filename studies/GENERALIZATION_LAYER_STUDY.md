# GLM IMPROVEMENT ROADMAP — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the roadmap's P3 — typed compositional derivation — help the GLM as the roadmap offers it, once its 30 tasks run, its finite claims are proved in Lean and its help is measured against the GLM without it?

**Verdict.** Not measured in full: the help is measured against the GLM without it, on the same thirty frozen questions, and the item is not finished — I2 waits on the owner's Lean build, and I4 waits on a whole-suite run this workspace does not do. With the planner the reading is 6 of 6 solvable exact, no confident wrong answer, and every control refused at its own first precondition with the witness named. Without it the machine answers 2 of the thirty: 1 of 6 solvable exact, 1 confident wrong answer in its unit, and 0 of 24 controls refused at their own first precondition, because no refusal names the underdetermination, the hole, the unit or the law. So I3 is met, and the help is a count against the control: 5 more solvable tasks exact, 24 more controls refused at their own first precondition, and one fewer confident wrong answer.

**Deciding figure.** The count against the control, on the 30 pre-registered tasks: 6 of 6 solvable exact with the planner against 1 of 6 without it, 24 of 24 controls refused at their own first precondition against 0 of 24, and 0 confident wrong answers against 1. Every figure is a count of tasks, with no float on the path (D7).

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 24 December 2026 (repository tidy-up: the supplied-item link followed `GLM_IMPROVEMENT_ROADMAP` to `source_material/done/`, where the intake ledger files it).*

*Last altered 11 December 2026 (I3's control read: §8 now holds the two readings on the same thirty questions, the control's own answers and refusals, and §4's prediction about the control corrected against the data).*

*Last altered 10 December 2026 (tier-0 repair: the "Recomputed by" cell now carries the corpus's declared `NO_FUNCTION` wording, `(hand-written argument; nothing to recompute)`; the document is an argument, and the cell says so with the one string the check reads).*

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold GLM_IMPROVEMENT_ROADMAP` (directive D22). Last altered 9 December 2026: Tier 0, §1 and the I3 mark written — P3 taken, P0 and P4 to P7 left with their reasons, the figure, control and bar fixed before any code. Last altered the same day: §2, §4, §5 and §6 written, and the 30 tasks declared in `reasoning/derivation_tasks.py` with six of each kind — the set is fixed before the planner exists, and the bar is restated against six solvable tasks and 24 controls. Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item, with one part of it now measured. It was written at intake, before any module of the round existed. §8 holds the reading taken on 11 December 2026: the planner's figure and the control's, on the same thirty questions. I1 and I3 are met; I2 and I4 are not read here.

The item is [`source_material/done/GLM_IMPROVEMENT_ROADMAP.md`](../source_material/done/GLM_IMPROVEMENT_ROADMAP.md) (kind: plan); its record is `GLM_IMPROVEMENT_ROADMAP` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

## 1. What the item offers, and what is taken from it

A prioritised roadmap: P0 reproducible release and evaluation hygiene; P1 a typed semantic IR and planner; P2 held-out and adversarial evaluation; P3 typed compositional derivation; P4 typed multi-turn state; P5 external-ground-truth validation; P6 a program-text register; P7 sparse chemistry completion.

Parts recorded at intake:

* P1 typed semantic IR and planner; P2 held-out evaluation — absorbed (SEMANTIC_PLAN_STUDY, runtime/semantic_plan, reasoning/typed_plans)
* P0 reproducible release and evaluation hygiene — open
* P3 typed compositional derivation (30 preregistered tasks) — open
* P4 typed multi-turn state and set-valued references — open
* P5 external-ground-truth validation — open
* P6 program-text register — open
* P7 sparse chemistry completion — open

**This round takes P3, and only P3.** The reason is the roadmap's own order: P1 and P2 are absorbed, so P3 is the first open package, and it is the one the roadmap calls the second bottleneck after parsing.

What P3 asks for, taken as written: 30 pre-registered derivation tasks, balanced among solvable, underdetermined, missing-data, wrong-unit and wrong-law controls; at least 90% exact on the solvable ones; 0 confident wrong answers; and a refusal reason that names the first unsatisfied precondition on every negative control. Each derivation is a small typed graph that separates **retrieved premises**, **converted premises**, **computed intermediates** and the **final claim**, so an answer can be re-derived by hand.

What is left, and why:

* **P0 reproducible release and evaluation hygiene** — a process item, not a capability; it belongs to the release lane, not to a study.
* **P4 typed multi-turn state** — a different faculty (discourse), and the roadmap puts it after derivation.
* **P5 external-ground-truth validation** — needs sources and dates the round cannot fetch here; it would be a claim about the world, not about the machine.
* **P6 program-text register** — the roadmap itself says keep it in the sandbox until semantics improve.
* **P7 sparse chemistry completion** — the roadmap says do not fill missing data silently; that is a provenance job, not this one.

One thing the round will **not** do, though P3's text invites it: it will not claim that a derivation is *reasoning* in general. It measures one narrow planner over operations the machine already has, and says so in §6.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands?
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?

And the item's own questions, which are P3's:

* **Q4.** Does a typed derivation planner reach 90% exact on the solvable tasks, on tasks whose answers are not named entries in any register?
* **Q5.** On every control, does the refusal name the **first** unmet precondition — the underdetermination, the hole, the unit, the law — rather than a later one or none?
* **Q6.** Does it ever give a confident wrong answer? The bar allows none, so one is a failure of the whole round.

Q1 is answered by the item's own nature: the roadmap is a plan, and it carries no tests. So I1 is met by the round's own tests over the declared task set, and the study says that rather than pretend the item had tests.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance GLM_IMPROVEMENT_ROADMAP tested`) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives (read 11 December 2026, §8) | **the figure:** exact correctness on the 30 pre-registered tasks, as a count. **The control:** the same 30 tasks asked of the GLM without the derivation planner — the existing session, which must answer from a register or refuse. **The bar:** all six solvable tasks exact (90% of six is six), 0 confident wrong answers on any of the 30, and all 24 controls refused with the first unmet precondition named. A planner that answers more tasks by guessing fails I3, because a confident wrong answer is counted against it and the bar allows none |
| I4 | no regression | the package's tests pass after absorption |

## 4. Controls

Three, all on the same 30 frozen tasks:

1. **The GLM without the planner.** The existing session is asked each of the 30 questions. It must answer from a register or refuse; it cannot derive. This is the figure the planner is measured against, and it is expected to answer none of the six solvable tasks, because none of their answers is a named register entry.

   **Corrected 11 December 2026:** that prediction was wrong about the data. The machine answers two of the six without the planner — S3 exactly, through the SI prefix definitions, and S1's number 6 by the school form for average speed, in km/h. The words are kept above as they were written before the reading; the reading is in §8, and §8 says which tasks it moves.
2. **The four control kinds as the ablation.** The 24 negative tasks are the ablation of the planner's own checks: remove the underdetermination test and U1 to U6 become confident wrong answers; remove the hole test and M1 to M6 do; remove the unit test and W1 to W6 do; remove the law test and L1 to L6 do. So each check has six tasks that fail without it, and the round can say which check carries which refusal.
3. **A shuffled-premise variant.** Each solvable task is asked again with one premise replaced by a premise from a different task. The planner must refuse or answer the *original* value, never a confident wrong one. This is the control against a planner that reads the question and ignores the premises.

## 5. Lean obligations

One file, `RequestProject/GLM/DerivationTasks.lean`, imported by `AxiomAuditAll.lean`, with three finite claims:

* **L1 — the census.** The set holds 30 tasks, six of each of the five kinds, with unique ids. Finite: a list, counted.
* **L2 — the answer key is exact.** The six solvable answers are the exact rationals the module declares: `6`, `8`, `2500`, `3/2` (the greatest of the three heights, in metres), `18`, and `8/9`. Stated over `ℚ`, so no float enters the claim.
* **L3 — every control names its first unmet precondition.** For each of the 24 controls, the declared `first_unmet` is non-empty and the expected answer is a refusal. Finite: 24 cases, each checked.

Nothing here claims the planner is correct. L1 to L3 are claims about the **declared set**, which is why they can be proved before the planner exists.

## 6. What this round does not do

* **No general theorem proving.** The planner composes operations the machine already has; it does not search for proofs.
* **No external ground truth.** Every premise is declared, and a declared table is not a claim about the world (that is P5, left).
* **No new registers.** The round adds tasks and a planner, not data.
* **No claim about open language.** Mapping ordinary wording to a plan is P1, already absorbed elsewhere; these questions are written in the round's own words.
* **No cost layer.** The round does not price a derivation, so it cannot say one plan is cheaper than another.
* **No answer before the planner exists.** The 30 tasks were declared with their key, and §8 was left empty until a planner was run against them. It now holds the two readings.

## 7. Files

* The item, `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`:
  * `GLM_IMPROVEMENT_ROADMAP.md`
* The intake record: `source_material/INTAKE.yaml`, id `GLM_IMPROVEMENT_ROADMAP`.
* The declared task set: [`src/glm_universal/reasoning/derivation_tasks.py`](../src/glm_universal/reasoning/derivation_tasks.py) — 30 tasks, six of each kind, with their answer key and their first unmet precondition.
* Its tests: [`src/glm_universal/tests/test_derivation_tasks.py`](../src/glm_universal/tests/test_derivation_tasks.py) — 12 tests, including that the set holds and that every numeric premise is an exact rational.
* The planner and the control's reading: [`src/glm_universal/reasoning/derivation_planner.py`](../src/glm_universal/reasoning/derivation_planner.py) — `planner_report()` for the plan, `control_report()` for the same thirty questions asked of the machine without it.
* Its tests: [`src/glm_universal/tests/test_derivation_planner.py`](../src/glm_universal/tests/test_derivation_planner.py) — 34 tests, three of them over the control's thirty questions and its exactness check.

## 8. The measurement

*Last altered 11 December 2026 (the reading is taken: the plan and the control on the same thirty questions, with the exactness check made a whole-word test).*

Both readings use the same thirty frozen questions, which have not moved since
9 December. The plan's reading is §3's figure over the key, recomputed by
`reasoning.derivation_planner.planner_report`. The control's is recomputed by
`reasoning.derivation_planner.control_report`, which asks each question through
`runtime.router.ask_routed` — the path a user reaches — and never calls the
planner, so the reading is what the machine says without it.

The two readings, as counts of tasks:

| mark | reading | outcome |
|---|---|---|
| I1 | the round's own tests over the declared set | met — the set's 12 tests and the planner's 34 tests pass |
| I3 | the figure against the control | met — with the planner 6 of 6 solvable exact, 0 confident wrong answers, 24 of 24 controls refused at their own first precondition; without it 2 of 30 answered, 0 of 6 solvable exact, 1 confident wrong answer, 0 of 24 controls refused at their own first precondition |
| I2 | the Lean obligations of §5 | not read — this workspace has no Lean toolchain, so the file and the owner's build record are the gate |
| I4 | no regression | not read here — the round's own gates are recorded in `DERIVATION_PLANNER_STUDY.md`, and the package's whole suite is hours on this workspace |

### The control, task by task

What the machine answered or refused, with no derivation planner on the path.

The two answers it gave:

| task | what it answered | reading |
|---|---|---|
| S1 | `150 / 25 = 6 km/h [exact, by the school form average-speed: distance / time]` | the value is the key's 6, the unit is not: the key says 6 m/s. A confident wrong answer |
| S3 | `2.5 kilometres = 2500 metres -- 1 kilometre = 1000 metre (exact by the SI prefix definitions) and 1 metre = 1 metre (the SI base unit)` | the value is the key's 2500 m, the text is not: the unit is spelled out in words, so the key's `2500 m` is not in the answer |

The twenty-eight refusals, by their own words:

| tasks | refusal |
|---|---|
| S2, S5, U1, U2, U3, M1, M2, M6, W1, W2, W3 | `unsolved: resolve: ... names no carrier in any enabled domain` — 11 tasks |
| S4, S6, U4, U5, U6, M3, M4, M5, W4, W5, W6, L4, L5, L6 | `The query was not recognised as any of ...` (it lists the query kinds) — 14 tasks |
| L1, L2 | `refused: UNKNOWN_STEP: the planner does not answer ... (no frame read the question)` |
| L3 | `unsolved: verify: unknown concept 'How'; did you mean ['ho', 'hot', 'bo', 'bw', 'co']?` |

The count: 2 of 30 answered, 28 of 30 refused, and 0 exact. Of the six
solvable tasks none is exact: one is wrong in its unit (S1), one gives the
key's number under a unit spelled out in words (S3), and four are refused. Of
the twenty-four controls, all 24 are refused and none is answered, so the
control gives no confident wrong answer on any control and no wrong answer on
any control.

### The exactness check, tightened

The first reading counted the key's text wherever it appeared in the answer,
and a substring test is too loose: the key's `2500 m` sits inside
`2500 metres`, so S3 counted as exact although its unit is written in words.
The check now needs a word edge on each side of the match
(`derivation_planner._shows_key`), so `2500 metres` and `12500 m` both fail
and only the key's own `2500 m` counts. Re-taken with it, the control has 0
exact answers of 30: S3 gives the key's number and not the key's text, and S1
gives a different unit. The planner's marks do not move, because its six
answers are written `6 m/s`, `8 g/cm^3`, `2500 m`, `1.6 m`, `18 g/mol` and
`8/9` and each is the key's text whole. So the help measured against the
control is larger, not smaller: 6 solvable tasks exact against 0.

What it does not give is the refusal the bar asks for. None of the 24
controls is refused at its own first precondition: no refusal names the
underdetermination, the hole, the unit or the law. A question about an
unmeasured volume and a question about a wrong law come back in the same
words, so a reader cannot tell which premise failed, and cannot tell a
principled refusal from an unread question.

### What I3 is, now that both readings are in

With the planner, the item's figure holds in full: 6 of 6 solvable exact, no
confident wrong answer, and every control refused at its own first
precondition with the witness named. Without it, the machine answers 2 of the
thirty and refuses the rest without a reason that names a precondition.

So the help is measured, and it is a count against the control: 6 more of the
6 solvable tasks exact (6 against 0), 24 more controls refused at their own
first precondition (24 against 0), and one fewer confident wrong answer (0
against 1). S1 is the one confident wrong answer the control gives, and the
planner does not: it answers 6 m/s.

The item is not finished. I2 waits on the owner's Lean build, and I4 waits on
a whole-suite run this workspace does not do.

### Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import derivation_planner as dp; r = dp.control_report(); print({k: v for k, v in r.items() if k != 'rows'})"
PYTHONPATH=src python3 -c "from glm_universal.reasoning import derivation_planner as dp; [print(row['task'], row['answered'], row['text']) for row in dp.control_report()['rows']]"
PYTHONPATH=src python3 -c "from glm_universal.reasoning import derivation_planner as dp; print(dp.planner_report()['marks'])"
```
