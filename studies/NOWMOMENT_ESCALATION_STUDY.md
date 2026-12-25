# History recorded in the now v4 — the 32D and 48D escalation read exactly

## Tier 0 — the coarse read

**Question.** Does Phase 2 of `HISTORY_RECORDED_NOW_V4_STUDY` resolve the `octad_pair_hole` deep-hole superposition by escalating to the 32-dimensional Barnes-Wall lattice or the 48-dimensional ternary lattice, and do the code and minimum-distance claims behind that answer hold?

**Verdict.** **The item's Phase 2 escalation does not hold, while the exact lattices it names do.** The canonical `octad_pair_hole` is equidistant from two Leech octad vertices at raw squared distance 16 each (`separation² = 64`), and its displayed coordinate opening matches the item's own. The zero-padded 24D carrier is refused by the 32D Barnes-Wall lattice at the coarse resolution (`x mod 2` is not an outer codeword), as the item admits for the carrier. But the code the item names is misidentified: in the tree `QR(47)` is the **binary** `[48,24,12]` code, whose Construction A lattice has minimum **2**, while the package's 48D **ternary** lattice uses the Pless symmetry code `C(23)` `[48,24,15]`, whose even sublattice and extremal neighbour `N2` have minimum **6**. The item supplies no map or embedding from the 24D carrier to 48D; zero-padding the center or either octad puts no vector in either code, and the exact distances stay equal at 16/16. A stronger code minimum distance alone does not break an equidistant tie. The exact 32D/48D lattice facts and the audit are reachable through `tool nowmoment escalation`. Marks E1, E2, E5, E7 and E8 are met; E3, E4 and E6 are missed, and the missed marks are the finding.

**Deciding figure.** Marks E1, E2, E5, E7 and E8 met, E3, E4 and E6 missed: raw deep-hole distances 16/16 and separation 64; zero-padded Barnes-Wall address `None` at coarse resolution with a known point accepted; binary `QR(47)` `[48,24,12]` with Construction A minimum 2 against ternary Pless `C(23)` `[48,24,15]`, even sublattice and `N2` minimum 6, `A_48 = 96`; 48D distances still 16/16 and no padded vector in either code; no lift map supplied; 10 tests pass.

