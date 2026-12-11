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

### 11. Separate warm-cache and cold-cache measurements — completed

Report cold fresh-process deployment time separately from repeated-query warm-cache time. The current capacity decision depends on both cache reuse and allocator behaviour. The clean fresh-process comparison used the reference and promoted variants separately on the five-image regression set.

Result: all five images preserved exact records and exact round-trip. The promoted variant was faster on every image, with speed improvements from 15.15% to 25.16%. The mean improvement was 19.53%. Peak RSS increased by 35,824–45,548 KiB on the four larger images and decreased by 168 KiB on OtOb. These RSS values are now clean per-variant process measurements. The complete result is `working/phase5_rgb_cold_variant_regression.json`.

### 12. Improve cache admission using measured reuse — completed; not promoted

The second-use pilot kept the existing `(centre bin, radius)` cache key and exact candidate semantics. A first request recorded the key without retaining shell contents. A repeated request admitted the shell into the bounded cache. The default `first_use` behaviour was unchanged.

The dpisha pilot and the five-image real-data regression passed exact round-trip and record-hash equality against the reference. The five images were dpisha, Masai Mara, OtOb, BV2, and the additional image. The second-use result is `working/phase5_rgb_shell_admission_second_use_regression.json`, with the comparison against clean promoted first-use runs in `working/phase5_rgb_shell_admission_comparison.json`.

Compared with the clean promoted first-use runs, second-use reduced peak RSS by a mean of 14,258 KiB and a median of 16,628 KiB. It increased wall time by a mean of 5.70% and a median of 4.10%. The additional `shell_cache_seen_keys` set reached 12,611–61,510 keys, so its memory cost is part of the measured result. The policy is rejected as the production default because the wall-time increase is consistent across all five images. It remains available as an opt-in working experiment for memory-constrained runs.

### 13. Reduce Python object overhead without allocation churn — completed; not promoted

The shared-bin `bin_refs` representation stores references to the immutable RGB-bin lists already held by the index. A cached shell stores its populated-bin references instead of a second flattened tuple of palette-value references. Query gathering, exact sorting, squared-distance ordering, packed-value tie-breaking, and causal decoding were unchanged.

The dpisha pilot and five-image real-data regression passed exact round-trip and record-hash equality. The regression result is `working/phase5_rgb_shell_bin_refs_regression.json`. Compared with the clean promoted tuple-backed first-use runs, shared-bin storage reduced peak RSS by a mean of 10,879 KiB and a median of 10,664 KiB. It increased wall time by a mean of 2.42% and a median of 2.42%. The policy is rejected as the production default under the no-wall-time-regression rule. The `bin_refs` mode remains available for memory-constrained experiments.

### 14. Investigate palette-index storage — completed; not promoted

The initial palette-index mode uses the sorted observed palette as a stable table. Cached shell contents are stored as `array('I')` palette positions. Query gathering reconstructs the exact packed palette values before full sorting, squared-RGB distance evaluation, and packed-value tie-breaking.

The dpisha pilot and five-image real-data regression passed exact round-trip and record-hash equality. The five-image artifact is `working/phase5_rgb_shell_palette_indices_regression.json`. Compared with clean promoted tuple-backed first-use runs, palette-index storage reduced peak RSS by a mean of 7,305 KiB and a median of 8,460 KiB. It increased wall time by a mean of 5.76% and a median of 6.74%. The lookup and reconstruction overhead appeared on all five images, so the mode is rejected as the production default. It remains available as an opt-in memory-constrained experiment.

### 15. Add cache telemetry to every benchmark — completed

The shell benchmark now reports logical shell-value length histograms, cache-hit length histograms, cache reuse requests, cache misses, admitted shells, second-use probationary requests, maximum-value rejections, evictions, logical value references, and measured peak RSS. The telemetry uses aggregate counters and histograms rather than per-key reuse dictionaries, so it does not create a large additional object population during the measurement.

