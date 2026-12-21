# Folder design-track — the Golay sextet mirror, design records and void records, audited exactly

## Tier 0 — the coarse read

**Question.** Does folder `design-track/` of the supplied `dimensions_aristotle` item — its Golay benchmark, sextet mirror, clarification protocols, head-to-head records and void records — give the GLM exact instruments, and do its finite combinatorial claims hold on the tree's own Golay substrate?

**Verdict.** To be measured at close.

**Deciding figure.** To be measured at close.

**Recomputed by.** `glm_universal.substrate.design_track.audit`

*Tier 0 is a coarse read of what follows, never a claim of its own: the verdict and the figure above are grounded in the body below, and `glm_universal.corpus.checks.tier_report` fails if they stop being.*

---

*Created 21 December 2026 by the intake round of Phase 423 (directives D23 and D7): the pre-registration of the D23 folder read of `dimensions_aristotle/design-track/`, written before any module of the round exists. It follows the earlier folder reads of `dimensions_aristotle` (the six sorties, `explorations/`, `phantom-hunt-certrep/` and `lattice_studies/`).*

## 0. What this document is

A **pre-registration** for one folder read under D23. The supplied item `dimensions_aristotle` is at *tested* in `source_material/INTAKE.yaml`; its parent study [`DIMENSIONS_ARISTOTLE_STUDY.md`](DIMENSIONS_ARISTOTLE_STUDY.md) lists the folder `design-track/` as `named`, and the nested copy in `lattice_studies/` was hashed and its CSV/JSON counts read in [`DIMENSIONS_LATTICE_STUDIES_STUDY.md`](DIMENSIONS_LATTICE_STUDIES_STUDY.md). This round reads the top-level folder: 23 files — 4 Python, 5 JSON, 6 CSV, 3 Markdown, 4 text and one HTML. The module and tests are written after this pre-registration; §8 is written after the measurement.

The item is [`source_material/ToDo/dimensions_aristotle`](../source_material/ToDo/dimensions_aristotle) (kind: full study). Folder `design-track/` holds 23 files and 879,674 bytes: 4 Python, 5 JSON, 6 CSV, 3 Markdown, 4 text, 1 HTML. Its non-cache folder digest, with a null byte between the relative path and the SHA-256 of each file in sorted path order, is `701f78bd8e9fdac17b5bcbba62f1ae2476a10b147117e87f3a3fa5daaec4e15d`.

## 1. What the folder offers, and what is taken

The folder offers the design-track record for exact constraint completion under bounded corruption:

* **`golay_benchmark.py`** and **`results.json`.** The cyclic `[24,12,8]` Golay construction from `g(x) = x^11+x^9+x^7+x^6+x^5+x+1`; 26 construction anchors; the coset leader census, the 1,771 sextets, the three-system agreement on the 12,951-word workload, the clarification arms and the symmetry scope.
* **`mirror_benchmark.py`** and **`mirror_results.json`.** The sextet mirror as the negative-space system: 1,771 of 4,096 cosets, the weight atlas, the 1,771×6 tetrad card, the 77 orbits of 23 and 22 checks.
* **`mirror_headtohead.py`** and **`headtohead_results.json`.** The Arm-A parity-query audit: the seven-incidence delivered protocol with its two dead branches, the corrected nine-incidence protocol on labels `{1..6}` with excluded `{0,7}`, the single/double/triple-flip profiles, the identity and cost records, and 22 checks.
* **`clarification_costs.csv`, `coset_catalog.csv`, `mirror_sextets.csv`, `void_hole_candidates.csv`.** The 1,771 clarification rows, the 4,096 coset rows, the 1,771 sextet rows and the 16 hole candidates.
* **`void_complex.py`, `void_complex_results.json`, `void_complex_verification_log.txt`, `Void-Complex_Protocol_v1.md`.** The void-complex records: 16 hole types, 43 stored checks, the M24 order erratum `311,351,040 -> 244,823,040` and the protocol.
* **`census23/`.** The 16 corrected hole candidates, the audit JSON with the delivered-formula mismatch and three checks, the log, the HTML figure and protocol v1.1.
* **`claims.csv` and `PROVENANCE-LEDGER.md`.** The 80-row evidence ledger and the provenance rules.

**Taken this round, after exact verification:**

