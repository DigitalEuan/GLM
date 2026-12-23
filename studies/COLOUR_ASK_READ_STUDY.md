# Reading the parameter the query needs: a corrected reading ask on colour induction

## Tier 0 — the coarse read

**Question.** When the Phase 482 ask loop's reading choice is corrected to ask for a grid that triggers the same unread parameter the query needs, does asking answer more ambiguous or unread colour-induction refusals right with no wrong answer, does every ask either remove a survivor or resolve the query's unread parameter, and do the Phase 482 figures and the holds stay unchanged?

**Verdict.** The result is 8 of 8 marks met. Phase 482 stored `_derived/colour_ask_report.json` at 109 right, 0 wrong, 13 still refused of 122 refusals, with Q5 missed because the reading rule asked for a grid on which an unread survivor already gives an output instead of a grid that triggers the missing parameter, and because a separating ask that read the unread parameter without shrinking the survivor count was counted as an exception. The round changes only the ask choice: a candidate triggers an unread parameter when a fitted family is missing one of the labels the query needs; candidates are ranked by fully read survivors, then labels hit, then when the survivors split, then the declared order. The ask loop records what it read and resolved, the tool sentence for a reading ask names the missing parameter, and the new report `_derived/colour_ask_read_report.json` of 23 December 2026 reads **120 right, 0 wrong, 2 still refused, 121 asks**, all 120 right answers in one ask, all **24 of 24** baseline unread queries right, 109 separating asks and 24 reading asks with **0 exceptions**, and the two fixed tool tasks and no-output control as declared. The Phase 481 report is retaken and fresh with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 482 report is unchanged. No held-out claim is made; the 50 stored ARC tasks stay seen.

**Deciding figure.** 120 of 122 ambiguous or unread in-vocabulary refusals answered right after asking, 0 wrong, 2 still refused, 121 asks (all 120 in one ask; first ask held an input for 121 of 122); 24 of 24 baseline unread queries right; 0 separating exceptions and 0 unresolved reading asks; marks R1–R8 and E1 met (8 of 8); Phase 481 report fresh with 938 right, 0 wrong and 142 refused of 1,080.