**Recomputed by.** `glm_universal.reasoning.nowmoment_escalation.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

*Created 20 December 2026 by the intake round of Phase 413 (directives D13 and D22): the pre-registration of the Phase 2 audit of `HISTORY_RECORDED_NOW_V4_STUDY`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one intake study. The supplied item [`HISTORY_RECORDED_NOW_V4_STUDY.md`](../source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md) is at *study drafted* in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml).

Three parts of the item are already taken: [`NOW_RECEIPT_STUDY.md`](NOW_RECEIPT_STUDY.md) settled the receipt and differential-tax claims, [`NOWMOMENT_V4_STUDY.md`](NOWMOMENT_V4_STUDY.md) audited Phase 1's rule against its own table, and [`NOWMOMENT_V4_PARTS_STUDY.md`](NOWMOMENT_V4_PARTS_STUDY.md) re-implemented Phase 3's four-node network and Phase 5's zero-storage rollback. Two open parts remain in the record: Phase 1's query-loop wiring (no code is supplied) and Phase 2's 32D/48D escalation. This round takes **Phase 2**, the remaining claim that has exact material to test.

The package already carries the exact 32D and 48D lattices: `substrate/lattice32.py` (Barnes-Wall by Construction D over `RM(1,5) < RM(3,5)`) and `substrate/lattice48.py` (the binary `QR(47)` route, the ternary Pless symmetry code `C(23)` route, and the extremal 48D neighbour `N2`). The deep-hole state is the exact midpoint built by `reasoning/deep_holes.py` as `octad_pair_hole()`.

## 1. What the item offers, and what is taken

**The item claims (Phase 2, §§4.2–4.5):**

* the Leech deep hole `octad_pair_hole` has two nearest octads at raw distance² 16 each (separation² 64), both at Construction C with sum mod 8 zero, and this tie is not broken at 24 dimensions;
* the zero-padded carrier is not a 32D Barnes-Wall lattice point, so the 32D escalation fails as tested;
* the 48D ternary lattice "uses the extended quadratic residue code `QR(47)` with minimum weight 12", and this stronger minimum distance, against the Leech minimum 4, distinguishes the two octads and breaks the tie without requiring the carrier to be a lattice point;
* therefore higher-lattice escalation resolves the deep-hole superposition at Level 2 (mask plus state), without Level 3 (the full trajectory).

**What is taken this round** is an exact audit of those claims, reading the package's own exact constructions and the item's words:

* the canonical `octad_pair_hole()` state: the two octad vertices, their Leech membership, the exact midpoint, the raw squared distances and separation, and the coordinate weights;
* whether the zero-padded 24-coordinate carrier is a point of the 32D Barnes-Wall lattice, with the exact first failed resolution named and a known-point control;
* the exact code facts: what `QR(47)` is in the tree (field, parameters, minimum weight), what code the 48D ternary route actually uses, and the exact minimum of the extremal 48D neighbour;
* whether the item supplies a map or embedding from the 24D carrier and the two octads into 48 dimensions, and whether natural zero-padding supplies one: direct code-membership tests for the two octad supports and the center support in the 48D codes, and exact distances before and after zero-padding;
* whether the inference "a stronger code minimum distance breaks the tie" follows without such a map, and an exact verdict on Phase 2;
* the verified exact 32D/48D lattice facts, made reachable through `tool nowmoment escalation` and `tools nowmoment-escalation` even though the item's tie-breaking claim fails.

**What works and what does not.** The audit separates the two. The exact ternary 48D lattice and the 32D Barnes-Wall lattice are real and exact in the package. The specific claim that they resolve the deep-hole superposition is tested against them, not assumed.

**Left open (not taken):** a sub-lattice embedding of the 24D Leech carrier into 32D Barnes-Wall (the item itself leaves it for future work); Phase 1's query-loop wiring; any Lean build; any held check; any supplied-item edit.

## 2. The questions

* **Q1.** What is the exact canonical `octad_pair_hole` state: the two vertices, the center, their raw squared distance and separation, and the coordinate supports?
* **Q2.** Is the zero-padded 24-coordinate center a point of the 32D Barnes-Wall lattice? If not, which resolution refuses it, and does a known BW point pass the same test?
* **Q3.** What are the exact code facts: is the extended `QR(47)` code binary or ternary, what are its parameters and minimum weight, and which code does the package's 48D ternary lattice use?
* **Q4.** Does a zero-padded 48D lift map the two octads or the center to codewords of the named codes, and what happens to the two distances to the center under zero-padding?
* **Q5.** Does a stronger code minimum distance alone break an equidistant tie when no embedding or resolution map is supplied?
* **Q6.** What works: can the exact 32D/48D lattice facts and the audit be reached by a tool and an English question, with focused tests, exact arithmetic, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **E1** | the canonical deep hole | `octad_pair_hole()` gives two distinct octad vertices that are Leech points, each at raw squared distance 16 from their midpoint (`separation² = 64`), with 16 ones and 8 zeros in the center; the item's displayed opening is consistent with a 0/1 midpoint | met |
| **E2** | the 32D zero-padded carrier is refused | `lattice32.address` on the center plus 8 zeros returns `None`, `resolution_sieve` names the first failed resolution, and a known BW point `(4, 0, ..., 0)` is accepted by the same test | met |
| **E3** | the item's `QR(47)` code statement | the 48D ternary lattice uses extended `QR(47)` with minimum weight 12; **missed** if `QR(47)` in the tree is binary with minimum 12 and the ternary 48D code is another code with minimum 15 | missed |
| **E4** | a stronger minimum distance breaks the tie without a map | the item supplies a map or embedding to 48D that puts the two octads at unequal distance from the lifted center, or zero-padded nonzero vectors lie in the ternary code; **missed** otherwise | missed |
| **E5** | the exact 48D lattice works | `lattice48` reports the ternary Pless `C(23)` code self-dual with minimum 15, the even sublattice minimum 6, the extremal neighbour `N2` minimum 6, and the full-weight census 96 with `A_48 = 96` | met |
| **E6** | higher-lattice escalation resolves the deep-hole superposition at Level 2 | E4 holds and a tie-breaking result is established; **missed** when no map is supplied, zero-padding fails and the exact distances remain equal | missed |
| **E7** | reachability and exactness | `reasoning/nowmoment_escalation.py`, `tool nowmoment escalation` with English routes and `tools nowmoment-escalation` answer with the marks first; the module has no float site; 10 focused tests pass | met |
| **E8** | integrity and record | the supplied item bytes are unchanged, no held check ran, no Lean file was written and no Lean verification is claimed; `INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README record the answer; the item stays at *study drafted* | met |