* the folder census and snapshot, with no supplied edit and no cache;
* the cyclic Golay code constructed from its generator polynomial: 4,096 codewords, the weight enumerator, self-duality, minimum distances 8 and 7, and the perfect-code identity;
* the full syndrome and coset count over all 12,951 patterns of weight at most 4: the 4,096 syndromes, the leader-weight histogram, the 1,771 weight-4 cosets with six leaders each, and the sextet algebra (six disjoint tetrads covering 24, pairwise unions octads, XOR all equal to the all-ones word);
* the stored coset, sextet, clarification and hole CSVs checked against the derived objects where exact, with their column counts and row sets;
* the correction protocol's exact arithmetic: Lemma EIO on all 10,626 tetrad hypotheses, the 3-bit Arm-A matrix on labels `{1..6}`, Arm-B worst case 5, and the corrected head-to-head profile: seven incidences and 7,084/31,878 single-flip detections in v1; nine incidences, 10,626 single-flip detections (1/3), 10,626 double-flip flags (1/3), and the silent triple-flip swap `j -> 5-j` in v2;
* the stored check counts and record consistency for the mirror, head-to-head, void complex and census23 erratum, with their geometry and cost counters named as stored records that are not re-derived here.

**Left open and not taken:** the void-complex geometry (16 hole representatives, diagrams, adjacency, group action) and the census23 lattice calculation are stored records; this round checks their records and errata, not the geometry. The op/latency counters, operation-cost claims, storage-latency Pareto claims and wall-clock `time_s` values are not re-measured. The six Lean files of `RequestProject/` and `the owner-side Lean build` stay untouched; no held check or stored-measurement retake runs.

## 2. The questions

* **Q1.** What are the 23 files of folder `design-track/`, and is its snapshot unchanged after the round?
* **Q2.** Does the supplied generator polynomial build the extended Golay code with the claimed enumerator, self-duality, minimum distances and perfect-code identity?
* **Q3.** Does the exact syndrome census give 4,096 cosets, the leader histogram `{0:1, 1:24, 2:276, 3:2024, 4:1771}`, 1,771 sextets of six disjoint tetrads each, and do the stored CSVs match?
* **Q4.** Do the clarification arms and Lemma EIO hold exactly, and do the 3-bit parity matrix, Arm-B worst case and Arm-C labels match the stored records?
* **Q5.** Does the delivered Arm-A matrix have the stated seven-incidence defect, and does the corrected `{1..6}` matrix have the stated nine incidences and flip profile?
* **Q6.** Are the stored check sets, hole records and M24 erratum internally consistent, and which parts remain stored records rather than re-derived geometry?
* **Q7.** What do the supplied Python files scan as, and which wall-clock, cost and geometry claims are refused?
* **Q8.** Does the audit reach the GLM through one tool with English routes and a CLI, with all marks first?

## 3. The marks, declared before the code

| Mark | What is measured | Met when |
|---|---|---|
| **F1** | folder snapshot and hygiene | 23 files: 4 Python, 5 JSON, 6 CSV, 3 Markdown, 4 text, 1 HTML; 879,674 bytes; SHA-256 `701f78bd...e15d`; no cache; unchanged after the audit; no supplied byte edited |
| **F2** | cyclic Golay code | `g(x)` divides `x^23+1` over F2; the cyclic construction plus extension gives 4,096 distinct codewords with weight enumerator `{0:1, 8:759, 12:2576, 16:759, 24:1}`; self-dual; minimum distance 8; punctured minimum distance 7; `4096 * sum_{i<=3} C(23,i) = 2^23`; the tree's Golay enumerator agrees |
| **F3** | cosets and sextets | all 4,096 syndromes are attained by weight-4-or-less patterns; the leader histogram is `{0:1, 1:24, 2:276, 3:2024, 4:1771}`; each of the 1,771 weight-4 cosets has exactly 6 leaders; every sextet's six tetrads are disjoint, cover 24, have octad pairwise unions, and XOR to all-ones; `coset_catalog.csv` and `mirror_sextets.csv` match the derived leaders and structure; 77 orbit ids of size 23; canonical octad profile `15 / 384 / 360` |
| **F4** | clarification arms | 1,771 sextets × 6 hypotheses = 10,626; Lemma EIO parity is zero on all 10,626 cases; the 3-bit label matrix on `{1..6}` distinguishes all six branches with 3 observations, 3 bits, 1 round and 9 touches; Arm B worst case is 5 for every sextet; Arm C uses 0 observations and 3 bits; `clarification_costs.csv` and `results.json` clarification fields agree |
| **F5** | head-to-head Arm-A protocols | v1 labels `{0..5}` with excluded `{6,7}`: 7 incidences, 5 coordinates, detection 7,084/31,878 = 22.2222%, per branch `[0,0,1771,1771,1771,1771]`; v2 labels `{1..6}` with excluded `{0,7}`: 9 incidences, 6 coordinates, selection 10,626, single detection 10,626 (1/3), double flags 10,626 (1/3), triple detection 0 and silent swap `j -> 5-j`; stored JSON agrees |
| **F6** | stored records and errata | stored check counts are 26/26, 22/22, 22/22, 43/43 and 3/3; `claims.csv` has 80 rows; 6 CSV row counts are 80, 1,771, 4,096, 1,771, 16 and 16; 16 hole rows join across the two CSVs and JSON; 244,823,040 = `2^10 * 3^3 * 5 * 7 * 11 * 23` and is the corrected order in the record; census23 corrects 98304 delivered mismatches to 0, changes 14 of 16 classes, and all 16 corrected rows are rank-24 `A1^24` vertices; the geometry is named as stored, not re-derived |
| **F7** | controls and refusals | all 4 supplied Python files parse, have 0 float literals, 0 `float()` calls, no numpy/random import; the new module has 0 float sites and imports no supplied module; wall-clock `time_s`, op/latency counters, void/census geometry and the protocol v1 M24 statement are refused as re-derived facts; no held check and no Lean verification |
| **F8** | GLM surface and tests | `tool design track` with English routes and `tools design-track --json` answer with marks F1-F8 first; focused tests pass; the study manifest, folder register and records agree |

