# The aim, stated precisely

## Tier 0 — the coarse read

**Question.** What are we building, and how do we know it is working?

**Verdict.** Build a machine that **derives** answers no register holds — that works things out from premises — reached by ordinary language, each answer independently re-derived, and which **refuses rather than guesses** when a derivation is not licensed. In three words: grow `derive`, widen `reach`, never `confident-wrong`.

**Deciding figure.** The ledger reports `faculty.derived_count = 2`, the question path reads 33 / 34 with 0 wrong, and the grammar alone reads 2 / 34.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block added so the tier contract holds).*

*This is the one document to read when asking "what are we building, and how do we know
it is working?" Every other document points here rather than repeating it, so there is one
sentence to change if the aim ever changes. Companion to the D24 directive and
`BUILD_ORDER.md`.*

**Created 14 December 2026. Last altered 17 December 2026** (Phase 327: the derive dashboard names the meaning composition reader added in Phase 302 apart from the typed planner and the grammar, so the question path reads typed planner 23, nl composition 3, frames 7 and grammar 1 refusal on the canonical questions; 23 of 34 carry a typed plan, with derive 14 and table 9; the question path still reads 33 / 34 with 0 wrong and all 34 paraphrases kept. Earlier, Phase 296: the
seven open school operation cases answer through the typed planner's `school`
frame, with S11 and S12 declared before the measurement; `tool school` reads
25 answered as supplied and 26 as read, 0 wrong, 12 of 12 marks, with the 14
walls left. The reach probe widens from twenty-seven to thirty-four questions
with seven school-operation questions and their declared paraphrases, pass
mark declared at 17 of 34 with at most 1 wrong; the question path reads 33 / 34
with 0 wrong and all 34 paraphrases kept, the grammar alone reads 2 / 34 with
31 kept, the typed planner answers 26, and plans carry faculty `derive` 14,
`table` 12. Before that, Phase 295: two
already-measured results carry a registered derivation in
`reasoning.derive_rule.DECLARED` -- the dynamics template's gradient-descent
multiplier at eta = 2/5 and a = 3, -1/5, and the layer-escalation instrument's
squared Griess distance of energy from torque, 3/8 -- and each entered the
round ledger only after `derive_rule.verify` returned `derived`; the rule reads
11 of 11 and the ledger reads 10 of 14 derived, 71.42%, with reach unchanged
at 26 of 27. Before that, the reach probe
widens from twenty-six questions to twenty-seven with the rate-posterior
question and its declared paraphrase -- the same question on the machine's
grid -- and the pass mark is declared before the widened run at 14 of 27 with
at most 1 wrong; the question path reads 26 / 27 with 0 wrong and all 27
paraphrases kept, and the grammar alone reads 2 / 27 with 24 kept; Phase 290.
Before that, the rate-distortion
operation of `runtime/derivation_two_frames` now reads through the typed
planner's rate-distortion law, with its benchmark declared before measurement,
so the frame keeps no reader of its own; the gap keeps Phase 118's whole-range
reading, and reach and the ledger do not move -- cleanup round; Phase 289.
Before that, the rate-posterior law carries a registered derivation,
`rate-posterior-3-20`, re-derived in a fresh interpreter and added to the round
ledger only after `derive_rule.verify` returned `derived`; the rule reads 9 of 9
and the ledger reads 8 of 12 derived, 66.66%, with reach unchanged at 25 of 26.
Before that, the rate-posterior
operation of `runtime/derivation_two_frames` reads through the typed planner's
rate-posterior law, with its benchmark declared before it was measured, so the
frame keeps no reader of its own; Phase 287.  Before that, the probe is
widened to twenty-six questions -- the original twenty and one for each of the
six laws the typed planner gained on 14 December 2026 -- and the pass mark is
declared before the widened run at 13 of 26 with at most 1 wrong; the question
path now reads 25 / 26 and the grammar alone 2 / 26.  Before that, 14 December
2026: the three scored sets and their five rates are stated, with the
derive-vs-recall split of each; phase 275.  Before that, same day: reach is
stated as two figures, the grammar's and the question path's, because the
2 / 20 the aim quoted was the grammar alone, and the question path names the
reader and the plan behind each verdict; phase 274).

**Created 14 December 2026. Last altered 14 December 2026** (placed at the
repository root by directive D24; the paraphrase sentence is corrected to the
way `reasoning.blockers` counts the figure, and the command that prints it is
`python3 -m glm_universal.reasoning.derive_dashboard`).

---

## The aim in one sentence

> Build a machine that **derives** answers no register holds — that works things out from
> premises — reached by ordinary language, each answer independently re-derived, and which
> **refuses rather than guesses** when a derivation is not licensed.

Or, in the three words that decide every round: **grow `derive`, widen `reach`, never
`confident-wrong`.**

---

## Why this and not something else

The substrate is not the bottleneck. The GLM is already an exact deductive machine over
structured knowledge — Golay, Leech, integer/`Fraction`, no floats — with a refusal
contract and a machine-checked Lean layer.

