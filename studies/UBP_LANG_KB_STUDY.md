# ubp lang kb combined v4 — intake study (draft)

## Tier 0 — the coarse read

**Question.** Does the supplied lexicon — the combined table and the system table it folds with — give the GLM a usable tagged concept vocabulary, and does its exact grade measure the concept or only count the vector's bits?

**Verdict.** **The fold is taken; the measure is not.** `reasoning/ubp_lexicon.py` takes the two tables as one: **1,838 entries**, **1,792 distinct ids**, **1,838 distinct addresses**, with **45 ids appearing more than once** (44 in the combined table, one in the system table), each kept with the rows that carry it. One exception is recorded: `LAW_GRAVITY_RESONANCE_001` has an **empty vector**, not 24 bits, so the grade is not a popcount of 24 bits. 12 tests pass. Whether the grade is a measure is the question left, and it is declared in the marks.

**Deciding figure.** **The count of entries whose exact grade equals `popcount / 24`**, against the same count when the grades are paired with the vectors of *other* entries. If the grade is a popcount in disguise, the first count is every entry and the second falls away; if the two counts agree, the grade says something the bits do not. No float is needed for either count (D7). Not taken.

**Recomputed by.** `glm_universal.reasoning.ubp_lexicon.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 9 December 2026 by `python3 -m glm_universal.intake scaffold ubp_lang_kb_combined_v4` (directive D22). Every passage still marked as to be written is filled in, and the marks of §3 fixed, before any code of the round exists; the intake's measured gate refuses the study while any is left. Last altered 9 December 2026: Tier 0 and §1 filled from the fold — 1,838 entries, 45 repeated ids kept, one entry with an empty vector — with the deciding figure declared and not taken. Last altered the same day: §8 written from the measurement — the declared figure returned 0 against 0 and is recorded as a failed instrument, the second figure (Kendall's rank agreement) found 0 concordant pairs of 1,686,366, and the grade is a decreasing function of the popcount, so I3 is met with the answer *the grade counts the bits*. Last altered 10 December 2026: the tier-0 verdict reworded to the body's own words, and the recomputed-by cell made a name that resolves.*

## 0. What this document is

A **pre-registration** for the intake of one supplied item. Not yet measured: this is a draft pre-registration written at intake. No mark has been taken, and no module of the round exists.

The item is [`source_material/ToDo/ubp_lang_kb_combined_v4.json`](../source_material/ToDo/ubp_lang_kb_combined_v4.json) (kind: data); its record is `ubp_lang_kb_combined_v4` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml), where it stands at *triaged*.

## 1. What the item offers, and what is taken from it

A combined UBP lexicon in one eight-field table: 1,086 entries, 1,041 distinct ids (44 ids appear twice, with a different text and grade each), each entry a labelled lexicon string, 605 free tags, a 24-bit binary vector, an exact rational NRCI grade, that grade again as a six-decimal float, an exact rational tax ratio and a tiling over 24 cells. 842 entries are a `[Word: X]` vocabulary with a one-sentence definition (complexity, difference, alpha, acidity, ...); the other 244 are operators and records. The tags are families rather than measurement labels: TOPOLOGICAL_V8 on all 1,086, HARDENED and SOP_002 on 1,074, LANGUAGE on 855, I_Complexity on 626, OPERATOR on 220, VOCABULARY and LINGUISTIC on 87, then the M_*/I_* and domain tags on a few dozen each. What it offers the GLM is a tagged concept vocabulary over the Golay code ambient space; what it does not offer is a measure -- see evidence.

**This round takes the fold and its census, and only them.**

The two tables share the same eight fields and **no address**: 752 entries on the system side, 1,086 on the language side, 1,838 together. `reasoning/ubp_lexicon.py` reads both, keeps the grade and the tax ratio as exact rationals from the strings the item supplies, refuses to read the float copy of the grade, and reports the census. It does **not** merge the 45 ids that appear twice: a fold that picked one would hide the thing the study has to look at, because in 44 of those cases the two rows disagree on the text and on the grade.

The census the round can now state:

| figure | value |
|---|---|
| entries | 1,838 |
| distinct ids | 1,792 |
| distinct addresses | 1,838 |
| ids appearing more than once | 45 (44 combined, 1 system: `LAW_BOND_TAXONOMY_001`) |
| entries without a 24-bit vector | 1: `LAW_GRAVITY_RESONANCE_001`, an empty vector |

**What is left:** the measure (I3 below), and any Lean claim. The item offers a tagged vocabulary, not a measure, and the round says so before it looks at the grades.

## 2. The questions

* **Q1.** Do the item's own tests pass where it stands?
* **Q2.** Are its finite and arithmetical claims proved in Lean (§5)?
* **Q3.** Does taking it into the GLM help, on a figure measured against the GLM without it?
* TO WRITE: the item's own questions.

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| I1 | the item's named tests | every named test passes (`intake advance ubp_lang_kb_combined_v4 tested`) |
| I2 | the Lean obligations of §5 | every file is in the build, imported by `AxiomAuditAll.lean`, and the build record of `scripts/rebuild_lean.sh` (a passing `lake build`) matches it and every file it imports |
| I3 | the help it gives | **the figure:** the count of entries whose exact grade equals `popcount / 24`, against the same count with the grades paired to other entries' vectors. **Met when the question is answered**, whichever way it comes out; **met 9 December 2026, and the answer is that the grade counts the bits**: both counts were `0` (the instrument could not discriminate), so a second figure was declared — Kendall's rank agreement — and it found **0 concordant pairs in 1,686,366**, tau `−708800/843183`, against `−30101/76653` on the control, with the grade a decreasing function of the popcount from 1.0000 at 0 bits to 0.5167 at 24. See §8 |
| I4 | no regression | the package's tests pass after absorption |

## 4. Controls

TO WRITE: the GLM without the item, on the same frozen inputs; a shuffled or ablated variant of the item where one makes sense.

## 5. Lean obligations

TO WRITE: the finite claims a Lean file must prove before absorption.

## 6. What this round does not do

TO WRITE.

## 7. Files

* The item, `source_material/ToDo/ubp_lang_kb_combined_v4.json`:
  * `ubp_lang_kb_combined_v4.json`
* The intake record: `source_material/INTAKE.yaml`, id `ubp_lang_kb_combined_v4`.

## 8. The measurement

Taken 9 December 2026 on the fold: 1,838 entries, of which 1,837 carry a 24-bit vector. The one that does not, `LAW_GRAVITY_RESONANCE_001`, is left out of every figure below and counted out.

### The declared figure could not discriminate

The study declared the count of entries whose exact grade equals `popcount / 24`, against the same count on a shuffled pairing. Both counts are **0**. No grade is a share of 24 — each is a ratio of two integers of ninety digits or more — so an equality against a small fraction matches nothing, and `0` against `0` settles nothing. The instrument is recorded as failed. The second figure was declared because of that, not because the first was unfavourable, and the study says so here rather than quietly replacing it.

### The second figure, declared after the first failed

Kendall's rank agreement between the exact grade and the popcount, over 1,837 entries and 1,686,366 pairs:

| pairing | concordant | discordant | ties | tau |
|---|---:|---:|---:|---|
| grade against its own vector | **0** | 1,417,600 | 268,766 | **−708800/843183** ≈ −0.8406 |
| grade against the vector half the table away | 817,997 | 397,253 | 471,116 | +70124/281061 ≈ +0.2495 |

**Not one pair is concordant.** Wherever two entries differ in both grade and popcount, the one with more set bits has the lower grade, without exception. The control pairs each grade with the vector of the entry **half the table away**: it is weak and of the **opposite sign** (+0.25, 817,997 concordant pairs), so the ordering is in the data and not in the counting. A pairing of neighbours was rejected as a control because it would keep most of the relation by accident.

The count is by **value**, not by pair: grades and popcounts take 20 and 17 distinct values, so 340 (bits, grade) cells give the same counts as the 1,686,366 pairs, with integers only, in a fifth of a second.

### The grade is a function of the bits

Grouping by popcount: 17 distinct popcounts, 14 carry exactly one grade, and the three that carry two (8, 12 and 16 bits) differ only in the last digits.

| bits | 0 | 3 | 6 | 9 | 12 | 16 | 20 | 24 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| grade | 1.0000 | 0.8953 | 0.8105 | 0.7404 | 0.6814 | 0.6160 | 0.5620 | 0.5167 |

### The answer

**The grade does not measure the concept: it counts the vector's set bits, in reverse.** An entry with no set bits grades 1.0; a full one grades 0.52. A quantity that one integer reproduces is not a measure of meaning — it is that integer in another dress. Any later use of the grade must be as a popcount with a sign, and not as a score.

**What this does not say.** The vocabulary itself may still be useful — 1,838 tagged entries over the Golay ambient space — and nothing here tests that. What is settled is the grade alone.

## 9. The line that reaches it (13 December 2026)

**Question.** The fold was measured and nothing reached it: no tool line and no
query kind named `reasoning/ubp_lexicon.py`.

**What was added.** `tool ubp-lexicon`. It prints four marks, declared in the
module before it reads the table (D13), then the census, the study's figure and
the rank agreement, then `marks met N/M`.

| mark | the statement | the reading |
|---|---|---|
| U1 | the two tables fold to 1,838 entries at 1,838 distinct addresses, nothing merged | met |
| U2 | every grade is an exact rational in [0, 1], and the float copy is not read | met: 1,837 grades, `nrci_val` absent from `Entry` |
| U3 | the declared equality count tells the tables apart from the shuffled count | **missed**: 0 against 0, as §8 says |
| U4 | the grade falls as the popcount rises, and by more than the far-apart control | met: tau −708800/843183 against +70124/281061 |

**Measured.** `tool ubp-lexicon`: **3 of 4 marks met**, U3 missed, in 0.2 s.
`intake use ubp_lang_kb_combined_v4` and `intake use ubp_system_kb` ran the same
line and recorded a pass for both records, and each `reaches` now names it.

**What it gives the machine.** The two tables as one exact table the GLM can
count, with the study's own figure read live beside its control, so a later use
of the vocabulary sees the grade for the popcount it is.

### The question that reaches it (13 December 2026, Phase 247)

**The line.** The fold is now a tool of the runtime's toolbox, so a question
about it is routed to the module:

```bash
python3 src/GLM.py -q "read the ubp lexicon"
```

**Measured.** The command printed `SURFACE toolbox (phrased, after the planner
refused)` and the module's own answer -- 1,838 entries, 1,792 ids, tau
-708800/843183, marks 3/4 with U3 named -- in 1.5 s end to end.
`tool ubp lexicon` answers the same text directly. The opening is consulted
only after every other surface has refused, so no answer moved.

*Last altered 13 December 2026 (Phase 247: the question that reaches it; marks
unchanged at 3/4).*