## 4. Controls

* **Polynomial control.** The cyclic code is built by polynomial multiplication modulo `x^23+1` over F2; a wrong generator or a missing parity bit fails the weight enumerator and self-duality checks.
* **Coset control.** All 12,951 error patterns of weight at most 4 are enumerated; the syndromes must hit all 4,096 values, and the leader histogram must close to 4,096.
* **Sextet control.** Each weight-4 coset must have exactly six leaders; disjointness, cover of 24, octad pairwise unions and XOR-to-all-ones are checked on every sextet, not sampled.
* **CSV control.** The stored coset, sextet, clarification and hole CSVs are read with columns and row counts checked; where a derived value exists, the CSV row must equal it.
* **Protocol control.** The Arm-A label matrices are tested twice, once with labels `{0..5}` and once with `{1..6}`; a wrong label set or a wrong excluded pair fails the incidence and flip-profile checks.
* **Topology/geometry control.** The void-complex and census23 geometry is not re-run; the round checks the records, the erratum arithmetic and the corrected CSV/JSON agreement, and marks those geometry claims as stored.
* **Exactness and snapshot controls.** The new module is scanned for float sites; the folder digest before and after the audit is compared; no supplied module is imported and no `__pycache__` is created.

## 5. Lean obligations

No Lean file is written this round. The finite combinatorial claims are integer statements verified by execution; no Lean verification is claimed. The supplied Lean files under `RequestProject/` and the owner's `scripts/rebuild_lean.sh` stay as they are.

## 6. What this round does not do

* It does not edit, rename, date or add a file under `source_material/`; it does not create `__pycache__` there; it does not import a supplied Python module.
* It does not rerun the supplied scripts, the void-complex geometry, the census23 lattice calculation or any stored measurement retake.
* It does not run a held check, the corpus cache check/refresh/write/remeasure, a pinned take or a sign-off gate.
* It does not measure op or latency counts, validate the Pareto frontier, or claim the void-complex geometry independently reproduced.
* It does not claim Lean verification and does not change the item's *tested* stage or its `helps` disposition.

## 7. Files

* The supplied folder: `source_material/ToDo/dimensions_aristotle/design-track/` (read only).
* The audit module: `src/glm_universal/substrate/design_track.py`.
* The GLM surface: `src/glm_universal/runtime/toolbox.py` (`tool design track` and English routes) and `src/glm_universal/tools.py` (`tools design-track`).
* The tests: `src/glm_universal/tests/test_design_track.py`; its row in `src/glm_universal/tests/README.md`; the literal module set in `src/glm_universal/tests/test_connected_machine.py`.
* The study: `studies/DESIGN_TRACK_STUDY.md` and its manifest `studies/DESIGN_TRACK_STUDY.yaml`.
* The register and records: `studies/DIMENSIONS_ARISTOTLE_STUDY.md` (folder `design-track/` `named` to `taken` and manifest sync), `source_material/INTAKE.yaml` (`dimensions_aristotle` evidence and next step), `WORK.yaml`, `STATUS.md`, `WHITEBOARD.md`.

## 8. The measurement

To be recorded after the module and tests exist.