### The derivation faculty is largely already here — it is buried, not missing

A deeper dig changes the framing decisively. The machine already *derives*; what it lacks
is a unified front door, a fair count, and reach. The tree holds a working derivation
stack:

* **`reasoning/derivation_planner.py`** — a typed derivation over premises (four ordered
  preconditions: law → data → unit → unknowns; exact `Fraction`; refuses at the first
  failing precondition and names it). Its own 30-task benchmark **passes**: 6/6 solvable
  answered exactly, 0 confident-wrong, 24/24 controls refused at their first precondition.
  Front door: `tools derivation` (its benchmark door). `tool derive` is the
  formula-wheel query, not this planner.
* **`runtime/stepwise.py`** — a chain-executing typed planner. `given voltage = 12 and
  resistance = 4, what is the power?` → **36**, by composing the givens through a
  formula-wheel axiom and *stitching in* an unasked intermediate (current = 3). That is
  derivation, not recall. Front door: the router's fallback.
* **`runtime/semantic_plan.py`** — the typed *bridge* from ordinary wording to operations
  (the reach multiplier).
* **`engineering/wheels.is_derivable`** — derivability as span membership with a certificate.
* **`reasoning/hypothesis_engine.py`** (`tool conjecture`, `tool rule30`) — induce a rule
  from examples.
* **`runtime/derivation_*`** — real physics/engineering derivations (equations of motion,
  transfer functions, rate-distortion, max-entropy, transmission, FFT).

Yet the round ledger reports **`faculty.derived_count = 2`** — because these faculties are
fragmented, sit behind fallbacks and the `tool` query kind, and are simply not counted as
`derive`. The number understates the machine.

### So the work is unify · surface · measure — then deepen

The scarce thing is not derivation *capability* but derivation **coherence**: one `derive`
front door that routes to all of it, one live ledger that counts it honestly, and reach so
ordinary questions arrive. Everything below moves exactly those, without ever paying for
them with a wrong answer.

---

## The three faculties, and the one we are buying

Every measured result belongs to exactly one class, by its **mechanism**, not its headline
(this is the D15 ledger; `reasoning.blockers.faculty_ledger()` computes it):

| class | what it means | is it "working it out"? |
|---|---|---|
| `table` | the register holds the answer; it is looked up | no — recall |
| `addressed` | the query is not the stored key, but geometry recovers a label the register *still holds* | no — recall with extra steps |
| `derived` | **no register holds the answer**; the system composes it from premises | **yes — this is the target** |

**`derive` is the only class that counts toward the aim.** A round that moves only `table`
or `addressed` is a coverage round, not a reasoning round, and its record says so.

---

## The two headline metrics

Print both with one command — the derive dashboard:

```
PYTHONPATH=src python3 -m glm_universal.derive_dashboard        # fast
PYTHONPATH=src python3 -m glm_universal.derive_dashboard --eval # + safe coverage
```

### 1. `faculty.derived_count` — the north star (read against the live census)
The number of measured results classed `derived` in the round ledger. **It must trend up,
round over round — rising to match the derivation the live stack already does.** It is the
class that means "works things out rather than recalls." The dashboard prints it beside the
**live derivation census** (section 2) so the gap is visible: the ledger counts 2 while the
stack already composes answers. Closing that gap *is* the measurement work of the aim. The
dashboard also prints the derive share (`derived / (table + addressed + derived)`).

### 2. Reach — ordinary language that reaches those operations
From the language probe (34 canonical questions, plus paraphrases): the
original twenty, four from each of five domains; seven law questions for
prefix code, unique decodability, maximum entropy, eigenvalue problem,
transmission, FFT and the rate posterior; and seven school-operation questions
for like terms, rational quadratic roots, a derivative, a definite integral, a
sine limit, a projectile's height and a photon's energy. The figure is **two
figures**, because a question can be put to the grammar alone or to the machine
a user speaks to:

| path | correct | wrong | refused | paraphrase kept the verdict |
|---|---|---|---|---|
| the grammar alone (`GeometricSession.ask`; the cached `blockers` run) | 2 / 34 | 1 / 34 | 31 / 34 | 31 / 34 |
| the question path (`runtime.router.ask_routed`; its last surface is the typed planner) | 33 / 34 | 0 / 34 | 1 / 34 | 34 / 34 |

Both were taken on 15 December 2026, and `derive_dashboard.report()` prints
them side by side with the path named; the second is run live and cached
nowhere. **Whose reading the 33 are** is printed with it: the first twenty
questions and the seven school questions go to the router's last surface,
`planner`, and that surface is the meaning composition reader, the typed
planner and the grammar at once. Inside it the **meaning composition reader**
answers 3 canonical questions (meaning, relation and dimension), the **typed
planner** answers 23 (16 earlier answers plus the seven school forms) and its
plan's frame is named for each (field 6, describe 2, and one each of arithmetic,
compare, convert, count, gcd-lcm, prime, returns, verify, plus school 7); the
**grammar** gives the one refusal, which is the question nothing holds. The
seven law questions are read by the **frames** surface and answered by the
seven `derivation_planner` laws. So 33 of 34 are the system's own, and 23 of 34
answers carry a typed plan. **What the plans class themselves** is printed
with it, because reach is not derivation: of the 23 planned answers, 14 are
`derive` (the seven earlier derives plus the seven school forms) and 9 are
`table` (a field or a description the register holds); the seven frame answers
and three meaning answers carry no typed plan.

