# Routing a shape-mixed task to the colour solver: the Phase 485 boundary at `is_colour_task`

## Tier 0 — the coarse read

**Question.** When `tool induce` gets a task whose colours are only 0 and 1 and whose grids do not all share one shape (such as `enclosed_fill` seed 3008 at three demonstrations), does `is_colour_task` count it as a colour task so the colour solver answers it right, while the 200 pipeline-kit binary queries, the Phase 481 figures, the stored reports and the holds stay unchanged?

**Verdict.** The result is 8 of 9 marks met; N3 is missed as declared and is the finding. Phase 485 recorded one routing boundary: `enclosed_fill` seed 3008 at three demonstrations has colours 0 and 1 and four grids of shapes 7×7, 5×7, 5×5 and 6×7, so `is_colour_task` returned false and `tool induce` sent it to the binary pipeline kit, which refused it (`unsolved`, tried 0, `grids differ in shape`). The round changes `is_colour_task`: a task is a colour task when some cell is not 0 or 1, when its grids do not all share one shape, or when a demonstration changes shape; `runtime/toolbox.py` names grids of different shapes in `_colour_reason`. The named task now routes to the colour solver and `tool induce` answers `0001110/0001110/0001110/0001110/0001110/0001110` right. Over the 1,080 in-vocabulary queries the new rule counts 1,080 colour tasks (old 1,079); the measurement of record through `induce_tool_text` reads **938 right, 0 wrong, 142 refused** (old: 937 right, 0 wrong, 143 refused), and the 142 refusals are 98 ambiguous, 24 unread, 15 untested and 5 unsolved. N3 declared 1,060 right, 0 wrong and 20 refused, which was a mistaken prediction: it counted the 122 conversation replies of Phase 485 as if the tool alone answered them. The measurement through `induce_tool_text` alone is 938 right, 0 wrong and 142 refused, so N3 is missed and the other marks are met. The 200 pipeline-kit binary queries are unchanged (`same_router` 200, `same_tool` 200, `routed_to_colour` 0, 0 shape-mixed). The fixed tool tasks, the ask loop (122 right, 0 wrong, 123 asks), the named task through a fresh `Conversation` and the Phase 485 stored report are unchanged. The Phase 481 report is retaken by its own writer and fresh with figures unchanged (938 right, 0 wrong, 142 refused in; 28 right, 10 wrong, 322 refused out; binary 200/200; 5 of 50 ARC right; 9 of 12 marks, missed C3, C4, L); the Phase 482, 483, 484 and 485 reports are unchanged. The out-of-vocabulary set moves 7 `hollow` tasks from the binary route to the colour route (353 to 360 colour). No held-out claim is made; the 50 stored ARC tasks stay seen.

**Deciding figure.** 8 of 9 marks met (N3 missed); `enclosed_fill` seed 3008 answered right through `tool induce`; 1,080 of 1,080 in-vocabulary queries count as colour tasks; through `induce_tool_text` 938 right, 0 wrong, 142 refused (old 937 right, 0 wrong, 143 refused); 200 of 200 binary queries unchanged.