A missed mark is the finding, not a fault of the line. E3, E4 and E6 may miss; the audit reports them as the item's findings.

## 4. Controls

* **Known-point controls.** In 32D, `(4, 0, ..., 0)` must pass `lattice32.address`, while the zero-padded center must fail and `resolution_sieve` must name the first failed level. In 48D, the zero vector must be in `C(23)` while the zero-padded center and both zero-padded octads must fail.
* **Code-field control.** Swapping binary and ternary in the item's statement must be detected: binary `QR(47)` has minimum 12 but its Construction A has minimum 2; ternary `C(23)` has minimum 15 and its extremal neighbour has minimum 6.
* **Tie-preservation control.** The raw squared distances from the center to the two octads are equal in 24D; padding the center, left and right with the same number of zeros leaves both raw squared distances equal to 16. An exact unequal distance input must flip the tie test, so the test can tell a tie from a decision.
* **Membership control.** In `C(23)` both halves are information sets, so any vector `(a, 0)` with `a != 0` is not in the code; the same test on `(0, a)` is also not in the code. In binary `QR(47)`, a weight-8 octad indicator padded with zeros is not a codeword.
* **Perturbations.** Three perturbations are refused: a swapped code field, a changed minimum weight, and a one-unit change to one of the two distances from the center.

## 5. Lean obligations

No Lean file is written this round. The existing `HigherLattices.lean` already carries the 32D minimum and evenness theorems and the 48D even-sublattice minimum theorem; this round's claims are exact finite computations in integer and rational arithmetic, verified by execution. No Lean verification is claimed; `lake build` remains the owner's task.

## 6. What this round does not do

* It does not run `lake build`, a held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement.
* It does not edit, rename or date anything under `source_material/`, and creates no `__pycache__` there.
* It does not import a supplied Python module from `source_material/`; it reads the item's words as prose and reads only the package's own modules.
* It does not claim a 24D-to-32D sub-lattice embedding, does not claim a tie broken at Level 2, and does not claim that the item's Phase 2 works when it does not.

## 7. Files

* `source_material/ToDo/HISTORY_RECORDED_NOW_V4_STUDY.md` — the supplied item, read only (bytes unchanged).
* `studies/NOWMOMENT_ESCALATION_STUDY.md` — this study; `studies/NOWMOMENT_ESCALATION_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/nowmoment_escalation.py` — the exact escalation audit and its marks.
* `src/glm_universal/runtime/toolbox.py` — `tool nowmoment escalation` and its English routes.
* `src/glm_universal/tools.py` — `tools nowmoment-escalation`.
* `src/glm_universal/constants.py` — the constant `HISTORY_RECORDED_NOW_V4_ITEM`.
* `src/glm_universal/tests/test_nowmoment_escalation.py` — the focused tests; `src/glm_universal/tests/README.md` — its row; `src/glm_universal/tests/test_connected_machine.py` — its tool-module set gains `nowmoment_escalation`.
* `source_material/INTAKE.yaml` — the `HISTORY_RECORDED_NOW_V4_STUDY` record: the `glm_use` pass, the Phase 2 part closed, evidence and next step.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

### 8.1 The canonical deep hole

`deep_holes.octad_pair_hole()` returns the midpoint of two orthogonal octad vectors of a MOG trio. Both vertices are Leech points (`left_in_leech = True`, `right_in_leech = True`), each has support weight 8 (coordinates `2` on its octad, `0` elsewhere), and the center has 16 ones and 8 zeros. Its raw squared distance is 16 to each vertex and the raw squared separation of the two vertices is 64. The first ten coordinates of the canonical center, left and right are `(1,1,1,1,1,1,1,1,0,1)`, `(2,2,2,0,2,2,2,0,0,0)` and `(0,0,0,2,0,0,0,2,0,2)`; this matches the item's displayed opening. The tie is exact in 24D.