**Recomputed by.** `glm_universal.evaluation.colour_ask_read.colour_ask_read_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 23 December 2026 (Phase 485: COLOUR_CONVERSATION_STUDY.md holds the ask open in the conversation and reads a grid reply back as a demonstration -- 122 of 122 refusals right with 0 wrong in 123 replies, 8 of 8 marks; this report stays as the Phase 483 record).*

*Last altered 23 December 2026 (Phase 484: COLOUR_ASK_POOL_STUDY.md answers the last two residual refusals with a two-probe fallback pool -- 122 of 122 refusals right, 0 wrong, 123 asks, 8 of 8 marks; this report stays as the Phase 483 record).*

*Created 23 December 2026 by the development round of Phase 483 (directives D7 and D13): the corrected reading ask on colour induction is pre-registered here before any code edit and before the measurement of record.*
*Last altered 23 December 2026 (Phase 483 pre-registration).*

## 0. What this document is

`COLOUR_ASK_STUDY.md` (Phase 482) measured the separating-example ask on the stored colour-induction generator and recorded **Q5 missed**. Two findings caused the miss:

* **19 reading asks left the query unread** (16 `recolour_by_size`, 3 `colour_map`). The Phase 482 rule called a candidate a reading input when the survivors did not split and at least one unread survivor *gave an output* there. A fitted family gives an output only when every label it needs is already in its table, so that rule chose a grid inside the known parameters. The query's missing object key or colour was never triggered, and the fit read nothing new.
* **6 separating asks shrank nothing but read the query** (all `colour_map` unread tasks). On those tasks the survivors were `colour_map` and the three object-recolour families; the oracle's grid reply read the unread object keys of the three families, so all four survivors still fit and the count stayed 4, while the query was then answered right. The Phase 482 mark counted only a smaller survivor count as success.

The corrected rule keeps the declared pool, the ask loop and the tool text of Phase 482, and changes only how a reading candidate is detected and ranked. It also records on each ask what labels were triggered and which survivors resolved them, so the mark can test the two conditions the finding named.

A probe ran before this declaration on the declared correction, over the 122 ambiguous or unread in-vocabulary refusals with the task's true rule as oracle: 120 were answered right, 0 wrong, 2 still refused (both `ambiguous`); all 24 baseline unread queries were answered right; every right answer took one ask; the first ask had a usable input for 121 of 122; 0 separating exceptions and 0 unresolved reading asks. The probe is disclosed because it fixed the marks below; the measurement of record re-runs the declared measurement after the code edit.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The 50 stored ARC tasks are seen tasks; this round makes no held-out claim.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **R1** | soundness after asking | over the 1,080 in-vocabulary queries, the ask loop gives 0 wrong answers (an answer graded right against the task's stored output or not answered) | met (0 wrong; 938 right before plus 120 recovered right, 2 still refused) |
| **R2** | recovery of refusals | at least 95% of the ambiguous or unread in-vocabulary refusals (122 baseline) are answered right within three asks | met (120 of 122 = 98.36%, 2 still refused both `ambiguous`) |
| **R3** | the baseline unread queries resolve | every one of the 24 baseline unread queries is answered right within three asks, 0 still unread after asking | met (24 of 24 right, 0 wrong, 0 still unread) |
| **R4** | one ask shows the input | at least 90% of the right answers after asking needed exactly one ask, and the declared pool held a usable input at the first ask for at least 95% of the 122 refusals | met (120 of 120 right answers took one ask; first ask held an input for 121 of 122 = 99.18%) |
| **R5** | every ask shrinks or reads | every separating ask (the survivors split there) either removes at least one survivor or resolves an unread parameter on the query, 0 exceptions; every reading ask (the candidate triggers a parameter the query needs, and the reply is a grid) resolves that unread parameter on the query, 0 exceptions | met (109 separating asks, 0 exceptions; 24 reading asks, 0 unresolved) |
| **R6** | the tool names the input and the mode | `tool induce` on the fixed ambiguous `mirror_h` task (seed 2001) keeps *another demonstration would decide* and names `100/000` with `ask_separates` true; on the fixed unread `recolour_by_size` task (seed 2000) it refuses as `unread`, keeps `unread_fitted_refuses` and *a demonstration showing it would decide*, names an input, puts it in figures as `ask`, the sentence mode matches `ask_separates`, and the ask loop with the true rule answers the query right in one ask | met (ambiguous `mirror_h` seed 2001, query `005/071`, ask `100/000`, `to settle it`; unread `recolour_by_size` seed 2000, query `000000/090000/900000/900099/999099/000000`, ask `000000/090000/900000/000099/999099/000000`, `to read it`, `ask_separates` false, ask loop right in one ask) |
| **R7** | no output is a reply of its own | the declared unit control on the fixed ambiguous task where the oracle answers no output to the chosen input records the reply as no output, removes every survivor that gives an output there, and makes no wrong answer | met (first reply no output on `100/000`; 6 of 6 output survivors removed; final `unsolved`, refused, no wrong) |
| **R8** | stored reports | the new report `_derived/colour_ask_read_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_ask_read --store`) with day 2026-12-23 and its figures match this study; the Phase 481 report `reasoning/_data/colour_induction_study.json` is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`), fresh, with its figures unchanged (938 right, 0 wrong, 142 refused in vocabulary; 28 right, 10 wrong, 322 refused outside; 5 of 50 ARC tasks right; 9 of 12 marks); the Phase 482 report `_derived/colour_ask_report.json` is unchanged as the record of that round (109 right, 0 wrong, 13 still refused, 130 asks, Q5 missed, 7 of 8 marks) | met (report stored 2026-12-23, 8 of 8 report marks; Phase 481 report retaken fresh, figures unchanged; Phase 482 report unchanged) |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met (0 float sites and 0 certain float divisions in `colour_induction.py`, `colour_induction_study.py` and `evaluation/colour_ask_read.py`; `source_material/` unchanged; no label, calibration gate or iron catch test changed; no held check run; no Lean claim) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The trigger of a query's unread parameter