**Recomputed by.** `glm_universal.evaluation.colour_route.colour_route_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 23 December 2026 by the development round of Phase 486 (directives D7 and D13): routing the shape-mixed task at the Phase 485 boundary to the colour solver is pre-registered here before any code edit and before the measurement of record.*
*Last altered 23 December 2026 (Phase 486 measured: 8 of 9 marks met, N3 missed as declared; the named task `enclosed_fill` seed 3008 answered right through `tool induce`; 200 binary queries unchanged).*

*Pre-registered 23 December 2026 (Phase 486 pre-registration).*

## 0. What this document is

`COLOUR_CONVERSATION_STUDY.md` (Phase 485) closed the conversation-held ask on the stored colour-induction generator and recorded **8 of 8 marks met**, with one recorded finding left as a next task: `enclosed_fill` seed 3008 at three demonstrations is answered by the colour solver, but `toolbox._induce` calls `colour_induction.is_colour_task` and gets false, so `tool induce` sends the task to the binary pipeline kit, which refuses it. `tool induce` therefore answered 937 of the 938 baseline-answered in-vocabulary queries, with 0 wrong and 1 refused.

The cause is in the Phase 178 routing sentence. `is_colour_task` returns true when some cell holds a colour other than 0 and 1, or when some demonstration pair changes shape, and false otherwise. The binary pipeline kit needs its demonstrations and query to share one shape (`pipeline_kit.solve` refuses with status `unsolved` and the step `grids differ in shape` when they do not). The `enclosed_fill` generator draws each task's grid shape from the task stream, so its three demonstrations and query need not share one shape. For seed 3008 at three demonstrations the four grids have shapes 7×7, 5×7, 5×5 and 6×7, all in colours 0 and 1, and each demonstration keeps its own shape. `is_colour_task` returns false, the pipeline kit cannot read the task, and the colour solver answers it right with rule `enclosed_fill`.

The round declares one change to the routing rule: **a task whose grids do not all share one shape is a colour task**. `is_colour_task` keeps its two existing clauses and adds the shape-clause across all grids of the task (demonstration inputs, demonstration outputs and the query), not only within each demonstration pair. The binary pipeline kit is unchanged and still reads every one-shape binary task. The round also updates `toolbox._colour_reason` so the reason names the different shapes when the colour module is unavailable.

A probe ran before this declaration on the declared protocol, using the shipped generator and solvers over the 1,080 in-vocabulary queries and the 200 pipeline-kit binary queries: the old rule counts 1,079 colour tasks and 1 binary task, and the new rule counts 1,080 colour tasks and 0 binary tasks: the only changed task is `enclosed_fill` seed 3008 at three demonstrations, shapes 7×7, 5×7, 5×5 and 6×7, colours 0 and 1. The colour solver answers it right (`0001110/0001110/0001110/0001110/0001110/0001110`); the pipeline kit refuses it with status `unsolved`, 0 tried. Over the 360 out-of-vocabulary queries the new rule moves 7 `hollow` tasks from the binary route to the colour route (353 to 360 colour tasks), so the out-of-vocabulary set is 360 of 360 colour. Over the 200 binary queries none has grids of more than one shape (0 of 200 shape-mixed); the pipeline kit gives 191 answered and 9 ambiguous, and the new rule changes none of them. Through `induce_tool_text` the old route gives 937 right, 0 wrong, 143 refused over the 1,080 in-vocabulary queries; the probe text below originally predicted **1,060 right, 0 wrong, 20 refused**, which was a mistaken prediction (it counted the 122 conversation replies of Phase 485 as tool answers). The measurement of record through `induce_tool_text` alone reads 938 right, 0 wrong and 142 refused (the 142 refusals: 98 ambiguous, 24 unread, 15 `untested` and 5 `unsolved`); §4 records this and mark N3 is missed as declared. The probe is disclosed because it fixes the marks below; the measurement of record re-runs the declared protocol after the code edit.

No standing hold is released or run: no corpus check, cache census, pinned take or sign-off gate. `ubp_system_kb`, `ubp_lang_kb_combined_v4` and the owner-side Lean build stay untouched. No Lean verification is claimed. The iron catch test stays exactly as declared (`55.84` against `55.845`, D-021), and no held-out, stress, adversarial or iron label is edited. The calibration gates G1–G3 in `SCALE_CALIBRATION_STUDY.md` stay paused. The 50 stored ARC tasks are seen tasks; this round makes no held-out claim.

## 1. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **N1** | the named boundary task is routed and answered | `enclosed_fill` seed 3008 at three demonstrations has colours 0 and 1, four grids of shapes 7×7, 5×7, 5×5 and 6×7, and `is_colour_task` is true; `tool induce` returns ok true, figures `solver` `colour`, `status` `answered`, `answer` `0001110/0001110/0001110/0001110/0001110/0001110` equal to truth; `induce_tool_text` agrees with `run_tool` on ok and answer | met (shapes 7×7, 5×7, 5×5 and 6×7, colours 0 and 1; old route false, new route true; colour solver answered right; `tool induce` ok true, solver colour, answer right; `induce_tool_text` agrees) |
| **N2** | the routing rule and its controls | `is_colour_task` is true when some cell is not 0 or 1, when the grids do not all share one shape, or when a demonstration pair changes shape; controls: the fixed binary task `10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10` is false, the fixed recolour task `120/300 -> 340/500 ; 210/003 -> 430/005 ? 210/030` is true, a 0/1 task with grids of different shapes is true, a 0/1 task of one shape is false; over the 1,080 in-vocabulary queries 1,080 are true and 0 false (old rule: 1,079 true, 1 false) | met (all five controls true; in-vocabulary 1,080 true, 0 false; old 1,079 true, 1 false) |
| **N3** | the in-vocabulary tool tally | through `induce_tool_text` over the 1,080 in-vocabulary queries: 1,060 right, 0 wrong, 20 refused; the 20 refusals are the governed ones (15 `untested`, 5 `unsolved`); the baseline statuses stay 938 answered, 98 ambiguous, 24 unread, 15 untested and 5 unsolved; no query gives a wrong answer | not met (measured 938 right, 0 wrong, 142 refused: 98 ambiguous, 24 unread, 15 `untested`, 5 `unsolved`; the declared 1,060 right, 0 wrong, 20 refused had counted the 122 Phase 485 conversation replies as tool answers) |
| **N4** | conversation and fixed tool checks unchanged | `enclosed_fill` seed 3008 through a fresh `Conversation` answers right and holds no question; the four Phase 484 fixed tool tasks keep their text and figures (`mirror_h` seed 2001 `100/000` *to settle it*; `recolour_by_size` seed 2000 reading input *to read it*; `recolour_by_size` seed 2023 the bar of colour 9 *to settle it*; `mirror_h` seed 2024 `100/000` *to settle it*; answered recolour `430/050` with no `ask`); `ask_loop` still gives 122 right, 0 wrong, 123 asks; the Phase 485 stored report stays unchanged (123 questions, 122 right, 0 wrong, 0 still refused, 123 replies, 1,059 right, 0 wrong, 21 refused) | met (named task through a fresh `Conversation` answers right and holds no question; five fixed tool checks true; ask loop 122 right, 0 wrong, 123 asks; Phase 485 stored report unchanged) |
| **N5** | binary tasks unchanged | on the 200 pipeline-kit binary queries of `colour_induction_study.binary`: `same_router` 200, `same_tool` 200, `routed_to_colour` 0; 0 of 200 has grids of more than one shape; the pipeline kit gives 191 answered and 9 ambiguous; the fixed binary task routes to the pipeline kit with the same ok, text and figures as `pipeline_kit.induce_text` | met (`same_router` 200, `same_tool` 200, `routed_to_colour` 0, 0 shape-mixed; pipeline 191 answered, 9 ambiguous; fixed binary task matches `pipeline_kit.induce_text`) |
| **N6** | the tool text, figures and reason | the named task's text starts `induce (colour): 0001110/0001110/0001110/0001110/0001110/0001110, given by every one of the` hypotheses; its figures have `solver` `colour`, `status` `answered`, `background` 0, `demonstrations` 3 and no `ask`; the fixed recolour task still answers `430/050` in colour; `toolbox._colour_reason` names shapes for the named task, colours for the recolour task, and is empty for the fixed binary task | met (named text starts `induce (colour): 0001110/0001110/0001110/0001110/0001110/0001110, given by every one of the`; figures solver colour, status answered, answer right, no `ask`; reason `grids of 4 different shapes`; recolour reason names colours; binary reason empty; fixed recolour answer `430/050`) |
| **N7** | stored reports | the new report `_derived/colour_route_report.json` is written by its own writer (`python3 -m glm_universal.evaluation.colour_route --store`) with day 2026-12-23 and its figures match this study; the Phase 481 report is retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and is fresh with figures unchanged (in 938 right, 0 wrong, 142 refused of 1,080; out 28 right, 10 wrong, 322 refused of 360; binary `same_router` 200 and `same_tool` 200; ARC 5 right, 0 wrong, 45 refused; 9 of 12 marks, missed C3, C4 and L); the Phase 482, 483, 484 and 485 reports stay unchanged as the records of those rounds | met (report stored 2026-12-23 with 8 of 9 marks; Phase 481 fresh with 9 marks, figures unchanged; Phases 482, 483, 484, 485 unchanged) |
| **N8** | scope of the route change | over the 1,080 in-vocabulary queries the only task whose route changes is the named one (`enclosed_fill` seed 3008 at three demonstrations), 1 task changes from binary to colour and 0 change the other way; over the 360 out-of-vocabulary queries 7 `hollow` tasks change from binary to colour (353 old colour, 360 new colour), and 0 change from colour to binary; no task with colours only 0 and 1 and one shared shape is routed to colour | met (in-vocabulary change only `enclosed_fill` seed 3008; 1 change to colour, 0 to binary; out-of-vocabulary old 353, new 360, 7 `hollow` tasks to colour, 0 colour to binary; 0 one-shape 0/1 tasks routed to colour) |
| **E1** | exactness and the holds | exact integers, tuples and strings only; 0 float sites and 0 certain float divisions in the changed modules; `source_material/` bytes unchanged; no label edited; the iron catch test unchanged (`55.84` against `55.845`, D-021); calibration gates G1–G3 unchanged; no held check run; no Lean claim | met (0 float sites and 0 certain float divisions in `reasoning/colour_induction.py`, `runtime/toolbox.py` and `evaluation/colour_route.py`; `source_material/` unchanged; no label, calibration gate or iron catch test changed; no held check run; no Lean claim) |

A missed mark is the finding, not a fault of the line.

## 2. Exact protocol

### 2.1 The routing rule

`reasoning/colour_induction.py` changes one function:

```python
def is_colour_task(pairs: Pairs, query: Grid) -> bool:
    """A colour task: some cell holds a colour other than 0 and 1, the
    grids do not all share one shape, or some demonstration changes shape.
    Every other task is a binary one-shape task and goes to pipeline_kit
    exactly as before."""
    grids = [g for p in pairs for g in p] + [query]
    if any(v not in (0, 1) for g in grids for row in g for v in row):
        return True
    if len({_shape(g) for g in grids}) > 1:
        return True
    return any(_shape(a) != _shape(b) for a, b in pairs)
