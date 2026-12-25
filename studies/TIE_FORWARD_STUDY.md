# Tie-forward composition — a set-valued referent routed to describe-many, field-of-each and extremum-over-present

## Tier 0 — the coarse read

**Question.** `BUILD_ORDER.md` item 5 asks for the tie-forward case of typed multi-turn state: after a fourteen-row tie, keep a set-valued referent and route it to a set-capable operation (`describe-many`, `field-of-each`, `extremum-over-present`), converting a refusal into composition without weakening ambiguity handling. Does the dialogue layer do that?

**Verdict.** It does: the layer keeps the tied rows as a set and reads three set-capable operations over it — `describe them all` describes every declared row of the set in order; `field <field> of each of them` gives every present row with its exact value and names every absent row, or refuses `field-absent`; `which of them has the largest/smallest <field>` takes an extremum over the present rows, naming every winner and every omitted row, or refuses `field-absent`. The ambiguity ask stays an ask, a set operation on one row refuses `number-mismatch`, a refusal is carried, and the old fourteen-row tie column still answers. All four group marks hold, with 0 confident wrong answers or cells, 0 silent refusals or asks, and the control with set operations off gets 0 of the 18 new cases as declared while the old 30 keep 5 of 5 marks.

**Deciding figure.** 24 dialogues in four groups of six, 4 of 4 group marks (T5 and T6 hold too), 0 confident wrong, 0 silent, 0 of 18 new cases as declared with set operations off, old 30 at 5 of 5 marks and 0 wrong, and 27 tests.

**Recomputed by.** `glm_universal.reasoning.tie_forward.tie_forward_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

**Code:** [`tie_forward.py`](../src/glm_universal/reasoning/tie_forward.py) and [`dialogue_state.py`](../src/glm_universal/reasoning/dialogue_state.py), reached as `tool tie-forward`
**Declarations:** [`tie_forward_tasks.py`](../src/glm_universal/reasoning/tie_forward_tasks.py) (written before the layer)
**Supplied item:** `source_material/ToDo/GLM_IMPROVEMENT_ROADMAP.md` §5 and `source_material/done/glm_patch/BUILD_ORDER.md` §5, byte as supplied
*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

**Created 15 December 2026.**
**Last altered 17 December 2026** (the `glm_patch` item is filed in `source_material/done/glm_patch`, so the supplied item path follows the move).

---

## 1. What was already there, and what is still missing

`studies/DIALOGUE_STATE_STUDY.md` (Phase 296) gave the layer a typed state per turn and three behaviours: an ambiguity ask, a scale-safe sum, and a carried refusal. Its `tie` group already carries a fold's tied rows as a column when a later singular `it` or plural `them` describes them. What it does not give is a set-capable operation that survives missing fields:

* `field <field> of them` after a fourteen-row tie refuses `column-incomplete` because some rows do not hold the field;
* no operation takes an extremum over the rows of the tie that hold a field, naming the winners and the rows left out;
* `describe them all` is not read as a set operation: the older plural reader rewrites `describe atom all`, which solves nothing.

The roadmap's name for the prize is the **tie-forward** case: preserve the set and route it to a set-capable operation instead of forcing one antecedent or refusing the set.

## 2. The bar, declared before the layer was written

The 24 dialogues were declared on 15 December 2026, before any code of the round: four groups of six, one group per operation and one guard group for ambiguity and refusal handling. The marks:

| mark | claim |
|---|---|
| **T1** | 6 of 6 `describe-many` dialogues return every declared row of the set in order; none selects one row. |
| **T2** | 6 of 6 `field-of-each` dialogues hold: 5 partial tables name every present row with its exact value and every absent row; 1 is refused `field-absent` naming the field. |
| **T3** | 6 of 6 `extremum-over-present` dialogues hold: 5 answers name the exact winning value, every winner and every omitted row (one tie of two winners, one single present row); 1 is refused `field-absent` naming the field. |
| **T4** | 6 of 6 guard dialogues hold: the comparison ask stays an ask; a plural set operation on one row refuses `number-mismatch`; a refusal is carried; the old fourteen-row tie column still answers. |
| **T5** | 0 confident wrong antecedents or cells across the 24, and 0 silent refusals or asks. |
| **T6** | The control: the layer with set operations off gets 0 of the 18 set-operation cases as declared; the old 30 dialogues keep 5 of 5 marks and 0 wrong and 0 silent. |

Declared with them: every present cell and every extremum value is read through the session's own field surface and kept as an exact `Fraction` or rendered label; a set operation is an **answer**, not a single-row choice; a refusal names its reason and the rows it is about; and no new operation weakens the ambiguity ask or the carried refusal (D7, D21).

## 3. What the machine answers

The tie and a set-capable operation over the rows present in it:

```
tie-forward present-electroneg-largest
  'largest abstract_concrete in carrier:lexicon' -> extremum: the largest
  abstract_concrete over the 149 rows of carrier:lexicon is 1/1, attained by
  14 rows -- atom, bond, carbon, chlorine, computer, instrument, ion, liquid,
  molecule, neutron, proton, sky, solid, water ...
  'which of them has the largest electronegativity_pauling' ->
  the largest electronegativity_pauling over the 2 present rows of the 14 in
  set turn 0 is 79/25 (= 3.16), attained by Cl, ahead of the next distinct
  value by an exact 61/100; 12 rows are omitted for having no reading:
  atom, bond, computer, instrument, ion, liquid, molecule, neutron, proton,
  sky, solid, water; every present row read on the element scale exactly
