# Stepwise Planner health check: easy, medium and complex multi-step questions

## Tier 0 — the coarse read

**Question.** After the recent rounds, does the Stepwise Planner and its multi-step paths still work on declared questions — easy, medium and complex, with an odd stress question — and can the check state the steps taken, the declared tools used, how a branch recovers, and where it refuses?

**Verdict.** The declared checks should all pass: six Stepwise questions and one Python-dialect loop question answer their declared verdicts and values, each chain takes the declared number of steps, each answerable question uses exactly its declared tools, the narrative recovers its deferred step, a branch not taken is not built, and four refusals refuse by name without a guess. The check is a health check, not a new rule: it should show the multi-step paths in order, or name the first step it is not.

**Deciding figure.** 7 of 7 answerable multi-step questions as declared and 4 of 4 named refusals, 0 wrong; 6 of 6 Stepwise chains pass the chain check and their ladder gate, with 5, 3, 4, 3, 13 and 15 steps in the declared order; 0 unexpected tool steps and 0 skipped-branch steps built.

**Recomputed by.** `glm_universal.evaluation.stepwise_health.stepwise_health_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 22 December 2026 by the development round of Phase 472 (directives D7 and D13; owner direction D-021, D-022 and D024): the Stepwise Planner health check is pre-registered here before any evaluation module or stored run.*

## 0. What this document is

The owner asked whether the Stepwise Planner and the other multi-step paths are still sound after the recent changes. The aim is a machine that works through questions that need more than one step, more than one plan, or a declared tool, and that can loop or branch without guessing.

This check declares a small set of questions in three difficulty bands — easy, medium and complex — plus refusals and one other multi-step path (the Python-dialect loop that calls the planner as a value). One easy question is deliberately odd: it branches on a reachability verdict and then computes inside the taken branch, while the not-taken branch names a value the tool proves it cannot give.

This is a **health check**, not an improvement round. No runtime or reasoning file changes to make the questions pass. If a declared check fails, the failure is recorded and named; it is not fitted around. No held check runs; the holds stay; the iron catch test and every label stay unchanged.

Scoping probes were run on the current tree while choosing the questions. The step counts and tool names in §2 were seen in those probes; the stored run re-asks every question in a fresh interpreter, and the stored report is the measurement of record.

## 1. The marks, declared before the evaluation code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **W1** | pre-registration | this study and its manifest are committed before the evaluation module and the stored run | met (pre-registration commit `e8d1849a`; operation sequences declared before the module was written) |
| **W2** | answerable questions | the 7 answerable questions (E1, E2, M1, M2, C1, C2, P1) reach their declared verdict and value, 0 wrong | met (7/7 correct: E1 `not prime`, E2 `2`, M1 `36`, M2 `29`, C1 `103993/33102`, C2 `103993/33102`, P1 `Fraction(105, 1)`; 0 wrong) |
| **W3** | steps taken | each answered Stepwise chain has exactly its declared step count and the declared sequence of step operations; P1 has its declared 4 route steps | met (E1 4, E2 5, M1 4, M2 3, C1 13, C2 15 steps, every operation sequence as declared; P1 4 route steps) |
| **W4** | declared tool use | each answerable Stepwise question's set of tool-step computations equals its declared tool set (E1 and M1 have none; E2 uses `gates` twice; M2 once; C1 uses `convergent` six times; C2 uses `gates` once and `convergent` six times), and no other tool appears | met (E1 `{}`; E2 `{gates: 2}`; M1 `{}`; M2 `{gates: 1}`; C1 `{convergent: 6}`; C2 `{gates: 1, convergent: 6}`; no other tool step) |
| **W5** | branch recovery | M1 records `deferred` and `moved earlier` origins and takes the asked order current then power; E2 and C2 choose `otherwise`, M2 chooses `then`; the not-taken branch builds no step; C1 and C2 unroll the search loop to the first convergent over the bound and end with a `first` step; P1 composes two planner asks in the Python dialect | met (M1 origins current `moved earlier`, power `deferred`, axioms in order current then power; E2 and C2 choose `otherwise`, M2 chooses `then`, one branch each and exact step counts show no skipped-branch step; C1 and C2 compare values `False, False, False, False, True` then `first`; P1 bridge asks 26 and 79 then adds to `105/1`) |
| **W6** | refusals | the 4 refusal questions (R1–R4) refuse with their declared refusal name, 0 of them answer, and each refusal reason contains its declared word | met (R1 `UNKNOWN_STEP` naming `unobtainium`; R2 `UNKNOWN_STEP` naming `not reachable`; R3 `INCONSISTENT_GIVENS` naming `W1`; R4 `UNKNOWN_STEP` naming `rational`; 0 answered) |
| **W7** | gate and chain health | every answered Stepwise chain passes `stepwise_script.chain_check` and its ladder has no drift and a non-empty gated program; the conservative control holds (`what is the atomic number of iron` is `unread` by the Stepwise layer); the new `test_stepwise_health.py` and `test_tool_verdicts.py` pass; changed modules have 0 float sites and 0 certain float divisions; no stored report or label is edited | met (6/6 chains pass `chain_check`, every ladder has 0 drift and a non-empty gated program; `single_question_unread` true; `test_stepwise_health.py` + `test_tool_verdicts.py` 29 tests and 17 subtests pass; `evaluation/stepwise_health.py` 0 float sites and 0 float divisions; no stored report or label edited) |
| **W8** | record, gain, queue, commit and push | the result and the stored report dated 2026-12-22 are recorded in the study, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml`, `evaluation/README.md` and `tests/README.md`, with the gain note and the next task; the work is committed and pushed to `freebuff/1c4495dac4c80fdbc340144f` | met (study result, six records, stored report, commit and push done in this round) |

