# The dimension projection folder — the MacWilliams fixed point, read exactly

## Tier 0 — the coarse read

**Question.** Does folder `02/` of the supplied `catenary_hodge_package` item — the dimension projection work on the hexacode, the Golay code, the weight scaling and the MacWilliams identity — give the GLM an exact instrument, and do its claims hold on the tree's own Golay and hexacode substrate?

**Verdict.** Yes. All six marks R1–R6 hold on the tree's own codes. The weight enumerators reproduce exactly; the binary Golay and GF(4) hexacode MacWilliams transforms equal the enumerators coefficient-wise in exact Fractions; the item's binary call on the hexacode is a wrong field formula, fails with W(1) = 8 against 64; all 4,096 Golay codewords cast a hexacode word; the weight scaling holds on 937 codewords with MOG columns of weight 0 or 2 and fails on 2,529; and the result is reached by `tool macwilliams`.

**Deciding figure.** 6 of 6 marks R1–R6 met; Golay weights `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}` and hexacode weights `{0: 1, 4: 45, 6: 18}`; the binary Golay fixed point and the GF(4) hexacode fixed point equal their enumerators at every coefficient; the item's binary call on the hexacode fails with `W(1) = 8` against 64; all 4,096 shadows lie in the hexacode with weights 64 / 2,880 / 1,152; the weight scaling holds on 937 codewords and fails on 2,529; `tool macwilliams` answers with the marks first.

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
| R1 | the folder read | all 11 files of `02/` are read; the 4 scripts, 3 reports, 3 result files and 1 note are classified; the supplied script's own output is recorded as supplied (its exit 1 on the hard-coded path and its saved `hexacode_macwilliams` failure) | met — 11 of 11 files read and classified in §8.1; the supplied failure and hard-coded path are recorded as supplied |
| R2 | the two enumerators | the tree's `HEXACODE` has 64 words and weight enumerator `{0: 1, 4: 45, 6: 18}`; the tree's `GOLAY` has 4,096 words and weight enumerator `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}`, each summed to its code size | met — 64 words, 64 sum; 4,096 words, 4,096 sum; both computed from the tree's own words |
| R3 | the binary Golay fixed point | `W*(x) = (1/2^12)(1+x)^24 W((1-x)/(1+x))` equals `W(x)` at every coefficient of the degree-24 polynomial, in exact Fractions; `W(1) = 4,096`; the transformed coefficients are the same non-negative integers | met — all 25 coefficients equal in exact Fractions; W(1) = 4,096; non-negative integers |
| R4 | the quaternary hexacode fixed point and the item's failed check | with `q = 4`, `k = 3`, `(1/4^3)(1+3x)^6 W((1-x)/(1+3x))` equals `W(x)` at every coefficient; the item's binary call `(q = 2, k = 3)` does **not** equal it and gives `W(1) = 8` against the code's 64; the failed check is a wrong field formula | met — GF(4) fixed point at all 7 coefficients; the binary call gives W(1) = 8 and is not fixed; wrong field formula |
| R5 | the weight scaling and the alignment | on the tree's MOG alignment all 4,096 codewords cast a hexacode word, 64 copies of each of the 64 words (shadow weights 0, 4, 6 at 64, 2,880, 1,152); `golay_wt = 2 × hexa_wt` holds on every codeword whose six MOG columns have weight 0 or 2 (a count stated in §8); the item's own alignment figures are 2 / 4,096 and 128 / 4,096 | met — 4,096 of 4,096 shadows in the hexacode; scaling holds on 937 of 937 codewords with columns 0 or 2 and fails on 2,529; item figures 2 / 4,096 and 128 / 4,096 |
| R6 | available to the GLM | `substrate/mog.py` holds `macwilliams_transform` and `macwilliams_report` in exact arithmetic only (no float); `tool macwilliams` and an English opening answer with the marks first; focused tests pass; no held check ran and no Lean verification is claimed | met — `macwilliams_transform` and `macwilliams_report` in exact Fractions; `tool macwilliams` and English route answer; 10 focused tests pass; no float site; no held check; no Lean claim |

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

## 8. The result

**The verdict, grounded.** Yes. All six marks R1–R6 hold on the tree's own codes. The weight enumerators reproduce exactly; the binary Golay and GF(4) hexacode MacWilliams transforms equal the enumerators coefficient-wise in exact Fractions; the item's binary call on the hexacode is a wrong field formula, fails with W(1) = 8 against 64; all 4,096 Golay codewords cast a hexacode word; the weight scaling holds on 937 codewords with MOG columns of weight 0 or 2 and fails on 2,529; and the result is reached by `tool macwilliams`.

