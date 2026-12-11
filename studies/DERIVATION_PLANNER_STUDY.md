# The typed derivation planner — answers composed, not looked up

## Tier 0 — the coarse read

**Question.** The roadmap's P3 asks for a typed compositional derivation: answers produced from premises under a law, rather than retrieved as labels. The thirty tasks were pre-registered on 9 December with their answer key and their expected refusals. Does a planner that checks the law, the data, the units and the unknowns in that order answer the solvable six exactly, never guess, and refuse every control at its own first precondition?

**Verdict.** It gives answers it composes rather than looks up: a typed plan reads the premises, checks four preconditions in a declared order, then computes exactly or refuses at the first that fails; a reader looks at one row and reads the steps that produced it. All three declared marks held: 6 of 6 solvable tasks answered with the key's own answer, 0 confident wrong answers, and 24 of 24 controls refused at their own first precondition with the witness the task names; the plan fails at that precondition and at no other. It is `tool plan`, and every value on the path is an exact rational.

**Deciding figure.** 6 of 6 solvable exact, 0 wrong answers, 24 of 24 controls refused at their own first precondition, 3 of 3 marks, and 20 tests.

**Recomputed by.** `glm_universal.reasoning.derivation_planner.planner_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`derivation_planner.py`](../src/glm_universal/reasoning/derivation_planner.py), reached as `tool plan`
**Answer key:** `reasoning/derivation_tasks.py` (declared 9 December 2026, not touched)
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md` (byte as supplied)
**Created 10 December 2026.**

---

## 1. What was already there, and what was not

The thirty tasks were declared before any derivation code existed, which is
what makes this measurement worth taking: the planner could not choose its own
answer key. Six are solvable and expect an exact value; the other twenty-four
are controls of four kinds -- underdetermined, missing-data, wrong-unit and
wrong-law -- and each names the one precondition that must fail first.

What was missing was the planner. Nothing in the package read a task, checked a
law's applicability, converted a column to one unit, and composed a value.  The planner is that gap filled: it looks at a task, reads the premises, checks
the four preconditions, computes the value exactly, and refuses at the first
precondition that does not hold rather than at any later one.  The answer it
produces is typed by the law that produced it, so a reader can see which
operation made it.  A reader who wants to see it work can run the report and watch
each of the thirty rows land in its own column.

## 2. The bar, declared before the module was written

Three marks, the item's own.

| mark | what it claims |
|---|---|
| **K1** | 6 of 6 solvable tasks are answered, and each answer is the key's own text. |
| **K2** | 0 confident wrong answers: no control is answered, and no solvable task is answered wrongly. |
| **K3** | 24 of 24 controls are refused, each at the precondition its kind names, with the witness the task's own `first_unmet` names. |

Declared with them: the four preconditions are checked in one order -- law,
data, unit, unknowns -- and that order is part of the claim, because a plan on
the wrong law is not a plan, a hole has no unit to check, and a mixed column
cannot be compared even when every entry is known. No float is built anywhere
(D7), and the decimal writer is the package's own (D21).

## 3. What the machine answers

```
S1 (solvable): A train covers 150 m in 25 s. What is its speed? Answer 6 m/s,
by read distance -> read time -> divide distance by time. Every value is an
exact rational.
```

```
S4 (solvable): Which of three heights is the greatest: 1.5 m, 140 cm,
1600 mm? Answer 1.6 m, by convert each to m -> compare -> return the greatest.
```

The four refusals, one of each kind:

```
U1 (underdetermined): Refused at the unknowns precondition -- refused: two
unknowns, one law -- distance, time are not known.
M1 (missing-data):    Refused at the data precondition -- refused: mass Xe is a
hole, so the plan cannot read it.
W1 (wrong-unit):      Refused at the unit precondition -- refused: distance is
in cm where m is required, and no conversion is licensed.
L1 (wrong-law):       Refused at the law precondition -- refused: speed =
distance / time does not relate a formula to a mass.
```

## 4. The measurement

`planner_report()` takes under 0.01 seconds:

| mark | declared | measured |
|---|---|---|
| **K1** | 6 of 6 exact | 6 of 6: 6 m/s, 8 g/cm^3, 2500 m, 1.6 m, 18 g/mol, 8/9 |
| **K2** | 0 confident wrong | 0: no control answered, no solvable task wrong |
| **K3** | 24 of 24 at their own first precondition | 24 of 24, every witness named |

All three hold; `holds` is true.  Each control fails at the precondition its kind
names, and the planner stops there: the six wrong-law tasks at the law, the six
missing-data tasks at the hole, the six wrong-unit tasks at the unit, and the
six underdetermined tasks at the count of unknowns.

Two of the answers are worth naming. `8 g/cm^3` is divided out of 2400 g and
300 cm^3, so it is nowhere in the premises. `8/9` is the oxygen share of water,
16 over 18, rendered as a fraction because it does not terminate.

What the marks come to, read one by one: 6 answers match the key's own text,
none of the twenty-four controls is answered at all, and each control stops at
the precondition its kind names -- the law for six, a hole for six, a unit for
six and the unknown count for six.  Nothing is held back for a later round: the
three marks are held now, on the key that was fixed a day earlier.

## 5. Against the GLM

* `tool plan <id>` answers through `runtime.toolbox`, and
  `GLM.py -q "run derivation task S1"` reaches it through the sentence router,
  as do `"derivation task M4"` and `"what does the derivation plan say for S4"`.
* `tool plan` gives the census and the three marks; an unknown id is refused
  with the thirty listed.
* 20 tests pass in `tests/test_derivation_planner.py`, including every control
  checked against its own kind, the hole-before-unit order, and the answer key
  still holding.

## 6. What it gives the machine

* **Gives:** answers it composes from premises under a law, with the steps that
  reached them, and a refusal that names the first precondition that failed.
* **Reaches:** `tool plan <id>` on the answering path, through
  `reasoning/derivation_planner` over the tasks of `reasoning/derivation_tasks`.
* **Shows:** the three marks of §4 and the 20 tests.
* **Does not give:** a general theorem prover. The planner holds nine laws and
  seven quantities; a question outside them is refused as naming no operation.
  The tasks are fixed, so a new task is a new declaration, not a new reading.
* **Open:** Lean, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -c "from glm_universal.reasoning import derivation_planner as dp; import json; print(json.dumps(dp.planner_report()['marks'], indent=2, default=str))"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool plan S1'))"
PYTHONPATH=src python3 src/GLM.py -q "run derivation task S1"
```