The real dpisha validation is recorded in `working/phase5_rgb_shell_telemetry_dpisha.json`. Its accounting was internally consistent: 94,504 shell requests equalled 19,432 cache reuse requests plus 75,072 misses; 75,072 admissions equalled 32,768 retained entries plus 42,304 evictions. Exact round-trip and the expected record hash passed. The telemetry applies to tuple, array, byte, shared-bin, and palette-index storage modes.

### 16. Validate policy-family interactions — completed; sparse-first not promoted

The active fallback policy supplies RGB[224], shape[16], and sparse[16] candidates in that order. It uses first-owner deduplication, then atlas fill. Because the three quotas sum to the 256-entry frontier, the current implementation does not truncate a non-duplicate family union. Its main interaction risk is overlap ownership rather than frontier displacement.

The five-image real-data review is recorded in `working/phase5_rgb_policy_family_review.json`. Exact round-trip passed on every image. Sparse candidates were queried on every image but received zero final candidate ownership in every image. The unique fallback-state inputs contained 191,133–285,084 sparse values per image, yet all were already represented by RGB or shape candidates before sparse ownership was considered. Unique-state duplicate overlap ranged from 3,828 to 285,221 values. This makes the current sparse quota computationally active but prediction-inactive.

The first adaptive test used deterministic sparse-first ownership, followed by shape, RGB, and atlas fill. The relation-supported path remained delegated unchanged to Phase 4 v2. The fresh-process five-image comparison is recorded in `working/phase5_adaptive_family_comparison.json`.

Sparse ownership changed from zero to every sparse input value in all five images. Exact round-trip passed for both policies, and relation-supported record digests were equal for all five images. The adaptive fallback candidate digest and complete record hash changed on every image. Rank-record and literal-record counts were unchanged, but weighted mean rank worsened on four images and improved only on OtOb. The mean weighted-rank increase was 7.08 positions and the median increase was 8.09 positions. The adaptive process was 2.35% faster on average, but that speed change does not compensate for the worse exact ranking and changed candidate records. The sparse-first rule is rejected as a prediction optimization and is not promoted.

The next adaptive experiment must use deterministic evidence from the trained relation and shape structures to decide when sparse ownership is justified, rather than giving sparse candidates unconditional priority. It must retain the same relation-path equality gate and report family ownership, candidate digests, exact records, rank/literal metrics, and process cost.

### 17. Test selective evidence-based sparse ownership — completed; not promoted

The selective rule promoted a sparse candidate only when all four conditions held: sparse rank was 0–3; the candidate was absent from shape[16]; it was already present in RGB[224]; and its RGB rank exceeded its sparse rank by at least 32. The rule preserved the RGB-first family order for all non-promoted values and left the relation-supported path unchanged.

The paired five-image result is `working/phase5_selective_sparse_ownership_paired_comparison.json`. Exact round-trip passed for every image, and relation-supported record digests remained equal. Sparse ownership was established on BV2, dpisha, Masai Mara, and OtOb, with 8, 1, 376, and 2 promoted sparse-owned values respectively; the additional image had none. Rank-record and literal-record counts were unchanged on every image. The mean weighted-rank change was +0.0017 positions, the median was 0, and the mean wall-time change was +1.15%. Candidate digests changed on four images and complete record hashes changed on two. The rule creates a measurable sparse role without a prediction gain, so it is not promoted.

### 18. Test larger widths and image classes — pilot completed; capacity is class-dependent

The corrected pilot is recorded in `working/phase5_step18_width384_class_pilot.json`. It used three real image classes at sampled width 384: low-colour structured content, medium-colour content, and a photographic scene. Each class was run in a fresh process at capacities 16,384 and 32,768. The benchmark included the promoted `variant4_bounded_shell_cache_precomputed_tuples`, not only its component variants.

