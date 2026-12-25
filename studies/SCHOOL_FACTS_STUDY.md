# school facts — the four register facts the forty asked for

## Tier 0 — the coarse read

**Question.** Four of the owner's forty school questions were refused as one
register fact away: water's chemical symbol, the pH of pure water, the SI unit
of force, and the particle that sets an element's atomic number.  What does
supplying those four facts through intake give the machine, and which of the
forty questions move?

**Verdict.** Four rows answer the four questions on the ordinary path, and two
of the four were **already held** by the tree — water is in the molecule
register and force is `measured_in` newton in the semantic lexicon — so those
two rows are read and not copied.  When measured, 19 of the forty answered as
supplied and 20 as the machine reads them, 0 wrong in either pass, and the four
cases were the only ones that moved.  Phases 305–310 added school forms to the
same forty: the current `tool school` reports 25 answered as supplied and 26 as
read, 0 wrong, 12 of 12 marks on `SCHOOL_FORTY_STUDY`; the four facts of this
item are still answered.

**Deciding figure.** 40 cases: 15 answered before the supply and 19 after, 16
and 20 as read, 0 confidently wrong in either pass, 4 rows of which 2 read a
register the tree already kept, and 4 of 4 marks I1–I4 hold.

**Recomputed by.** `glm_universal.evaluation.school_forty.school_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict
and the figure above are grounded in the body below, and
`glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 11 December 2026 (the school round's second target: the four register
facts, supplied through intake as `school_facts`).*

**Status: current.** One register, four rows, one frame, and a measured gain on
the forty.

*Directive D22 is the reason this exists as an item at all: the four facts are
read from the answer key of the supplied forty, and they enter the tree as a
registered item rather than as a hand edit of a register.*

## 0. What this document is