A missed mark is the finding, not a fault of the line.

## 2. The declared questions

Each question runs in a fresh interpreter through `evaluation.scored_sets.ask_once`. The Stepwise rows are read directly with `runtime.stepwise.answer`; P1 is read through `runtime.router.ask_routed`, because the Python-dialect frame is another multi-step path. All expected values were worked by hand from the element register and the declared tool rules, and checked in a scoping probe.

### 2.1 Answerable multi-step questions

| id | band | path | question | expected | steps | tools | recovery |
|---|---|---|---|---|---|---|---|
| **E1** | easy | Stepwise composition | what is the atomic number of copper, then multiply it by 3, then is it prime | ANSWER `not prime` | 4 | none | none |
| **E2** | easy (odd stress) | Stepwise conditional + tool verdict | if 0xff is reachable from 0x0, the number of gate moves from 0x0 to 0xff, otherwise the number of gate moves from 0x7 to 0x3 plus 1 | ANSWER `2` | 5 | `gates` x2 | chooses `otherwise`; the not-taken branch is not built |
| **M1** | medium | Stepwise narrative | given voltage = 12 and resistance = 4, find the power, then the current | ANSWER `36` | 4 | none | `current` moved earlier, `power` deferred then retried |
| **M2** | medium (odd stress) | Stepwise conditional + tool value test | if the number of gate moves from 0x7 to 0x3 is equal to 1, the atomic number of copper, otherwise -1 | ANSWER `29` | 3 | `gates` x1 | chooses `then`; the not-taken branch is not built |
| **C1** | complex | Stepwise search loop | the first convergent of pi whose denominator is above 1000 | ANSWER `103993/33102` | 13 | `convergent` x6 | loops over 5 unrolled rounds, stops at the first test that holds, ends with `first` |
| **C2** | complex (odd stress) | Stepwise conditional + search loop | if 0xff is reachable from 0x0, 1, otherwise the first convergent of pi whose denominator is above 1000 | ANSWER `103993/33102` | 15 | `gates` x1, `convergent` x6 | chooses `otherwise`; the not-taken branch is not built; loop recovers as C1 |

Declared operation sequences (one entry per step, in order):

* **E1:** `lookup, literal, mul, prime`
* **E2:** `planned, planned, literal, add, choose`
* **M1:** `given, given, axiom, axiom`
* **M2:** `planned, lookup, choose`
* **C1:** `literal, planned, compare, planned, compare, planned, compare, planned, compare, planned, compare, planned, first`
* **C2:** `planned, literal, planned, compare, planned, compare, planned, compare, planned, compare, planned, compare, planned, first, choose`

For M1 the two axiom steps are `current` then `power`; for C1 and C2 the six `planned` steps are six tool `convergent` values (five denominators and one convergent).

**P1 — other multi-step path (Python dialect loop).**

Question: ``what is the value of `ask("the atomic number of iron") + ask("the atomic number of gold")` ``

Expected: ANSWER `Fraction(105, 1)`, 4 route steps: bridge ask iron (26), bridge ask gold (79), rational addition (105/1), result `Fraction(105, 1)`.

### 2.2 Refusals

| id | band | question | expected refusal | reason must contain |
|---|---|---|---|---|
| **R1** | easy | what is the atomic number of iron plus the atomic number of unobtainium | `UNKNOWN_STEP` | `unobtainium` |
| **R2** | medium | if 0xff is reachable from 0x0, 1, otherwise the number of gate moves from 0x0 to 0xff | `UNKNOWN_STEP` | `not reachable` |
| **R3** | medium | given voltage = 12, current = 2 and resistance = 4, what is the power | `INCONSISTENT_GIVENS` | `W1` |
| **R4** | complex | the first convergent of 22/7 whose denominator is above 100 | `UNKNOWN_STEP` | `rational` |