For a reading of the current demonstrations, each fitted survivor `s` that is unread on the query carries `s.unread`: the exact labels the query needs and the fit has not read (for `colour_map`, `colour C`; for the object families, `object key (C, k)`). For each candidate `x` in the Phase 482 pool:

1. fit `s` on the current demonstrations and apply the fit to `x`, giving the missing labels `M(x)` when the family cannot produce an output there;
2. `x` **triggers** a label `l` of `s.unread` when `l` is in `M(x)`;
3. `s` is **fully read** on `x` when `s.unread` is non-empty and every label of `s.unread` is in `M(x)`.

A survivor's reply on `x` is its exact output grid, or **no output** (`None` when the family is missing a label there or the operator is undefined). A candidate is **usable** when the survivors split (at least two distinct replies, no output counted as a reply) or at least one query unread label is hit on `x` (a **reading** candidate). Among usable candidates the choice is the smallest key:

* `-full` where `full` is the number of unread survivors fully read on `x`;
* `-hits` where `hits` is the total number of `(survivor, label)` pairs triggered on `x`;
* `0` when the candidates split and every reply block leaves one query answer (`worst_answers == 1`), else `1`;
* for a splitting candidate, the worst number of distinct query answers left in one reply block, then the worst block size, then minus the number of distinct replies; for a non-splitting candidate, `0`, `0` and `0`;
* the pool order.

When no unread survivor exists, `full = hits = 0`, and the order is the Phase 482 separating order. When a candidate triggers a parameter the query needs, a terminating reply is a grid from the true rule, and the new demonstration `(x, reply)` puts that label in the family's table; a no-output reply can never read a label and keeps only the survivors that also give no output on `x`.

### 2.2 The ask loop and the tool text

`ask_loop` is the Phase 482 loop with two additions. Each ask record keeps `input`, `reply`, `separates`, `before`, `after` and `status`, and adds `reads` (the number of fully read survivors on the input), `hits` (the number of `(survivor, label)` pairs triggered), `triggered` (a map from survivor name to the sorted labels triggered) and `resolved` (the sorted names in `triggered` that are no longer unread on the query after the reply). The loop is unchanged otherwise: stop at three asks or when the verdict is not `ambiguous` or `unread`; add a grid reply as a new demonstration and read afresh; on a no-output reply keep only the survivors that also give no output there.

`tool induce` keeps the Phase 482 sentence and figure shapes. For a candidate that does not split the survivors, the reading sentence now says the truth: `to read it, give the output for X -- a fitted hypothesis that fits every demonstration lacks a parameter there that the query needs, and the output reads it`. For a splitting candidate the sentence stays `to settle it, give the output for X -- ...`. An answered or already refused-for-another-reason task keeps its wording; the solver figures of Phase 481 are unchanged.

### 2.3 The measurement

The set is the stored colour-induction generator: the 12 in-vocabulary families, 30 queries each, at 2, 3 and 4 demonstrations (1,080 queries, seeds `q + 1000*d`). Every query is solved with the shipped solver; every `ambiguous` or `unread` status goes to `ask_loop` with the task's own true rule as oracle, at most three asks. Grading compares an answered grid with the task's stored truth output.

The new module `glm_universal.evaluation.colour_ask_read` declares the set, the pass conditions R1–R8, the tally, the fixed tasks, the no-output control and the render, and stores the report at `_derived/colour_ask_read_report.json` with day 2026-12-23 (`python3 -m glm_universal.evaluation.colour_ask_read --store`). The stored Phase 481 report is retaken by its own writer after the code edit because `reasoning/colour_induction.py` is in its source digest. The stored Phase 482 report is left as written.

### 2.4 What this does not do

It makes no held-out claim; it does not widen the vocabulary; it does not take the fresh held-out ARC set, the span-rule family set or three-step chains of §9; it does not hold the ask open in the conversation; it does not edit the Phase 482 report or the stored ARC tasks; it does not change `source_material/`.

## 3. Files