**The deciding figure, as declared.** 6 of 6 marks R1–R6 met; Golay weights `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}` and hexacode weights `{0: 1, 4: 45, 6: 18}`; the binary Golay fixed point and the GF(4) hexacode fixed point equal their enumerators at every coefficient; the item's binary call on the hexacode fails with `W(1) = 8` against 64; all 4,096 shadows lie in the hexacode with weights 64 / 2,880 / 1,152; the weight scaling holds on 937 codewords and fails on 2,529; `tool macwilliams` answers with the marks first.

### 8.1 The folder `02/` classified (R1)

All 11 files of `source_material/ToDo/catenary_hodge_package/02/` are read; the supplied bytes are left as supplied.

| File | Lines | What it holds |
|---|---|---|
| `dimension_projection_test.py` | 792 | the item's first test script: hexacode and Golay enumerators, MOG bridge, binary `macwilliams_check_exact(n, k, we)` and its Test 5 call `macwilliams_check_exact(6, 3, hexa_we)`; it writes to the hard-coded `/home/work/.openclaw/workspace/ubp_study/dpm_test_results.json` |
| `dimension_projection_v2.py` | 629 | the second run: all-even column parity gives 128 aligned codewords of 4,096 and 4 clean hexacode extractions of 128; asserts the two enumerators |
| `dimension_projection_v3.py` | 565 | a coordinate search over row-pair extraction rules and an odd-parity extraction; it prints the best rule and counts and is not saved as a result file |
| `whole_picture.py` | 694 | octad column signatures, row-pair frequencies, hexacode-compatible octads and MacWilliams checks on UBP-predicted values |
| `dpm_test_results.json` | 308 | saved first output: hexacode pass; `mog_bridge.golay_mog_aligned: 2` and `mog_in_golay: 1`; `macwilliams.identity_holds: true` (binary Golay); `hexacode_macwilliams.identity_holds: false`, `W_1: 64`, `expected_2k: 8`; fitted-Y value checks |
| `dpm_v2_results.json` | 85 | saved second output: `mog_aligned.aligned: 128` of 4,096; `hexa_extraction.clean_extractions: 4` of 128 and 124 failed; `unique_hexa_words: 4`; `weight_scaling.scaling_factor_2: true`; `macwilliams_structured.all_exact: true` at 21 points; `hexacode_subcode.size: 4` |
| `structural_map.json` | 146 | six layers: substrate axioms; hexacode and Golay marked PROVEN; `weight_scaling` and `macwilliams` marked PROVEN; lattice Leech PROVEN; UBP constants marked CONSTRUCTED; physical predictions marked FITTED |
| `dpm_synthesis.md` | 171 | the two clues (hexacode kernel and MacWilliams identity), the 128 aligned / 4 clean extraction result, and the ×2 scaling table |
| `handover.md` | 209 | the handover: proven / constructed / fitted tables, 64 × 8 × 8 = 4,096, and the "tax" (weight spread) reading |
| `analysis_proven_vs_fitted.md` | 204 | the item's own audit that separates proven code facts from defined and fitted constants |
| `NEXT_1.txt` | 190 | an architectural review of the handover: the structural coordinate-barrier plan, the weight-spread reading, and the construct `Y = π/(π² + 2)` |

In a scratch copy, the supplied `dimension_projection_test.py` ran Tests 1, 3 and 4 to pass, Test 2 as lossy, and Test 5 as FAILED (`identity_holds: false`, `W_1: 64`, `expected_2k: 8`), then stopped with exit 1 at the final write to its hard-coded output path. Its saved `dpm_test_results.json` records the same Test 5 failure. Both are recorded as supplied; no supplied file was altered.

### 8.2 The two enumerators and the two fixed points (R2–R4)

`HEXACODE.weight_enumerator()` enumerates the 64 words: `{0: 1, 4: 45, 6: 18}`, sum 64, minimum distance 4. `GOLAY.weight_enumerator()` enumerates the 4,096 codewords: `{0: 1, 8: 759, 12: 2,576, 16: 759, 24: 1}`, sum 4,096, as `GOLAY.census()["matches_expected"]` also states.

