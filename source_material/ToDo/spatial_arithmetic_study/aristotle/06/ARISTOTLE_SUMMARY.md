# Summary of changes for run 81055f88-6a3f-48f9-9907-8440c8bb1416
Completed the MOG–Golay–Leech investigation and added a reproducible implementation.

### Added
- `MOG_GOLAY_LEECH.md`: explains how the MOG, extended binary Golay code, and Leech lattice share 24 coordinate labels while remaining distinct structures.
- `mog_leech.py`: implements reversible 4×6 addresses for the proposed layers:
  - bits 0–5: Mirrors / colour fingerprint
  - bits 6–11: Information / position topology
  - bits 12–17: Activation / spatial context
  - bits 18–23: Potential / relational fingerprint
- `mog_leech_results.json`: checked results from the complete finite investigation.

### Main findings
- A bit can be assigned a stable 24D coordinate address `(bit, row, column, layer)`, but an individual bit or unit axis is not itself a Leech-lattice point. Leech validity belongs to a complete 24-coordinate tuple satisfying global congruence conditions.
- Golay `[24,12,8]` coding provides 12 independent information bits and 12 parity bits, uniquely correcting up to three bit errors. It cannot simultaneously protect 24 independent semantic bits within one 24-bit codeword.
- All 2,325 error patterns of weights 0–3 were checked successfully. Distance-four decoding can be ambiguous: the documentation explains the six-way nearest-codeword ties found in 1,771 deep-hole cosets.
- The 759 Golay octads provide the local relational system around each coordinate: every coordinate occurs in exactly 253 octads, and every coordinate pair occurs together in exactly 77 octads.
- All 196,560 minimal Leech vectors were generated and checked using exact integer arithmetic:
  - 1,104 pair-supported vectors,
  - 97,152 octad-supported vectors,
  - 98,304 Golay-sign vectors.
  They are all distinct, satisfy the implemented Leech congruence test, and have actual squared norm 4.
- The report records every octad intersection profile across the four proposed six-bit layers.

### Important modeling distinction
The proposed four-layer arrangement is implemented as a clear row-major MOG lens. The documentation notes that identifying it with a particular canonical Curtis/Conway MOG convention requires publishing the corresponding coordinate permutation and hexacode convention. The semantic layer names remain application metadata; Golay and Leech constraints couple coordinates across those layers.

### Formal and executable verification
- Extended `RequestProject/Main.lean` with proved address-roundtrip and minimal-vector-family count theorems.
- Lean builds without `sorry`, `admit`, or added axioms.
- Python compilation and the new exhaustive self-tests pass.
- Existing Spatial Arithmetic, Golay dimension, and TGIC tests continue to pass.

Run the investigation with:
```bash
python mog_leech.py --self-test --json mog_leech_results.json
```

All changes were committed and pushed in commit `bc557ae`.

# Summary of changes for run 081d69b2-b876-45b0-9549-32a234932a3b
Completed the Dimension Mapping refinement and added a reproducible, neutral mathematical treatment of the Golay study.

### Added
- `DIMENSION_MAP.md` — a clear map of dimensions, rank, coordinate lenses, Boolean operations, nearest-codeword structure, descent, symmetry, observer effects, rendering lenses, and the continuous/discrete boundary.
- `dimension_mapping.py` — deterministic analysis covering all 4096 codewords, all 4096 syndrome cosets, and every ordered pair in each prefix projection image.
- `dimension_mapping_results.json` — complete generated results, including exact counts and seeded coordinate-subset sensitivity data.

### Resolved investigations
- **Nearest codewords:** exhaustive over all `2^24` vectors via their 4096 cosets. The covering radius is 4. There are 2,325 cosets with a unique nearest codeword and 1,771 distance-4 cosets with six equally nearest codewords.
- **Greedy descent:** under the precisely defined syndrome-weight rule, every syndrome class reaches zero. The maximum is 6 steps; the exact mean is `4005/1024 = 3.9111328125`. Thus “about four steps” is valid as a mean for this rule, but not as a universal four-step bound.
- **Boolean operations:** AND, OR, and XOR are reported side by side. XOR closure is always 1 because projected images are linear spaces. AND and OR closure coincide and fall after the selected 12-coordinate prefix ceases to fill its ambient cube.
- **Observer/lens effect:** coordinate set, ordering, blocks, thresholds, and rendering transforms are now explicitly part of each result. Seeded subset tests demonstrate that ambient dimension alone does not determine rank or closure.
- **Symmetry:** distinguished ambient Hamming symmetry, code-preserving coordinate symmetry, and observer-lens symmetry. Orthographic and perspective views are documented as rendering transforms that do not alter the underlying binary code.
- **Fixed 3×8 observer:** replaced the incorrect uniform null with the exact block probabilities `P(H)=163/256` and `P(L)=93/256`. The resulting exact Pearson statistic is approximately `133.7389`, indicating departure from that ambient null for this specified lens—not spontaneous physical symmetry breaking.