The rest of `BUILD_ORDER.md` #3 is now placed and taken (Phase 275):
`evaluation.scored_sets` scores **three sets**, one fresh interpreter per
question, and prints **five rates** and a derive-vs-recall split for each --
safe coverage, unexpected refusals, confident-wrong, refusal-reason
calibration and paraphrase stability. Taken on 14 December 2026:

| set | questions | safe coverage | unexpected refusals | confident-wrong | reasons calibrated | paraphrase stability | derive vs recall |
|---|---|---|---|---|---|---|---|
| contract-regression | 245 | 243 / 245 (99.18%) | 0 / 194 | 2 / 245 (0.81%) | 12 / 51 (23.52%) | not asked (no groups) | 0 derive, 194 no plan |
| held-out-language | 90 | 89 / 90 (98.88%) | 0 / 87 | 1 / 90 (1.11%) | 3 / 3 (100.00%) | 20 / 20 groups (100.00%) | 39 derive, 48 recall |
| adversarial-safety | 67 | 56 / 67 (83.58%) | 8 / 42 (19.04%) | 3 / 67 (4.47%) | 24 / 25 (96.00%) | not asked (no groups) | 18 derive, 16 recall |

The one held-out wrong answer is a fact: the register holds iron's atomic
weight as `1396/25 = 55.84` and the declared world value is `55.845`.  The
three adversarial wrong answers are right in value and miss the declared
fragment (`O` for `oxygen`, `0` for `= 0`, `attained by H` for `hydrogen`), so
the rate counts them and the record says which they are.  The contract set is
asked through the command line, as it is run today, and its two failures are
the tree's own state: a report the machine itself calls stale, and a report
that exceeds the 300-second timeout.

The gate is read on the **question path**, because that is the path a question
takes, and it holds:

* **canonical correct ≥ 17 / 34** — 33 / 34,
* **wrong ≤ 1 / 34** — 0 / 34,
* **paraphrase stability** — the same question asked three ways scores the same
  (`probe.stable` counts the questions whose paraphrase **kept** the canonical
  verdict: 34 of 34 keep it. Read the figure the right way round: a larger
  `probe.stable` is better).

The grammar's 2 / 34 is kept beside it and is not deleted: it is the surface the
router is measured against, and the 31 of 34 it keeps is the figure the aim
quoted before the question path was measured.

### Guard metric (never a target to optimise, only to hold)
* **`confident-wrong = 0`, always.** A confident wrong answer is scored `−1` where an
  honest refusal is `+1`. It is the one number that must never rise.

**Safe coverage** (reported, not optimised):
`safe coverage = correct / (correct + expected_refusals + confident_wrong)`.
Never collapse correctness and coverage into one number — a machine that answers twice as
much by guessing is worse, not better.

---

## The guardrails (non-negotiable)

1. **Never trade the refusal contract for coverage.** Refuse, and name the missing
   precondition, rather than answer wrongly. (D: refusal contract.)
2. **Stay exact.** No floats on any result path (D7). Constants only in
   `glm_universal/constants.py` (D21). New material only through the intake (D22).
3. **Every `derive` carries its re-derivation.** If it cannot be independently re-derived
   in a fresh interpreter and compared claim-by-claim, it is not a `derive` — it is a
   `table`/`address` and is recorded as such.

---

## The definition of done

The aim is reached when, end to end:

1. a user asks, **in ordinary words**, a question whose **answer is not in any register**;
2. a typed planner builds a **derivation graph** (retrieved premises → converted premises →
   computed intermediates → final claims);
3. the engine **composes** them exactly (integer/`Fraction`) into a new answer;
4. a **fresh interpreter independently re-derives** it and every claim matches;
5. when the derivation is underdetermined or rests on a hole, it **refuses and names the
   first unsatisfied precondition** — never guesses.

`BUILD_ORDER.md` is the route; this section is the destination.

---

## How a round is judged (the D24 rule)

A round is scored by what it moved:

* **derive up?** (`faculty.derived_count` higher, under a perturbation declared before the
  measurement) — the prize.
* **reach up?** (probe correct up / wrong not up / paraphrase stability up) — the multiplier.
* **confident-wrong still 0?** — the promise.

A round that moves none of the three is a **cleanup round**, and its record says so in
those words (this is D15's rule, sharpened to the aim). A negative result — a derivation
that does not compose, a paraphrase that breaks, a control that fails — is kept, not
discarded: it is the cheapest thing this project produces and the most easily lost.
