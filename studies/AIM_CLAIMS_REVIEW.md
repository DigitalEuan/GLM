# The aim documents read claim by claim

## Tier 0 — the coarse read

**Question.** Do the claims of the three aim documents hold against this tree?

**Verdict.** A reading of every claim in the three documents placed at the repository root on 14 December 2026 against this tree: 22 verified, 7 corrected, 9 unchecked of 38 claims.

**Deciding figure.** Totals: 22 verified, 7 corrected, 9 unchecked of 38 claims.

**Recomputed by.** (hand-written argument; nothing to recompute)

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** A reading of every claim in the three documents placed at the repository root on 14 December 2026 against this tree: 22 verified, 7 corrected, 9 unchecked of 38 claims.


*Last altered 25 December 2026 (repository check: tier-0 block added so the tier contract holds).*

*Created 14 December 2026. Last altered 15 December 2026.*

A reading of every claim in the three documents placed at the repository root on
14 December 2026 — [AIM.md](../AIM.md), [BUILD_ORDER.md](../BUILD_ORDER.md) and
[CAPABILITY_MAP.md](../CAPABILITY_MAP.md) — against this tree. Each claim is
marked one of three ways:

| mark | what it means |
|---|---|
| **verified** | read in the tree, or run here, and it holds as written |
| **corrected** | it did not hold as written; the document now carries the tree's figure or name |
| **unchecked** | not established here: a proposal that is not in the tree yet, or a number that needs a run this round did not make |

Totals: **22 verified, 7 corrected, 9 unchecked** of 38 claims. This document is
a reading, not a study: its tier-0 block states the totals below and names no
recomputing function.

## AIM.md

| # | claim | mark | evidence |
|---|---|---|---|
| 1 | `faculty.derived_count = 2` | verified | `reasoning.blockers.faculty_ledger()`: table 1, addressed 3, derived 2 — also printed by `reasoning.derive_dashboard` and by `tools brief` |
| 2 | the derivation planner's 30-task benchmark passes: 6/6 exact, 24/24 controls refused at the first precondition | verified | `derivation_planner.planner_report()` marks K1 and K3, read by the dashboard |
| 3 | the planner checks four ordered preconditions (law, data, unit, unknowns) and refuses at the first that fails | verified | the report's K1/K3 strings and the tool's own text; the source was not read line by line this round |
| 4 | `runtime/stepwise.py` is 3,041 lines | verified | `wc -l` |
| 5 | `stepwise` answers `V=12, R=4 → P=36` by stitching the unasked `current = 3` | verified | run here: `GLM.py -q "given voltage = 12 and resistance = 4, what is the power?"` prints `ANSWER 36` and the step that computes `current = 3` |
| 6 | `engineering.wheels.is_derivable` is callable | verified | imported; attribute present |
| 7 | `reasoning/hypothesis_engine.py` is present (3,390 lines) | verified | `wc -l` |
| 8 | `reasoning/hypothesis_tools.py` is present | verified | file exists |
| 9 | the language probe reads 2 correct, 1 wrong, 17 refused of 20 | verified | the cached `reasoning/_data/blockers.json`; not re-run this round |
| 10 | `derivation_planner.py` is 585 lines | corrected | it is **882** lines; the document now says 882 |
| 11 | the planner's front door is `tool derive` | corrected | `tool derive` is the formula-wheel query (`wheels.derive_query`); the planner's benchmark door is `tools derivation`. The document now says so |
| 12 | `runtime/semantic_plan.py` is 1,947 lines | corrected | it is **2,290** lines |
| 13 | `probe.stable = 17` means 17 of 20 move under paraphrase | corrected | `blockers.py` counts `stable` when the paraphrase kept the canonical verdict, so **17 kept it and 3 moved**; the sentence is now the right way round |
| 14 | the derivation programs are `derivation_frames.py` with `derivation_two/three/four_*.py` | corrected | there is no `derivation_two.py`; the tree holds `derivation_frames.py`, `derivation_report.py`, `derivation_scripts.py`, `derivation_three_*` and `derivation_four_*`. The document now lists the tree's names |

