# Folder 01 — the five-module Catenary-Hodge package, audited exactly

## Tier 0 — the coarse read

**Question.** Does folder `01/` of the supplied `catenary_hodge_package` item — its five modules and the three-axis capstone — give the GLM exact instruments, and do its finite claims hold on the tree's own Golay and ternary Golay substrate?

**Verdict.** The exact finite claims hold and the fitted claims are refused. Folder `01/` is read in full (39 files); the ladder enumerators reproduce, including the true ternary Golay `{0: 1, 6: 264, 9: 440, 12: 24}` and the truncated `[14,7,2]`; full binary AND closure is counted (Golay `1807/262144`) and the ternary `0.004` / `0.054` figures are wrong-field samples; the Gray map is a bijection and Lee isometry, there are 117 block-sum projections, all 4,096 codewords have zero syndrome, `H G^T = 0`, and the octad intersections lie in `{0, 2, 4, 8}`; the ghost census agrees with the identity counts `262,144 / 128 / 262,016`; `n_c = 13` is the midpoint of the `d/n` drop (6 from `beta_and`), the stored Z4 `0.4x` closure and dispersion `R^2 = 0.0001` are FAIL samples, and the Leech verdict says isotropic while its own flag is false on 28,936 of 196,560 points. All eight marks F1–F8 are met.

**Deciding figure.** 8 of 8 marks F1–F8 met; folder `01/` has 39 files, 1,221,823 bytes and SHA-256 `7a29440f...c97a5`; ternary Golay `{0: 1, 6: 264, 9: 440, 12: 24}`; Golay AND closure `115648/16777216 = 1807/262144`; wrong-field ternary XOR `3769/531441` and AND `401/6561` against GF(3) additive closure `1`; 117 block-sum projections; zero-syndrome energy `4096/4096`; identity census `262,144 / 128 / 262,016` and tree `2,048 / 260,096`; `tool catenary folder one` and `tools catenary-folder-one` answer with marks F1–F8 first.

