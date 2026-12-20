# History recorded in the now v4 — the 32D and 48D escalation read exactly

## Tier 0 — the coarse read

**Question.** Does Phase 2 of `HISTORY_RECORDED_NOW_V4_STUDY` resolve the `octad_pair_hole` deep-hole superposition by escalating to the 32-dimensional Barnes-Wall lattice or the 48-dimensional ternary lattice, and do the code and minimum-distance claims behind that answer hold?

**Verdict.** Not yet measured; pre-registered.

**Deciding figure.** Pre-registered before any module of the round exists; the exact audit figures follow in §8.

**Recomputed by.** `glm_universal.reasoning.nowmoment_escalation.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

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
| **E1** | the canonical deep hole | `octad_pair_hole()` gives two distinct octad vertices that are Leech points, each at raw squared distance 16 from their midpoint (`separation² = 64`), with 16 ones and 8 zeros in the center; the item's displayed opening is consistent with a 0/1 midpoint | to record |
| **E2** | the 32D zero-padded carrier is refused | `lattice32.address` on the center plus 8 zeros returns `None`, `resolution_sieve` names the first failed resolution, and a known BW point `(4, 0, ..., 0)` is accepted by the same test | to record |
| **E3** | the item's `QR(47)` code statement | the 48D ternary lattice uses extended `QR(47)` with minimum weight 12; **missed** if `QR(47)` in the tree is binary with minimum 12 and the ternary 48D code is another code with minimum 15 | to record |
| **E4** | a stronger minimum distance breaks the tie without a map | the item supplies a map or embedding to 48D that puts the two octads at unequal distance from the lifted center, or zero-padded nonzero vectors lie in the ternary code; **missed** otherwise | to record |
| **E5** | the exact 48D lattice works | `lattice48` reports the ternary Pless `C(23)` code self-dual with minimum 15, the even sublattice minimum 6, the extremal neighbour `N2` minimum 6, and the full-weight census 96 with `A_48 = 96` | to record |
| **E6** | higher-lattice escalation resolves the deep-hole superposition at Level 2 | E4 holds and a tie-breaking result is established; **missed** when no map is supplied, zero-padding fails and the exact distances remain equal | to record |
| **E7** | reachability and exactness | `reasoning/nowmoment_escalation.py`, `tool nowmoment escalation` with English routes and `tools nowmoment-escalation` answer with the marks first; the module has no float site; 10 focused tests pass | to record |
| **E8** | integrity and record | the supplied item bytes are unchanged, no held check ran, no Lean file was written and no Lean verification is claimed; `INTAKE.yaml`, `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` and the tests README record the answer; the item stays at *study drafted* | to record |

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
* `src/glm_universal/tests/test_nowmoment_escalation.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `HISTORY_RECORDED_NOW_V4_STUDY` record: the `glm_use` pass, evidence and next step.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

The result is recorded after the audit and checks run. All eight marks E1–E8 are declared again in §3; §8 reports what works, what fails and what remains open.
