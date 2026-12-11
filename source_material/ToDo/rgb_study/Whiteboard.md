# CubeCode RGB study whiteboard

## Project position

CubeCode RGB is an experimental exact working space for data storage, addressing, retrieval, and analysis. It uses a 256 × 256 × 256 RGB address space and attaches explicit relations for proximity, position, shape, context, and observed history.

The image address-prediction system is the first working function built on that space. Images are the current real-data test environment because they exercise colour, position, repetition, edges, texture, and large address populations. The predictor is a measurement instrument for the working space, not the complete definition of the project.

The system is being developed as an inspect-plan-build-test loop. It is not being presented as a universal image codec or a general law of coding.

## Current tested state

- Real-image validation uses the dpisha image at width 256.
- RGB colours are packed as exact 24-bit integers.
- The fallback policy uses RGB[224] + shape[16] + sparse[16] + atlas fill.
- The current production entry point is `scripts/tct_phase5_deployment_pipeline.py`.
- The current variant is `variant4_bounded_shell_cache_precomputed_tuples`.
- The RGB shell cache is an LRU cache keyed by `(centre RGB bin, Chebyshev radius)`.
- The selected cache capacity is 32,768 entries.
- RGB tuples are precomputed for the observed palette.
- Candidate ordering remains exact squared RGB distance followed by packed-value tie-breaking.
- The reference and promoted dpisha record hash is `1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04`.
- The repository copy passed exact round-trip and same-image relation-path validation.
- The promoted function passed a five-image real-data regression: dpisha, Masai Mara, OtOb, BV2, and an additional image.
- All five images had zero relation-record mismatches and passed exact round-trip, rank-frontier, and record-count checks.

## Development steps completed

### 0. Redefine the project around the working space

Separate the project aim from its first application. The aim is an exact RGB space that supports storage, addressing, retrieval, and analysis. Image prediction is the first validated function used to test the usefulness and cost of the space.

Acceptance result: the README and this whiteboard now describe the working space as the primary object and the image system as its current application.

### 1. Establish the exact RGB oracle

Keep `tct_phase5_rgb_bins.py` as the reference implementation. It defines the RGB bin geometry, exact distance, certification bound, candidate limit, and deterministic tie order.

Acceptance result: reference output is reproducible and serves as the comparison record.

### 2. Add causal policy context

Combine the RGB fallback with relation, shape, and sparse-position sources. Preserve causal encode/decode behaviour and use literals whenever the target is absent from the bounded candidate list.

Acceptance result: the unified policy reconstructs the held-out stream exactly.

### 3. Measure the bottleneck

Profile real-image execution instead of relying on synthetic or tiny text inputs. Separate RGB query work from shape scoring, sparse retrieval, and policy overhead.

Finding: RGB fallback queries dominated dpisha Phase 5 runtime, so the next work focused on the RGB query path.

### 4. Test shell-content caching

Cache the populated contents of exact Chebyshev RGB shells. Keep the reference set gathering, full sort, certification, and tie ordering unchanged.

Acceptance result: the unbounded shell cache preserved candidate records and round-trip, but its memory footprint was too large for a default.

### 5. Test exact bounded top-K selection

Replace the full sort with exact `heapq.nsmallest(256, ...)` under the key `(squared_rgb_distance, packed_value)`.

Acceptance result: bounded top-K preserved exact output but was a smaller speed improvement than shell caching on dpisha.

### 6. Bound shell-cache memory

Introduce a deterministic LRU capacity and report entries, value references, hits, and evictions. Test capacities 8,192, 16,384, and 32,768 in fresh processes.

Finding: 32,768 was the speed winner. 16,384 was the memory-balanced alternative.

### 7. Precompute RGB tuples

Precompute `(R, G, B)` tuples for the observed palette. Combine this with the 32,768-entry cache only after candidate equality and record-hash equality pass.

Acceptance result: exact output was preserved. The tuple cache was effectively wall-time neutral and added about 3,960 KiB RSS in the selected fresh-process run.

### 8. Promote through a guarded deployment entry point

Create a deployment script that runs a same-image reference pass before the promoted pass. Check exact round-trip, relation-path record equality, rank frontier, record count, selected capacity, and tuple-cache population.

Acceptance result: the promoted dpisha run passed all checks and was copied into `scripts/`.

