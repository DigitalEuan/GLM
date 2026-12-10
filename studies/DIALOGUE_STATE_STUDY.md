# Typed multi-turn state — an ask where a reference is ambiguous, two scales never added, a refusal carried

## Tier 0 — the coarse read

**Question.** The roadmap's P4 asks for typed multi-turn state rather than a fourth collection of surface patterns: 30 declared dialogues with distractor turns, tied answers, conflicting scales, clarification requests and refusal carry-forward, zero confident wrong antecedents, and an explicit reason for every unresolved reference. Does a layer that keeps what each turn meant meet that bar?

**Verdict.** It does: the layer keeps one typed state per turn and puts three behaviours on the answering path — an ambiguity returns an ask that names the candidates instead of answering or refusing, two turns on different scales are refused with both scales named while one scale is summed exactly, and a follow-up after a refusal carries that refusal's reason instead of walking past it. All five declared marks held, with 0 confident wrong antecedents and 0 silent refusals, and the layer before it gets none of the 18 new cases as declared while the 12 older ones do not move.

**Deciding figure.** 30 dialogues in five groups of six, 5 of 5 marks, 0 confident wrong antecedents, 0 silent refusals, 0 of 18 new cases as declared before the round, 0 of 12 old ones moved, and 23 tests.

**Recomputed by.** `glm_universal.reasoning.dialogue_state.dialogue_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`dialogue_state.py`](../src/glm_universal/reasoning/dialogue_state.py), reached as `tool dialogue`
**Declarations:** [`dialogue_tasks.py`](../src/glm_universal/reasoning/dialogue_tasks.py) (written before the layer)
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md` §5, byte as supplied
**Created 10 December 2026.**

---

## 1. What was already there, and what the roadmap says is missing

[`DISCOURSE_STATE_STUDY.md`](DISCOURSE_STATE_STUDY.md) (Phase 92) gave the
machine a conversation that carries a tie as a column of its rows' answers,
binds *the one before that*, the plurals and *why?*, and licenses a follow-up
on every surface. It is a good layer: it binds 29 of 29 of its own declared
follow-ups.

What it does not keep is **state**. It keeps turns, and a follow-up is
resolved by the newest turn that decides. So three things the roadmap's P4
names cannot happen:

* an ambiguous reference is refused `ambiguous-antecedent`, with the
  candidates in the exception and nowhere in the answer;
* two earlier answers on different scales have no record of their scales at
  all, so no question of adding them can be refused for that reason;
* a **refusal is invisible** to the next turn. A refused turn names nothing,
  so the next follow-up skips it and binds an older row -- and answers a
  question the user did not ask.

The roadmap's words for the last of these are *refusal carry-forward*; for the
first, *clarification requests*; for the second, *conflicting scales*.

## 2. The bar, declared before the layer was written

The 30 dialogues were declared on 10 December, before any code of the round:
five groups of six, one group per feature the roadmap names. The marks:

| mark | claim |
|---|---|
| **A1** | 6 of 6 distractor dialogues bind the row that answers the reference, not the newest mention. |
| **A2** | 6 of 6 tie dialogues answer with the declared column, in the declared order. |
| **A3** | 6 of 6 scale dialogues: 3 conflicts refused `scale-conflict` with both scales named, 3 sums exact on one scale. |
| **A4** | 6 of 6 ambiguous references return an **ask** naming the declared candidates, and no answer. |
| **A5** | 6 of 6 follow-ups after a refusal carry the declared reason. |
| **A6** | 0 confident wrong antecedents across the 30, and 0 silent refusals: every ask and every refusal names its reason. |
| **A7** | the control: the layer before the round (`runtime.discourse.Discourse`) gets none of the 18 new cases as declared, and the 12 old cases do not move under the new layer. |

Declared with them: an ask is **not** an answer. It computes nothing and it
does not weaken the refusal contract -- nothing is answered until the user
names a row. A sum is computed with `Fraction` only and rendered by the
package's one decimal writer (D7, D21).

## 3. What the machine answers

```
dialogue scale-mm-cm
  'how many mm in 1.5 m' -> 1.5 metres = 1500 millimetres
  'how many cm in 2 m'   -> 2 metres = 200 centimetres
  'add the two answers'  -> refused scale-conflict: turn 0 answered in mm and
                            turn 1 answered in cm; two scales are not added
                            without a conversion, and none is licensed
```