**Recomputed by.** `glm_universal.substrate.catenary_folder_one.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 21 December 2026 by the intake round of Phase 421 (directives D23 and D7): the pre-registration of the D23 folder read of `catenary_hodge_package/01/`, written before any module of the round exists. It follows `CATENARY_DIMENSION_STUDY.md` (folder `02/`) and `CATENARY_HODGE_STUDY.md` (folder `hodge/`), and completes the item's three-folder register.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `catenary_hodge_package` is at *tested* in `source_material/INTAKE.yaml`; its parent study [`CATENARY_HODGE_PACKAGE_STUDY.md`](CATENARY_HODGE_PACKAGE_STUDY.md) took the ghost-state census from folder `01/` in §9 and §10, and its D23 register lists folder `01/` as `named`, folder `02/` as `taken` and folder `hodge/` as `taken`. This round reads the last named folder: `01/`, the five modules plus the capstone. The module and tests are written after this pre-registration; §8 is written after the measurement.

The item is [`source_material/ToDo/catenary_hodge_package`](../source_material/ToDo/catenary_hodge_package) (kind: full study). Folder `01/` holds 39 files and 1,221,823 bytes: 21 Python files, 7 JSON results, 6 PNG figures, 2 Markdown files and 3 `.DS_Store` files. Its non-cache folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `7a29440f90b5aca0e96699d178a624b46552d2cab330f94286759e70095c97a5`.

## 1. What the folder offers, and what is taken

The folder offers the directive's five modules and a three-axis capstone:

* **Module 1 — catenary profile ladder.** Five rungs `[4,2,2]`, `[8,4,4]`, ternary `[12,6,6]`, truncated `[14,7,2]`, and binary `[24,12,8]`; sampled XOR/AND/projection rates; an `n_c` selector; and the `integrated_curvature` formula.
* **Module 2 — ghost-state renormalization.** The identity-MOG NOISE=0 census 262,144 / 128 / 262,016; a sampled ghost-radius comparison, octad hit sample and snap-orbit sample.
* **Module 3 — quaternary projection.** The Gray map `Z4 -> GF(2)^2`; sampled GF(2) AND and Z4 additive/MIN closure rates; 117 unique block-sum projections; a float NRCI field and a zero metric tensor.
* **Module 4 — dispersion audit.** Push-9 alignment 4,096/4,096 at zero syndrome energy; a stored dispersion fit `R^2` near 0.0001 that the module itself falsifies; and a sampled BSC melting scan.
* **Module 5 — Leech harmonic projection.** A 28,936-point sampled Leech point cloud, a numerical spherical-harmonic power spectrum, and the ternary-binary bridge using the ternary Golay `{0:1, 6:264, 9:440, 12:24}`.
* **Capstone — three-axis master system.** Axis rows of 4 / 4 / 5, 5 Rosetta entries, 80 cells, and the `d^2 = 0` checks (`H G^T = 0 mod 2`, zero syndrome on all codewords, octad intersections in `{0,2,4,8}`).

Its `engines/` hold the Golay ladder, the vendored `ubp_unified_v5.py` wrapper and UBP constants; `viz/figures.py` renders the stored figures; `run_all.py` is the master runner; `tests/test_catenary_hodge.py` holds 18 pytest tests; `results/` holds the seven stored JSON files; and the README and UBP_SKILL document the claims.

**Taken this round, after exact verification:**

* the folder census and snapshot, with no supplied edit and no cache;
* the exact ladder weight enumerators and minimum distances, including the true ternary Golay `{0:1, 6:264, 9:440, 12:24}` and the honest truncated rung `[14,7,2]` (not `[14,7,4]`);
* the exact binary AND-closure counts on the ladder and the tree's Golay code; the exact GF(3) additive closure of the ternary Golay code; and the exact bitwise XOR/AND closure as a wrong-field control;
* the exact Gray-map bijection and Lee-Hamming isometry; the exact 117 block-sum projections; and the stored Gray round-trip flag;
* the exact zero-syndrome energy of all 4,096 codewords, `H G^T = 0 mod 2`, the full octad intersection set `{0,2,4,8}`, and the stored capstone counts;
* the exact cross-check of the module-2 identity counts against the tree's ghost census, with the tree alignment's 2,048 / 260,096 beside the item's 128 / 262,016;
* the stored sampled and fitted figures named as such and refused as laws: `n_c = 13` is a midpoint of the stored ladder, the Z4 `0.4x` improvement is a stored FAIL sample, the dispersion `R^2` is a stored FAIL sample, the Leech top-three eigenvalues are not isotropic despite the verdict sentence, and the Leech cloud is 28,936 points of the 196,560 shell.

**Left open and not taken:** the UBP constants, NRCI, BSC temperature and any physical reading; the item's own 18 tests (not rerun; its supplied test file needs `mpmath` in the workspace); the four `Ghost*.lean` files and the owner's Lean build; and any held check or stored-measurement retake.

## 2. The questions

* **Q1.** What are the 39 files of folder `01/`, and is its snapshot unchanged after the round?
* **Q2.** Do the ladder weight enumerators and minimum distances reproduce exactly on the tree's own Golay and ternary Golay codes, including the claimed ternary `[12,6,6]` and the truncated `[14,7,2]`?
* **Q3.** What are the exact closure rates behind the sampled `beta_xor`, `beta_and`, Z4 additive and Z4 MIN figures, and what does the ternary row's 0.004 / 0.054 mean?
* **Q4.** Are the Gray map and the 117 block-sum projections exact, and do the stored loop and Z4 verdicts agree?
* **Q5.** Are the zero-syndrome energy, `H G^T = 0`, octad-intersection and capstone counts exact?
* **Q6.** Do the module-2 stored counts match the tree's exact ghost census, and what does the alignment change?
* **Q7.** Which stored figures are sampled or fitted and must be refused as laws (critical dimension, Z4 closure, dispersion, BSC, Leech anisotropy, UBP constants)?
* **Q8.** Is the exact audit reached by a zero-float module, a GLM tool with English routes, a CLI and focused tests, without changing supplied bytes or claiming Lean verification?

## 3. The marks, declared before the code

| Mark | The statement | How it is read |
|---|---|---|
| F1 | folder `01/` is read and classified; its snapshot is unchanged | 39 files, 1,221,823 bytes, SHA-256 `7a29440f...c97a5`; 21 Python / 7 JSON / 6 PNG / 2 Markdown / 3 `.DS_Store`; no `__pycache__`; snapshot before and after |
| F2 | the ladder enumerators and distances reproduce exactly | tree `[4,2,2]` `{0:1,2:2,4:1}`; `[8,4,4]` `{0:1,4:14,8:1}`; ternary `[12,6,6]` `{0:1,6:264,9:440,12:24}` (min 6); `[14,7]` truncation `{0:1,2:12,3:20,4:26,5:40,6:20,7:4,8:5}` (min 2); Golay `[24,12,8]` `{0:1,8:759,12:2576,16:759,24:1}`; item's stored enumerators match |
| F3 | closure is counted in full, not sampled | binary AND: `[4,2,2]` 16/16, `[8,4,4]` 88/256 = 11/32, tree-frame `[14,7]` 5248/16384 = 41/128, Golay 115648/16777216 = 1807/262144; ternary GF(3) additive 531441/531441 = 1; wrong-field bitwise XOR 3769/531441 and bitwise AND 401/6561 named as controls; item stored samples named as samples |
| F4 | the Gray map and the block-sum projections are exact | Gray map is a bijection on 4 symbols and a Lee-Hamming isometry on all 16 symbol pairs, hence a vector round trip; item stored round-trip true; tree Golay has 117 unique block-sum projections summing to 4,096; stored Z4 closure ratio 0.4x is below 2 and a FAIL |
| F5 | the energy and capstone claims are exact | all 4,096 Golay codewords have syndrome 0 (4,095 nonzero); `H G^T = 0 mod 2`; full octad pair intersection set `{0,2,4,8}`; axis rows 4 / 4 / 5, 5 Rosetta entries and 80 cells |
| F6 | module 2 agrees with the exact ghost census | item identity counts 262,144 / 128 / 262,016 equal the tree identity census; tree MOG alignment gives 2,048 / 260,096; item's sampled radius and octad values are kept as stored samples; tree exact octads are uniform |
| F7 | sampled, fitted and refused claims are named | `n_c = 13` is the midpoint of the stored `d/n` drop (and 6 from `beta_and`, 13 from stored `beta_proj`); stored Z4 0.4x FAIL; stored dispersion `R^2` below 0.95 FAIL; BSC 0.15 stored sample; Leech top-three isotropic flag is false while the verdict sentence says isotropic; 28,936 points against the 196,560 shell; UBP constants and physical readings refused |
| F8 | the audit is available to the GLM | `substrate/catenary_folder_one.py` has no float site; `tool catenary folder one` and three English routes answer with marks first; `tools catenary-folder-one --json` answers; focused tests pass; no held check ran; no stored measurement retaken; no Lean verification claimed |

A mark is met only when its whole statement holds. A failed stored claim is recorded as a refused claim and still meets the audit mark that names it.

## 4. Controls

* **Sample versus full count.** The item samples closure at seed 42; the audit counts every ordered pair in integers and `Fraction`. Both the exact value and the stored decimal are reported; the stored sample is not retaken.
* **Wrong-field ternary control.** The item applies binary XOR and AND to GF(3) symbols. The audit checks exact GF(3) addition (linear closure 1) and counts the bitwise XOR/AND rates over all 729 × 729 pairs; the latter are wrong-field artifacts, not ternary structure.
* **Tree frame versus item frame.** AND closure is coordinate-frame dependent. The tree's `[14,7]` truncation has exact 41/128; the item's stored sample is 43/128. Both are reported, and no frame-independent law is claimed.
* **Ternary generator control.** The tree's `TERNARY_BLOCK` is compared with the supplied 6×6 matrix parsed from `ladder.py` without importing it; the true ternary Golay enumerator and minimum distance 6 are checked, while the earlier Hodge study's faulty generator (minimum weight 3) stays a control.
* **Gray-map control.** The four symbol pairs are checked for bijection, round trip and Lee-Hamming isometry; a non-Gray swap is rejected by the isometry check in the tests.
* **Midpoint control.** The `n_c` selector is recomputed exactly from the stored ladder values; the `d/n` midpoint 13 and the `beta_and` midpoint 6 are shown as table geometry, not a derived dimension.
* **Leech control.** The stored `top3_isotropic` boolean is compared with the verdict sentence and with the stored eigenvalues; the cloud size 28,936 is compared with the 196,560 minimal-vector shell.
* **Exactness and snapshot controls.** The new module is scanned for float sites; the folder digest before and after the audit is compared; no supplied module is imported and no byte under `source_material/` is written.

## 5. Lean obligations

No Lean file is written this round. The finite claims are integer and `Fraction` statements verified by execution; no Lean verification is claimed. The four `Ghost*.lean` files of folder `01/` stay the owner's build, and `CATENARY_HODGE_PACKAGE_STUDY` §5 and the `lean_deferred` record stay open until `intake confirm-build catenary_hodge_package`.

## 6. What this round does not do

* It does not edit, rename, date or add a file under `source_material/`; it does not create `__pycache__` there; it does not import a supplied Python module.
* It does not run the item's 18 tests or install `mpmath`; it does not retake or change any stored measurement.
* It does not run a held check, the corpus cache check/refresh/write/remeasure, a pinned take or a sign-off gate.
* It does not take the UBP constants, the physical laws, the Leech harmonic reading or the catenary critical dimension as true.
* It does not claim Lean verification and does not change the item's *tested* stage or its declined disposition.

## 7. Files

* The supplied folder: `source_material/ToDo/catenary_hodge_package/01/` (read only).
* The audit module: `src/glm_universal/substrate/catenary_folder_one.py`.
* The GLM surface: `src/glm_universal/runtime/toolbox.py` (`tool catenary folder one` and English routes) and `src/glm_universal/tools.py` (`tools catenary-folder-one`).
* The tests: `src/glm_universal/tests/test_catenary_folder_one.py`; its row in `src/glm_universal/tests/README.md`; the literal module set in `src/glm_universal/tests/test_connected_machine.py`.
* The study: `studies/CATENARY_FOLDER_ONE_STUDY.md` and its manifest `studies/CATENARY_FOLDER_ONE_STUDY.yaml`.
* The register and records: `studies/CATENARY_HODGE_PACKAGE_STUDY.md` (folder `01/` `named` to `taken` and manifest sync), `source_material/INTAKE.yaml` (`catenary_hodge_package` evidence and next step), `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The measurement