### 9. Test memory representations and admission policies

Test compact arrays, flat bytes, and shell-size admission. Preserve all exactness checks while measuring fresh-process wall time and peak RSS.

Finding: array and byte representations increased RSS and wall time. Admission thresholds reduced RSS but did not establish a no-regression improvement against the selected winner. They remain in `working/`.

## Development steps ahead

### 10. Build a multi-image regression set — completed

Run the promoted variant and the reference on Masai Mara, OtOb, BV2, dpisha, and one additional image with a different colour distribution. Record:

- source hash and resized pixel hash;
- candidate-list equality;
- record hash;
- exact round-trip;
- relation-supported record equality;
- rank and literal metrics;
- RGB query statistics;
- wall time and peak RSS;
- cache hit, eviction, entry, and value-reference counts.

Result: all five images passed exact round-trip, same-image relation-path equality, rank-frontier checks, and record-count checks. Relation mismatches were zero for every image. The promoted path was faster than the same-process reference on every image, with speed ratios from 1.166× to 1.354×. The output is `working/phase5_rgb_multi_image_regression.json`.

The per-image RSS measurement includes both reference and promoted passes in the same fresh subprocess. It is a combined-process upper bound. It does not replace a clean per-variant RSS comparison.

### 11. Separate warm-cache and cold-cache measurements

Report cold fresh-process deployment time separately from repeated-query warm-cache time. The current capacity decision depends on both cache reuse and allocator behaviour.

### 12. Improve cache admission using measured reuse

The current shell-size threshold is a static filter. Test admission based on observed reuse, shell radius, or an estimated value-reference cost. Keep the cache key and candidate semantics unchanged while comparing hit rate per retained byte.

### 13. Reduce Python object overhead without allocation churn

The array and bytes experiments show that smaller element storage alone does not guarantee lower process RSS. Test representations that avoid repeated large temporary allocations, such as grouped shell records, shared immutable storage, or a two-tier cache. Reject any design that increases wall time or changes exact ordering.

### 14. Investigate palette-index storage

The tuple cache currently maps packed palette values to RGB tuples. Measure whether palette-index arrays or a dense palette table reduce overhead without adding lookup cost. Preserve packed-value tie-breaking at the final ordering boundary.

### 15. Add cache telemetry to every benchmark

Report cache memory in both logical references and measured RSS. Include shell-value length distributions, reuse counts, admission decisions, and eviction counts. This distinguishes useful retained work from cache entries that are never reused.

### 16. Validate policy-family interactions

The current quota order gives RGB 224 slots before shape and sparse candidates. Test whether shape or sparse candidates displace RGB candidates in ways that affect rank coverage. Compare fixed quotas with an exact adaptive policy, but require complete candidate-record equality for any claimed optimization.

### 17. Test larger widths and image classes

Repeat the study at multiple widths and on images with smooth gradients, repeated textures, photographs, and high-entropy scenes. Track whether the best cache capacity scales with the number of populated RGB bins, distinct source colours, or held-out pixels.

### 18. Keep promotion explicit

A new default may move from `working/` to `scripts/` only when all of the following are recorded:

- exact candidate equality against the reference;
- exact record-hash equality;
- exact causal round-trip;
- relation-path validation;
- real-image regression results;
- wall-time evidence;
- peak-RSS and cache-footprint evidence;
- a README update explaining the change.

## Current open questions

1. Does the 32,768 capacity remain the speed winner across images with different populated-bin distributions?
2. Can cache admission reduce RSS while staying within measurement noise of the current wall-time winner?
3. Can shell contents be shared or indexed without increasing allocation churn?
4. How much of the remaining runtime is sorting, set gathering, shell traversal, tuple lookup, or policy overhead?
5. Does a different RGB bin width improve the address structure enough to justify its query and memory cost?
6. Can shape and sparse relations improve prediction without prematurely displacing the strongest RGB candidates?
7. Which non-image data structures can be represented usefully in the same exact RGB working space?
8. What retrieval and analysis operations should be first-class functions independent of image prediction?

## Working rule

The project keeps the exact address rules, relation structures, experiments, measurements, and deployment code visible together. A faster run is useful only when the validated data operation remains exact. Image round-trip is the current application gate; future storage and analysis functions need their own exact invariants.