All six production-variant cases passed exact candidate/record equality against the reference, exact round-trip, rank and literal metric equality, and RGB-query-stat equality. The 32,768 capacity was faster for the low-colour case by 2.166 seconds and for the medium-colour case by 1.292 seconds. The 16,384 capacity was faster for the photographic case by 0.297 seconds. The larger capacity used about 4,064–5,436 KiB more peak RSS in the paired width-384 cases. The result is therefore class-dependent rather than a universal capacity law.

The measured palette sizes were 53,584, 52,993, and 89,251 for the three classes. The cache filled to the tested capacity in every case. Cache value references and populated-bin visits were retained in the per-case JSON artifacts for later modelling. The current 32,768 production default remains the general choice because it won two of the three pilot classes and was the prior five-image speed winner, but the pilot does not justify claiming that it is optimal for every image.

The first interrupted width-384 attempt produced eleven diagnostic artifacts before the benchmark was corrected to include the promoted combined variant. Those artifacts are retained, but the six-case aggregate above is the valid Step 18 result.

### 19. Keep promotion explicit — completed; current default retained

The guarded deployment gate was run against the real dpisha image and recorded in `working/phase5_step19_promotion_gate.json`. The active variant remained `variant4_bounded_shell_cache_precomputed_tuples` with RGB shell-cache capacity 32,768 and precomputed RGB tuples.

The gate passed exact round-trip, same-image reference record equality, relation-path validation, rank-frontier validation, record-count validation, cache-capacity validation, and tuple-cache population validation. The resulting record hash remained `1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04`. No experimental Step 18 capacity rule was promoted, because the width-384 pilot found a class-dependent winner rather than a universal improvement.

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

1. **Partially answered.** Does the 32,768 capacity remain the speed winner across images with different populated-bin distributions? No universal winner was observed. It won two of three width-384 classes, while 16,384 won the photographic case. The five-image regression and this pilot support 32,768 as the general default, not as a per-image optimum.
2. **Answered for the tested admission rule.** Can cache admission reduce RSS while staying within measurement noise of the current wall-time winner? No. Second-use admission reduced mean RSS by 14,258 KiB but increased mean wall time by 5.70% across five real images. It is not promoted.
3. **Answered for the tested representations.** Can shell contents be shared or indexed without increasing allocation churn? No tested representation met the no-regression rule. Shared-bin references reduced mean RSS by 10,879 KiB at a 2.42% mean wall-time increase. Palette indices reduced mean RSS by 7,305 KiB at a 5.76% increase. Array and byte forms also regressed the measured workload.
4. **Partially answered.** How much of the remaining runtime is sorting, set gathering, shell traversal, tuple lookup, or policy overhead? The real-image profiling established RGB fallback queries as the dominant Phase 5 family. The current artifact set does not provide a complete stable percentage decomposition for every sub-operation, so this remains open at sub-operation resolution.
5. **Open.** Does a different RGB bin width improve the address structure enough to justify its query and memory cost? The active study fixes bin width at 4. A controlled alternative-width regression has not yet passed the complete exactness and cost gates.
6. **Answered for the tested policy family rules.** Can shape and sparse relations improve prediction without prematurely displacing the strongest RGB candidates? No promotion was justified. RGB-first produced zero sparse ownership in the five-image review, unconditional sparse-first worsened weighted mean rank by 7.08 positions, and selective sparse ownership changed mean weighted rank by only +0.0017 positions with a +1.15% mean wall-time change.
7. **Open.** Which non-image data structures can be represented usefully in the same exact RGB working space? The project has not yet completed an independent non-image storage and retrieval benchmark with its own invariants.
8. **Open.** What retrieval and analysis operations should be first-class functions independent of image prediction? The address, proximity, relation, and exact round-trip primitives exist, but a reviewed independent operation set and acceptance suite have not yet been specified.

## Working rule

The project keeps the exact address rules, relation structures, experiments, measurements, and deployment code visible together. A faster run is useful only when the validated data operation remains exact. Image round-trip is the current application gate; future storage and analysis functions need their own exact invariants.