**Closed 21 December 2026 (Phase 421).** All eight marks F1–F8 are met. The read-only audit lives in `glm_universal.substrate.catenary_folder_one.audit`; `tool catenary folder one` and the CLI `tools catenary-folder-one` print the marks first. The verdict is narrow: the exact finite Golay, ternary-Golay, Gray-map and census facts go on the answering path; the sampled critical dimension, Z4 closure, dispersion fit, Leech harmonics and UBP readings do not.

| Mark | Outcome |
|---|---|
| F1 | met |
| F2 | met |
| F3 | met |
| F4 | met |
| F5 | met |
| F6 | met |
| F7 | met |
| F8 | met |

### 8.1 The folder read (F1)

All 39 files are classified: 21 Python files (six package `__init__.py` files, five module files, one capstone, four engine files, one vendor engine and one duplicate under `scripts/`, one visualisation file, `run_all.py` and `tests/test_catenary_hodge.py`), 7 stored JSON result files, 6 PNG figures, 2 Markdown files (`README.md` and `UBP_SKILL_1.md`) and 3 `.DS_Store` files. The folder is 1,221,823 bytes with SHA-256 `7a29440f90b5aca0e96699d178a624b46552d2cab330f94286759e70095c97a5`; the audit snapshot matches before and after, there is no `__pycache__`, and no supplied byte is edited.

