# Asking for the separating example on colour-induction tasks

## Tier 0 — the coarse read

**Question.** When the colour-induction solver refuses an ambiguous or unread task, can `tool induce` name one further grid that would settle it — counting no output as a reply of its own — and does asking with the true rule replying turn those refusals into right answers with no wrong answer, while the Phase 481 solver figures, the stored reports, the iron catch test and the holds stay unchanged?

**Verdict.** The answer should be yes. On the 1,080 in-vocabulary queries of the stored colour-induction generator, the shipped solver answers 938 right, 0 wrong and refuses 142; 98 of the refusals are ambiguous and 24 are unread. The round adds a declared candidate pool, a choice of one separating or reading input, an ask loop that filters the hypotheses by the oracle's reply (a grid or no output), and a sentence and figure in `tool induce`'s refusal that names the input. The stored report of 23 December 2026 is expected to read most of those refusals answered right after asking, 0 wrong, with every separating ask removing at least one survivor, and the Phase 481 report is retaken and fresh with its figures unchanged. No held-out claim is made; the 50 stored ARC tasks stay seen.

**Deciding figure.** planned: the ask round on the in-vocabulary refusals read against the Phase 481 baseline of 938 right, 0 wrong and 142 refused of 1,080, with the separate ask marks Q1–Q8 and E1.

**Recomputed by.** `glm_universal.evaluation.colour_ask.colour_ask_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 23 December 2026 by the development round of Phase 482 (directives D7 and D13; owner direction D-021, D-022 and D-024): the separating-example ask on colour induction is pre-registered here before any code edit and before any wider solver run.*

## 0. What this document is

`COLOUR_INDUCTION_STUDY.md` §9 asks for *asking for the separating example on colour tasks* and for *counting no output as a reply of its own*. Phase 176 built the same ask for the pipeline kit's binary tasks (`PIPELINE_ASK_STUDY.md`, `reasoning/pipeline_ask.py`): when the solver refused as ambiguous, `tool induce` named one further input that separated the fitting hypotheses. That ask does not cover the colour solver of Phase 178: its pool is the binary grid's cell flips and random grids of the query's weight, its survivors are the kit's hypothesis class, and it skips any candidate on which a hypothesis gives no output.

The colour solver (`reasoning/colour_induction.py`) has parameter-free operators, two-step compositions and fitted families behind the agreement gate. On the stored synthetic generator (`reasoning/colour_induction_study.py`, the Phase 481 take of 23 December 2026):

| measure | baseline |
|---|---|
| in-vocabulary queries (12 families, 30 queries each, at 2, 3 and 4 demonstrations) | 1,080 |
| shipped solver answered right / wrong / refused | 938 / 0 / 142 |
| shipped statuses over those 1,080 queries | answered 938, ambiguous 98, unread 24, untested 15, unsolved 5 |
| ambiguous or unread refusals | 122 |
| stored Phase 481 report marks | 9 of 12 (C3, C4, L missed) |
| `tool induce` on an ambiguous or unread colour task | refuses and says *another demonstration would decide* or *a demonstration showing it would decide*; names no input |

A first probe ran before this declaration, on a prototype with the declared pool of §2.1, over the 122 ambiguous or unread in-vocabulary refusals with the task's true rule as oracle: 109 were answered right, 0 wrong, 13 still refused, in 127 asks; all 109 right answers took one ask; the pool held no usable input for 8 of the 122 refusals; no true-rule reply was no output. The probe is disclosed because it fixed the marks below; the measurement of record re-runs the declared measurement after the code edit.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The 50 stored ARC tasks are seen tasks; this round makes no held-out claim.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **Q1** | soundness after asking | over the 1,080 in-vocabulary queries, the ask loop gives 0 wrong answers (an answer graded right against the task's stored output or not answered) | not yet measured |
| **Q2** | recovery of refusals | at least 80% of the ambiguous or unread in-vocabulary refusals (122 baseline) are answered right within three asks | not yet measured |
| **Q3** | one ask suffices | at least 80% of the right answers after asking needed exactly one ask | not yet measured |
| **Q4** | the pool holds an input | for at least 90% of the ambiguous or unread refusals the declared pool holds a separating or reading input at the first ask | not yet measured |
| **Q5** | the reply shrinks or reads | every separating ask (the survivors split there) removes at least one survivor, 0 exceptions; every reading ask (no split, an unread survivor gives an output there) resolves the unread parameter on the query, 0 exceptions | not yet measured |
| **Q6** | the tool names the input | `tool induce` on a fixed ambiguous colour task and on a fixed unread colour task refuses as before and adds a sentence naming the input, with the input in figures as `ask`; the fixed tasks are the first ambiguous query of `mirror_h` at two demonstrations (seeds `1000*2 + q`, `q = 0..29`) and the first unread query of `recolour_by_size` at two demonstrations | not yet measured |
| **Q7** | no output is a reply of its own | a declared unit control where the oracle answers no output to the chosen input finds the reply recorded as no output, removes every survivor that gives an output there, and makes no wrong answer | not yet measured |
| **Q8** | stored reports | the new report `_derived/colour_ask_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_ask --store`) with day 2026-12-23 and its figures match this study; the Phase 481 report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`), fresh, with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks) | not yet measured |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | not yet measured |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The candidate pool and the choice