```
dialogue clarify-comparison
  'order atomic_weight_u of carbon and oxygen' -> C 12.011 is below O 15.999
  'describe it' -> clarify: which do you mean -- C, O? 2 rows answer
                   'describe it' equally well, so nothing is answered until
                   you name one
```

```
dialogue carry-incomplete
  'largest abstract_concrete in carrier:lexicon' -> a tie of 14 rows
  'field electronegativity_pauling of it' -> refused column-incomplete
  'describe it' -> refused refusal-carried: turn 1 was refused
                   column-incomplete, and that refusal stands
```

## 4. The measurement

`dialogue_report()` takes about 33 seconds, most of it the licensing trials of
the fourteen-row tie:

| mark | declared | measured |
|---|---|---|
| **A1** | 6 of 6 | 6 of 6 |
| **A2** | 6 of 6 | 6 of 6, including the fourteen-row lexicon tie |
| **A3** | 6 of 6 | 6 of 6: mm/cm, m/mm and m/cm refused; 600 centimetres, 4500 millimetres and 2501.5 metres summed exactly |
| **A4** | 6 of 6 | 6 of 6, candidates exactly as declared |
| **A5** | 6 of 6 | 6 of 6: unlicensed twice, column-incomplete twice, no-antecedent and number-mismatch once each |
| **A6** | 0 and 0 | 0 confident wrong antecedents, 0 silent refusals |
| **A7** | 0 and 0 | 0 of 18 new cases as declared under the older layer, 0 of 12 old cases moved |

All five marks hold; `holds` is true. Every mark met on the first full run
after two defects in the layer itself were found and fixed -- a refusal in the
middle of a dialogue stopped the replay instead of being carried, and a bound
turn reported no row in its state -- neither of which touched a declaration.

What the marks come to, read one by one.  Every group's six cases are held
against the declaration, so no row is answered that the dialogue did not
name.  The ambiguity of a reference is now a question with the candidates in
it, and the refusal's reason is named on every unresolved reference.  The older layer walks past a refusal and binds an older turn; this layer puts the
refusal in front of the reader, and walking past one is no longer possible.
Each ask returns a question with the candidates in it, and each refusal returns
its reason, so nothing is silent.  The two ones that call
for arithmetic -- `600 centimetres` and `2501.5 metres` -- are exact, and
the three that call for a refusal name both scales, refusing rather than
converting without a licence.

Two of the sums are worth naming. `2501.5 metres` is 2500 and 1.5 added as
rationals, with the half kept rather than rounded. `600 centimetres` is 200 and
400, and it is answered only because both turns answered in the same unit.

## 5. Against the GLM

* `tool dialogue <id>` replays one dialogue turn by turn, and
  `GLM.py -q "run dialogue Q1"` reaches it through the sentence router, as do
  `"run dialogue C1"` and `"replay the dialogue R2"`.
* `tool dialogue` gives the census and the five marks; an unknown id is
  refused with the thirty listed. A short id -- `C1` for the first scale
  dialogue -- resolves to the declared case.
* 23 tests pass in `tests/test_dialogue_state.py`.

## 6. What it gives the machine

* **Gives:** a typed state per turn -- its intent, the rows it named, the
  candidates a reference was weighed over, the scale and exact value of an
  answer, and the reason it was refused -- and three behaviours over it: an
  ask, a scale-safe sum, and a carried refusal.
* **Reaches:** `tool dialogue <id>` on the answering path, through
  `reasoning/dialogue_state` over the 30 declared dialogues of
  `reasoning/dialogue_tasks`.
* **Shows:** the five marks of §4, the control, and the 23 tests.
* **Does not give:** a parser. The ask names candidates; it does not read an
  answer to its own question (*the first one* is not a shape here). A sum is
  two answers, not a chain. A dialogue is replayed from the start each time,
  so nothing is carried across sessions.
* **Open:** the Lean statement of the ask and the carried refusal, as
  everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.dialogue_state
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool dialogue C1'))"
PYTHONPATH=src python3 src/GLM.py -q "run dialogue Q1"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_dialogue_state.py
```