`macwilliams_transform(we, n, k, q)` computes `W*(x) = (1/q^k) (1 + (q-1)x)^n W((1-x)/(1+(q-1)x))` in exact `Fraction` polynomial arithmetic, all degrees 0..n. For the binary Golay code with `n = 24, k = 12, q = 2`, all 25 coefficients equal the original enumerator coefficients; `W(1) = 4,096`; each coefficient is a non-negative integer. For the GF(4) hexacode with `n = 6, k = 3, q = 4`, all 7 coefficients equal the original enumerator; `W(1) = 64`.

The item's Test 5 calls the same helper with `q = 2` (its default), which applies the binary normalisation `2^3 = 8` and the binary polynomial `(1+x)^6` to a GF(4) code. The transform is not `W`: it is `8 - 24x + 30x^2 - 20x^3 + 30x^4 - 24x^5 + 8x^6`, with negative coefficients, and its `W(1)` is `8` against the code's 64. The failure is a wrong field formula, not a false claim about the hexacode: with `q = 4` the fixed point holds coefficient-wise. The item's own `dpm_synthesis.md` states the binary MacWilliams identity for Golay and does not state a field for the hexacode identity; its Test 5 is the mismatch.

The `expected_2k: 8` figure that the saved `dpm_test_results.json` records is `2^3 = 8`, the binary normalisation, against the code's 64 words.

### 8.3 The alignment and the weight scaling (R5)

On the tree's own MOG alignment, `hexacode_shadow(codeword)` lies in `HEXACODE` for all 4,096 codewords; the shadow weight distribution is `{0: 64, 4: 2,880, 6: 1,152}`, so the 64-word hexacode appears 64 times over the whole code, as the linear shadow map requires.

Of the 4,096 codewords, 937 have all six MOG columns of weight 0 or 2 (1 of weight 0, 360 of weight 8 and 576 of weight 12); on every one of those 937, `golay_wt = 2 × hexa_wt` holds. On the whole code the scaling is not universal: 2,529 codewords fail it, and among them are 21 weight-8 codewords whose shadow weight is 0. The claim "golay_wt = hexa_wt × 2" is therefore a fact of the column-weight-0-or-2 set (the item's base-array reading), not of all 4,096 codewords under the tree's frame.

The item's own alignment figures are its own convention: `dpm_test_results.json` has `golay_mog_aligned: 2` of 4,096 and `mog_in_golay: 1` of 64 mapped vectors; `dpm_v2_results.json` has `aligned: 128` of 4,096 and `clean_extractions: 4` of 128. Those figures are recorded as supplied and are not the tree's: the tree's frame casts a hexacode word from all 4,096 codewords, and the scaling on the 937 column-even codewords is exact.

### 8.4 Controls

* **The item's binary call on the hexacode** fails: `W(1) = 8` against 64 and the transform is not `W`.
* **A perturbed Golay coefficient** (`759 → 758`) breaks the fixed point: the transform is not the perturbed enumerator.
* **The binary [3,1] repetition code** `W = 1 + x^3` transforms to `1 + 3x^2`, its dual, and is not fixed; the transform is not the identity for every code.
* **The odd column:** 21 weight-8 codewords have shadow weight 0, where `8 ≠ 2 × 0`; in total 2,529 of the 4,096 codewords fail the scaling.

### 8.5 The instrument and the checks (R6)

`substrate/mog.py` adds `Hexacode.weight_enumerator`, `macwilliams_transform` and `macwilliams_report`; all arithmetic is exact `Fraction` and `exactness.module_float_sites` finds no float site. `tool macwilliams` and the English routes `what is the macwilliams identity of the golay code` and `what is the macwilliams transform of the hexacode` answer through `runtime/toolbox.py`; `tools macwilliams` answers on the command line with the marks M1–M5 first; `tools.py` adds the subcommand. `tests/test_macwilliams.py` holds 10 tests: enumerators, both fixed points, the wrong binary call, the dual of the [3,1] code, the perturbed control, all 4,096 shadows, the 937 scaling codewords and the 2,529 failures, the five marks with no float site, and the tool with its English route. The focused run passed 10 tests in 0.79 s. No held check ran; no stored measurement was changed or retaken; no Lean verification is claimed.

### 8.6 What this leaves

Folder `hodge/` of the item is unread; folder `01/` stays taken in `CATENARY_HODGE_PACKAGE_STUDY` §9; the Lean lane decision and the four `Ghost*.lean` builds remain the owner's; the UBP constants and physical fits stay constructed or fitted by the item's own audit; and the item stays at *tested* in the intake ledger. The round took one folder and made its exact instrument (`macwilliams_transform` / `macwilliams_report`, `tool macwilliams`) available to the GLM.

*Last altered 20 December 2026 (Phase 404).*