```

The added clause is the set of shapes of all grids of the task: the demonstration inputs, the demonstration outputs and the query. A task whose grids do not all share one shape cannot be read by the binary pipeline kit, whose `solve` refuses any task whose demonstration and query shapes differ from the query's shape with status `unsolved` and the step `grids differ in shape`; it is therefore a colour task. One-shape tasks in colours 0 and 1 with no shape-changing demonstration stay binary and go to `pipeline_kit` exactly as before.

`runtime/toolbox.py` changes one helper, `_colour_reason(pairs, query)`: when the grids do not all share one shape it adds `grids of different shapes` to the reason, beside the existing clauses `colours ...` and `N demonstration(s) change shape`. The tool's route in `_induce` is unchanged: it still calls `ci.is_colour_task`, and now that the function returns true for the named task the colour solver answers it. `ci.induce_tool_text` uses the same function and so agrees with the tool. `runtime/colour_question.question_from_text` uses `is_colour_task` too, so a shape-mixed 0/1 task that the colour solver refuses is treated as a colour task; the named task is answered, so it holds no question. No new module is added to `reasoning/`, so the reasoning module count stays 385.

### 2.2 The measurement set

The set is the stored colour-induction generator of `reasoning/colour_induction_study.py`: the 12 in-vocabulary families, 30 queries each at 2, 3 and 4 demonstrations (1,080 queries, seeds `q + 1000*d`), and the 4 out-of-vocabulary families (360 queries). For every query the measurement records the old route (the Phase 178 rule: a colour other than 0 or 1, or a demonstration pair changing shape) and the new route (`is_colour_task`), and the shapes and colours of the grids when the two differ. Over the in-vocabulary set it runs `ci.induce_tool_text(arg)` on every query and grades ok answers against the stored truth; it also records the baseline `ci.solve` statuses (938 answered, 98 ambiguous, 24 unread, 15 untested, 5 unsolved) and the refused statuses through the tool. Over the out-of-vocabulary set it records the route counts only.

The fixed checks are: the named task `enclosed_fill` seed 3008 at three demonstrations (its grids, shapes, colours, old and new route, the pipeline kit's status and tried count, the colour solver's status and answer, `induce_tool_text`, and `run_tool`); the routing controls (`_BINARY`, `_RECOLOUR`, a 0/1 task with grids of different shapes made from `_BINARY`'s first grid and a 1×1 query, a 0/1 task of one shape); the 200 binary queries of `colour_induction_study.binary` and the fixed `_BINARY` task; the four Phase 484 fixed tool tasks and the answered recolour task; `ask_loop` over the 122 ambiguous or unread in-vocabulary tasks with the true rule as oracle; the fresh `Conversation` on the named task; and `toolbox._colour_reason`.

### 2.3 Stored reports and the command line

The new module `glm_universal.evaluation.colour_route` declares the set, the marks N1–N8 and E1, the fixed checks and the render, and stores the report at `_derived/colour_route_report.json` with day 2026-12-23 (`python3 -m glm_universal.evaluation.colour_route --store`). The Phase 481 stored report `reasoning/_data/colour_induction_study.json` has a source digest that covers `reasoning/colour_induction.py` and `runtime/toolbox.py`, both of which change this round; it is therefore retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) and checked fresh with its figures unchanged. The Phase 482, 483, 484 and 485 reports are read and left as the records of those rounds.

### 2.4 What this does not do

It makes no held-out claim; it does not widen the vocabulary; it does not change `ask_choice`, `ask_loop`, the candidate pool, the fallback pool, the conversation, the Phase 173 stack rules or the `tool induce` sentence shape; it does not change the binary pipeline kit; it does not change `source_material/`.

## 3. Files

* `studies/COLOUR_ROUTE_STUDY.md` — this study; `studies/COLOUR_ROUTE_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/colour_induction.py` — `is_colour_task` adds the shape clause across the grids of a task.
* `src/glm_universal/runtime/toolbox.py` — `_colour_reason` names grids of different shapes.
* `src/glm_universal/evaluation/colour_route.py` — the declared measurement, marks N1–N8 and E1, report and command line.
* `src/glm_universal/_derived/colour_route_report.json` — the stored report.
* `src/glm_universal/reasoning/_data/colour_induction_study.json` — the Phase 481 report, retaken by its own writer.
* `src/glm_universal/tests/test_colour_route.py` — focused tests for the rule, the named task, the binary controls, the stored reports and the exactness.

## 4. The result

**8 of 9 marks met; N3 is missed as declared.** The stored report `_derived/colour_route_report.json` (taken 23 December 2026) reads:

| measure | old rule (Phase 178) | new rule (Phase 486) |
|---|---|---|
| in-vocabulary queries | 1,080 | 1,080 |
| colour tasks in the 1,080 | 1,079 | 1,080 |
| binary tasks in the 1,080 | 1 | 0 |
| named task `enclosed_fill` seed 3008 route | binary; pipeline kit refused (`unsolved`, tried 0) | colour; answered right |
| in-vocabulary through `induce_tool_text` | 937 right, 0 wrong, 143 refused | 938 right, 0 wrong, 142 refused |
| refused statuses through the tool | not tallied | 98 ambiguous, 24 unread, 15 untested, 5 unsolved |
| baseline statuses (`ci.solve`) | 938 answered, 98 ambiguous, 24 unread, 15 untested, 5 unsolved | unchanged |
| out-of-vocabulary colour tasks | 353 | 360 (7 `hollow` tasks changed) |
| 200 pipeline-kit binary queries | same_router 200, same_tool 200 | unchanged; `routed_to_colour` 0 |
| ask loop | 122 right, 0 wrong, 123 asks | unchanged |

**The named boundary task is routed and answered right (N1).** `enclosed_fill` seed 3008 at three demonstrations has colours 0 and 1 and four grids of shapes 7×7, 5×7, 5×5 and 6×7 (the report lists them as `[[5, 5], [5, 7], [6, 7], [7, 7]]`). The old rule returned false; the new rule returns true. The colour solver answers `0001110/0001110/0001110/0001110/0001110/0001110` (rule `enclosed_fill`), equal to truth; the binary pipeline kit returns status `unsolved`, tried 0, step `grids differ in shape`. `tool induce` returns ok true, figures `solver` `colour`, `status` `answered`, `answer` the truth, no `ask` figure; its text starts `induce (colour): 0001110/0001110/0001110/0001110/0001110/0001110, given by every one of the`; `induce_tool_text` agrees. `_colour_reason` returns `grids of 4 different shapes`.

**The routing rule (N2).** `is_colour_task` returns true when some cell is not 0 or 1, when the grids do not all share one shape, or when a demonstration changes shape. All five controls hold: the fixed binary task `10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10` is false, the fixed recolour task is true, a made 0/1 task with grids of shapes 1×1 and 2×2 is true, a made 0/1 task of one shape is false, and a shape-changing pair is true. Over the 1,080 in-vocabulary queries the new rule counts 1,080 colour tasks and 0 binary tasks (the old rule: 1,079 colour, 1 binary).

**The in-vocabulary tool tally (N3, missed as declared).** The mark declared 1,060 right, 0 wrong and 20 refused through `induce_tool_text`. The measured tally is **938 right, 0 wrong and 142 refused**, with the 142 refusals 98 ambiguous, 24 unread, 15 `untested` and 5 `unsolved`. The declared figure was a mistaken prediction: the probe text of §0 added the 122 conversation replies of Phase 485 as if `induce_tool_text` alone answered them. The measurement through `induce_tool_text` alone is 938 right, 0 wrong and 142 refused, which is 1 more right and 1 fewer refused than the old route's 937 right, 0 wrong and 143 refused; the 122 ambiguous or unread refusals now come from the colour route and keep their Phase 485 ask figures, and the conversation still answers them (Phase 485 stored report unchanged). N3 is recorded as missed, not amended.

**Binary tasks and fixed checks unchanged (N4, N5).** On the 200 pipeline-kit binary queries of `colour_induction_study.binary`: `same_router` 200, `same_tool` 200, `routed_to_colour` 0; 0 of 200 has grids of more than one shape; the pipeline kit gives 191 answered and 9 ambiguous; the fixed binary task `10/00 -> 01/00 ; 00/10 -> 00/01 ? 10/10` is not a colour task and gives the same ok, text and figures as `pipeline_kit.induce_text` (`run_tool` and `induce_tool_text`). The four Phase 484 fixed tool tasks keep their text and figures (`mirror_h` seed 2001 `100/000` to settle it; `recolour_by_size` seed 2000 reading input to read it; `recolour_by_size` seed 2023 the bar of colour 9 to settle it; `mirror_h` seed 2024 `100/000` to settle it; answered recolour `430/050` with no `ask`). `ask_loop` still gives 122 right, 0 wrong, 123 asks. The named task through a fresh `Conversation` answers right and holds no question; `question_from_text` returns none on it. The Phase 485 stored report is unchanged (123 questions, 122 right, 0 wrong, 0 still refused, 123 replies, 1,059 right, 0 wrong, 21 refused).

**The route change is narrow (N8).** In the 1,080 in-vocabulary queries the only changed route is `enclosed_fill` seed 3008 at three demonstrations (binary to colour); 0 tasks change the other way; 0 tasks with colours only 0 and 1 and one shared shape are routed to colour. In the 360 out-of-vocabulary queries 7 `hollow` tasks change from binary to colour (old 353 colour, new 360 colour; 0 colour to binary). The `hollow` generator can also draw all its grids in colours 0 and 1 with different shapes; those tasks now reach the colour solver rather than a pipeline kit that cannot read them.

**Stored reports (N7).** The new report `_derived/colour_route_report.json` is stored on 23 December 2026 (8 of 9 marks, N3 not met). The Phase 481 report `reasoning/_data/colour_induction_study.json` was retaken by its own writer (`python3 -m glm_universal.tools colour-induction --write`) because `reasoning/colour_induction.py` and `runtime/toolbox.py` are in its source digest; it is fresh and its figures are unchanged: in 938 right, 0 wrong, 142 refused of 1,080; out 28 right, 10 wrong, 322 refused of 360; binary `same_router` 200, `same_tool` 200, `routed_to_colour` 0; ARC 5 right, 0 wrong, 45 refused; 9 of 12 marks, missed C3, C4 and L. The Phase 482, 483, 484 and 485 reports are unchanged as the records of those rounds.

**Focused checks.** `test_colour_route.py` passes 10 tests; with `test_colour_induction.py`, `test_colour_conversation.py`, `test_colour_ask_pool.py`, `test_pipeline_kit.py`, `test_pipeline_ask.py`, `test_pipeline_kit_crosscheck.py`, `test_arc_agi.py` and `test_wiring_round.py` 75 tests pass. The changed modules have 0 float sites and 0 certain float divisions. No held check ran.

## 5. Controls and refusals

* **Named task (N1).** `enclosed_fill` seed 3008 at three demonstrations was refused by the binary pipeline kit with status `unsolved`, tried 0; the new route answers it right through the colour solver.
* **Rule controls (N2).** The five route controls hold, the in-vocabulary count is 1,080 colour and 0 binary, and the reason names shapes for the named task, colours for the recolour task and is empty for the fixed binary task.
* **The missed mark (N3).** The declared 1,060 right, 0 wrong and 20 refused counted the 122 conversation replies of Phase 485 as tool answers; the measurement through `induce_tool_text` alone is 938 right, 0 wrong and 142 refused. N3 is missed and is the finding; no other mark changes.
* **No wrong answer.** Through `induce_tool_text` the 1,080 in-vocabulary queries give 0 wrong; the baseline statuses stay 938 answered, 98 ambiguous, 24 unread, 15 untested and 5 unsolved.
* **Binary tasks unchanged (N5).** The 200 pipeline-kit binary queries give `same_router` 200, `same_tool` 200, `routed_to_colour` 0; 0 are shape-mixed; the pipeline kit gives 191 answered and 9 ambiguous; the fixed binary task matches `pipeline_kit.induce_text`.
* **Old answers and checks do not move (N4).** The fixed tool tasks, the ask loop, the named task through a fresh `Conversation` and the Phase 485 stored report are unchanged.
* **Scope and holds.** No held-out claim is made. `source_material/` bytes are unchanged; no label, stored ARC task, calibration gate G1–G3 or iron catch test (`55.84` against `55.845`, D-021) is edited; no held check runs; no Lean verification is claimed.

## 6. The next upcoming development tasks, and the benefit note

**How this round helps the GLM:** `tool induce` now answers a task whose grids do not all share one shape with the colour solver instead of sending it to a binary pipeline kit that cannot read it. The named `enclosed_fill` seed 3008 task is answered right (it was refused before), and the 200 binary pipeline-kit queries, the fixed tool tasks, the ask loop and the conversation are unchanged. One out-of-vocabulary `hollow` class gains the same route.

**Next upcoming tasks (from `COLOUR_INDUCTION_STUDY.md` §9 and the colour studies):**
(1) a wider vocabulary that pays its way on real grids (per-object operators, line drawing, local rules — a first try at local rules gave 0 new solves), measured on a **fresh held-out ARC set** (none is in the tree; the 50 stored tasks are seen), the span-rule family set and chains of three or more steps under a declared cost bound per step;
(2) a full conversation measurement of the whole 1,080 set after this route fix is not taken in this round; Phase 485's conversation measurement and its stored report stay as that round's record;
(3) parked owner items — calibration gates G1–G3 await owner sign-off in `SCALE_CALIBRATION_STUDY.md`, the owner-side Lean build (Q-003) and the standing-check release (Q-002); holds stay on `ubp_system_kb`, `ubp_lang_kb_combined_v4`, the owner Lean build and the standing checks.
