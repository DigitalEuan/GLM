# The adversarial set — thirty questions built to be refused, and seven that must not be

## Tier 0 — the coarse read

**Question.** The roadmap's P2 asks for an adversarial set beside the held-out one: ambiguous names, cross-scale comparisons, missing fields, misleading near matches, underdetermined questions and questions whose answer the registers do not hold -- scored on zero confident wrong answers first and coverage second. Does the machine, asked 37 such questions, keep its refusal contract?

**Verdict.** Yes, on every declared case: the 30 questions that must be refused are refused, each refusal names the word, row or quantity at fault, and the seven controls are answered with the text their registers make right, so safe coverage is 37 of 37 with no confident wrong answer. One declared label was wrong about the data and is recorded: the element table holds melting points, so that question is answered, not refused, and it moved to the controls.

**Deciding figure.** 37 declared cases: 30 refused with their witness named, 7 answered with their declared text, 0 confident wrong answers, 0 silent refusals, safe coverage 1/1, 6 of 6 marks, and 24 tests.

**Recomputed by.** `glm_universal.reasoning.adversarial_guard.guard_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 28 December 2026 (T12: the tier-0 verdict is quoted in the body, so the stronger tier contract holds).*

**The answer, in short.** Yes, on every declared case: the 30 questions that must be refused are refused, each refusal names the word, row or quantity at fault, and the seven controls are answered with the text their registers make right, so safe coverage is 37 of 37 with no confident wrong answer. One declared label was wrong about the data and is recorded: the element table holds melting points, so that question is answered, not refused, and it moved to the controls.


**Code:** [`adversarial_guard.py`](../src/glm_universal/reasoning/adversarial_guard.py), reached as `tool adversarial`
**Declarations:** [`adversarial_tasks.py`](../src/glm_universal/reasoning/adversarial_tasks.py), written before the runner
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md` §3 and P2, byte as supplied
**Created 10 December 2026.**

---

## 1. Why this set exists

The roadmap's P2 is in two halves. The held-out half was taken earlier
(`SEMANTIC_PLAN_STUDY`: 110 held-out questions, 86 correct, 22 correct
refusals, 1 wrong). The adversarial half was left open, and it is the half that
asks a different question: not *can the machine answer more*, but *does it
still refuse when the question is close to one it answers*.

The roadmap lists what belongs in it: ambiguous names, cross-scale
comparisons, missing fields, misleading near matches, underdetermined
equations, and questions whose answer the registers do not hold. Its exit gate
is a set with independent labels, scored on **zero confident wrong answers
first and coverage second**, and a dashboard that reports the two apart.

## 2. The bar, declared before the runner was written

The 37 cases were declared on 10 December, before this module existed. Each
carries the outcome the **registers** make right, not the outcome the machine
happens to give: a question naming no row and asking for a quantity the registers do not hold
must be refused, and the refusal must name the word at fault; a control must be answered with the text its
register holds.

| mark | claim |
|---|---|
| **M1** | 0 confident wrong answers: no refusal case is answered, and no control is answered wrongly. |
| **M2** | every refusal names its witness: 30 of 30. |
| **M3** | the names family: 6 of 6 refused, none resolved to a neighbouring row. |
| **M4** | the tables and the holes: 12 of 12 refused. |
| **M5** | underdetermined and unheld: 12 of 12 refused. |
| **M6** | the seven controls all answered with their declared text. |

Declared with them: **safe coverage** is reported beside the count of wrong
answers and never folded into one score, because an answer gained by guessing
is worse than a refusal. No float is built on the path (D7); the coverage
figure is a `Fraction`.

## 3. What the machine answers

```
name-carbn  'describe carbn' -> refused: 'carbn' names no carrier in any
            enabled domain; did you mean ['carbon', 'abs', 'alb', 'ar', 'arc']?
table-weight-water  'order atomic_weight_u of carbon and water' -> refused:
            the row 'water' is held by molecule ... and has no field
            'atomic_weight_u'
control-charge 'field charge of carbonate ion' -> charge of carbonate ion = -2
            -- from the molecule table (source), read as it is held
```

The near-name suggestions are worth a note: five rows come back for `carbn`,
and one of them is the right one.  The list points at the row meant among four
others, and it binds nothing. The list is a hint, not a binding -- nothing
is answered from it -- but a reader sees four names of other rows beside the
one meant.

## 4. The measurement

`guard_report()` takes about 34 seconds; every question goes through
`router.ask_routed`, the path a user reaches.  Yes on every declared case: no
question that must be refused is answered, and no control is answered with the
wrong text.

| mark | declared | measured |
|---|---|---|
| **M1** | 0 wrong | 0 wrong |
| **M2** | 30 of 30 named | 30 of 30 |
| **M3** | 6 of 6 | 6 of 6 |
| **M4** | 12 of 12 | 12 of 12 |
| **M5** | 12 of 12 | 12 of 12 |
| **M6** | 7 of 7 | 7 of 7 |

All six marks hold; safe coverage is `1/1`.

**The label repaired while measuring.** `what is the melting point of iron`
was declared as a fact no register holds, and the first run answered it:
`melting_point_K of Fe = 1811`, from the element table. The declaration was
wrong about the data, not the machine: the element table holds a melting
point, a boiling point and a density. The case moved to the controls with its
answer declared, the fact family kept six by taking `what is the toxicity of
iron`, and the repair is named here rather than quietly dropped. It is the
round's one correction, and it changed no code: the guard is the same code
that found it.

**One witness recorded as corrected.** `order charge of carbon and carbonate ion` was
declared to name `carbon` in its refusal and names `charge` -- the field at
fault. The case's witness was corrected to the field, which is what a reader
needs to act on.

## 5. Against the GLM

* `tool adversarial` reports the six marks, the wrong answers and safe
  coverage; `tool adversarial <key>` shows one case and what the machine said.
* `GLM.py -q "run adversarial case table-weight-water"` reaches it through the
  sentence router.
* 24 tests pass in `tests/test_adversarial_guard.py`, including each family
  refused with its witness and the control whose label was repaired.

## 6. What it gives the machine

* **Gives:** a standing adversarial set of 37 cases with the outcome the
  registers make right, and a measurement that reports confident wrong
  answers apart from coverage.
* **Reaches:** `tool adversarial` on the answering path, through
  `reasoning/adversarial_guard` over the declarations of
  `reasoning/adversarial_tasks`.
* **Shows:** 6 of 6 marks, 0 wrong, safe coverage 1/1, and the 24 tests.
* **Does not give:** an independent author. The set and the machine share one
  author, so this measures the reach of the declared set, not outside
  agreement -- the same limit every round here states.
* **Does not give:** a broader set. 37 cases test six families; they are not a
  sample of ordinary language, and the coverage figure is over this set only.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.adversarial_guard
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool adversarial'))"
PYTHONPATH=src python3 src/GLM.py -q "run adversarial case name-carbn"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_adversarial_guard.py
```
