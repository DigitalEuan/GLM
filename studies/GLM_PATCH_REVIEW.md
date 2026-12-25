# The `glm_patch` folder — a review before adoption

## Tier 0 — the coarse read

**Question.** Does the supplied `glm_patch` folder name a real gap in the GLM's derivation work, and which parts of it belong in this tree?

**Verdict.** Good for here, with the five repairs and one gate change. The patch names the gap correctly: the round ledger counted 2 derived results while a tested derivation stack already exists. The five repairs are placed and tested: D24, the three aim documents, `reasoning/derive_dashboard.py`, `reasoning/derive_rule.py`, `reasoning/derive_tasks.py` and `reasoning/derive_facade.py`. The dashboard prints 33 correct, 0 wrong and 1 refusal of 34, with reader attribution typed planner 23, nl composition 3, frames 7 and grammar 1 refusal. The owner's decision of 17 December 2026 absorbs the item.

**Deciding figure.** 24 of 24 directives present; question path 33 correct, 0 wrong and 1 refusal of 34 with all 34 paraphrases kept; by reader typed planner 23, nl composition 3, frames 7, grammar 1 refusal; 23 of 34 canonical answers carry a typed plan (derive 14, table 9); 43 tests pass across the four derive test files.

**Recomputed by.** `glm_universal.reasoning.derive_dashboard.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Created 14 December 2026.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Last altered 17 December 2026 (Phase 327: absorbed after the five repairs and the gate change; the dashboard names the meaning composition reader, the three aim pointers are in place, the manifest opens, and the four derive test files pass).*

*Last altered 14 December 2026: step 3 of §5 is
placed -- `reasoning/derive_facade.py` is the one `derive` front door, and a
result enters the ledger only after `reasoning.derive_rule` passes it: 30
questions, 6 values, 24 refusals held, 0 refused, 0 conflict, 0 unfolded, with
S1 answered by `semantic_plan` and four by `derivation_planner`. Step 2 of §5 is
placed as well -- `reasoning/derive_tasks.py` puts the planner's thirty tasks
under the rule of step 2, one record apiece, and the count is 6 of 30 as
values and 24 of 24 refusals held, none refused. Step 1 is placed too:
directive D24, the three aim documents at the repository root, the instrument
at `reasoning/derive_dashboard.py` with an exact share, and
`tests/test_derive_dashboard.py`. Repairs 1 to 5 of §3 are made. Neither round
moves `derive` or `reach`, so both are recorded as **cleanup rounds**.*

A review of
[`source_material/done/glm_patch`](../source_material/done/glm_patch), brought
into this branch from `main` on 14 December 2026 (merge `5a513676`). The owner
decided on 17 December 2026 to absorb the patch after retest and repair; the
five repairs and the gate change below are placed and tested, and the folder is
filed in `done/`. What follows is what the folder holds, what I ran, what held,
what does not fit this tree, and a verdict.

## 1. What the folder holds

Six files, 970 lines, prepared 14 December 2026 from an external read of the
tree.

| file | lines | what it is | the patch puts it at |
|---|---|---|---|
| `AIM.md` | 157 | one aim in one sentence: grow `derive`, widen `reach`, never `confident-wrong`; three result classes; two headline metrics; guardrails; a definition of done | `AIM.md` (new, root) |
| `BUILD_ORDER.md` | 229 | a leverage-ordered route of seven items, #0 to #6, each with a goal, a build, a place and a gate | `BUILD_ORDER.md` (new, root) |
| `CAPABILITY_MAP.md` | 75 | the derivation and planning stack the patch says is buried rather than missing | `CAPABILITY_MAP.md` (new, root) |
| `D23_DERIVE_DIRECTIVE.md` | 123 | the new directive's text, three one-line pointers, and the gate that closes the patch | fold into `PROJECT_DIRECTIVES.md`, `AGENTS.md`, `ITERATE.md`, `STATUS.md` |
| `derive_dashboard.py` | 274 | a read-only instrument: the round ledger, a live derivation census, and the language probe | `src/glm_universal/derive_dashboard.py` |
| `README.md` | 112 | how to apply the patch in five steps | — |

The argument: the machine recalls well (`table`, `addressed`) and derives little,
and the round ledger says `faculty.derived_count = 2`. The patch says that number
understates the machine, because a tested derivation stack already exists and
sits behind fallbacks and the `tool` query kind. So the first work is to unify,
surface and measure it, not to build a derivation planner.

## 2. What I ran here, and what it showed

I copied `derive_dashboard.py` into the package, ran it, and removed the copy.

```
1. The round ledger (D15 accounting)
  table (recall)                 1
  addressed (geometric recall)   3
  DERIVED (works it out)         2
  derive share                   2/6 (33%)