### Updated existing code
- `ldp_nrci.py` now computes exact nearest-codeword distance over all 4096 codewords instead of sampling 300.
- Added strict 24-bit input validation and reproducible seeded reports.
- Retained historical API names for compatibility while clarifying that “mass,” “energy,” and “collision” denote model quantities and analogies rather than physical identities.
- Updated `README.md` with the new map and reproduction instructions.

### Formal verification
Extended `RequestProject/Main.lean` with proofs that common XOR translation preserves Hamming support and Hamming distance, supporting the coset reduction used by the exhaustive analysis. The Lean project builds without `sorry`, `admit`, or added axioms; theorem dependencies contain only accepted foundational axioms.

### Validation
- All Python files compile.
- Dimension projection and dimension mapping self-tests pass.
- Spatial Arithmetic’s 13 test groups pass.
- TGIC integrated tests pass.
- Exact-distance, invalid-input, and seeded-reproducibility checks pass.
- All work was committed and pushed in commit `fa45af5`.

# Summary of changes for run 64884d9c-cfb8-4023-b9cd-451d504d7171
Completed a rigorous audit of the Dimension Projection study.

### Added
- `dimension_projection.py`: an exact, deterministic analyzer for coordinate projections (puncturing) of the extended binary Golay code.
- `dimension_projection_results.json`: reproducible results with ranks, image sizes, fibre sizes, surjectivity, minimum projected weights, weight distributions, and exact AND-closure counts.
- `DIMENSION_PROJECTION_REVIEW.md`: a detailed review explaining what is valid, what is coordinate-dependent, and which earlier physical/Hodge interpretations are unsupported.

### Main finding
The sharp change after 12 retained coordinates is a genuine change in the selected AND-closure statistic, but it has a direct algebraic explanation—not evidence by itself of a physical phase transition. For the selected prefix projections, dimensions through 12 map onto the entire binary cube, making AND closure automatically 1. At 14 coordinates and above, the 4096 projected words form a proper subset of the ambient cube, so closure falls.

The exact prefix closure rates are:
- 4–12 coordinates: `1.0`
- 14: `0.258056641`
- 16: `0.075317383`
- 18: `0.026885986`
- 20: `0.012603760`
- 22: `0.007774353`
- 24: `0.006893158`

The review also identifies coordinate-subset sensitivity, the incorrect uniform null used by the old symmetry test, sampled-nearest-codeword errors, an invalid forbidden-gap calculation, missing `ldp_nrci` dependency, unseeded experiments, and unsupported claims about physical gravity, topology, and the Hodge conjecture.

### Formal verification
Extended `RequestProject/Main.lean` with proofs that coordinate projection:
- commutes with XOR,
- composes correctly,
- cannot increase Hamming weight when coordinates are selected injectively.

All Lean proofs build without `sorry`, `admit`, or unapproved axioms. Python compilation succeeds, the new deterministic projection tests pass, all Spatial Arithmetic tests pass, and the TGIC integrated tests pass. All work was committed and pushed.

# Summary of changes for run 4fc9b92c-355b-4969-b017-f54b648e1b12
Completed the review and integration into `tgic_v3.py`.

### Updated `tgic_v3.py`
- Preserved the top-down Golay-code filtering and experimental GF(4) projection.
- Added a self-contained bottom-up `RuneCube369` model with clearly documented rules:
  - 3 axis blocks and their Hamming-balance score.
  - 6 directed faces represented by symmetric AND/XOR/OR transforms.
  - A 9-neighbour pressure limit that correctly excludes the target node itself.
- Added immutable `RuneNode` states and a deterministic `TGICSimulator` for multi-node interaction.
- Integrated all nine legacy local interaction terms using exact `Fraction` arithmetic.
- Added spatially aware relational pull based on both squared coordinate distance and Hamming similarity. It is explicitly documented as a bounded simulation rule, not Newtonian gravity.
- Whole-system energy is now compared during transitions, accounting for the changed node’s effect on every other node.
- Golay snapping occurs only when the decoder certifies the result as correctable.
- Added strict validation for 24-bit states, coordinates, phases, and equal-length binary operations.
- Corrected the older “homology jump” description: XOR with an octad moves between Golay codewords, not between Golay cosets.
- Clearly distinguished exact Golay computations from heuristic MOG/Hodge/physical analogies.

### Review finding
The supplied `ubp_tgic_engine.py` cannot process a non-empty state in this checkout: its missing optional core dependency leaves `LEECH_ENGINE` undefined. The working portions were therefore integrated against the available engines in `ubp_unified_v5.py`; the old file remains unchanged as source material.