The record of one supply.  The item is
[`source_material/done/school_facts.txt`](../source_material/done/school_facts.txt)
(kind: data); its record is `school_facts` in
[`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml).

The supply was **read before it was written**, and the reading changed it.  Two
of the four facts were already in the tree:

* `data_objects.molecules.MOLECULES` holds `("water", "H2O")` — the water row
  the first round said would have to be added is there, and always was;
* `data_objects.semantic_lexicon` states `force` `measured_in` `newton` — the
  unit row the first round asked for is a relation the tree keeps.

Those two are **read** from their registers: the value exists once (D21) and
is not copied into this module.
The other two are supplied: pure water's pH is 7 at 25 degrees Celsius, and
the proton is the particle that sets an element's atomic number.

So this round corrects the previous declaration as well as filling it.  The
first round said "4 one fact away".  The true figure was 4 one fact away *of
which 2 were a reading fault*: the fact was held and no frame read it.  The
correction is kept here, not dropped.

**Last altered 11 December 2026** (the measurement: 19 answered as supplied and
20 as read, 0 wrong, 10 of 10 marks on the forty).

**Last altered 17 December 2026** (Phase 320: the four measured marks I1–I4
are tabulated as met in the manifest, the criterion and result are stated, and
the item is completed through the intake ladder and filed in
`source_material/done/school_facts.txt`).

## 1. What the item offers, and what is taken

The item offers four statements, each with the answer key entry it comes from.
All four are taken; nothing is left.

| fact | value | where the value lives |
|---|---|---|
| the chemical symbol for water | `H2O` | read from `data_objects.molecules.MOLECULES` |
| the pH of pure water | `7`, at 25 degrees Celsius | supplied here, with its condition |
| the SI unit of force | `newton` | read from `data_objects.semantic_lexicon` (`force` `measured_in` `newton`) |
| the particle that sets an element's atomic number | `proton` | supplied here |

The two supplied rows carry their source in the row, and the two read rows carry
the module they read.  A row that read a register and also held a copy of the
value would be two definitions of one fact, so a test asserts that the two read
rows hold no value of their own.

## 2. The questions

* **Q1.** Do the four questions answer on the ordinary path, `GLM.py -q`, with
  no set and no tool?
* **Q2.** Does a subject the rows do not hold refuse, and name the subject?
* **Q3.** Does the supply move any case of the forty other than the four, and
  does any case answer wrongly afterwards?

## 3. The marks, declared before the measurement

The module and the frame were written before this section, and that is recorded
rather than hidden: the four facts were read from the answer key first, the
reading was written, and the marks below were fixed before the second run of
`tool school` that measures them.  The first run of the forty with the facts in
place is the measurement; there was no pass before it.

| mark | says | met when |
|---|---|---|
| **I1** | the item's named tests pass | `tests/test_science_facts.py` and `tests/test_school_forty.py` pass, recorded by `intake retest` |
| **I2** | the Lean obligations | no Lean file is written for this item and none is claimed: the four facts are declared strings and a register read, and Lean is not installed here |
| **I3** | the help it gives | of the forty, at least the four cases answer as supplied, no case answers wrongly, and no case that answered before stops answering |
| **I4** | no regression | the touched test files pass, and the planner's stored measurement moves in its digest and its frame count only |

The study fails as a whole if any mark fails.

## 4. Controls

* **Before.** The same forty questions through the same path, before the supply:
  15 answered as supplied and 16 as read, 0 wrong (`studies/SCHOOL_FORTY_STUDY.md`
  §4, run 6).  The gain is measured against that run, not against a claim.
* **A subject no row holds.** `what is the chemical symbol for mercury` refuses,
  and the refusal names mercury and says one register row would supply it.
* **A condition the row does not hold.** `what is the pH of pure water at 40
  degrees Celsius` refuses, naming both the row's condition and the question's.
* **A question the shapes do not read.** `what is the speed of light` reads as
  nothing and falls through to the rest of the planner, so the supply cannot
  answer a question it does not cover.

## 5. Lean obligations

None taken.  The four facts are a declared string and a read register value;
there is no finite claim in this item to state, and nothing here is Lean
verified.  The wider Lean debt of the school rounds stays on `STATUS.md` §2.3.

## 6. What this round does not do

* It does not supply the seven operations or the fourteen walls; they stay named
  in [`SCHOOL_FORTY_STUDY.md`](SCHOOL_FORTY_STUDY.md) §3 and in `WORK.yaml`.
* It does not model the pH scale.  One row holds one value at one condition, and
  a question at another condition refuses.
* It does not make the aquifer of facts general: four shapes, four rows, and a
  subject outside them refuses rather than guessing.

## 7. Files

* The item, `source_material/done/school_facts.txt` (filed here on absorption, 17 December 2026).
* The register and its reading:
  [`reasoning/science_facts.py`](../src/glm_universal/reasoning/science_facts.py).
* The frame: `frame_science_fact` in
  [`runtime/semantic_plan.py`](../src/glm_universal/runtime/semantic_plan.py).
* The tests:
  [`tests/test_science_facts.py`](../src/glm_universal/tests/test_science_facts.py).
* The forty, re-measured:
  [`evaluation/school_forty.py`](../src/glm_universal/evaluation/school_forty.py).

## 8. The measurement

`tool school` asks the forty twice; the run after the supply:

```
forty       40 cases: 19 right, 21 refused, 0 wrong -- answers gained 19/40
what a refusal needs: operation 26, fact 0, wall 14
read as the machine reads it: 20 right, 20 refused, 0 wrong -- answers gained 20/40
moved by the reading: school-20
```

| key | before | after | answer |
|---|---|---|---|
| `school-01` | refused, one fact away | right | `H2O`, read from the molecule register |
| `school-05` | refused, one fact away | right | `7`, at 25 degrees Celsius |
| `school-11` | refused, one fact away | right | `newton`, read from the semantic lexicon |
| `school-15` | refused, one fact away | right | `proton`, supplied |

| mark | declared | result |
|---|---|---|
| **I1** | the named tests pass | met: pass, 19 and 25 tests |
| **I2** | no Lean claimed | met: none written, none claimed |
| **I3** | the four answer, none wrong, none lost | met: 19 of 40 against 15, 0 wrong, nothing lost |
| **I4** | no regression | met: pass |

All 4 of 4 marks hold.

**Later rounds.** Phases 305–310 added school forms to the same forty: the
current `tool school` reports 25 answered as supplied and 26 as read, 0 wrong,
12 of 12 marks on `SCHOOL_FORTY_STUDY`.  The four facts of this item are still
answered, and the four cases above stay the cases this supply moved.

The four cases are the only ones that move, and no case answers wrongly in
either pass.  The
refusal census drops from 22 operations and 4 facts to 26 operations and 0
facts, because the four cases that were a fact away are now counted with the
cases that need an operation — they are answered, and the need they carried is
gone.

Nothing else moved.  The planner's stored measurement was re-taken after the
new frame: its frame count goes from 21 to 22 and its digest changes, and the
probe, the held-out sets and the stress set answer exactly as they did.

**One more correction.** The forty are asked faster than before — 23 seconds
against 39 — because four questions no longer walk the whole refusal path
before refusing.  That is a side effect, recorded because it is a measurement
and not because it was sought.