### 8.2 The ladder enumerators (F2)

The tree's own codes give the five rungs exactly: `[4,2,2]` has 4 words and `{0: 1, 2: 2, 4: 1}`; `[8,4,4]` has 16 words and `{0: 1, 4: 14, 8: 1}`; the ternary `[12,6,6]` has 729 words, minimum weight 6 and `{0: 1, 6: 264, 9: 440, 12: 24}`, and its matrix matches the supplied `B12_TERNARY` parsed by AST without importing it; the truncation of the first seven tree generator rows to 14 columns has 128 words, minimum weight 2 and `{0: 1, 2: 12, 3: 20, 4: 26, 5: 40, 6: 20, 7: 4, 8: 5}`, so `[14,7,2]` is the honest rung and `[14,7,4]` is refused; the tree Golay `[24,12,8]` has 4,096 words and `{0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}`. Every stored enumerator matches.

### 8.3 Closure counted in full (F3)

The exact ordered-pair AND closures are `16/16 = 1` for `[4,2,2]`, `88/256 = 11/32` for `[8,4,4]`, `5248/16384 = 41/128` for the tree's `[14,7]` truncation and `115648/16777216 = 1807/262144` for the Golay code. On the ternary Golay code, GF(3) addition is closed on all `531441/531441` pairs, while the item's bitwise XOR and AND are wrong-field operations: exact XOR keeps `3769/531441` pairs and exact AND keeps `32481/531441 = 401/6561`; the stored sampled values `0.004` and `0.054` are not these exact rates and are named as samples.

