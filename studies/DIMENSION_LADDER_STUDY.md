# The dimension ladder, 1 to 24 — the record packing, its status, and what the dimension buys

## Tier 0 — the coarse read

**Question.** In each dimension from 1 to 24, which sphere packing is the record, is it proved optimal (among all packings, and among lattices), and how much denser is it than the integer grid — and can the package answer that exactly, with every stored value reproducing itself?

**Verdict.** The record is now a table of 24 rows whose exact invariants reproduce themselves: 18 determinant identities hold, the gain over the grid is exact on all 24, E8, BW16 and Λ₁₇ tie at `1/256` in centre density while the Leech lattice is 256× E8 in `δ²` (16× in `δ`), the record's centre density is *not* monotone (12 is denser than 13, and 11 ties 13), and the two questions the note is built to keep apart are kept apart: proved among packings is `(1, 2, 3, 8, 24)`, proved among lattices `(1..8, 24)`, so 19 dimensions have no proved packing and 15 no proved lattice. The 2D-to-3D step is verified rather than quoted: `D₃ = L × Z` both ways on an enumerated box, and the section ratio between the `(111)` and `(001)` layers is exactly `4/3`.

**Deciding figure.** 8 of 8 marks (I1 and M1–M7); `18/18` determinant identities, `24/24` gain identities, `171`/`1,201`/`8,403` bijection points both ways, `(111)/(001) = 4/3` with `3 · 4/3 = 4 = det D₃`, and 3 of 3 perturbation controls refused.