2. The live derivation census
  derivation_planner (tool derive) 6/6 solvable exact, 24/24 controls refused -- PASSES
  stepwise chain planner         present
  typed planner (semantic_plan)  present
  wheel derivability (is_derivable) present
  hypothesis engine (tool conjecture/rule30) present
3. Language reach
  probe correct 2 / 20   probe wrong 1 / 20   probe refused 17 / 20
  paraphrase stability 17
```

Five things held on this tree:

1. **The dashboard runs in 0.45 s and writes nothing.** It printed the figures
   the patch predicts, to the digit, with no repair.
2. **The ledger is as the patch says:** `table` 1, `addressed` 3, `derived` 2,
   read from `reasoning.blockers.faculty_ledger()`.
3. **The census is as the patch says:** `derivation_planner.planner_report()`
   reads 6 of 6 solvable exact and 24 of 24 controls refused at the first
   precondition, and the other four engines import.
4. **The composition claim is real here.** `GLM.py -q "given voltage = 12 and
   resistance = 4, what is the power?"` answers `36`, and its own trace says it
   stitched the unasked intermediate `current = 3` through the W1 axiom. That is
   a composition, not a lookup.
5. **The probe figures are the cached ones:** 2 correct, 1 wrong, 17 refused.

I did not run `--eval`. It runs one fresh interpreter per case and the patch
calls it slow; its safe-coverage row is therefore unchecked.

## 3. What does not fit this tree

The patch calls itself drop-in. It is not. Five repairs are needed before one
line of it is installed.

| # | what the patch says | what this tree holds | the repair |
|---|---|---|---|
| 1 | "Add directive **D23** … so `report directives` reads 23/0" | **D23 is taken**: an item is read folder by folder, and the report reads **23 of 23** directives with every instrument present | number it **D24**, and give it an instrument the report can find — a code span that exists, such as `glm_universal.reasoning.derive_dashboard` and a test file. The report also fails a directive with no section or no table row. |
| 2 | `_safe_coverage` computes `round(100.0 * correct / denom, 1)`, and the derive share divides with `/` | **D7: no floats.** The suite's declared float sites are exactly two modules, and neither is this one | compute the share with `exact_forms.decimal`, in whole parts or a decimal string. As written, the file would fail the exactness gate. |
| 3 | `AIM.md`: "unstable: `probe.stable = 17`, meaning 17 of 20 move under paraphrase" | `blockers.py` counts `stable` when the canonical and the paraphrase verdict **agree**, so 17 kept the same verdict and **3 moved** | the sentence is inverted. Fix it, or the aim's reach target measures the wrong thing. |
| 4 | the command is `report directives` | the command is `python3 -m glm_universal.tools directives` | one string, in three places. |
| 5 | four new root documents and no test | D17 stamps every created or altered file; D5 says a study is not finished until it is implemented, wired and tested. The corpus tier-0 rule also wants a "Recomputed by" line for a document that makes a claim | stamp the documents, and give the dashboard a test that holds its figures and its refusals. The patch's optional tier-0 registration is the same work. |

One more, and it is the important one. **BUILD_ORDER #1's gate is the wrong
gate.** It asks that `faculty.derived_count` "now equals the census". Two numbers
agree the moment one is computed from the other, and the ledger stops being a
measurement. The patch's own `AIM.md` gives the honest rule in its third
guardrail: a `derive` is counted only when a **fresh interpreter independently
re-derives it** and every claim matches. The gate should be that check, plus
`confident-wrong = 0`, plus the count recorded with its rule. Equality with a
census of "the module is present" is not a measurement of derivation.

## 4. What is right, and worth having here

* **The aim is said once, in one sentence, with one guard.** The tree has 251
  studies and 23 directives, and no single sentence that says what a round is
  for. `AIM.md` is that sentence, and it does not weaken the refusal contract.
* **The three classes are the tree's own.** `table`, `addressed`, `derived` is
  `reasoning.blockers.faculty_ledger()`; the patch does not invent an
  accounting. It only asks the ledger to count what the stack produces.