## BUILD_ORDER.md

| # | claim | mark | evidence |
|---|---|---|---|
| 15 | `runtime/parser.py` exists | verified | file exists |
| 16 | `runtime/router.py` exists | verified | file exists |
| 17 | `runtime/conversation.py` exists | verified | file exists |
| 18 | `runtime/discourse.py` exists | verified | file exists |
| 19 | `runtime/planner_loop_report.py` exists | verified | file exists |
| 20 | `evaluation/planner_loop_cases.py` exists | verified | file exists |
| 21 | `runtime/tct_engine.py` and `python_tct.py` exist | verified | both under `runtime/` |
| 22 | `reasoning/carried_read.py` and `carried_fork.py` exist | verified | files exist |
| 23 | `reasoning/batch_machine.py` and `batch_speech.py` exist | verified | files exist |
| 24 | `runtime/stepwise_two.py` through `stepwise_five.py` exist | verified | four files exist |
| 25 | `reasoning/operation_escalation.py` exists | verified | file exists |
| 26 | `reasoning/fold_machine.py` and `planner_ladder.py` exist | verified | files exist |
| 27 | the corpus check has an external-path defect that resolves `/opt/.manus/…` outside the repository | corrected | no such path is in `corpus/` here; the defect is not this tree's, and the document's #0 no longer reads as a repair this round owes |
| 28 | `check_repository.sh` is the repository's own green check | unchecked | there is no such file here; `scripts/rebuild_lean.sh` exists. What a green check means in this tree is still the owner's `signoff`, which is held |
| 29 | evaluation sets will live in `evaluation/heldout/` and `evaluation/adversarial/` | unchecked | a proposal: neither exists yet |
| 30 | external ground truth will live in `knowledge/external_truth/` | unchecked | a proposal: it does not exist |
| 31 | Lean certificates will live in `src/lean/RequestProject/GLM/Derivation/` | unchecked | Phase 294 wrote `Geometry.lean` and `LayerEscalation.lean` there (10 theorems, audited, `lean_check` static OK), but Lean does not build in this workspace, so no certificate is verified and the build stays the owner's |
| 32 | `stepwise` runs only when the primary planner refuses | unchecked | not traced this round: the router's order was not read far enough to say |
| 33 | vocabulary expansion was already proved not to help | unchecked | no such measurement was read this round |
| 34 | directive D23 is free to use | corrected | this tree's **D23** is the folder-by-folder reading; the aim's directive is **D24**. The three documents now cite D24 |

## CAPABILITY_MAP.md

| # | claim | mark | evidence |
|---|---|---|---|
| 35 | the toolbox holds `derive`, `conjecture`, `rule30`, `arc`, `induce`, `compile`, `frame`, `kappa`, `majority` and `evidence` | verified | all ten names are in `runtime.toolbox.TOOLS`, which holds 56 tools |
| 36 | the `tool` query surface has 32 query kinds | unchecked | the count was not established: the kinds are not one exported list under that name |
| 37 | the hypothesis engine is the Rule 30 study's engine, "v18" | unchecked | the engine is present; the version label was not read |
| 38 | safe coverage and confident-wrong come from `evaluation.harness` under `--eval` | unchecked | the code path is guarded and slow; `--eval` has not been run, here or in the round that placed the dashboard |

## What this reading changes

* Six numbers and names in the documents are now the tree's: the two line
  counts, the planner's door, the paraphrase reading, the derivation file list,
  and the directive number.
* The corpus `/opt/.manus` defect is **not** in this tree, so BUILD_ORDER #0
  keeps only the parts this tree owes: the environment, the dashboard, and the
  Lean lane's decision.
* The unchecked claims are proposals, and the documents already read as
  proposals where they are unchecked. Two of them — the evaluation sets and the
  external ground truth — cannot be verified until they are built, and the two
  numbers that could be checked this round (the query-kind count and the
  `--eval` figures) were not, and say so.

*Last altered 14 December 2026 (the reading; the six corrections were also made
to the root documents, and the review's own D24 corrections were already in
place).*
