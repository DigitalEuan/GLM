# When the pool has no usable input: a two-probe fallback ask on colour induction

## Tier 0 — the coarse read

**Question.** When the declared colour-induction ask pool holds no usable input, does a two-grid fallback built from the query's own colours answer the two residual ambiguous refusals right within three asks, with no wrong answer and no change to any query the declared pool already answers, and do the stored reports and the holds stay unchanged?

**Verdict.** The answer should be yes. Phase 483 stored `_derived/colour_ask_read_report.json` at 120 right, 0 wrong and 2 still refused of the 122 ambiguous or unread in-vocabulary refusals, both residual refusals ambiguous: `mirror_h` seed 2024 is still ambiguous after one separating ask and then has no usable input, and `recolour_by_size` seed 2023 has no usable input at the first ask. The round keeps the Phase 482 and 483 declared pool and choice unchanged and adds a fallback of at most two grids, tried only when `ask_choice` finds no usable input in that pool: a two-cell bar of the first non-background colour of the query, and a two-cell pair of two distinct colours. A new report `_derived/colour_ask_pool_report.json` of 23 December 2026 is expected to read all 122 refusals answered right with 0 wrong, 0 still refused, 121 right in one ask and one right in two asks, and the Phase 483 fixed tasks, no-output control and reports unchanged. No held-out claim is made; the 50 stored ARC tasks stay seen.

**Deciding figure.** planned: the fallback ask round on the 1,080 in-vocabulary queries read against the 122 ambiguous or unread refusals of the Phase 483 baseline, with marks S1–S8 and E1.

