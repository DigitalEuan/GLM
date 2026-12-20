# The dimension projection folder — the MacWilliams fixed point, read exactly

## Tier 0 — the coarse read

**Question.** Does folder `02/` of the supplied `catenary_hodge_package` item — the dimension projection work on the hexacode, the Golay code, the weight scaling and the MacWilliams identity — give the GLM an exact instrument, and do its claims hold on the tree's own Golay and hexacode substrate?

**Verdict.** Not measured yet: the folder is read and its claims are declared below; no module of this round exists, and the measurement writes the result after the code.

**Deciding figure.** Not measured yet; the six marks R1–R6 below fix it before any code of the round.

**Recomputed by.** `glm_universal.substrate.mog.macwilliams_report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 20 December 2026 by the intake round of Phase 404 (directive D22 and D23): the pre-registration of the D23 folder read of `catenary_hodge_package/02/`, written before any module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `catenary_hodge_package` is at *tested* in the intake ledger; its study [`CATENARY_HODGE_PACKAGE_STUDY.md`](CATENARY_HODGE_PACKAGE_STUDY.md) took the ghost-state census from folder `01/` in §9 and §10 and left the three folders of the item as `named` in its D23 register. This round reads one folder: `02/`, the dimension projection methods. It is a pre-registration written before the module of the round exists; §8 is written after the measurement.

The item is [`source_material/ToDo/catenary_hodge_package`](../source_material/ToDo/catenary_hodge_package) (kind: full study). The folder `02/` holds 11 files: 4 Python scripts (`dimension_projection_test.py`, `dimension_projection_v3.py`, `dimension_projection_v2.py`, `whole_picture.py`), 3 markdown reports (`dpm_synthesis.md`, `handover.md`, `analysis_proven_vs_fitted.md`), 3 JSON result files (`dpm_test_results.json`, `dpm_v2_results.json`, `structural_map.json`) and 1 text note (`NEXT_1.txt`).

## 1. What the folder offers, and what is taken

The folder offers dimension projection methods: the hexacode [6,3,4] over GF(4) through the MOG to the extended binary Golay [24,12,8], the weight scaling `golay_wt = hexa_wt × 2`, the MacWilliams identity as an algebraic conservation law, and a MOG coordinate barrier in the item's own implementation. Its reports also carry UBP constants and physical fits, which the item's own `analysis_proven_vs_fitted.md` labels CONSTRUCTED and FITTED, not proven.

**Taken in this round**, as claims to check and then, if they hold, to put on the answering path:

* **The two weight enumerators**: hexacode [6,3,4] — 64 words, minimum weight 4, weight enumerator `{0: 1, 4: 45, 6: 18}`; Golay [24,12,8] — 4,096 words, weight enumerator `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}`. Both are recomputed from the tree's own `HEXACODE` and `GOLAY`, not quoted.
* **The MacWilliams identity**, for the binary Golay code `W(x) = (1/2^12)(1+x)^24 W((1-x)/(1+x))`, and for the GF(4) hexacode the quaternary form `W(x) = (1/4^3)(1+3x)^6 W((1-x)/(1+3x))`. The round checks both as **polynomial identities** (every coefficient of the transform equals the original coefficient), not only at test points.
* **The item's own failed check**: in a scratch copy, `dimension_projection_test.py` ran its tests and then stopped with exit 1 at the final write to the hard-coded `/home/work/.openclaw/workspace/ubp_study/dpm_test_results.json`; the supplied `dpm_test_results.json` itself records `hexacode_macwilliams.identity_holds: false`, `W_1: 64` against `expected_2k: 8`. The script's Test 5 calls `macwilliams_check_exact(6, 3, hexa_we)`, which is the **binary** formula (`2^k`, `(1+x)^n`) on a code over GF(4). The round will read whether the hexacode is self-dual under the right field formula, and writes the failed check as a wrong formula and not a false self-duality if so.
* **The weight scaling and the alignment**: on the tree's own MOG alignment, every one of the 4,096 codewords casts a hexacode word. The round will check the scaling `golay_wt = 2 × hexa_wt` on the codewords whose six MOG columns each have weight 0 or 2, and the item's own alignment figures as controls (its `dpm_test_results.json` records 2 of 4,096 MOG-aligned and 1 of 64 mapped vectors in the Golay code; its second run records 128 aligned and 4 clean extractions).

**Left open (not taken this round):** the UBP constants `Y`, `w`, `L`, `U_e` and every physical fit (constructed or fitted by the item's own audit); the unfinished `dimension_projection_v3.py` coordinate search; folder `01/` (already read in `CATENARY_HODGE_PACKAGE_STUDY` §9) and folder `hodge/` (not read yet); and a Lean proof of the MacWilliams polynomial identity.

## 2. The questions

* **Q1.** Do the two weight enumerators reproduce exactly from the tree's own codes?
* **Q2.** Are the two MacWilliams identities true coefficient-wise on those enumerators, with one formula for each field?
* **Q3.** Why does the item's own Test 5 report `identity_holds: false` — a wrong field formula, or a false claim about the hexacode?
* **Q4.** Does the weight scaling and the exhaustive hexacode shadow hold on the tree's MOG alignment, and how do the item's own alignment figures compare?
* **Q5.** Can the exact transform be reached by a question on the answering path, with tests, no float and no held check?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| R1 | the folder read | all 11 files of `02/` are read; the 4 scripts, 3 reports, 3 result files and 1 note are classified; the supplied script's own output is recorded as supplied (its exit 1 on the hard-coded path and its saved `hexacode_macwilliams` failure) | pending |
| R2 | the two enumerators | the tree's `HEXACODE` has 64 words and weight enumerator `{0: 1, 4: 45, 6: 18}`; the tree's `GOLAY` has 4,096 words and weight enumerator `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}`, each summed to its code size | pending |
| R3 | the binary Golay fixed point | `W*(x) = (1/2^12)(1+x)^24 W((1-x)/(1+x))` equals `W(x)` at every coefficient of the degree-24 polynomial, in exact Fractions; `W(1) = 4,096`; the transformed coefficients are the same non-negative integers | pending |
| R4 | the quaternary hexacode fixed point and the item's failed check | with `q = 4`, `k = 3`, `(1/4^3)(1+3x)^6 W((1-x)/(1+3x))` equals `W(x)` at every coefficient; the item's binary call `(q = 2, k = 3)` does **not** equal it and gives `W(1) = 8` against the code's 64; the failed check is a wrong field formula | pending |
| R5 | the weight scaling and the alignment | on the tree's MOG alignment all 4,096 codewords cast a hexacode word, 64 copies of each of the 64 words (shadow weights 0, 4, 6 at 64, 2,880, 1,152); `golay_wt = 2 × hexa_wt` holds on every codeword whose six MOG columns have weight 0 or 2 (a count stated in §8); the item's own alignment figures are 2 / 4,096 and 128 / 4,096 | pending |
| R6 | available to the GLM | `substrate/mog.py` holds `macwilliams_transform` and `macwilliams_report` in exact arithmetic only (no float); `tool macwilliams` and an English opening answer with the marks first; focused tests pass; no held check ran and no Lean verification is claimed | pending |

## 4. Controls

* **The item's own binary call on the hexacode.** It must fail (the item's saved result already records it). A formula that passed for both fields would separate nothing.
* **A perturbed Golay coefficient.** Change one count of the Golay enumerator by one (`759 → 758`): the MacWilliams fixed point must fail.
* **A non-self-dual code.** The binary [3,1] repetition code with `W = 1 + x^3` must transform to its dual `1 + 3x^2`, not to itself; the transform is not the identity for every code.
* **An odd column.** A codeword with one MOG column of weight 1 or 3 must not obey `golay_wt = 2 × hexa_wt` (21 weight-8 codewords have shadow weight 0 on the tree's alignment).

## 5. Lean obligations

No Lean file is written this round. The MacWilliams identity as a polynomial identity is verified in exact rational arithmetic here and is not claimed as Lean verified. The build of the item's four `Ghost*.lean` files remains the owner's (`CATENARY_HODGE_PACKAGE_STUDY` §5).

## 6. What this round does not do

* It does not edit, rename or date anything under `source_material/`; the supplied folder and the item's scripts stay byte as supplied.
* It does not take the UBP constants or the physical fits, which the item itself calls constructed or fitted.
* It does not read folder `hodge/` or repeat folder `01/`; it does not run any held check, the cache census, a pinned take or a sign-off gate; it does not retake or change a stored measurement; it claims no Lean verification.

## 7. Files

* `source_material/ToDo/catenary_hodge_package/02/` — the folder read (11 files; byte as supplied).
* `studies/CATENARY_DIMENSION_STUDY.md` — this study; `studies/CATENARY_DIMENSION_STUDY.yaml` — its manifest.
* `studies/CATENARY_HODGE_PACKAGE_STUDY.md` — its folder register: `02/` moves from `named` to `taken`.
* `src/glm_universal/substrate/mog.py` — `macwilliams_transform` and `macwilliams_report`.
* `src/glm_universal/runtime/toolbox.py` (`tool macwilliams`, English opening), `src/glm_universal/tools.py` (`tools macwilliams`).
* `src/glm_universal/tests/test_macwilliams.py` — the focused tests; `src/glm_universal/tests/README.md` — its row.
* `source_material/INTAKE.yaml` — the `catenary_hodge_package` record: `glm_use`, evidence and next step.

*Last altered 20 December 2026 (Phase 404 pre-registration).*