**Recomputed by.** `glm_universal.reasoning.dimension_ladder.ladder_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 5 December 2026 by `python3 -m glm_universal.intake scaffold dimension_ladder` (directive D22); filled in and measured the same day. The scaffold's marks (I1–I4) were written before any code of the round existed; the seven marks of §3 were written before the module did and the module was then written to them.*

*Last altered 17 December 2026 (Phase 324: the cross-link to the absorbed `squares_in_squares` item follows the move into `source_material/done/squares_in_squares`).*

## 0. What this document is

The study of the intake item [`source_material/done/dimension_ladder`](../source_material/done/dimension_ladder) (kind: concept note), whose record is `dimension_ladder` in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml) — absorbed and filed in `done/` on 5 December 2026, byte as supplied. This round is Phase 193. It takes the item's table and its bridge into the package as a measurement.

The question it answers is one the package could not answer before: it could say what the lattices in 24, 32 and 48 dimensions are ([`HIGHER_LATTICE_STUDY.md`](HIGHER_LATTICE_STUDY.md)) and what the constructed lattices in 24 dimensions hold, but nothing in it held the *record packing* per dimension, its status, or its gain over the grid.

## 1. What the item offers, and what is taken from it

The item is three documents and two scripts: `README.md` (the map, 1 to 24), `BRIDGE.md` (the plane-to-lattice step), `SQUARES.md` (a diagnosis of squares-in-squares), `rungs.py` (the table with its selftest) and `bridge.py` (the bijections, asserting as it prints).

**Taken:**

* the **24-row table** — the record's name, its centres per cell, its minimal squared norm, its Gram determinant where one is integral, and its exact centre density;
* the **gain over the grid** `g = δ · 2ⁿ`, which is the figure that carries across dimensions where the density does not;
* the **status split** — proved optimal among all packings, proved optimal among lattices, or best known — as booleans on the row, so the two questions cannot be run together by accident;
* the **bridge** `D₃ ≅ L × Z` and the axis step `Dₙ₊₁ ≅ Dₙ × Z`, verified by enumerating a box and both round trips;
* the **section ratio** `δ²(111)/δ²(001) = 4/3` and the cell accounting `det L · 4/3 = det D₃`.

The two questions the note is built to keep apart are kept apart in the table:
the packing column and the lattice column are filled independently, so a
dimension whose packing is open can still have a proved lattice.  The
2D-to-3D step is not quoted from the note — it is verified, on an enumerated
box, by the two round trips of `phi3`/`phi3_inv` and `psi`/`psi_inv`.  Every
row's invariants recompute themselves when asked (the determinant identities
from the centres, `mu` and `det`; the gain from the centre density), and the
centre density is not monotone: 12 is denser than 13, and 11
ties 13.

**Not taken:**

* the **published decimal strings**. They are a float transcription check on Cohn's table; the package forbids a float on any path that feeds a result (D7), and the row's exact `(centres, mu, det, delta²)` reproduces the value without one. The transcription itself is the item's own business and its `--selftest` still runs it;
* **`SQUARES.md`**. Its finding is a diagnosis of another project's table (that the bridge cannot bound an `L` there), not a measurement of this one; it is cited in [`squares_in_squares`](../source_material/done/squares_in_squares) and is not machinery;
* the **rows above 24** (BW₃₂, the 48-dimensional rung): already held, exactly, by [`higher_lattices.py`](../src/glm_universal/reasoning/higher_lattices.py), and this module cross-checks its E8 and Leech rows against that module rather than restating it.

## 2. The questions

* **Q1.** Do the item's own scripts still pass where the item stands?
* **Q2.** Does the stored table reproduce itself — does `delta²` come back from `(centres, mu, det)`, and the gain from `delta²`?
* **Q3.** Are the two questions the note separates actually separated in the data — the proved sets, the ties and the non-monotonicity?
* **Q4.** Is the bridge a bijection, in integer arithmetic, both ways?
* **Q5.** Does the package gain something it did not have — measured against what retrieval alone gives on the same question?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **I1** | the item's own tests | `item:rungs.py --selftest` and `item:bridge.py` both pass (`intake advance dimension_ladder tested`) |
| **M1** | the determinant identity | `delta² = centres² (mu/4)ⁿ / det` on every row that stores a determinant: 18 of 24 |
| **M2** | the gain identity, and the climb | `g² = delta² 4ⁿ` on 24 rows; `g² = 2⁸, 2²⁴, 2⁴⁸` at 8, 16, 24; the eight-rung span factors `2¹⁶` and `2²⁴` |
| **M3** | the ties and the non-monotonicity | `δ₈ = δ₁₆ = δ₁₇ = 1/256`; `δ²₂₄ = 256 · δ²₈` (16 in δ); `δ₁₁ = δ₁₃` and `δ₁₂ > δ₁₃` |
| **M4** | the two proved sets, and the gap | packing `(1,2,3,8,24)`, lattice `(1..8,24)`; 19 open for packings, 15 for lattices; 10 dimensions whose record is not `Λₙ` |
| **M5** | the section ratio and the cell accounting | `δ²(111)/δ²(001) = 4/3` and `det L · 4/3 = det D₃ = 4` |
| **M6** | the bijections | `D₃ ↔ L × Z`, `D₄ ↔ D₃ × Z`, `D₅ ↔ D₄ × Z` both ways on `[-3,3]ⁿ`: 171, 1,201 and 8,403 points |
| **M7** | the second computation and exactness | E8's and Leech's stored `δ²` equal `higher_lattices.centre_density(n, mu)²`; no float appears in the report |

**The acceptance criterion, declared with the marks.** The item is accepted
when all eight marks are met, each perturbation control of §4 is refused, and
the item's own two scripts pass unchanged; nothing shorter than that is a
measurement of the ladder.

I2 of the scaffold (Lean) is **not owed**: the note makes no new mathematical claim, its identities are arithmetic and are checked exactly in Python, and the round writes no Lean file. I4 (no regression) is the touched test files plus the package's own suite rows that read `reasoning/`.

## 4. Controls

**The three perturbations** (`dimension_ladder.perturbations()`), each a check that must refuse:

| control | what it breaks | the refusal it got |
|---|---|---|
| swap the 12 and 13 densities | the ties and the non-monotonicity | `rungs 11 and 13 must tie: 81/65536 vs 1/729` |
| mark dimension 9's packing proved | the proved set | `proved packings are (1, 2, 3, 8, 9, 24), not (1, 2, 3, 8, 24)` |
| give K₁₂ the determinant 727 | the determinant identity | `n=12: centres² (mu/4)ⁿ / det = 1/727, stored delta² = 1/729` |

**The corpus control (Q5).** The same question asked of `corpus.navigate` — which reads the study manifests and the document address book, and knows nothing of this module — returns **1 of 208 studies** (`GLM_ACADEMIC_PAPER`, matched on the words *record*, *packing*, *dimension* and *proved*, not on their content) and **no section**: the address book was stale at the time of asking, so the section half of the control was not taken and is recorded as not taken, not as zero. What the module adds is the 24 rows and the proved/open split, which retrieval does not hold anywhere.

## 5. Lean obligations

None. The item states no theorem it asks to have proved: every row is quoted from the literature, and every check of §3 is an arithmetic identity over stored integers and rationals. The claims the item *reports* (that the record is proved in 1, 2, 3, 8 and 24) are theorems of other people's papers, and this round neither re-proves them nor claims to. No Lean file is added and none is touched: the build's axiom audit imports nothing new.

## 6. What this round does not do

* it does not re-take the literature: the rows are the note's table, and the six rows above 17 carry no determinant, so nothing here can check their density further than the gain identity;
* it does not prove optimality anywhere, and the *proved* flag is a record of what the literature has proved;
* it does not import `SQUARES.md`'s diagnosis into the squares project, and it says nothing about any `L`;
* it does not wire a parser query kind: the module is reachable as `tools dimension-ladder` and as a study function, not as `report …`;
* it does not refresh the corpus address book, so the section half of the corpus control is owed to the round that runs `corpus --refresh`.

## 7. Files

* The item, `source_material/done/dimension_ladder` (byte as supplied, never edited; filed in `done/` on absorption): `README.md`, `BRIDGE.md`, `SQUARES.md`, `rungs.py`, `bridge.py`.
* `src/glm_universal/reasoning/dimension_ladder.py` — the table, the checks, the bridge, the controls.
* `src/glm_universal/tests/test_dimension_ladder.py` — 24 tests.
* `src/glm_universal/tools.py` — the `dimension-ladder` subcommand.
* `src/glm_universal/intake/` — the `lean-none` gate this item found missing: an
  item that owes no Lean file records `lean_not_owed` (`{study, why, date}`)
  and the two Lean stages pass as owed nothing.
* The intake record: `source_material/INTAKE.yaml`, id `dimension_ladder`.

## 8. Faculties

*Derivation*, made exact and made checkable: the table's numbers are now a
function of `(centres, mu, det)` in the package, so a wrong row is a failing
test rather than a stale quotation, and the ladder's *status* is data the GLM
can read — which of the 24 dimensions the literature has settled, and which
question (packings or lattices) each settlement answers. No query kind was
wired and no answer moved.

## 9. The measurement

```bash
PYTHONPATH=src python3 -m glm_universal.tools dimension-ladder          # the table and the verdicts
PYTHONPATH=src python3 -m glm_universal.tools dimension-ladder --json   # the same, machine-readable
PYTHONPATH=src python3 -m pytest src/glm_universal/tests/test_dimension_ladder.py -q
cd source_material/ToDo/dimension_ladder && python3 rungs.py --selftest && python3 bridge.py
```

Taken 5 December 2026, in this workspace:

```
determinant identities  18 rows
gain identities          24 rows; gain^2 = 256 / 16777216 / 281474976710656 at 8 / 16 / 24; spans 65536 and 16777216
ties                     E8 = BW16 = Lambda_17 = 1/256 in delta^2; Leech/E8 = 256 in delta^2 (16 in delta); delta^2 12 over 13 = 65536/59049
proved                   packing [1, 2, 3, 8, 24]; lattice [1, 2, 3, 4, 5, 6, 7, 8, 24]
open                     19 dimensions for packings, 15 for lattices; the record is not Lambda_n in [10, 11, 12, 13, 18, 19, 20, 21, 22, 23]
the bridge               densities {'L': '1/12', 'D2': '1/16', 'D3': '1/32', 'D4': '1/64', 'D5': '1/128'}; (111)/(001) = 4/3; 3 * 4/3 = 4
                         bijections on [-3, 3]: {'D3': 171, 'D4': 1201, 'D5': 8403}
control                  swap the 12 and 13 densities (the ties and the non-monotonicity): refused
control                  mark dimension 9's packing proved (the proved set): refused
control                  give K12 the determinant 727 (the determinant identity): refused
```

24 of 24 tests pass. The item's own scripts pass unchanged: `rungs.py --selftest` reports 18 determinant identities, 24 gains and 24 published densities; `bridge.py` asserts the five shells, the five determinants and the three bijections.

**What the ladder says, in one paragraph.** The chain that is real is lamination: `Λ₁ ⊂ Λ₂ ⊂ … ⊂ Λ₈` are the densest lattices of their dimensions and each is two layers of the one before, and the densest plane lattice is literally a slice of FCC — but the slice is the `(111)` plane, and the same lattice's `(001)` slice is the square lattice the hexagonal one beats by `2/√3 = 4/3` in `δ²`. The chain keeps running to 24, where `Λ₂₄` is the Leech lattice; from 9 on it stops being the answer to either question, and in 10, 11, 12 and 13 the record is not the laminated rung at all. The thing that grows across the ladder is the gain, not the density: the record's centre density falls from 12 to 13, and over the spans 8→16 and 16→24 the gain squared multiplies by exactly `2¹⁶` and `2²⁴`.