### 8.4 Gray map and block sums (F4)

The Gray map `0->00, 1->01, 2->11, 3->10` is a bijection on all four symbols, round-trips every symbol and is a Lee-Hamming isometry on all `16/16` symbol pairs, hence on all 2^24 paired vectors; the stored round-trip flag is true. The tree's 4,096 Golay codewords have exactly 117 unique `(X,Y,Z)` block-sum projections summing to 4,096. The stored Z4 closure ratio is `0.4x` against the `>2x` target, a stored FAIL, and the stored NRCI metric trace is zero with `non_zero_curvature: false`.

### 8.5 Energy, capstone and octads (F5)

All `4096/4096` Golay codewords have syndrome 0 (4,095 nonzero codewords), matching the stored Push-9 alignment. The tree's `H G^T` is the zero matrix modulo 2; the full octad pair intersection set is `{0, 2, 4, 8}` (all pair intersections are in `{0, 2, 4, 8}`), and the stored capstone has axis rows `4 / 4 / 5`, 5 Rosetta entries, 80 cells, and all `d^2 = 0` flags true.

### 8.6 The ghost census cross-check (F6)

The item's stored identity counts `262,144 / 128 / 262,016` match the tree's exact identity census; the tree MOG alignment gives `2,048` codewords and `260,096` ghosts. The item's sampled radius says mean ghost radius `3.73` against random `3.34` (`ghost_radius_lower_than_random: false`) and its octad sample is `UNIFORM`; the tree exact census gives ghost mean `436/127` against the random control `484837/130048`, and its exact octad occupancy is uniform (`chi^2 = 365690880/682687` on 758 dof). Both readings are recorded; the stored samples are not retaken.

### 8.7 What is refused (F7)

The critical dimension `n_c = 13` is the midpoint of the steepest adjacent-table slope in the stored `d/n` column (`1/2, 1/2, 1/2, 1/7, 1/3`); `beta_and` selects 6 and the stored sampled `beta_proj` selects 13. It is table geometry, not a derived dimension law. The stored Z4 improvement `0.4x` is a FAIL; the stored dispersion `R^2` values `0.00010364523632599987` and `0.00035281238787654434` are far below 0.95 and falsify the ansatz; the stored BSC decode melting point `0.15` is below `1/6` and is a sample. The Leech cloud is 28,936 points of the 196,560 minimal-vector shell; its stored `top3_isotropic` is `false` while its verdict sentence says "has isotropic top-3 eigenvalues" (a contradiction), its eigenvalues are `1.4164... / 1.3985... / 1.3806...`, and `power_fraction_below_Y` is `0.0` on 21,127 sphere points; none is taken as a physical law. The ternary histogram `{0: 1, 6: 264, 9: 440, 12: 24}` matches the tree exactly, the first-12 binary histogram is the binomial row `C(12,k)`, and `ternary_binary_match` is `false` as stored. The UBP constants, NRCI, BSC and integrated curvature are constructed or float readings and are not taken; the exact algebraic identities `Y*Y_INV = 1` and `L = w/13` do not make them derived laws.

### 8.8 The line to the GLM (F8)

The audit is `substrate/catenary_folder_one.py`, with no float site and no certain float division; it reads the supplied folder through `ast.literal_eval` and JSON with `parse_float=str`, never imports a supplied module, and counts in integers and `Fraction`. `tool catenary folder one` answers through three English routes (`what is in catenary hodge folder 01`, `show the catenary folder one audit`, `read the catenary hodge folder one report`), and `tools catenary-folder-one` answers on the command line with `--json`. `tests/test_catenary_folder_one.py` passes 11 focused tests in 19.99 s; `test_connected_machine.py` names the module in its literal set; no held check ran, no stored measurement was retaken, no supplied byte changed, and no Lean verification is claimed. The item stays at *tested* with its four `Ghost*.lean` files still the owner's build.