The pool is declared, deterministic and exact in the shape of `pipeline_ask.candidate_pool` but for colour grids, never containing the query or a demonstration input:

* the blank grid of the query's shape in the background colour;
* one cell set to the first non-background colour (`1`, or `2` when the background is `1`) at the top-left, top-right, bottom-left, bottom-right and centre cell;
* the query with one non-background cell set to the background (the first eight non-background cells in reading order);
* the query with one cell toggled between the background and the first non-background colour (the first eight cells in reading order).

A survivor's reply on a candidate is its exact output grid, or **no output** (`None`, including an unread fitted parameter). A candidate is usable when either the survivors split on it (at least two distinct replies, no output counted as a reply) or no split occurs and at least one unread survivor gives an output there (a **reading** input). Among usable candidates the choice is: a splitting candidate first, then the lowest worst number of distinct query replies left in one reply block, then the smallest worst block, then the most distinct replies, then pool order; a reading-only candidate is ordered by the most unread survivors it reads, then pool order.

### 2.2 The ask loop and the tool text

`ask_loop(pairs, query, oracle, max_asks=3)` reads the task and, while the verdict is `ambiguous` or `unread` and fewer than three asks are made:

1. choose the input of §2.1; when the pool has none, stop and record no input;
2. ask the oracle for the input's reply; the oracle is the task's true rule in the measurement;
3. when the reply is a grid, add `(input, reply)` as a new demonstration and read the task afresh; when the reply is no output, keep only the survivors that also give no output there and re-apply the gate;
4. record for each ask the input, the reply (a grid or no output), whether it separated or read, the survivor count before and after, and the status after.

`tool induce` on a colour task adds one sentence and the `ask` figure to an ambiguous or unread refusal when the pool has a choice: for a separating input `to settle it, give the output for X -- the fitting hypotheses split n ways there (no output counts as a reply of its own), and ...`; for a reading input `to read it, give the output for X -- a fitted hypothesis that fits every demonstration gives an output there and can read the parameter the query needs`. An answered or already refused-for-another-reason task keeps its wording; the solver figures of Phase 481 are unchanged.

### 2.3 The measurement

The set is the stored colour-induction generator: the 12 in-vocabulary families, 30 queries each, at 2, 3 and 4 demonstrations (1,080 queries), the same seeds as `colour_induction_study.task` (`seed = q + 1000*d`). Every query is solved with the shipped solver; every `ambiguous` or `unread` status goes to `ask_loop` with the task's own true rule as oracle, at most three asks. Grading compares an answered grid with the task's stored truth output.

The new module `glm_universal/evaluation/colour_ask.py` declares the set, the pass mark, the tally and the render, and stores the report at `_derived/colour_ask_report.json` with day 2026-12-23 (`python3 -m glm_universal.evaluation.colour_ask --store`). The fixed tool tasks of Q6 and the unit control of Q7 are declared in the same module. The stored colour-induction report is retaken by its own writer after the code edit because `reasoning/colour_induction.py` is in its source digest.

### 2.4 What this does not do

It makes no held-out claim; it does not widen the vocabulary beyond Phase 481; it does not take the fresh held-out ARC set, the span-rule family set or three-step chains of §9; it does not hold the ask open in the conversation; it does not change `source_material/` or the stored ARC tasks.

## 3. Files

* `studies/COLOUR_ASK_STUDY.md` — this study; `studies/COLOUR_ASK_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/colour_induction.py` — the candidate pool, the separating or reading choice, the ask loop and the tool sentence.
* `src/glm_universal/reasoning/colour_induction_study.py` — a helper that returns a task's true rule with its demonstrations.
* `src/glm_universal/evaluation/colour_ask.py` — the declared measurement, marks, report and command line.
* `src/glm_universal/evaluation/_derived/colour_ask_report.json` — the stored report (under `src/glm_universal/_derived/`).
* `src/glm_universal/reasoning/_data/colour_induction_study.json` — the Phase 481 report retaken with the new source digest.
* `src/glm_universal/tests/test_colour_ask.py` — focused tests for the ask, the two tool tasks, the no-output control and the stored report.

## 4. The result

Not measured yet.

## 5. Controls and refusals

Not measured yet.

## 6. The next upcoming development tasks, and the benefit note

Not recorded yet.
