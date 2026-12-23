# Asking for the separating example on colour-induction tasks

## Tier 0 — the coarse read

**Question.** When the colour-induction solver refuses an ambiguous or unread task, can `tool induce` name one further grid that would settle it — counting no output as a reply of its own — and does asking with the true rule replying turn those refusals into right answers with no wrong answer, while the Phase 481 solver figures, the stored reports, the iron catch test and the holds stay unchanged?

**Verdict.** The result is 7 of 8 marks met; Q5 is missed. On the 1,080 in-vocabulary queries of the stored colour-induction generator, the shipped solver answers 938 right, 0 wrong and refuses 142; 98 of the refusals are ambiguous and 24 are unread. The round adds a declared candidate pool, a choice of one separating or reading input, an ask loop that records the oracle's reply (a grid or no output), and a sentence and figure in the refusal of `tool induce` that names the input. With the task's true rule as oracle, asking answers **109 of the 122** ambiguous or unread refusals right within three asks, **0 wrong**, 13 still refused, in 130 asks; all 109 right answers took one ask, and the pool holds an input at the first ask for 118 of 122. Marks Q1–Q4 and Q6–Q8 are met and **Q5 is missed** (7 of 8): 6 separating asks on `colour_map` read unread parameters instead of removing a survivor, and all 19 reading asks on `colour_map` and `recolour_by_size` left the unread parameter unresolved. The new report `_derived/colour_ask_report.json` is stored on 23 December 2026 and the Phase 481 report is retaken and fresh with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks). No held-out claim is made; the 50 stored ARC tasks stay seen.

**Deciding figure.** 109 of 122 ambiguous or unread in-vocabulary refusals answered right after asking, 0 wrong, 13 still refused, 130 asks (all 109 in one ask; pool held an input for 118 of 122); Q1–Q4 and Q6–Q8 met, Q5 missed (7 of 8 marks); Phase 481 report fresh with 938 right, 0 wrong and 142 refused of 1,080.

**Recomputed by.** `glm_universal.evaluation.colour_ask.colour_ask_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 23 December 2026 (Phase 485: COLOUR_CONVERSATION_STUDY.md holds the ask open in the conversation and reads a grid reply back as a demonstration -- 122 of 122 refusals right with 0 wrong in 123 replies, 8 of 8 marks; this report stays as the Phase 482 record).*

*Last altered 23 December 2026 (Phase 484: COLOUR_ASK_POOL_STUDY.md answers the last two residual refusals with a two-probe fallback pool -- all 122 ambiguous or unread in-vocabulary refusals right, 0 wrong, 0 still refused, 123 asks, 8 of 8 marks; this report stays as the Phase 482 record).*

*Last altered 23 December 2026 (Phase 483: COLOUR_ASK_READ_STUDY.md fixes the Q5 finding -- the corrected reading choice triggers the missing parameter and counts a separating ask as good when it shrinks or reads; 120 of 122 refusals right, 0 wrong, all 24 baseline unread queries right, 8 of 8 marks; this report stays as the Phase 482 record).*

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
| **Q1** | soundness after asking | over the 1,080 in-vocabulary queries, the ask loop gives 0 wrong answers (an answer graded right against the task's stored output or not answered) | met (0 wrong; 938 answered right before plus 109 recovered right, 13 refused of 1,080) |
| **Q2** | recovery of refusals | at least 80% of the ambiguous or unread in-vocabulary refusals (122 baseline) are answered right within three asks | met (109 of 122 = 89.34%, 13 still refused: 2 ambiguous, 11 unread) |
| **Q3** | one ask suffices | at least 80% of the right answers after asking needed exactly one ask | met (109 of 109 right answers took one ask) |
| **Q4** | the pool holds an input | for at least 90% of the ambiguous or unread refusals the declared pool holds a separating or reading input at the first ask | met (118 of 122 = 96.72%; 4 had no input at the first ask) |
| **Q5** | the reply shrinks or reads | every separating ask (the survivors split there) removes at least one survivor, 0 exceptions; every reading ask (no split, an unread survivor gives an output there) resolves the unread parameter on the query, 0 exceptions | missed (6 of 111 separating asks kept the survivor count, all `colour_map` unread tasks where the reply read the unread parameters of the other three fitted families and the answer was right; 19 of 19 reading asks left the query unread: 16 `recolour_by_size`, 3 `colour_map`) |
| **Q6** | the tool names the input | `tool induce` on a fixed ambiguous colour task and on a fixed unread colour task refuses as before and adds a sentence naming the input, with the input in figures as `ask`; the fixed tasks are the first ambiguous query of `mirror_h` at two demonstrations (seeds `1000*2 + q`, `q = 0..29`) and the first unread query of `recolour_by_size` at two demonstrations | met (ambiguous `mirror_h` seed 2001, query `005/071`, ask `100/000`; unread `recolour_by_size` seed 2000, query `000000/090000/900000/900099/999099/000000`, ask `000000/000000/900000/900099/999099/000000`; both refused as before, words kept, input named) |
| **Q7** | no output is a reply of its own | a declared unit control where the oracle answers no output to the chosen input finds the reply recorded as no output, removes every survivor that gives an output there, and makes no wrong answer | met (first reply no output on `100/000`; 6 of 6 survivors gave an output there and all 6 were removed; final status `unsolved`, refused, no wrong) |
| **Q8** | stored reports | the new report `_derived/colour_ask_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_ask --store`) with day 2026-12-23 and its figures match this study; the Phase 481 report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`), fresh, with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks) | met (report stored 2026-12-23, 7 of 8 report marks; Phase 481 report retaken, fresh, figures unchanged: in 938/0/142, out 28/10/322, ARC 5 right, 9 of 12 marks with C3, C4 and L missed) |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met (0 float sites and 0 certain float divisions in `colour_induction.py`, `colour_induction_study.py` and `evaluation/colour_ask.py`; `source_material/` unchanged; no label, calibration gate or iron catch test changed; no held check run; no Lean claim) |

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

