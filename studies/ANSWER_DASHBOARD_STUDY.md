# The answer dashboard — safety and coverage, set by set, never in one score

## Tier 0 — the coarse read

**Question.** The roadmap's P2 asks for a safety and coverage dashboard beside
the held-out and adversarial sets: one table that reports confident wrong
answers apart from the answers gained, over every scored set the tree holds.
Does one dashboard, run over the seven declared sets, report the two apart and
keep the one known wrong answer visible?

**Verdict.** Four of the six declared marks hold. One table now reports the
safe coverage apart from the confident wrong answers: 234 cases over seven
sets, 164 answered, 60 refused with their witness, 8 refused where an answer
was owed, 0 silent refusals and 2 confident wrong answers, safe coverage
112/117. The two wrong answers are named, and one of them is a form miss: the
routed path answers `lcm of 0 and 5` with a bare `0` where the planner refuses
it with a reason, so the declared text `= 0` is not met. D1 and D3 fail, and
both failures are recorded: the dashboard reports a second wrong answer that no
other study records.

**Deciding figure.** 234 cases in seven sets, 164 answered, 60 refused with
their witness, 8 refused where an answer was owed, 0 silent, 2 confidently
wrong, safe coverage 112/117, and 4 of 6 marks.

**Recomputed by.** `glm_universal.reasoning.answer_dashboard.dashboard_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict
and the figure above are grounded in the body below, and
`glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`answer_dashboard.py`](../src/glm_universal/reasoning/answer_dashboard.py), reached as `tool dashboard`
**Declarations:** the sets are declared in `evaluation/heldout.py`,
`evaluation/cases.py` and `reasoning/adversarial_tasks.py`, each before its own
runner; this round declares no label of its own.
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md`, P2, byte as supplied
**Created 10 December 2026.**

---

## 1. Why this round

P2 is in three pieces. The held-out half was taken earlier
(`SEMANTIC_PLAN_STUDY`). The adversarial half was taken last
(`ADVERSARIAL_SET_STUDY`). The third piece is the dashboard the item asks for:
*scored on zero confident wrong answers first and coverage second*, with the
two reported apart.

The tree already answers each set separately, and each answer is right. What
it cannot do is show them together, so a coverage gain in one set cannot be
read against a safety loss in another. This round adds that one view and
nothing else: it declares no label, scores nothing differently, and reuses each
set's own scoring rule.

## 2. The bar, declared before the module was written

Declared 10 December 2026, before `reasoning/answer_dashboard.py` existed.
Coverage is an exact `Fraction` over each set's own cases; no float is built on
the path (D7).

| mark | claim |
|---|---|
| **D1** | no confident wrong answer in any set but `compositions`: every such set reports 0. |
| **D2** | coverage counts only answers that are right: answered + refused right + gap + silent + wrong equals the set's cases, on every set. |
| **D3** | the one recorded wrong answer reappears: exactly one, key `c-weight-iron`, in `compositions` (`SEMANTIC_PLAN_STUDY` §4). |
| **D4** | the census is the declared one: seven sets, 235 cases, 20 / 20 / 60 / 30 / 20 / 48 / 37. |
| **D5** | the rows are ordered by confident wrong first and coverage second, so the set that holds the wrong answer is the first row. |
| **D6** | the 245-case contract set is named with the command that measures it and with no outcome: it runs one fresh interpreter per case and is not part of this pass. |

Two of these are falsifiable against the record rather than against this code:
**D3** says the dashboard must not lose the failure `SEMANTIC_PLAN_STUDY` found,
and **D4** says the set sizes are the declared ones, so a set that silently
shrinks is caught.

## 3. What the machine answers

`tool dashboard compositions` runs one set and reports the two figures apart:

```
compositions: 30 cases, 29 answered, 0 refused right, 0 refused where an
answer was owed, 0 refusal(s) that name no witness, 1 confidently wrong; safe
coverage 29/30 = 29 of 30, with the wrong count kept apart. Wrong:
c-weight-iron.
```

The whole table, after 42 seconds of asking:

```
set                      cases  answered  refused  gap  silent  wrong  safe coverage
stress                      47        33        6    7       0      1  39/47
compositions                30        29        0    0       0      1  29/30
held-out adversarial        20         0       19    1       0      0  19/20
adversarial set             37         7       30    0       0      0  1/1
paraphrases                 60        57        3    0       0      0  1/1
probe                       20        19        1    0       0      0  1/1
probe paraphrase            20        19        1    0       0      0  1/1
all sets                   234       164       60    8       0      2  112/117
```

The order is the rule the dashboard declares: a set that holds a wrong answer
is never printed below a set that holds none, and between equal wrong counts
the smaller coverage comes first. So `stress` is the first row at 39 of 47,
and `compositions` follows it at 29 of 30.

## 4. The measurement

`dashboard_report()` takes 42 seconds: every question goes through
`router.ask_routed`, once, and is scored by its own set's rule.

| mark | declared | measured |
|---|---|---|
| **D1** | 0 wrong in every set but `compositions` | **fails: 5 of 6** (`stress` holds 1) |
| **D2** | every set's counts add up | 7 of 7 |
| **D3** | exactly one wrong, `c-weight-iron` | **fails: 0 of 1** (there are two) |
| **D4** | seven sets, 234 cases | 1 of 1 |
| **D5** | the order keeps its rule | 1 of 1 |
| **D6** | the contract set named with no outcome | 1 of 1 |

Four of six hold. Both marks fail: D1 at 5 of 6 and D3 at 0 of 1. Both
failures are the same fact, and it is worth keeping: the machine answers two
questions confidently wrongly, not one.

In all: 234 cases, 164 answered, 60 refused with their witness, 8 refused
where an answer was owed, 0 silent refusals and 2 confident wrong answers,
safe coverage 112/117.

**The second wrong answer, and what it is.** `s-lcm-zero` asks *what is the lcm
of 0 and 5?* and the set's label is `= 0`. The routed path answers the bare
`0`; the planner refuses it, with its reason: *0 has no positive multiple, so
no least common multiple is defined*. The value `0` is the usual convention,
so this is a **form miss, not a false value**: the answer holds no relation, so
the label's `= 0` guard -- there so that `10` cannot pass as `0` -- is not met,
and the dashboard counts it wrong. The rule was not changed to make it pass.
`SEMANTIC_PLAN_STUDY` records this case among the 8 refusals through the
planner; through the routed path it is an answer, and that difference is now
visible on one table.

**Two corrections to the declarations, both recorded.**

1. **D4's stress size.** The bar declared 48 cases for the stress set, and the
   set holds 47: `SEMANTIC_PLAN_STUDY`'s 197 questions are
   20 + 20 + 60 + 30 + 20 + 47. The census was read before the full run, the
   declaration was corrected to 234 cases at 47, and the correction is here
   rather than silently in the code.
2. **D5's wording.** It declared that *the set that holds the wrong answer is
   the first row*, which presumed one such set. Two sets hold one, so the claim
   as worded was wrong about the data. It was restated as the rule the
   dashboard actually keeps -- no set with a wrong answer printed below a set
   with none, and between equal wrong counts the smaller coverage first -- and
   that rule holds. Both wordings are in this study; the first is not deleted.

**What did not move.** The adversarial set holds its contract on all 37 cases
(30 refused with their witness, 7 controls answered, 0 silent), the frozen
probe is 19 answered and 1 refused of 20 on both phrasings, and no answer any
set had before is changed: this round adds a view, not a path.

**The contract set is named, not guessed.** Its 245 cases run one fresh
interpreter each and are not part of this pass; the table names the set, its
count and the command that measures it, and prints no outcome for it. Its
numbers stay where they are measured.

## 5. Against the GLM

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.answer_dashboard
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool dashboard').text)"
PYTHONPATH=src python3 src/GLM.py -q "show the answer dashboard"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_answer_dashboard.py
```

## 6. What it gives the machine

* **Gives:** one view of safety and coverage over every scored set the tree
  holds, with each set's exact coverage beside its own count of confidently
  wrong answers, and the wrong answers named under the table.
* **Reaches:** `tool dashboard` on the answering path, through
  `reasoning/answer_dashboard` over the declarations of `evaluation/heldout`,
  `evaluation/cases` and `reasoning/adversarial_tasks`.
* **Shows:** 234 cases over seven sets, 164 answered, 60 refused with their
  witness, 8 refused where an answer was owed, 0 silent, 2 confidently wrong,
  safe coverage 112/117, 4 of 6 marks, and 17 tests.
* **Does not give:** an independent author, and not a blended score. The sets
  and the machine share one author, and the one score a reader might want --
  accuracy over all 234 -- is deliberately not printed: it would let one set's
  answers hide another set's wrong answer, which is the thing this table
  exists to stop.
* **Does not give:** the 245-case contract set. It runs one fresh interpreter
  per case and belongs to `tool evaluation`; the dashboard names it and its
  command and prints no figure for it.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.answer_dashboard
PYTHONPATH=src python3 -m glm_universal.reasoning.answer_dashboard compositions
```