**Recomputed by.** `glm_universal.evaluation.colour_ask_pool.colour_ask_pool_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 23 December 2026 by the development round of Phase 484 (directives D7 and D13): the pool's limit on the two residual ambiguous colour refusals is pre-registered here before any code edit and before the measurement of record.*
*Last altered 23 December 2026 (Phase 484 pre-registration).*

## 0. What this document is

`COLOUR_ASK_READ_STUDY.md` (Phase 483) took the corrected reading ask on the stored colour-induction generator and recorded **8 of 8 marks met**: 120 right, 0 wrong, 2 still refused, 121 asks, all 24 baseline unread queries right, 109 separating asks and 24 reading asks with 0 exceptions. The two residual refusals are named in §6 of that study and are the subject of `COLOUR_INDUCTION_STUDY.md` §9's next task:

* **`mirror_h` seed 2024** (query `q=24`, 2 demonstrations). The query is the blank 2×3 grid `000/000`; the truth is the blank 2×6 grid `000000/000000`. Seven survivors fit the two demonstrations: `mirror_h`, `gravity_right then mirror_h`, `scale_by_distinct then mirror_h`, `mirror_h then flip_h`, `mirror_h then scale_by_distinct`, `mirror_h then complete_h` and `mirror_4 then half_top`. Two of them (`scale_by_distinct then mirror_h` and `mirror_h then scale_by_distinct`) give **no output** on the blank query, because `scale_by_distinct` needs at least one distinct non-background colour; the other five give the blank 2×6 answer. The first ask is the declared pool's `100/000`, which removes only `gravity_right then mirror_h` (7 survivors to 6). On every remaining grid of the declared pool the six survivors give the **same** reply, because the pool only marks cells with one colour, so `scale_by_distinct` scales by 1 and acts as the identity. A grid with **two distinct colours** separates the two compositions from the four mirrors, since `scale_by_distinct` then scales by 2.
* **`recolour_by_size` seed 2023** (query `q=23`, 2 demonstrations). The query has four objects of sizes 4, 1, 4 and 4, all one colour 9. Two survivors fit: `recolour_by_size`, with the fitted table `(9, '1') -> 1`, `(9, '2-3') -> 7`, `(9, '4-7') -> 2`, and `recolour_by_rank`, with `(9, 0) -> 2`, `(9, 1) -> 7`, `(9, 2) -> 1` (rank by descending distinct size, 0-based). They disagree on the query's 1-cell object (`recolour_by_size` gives 1, `recolour_by_rank` gives 7). The declared pool holds no usable input: a single mark introduces the new colour 1, so both families give no output (an unread key `(1, '1')` or `(1, 0)`, the same reply `None`); removing a cell from a 4-cell object puts that object in size bucket `2-3` (→ 7) and shifts the 1-cell object to rank 2 (→ 1), so both agree; removing the 1-cell object removes the disagreement. A lone **two-cell object of the query's own colour 9** separates them: `recolour_by_size` gives 7 (bucket `2-3`), `recolour_by_rank` gives 2 (rank 0).

The round keeps the declared pool, the choice rule, the ask loop and the tool text of Phase 482 and 483, and adds a declared **fallback of at most two grids**, examined **only when the declared pool holds no usable input**. The fallback uses the query's own colours so that a fitted family whose table is keyed by the query colour is exercised, and it can give the scale-by-colour-count family a grid with at least one distinct non-background colour.

A probe ran before this declaration on the declared fallback, over the 122 ambiguous or unread in-vocabulary refusals with the task's own true rule as oracle: 122 were answered right, 0 wrong, 0 still refused, in 123 asks (121 right in one ask, 1 right in two asks); the largest pool including the fallback was 23 grids; 111 separating asks and 24 reading asks with 0 exceptions. The probe is disclosed because it fixed the marks below; the measurement of record re-runs the declared measurement after the code edit.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The 50 stored ARC tasks are seen tasks; this round makes no held-out claim.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **S1** | soundness after asking | over the 1,080 in-vocabulary queries, the ask loop gives 0 wrong answers (an answer graded right against the task's stored output or not answered) | not yet measured |
| **S2** | recovery of all refusals | all 122 ambiguous or unread in-vocabulary refusals of the Phase 483 baseline are answered right within three asks, 0 wrong, 0 still refused | not yet measured |
| **S3** | the two residual tasks resolve | `mirror_h` seed 2024 is answered right in two asks (the first ask `100/000` and the second a fallback grid with two distinct colours that decides the query), and `recolour_by_size` seed 2023 is answered right in one ask with the fallback two-cell bar of colour 9 as its input | not yet measured |
| **S4** | no regression where the pool already answers | for every one of the 120 baseline refusals that the declared pool answers right, the ask loop with the fallback records exactly the same ask trace (input, reply, separates, before and after counts, status) as the same loop with the fallback disabled; the baseline statuses stay 938 answered, 98 ambiguous, 24 unread, 15 untested and 5 unsolved | not yet measured |
| **S5** | every ask shrinks or reads | every separating ask either removes at least one survivor or resolves an unread parameter of the query (0 exceptions), and every reading ask reads the labels it triggered and leaves the query not unread (0 unresolved) | not yet measured |
| **S6** | the tool names the input and the mode | `tool induce` keeps the Phase 483 fixed tool tasks unchanged (`mirror_h` seed 2001 names `100/000` with `ask_separates` true and *to settle it*; `recolour_by_size` seed 2000 names its reading input with `ask_separates` false and *to read it*); on `recolour_by_size` seed 2023 it now names the fallback two-cell bar of colour 9 with `ask_separates` true and *to settle it*; on `mirror_h` seed 2024 it keeps `100/000` with `ask_separates` true; an answered colour task stays `430/050` with no `ask` figure | not yet measured |
| **S7** | no output is a reply of its own | the Phase 483 no-output control: on the fixed ambiguous `mirror_h` task (seed 2001) the oracle answers no output to the chosen input `100/000`, the reply is recorded as no output, all 6 output survivors are removed, the final status is `unsolved`, refused, with no wrong answer | not yet measured |
| **S8** | stored reports | the new report `_derived/colour_ask_pool_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_ask_pool --store`) with day 2026-12-23 and its figures match this study; the Phase 481 report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`), fresh, with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks with C3, C4 and L missed); the Phase 483 report `_derived/colour_ask_read_report.json` stays unchanged as that round's record (120 right, 0 wrong, 2 still refused, 121 asks, 8 of 8 marks); the Phase 482 report `_derived/colour_ask_report.json` stays unchanged (109 right, 0 wrong, 13 still refused, 130 asks, Q5 missed, 7 of 8 marks) | not yet measured |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | not yet measured |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The fallback pool and its cost bound

The declared pool of Phase 482 and 483 (`candidate_pool`) and the choice of Phase 483 are kept unchanged. The fallback is examined **only when no grid of the declared pool is usable** (the Phase 483 choice returns `None`). Let `bg` be the reading's background, `h, w` the query's shape, `c1` the **first non-background colour of the query in reading order**, or the Phase 482 mark (`1`, or `2` when the background is `1`) when the query has no non-background cell, and `c2` the **first colour in `1..9` that is neither the background nor `c1`**. The fallback holds at most two grids of the query's shape, in this order, skipping any grid equal to the query or a demonstration input and any repeat:

