# GLM IMPROVEMENT ROADMAP — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the roadmap's P3 — typed compositional derivation — help the GLM as the roadmap offers it, once its 30 tasks run, its finite claims are proved in Lean and its help is measured against the GLM without it?

**Verdict.** Not yet measured: this is the pre-registration for **P3 only**, written before any module of the round exists. P1 (typed semantic IR and planner) and P2 (held-out evaluation) are already absorbed in `SEMANTIC_PLAN_STUDY`, so P3 is the first open package by the roadmap's own order.

**Deciding figure.** Exact correctness on the 30 pre-registered derivation tasks: at least **90% of the solvable tasks exact** — with six solvable tasks that is **all six** — **0** confident wrong answers on any of the 30, and **all 24** controls refused with a reason that names the **first unmet precondition**. Every figure is a count of tasks, with no float on the path (D7).

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 10 December 2026 (tier-0 repair: the "Recomputed by" cell now carries the corpus's declared `NO_FUNCTION` wording, `(hand-written argument; nothing to recompute)`; the document is an argument, and the cell says so with the one string the check reads).*

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold GLM_IMPROVEMENT_ROADMAP` (directive D22). Last altered 9 December 2026: Tier 0, §1 and the I3 mark written — P3 taken, P0 and P4 to P7 left with their reasons, the figure, control and bar fixed before any code. Last altered the same day: §2, §4, §5 and §6 written, and the 30 tasks declared in `reasoning/derivation_tasks.py` with six of each kind — the set is fixed before the planner exists, and the bar is restated against six solvable tasks and 24 controls. Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: this is a draft pre-registration written at intake. No mark has been taken, and no module of the round exists.

The item is [`source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`](../source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md) (kind: plan); its record is `GLM_IMPROVEMENT_ROADMAP` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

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
| I3 | the help it gives | **the figure:** exact correctness on the 30 pre-registered tasks, as a count. **The control:** the same 30 tasks asked of the GLM without the derivation planner — the existing session, which must answer from a register or refuse. **The bar:** all six solvable tasks exact (90% of six is six), 0 confident wrong answers on any of the 30, and all 24 controls refused with the first unmet precondition named. A planner that answers more tasks by guessing fails I3, because a confident wrong answer is counted against it and the bar allows none |
| I4 | no regression | the package's tests pass after absorption |

## 4. Controls

Three, all on the same 30 frozen tasks:

1. **The GLM without the planner.** The existing session is asked each of the 30 questions. It must answer from a register or refuse; it cannot derive. This is the figure the planner is measured against, and it is expected to answer none of the six solvable tasks, because none of their answers is a named register entry.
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
* **No answer before the planner exists.** The 30 tasks are declared with their key; §8 stays empty until a planner is run against them.

## 7. Files

* The item, `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`:
  * `GLM_IMPROVEMENT_ROADMAP.md`
* The intake record: `source_material/INTAKE.yaml`, id `GLM_IMPROVEMENT_ROADMAP`.
* The declared task set: [`src/glm_universal/reasoning/derivation_tasks.py`](../src/glm_universal/reasoning/derivation_tasks.py) — 30 tasks, six of each kind, with their answer key and their first unmet precondition.
* Its tests: [`src/glm_universal/tests/test_derivation_tasks.py`](../src/glm_universal/tests/test_derivation_tasks.py) — 12 tests, including that the set holds and that every numeric premise is an exact rational.

## 8. The measurement

Not yet taken.
