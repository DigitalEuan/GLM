# The supplied `RequestProject` Lean files of `dimensions_aristotle` read against the tree

## Tier 0 — the coarse read

**Question.** Does the supplied folder `source_material/ToDo/dimensions_aristotle/RequestProject` hold the Lean proof the `dimensions_aristotle` item claims, what of it does the current tree already prove, and can its audit be made reachable to the GLM?

**Verdict.** The folder holds the five Lean files the item claims, read statically without a build: 1,408 lines, 99 declarations, the four `GLM` modules in the chain `Bounds` → `Golay` → `GolayOptimal` → `Mirror`, 0 code `sorry`, `admit` or custom `axiom` and 8 `native_decide` sites in `Golay`, and every docstring claim name is a declaration of its file. On 31 December 2026 (Phase 540) the four supplied modules are installed at their target paths and imported by `AxiomAuditAll.lean` (440 imports), so 0 target paths are free; 15 bare names also occur outside them in the tree and 0 fully qualified names clash against the rest of the tree. Four of the eight headline results are already proved in the tree as `GLM.Golay24.*`; four are new (the parameter-free bounds and the side-information floor). All eight marks R1–R8 hold, and no Lean verification is claimed until the owner's build record.

**Deciding figure.** 8 of 8 marks R1–R8 met: 6 files, 66,396 bytes at digest `4e74555c...e79a`; 5 Lean files, 1,408 lines, 99 declarations, 0 code `sorry`/`admit`/`axiom`, 8 `native_decide` sites in `Golay`; docstring claims 6 / 8 / 8 and 6 Golay objects all declared; 0 free target paths, 4 installed and audited target paths, 15 bare-name overlaps outside them, 0 qualified-name clashes against the rest of the tree, 442 tree Lean files and 440 audit imports; 4 headline results already proved in the tree and 4 new; enumerator 4096, `C(24,4) = 10,626 = 6 × 1,771`, share `1771/4096` = 43.24 %, weight-4 share `1/6`, 2 / 3 bits; toolchain `leanprover/lean4:v4.28.0` equal; no Lean verification claimed.

**Recomputed by.** `glm_universal.reasoning.dimensions_request.report`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

*Last altered 31 December 2026 (Phase 540: the four supplied modules are installed at their target paths in `src/lean/RequestProject/GLM/` and imported by `AxiomAuditAll.lean`; the tier-0 block and the R4/R7 readings follow the installed state).*
*Last altered 25 December 2026 (repository check: tier-0 block made true against the body).*

---