1. **F1 — a two-cell bar of `c1`**: the background grid with cells `(0, 0)` and `(0, 1)` set to `c1` when `w ≥ 2`, or cells `(0, 0)` and `(1, 0)` set to `c1` when `w = 1` and `h ≥ 2`; skipped when the grid has fewer than two cells.
2. **F2 — a two-cell pair of two distinct colours**: the background grid with the same two cells set to `c1` first and `c2` second; skipped when the grid has fewer than two cells.

**Cost bound.** The declared pool holds at most 21 grids (5 single-cell marks, at most 8 removals, at most 8 toggles). The fallback adds at most 2 grids and is examined only when the declared pool holds no usable input, so no ask examines more than **23 candidate grids**; with at most 3 asks per query, no query examines more than **69 candidate grids**. Each candidate is evaluated once per surviving hypothesis on that ask; the pool is deterministic, with no random search and no timing claim.

### 2.2 The choice, ask loop and tool text

A fallback grid is **usable** by the Phase 483 rule: the survivors split on it (at least two distinct replies, no output counted as a reply) or it triggers at least one unread label the query needs. Among usable fallback grids the choice is the Phase 483 smallest key: the most fully read survivors, then the most labels hit, then a splitting grid whose every reply block decides the query, then the fewest worst query answers and smallest worst block and most distinct replies, then the fallback order (F1 before F2). The returned choice has the same fields (`separates`, `splits`, `worst_answers`, `worst_survivors`, `reads`, `hits`, `decides`, `input`, `survivors`).

`ask_loop` and `ask_text` are unchanged in shape: a fallback separating grid gets *to settle it, give the output for X ...* (or *whatever its reply, the query is then decided* when the every-block answer count is 1), a fallback reading grid gets *to read it, give the output for X ...*; each ask record keeps `reads`, `hits`, `triggered`, `resolved`, `before`, `after` and `status` as in Phase 483. `ask_choice` and `ask_loop` gain an internal option to disable the fallback for the S4 control; its default is on. The figures of `tool induce` are unchanged (`ask`, `ask_separates`); no other sentence changes.

### 2.3 The measurement

The set is the stored colour-induction generator: the 12 in-vocabulary families, 30 queries each, at 2, 3 and 4 demonstrations (1,080 queries, seeds `q + 1000*d`). Every query is solved with the shipped solver; every `ambiguous` or `unread` status goes to `ask_loop` with the task's own true rule as oracle, at most three asks. Grading compares an answered grid with the task's stored truth output.

The new module `glm_universal.evaluation.colour_ask_pool` declares the set, the pass conditions S1–S8, the tallies, the two residual tasks, the fixed tool tasks, the no-output control and the render, and stores the report at `_derived/colour_ask_pool_report.json` with day 2026-12-23 (`python3 -m glm_universal.evaluation.colour_ask_pool --store`). The S4 control runs the same measurement loop with the fallback disabled and compares the ask traces refusal by refusal. The stored Phase 481 report is retaken by its own writer after the code edit because `reasoning/colour_induction.py` is in its source digest. The stored Phase 482 and Phase 483 reports are left as written.

### 2.4 What this does not do

It makes no held-out claim; it does not widen the vocabulary; it does not change the declared Phase 482 and 483 pool, the reading criterion or the tool sentence shape; it does not take the fresh held-out ARC set, the span-rule family set or three-step chains of §9; it does not hold the ask open in the conversation; it does not edit the Phase 482 or Phase 483 reports or the stored ARC tasks; it does not change `source_material/`.

## 3. Files

* `studies/COLOUR_ASK_POOL_STUDY.md` — this study; `studies/COLOUR_ASK_POOL_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/colour_induction.py` — the declared fallback grid builder and its use in `ask_choice` when the declared pool has no usable grid.
* `src/glm_universal/evaluation/colour_ask_pool.py` — the declared measurement, marks S1–S8, report and command line.
* `src/glm_universal/_derived/colour_ask_pool_report.json` — the stored report.
* `src/glm_universal/reasoning/_data/colour_induction_study.json` — the Phase 481 report retaken with the new source digest.
* `src/glm_universal/tests/test_colour_ask_pool.py` — focused tests for the fallback pool, the two residual tasks, the unchanged choices, the control and the stored report.

## 4. The result

Not measured yet.

## 5. Controls and refusals

Not measured yet.

## 6. The next upcoming development tasks, and the benefit note

Not recorded yet.