### 8.2 The 32D Barnes-Wall refusal

Appending eight zeros to the center gives a 32-coordinate vector of norm² 16. `lattice32.address` returns `None`: `resolution_sieve` reports `coarse_ok = False`, `middle_ok = True`, and the first failure `coarse (x mod 2 is not an outer codeword)`. The known BW point `(4, 0, ..., 0)` passes the same address test. Zero-padded left and right octad vertices are also refused. The item admits that the zero-padded carrier is not a 32D lattice point. The item's honest note on the 32D run holds; no 24D-to-32D sub-lattice embedding is supplied or claimed.

### 8.3 The 48D code facts

| property | binary route | ternary route |
|---|---|---|
| code in the package | extended quadratic residue code `QR(47)` | Pless symmetry code `C(23)` |
| field | binary (F₂) | ternary (F₃) |
| parameters | `[48,24,12]` | `[48,24,15]` |
| self-dual / doubly even or weights divisible by 3 | self-dual, doubly even | self-dual, all weights divisible by 3 |
| Construction A minimum | **2** (contains `2 e_i`) | 3 (odd) |
| even sublattice minimum | — | **6** |
| extremal neighbour `N2` minimum | — | **6** |
| `A_48` and full-weight census | — | 96, and 96 of 96 have an even number of twos |

The item's statement that the 48D ternary lattice uses `QR(47)` with minimum weight 12 is misidentified: it conflates the binary `QR(47)` route, whose Construction A stops at minimum 2, with the ternary `C(23)` route, whose minimum weight is 15 and whose extremal neighbour reaches minimum 6. That is mark E3 missed.

### 8.4 The tie and the missing map

The item supplies no embedding or lift rule from the 24D carrier to 32D or 48D. Zero-padding the center, left and right gives ternary weights 16, 8 and 8 and binary weights 16, 8 and 8. None of the three padded vectors lies in either code: none lies in `C(23)` and none in binary `QR(47)`. Both halves of `C(23)` are information sets: no nonzero vector `(a, 0)` or `(0, a)` lies in the code, which the audit checks on the three vectors and `e_0`. Padding both sides with zeros is an isometry: the raw squared distances in 48D remain 16/16, so the tie stays a tie. The item's inference from the code minimum distance to a broken tie does not follow. That is mark E4 missed, and the Phase 2 resolution claim is mark E6 missed.

### 8.5 What works

The exact 48D ternary lattice works: `C(23)` is self-dual with both halves information sets, minimum weight 15 from the exact weight enumerator, even sublattice minimum 6, and `N2 = L0 + Z(3 e_0 + h)` is extremal with minimum 6 and `A_48 = 96` with 96 even-twos full-weight codewords. The 32D Barnes-Wall lattice works as an exact lattice with its known-point address accepted. Both and the full audit are reachable through one tool line.

### 8.6 Delivery, checks and boundaries

`reasoning/nowmoment_escalation.py` declares marks E1–E6 before its figures, has no float site, and returns JSON-serialisable exact data. `tool nowmoment escalation` answers with the three English routes `show the nowmoment escalation`, `does the 48d lattice break the deep hole tie` and `what are the 32d and 48d lattices`; all three reach the toolbox through `.venv/bin/python src/GLM.py -q` with exit 0. `tools nowmoment-escalation` and its `--json` form exit 0, and the marks print first. `test_nowmoment_escalation.py` has 10 tests; it and the existing ladder, v4-parts and idle-parts tests pass (51 passed). The supplied item's bytes are unchanged (22,972 bytes, SHA-256 `00ab6519…1219de`). No held check ran; no stored measurement was retaken; no Lean file was written and no Lean verification is claimed. The item stays at *study drafted*: Phase 1's query-loop wiring remains open because the item supplies no code for it, and the owner's Lean build remains outstanding.