### Documentation
Expanded `README.md` with the architecture, precise 3-6-9 interpretation, relational formula, API examples, limitations, and validation instructions.

### Verification
- All Python files compile.
- Integrated TGIC checks pass, covering Golay counts and weight distribution, round trips, axis/face logic, all eight local XYZ patterns, neighbour pressure, relational distance behavior, deterministic transitions, empty states, and invalid inputs.
- Existing Spatial Arithmetic tests still pass all 13 groups.
- Both Lean files compile, with no `sorry`, `admit`, or added axioms.
- Changes were committed and pushed in commit `1c4be88`.

# Summary of changes for run 852a73ea-b2ff-4183-a296-418ba442bc13
Completed the “complete unit” extension and review.

### `spatial_arithmetic.py`
Implemented all six requested areas:
1. **Expression trees and parentheses** — exact parsing/evaluation with explicit binary-tree topology.
2. **Rational geometry** — reduced fractions encoded as oriented numerator/denominator polygon pairs, with reversal and zero-denominator checks.
3. **Noisy scans** — calibrated edge scale, relative tolerances, and robust recovery of complete perturbed cycles; incomplete/ambiguous scans are rejected rather than guessed.
4. **Spatial indexing** — unit-edge discovery now uses a 3-D uniform spatial hash instead of unconditional quadratic all-pairs detection.
5. **CAD interchange** — authoritative JSON scene serialization plus Wavefront OBJ export for Blender.
6. **Complex EML** — `eml_complex` uses the principal logarithm branch, documented as `Arg ∈ (-π, π]`, with the non-positive real branch cut and zero rejected.

Added CLI support for parenthesized evaluation, complex EML, and JSON/OBJ export. Expanded the deterministic self-test suite; all 13 test groups pass.

### Companion review
- `tgic_v3.py`: verified its expected Golay counts and round trip, made randomized diagnostics reproducible, and replaced bare exception handlers.
- `ldp_codec.py`: corrected a substantive accounting issue. Its 10-bit fingerprint is many-to-one and cannot reconstruct exact integers by itself, so the earlier claimed compression omitted the required member codebook. The API remains compatible, but documentation and figures now honestly describe grouping/storage overhead and validate ranges/types.
- `ubp_unified_v5.py`: left unchanged as requested; its supplied 37-problem run completed successfully.
- `Y.txt`: reviewed critically. `PAPER.md` records that its basic algebraic identities are valid, while uniqueness is only relative to a candidate list, physical claims need independent experiments, and `π + 2/π` is a sum—not an arithmetic mean.

### Documentation and verification
Replaced `PAPER.md` with concise documentation of the complete unit, APIs, formulas, limitations, noisy-scan policy, Blender workflow, complex-log branch, and companion findings.

Python compilation succeeds for all four scripts. The Spatial Arithmetic tests and TGIC checks pass. The Lean project builds successfully with no `sorry`, `admit`, or added axioms; checked the existing core theorems’ dependencies as well.

# Summary of changes for run 1524703a-2b12-41b0-82fb-c93cd66510a3
Completed a full review and rebuild of the project.

### `spatial_arithmetic.py`
- Replaced the previous implementation with a smaller, documented geometry-based codec.
- Signed integers are encoded as rotated regular unit-edge polygons; vertex count carries magnitude and sign.
- Operators are encoded using size-independent clearances between polygon bounds.
- Added strict cycle validation and explicit rejection of malformed geometry or unsupported expression syntax.
- Supports signed integers, `+`, `-`, `*`, `/`, standard precedence, and exact rational division using `Fraction`.
- Added a separately validated real-domain `eml(x, y) = exp(x) - log(y)` function.
- Added robust CLI handling and deterministic built-in tests.
- Retained compatibility aliases for `make_3d_cycle` and `natural_divide` while documenting their precise meanings.

### `PAPER.md`
- Rewrote the documentation into a concise, accurate description of the actual method.
- Clearly distinguishes geometric encoding from arithmetic evaluation.
- Corrects the previous claims that polygon radius is logarithmic/exponential, that radius ratios perform exact division, and that the entire observer is coordinate-free.
- Documents formulas, operator spacing, tolerances, limitations, usage, API, tests, and possible future extensions.

### Formal verification
- Added Lean proofs in `RequestProject/Main.lean` for the node-count addition identity, injectivity of the non-negative encoding, and basic EML identities.
- The Lean project builds successfully with no `sorry`, `admit`, or added axioms.

### Validation performed
- Python compilation succeeds.
- All built-in Python checks pass: signed round trips, unit edges, geometric scene decoding, all four operations, precedence, exact fractions, pairwise centroid distance, node-count addition, EML domain handling, and invalid-input rejection.
- Example outputs verified, including `3 + 4 * 5 = 23` and `7 DIVIDE 3 = 7/3`.