**7 of 8 marks met; Q5 missed.** The stored report
`_derived/colour_ask_report.json` (taken 23 December 2026) reads:

| measure | baseline | after asking |
|---|---|---|
| in-vocabulary queries | 1,080 | 1,080 |
| answered right | 938 | 1,047 (938 + 109 recovered) |
| wrong | 0 | 0 |
| refused | 142 | 13 |
| ambiguous or unread refusals asked about | 122 (98 ambiguous, 24 unread) | 13 still refused (2 ambiguous, 11 unread) |
| asks | 0 | 130 |
| right answers after one ask | — | 109 of 109 |
| first ask with no input in the pool | — | 4 of 122 |
| separating asks / shrink exceptions | — | 111 / 6 |
| reading asks / unresolved | — | 19 / 19 |
| no-output replies | — | 0 |

By family, the refusals answered right of the refusals asked about: `scale2`
17/17, `tile2x2` 20/20, `crop` 11/11, `complete_h` 8/8, `gravity_down` 7/7,
`flip_v_then_scale2` 5/5, `mirror_h` 26/27, `colour_map` 7/8,
`recolour_by_size` 8/18, `half_logic` 0/1; `flip_h` and `enclosed_fill` had
no ambiguous or unread refusal.

**Q5 is missed, recorded not amended.** Its two conditions fail for reasons
that are findings about the candidate choice:

* **Separating asks that read instead of removing (6 exceptions, all
  `colour_map` unread tasks).** On those tasks the survivors were `colour_map`
  (giving a grid) and the three object-recolour families (giving no output on
  the asked grid because their object key was unread there, which is also a
  reply). The oracle's grid reply read the unread object keys of the three
  families, so all four survivors still fit, the survivor count stayed at 4,
  and the query was answered right. The reply did useful work — it read
  parameters — but it did not remove a survivor.
* **Reading asks that leave the query unread (19 of 19: 16
  `recolour_by_size`, 3 `colour_map`).** The declared reading rule — no split
  and an unread survivor gives an output there — picks a grid on which the
  survivor can already produce an output, not a grid that triggers the
  parameter the *query* needs. For `recolour_by_size` it asks about an object
  of a size already read (often a one-cell object), and the query's unseen
  object size stays unread. The fix is to pick a grid where the unread
  survivor's missing parameter is the same label as the query's, and is named
  as the next step below.

**The fixed tool tasks (Q6).** `tool induce` on the first ambiguous query of
`mirror_h` at two demonstrations (seed 2001, query `005/071`) refuses as
`ambiguous`, keeps *another demonstration would decide*, adds *to settle it,
give the output for 100/000 ...*, and puts `100/000` in figures as `ask`
with `ask_separates` true. On the first unread query of `recolour_by_size` at
two demonstrations (seed 2000, query
`000000/090000/900000/900099/999099/000000`) it refuses as `unread`, keeps
`unread_fitted_refuses` and *a demonstration showing it would decide*, adds
the separating sentence for
`000000/000000/900000/900099/999099/000000`, and puts it in figures as `ask`.
An answered colour task (`tool induce` on the Phase 481 recolour task) is
unchanged: `430/050`, no `ask` figure.