* `studies/COLOUR_ASK_READ_STUDY.md` — this study; `studies/COLOUR_ASK_READ_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/colour_induction.py` — the corrected reading choice, ask record fields and reading sentence.
* `src/glm_universal/evaluation/colour_ask_read.py` — the declared measurement, marks R1–R8, report and command line.
* `src/glm_universal/_derived/colour_ask_read_report.json` — the stored report.
* `src/glm_universal/reasoning/_data/colour_induction_study.json` — the Phase 481 report retaken with the new source digest.
* `src/glm_universal/tests/test_colour_ask_read.py` — focused tests for the trigger, the fixed tasks, the control and the stored report.

## 4. The result

**8 of 8 marks met.** The stored report `_derived/colour_ask_read_report.json` (taken 23 December 2026) reads:

| measure | baseline | after asking |
|---|---|---|
| in-vocabulary queries | 1,080 | 1,080 |
| answered right | 938 | 1,058 (938 + 120 recovered) |
| wrong | 0 | 0 |
| refused | 142 | 22 (15 `untested`, 5 `unsolved`, 2 `ambiguous`) |
| ambiguous or unread refusals asked about | 122 (98 ambiguous, 24 unread) | 2 still refused (both `ambiguous`) |
| asks | 0 | 121 |
| right answers after one ask | — | 120 of 120 |
| first ask had no input | — | 1 of 122 |
| baseline unread queries answered right | — | 24 of 24 (0 still unread) |
| separating asks / exceptions | — | 109 / 0 |
| reading asks / unresolved | — | 24 / 0 |
| no-output replies | — | 0 |

By family, the refusals answered right of the refusals asked about: `scale2`
17/17, `tile2x2` 20/20, `crop` 11/11, `complete_h` 8/8, `gravity_down` 7/7,
`flip_v_then_scale2` 5/5, `colour_map` 8/8, `recolour_by_size` 17/18,
`mirror_h` 26/27, `half_logic` 1/1; `flip_h` and `enclosed_fill` had no
ambiguous or unread refusal.

**The Q5 finding is fixed, recorded as its own round.** All 24 baseline unread
queries became right after one ask: the corrected reading choice asks for a
grid whose objects or colours trigger the exact label the query lacks, so the
true rule's reply reads that label. The 24 reading asks all resolved the
query's unread parameter (0 unresolved). Separating asks also record what
they read: the `colour_map` cases where a reply read unread object keys
without shrinking the survivor count now pass because the query's unread
parameter resolved, and the count exception list is empty. The two residual
refusals stay refused by name: `mirror_h` seed 2024 (query `q=24`, 2
demonstrations) is still ambiguous after one separating ask that removed one
of 7 survivors, and `recolour_by_size` seed 2023 (query `q=23`, 2
demonstrations) is still ambiguous with no usable input in the declared pool.

**The fixed tool tasks (R6).** `tool induce` on the fixed ambiguous `mirror_h`
task (seed 2001, query `005/071`) keeps *another demonstration would decide*,
names `100/000`, puts it in figures as `ask` with `ask_separates` true, and
uses `to settle it, give the output for 100/000 ...`. On the fixed unread
`recolour_by_size` task (seed 2000, query
`000000/090000/900000/900099/999099/000000`) it refuses as `unread`, keeps
`unread_fitted_refuses` and *a demonstration showing it would decide*, names
`000000/090000/900000/000099/999099/000000` (the reading input the corrected
rule chooses), puts it in figures as `ask` with `ask_separates` false, uses
`to read it, give the output for ... -- a fitted hypothesis that fits every
demonstration lacks a parameter there that the query needs, and the output
reads it`, and the ask loop with the true rule answers the query right in one
ask, reading the triggered labels `object key (9, '4-7')` of
`recolour_by_size` and `object key (9, 2)` of `recolour_by_rank`. An answered
colour task (`tool induce` on the Phase 481 recolour task) is unchanged:
`430/050`, no `ask` figure.

**The no-output control (R7).** On the fixed ambiguous task with an oracle
that answers no output to the first chosen input `100/000`, the first ask
records the reply as no output, all 6 survivors gave an output there and all
6 are removed, the final status is `unsolved` (refused by name), and no wrong
answer is made.