*Created 21 December 2026 by the intake round of Phase 437 (directives D7, D13 and D23): the pre-registration of the D23 folder read of `dimensions_aristotle/RequestProject/`, written before the module of the round exists.*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in [`source_material/INTAKE.yaml`](../source_material/INTAKE.yaml). Its earlier studies took the atlas and the six-label budget ([`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md)), the certificate, fifth- and fourth-sortie folders, the lattice studies, the design track, the consolidated paper and the other folders of the item; nine of the item's ten folders are taken.

The last folder, `RequestProject/`, is marked `named`: the study names it and its Lean claim but has not read the files. The folder holds five Lean files (plus an empty `.gitkeep`) that claim the parameter-free bounds for binary codes, the Golay code as a substrate, the Golay optimality theorem (`GLM.golay_optimal`: no 4096-word substrate, linear or not, with any decoder, beats Golay on the binary symmetric channel with `p ≤ 1/2`), and the sextet "mirror" and side-information results.

This round reads that folder exactly and statically, without a Lean toolchain, without importing or running anything supplied, and without claiming Lean verification. It checks what the files say and declare, what the current tree already proves, and what placing them in the tree would meet.

## 1. What the folder offers, and what is claimed

**The folder's files (six, read only):** `Main.lean` (24 lines; a Lake root that imports `Mathlib` and sets options, with no declaration), and the four modules under `GLM/`:

* `GLM/Bounds.lean` (378 lines): parameter-free limits for any binary substrate — the Hamming sphere size `card_sphere`, the quasi-perfect bound `successProb_le_qpBound`, the sphere-packing bound `card_mul_ballVol_le_of_corrects`, the negative-space floor `card_near_le`, `card_corrected_next_shell_le`, the side-information floor `card_mul_ballVol_le_side_info`, and the quasi-perfect equality `successProb_eq_qpBound_of_quasiPerfect`;
* `GLM/Golay.lean` (136 lines): the extended binary Golay code `G₂₄` built from the quadratic-residue generator `g(x) = x¹¹ + x⁹ + x⁷ + x⁶ + x⁵ + x + 1`, its encoder, syndrome, leader table and decoder, with the finite facts settled by `native_decide`;
* `GLM/GolayOptimal.lean` (384 lines): the exact BSC success probability `golay_successProb`, the optimality theorem `golay_optimal`, the weight-4 impossibility `no_substrate_corrects_all_weight4`, the weight-≤3 correction `golay_corrects_weight_le3`, the one-sixth ceiling `weight4_resolvable_le`, the exact sextet share `golay_weight4_resolved`, and the negative-space floor `negative_space_floor` (7,254,016 words, 43.24 %, at distance `≥ 4`);
* `GLM/Mirror.lean` (486 lines): the negative space — `golaySextet`, `card_golaySextet` (six per coset), `golaySextet_disjoint` (disjoint supports), `golaySextet_cover` (all 24 coordinates), `golay_candidates_card`, the universal side-information floor `side_info_floor_universal` (at least 4 observations), `golay_side_info_needs_six` and `golay_side_info_six_suffice` (exactly 6 observations, 3 bits), and the parity law `dot_golayEncode` ("Lemma EIO");

The four modules form an import chain: `Bounds` imports `Mathlib`; `Golay` imports `Bounds`; `GolayOptimal` imports `Golay`; `Mirror` imports `GolayOptimal`; all four declare `namespace GLM`. The folder's own `lean-toolchain` at the item root reads `leanprover/lean4:v4.28.0`, the tree's toolchain.

**What the tree already holds.** `RequestProject/GLM/DesignedSubstrate.lean` (Phase 133, 499 lines) proves the Golay substrate optimality on the tree's own Golay code (`GLM.Golay24.golay_optimal`, `golay_attains`, `decoder_sum_le`, `negative_space_floor`, `negative_space_floor_4096`, `weight4_resolved_le`, `weight4_resolved_le_4096`), and `Golay/Sextet.lean` proves the sextet structure (`ties_card_eq_six`, `sextet_partition`, `covering_radius_eq_four`); `Golay/Code.lean`, `GolayWeightEnum.lean`, `Golay/Census.lean`, `Golay/CubeMirror.lean` and `ProtectedTag.lean` hold the code, the weight enumerator, the census, the cube mirror and the seven-bit sender tag.

**What is taken this round** is the exact, checkable reading of the folder (marks R1–R8 below): its 6 files and digest, the static audit of the five Lean files, the match between the docstrings' named claims and the declarations, the comparison with the tree's files and names, the map from the folder's main results to the tree's existing proofs or to "new", the exact arithmetic of its finite claims, the placement reading (free paths, no qualified-name collision, toolchain), and the audit's own reachability.

**Left open (not taken):** any addition of the four files to the tree, any Lean build or verification (no toolchain here), any absorption of the item (it stays at *tested*), any held check, any stored measurement.

## 2. The questions

* **R1.** What is in folder `RequestProject/`, and do its supplied bytes stay unchanged?
* **R2.** Do the five Lean files parse as a consistent module chain, and what do they declare — with any `sorry`, `admit`, custom `axiom` or `native_decide` in code?
* **R3.** Does every claim name in a docstring exist as a declaration in that file?
* **R4.** Is the folder already in the tree, and does any declaration clash by fully qualified name?
* **R5.** Which main results does the tree already prove, and which are new?
* **R6.** Do the finite arithmetic claims of the docstrings hold exactly?
* **R7.** Is the placement clean — free paths, matching toolchain, a root `Main.lean` that declares nothing — with no file installed and no Lean claim?
* **R8.** Is this audit reachable, exact and clean: a module with 0 float sites, `tool dimensions request`, English routes, `tools dimensions-request`, focused tests, supplied bytes unchanged, the folder register row moved, no held check, no stored retake, no Lean claim?

## 3. The marks, declared before the code

| Mark | What is measured | Met when | Result |
|---|---|---|---|
| **R1** | the folder and its classification | the folder holds 6 files in 66,396 bytes (5 Lean, 1 empty `.gitkeep`), the digest of §4.1 is the recorded one, and it is the same before and after the report | met |
| **R2** | the static Lean audit | the five files read as text; the four `GLM` modules carry `module` and the declared import chain; the declarations count is recorded per file; the code has 0 `sorry`, 0 `admit` and 0 custom `axiom`, and the `native_decide` count is recorded per file | met |
| **R3** | docstrings and declarations agree | every backticked `GLM.<name>` in the docstrings of `Bounds`, `GolayOptimal` and `Mirror` is a declaration of that file; the objects named in `Golay` are declarations of that file | met |
| **R4** | the tree comparison | the four supplied modules are installed at the target paths, `AxiomAuditAll.lean` imports all four, 0 supplied declarations clash with the rest of the tree by fully qualified name, and the bare-name overlap is counted with its tree files | met |
| **R5** | the overlap with what the tree proves | each of the eight declared headline results is either matched to an existing declaration in the named tree file or is new and absent from the tree by name; the counts are recorded | met |
| **R6** | the finite arithmetic claims | the weight enumerator sums to 4096, `C(24,4) = 10,626`, `10,626 = 6 × 1,771`, `2325 = C(24,0)+…+C(24,3)`, `2²⁴ − 4096 × 2325 = 7,254,016`, the negative-space share is `1771/4096` (43.24 %, 43.2 % per-mille), the weight-4 share is `1/6`, and four / six observations give 2 / 3 bits | met |
| **R7** | the placement reading | the four modules are installed and audited, the item's and tree's toolchain both read `leanprover/lean4:v4.28.0`, `Main.lean` has 0 declarations and imports `Mathlib` only, and no Lean verification is claimed | met |
| **R8** | reachability, exactness and integrity | `reasoning/dimensions_request.py`, `tool dimensions request [files\|lean\|claims\|numbers\|place]`, four English routes, `tools dimensions-request`, focused tests; the new module has 0 float sites; the supplied folder's bytes are unchanged; the register row in `DIMENSIONS_ARISTOTLE_STUDY.md` moves `RequestProject/` from `named`; no held check ran, no stored measurement was retaken and no Lean verification is claimed | met |

A missed mark is the finding, not a fault of the line.

## 4. Exact protocol

### 4.1 The folder digest and classification

The folder is `source_material/ToDo/dimensions_aristotle/RequestProject`. Every file under it is read as bytes, sorted by its relative POSIX path. A file's kind is its suffix without the dot (`.gitkeep` is kind `gitkeep`). The folder digest is the SHA-256 of the concatenation, in sorted path order, of `path.encode("utf-8")`, the 8-byte little-endian length of the bytes, and the bytes; it is computed before and after the report and both must equal.

### 4.2 The static Lean audit

The five files are read as text and their comments stripped (nested `/- … -/` blocks and `-- …` lines). On the stripped code the audit counts declarations (`^\s*(?:private |protected )?(?:theorem|lemma|def|abbrev|structure|inductive|instance)\b`), and occurrences of `\bsorry\b`, `\badmit\b`, `^\s*(?:private\s+)?axiom\b` and `\bnative_decide\b`; it also counts raw text hits of `native_decide`. Per file it records the lines, the `module` header, the `import`/`public import` lines, the `namespace` line and the declarations by name.

### 4.3 Docstring names

For `Bounds`, `GolayOptimal` and `Mirror`, every backticked `GLM.<name>` in the file's text is collected, and each must be declared in that file's stripped code. For `Golay` the objects named in its docstring (`golayRow`, `golayEncode`, `golaySyndrome`, `golayCode`, `golayLeader`, `golayDecode`) are checked the same way. Missing names are recorded.

### 4.4 The tree comparison and the overlap map

The four target paths `src/lean/RequestProject/GLM/Bounds.lean`, `Golay.lean`, `GolayOptimal.lean`, `Mirror.lean` are tested for existence. The tree's `AxiomAuditAll.lean` is read for the four module names. For every declaration in the five supplied files, the bare-name overlap with all `.lean` files under `src/lean` is counted, and the fully qualified name is built from the supplied file's `namespace GLM` and the tree declaration's own namespace (the nearest `namespace` in force, with `end` closing it): a **clash** is a supplied `GLM.<name>` equal to a tree qualified name. After Phase 540 the four installed target files are excluded from this comparison, so the overlap and clash counts compare the supplied declarations with the rest of the tree.

The eight declared headline results are a fixed table `HEADLINES`: two in `Bounds` (`successProb_le_qpBound`, `card_mul_ballVol_le_side_info`), four in `GolayOptimal` (`golay_optimal`, `negative_space_floor`, `weight4_resolvable_le`, `golay_weight_enumerator`) and two in `Mirror` (`side_info_floor_universal`, `golay_side_info_needs_six`). Each row is `(supplied file, supplied name, tree file, tree name)` or `(…, None, None)` for a result the tree does not hold. A mapped row is met when the supplied file declares the supplied name, the tree file exists and declares the tree name; a new row is met when the supplied name is declared in the supplied file and no tree Lean file declares that bare name.

The tree's own Golay files are recorded by size and lines: `DesignedSubstrate.lean`, `Golay/Code.lean`, `Golay/Sextet.lean`, `Golay/Census.lean`, `Golay/CubeMirror.lean`, `GolayWeightEnum.lean` and `ProtectedTag.lean`.

### 4.5 The exact arithmetic

On the stripped files' own docstring numbers and the declared count `C(n, k)` by integer arithmetic: the Golay weight enumerator `{0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}` sums to 4096; the weight-`i` pattern counts for `i = 0..4` are `1, 24, 276, 2024, 10626`; `2325 = 1 + 24 + 276 + 2024`; `10626 = 6 × 1771`; `4096 × 10626 = 43,524,096`; `2²⁴ = 16,777,216`; `2²⁴ − 4096 × 2325 = 4096 × 1771 = 7,254,016`; the exact share `7,254,016 / 2²⁴` is the fraction `1771/4096`, which as a percentage rounds to `43.24 %` and at one decimal (`floor(per-mille)`) reads `43.2 %`; the weight-4 corrected share is `1771/10626 = 1/6` (and `4096 × 1771 / (4096 × 10626) = 1/6`); a choice among 4 observations needs `ceil(log2 4) = 2` bits and among 6 needs `ceil(log2 6) = 3` bits. Both `43.24` and `43.2` are read in the folder's text, and the Mirror docstring's `4 possible observation values` / `2 bits` and `3 bits` strings are present.

### 4.6 The placement reading

Recorded: the four target paths and whether each is free; the item root's `lean-toolchain` and the tree's `lean-toolchain`; whether the item root has `lakefile.toml` and `lake-manifest.json`; `Main.lean`'s declaration count and its imports; whether the tree has a root `Main.lean` or a `RequestProject/GLM/Main.lean`; the tree's Lean file count; `AxiomAuditAll.lean`'s import count; and the fact that this round installs no file and claims no Lean verification.

## 5. Controls and refusals

* **Known-match control.** The mapped rows for `golay_optimal` and `negative_space_floor` match declarations the tree's `DesignedSubstrate.lean` holds in `GLM.Golay24`.
* **Known-new control.** A headline row marked new must have no tree declaration of that name; `successProb_le_qpBound` has none.
* **No-clash control.** Bare names repeat across the tree and the folder, but the fully qualified names must not clash; the count is reported.
* **Refusals.** The tool refuses an unknown topic. No supplied module or Lean file is imported, built or executed; no held check runs; no stored measurement is retaken; no Lean verification is claimed.

## 6. Lean obligations

No Lean file is written or changed this round. The five supplied Lean files are read statically and compared with the tree's files and `AxiomAuditAll.lean`. No Lean verification is claimed; any addition of the files to the build and its `scripts/rebuild_lean.sh` record remain the owner's work.

## 7. Files

* `source_material/ToDo/dimensions_aristotle/RequestProject/` — the supplied folder, read only (bytes unchanged).
* `studies/DIMENSIONS_REQUEST_STUDY.md` — this study; `studies/DIMENSIONS_REQUEST_STUDY.yaml` — its manifest.
* `src/glm_universal/reasoning/dimensions_request.py` — the folder digest, the static Lean audit, the docstring match, the tree comparison, the overlap map, the arithmetic and the marks.
* `src/glm_universal/runtime/toolbox.py` — `tool dimensions request [files|lean|claims|numbers|place]` and its English routes.
* `src/glm_universal/tools.py` — `tools dimensions-request [what] [--json]`.
* `src/glm_universal/tests/test_dimensions_request.py` — the focused tests; `src/glm_universal/tests/README.md` — its row; `src/glm_universal/tests/test_connected_machine.py` — its tool-module set gains `dimensions_request`.
* `studies/DIMENSIONS_ARISTOTLE_STUDY.md` — the register row for `RequestProject/` and the dated note.
* `source_material/INTAKE.yaml` — the `dimensions_aristotle` record: the study, the test and the next step.
* `STATUS.md`, `WORK.yaml`, `WHITEBOARD.md` — the round's record.

## 8. The result

Measured 21 December 2026 by `glm_universal.reasoning.dimensions_request.report`: **8 of 8 marks met** (R1–R8). The folder's bytes are unchanged (6 files, 66,396 bytes, digest `4e74555c039cda99ac751b2d1dc68348637cbeda1d1c37dc7fbf8f6569ede79a`).

### 8.1 The folder (R1)

The folder holds **6 files in 66,396 bytes**: 5 Lean files and one empty `.gitkeep`. The digest of §4.1 is `4e74555c…e79a` before and after the report. R1 is met.

### 8.2 The static Lean audit (R2)

| file | lines | declarations | header / namespace | imports | `native_decide` in code |
|---|---:|---:|---|---|---:|
| `Main.lean` | 24 | 0 | no `module`; none | `Mathlib` | 0 |
| `GLM/Bounds.lean` | 378 | 17 | `module`; `GLM` | `Mathlib` | 0 |
| `GLM/Golay.lean` | 136 | 23 | `module`; `GLM` | `RequestProject.GLM.Bounds` | 8 |
| `GLM/GolayOptimal.lean` | 384 | 34 | `module`; `GLM` | `RequestProject.GLM.Golay` | 0 |
| `GLM/Mirror.lean` | 486 | 25 | `module`; `GLM` | `RequestProject.GLM.GolayOptimal` | 0 |
| **total** | **1,408** | **99** | | | **8** |

On the stripped code all five files have **0 `sorry`**, **0 `admit`** and **0 custom `axiom`**. All eight `native_decide` sites are in `Golay.lean` (the unstripped text has 9 hits there, one in the docstring that names the idiom). `Main.lean` is a Lake root with `Mathlib` only and no declaration. R2 is met.

### 8.3 The docstring claims (R3)

Every backticked `GLM.<name>` in the docstrings is a declaration of the same file: `Bounds` 6 of 6, `GolayOptimal` 8 of 8, `Mirror` 8 of 8, missing none. The six objects the `Golay` docstring names (`golayRow`, `golayEncode`, `golaySyndrome`, `golayCode`, `golayLeader`, `golayDecode`) are all declared there (6 of 6). R3 is met.

### 8.4 The tree comparison (R4)

All four target paths are installed: `RequestProject/GLM/Bounds.lean`, `Golay.lean`, `GolayOptimal.lean` and `Mirror.lean` exist under `src/lean` (Phase 540). `AxiomAuditAll.lean` (440 import lines) imports all four of `RequestProject.GLM.Bounds`, `RequestProject.GLM.Golay`, `RequestProject.GLM.GolayOptimal` and `RequestProject.GLM.Mirror`. Of the 99 supplied declarations, **15 bare names** also occur in the rest of the tree (`Word`, `bscWeight_antitone`, `card_ball`, `card_weight4`, `dot`, `golayCode`, `golayGenPoly`, `golay_min_weight`, `golay_optimal`, `golay_weight_enumerator`, `leaderTable`, `negative_space_floor`, `sum_ball`, `supp`, `synIdx`), but each tree occurrence sits in another namespace (`GLM.Golay24`, `GLMKit`, `GLM.CubeMirror`, `GLM.CubeTax`, `GLM.LorentzianLift`, `GLM.HexRung`, `GLM.Rule30.Mathieu.Census`, `GLM.PythonSpeech`, `GLM.Relaxation`, `GLM.Golay.Abstract`), so there are **0 qualified-name clashes** against the supplied `GLM.<name>` names. The tree has 442 Lean files. R4 is met.

### 8.5 The headline overlap (R5)

| supplied headline | supplied file | tree status |
|---|---|---|
| `successProb_le_qpBound` | `Bounds.lean` | **new** (no tree declaration of that name) |
| `card_mul_ballVol_le_side_info` | `Bounds.lean` | **new** |
| `golay_optimal` | `GolayOptimal.lean` | already proved: `DesignedSubstrate.lean` `GLM.Golay24.golay_optimal` |
| `negative_space_floor` | `GolayOptimal.lean` | already proved: `DesignedSubstrate.lean` `GLM.Golay24.negative_space_floor` |
| `weight4_resolvable_le` | `GolayOptimal.lean` | already proved: `DesignedSubstrate.lean` `GLM.Golay24.weight4_resolved_le_4096` |
| `golay_weight_enumerator` | `GolayOptimal.lean` | already proved: `GolayWeightEnum.lean` `GLM.Golay24.golay_weight_enumerator` |
| `side_info_floor_universal` | `Mirror.lean` | **new** |
| `golay_side_info_needs_six` | `Mirror.lean` | **new** |

**4 of 8** headline results are already proved in the tree, and **4 are new**. The tree's own Golay files are present: `DesignedSubstrate.lean` (499 lines, 29 declarations), `Golay/Code.lean` (149, 21), `Golay/Sextet.lean` (418, 39), `Golay/Census.lean` (274, 19), `Golay/CubeMirror.lean` (195, 15), `GolayWeightEnum.lean` (280, 30) and `ProtectedTag.lean` (249, 21). R5 is met.

### 8.6 The exact arithmetic (R6)

Every finite claim holds exactly: the weight enumerator `{0:1, 8:759, 12:2576, 16:759, 24:1}` sums to **4,096**; `C(24, 0..4)` is `[1, 24, 276, 2024, 10626]`; the words of weight at most 3 number **2,325**; `10,626 = 6 × 1,771`; `4096 × 1771 = 2²⁴ − 4096 × 2325 = 7,254,016`; `2²⁴ = 16,777,216`; the negative-space share is exactly **`1771/4096`** (43.2373 %, shown as `43.24 %` by rounding to 2 places and `43.2 %` per-mille); the weight-4 corrected share is `4096 × 1771 / (4096 × 10626) = 1771/10626 = 1/6` of 43,524,096 pairs; 4 observations cost 2 bits and 6 cost 3 bits; the strings `43.24`, `43.2`, `4 possible observation values`, `2 bits` and `3 bits` occur. R6 is met.

### 8.7 The placement reading (R7)

The four target paths are installed and audited; the item's `lean-toolchain` and the tree's both read `leanprover/lean4:v4.28.0`; the item root carries `lakefile.toml` and `lake-manifest.json`; `Main.lean` has 0 declarations and imports `Mathlib` only; the tree has no root `Main.lean` and no `GLM/Main.lean`; the tree's 442 Lean files and 440 `AxiomAuditAll.lean` imports are recorded. Files installed is True and no Lean verification is claimed. R7 is met.

### 8.8 Reachability and integrity (R8)

`tool dimensions request [files|lean|claims|numbers|place]` prints the marks first; `tools dimensions-request [what] [--json]` answers in text and JSON; four English routes reach the tool; the answer is read through `src/GLM.py -q "show the dimensions request"`; `tests/test_dimensions_request.py` has 10 tests and passes; the new module has `module_float_sites == {}` and `module_certain_float_divisions == ()`; the supplied folder is unchanged; the register row in `DIMENSIONS_ARISTOTLE_STUDY.md` moves `RequestProject/` from `named` to `taken`; the item stays at *tested*; no held check ran, no stored measurement was retaken and no Lean verification is claimed. R8 is met.

### 8.9 What this means for the GLM, and the next development tasks

What the folder gives: a statically sound, self-contained Lean development of the Golay substrate — the parameter-free bounds for any binary code and decoder (`Bounds.lean`), the Golay code with its decoder (`Golay.lean`), the optimality theorem (`GolayOptimal.lean`) and the sextet negative space with the side-information floor (`Mirror.lean`). What the tree already holds: the optimality theorem, the negative-space floor, the weight-4 ceiling and the weight enumerator, proved in the tree's own idiom as `GLM.Golay24.*` (`DesignedSubstrate.lean`, `GolayWeightEnum.lean`), plus the sextet structure (`Golay/Sextet.lean`) and the seven-bit tag (`ProtectedTag.lean`). What is genuinely new: the parameter-free bounds (`successProb_le_qpBound`, `card_mul_ballVol_le_side_info`, the sphere-packing and negative-space inequalities) and the side-information floor and six-value necessity/sufficiency (`side_info_floor_universal`, `golay_side_info_needs_six`).

**Next development tasks.**

1. Do not claim the folder's files are in the tree or built. If the owner wants them added, place the four modules under `src/lean/RequestProject/GLM/` in the chain and add their imports to `AxiomAuditAll.lean`; the paths are free, the toolchain matches and there is no qualified-name clash. The owner's `scripts/rebuild_lean.sh` and `intake confirm-build` are the build that would confirm them; keep the item at *tested* until then.
2. Prefer a port of the **new** parts only: the parameter-free `Bounds` results and the `Mirror` side-information results, written in the tree's own `GLM.Golay24` idiom, rather than restating the four results the tree already proves.
3. Keep `tool dimensions request` as the audit surface: `claims` shows the tree overlap, `numbers` the exact arithmetic, `place` the free paths and toolchain, and `lean` the static reading of the five files.
4. The other remaining named folder in the ToDo items is `cent_compiler_v12/tests`; the other named folders of the item-depth census belong to absorbed items. The standing checks stay held, and the owner's Lean build remains open.

### 8.10 The development plan from here

**Checked off (done):**

* **P0 repair:** done (`cb64b00`); the five modules compile and the CLI answers.
* **P1 gates green:** done; the duplicate files were filed or removed, the new intake items were registered, `lean_to_add` was moved out of the build tree, the manifests were synced and `lean_check` reports OK (0 errors).
* **P3 workflow:** done (Phase 188, `ITERATION_LANE_STUDY`): the workspace offers 8 CPUs, `default_jobs()` is the affinity count capped at 8, the evaluation runs 237 of 237 at eight jobs; the venv and the outside-the-tree logs are the rule.
* **The standing hold:** the owner's hold on the corpus checks, cache census, pinned takes and sign-off gates is in place since 12 December 2026; rounds run only the focused test and `tools dates`, and the hold is respected in every study.
* **Supplied-item rounds closed so far:** `leechlean` — 4 folders taken (`3_leech_bridge`, `leechlean/`, `demo/`, `2_LEECHLEAN_STUDY`), item at *Lean written*; `dimensions_aristotle` — all 10 folders taken including `RequestProject/` this round, item at *tested*; `exact_arithmetic_study` — both folder reads taken, *Lean written*; `wobble` — folder `Exact Integer Wobble/` taken, *Lean written*; `catenary_hodge_package` — all folders taken, *tested*; `hidden_memory` — longer-walk follow-up done, *tested*; `erdos_lefttosolve_study` — Lane A done, *tested*; `rgb_study` — both folders taken and stored-result questions answered, *study drafted*; `HISTORY_RECORDED_NOW_V4_STUDY` — Phases 1, 2, 3 and 5 audited, Phase 1 query loop closed, *study drafted*; `formula_wheel` — operator layers done (priorities 2 and 5 deferred); `spatial_arithmetic_study` — four of six marks, *Lean written*; `cent_compiler_v12` — parked at *Lean written* on the owner build and two optional compiler wiring items; `squares_in_squares`, `pirg_lattice`, `hiding_in_floats`, `ARC_AGI` — absorbed with their own studies, some named folders left in the census.

**To come (open):**

* **P2 Lean (set aside by the owner as too large for this workspace):** `scripts/rebuild_lean.sh` and `intake confirm-build` for the items at *Lean written* (`leechlean`, `exact_arithmetic_study`, `wobble`, `spatial_arithmetic_study`, `cent_compiler_v12`, and others) and for the newly read `RequestProject/` files. No Lean verification is claimed here.
* **P4 intake (remaining folder reads):** the one in-scope named folder still unread is `cent_compiler_v12/tests`; the other six named folders in the depth census belong to absorbed items (`squares_in_squares/scripts`, `pirg_lattice/core`, three in `hiding_in_floats`, `ARC_AGI/04`). The items at *study drafted* have no local work open here: `HISTORY_RECORDED_NOW_V4_STUDY` has all four parts audited and waits on an owner decision about a new text-to-carrier wording layer; `formula_wheel` waits on calibrated VNA traces and the owner Lean build; `rgb_study` records missing supplied material and measurements in its own next step. `ubp_system_kb` and `ubp_lang_kb_combined_v4` are on hold by the owner's instruction of 16 December 2026 and are not work items. The items at *Lean written* wait on the owner's Lean build, which the owner has set aside here as too large for this workspace. The next development work is therefore the reasoning gaps in `AIM.md` and `BUILD_ORDER.md`, not more folder reads.
* **P5 use (open):** the chat surface's carriers the evaluation questions name; the evaluation cases that cover each new tool are added as each round lands one.
* **P6 refine (ongoing):** every round moves derive, address or refuse under a declared perturbation, and the paper is updated in the same round.
* **Owner questions still open:** release of the standing checks (Q-002) and the Lean build record (Q-003).

### 8.11 Deviations and notes

* The kind of the empty `.gitkeep` is recorded as `gitkeep` (the pathlib suffix of a dotfile is empty; the file name is used instead), matching §4.1.
* `43.2` is a substring of `43.24` in `GolayOptimal.lean`; the report also computes the per-mille floor `432` and the two-decimal rounding `4324` from the exact fraction `1771/4096`.
* A mapped headline result is matched to the tree's declaration by the tree file and name given in `HEADLINES`; the match is by name and file, not a re-proof of the statement.
* No supplied file is edited; `source_material/INTAKE.yaml` is the only file changed under `source_material/`.
* `studies/DIMENSIONS_REQUEST_STUDY.yaml` is regenerated by `glm_universal.corpus.study_manifest --sync` after this section is written.

## 9. Installation (Phase 540, 31 December 2026)

The four supplied modules are installed verbatim from `source_material/ToDo/dimensions_aristotle/RequestProject/GLM/` at `src/lean/RequestProject/GLM/Bounds.lean`, `Golay.lean`, `GolayOptimal.lean` and `Mirror.lean`, each with a D17 date line in its docstring; the supplied copies stay byte-identical. `AxiomAuditAll.lean` imports the four modules in sorted order (440 import lines). `python -m glm_universal.lean_check` reports the Lean tree OK (440 files, 185 module files, 9,934 declarations, 0 `sorry`). `dimensions_request.report()` reads the installed state: marks R1–R8 met 8/8, target paths free 0/4, installed and audited True, 15 bare-name overlaps against the rest of the tree, 0 qualified-name clashes, 442 tree Lean files. `tests/test_dimensions_request.py` passes 10 tests; `intake retest dimensions_aristotle` records the current fingerprints and `intake advance dimensions_aristotle lean_written` moves the item from *tested* to *Lean written*. No Lean build or Lean verification is claimed: the owner's `scripts/rebuild_lean.sh` record and `intake confirm-build` remain outstanding.