The pass mark is declared before the stored run: **7 of 7 answerable questions as declared, 4 of 4 refusals by name, 0 wrong**.

## 3. Files

* `studies/STEPWISE_HEALTH_STUDY.md` — this study; `studies/STEPWISE_HEALTH_STUDY.yaml` — its manifest.
* `src/glm_universal/evaluation/stepwise_health.py` — the declared set, scoring, stored report and command line.
* `src/glm_universal/tests/test_stepwise_health.py` — focused tests for the declared set, live answers, refusals and the stored report.
* `src/glm_universal/_derived/stepwise_health_report.json` — the stored report.
* `src/glm_universal/evaluation/README.md`, `src/glm_universal/tests/README.md`, `STATUS.md`, `WHITEBOARD.md`, `WORK.yaml` — the record.

## 4. The result

Measured after pre-registration on 22 December 2026; every question ran in a fresh interpreter. The stored report `_derived/stepwise_health_report.json` reads:

| measure | declared | stored |
|---|---|---|
| answerable correct | 7 | 7/7 |
| refusals named | 4 | 4/4 |
| confident-wrong | 0 | 0/11 |
| Stepwise chains gated | yes | yes (6/6, 0 drift) |
| conservative control | unread | true |

| id | band | verdict | steps | tools | recovery / refusal |
|---|---|---|---|---|---|
| E1 | easy | correct: `not prime` | 4 | none | ordinary composition |
| E2 | easy (odd stress) | correct: `2` | 5 | `gates` x2 | chose `otherwise`; unreachable branch not built |
| M1 | medium | correct: `36` | 4 | none | `current` moved earlier, `power` deferred then retried |
| M2 | medium (odd stress) | correct: `29` | 3 | `gates` x1 | chose `then`; branch not taken not built |
| C1 | complex | correct: `103993/33102` | 13 | `convergent` x6 | 5 unrolled loop rounds, ended with `first` |
| C2 | complex (odd stress) | correct: `103993/33102` | 15 | `gates` x1, `convergent` x6 | chose `otherwise`, then 5 loop rounds |
| P1 | medium, Python dialect | correct: `Fraction(105, 1)` | 4 route steps | bridge asks then rational addition | two planner asks composed in a loop |
| R1 | easy | `UNKNOWN_STEP` | — | — | names `unobtainium` |
| R2 | medium | `UNKNOWN_STEP` | — | — | names `not reachable` |
| R3 | medium | `INCONSISTENT_GIVENS` | — | — | names `W1` |
| R4 | complex | `UNKNOWN_STEP` | — | — | names `rational` |

Pass mark met: yes; mismatches: none. The health check found no failed declared question. It covers the declared set only; it is not a proof about every multi-step question.

## 5. Controls and refusals

* **No-guess control.** Every answer is computed by the existing chain and its own tool or register rule. A branch that the test does not take is never built. A failed tool gives a named refusal, not a number.
* **Exactness control.** All values are exact integers or rationals; no float is built.
* **Non-interference control.** The Stepwise layer still answers `unread` to a single question the planner already answers (`what is the atomic number of iron`).
* **No-change control.** No stored report, label, held check or the iron catch test (`55.84` against `55.845`, D-021) is changed.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM.** It gives a repeatable health check of the multi-step paths on a small declared set: easy, medium, complex and two odd stress questions, plus four refusals and one other path. The check shows steps taken, declared tools used, branch recovery and refusals together, so a future round can see whether those paths still hold after a change.

**Why the next task is next.** The health check found no failed declared question: the Stepwise Planner answers the easy, medium and complex multi-step questions as declared, uses its declared tools, recovers the deferred step and the skipped branch, and refuses by name. With no gap found in the declared set, the next task is the scale and calibration pre-registration. Parked owner items stay parked, and the holds stay.

Next upcoming development tasks (held document and figures checks are not on this list):

1. **Scale and calibration pre-registration**: list candidate real measurements and what each would test, starting from the tick-budget question (`27` or `24 + 8Q`), what κ names and a falsifiable calibration test; only claims that can fail are admitted.
2. **Extend the health check** only if a later change touches a multi-step path, or if the owner names a multi-step case the declared set does not cover.
3. **Parked owner items** — `formula_wheel` Priority 2 VNA wiring, `rgb_study` audio/puzzle wiring, `HISTORY_RECORDED_NOW_V4_STUDY` wording layer, `cent_compiler_v12/tests`, the owner-side Lean build (Q-003) and standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