* **The dashboard reads only.** It reuses `faculty_ledger()`, the cached
  `blockers.json` and the presence of five engines. No float on its output path
  once repair 2 is made. It is cheap enough to run every round.
* **The first item is wiring, not building.** `BUILD_ORDER` #1 is right: the
  derivation is here, and the cheap work is one front door and one honest count.
* **Negative results are kept.** "A round that moves neither derive nor reach is
  a cleanup round and says so" is this tree's own D15 rule, sharpened.

## 5. Verdict

**Good for here, with the five repairs and one gate change.** The patch names the
gap correctly and prices the first move correctly. Nothing in it contradicts D7
or D21 or the refusal contract; one line uses a float, the directive number
collides, and the paraphrase sentence is read backwards.

If the owner agrees, the order I would take:

1. **D24, the aim documents and the instrument.** Place `derive_dashboard.py` as
   `reasoning/derive_dashboard.py` with the exact share, add D24 and its table
   row with a real instrument, add `tests/test_derive_dashboard.py`, stamp the
   documents. Gate: `tools directives` reads 24 of 24, the dashboard prints, the
   test holds the figures.
2. **The ledger rule, then the front door.** (Step 1 is done. Step 2 is
   placed: `reasoning/derive_rule.py`, then `reasoning/derive_tasks.py` for the
   planner's thirty tasks. Step 3, the front door, is placed too:
   `reasoning/derive_facade.py`.) Write the counting rule first — a
   `derive` is a result a fresh interpreter re-derives, and nothing else — and
   only then fold the facade's results into the ledger. Gate: `confident-wrong`
   0, and each counted `derive` carries its re-derivation.

   The door puts one question to four routes in `BUILD_ORDER` #1's order --
   `semantic_plan`, `stepwise`, `derivation_planner`, `toolbox` -- and names the
   route that spoke; a question no route reads is refused with every route's
   reason. The fold adds no count of its own: the facade's status is the rule's
   verdict, one derivation appears once, and two cases are stricter than the
   rule -- a route value that disagrees with the re-derivation is a `conflict`,
   and an answer with no declared record is `unfolded`; neither is a derive.
   Over the thirty questions: 6 values, 24 refusals held, 0 refused, 0 conflict,
   0 unfolded, in 12 s. One finding belongs to the reach step and not to this
   one: the `semantic_plan` route says `6 km/h` for the 150 m in 25 s question,
   where the task's key says `6 m/s`, so the number agrees and the unit word
   does not.
3. **Reach.** Taken on 14 December 2026 (Phase 274), on `BUILD_ORDER` #2's own
   terms. The gate holds on the **question path**: the twenty probe questions
   through `runtime.router.ask_routed` -- whose last surface is the typed
   planner -- score **19 correct, 0 wrong and 1 refusal** (the sky question
   nothing holds), and **all 20** paraphrases keep the verdict; the 60 held-out
   paraphrases score 57 correct and 3 correct refusals with 0 wrong. The figures
   the dashboard quoted -- 2 correct, 1 wrong, 17 refused, 17 of 20 stable -- are
   the **grammar alone** (`GeometricSession.ask`), and the report now prints both
   paths with the path named, the second run live. The unit finding of step 3 is
   fixed: a mean speed says the units it was read in, so `150 m in 25 s` answers
   `6 m/s`. Reach moved as a printed figure, not as a capability: the router
   already reached these answers and the instrument was quoting the grammar.

A round that does step 1 moves neither `derive` nor `reach`. By the patch's own
rule, it is a **cleanup round**, and would say so. Steps 2 and 3 are taken; step
3 moves reach **as printed**, and its record says so in those words.

## 6. The bar at absorption

**Criterion.** The patch is absorbed when the five repairs and the gate change are in place: `tools directives` reads 24 of 24 with every named instrument present, the derive dashboard prints, the three aim pointers sit in `AGENTS.md`, `ITERATE.md` and `STATUS.md`, and the four derive test files pass.

**Result.** All criteria hold on 17 December 2026 (Phase 327): `tools directives` reads 24 of 24, the derive dashboard prints 33 correct, 0 wrong and 1 refusal of 34 with reader attribution typed planner 23, nl composition 3, frames 7, grammar 1 refusal, the three pointers are present, and the four derive test files pass (43 tests). The owner's decision of 17 December 2026 absorbs the item.

**Lean obligations.** None. The patch states no finite claim that needs a Lean proof; the placed code is Python and its claims are tested by the four derive test files.