**The stored reports (R8).** `_derived/colour_ask_read_report.json` is written
by `python3 -m glm_universal.evaluation.colour_ask_read --store` on
23 December 2026 with the figures above (8 of 8 marks). The Phase 481 report
`reasoning/_data/colour_induction_study.json` is retaken by its own writer
after the code change and is fresh: in vocabulary 938 right, 0 wrong,
142 refused of 1,080; outside 28 right, 10 wrong, 322 refused of 360; ARC 5 of
50 right (`1e0a9b12`, `a85d4709`, `ae58858e`, `b91ae062`, `d631b094`), 0 wrong,
45 refused; 9 of 12 marks with C3, C4 and L missed; `tool induce` gives
`430/050`; binary tasks 200 of 200 through the router and 200 through the
tool. Its figures are unchanged. The Phase 482 report
`_derived/colour_ask_report.json` is unchanged: 109 right, 0 wrong,
13 still refused, 130 asks, Q5 missed, 7 of 8 marks.

**Focused checks.** `test_colour_ask_read.py` passes 11 tests; with
`test_colour_ask.py` (10), `test_colour_induction.py` (13) and
`test_arc_agi.py` (6) 40 tests pass. The changed modules have 0 float sites
and 0 certain float divisions.

## 5. Controls and refusals

* **Soundness control (R1).** Over the 1,080 in-vocabulary queries the ask
  loop gives 0 wrong answers: every added demonstration is the true rule's
  own output and a no-output reply removes every hypothesis that gives an
  output there.
* **All baseline unread queries resolve (R3).** All 24 unread refusals of
  the baseline are answered right after one ask, with 0 wrong and 0 still
  unread; the 98 ambiguous refusals recover 96, leaving 2 refused.
* **Governed refusals stay refused.** The 15 `untested` and 5 `unsolved`
  in-vocabulary refusals of the baseline are not asked about and keep their
  status; the 2 still refused after asking stay refused (both `ambiguous`).
* **The old answers do not move.** The Phase 481 answered colour task and
  the binary tasks through the router and `tool induce` are unchanged (200 of
  200 each); the ARC tally is unchanged at 5 right, 0 wrong, 45 refused.
* **The Phase 482 record stays.** `_derived/colour_ask_report.json` keeps its
  stored figures and its Q5 miss; the corrected rule and new report are the
  Phase 483 result beside it.
* **Scope and holds.** No held-out claim is made. `source_material/` bytes
  are unchanged; no label, stored ARC task, calibration gate G1–G3 or iron
  catch test (`55.84` against `55.845`, D-021) is edited; no held check runs;
  no Lean verification is claimed.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM:** when `tool induce` refuses an unread colour
query, its suggested grid now triggers the exact object key or colour the
query lacks, so the reply reads that parameter instead of asking about a
parameter already known. Asking with the true rule answering turns 120 of
122 refusals into right answers, 0 wrong, all in one ask, and resolves every
baseline unread query; the whole in-vocabulary set rises from 938 to 1,058
right of 1,080. The tool sentence also says what the reading grid does.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and the two
studies):**
(1) the two residual ambiguous refusals named above — a candidate for
    `recolour_by_size` seed 2023 and a second ask for `mirror_h` seed 2024 —
    under a declared cost bound, or record them as the pool's limit — **done
    in Phase 484** ([`COLOUR_ASK_POOL_STUDY.md`](COLOUR_ASK_POOL_STUDY.md)):
    the two-probe fallback pool answers all 122 refusals right, 0 wrong,
    123 asks, 8 of 8 marks;
(2) hold the ask open in the conversation and read the reply back as a
    demonstration (Phase 173's stacked dialogue can carry it) — **done in
    Phase 485** ([`COLOUR_CONVERSATION_STUDY.md`](COLOUR_CONVERSATION_STUDY.md)):
    all 122 refusals right with 0 wrong in 123 replies, 8 of 8 marks;
(3) a fresh held-out ARC set (none is in the tree; the 50 stored tasks are
    seen), the span-rule family set and chains of three or more steps;
(4) parked owner items — calibration gates G1–G3 await owner sign-off in
    `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the
    standing-check release (Q-002); holds stay on `ubp_system_kb`,
    `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