**The no-output control (Q7).** On the fixed ambiguous task with an oracle
that answers no output to the first chosen input `100/000`, the first ask
records the reply as no output, all 6 survivors gave an output there and all
6 are removed, the final status is `unsolved` (refused by name), and no wrong
answer is made.

**The stored reports (Q8).** `_derived/colour_ask_report.json` is written by
`python3 -m glm_universal.evaluation.colour_ask --store` on 23 December 2026
with the figures above (7 of 8 report marks, Q5 the miss). The Phase 481
report `reasoning/_data/colour_induction_study.json` is retaken by its own
writer after the code change and is fresh: in vocabulary 938 right, 0 wrong,
142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; ARC 5 of
50 right (`1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`), 0 wrong,
45 refused; 9 of 12 marks with C3, C4 and L missed; `tool induce` gives
`430/050`; binary tasks 200 of 200 through the router and 200 through the
tool. Its figures are unchanged from Phase 481.

**Focused checks.** `test_colour_ask.py` passes 10 tests; with
`test_colour_induction.py` (13) and `test_arc_agi.py` (6) 29 tests pass.
The changed modules have 0 float sites and 0 certain float divisions.

## 5. Controls and refusals

* **Soundness control (Q1).** Over the 1,080 in-vocabulary queries the ask
  loop gives 0 wrong answers: the gate soundness of
  `GLM.ColourInduction.gate_sound` is kept because every added demonstration is
  the true rule's own output and a no-output reply removes every hypothesis
  that gives an output there.
* **No-output is a reply of its own (Q7).** The control above removes the 6
  survivors that gave an output on `100/000` when the true rule gave none,
  and ends refused, not wrong.
* **Governed refusals stay refused.** The 15 `untested` and 5 `unsolved`
  in-vocabulary refusals of the baseline are not asked about and keep their
  status; the 13 still refused after asking stay refused (2 ambiguous, 11
  unread).
* **The old answers do not move.** The Phase 481 answered colour task and
  the binary tasks through the router and `tool induce` are unchanged (200 of
  200 each); the ARC tally is unchanged at 5 right, 0 wrong, 45 refused.
* **Scope and holds.** No held-out claim is made. `source_material/` bytes
  are unchanged; no label, stored ARC task, calibration gate G1–G3 or iron
  catch test (`55.84` against `55.845`, D-021) is edited; no held check runs;
  no Lean verification is claimed.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM:** when `tool induce` refuses a colour task
because the fitting hypotheses disagree or a parameter is unread, it now
names one further grid that would settle or read it, counting no output as a
reply. Asking with the true rule answering turns 109 of 122 refusals into
right answers, 0 wrong, all in one ask, so the whole in-vocabulary set rises
from 938 to 1,047 right of 1,080.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and this study):**
(1) fix the reading criterion named by the Q5 miss — choose a grid that
    triggers the same unread parameter the query needs, so a reading ask
    resolves it (16 `recolour_by_size` and 3 `colour_map` cases), and test a
    separating ask by whether the reply removed a survivor **or** read an
    unread parameter — **done in Phase 483**
    ([`COLOUR_ASK_READ_STUDY.md`](COLOUR_ASK_READ_STUDY.md)): 120 of 122
    refusals right, 0 wrong, 2 still refused, all 24 baseline unread queries
    right, 0 exceptions, 8 of 8 marks; the last two residual refusals are
    answered in Phase 484 ([`COLOUR_ASK_POOL_STUDY.md`](COLOUR_ASK_POOL_STUDY.md)):
    all 122 refusals right, 0 wrong, 0 still refused, 123 asks, 8 of 8 marks;
(2) hold the ask open in the conversation and read the reply back as a
    demonstration (Phase 173's stacked dialogue can carry it) — **done in
    Phase 485** ([`COLOUR_CONVERSATION_STUDY.md`](COLOUR_CONVERSATION_STUDY.md)):
    all 122 refusals right with 0 wrong in 123 replies, 8 of 8 marks;
(3) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are
    seen), the span-rule family set and chains of three or more steps under a
    declared cost bound per step;
(4) parked owner items — calibration gates G1–G3 await owner sign-off in
    `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the
    standing-check release (Q-002); holds stay on `ubp_system_kb`,
    `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