```

A partial table keeps the present cells exact and names every hole:

```
tie-forward each-electroneg-lexicon
  'largest abstract_concrete in carrier:lexicon' ...
  'field electronegativity_pauling of each of them' ->
  electronegativity_pauling for each of the 14 rows of set turn 0: 2 have a
  reading and 12 do not -- atom: no electronegativity_pauling; bond: no
  electronegativity_pauling; C: 51/20; Cl: 79/25; computer: no
  electronegativity_pauling; ...; water: no electronegativity_pauling
```

A set with every row present, and a tied winner:

```
tie-forward present-charge-ions
  'smallest charge in molecule' -> ... attained by 2 rows -- carbonate ion,
  sulfate ion ...
  'which of them has the largest charge' -> the largest charge over the 2
  present rows of the 2 in set turn 0 is -2, attained by 2 rows -- carbonate
  ion, sulfate ion; no row is omitted; every present row read on the molecule
  scale exactly
```

And the two refusals that keep the set honest: no row holding the field
refuses `field-absent` naming the field and the rows tried; a plural set
operation on a single row refuses `number-mismatch`; a refusal after the tie is
carried as `refusal-carried`; the comparison `describe it` still asks.

## 4. The measurement

| mark | declared | measured |
|---|---|---|
| **T1** | 6 of 6 | 6 of 6: all six `describe-many` sets, including the fourteen-row tie, the two ions, the comparison pair, after an ask, after a column and after a `field-of-each` turn |
| **T2** | 6 of 6 | 6 of 6: 5 partial tables -- electronegativity C `51/20` and Cl `79/25`, atomic weight C `12011/1000` and Cl `709/20`, molar mass water `3603/200`, charge water `0`, both ions' molar mass -- and 1 `field-absent` refusal naming `boiling_point` |
| **T3** | 6 of 6 | 6 of 6: Cl `79/25` and C `51/20` with 12 omitted rows each, water `3603/200` as the single present row of 14 with 13 omitted, carbonate ion `7501/125`, both ions tied at `-2`, and 1 `field-absent` refusal naming `boiling_point` |
| **T4** | 6 of 6 | 6 of 6: the comparison ask stays `ask` `C, O`; three single-row set operations refuse `number-mismatch`; the refusal is carried `column-incomplete`; the old tie column returns all 14 rows |
| **T5** | 0 and 0 | 0 confident wrong, 0 silent |
| **T6** | 0 of 18, 5 of 5 | 0 of 18 new cases as declared with set operations off; old 30 keep 5 of 5 marks, 0 wrong, 0 silent |

All four group marks hold and `holds` is true; T5 and T6 hold as declared.
`tie_forward_report()` takes about a minute, mostly the two 14-row tied
columns and the old thirty-dialogue control. `test_tie_forward.py` reads 27
tests, all passing. The layer computes no value of its own: every present cell
is read through `session.field_surface.field`, every description and every
column row comes from the same asker, and the extremum compares exact
`Fraction`s only. A field held by two different tables across one set is
refused `mixed-scale`; a label column is refused `not-ordered`.

A fresh review on 15 December 2026 found and fixed four gaps. The phrasing
reader now normalizes case, spacing and trailing `?`, `.` or `!`; it reads
`which one of them`, `most` and `biggest`, `for` and `among`, and `each one
of them` and `every one of them`. The control now records the old 30 case
count and requires it for `held`, instead of reporting only its marks. The
refusal tests now cover `no-antecedent`, `mixed-scale` and `not-ordered`, and
a refusal from a new operation carried into the next turn. The declaration's
reason list now includes the two implemented refusal reasons.

## 5. Against the GLM

* `tool tie-forward` gives the census and the four group marks; `tool
  tie-forward present-electroneg-largest` replays one of the 24 declared
  dialogues turn by turn. An unknown id is refused with the twenty-four listed.
* `GLM.py -q "run tie-forward present-electroneg-largest"` reaches it through
  the sentence router.
* 27 tests pass in `tests/test_tie_forward.py`. The old 30 dialogues keep
  their 5 of 5 marks and 0 wrong and 0 silent.

## 6. What it gives the machine

* **Gives:** three set-capable operations over a set-valued referent after a
  tie -- `describe-many`, `field-of-each` and `extremum-over-present` -- with
  exact present values, named absent or omitted rows, `field-absent` and
  `number-mismatch` refusals, and the ambiguity ask and carried refusal
  unchanged.
* **Reaches:** `tool tie-forward` on the answering path, through
  `reasoning/tie_forward` over the 24 declared dialogues of
  `reasoning/tie_forward_tasks` and the `Dialogue` layer of
  `reasoning/dialogue_state`.
* **Shows:** the marks of §4, the controls T5 and T6, and the 27 tests.
* **Does not give:** a general parser. Only the declared phrasings are read,
  and an operation is read over a set the newest turn produced or named; a
  single row still refuses the plural. A field of a set is read through one
  table only; two tables are refused `mixed-scale`, and a label column is
  refused `not-ordered`. A dialogue is replayed from the start each time, so
  nothing is carried across sessions.
* **Open:** the Lean statement of these operations, as everywhere here.

## 7. Re-running it

```bash
PYTHONPATH=src python3 -m glm_universal.reasoning.tie_forward
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool tie-forward').text)"
PYTHONPATH=src python3 -c "from glm_universal.runtime.toolbox import run_tool; print(run_tool('tool tie-forward present-electroneg-largest').text)"
PYTHONPATH=src python3 src/GLM.py -q "run tie-forward present-electroneg-largest"
PYTHONPATH=src python3 -m pytest -q src/glm_universal/tests/test_tie_forward.py
```
