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

## Cross-study review: `pirg_lattice`

The related `hiding_in_floats/pirg_lattice` study was run from its documented checkout. Its Python application suite passed 26/26 groups, its deterministic exactness-contract pilot passed 2,750 scheduled cases with seed `20261211`, its finite exact checks passed, and its independent JavaScript BigInt check passed. The finite checks are executable obligations for present definitions, not universal formal proofs; the study keeps the missing T2 operators and authoritative C1–C4 definitions explicitly blocked or provisional.

The relationship to CubeCode RGB is strongest at the protocol layer. CubeCode's packed 24-bit colours are already exact integers, so rational values should not be inserted into the RGB inner loop. The useful transfers are certificate-or-inconclusive decisions, explicit provenance, evidence tiers, replayable results, independent verification, and honest undefined or incomplete states.

The highest-value proposed next operation is an RGB retrieval certificate around the existing shell lower-bound logic. It should report `certified_complete`, `certified_tie_complete`, `exact_exhaustive`, or `inconclusive` while preserving the current candidate values, ordering, record hashes, and production default. This is a design recommendation only; no integration was promoted in this review.

The full comparison is recorded in `working/pirg_lattice_cube_code_relation_review.md`. It maps the exact-rational decision oracle, radix fibre, modular reconstruction, anchors, extent counts, evidence ledger, and independent checks to CubeCode operations, including the cases where no direct transfer is justified.

### 20. Implement conservative RGB retrieval certificates — completed; audit layer only

The certificate API will audit the existing exact RGB-bin candidate frontier without changing candidate values, candidate ordering, record hashes, or the production variant. It will return one of four explicit states: `certified_complete` when the strict unvisited-shell lower bound is beyond the frontier cutoff; `certified_tie_complete` when the same strict bound also excludes equal-distance tie changes; `exact_exhaustive` when every populated bin has been inspected; or `inconclusive` when an equal-distance unvisited shell remains possible.

Acceptance gates are:

- exact candidate-list equality with `rgb_bin_candidates()` on real image queries;
- exact squared-distance and packed-value tie ordering;
- sound certificate state and lower-bound accounting;
- explicit `inconclusive` output for unresolved equal-distance ties;
- exact round-trip and record-hash equality when used as an audit layer;
- fresh real-image reproducibility artifacts;
- no change to the current production default unless all promotion gates pass.

The implementation is `scripts/tct_phase5_rgb_retrieval_certificate.py`, with the real-data runner in `scripts/tct_phase5_rgb_retrieval_certificate_regression.py`. The regression checked every distinct packed RGB value in three resized real images at width 128: 10,491 low-colour values, 7,500 medium-colour values, and 10,735 photographic values. All 28,726 certificate queries reproduced the existing `rgb_bin_candidates()` candidate lists exactly, with zero mismatches. Every query received the strongest `certified_tie_complete` state under the strict unvisited-shell lower bound. The result is recorded in `working/phase5_rgb_retrieval_certificate_regression.json`.

The certificate engine does not modify the production query function, candidate order, record hashes, relation-supported behaviour, or active cache variant. Step 19's exact deployment gate remains the record-hash and round-trip gate for the production path. Step 20 therefore adds an independently replayable retrieval-completeness audit, not a new production default.

The broader Step 20 assessment is recorded in `working/phase5_step20_system_assessment.md`. The current open-question ledger is now three answered questions, three partial answers, and two open questions. The remaining uncertainty is concentrated in alternative RGB bin widths, non-image data structures, and the design of independent storage and analysis operations.

Against the project definition, the system is substantially fulfilled as an exact RGB retrieval-and-analysis prototype. Exact 24-bit addressing, RGB proximity, image position, causal context, shape signatures, observed relation history, reversible rank/literal records, replay hashes, and retrieval certificates are demonstrated. General-purpose data storage semantics and non-image analysis are not yet demonstrated. This distinction is now part of the project position.

Audio and other data are viable next domains, but identical numerical results are not expected. Lossless integer PCM is the cleanest audio pilot because samples are exact integers. Time, channel, frame, local history, and sample proximity can reuse the relation model. Spectral transforms require separate exact or explicitly bounded arithmetic treatment. Every new domain needs its own reversible mapping, metric, relation schema, baseline, and exact acceptance suite.

Cross-domain comparison will use a metric vector rather than one score: round-trip and hash equality; candidate recall and rank; literal/escape rate; certificate soundness and inconclusive rate; metadata and storage cost; query latency; peak memory; exact-operation counts; and relation gain against an address-only ablation. The next generality phase should use real PCM audio and one real finite non-image dataset alongside the existing image set.

### 21. Cross-domain generality pilot — completed as a bounded pilot; broader generality remains open

The pilot will test whether CubeCode's exact address, relation, retrieval, and analysis contracts transfer beyond images. It will use real lossless integer PCM audio and one real finite non-image dataset available in the working environment. No synthetic, random, placeholder, or floating-point-derived source data will be used.

The pilot sequence is:

1. Inventory and hash the real sources.
2. Freeze a reversible domain mapping, metric, relation schema, and train/test split for each domain.
3. Implement exact address-only and address-plus-relation baselines.
4. Validate source round-trip, address round-trip, candidate determinism, record hashes, and replay.
5. Compare exact retrieval quality, storage metadata, latency, peak memory, and relation gain against direct domain-native baselines.
6. Record domain-specific failures honestly. A shared RGB mapping is not accepted if its proximity metric is arbitrary or its exactness contract is incomplete.

The first implementation target is a real PCM audio pilot using integer samples. Spectral transforms are excluded from the exact pilot until their arithmetic contract is separately specified. The non-image pilot will use a reversible integer/categorical mapping and will report whether RGB proximity has measurable meaning rather than assuming that code proximity is semantic.

The first pilot implementation initially exposed an important cost failure: a full exact RGB-proximity scan over every audio transition is quadratic in the training palette and was stopped before producing a result. The corrected implementation retains the exact direct-scan baseline but evaluates it on a deterministic evenly spaced sample of at most 2,048 test transitions. Relation and global-frequency metrics still cover every test transition, and all metric denominators are written explicitly. This is a bounded measurement design, not a claim that the direct scan is a production retrieval algorithm.

The validated artifact is `working/phase5_step21_cross_domain_pilot.json`. It uses:

- real stereo PCM16 `rain_london.wav`, source SHA-256 `21f958d0842eee1dfa938dc62758eaca3415fe3f54caa15af16288d88d26e59`, 44.1 kHz, 1,512,630 available frames, and the first 300,000 frames for the pilot;
- the exact reversible amplitude map `sample -> RGB(0, (sample+32768)>>8, (sample+32768)&255)` and its integer inverse;
- both the explicitly labelled interleaved-channel analysis and independent left/right channel analyses;
- the real 1,000-row `puzzles.csv`, source SHA-256 `b0c70d849eca078a0e1cf9a4f7b47fd40b7435663f6f84de6725f84724500428`, with a sorted exact-integer codebook packed into 24-bit ordinal RGB addresses;
- row-local puzzle transitions, excluding artificial transitions between puzzle rows;
- exact address round-trip, candidate determinism, relation history, RGB-proximity, and global-frequency top-256 comparisons.

Independent replay validation passed JSON parsing, both source-hash checks, all audio address round-trips, both channel metric denominator checks, and all 28,538 puzzle codebook ordinal inverses. The audio pilot contained 600,000 interleaved samples and 47,149 distinct addresses. Its interleaved relation recall was 350/299,999, RGB-proximity recall was 75/2,048 sampled queries, and global-frequency top-256 recall was 3,868/299,999. The independent channel runs were stronger but still sparse: channel 0 relation recall was 844/149,999, RGB proximity was 112/2,048, and global frequency was 1,863/149,999; channel 1 relation recall was 1,022/149,999, RGB proximity was 134/2,048, and global frequency was 2,006/149,999. The interleaved result is therefore not a valid substitute for per-channel audio evidence because adjacent samples alternate channels.

The puzzle pilot contained 28,538 exact values and a maximum codebook ordinal of 28,537, safely within 24-bit RGB. With row boundaries preserved, it had 14,460 valid test transitions. Relation recall was 20/14,460, RGB-proximity recall was 4/2,048 sampled queries, and global-frequency top-256 recall was 24/14,460. The ordinal mapping is reversible and numerically ordered, but semantic proximity is deliberately not claimed. These results do not establish that RGB distance is useful for puzzle meaning.

Step 21 therefore validates transfer of the exact address and reversible-storage contracts to two real non-image domains, but does not validate a universal retrieval metric. Relation recall is low on the frozen held-out splits, and the exact RGB-proximity baseline is only sampled because its direct implementation is computationally quadratic. The next gate is a separate exact indexed-proximity implementation (or a documented address-only baseline) plus a per-channel audio comparison against a domain-native amplitude/time baseline. No production variant is changed.

### 22. Transfer audio operating rules to puzzles and analyse puzzle structure — completed

Step 22 is recorded in `working/phase5_step22_audio_puzzle_transfer.json`, with the implementation in `scripts/tct_phase5_step22_audio_puzzle_transfer.py`. It tests methodological transfer only; no audio predictor, audio parameter fit, or semantic claim about RGB distance is transferred to puzzles.

Three operational lessons from the audio pilot were applied to the puzzle set:

1. Treat independent streams independently. Each puzzle row is treated as its own sequence, analogous to treating stereo channels as independent streams.
2. Preserve boundaries. Training and test transition counts exclude synthetic transitions between puzzle rows.
3. Keep exact baseline denominators visible. The RGB and native numeric proximity comparisons use the same deterministic 2,048-query sample and report its available and tested counts.

The transfer is useful. The puzzle data contains 1,000 rows, 28,538 exact values, and 29,415 within-row transitions. Of these transitions, 29,401 increase numerically, 13 decrease, and one repeats. Only four rows contain any target/start value overlap, with four overlapping values across 26,902 target items. This is a strong structural signal: the dataset is overwhelmingly an ascending target-generation process, not a generic stationary sequence. It is an observed property of this real dataset, not a universal puzzle rule.

The transition graph is sparse and mostly unambiguous in the observed data: 26,570 unique predecessors occur, 26,355 have exactly one observed successor, the mean distinct-successor count is 27,993/26,570, and the maximum is 77. The low held-out relation recall therefore does not mean that all local transitions are intrinsically ambiguous; it is consistent with the causal split exposing many test predecessors or successors that are not recoverable from the short training prefixes.

The exact sampled baseline comparison is informative. RGB ordinal proximity and native absolute-integer proximity each recalled 4/2,048 sampled test transitions. Native numeric proximity had a better weighted rank, 32/4 = 8, versus RGB proximity's 113/4 = 28.25. The two 256-entry candidate sets overlapped by 59,699/2,048 candidates on average, about 29.15 candidates per query, so RGB ordinal geometry is not equivalent to native integer geometry even though both mappings preserve order. On this dataset there is no evidence that RGB distance adds semantic value beyond the exact numeric baseline.

The audio-to-puzzle transfer is therefore a successful transfer of data-handling discipline, not of predictive performance. The useful puzzle insight is that CubeCode makes monotonicity, row-locality, ordinal gaps, and successor ambiguity measurable with exact integer operations. The next puzzle-specific operation should model the observed monotone-generation relation directly—while retaining RGB and numeric proximity as auditable baselines—rather than trying to force the audio relation or RGB metric to become the puzzle predictor. No production change is justified.

### 23. Test explicit spatial position as a retrieval relation — completed; raw modular position rejected

Step 23 is recorded in `working/phase5_step23_spatial_position_pilot.json`, with implementation in `scripts/tct_phase5_step23_spatial_position_pilot.py`. It treats position as an exact integer relation: channel-local sample index for audio and row-local sequence position for puzzles. It compares global-frequency top-256, previous-value relation-only top-256, position-conditioned top-256, and relation-plus-position top-256 candidates. Position classes were fixed before execution as residues modulo 2, 4, 8, 16, 32, 64, 128, and 256. No cross-channel or cross-row transitions were introduced.

The tested raw positional representation did not improve retrieval. On audio channel 0, relation-only recall was 844/149,999 and global-frequency recall was 1,863/149,999; position-only recall ranged from 1,859/149,999 at modulus 2 down to 1,464/149,999 at modulus 256; relation-plus-position ranged from 330/149,999 to 813/149,999 and never reached relation-only. On channel 1, relation-only recall was 1,022/149,999 and global-frequency recall was 2,006/149,999; position-only ranged from 1,989/149,999 to 1,604/149,999; relation-plus-position ranged from 399/149,999 to 985/149,999 and again never reached relation-only.

The puzzle result was neutral rather than positive. Global-frequency recall was 24/14,460 and relation-only recall was 20/14,460. Position-only produced 23/14,460 for moduli 2, 4, 8, and 16, and 24/14,460 for moduli 32, 64, 128, and 256. Relation-plus-position remained 20/14,460 for every tested modulus; joint contexts had training coverage for only 24–27 of the 14,460 test transitions. The position field is therefore useful as retained metadata and for analysis, but the tested modular positional hash is not a useful standalone or joint predictor.

The negative result is informative about representation. Position probably needs a domain-specific geometric interpretation rather than a raw periodic residue: audio may need local windows, frame/channel phase, or exact lag relations; puzzles may need target-index, row-role, monotone phase, or value-limit-relative structure. These are separate hypotheses and must be tested with exact integer contracts. Step 23 rejects promotion of raw modular position and does not reject spatial information in general. No production change is made.

### 24. Test factorized colour-position-orientation-relation evidence — completed; diagnostic gain, not promoted

Step 24 is recorded in `working/phase5_step24_composite_policy_pilot.json`, with implementation in `scripts/tct_phase5_step24_composite_policy_pilot.py`. It tests the user's proposed combination in the domain where the current real data exposes a clear orientation signal: the integer puzzle set. The exact fields are ordinal RGB address, row-local position modulo 32, monotone orientation, and previous-value relation. The policy is factorized rather than a single giant joint context: relation, then position-conditioned monotone successors, then native numeric successors, then RGB-constrained successors.

The result answers the ratio question operationally. Equal ratios are not required. A field is useful when it improves the correct domain-specific baseline without breaking exactness, causal validity, deterministic ordering, or cost gates. On the 14,460-transition puzzle test split, global-frequency recall was 24, relation-only recall was 20, native numeric-nearest recall was 28, monotone numeric-successor recall was 27, RGB-constrained successor recall was 23, position-conditioned successor recall was 22, and the factorized union reached 25. The best result is a real absolute gain of four hits over global frequency and eight over relation-only, but the absolute recall remains low.

The training orientation counts were 13,948 up, 6 down, and 1 equal, so the dominant orientation was up. The native numeric-nearest baseline beat the composite union, showing that adding fields can dilute a stronger candidate family when ownership is unconditional. Position and RGB-constrained successor candidates did not earn independent ownership in this pilot. The experiment therefore supports weighted evidence and domain-specific candidate ownership, not equal RGB/position/orientation/shape quotas.

This is a diagnostic pilot only. It has exact codebook round-trip, source-hash, denominator, and replay checks, but it is not an integrated encode/decode deployment path and cannot satisfy the production promotion gate. The next improvement should use a validation-trained ownership rule that admits a secondary family only when it has measured conditional gain and enough support; otherwise the strongest native or RGB family should retain the slot. For images, shape and orientation must be tested through the same conditional-gain rule rather than appended blindly. No production change is made.

### 25. Test evidence-gated shape and orientation ownership — completed; no promotion

Step 25 is implemented in `scripts/tct_phase5_step25_evidence_gated_ownership.py`. The opt-in policy adds no new production behaviour: relation-supported states still delegate unchanged to Phase 4 v2. For relation-empty states, a gate is learned from the second quarter of the image's training rows and frozen before the lower-half test rows. Its key is `(RIGHT or DOWN, shape evidence level)`. A bucket needs at least 32 validation queries and shape must have strictly more validation hits than RGB[224] before shape is allowed to own the first candidate positions; otherwise RGB-first ownership remains in force. This is an empirical gate, not a claim that shape is universally predictive.

The paired five-image result is `working/phase5_step25_evidence_gated_ownership_regression.json`. The images were I9dd8sfomTrE, BV2khKv7sjjK, dpisha, Masai Mara, and OtOb. All ten fresh-process runs passed exact causal round-trip, record count, and rank-frontier checks. All five evidence gates stayed closed in every direction/evidence bucket. Across every image, the evidence-gated and RGB-first record hashes, relation-record hashes, relation counts, and rank/literal metrics were exactly equal. There were zero enabled gate images and zero enabled buckets, with mean weighted-rank delta 0. The measured encode/decode wall-time difference averaged -11.32% for the gated runs, but this is not a functional gain: the gate was closed and gate-learning time was excluded from that field, so it is not a promotion basis. Mean peak-RSS delta was +96.8 KiB.

The dpisha diagnostic explains the result directly. Its validation buckets had shape hits versus RGB hits of 0/195, 0/1,785, 0/5, and 0/0 for the four direction/evidence classes. The other real images also failed to establish positive conditional shape gain under the frozen rule. Shape is therefore computationally active but prediction-inactive on this regression. Orientation adds no independent ownership signal here because raster orientation is already represented by the existing `RIGHT`/`DOWN` relation path; a separate orientation feature would duplicate that field unless it encodes a different, causal orientation statistic.

The result answers the equal-ratio question: colour, position, orientation, and shape do not need equal quotas or equal ratios. They need independent conditional evidence, adequate support, exact causal availability, and an acceptable cost. In this run, the correct action was to assign shape and orientation zero ownership rather than displace RGB. The experiment is not promoted, and the production pipeline and promoted record hash remain unchanged.

#### To-do audit after Step 25

- **Outdated:** any plan that assumes RGB, position, orientation, and shape should receive equal candidate quotas or that adding a field must improve the ratio. The policy-family plan is now evidence-gated and field-specific.
- **Completed/answered:** whether a conservative ownership gate can preserve exactness and relation behaviour. It did: all paired hashes and metrics were equal, and all exactness checks passed.
- **Partially answered:** whether shape can improve image prediction. The current causal shape signature/counter hierarchy did not recall held-out targets in the tested validation bands, so global shape ownership is rejected. This does not prove that all shape representations are useless.
- **Still worth doing:** test shape generalisation rather than exact-signature lookup. Candidate experiments should pool evidence over controlled residual-cardinality, connected-component, edge-adjacency, boundary, and local-direction abstractions, with the same train/validation/test gate. The acceptance criterion is positive conditional gain over RGB on held-out validation followed by unchanged or improved five-image test metrics.
- **Still worth doing:** investigate RGB retrieval and representation improvements before adding more predictive families. Alternative bin widths, certificate-guided query cost, and a direct decomposition of shell traversal, sorting, and cache overhead remain higher-value system work than unconditional shape or position quotas.
- **Still open:** independent storage/analysis operations and non-image usefulness remain separate from image prediction. Step 25 provides no evidence that a zero-ownership image feature transfers to audio or integer data; each domain still needs its own exact baseline and conditional-gain measurement.

### 26. Investigate RGB bin-width alternatives and query-cost decomposition — completed; width 8 is an opt-in candidate

Step 26 is implemented in `scripts/tct_phase5_step26_rgb_bin_width_cost.py`. It parameterizes the exact RGB shell query over bin widths 2, 4, 8, and 16 without changing the candidate order: `(squared RGB distance, packed RGB integer)`. The audit counts populated-bin visits, gathered values, distance evaluations, sort input, lower-bound calls, certification, shell radius, and wall time. It uses real image colours only; it does not generate synthetic queries.

The five-image sampled regression and full observed-palette equality results are recorded in `working/phase5_step26_rgb_bin_width_cost_regression.json`. For each image, 512 sampled queries per width matched the exhaustive nearest-256 oracle with zero mismatches. Width 4 also matched the existing `tct_phase5_rgb_bins.py` implementation with zero mismatches. A second audit compared width 4 and width 8 for every observed packed RGB source colour in all five images, not just a sample: all five had zero candidate-list mismatches.

Width 8 was faster than width 4 on all five full-palette audits, with a mean wall-time reduction of 42.77%. It also won all five sampled comparisons. Width 2 was consistently much slower because its shell traversal visited more bins. Width 16 was image-class dependent: it was fastest for the low-colour OtOb PNG, but slower than width 8 on the other images. The cost decomposition explains the trade-off: width 8 visits fewer populated bins than width 4 but gathers and sorts more values; the reduction in shell traversal dominates on the tested photographic palettes. OtOb is an important exception: its width-4 query run took 76.70 seconds versus 9.39 seconds for width 8 and 3.08 seconds for width 16 in the sampled audit.

The result is strong enough to make width 8 the next isolated implementation candidate, but not yet to change production. The remaining promotion gate is an integrated fresh-process width-8 encode/decode replay that checks exact candidate equality, record-hash equality, causal round-trip, relation-path equality, wall time, peak RSS, and cache telemetry against the current width-4 path. The current production width remains 4 until that integration gate is run.

### 27. Test generalized causal shape abstractions — diagnostic implementation completed; no gate earned

Step 27 is implemented in `scripts/tct_phase5_step27_generalized_shape_abstractions.py`. It tests three abstractions independently: residual cardinality, connected components, and edge adjacency. For each abstraction, counters are built from causal training edges at three evidence levels: abstraction plus source/context, abstraction plus source, and abstraction plus source residual class. The gate is learned only on the second quarter of the image's training rows, keyed by raster direction and abstraction value, and frozen before the lower-half test. A gate requires at least 32 validation queries and strictly more abstraction hits than the production-aligned RGB[224] fallback. Relation-supported states delegate unchanged to Phase 4 v2.

The dpisha real-data result is `working/phase5_step27_dpisha_generalized_shape.json`. All residual-cardinality, connected-component, and edge-adjacency gates were false in every observed direction/value bucket. Every abstraction replay passed exact causal round-trip. Rank/literal counts remained 4,155/17,861, equal to the RGB[224] diagnostic fallback; the weighted-rank numerator was 336,351 over 4,155 rank records. No abstraction displaced RGB, so this is a diagnostic result rather than a production comparison or promotion.

The learning is negative but useful. Replacing exact shape signatures with these single generalized fields did not create conditional predictive gain. The next shape experiment should therefore test controlled joint abstractions—such as `(residual cardinality, edge adjacency)`, boundary class, and local direction—with support pooling and an explicit multiple-testing guard. It should not increase quotas or append shape unconditionally. If those joint abstractions also fail, shape should remain an analysis relation rather than a prediction family for this image class.

### 28. Isolated width-8 deployment replay — exact-equivalent candidate; not promoted

Step 28 is implemented in `scripts/tct_phase5_step28_width8_deployment_replay.py`. It leaves the production module, default width, policy quotas, relation path, shape layer, sparse backend, shell-cache capacity, tuple representation, candidate distance, and packed-value tie order unchanged. It runs the current width-4 promoted path as a paired control and an independent width-8 shell-query adapter against the same real image and causal split.

The dpisha pilot and the five-image real-data regression are recorded in `working/phase5_step28_dpisha_width8_deployment_replay.json`, `working/step28/`, and the aggregate `working/phase5_step28_width8_deployment_regression.json`. All five images passed exact round-trip, record-count, rank-frontier, fallback candidate-list digest equality, complete record-hash equality, and relation-record equality. Rank and literal counts were identical on every image. The dpisha width-8 record hash remained `1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04`.

Width 8 reduced encode/decode wall time on four images: I9dd8sfomTrE by 51.24%, BV2 by 23.28%, dpisha by 33.50%, and OtOb by 67.34%. It was 1.73% slower on Masai Mara. The mean reduction was 34.73%, the median reduction 33.50%, and the total paired wall time fell from 281.83 s to 206.35 s. The same-process peak-RSS values are retained as conservative process upper bounds, not clean per-variant deltas; width 8's larger bin contents can increase live memory, so a separate fresh-process memory comparison remains required before any promotion.

Decision: width 8 is a technically valid experimental candidate and is not promoted. The exactness gate is fully passed, but the wall-time result is workload-dependent and the current RSS comparison is not isolated per process. Production remains `variant4_bounded_shell_cache_precomputed_tuples` with width 4. The next logical action is a clean per-variant RSS replay and, if memory is acceptable, a broader image-class performance gate or a deterministic workload-aware width-selection rule.

### 29. Clean per-process width-8 RSS replay — completed; no blanket promotion

Step 29 will run one fresh child process for the current width-4 path and a separate fresh child process for the isolated width-8 path on each of the same five real images. Each child will emit its own wall time, `ru_maxrss`, exact record hash, fallback-candidate digest, rank/literal metrics, and RGB shell telemetry. The parent will compare only serialized summaries, preventing the peak-RSS measurement from combining two live variants in one process.

The Step 28 exactness result is the functional gate for this measurement: all five paired replays already have equal candidate digests, equal record hashes, exact round-trips, and equal relation records. Step 29 therefore focused on the missing resource question—whether width 8's faster shell geometry requires an unacceptable memory increase. The clean result is `working/phase5_step29_clean_rss_regression.json`, with child summaries in `working/step29_clean_children/`.

All five clean child pairs reproduced equal record hashes, equal fallback digests, and exact round-trips. Width 8 was faster on I9dd8sfomTrE by 52.06%, BV2 by 25.58%, dpisha by 31.85%, and OtOb by 68.51%; it was 2.26% slower on Masai Mara. The mean wall-time reduction was 35.15%. Clean peak RSS deltas were +13,060 KiB, −5,228 KiB, +12,304 KiB, −19,584 KiB, and −8 KiB respectively, for a mean delta of only +108.8 KiB. This does not show a systematic width-8 memory penalty, although the per-image variation is real.

Decision: the earlier RSS objection is resolved—the width-8 candidate is memory-neutral on this five-image set under clean per-process measurement. A blanket production promotion is still withheld because wall time remains workload-dependent: four images improve, while Masai Mara regresses by 2.26%. The next logical experiment is a deterministic workload-aware selector or a broader class-balanced performance gate; it must first prove that selector decisions are causal, reproducible, and do not alter candidate records. Production remains width 4 until that policy-level gate passes.

### 30. Establish first-class functions beyond image prediction — started; exact storage completed

The project definition is broader than the current image predictor. The next function track will treat exact address storage, address and relation lookup, certified proximity retrieval, spatial and shape analysis, and reversible non-image mappings as separate system capabilities. Image prediction remains the first validated application and an important stress test, but it is not the acceptance criterion for the whole working space.

Each function will have its own invariant. Storage requires exact sequence replay and metadata accounting. Lookup requires deterministic indexed-versus-exhaustive agreement, including explicit empty and boundary cases. Proximity requires an exhaustive oracle, tie-complete ordering, certificate states, and domain-native comparison when the data is not naturally RGB. Spatial and shape analysis must separate descriptive statistics from causal predictive ownership. Non-image mappings require reversible arithmetic, preserved stream boundaries, and native-domain baselines.

The design and acceptance plan is `working/phase5_step30_non_prediction_functions_plan.md`. The implementation order begins with exact address storage and replay over existing real image streams, then indexed relation lookup, then certificate-backed retrieval reports, followed by the already identified real PCM audio and puzzle extensions. No production image default changes under this track.

The first implementation is `scripts/tct_phase5_step30_exact_address_storage.py`. It stores each observed packed RGB address as exactly three big-endian bytes and reconstructs the ordered address stream without using prediction, relation ownership, or an RGB proximity assumption. The five-image real regression is `working/phase5_step30_exact_address_storage_regression.json`; all source-hash, 24-bit-range, payload-length, ordered replay, stream-hash, and dimension checks passed. The streams contained 43,520, 32,768, 43,776, 43,520, and 65,536 addresses respectively, with unique-address counts of 39,818, 30,923, 41,693, 28,566, and 2,102. This validates an exact storage/replay primitive, not compression or semantic proximity.

### 31. Implement indexed address and relation lookup — completed across real domains

Step 31 is implemented in `scripts/tct_phase5_step31_indexed_address_relation_lookup.py`. The domain-neutral index stores exact address counts, ordered occurrence positions, internal predecessor/successor relations, and causal site context. It accepts multiple streams and never creates transitions across stream boundaries.

The real validation artifact is `working/phase5_step31_indexed_address_relation_lookup.json`. It covers five image raster streams, two independent channel streams from 300,000 frames of real PCM16 audio, and 1,000 independent puzzle-row streams. Each domain used 128 deterministically selected observed addresses plus a deterministic absent address for indexed-versus-exhaustive comparison. All indexed lookup results matched the exhaustive oracle, all first/last stream boundary checks passed, and all mapping round-trips passed.

The audio integration is explicit: signed PCM16 samples map reversibly to `RGB(0, (sample+32768)>>8, (sample+32768)&255)`. The RGB address stores sample identity; channel identity and sample position remain separate stream coordinates. The puzzle integration uses a sorted exact-integer codebook mapped to reversible ordinal RGB addresses; row identity and sequence position remain separate, and ordinal RGB proximity is not claimed to be semantic proximity. This demonstrates that CubeCode's address/relation structures can host these domains without conflating their metadata or inventing cross-stream relations. It does not yet establish that RGB proximity improves audio or puzzle retrieval.

The indexed results were: image streams of 32,768–65,536 addresses, audio of 600,000 addresses across two channels, and puzzles of 30,415 addresses across 1,000 rows. The next non-prediction step is certificate-backed metric-vector retrieval, followed by native-domain baseline comparisons and spatial/shape analysis queries. The width-selector question remains separate and unpromoted.

## Working rule

The project keeps the exact address rules, relation structures, experiments, measurements, and deployment code visible together. A faster run is useful only when the validated data operation remains exact. Image round-trip is the current application gate; future storage and analysis functions need their own exact invariants.

### 32. Certificate-backed metric-vector retrieval and native-domain comparison — completed; no production promotion

Step 32 is implemented in `scripts/tct_phase5_step32_certificate_metric_retrieval.py`. It evaluates the same bounded retrieval contract over five real images, two independent channel streams from real PCM16 audio, and 1,000 row-local puzzle streams. Each stream is split at its midpoint; test transitions remain internal to the stream, channel, or puzzle row. A deterministic evenly spaced sample of 256 held-out transitions per domain is used for the expensive metric scans, with available and tested denominators recorded explicitly.

The artifact is `working/phase5_step32_certificate_metric_retrieval.json`, SHA-256 `ae4a315b2b1b2675bf7e7e2961503a3da690dc838f830b522bc0a9afd7e10fcf`. It records source hashes, replay hashes, reversible mappings, candidate recall, weighted rank numerators and denominators, literal/escape counts, certificate states, exact operation counts, wall time, peak RSS, and the relation/global-frequency baselines. The audio mapping remains signed PCM16 to `RGB(0, high_byte, low_byte)` with exact inverse; the puzzle mapping remains a sorted exact-integer codebook ordinal with no semantic claim for ordinal RGB proximity.

The RGB certificate layer returned `certified_tie_complete` for all 1,792 sampled RGB queries and matched the independent exhaustive RGB top-256 oracle with zero candidate-list mismatches. The certificate module now also reports exact populated-bin visits, gathered-value totals, and distance-evaluation counts; this telemetry does not alter candidate values, ordering, or the production image path. Native audio and puzzle proximity scans are explicitly labelled `exact_exhaustive`, not treated as RGB certificates.

The audio result is informative. Across the two channels, the RGB metric recalled 19/256 sampled held-out targets, while exact native absolute PCM-amplitude distance recalled 95/256. The RGB candidate set overlapped the native candidate set by 4,970/256 candidates in aggregate, but the metrics are not equivalent: native distance is the declared domain-native criterion and has the stronger sampled target recall. The causal relation and global-frequency baselines each recalled 5/256 on this bounded sample. The mapping and channel-boundary checks passed.

The puzzle result is a genuine coverage limitation rather than a certificate failure. RGB and native exact-integer retrieval both recalled 0/256 sampled targets because the held-out row-local target values were absent from the midpoint training palette; all 256 queries therefore escaped literally. The RGB and native candidate sets overlapped by 7,428/256 candidates, but this overlap does not establish semantic usefulness. The reversible 28,538-value codebook and all row boundaries passed. The next puzzle experiment must address codebook coverage or use a row-aware/monotone generation relation before interpreting proximity recall.

The image sample illustrates workload dependence: OtOb recalled 229/256 with RGB certificate retrieval, while the photographic samples recalled only 1/256, 4/256, 8/256, and 17/256. These are bounded held-out retrieval measurements, not changes to the image predictor's production policy. No production default, width, quota, relation path, or deployment record is changed.

Decision: Step 32 establishes a reusable certificate-backed metric-vector report and demonstrates that reversible mappings integrate cleanly with CubeCode's address and relation structures. It does not establish a universal RGB metric. For non-image domains, native-domain distance must remain visible beside RGB distance; audio currently favours the native amplitude metric on this sample, and puzzles require a coverage/structure-aware follow-up. The next logical work is spatial/shape analysis queries over the same stream/index contract and a puzzle-specific monotone/row-local retrieval baseline, not promotion of RGB proximity.

### 33. Exact spatial and shape analysis over the stream/index contract — pilot completed

Step 33 is implemented in `scripts/tct_phase5_step33_spatial_shape_analysis.py`. It is deliberately analysis-only: it does not assign candidate ownership, change prediction quotas, or modify the production image path. The pilot uses the five real image streams, two independent PCM16 channel streams from 300,000 frames, and 1,000 row-local puzzle streams.

The reproducible artifact is `working/phase5_step33_spatial_shape_analysis.json`, SHA-256 `09a07ea63cb88b1b10c60f87c8a6894845427ef9b06e5b43668c4c87cbbd07bc`. For each domain, a deterministic set of 128 observed addresses plus one absent address was queried. The index stores exact site features and shape signatures; every indexed result was compared with an exhaustive scan. All 903 indexed queries matched, all mapping round-trips passed, and all first/last stream boundary checks passed.

Image shape uses exact four-neighbour raster geometry: coordinate, neighbour-presence mask, and squared RGB distance to each present neighbour. Audio and puzzle shape uses exact one-dimensional predecessor/successor presence and native integer deltas. The resulting signature counts were 42,656, 32,327, 43,732, 38,312, and 14,349 for the five images; 244,099 for the two-channel audio stream set; and 28,779 for the puzzle rows. These are descriptive structure counts, not evidence that the signatures predict held-out targets.

The pilot establishes that spatial/shape features can be attached to the same exact address/relation/index contract without joining streams or introducing floating-point arithmetic. The next step is to analyse feature coverage, collision rates, and conditional distributions against the Step 32 metric vector. Any predictive use must still pass a frozen causal validation gate; no such gate is opened by Step 33.

### 34. Feature coverage, collision structure, and puzzle monotone baseline — completed; diagnostic only

Step 34 is implemented in `scripts/tct_phase5_step34_feature_coverage_monotone.py`; the reproducible artifact is `working/phase5_step34_feature_coverage_monotone.json`, SHA-256 `715b4e98d452e57fed6808241c0f7ed95dfe1fdb1bc7c498c1e19dbe3681b80d`.

The analysis separates causal context keys from full-neighbourhood shape keys. It uses the five real images, two PCM16 channel streams, and 1,000 puzzle rows, with midpoint splits and no cross-stream transitions. The result is diagnostic only; no feature receives predictive ownership.

The causal-context coverage result is strongly class-dependent. The four photographic image samples had 0/256 sampled repeated causal contexts; OtOb had 218/256, with 203/218 exact target hits when the context was seen in training. Audio had 68/256 repeated causal contexts but 0/68 exact target hits under the specific previous-address/position-modulo-32 key. Puzzles had 0/256 repeated causal contexts. This explains why a high-context image can support shape analysis while a nearly unique photographic or row-local context cannot support a frozen lookup predictor.

The puzzle-native baseline was evaluated over all 15,460 row-local held-out transitions. Global frequency recalled 42, row-local observed-successor relation recalled 31, and the exact row-local smallest-observed-value-greater-than-previous monotone successor was available for only 21 transitions and hit 1. Only 3/15,460 held-out values were already present in the corresponding row's training value set. The monotone structure is therefore real but the midpoint split leaves almost no exact value coverage; no RGB semantic conclusion follows.

Decision: Step 34 supports coverage-aware analysis and rejects unconditional shape or monotone ownership. The next useful operation is a prequential/rolling-window evaluation that measures how coverage grows as each stream advances, while preserving exact boundaries. It must distinguish storage coverage, context coverage, and target recall rather than collapsing them into one score.

### 35. Rolling and prequential coverage analysis — completed; no promotion

Step 35 is implemented in `scripts/tct_phase5_step35_rolling_prequential_coverage.py`; the reproducible artifact is `working/phase5_step35_rolling_prequential_coverage.json`, SHA-256 `fbe60561b49e5f08cd030782a3c8dfaa65716ae4559986a050b9a2ebfe794431`.

The evaluation uses seven fixed rational checkpoints, from 1/8 through 8/8 of each independent stream. At each block, only the prefix before that block is frozen training history. The next block is evaluated without within-block updates. Raster streams, audio channels, and puzzle rows are never joined. The first implementation caught and corrected a final-block off-by-one error; the accepted artifact uses half-open block endpoints and passed compilation, JSON parsing, mapping round-trips, and the all-checks flag.

The rolling result distinguishes address coverage from relation recall. OtOb retained high coverage and relation performance throughout: its seven block relation hits were 7,064/8,192, 7,491/8,192, 4,873/8,192, 6,700/8,192, 7,393/8,192, 7,093/8,192, and 7,274/8,192. Audio target-address coverage rose from 38,263/75,000 in the first block to 74,309/75,000 in the final block, while relation hits remained only 172/75,000 to 826/75,000. The photographic image streams were sparse and uneven; their late-block coverage improved but relation recall generally remained low.

Puzzle rows had zero target-address coverage, predecessor coverage, relation hits, and global-frequency hits in every rolling block. This is consistent with the row-local contract: values are largely new within each row, so a global codebook does not create within-row training coverage. The native monotone successor was available in only one first-block transition and never hit. This is a coverage limitation, not evidence that the reversible mapping failed.

Decision: rolling/prequential analysis validates that coverage evolves materially by domain and that midpoint results alone are insufficient. It does not justify a universal relation or RGB policy. The next operation is to compare rolling coverage with exact storage cost and bounded literal/escape payload cost, then consider domain-specific context pooling only where stream-boundary and causal contracts permit it.

### 36. Exact rolling storage and literal-cost analysis — completed; no compression promotion

Step 36 is implemented in `scripts/tct_phase5_step36_rolling_storage_literal_cost.py`; the reproducible artifact is `working/phase5_step36_rolling_storage_literal_cost.json`, SHA-256 `b9c4fafff5aa1d72f52011306b317df2cd350198f917af64e1f99e6f51cd8d55`.

The byte contract is explicit. Raw packed-address storage is 3 bytes per address. A candidate hit costs one rank byte. A miss is reported in two views: a minimum payload view using 3 literal bytes, and an explicit token view using one escape byte plus 3 literal bytes. Global-frequency and predecessor-relation metadata are measured separately as address/count tables and are never hidden inside a payload ratio. Each rolling block uses only its frozen prefix and preserves stream boundaries.

The payload result is coverage-dependent. Across the five image streams, the structured OtOb case achieved 47,861/57,344 relation hits and 51,091/57,344 global hits over the rolling blocks, reducing payload substantially. The photographic cases had only 8–250 relation hits per roughly 28,672–38,304 transitions, so minimum-view payload savings were only 16–1,190 bytes and the explicit escape-token view was larger than raw storage. Audio had 3,254/525,000 relation hits and 6,926/525,000 global hits; minimum-view savings were only 6,508 and 13,852 bytes, while explicit escape-token payload was larger than raw by 515,238 and 504,222 bytes respectively. Puzzles had zero relation hits and 4/26,975 global hits, giving no meaningful payload reduction.

Metadata dominates when every rolling block is treated as independently self-describing: the aggregated relation tables are much larger than the payloads. These are intentionally separate accounting fields, not a claim that a deployed codec would repeat the tables. The result establishes an exact cost model and rejects any blanket compression claim or production promotion. Future storage work must specify model reuse, table persistence, and escape coding before comparing total byte cost.

### 37. Test bounded context pooling — completed; no promotion

Step 37 is implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`; the full reproducible result is `working/phase5_step37_bounded_context_pooling.json`, SHA-256 `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`. The pilot is retained in `working/phase5_step37_bounded_context_pooling_pilot.json`.

Strict mode builds one causal predecessor table per stream. The pooled mode combines only within-stream causal prefix edges from all streams at the same checkpoint. It never creates transitions across raster, audio-channel, or puzzle-row boundaries. Pooled-only hits are provenance-labelled when the `(previous, target)` edge is supported only by another stream.

All compilation, JSON, reversible-mapping, and boundary checks passed. At the final rolling block, pooled and strict image results were identical: OtOb 7,251/8,192, the three photographic samples 0/4,096, 0/5,472, and 1/5,440, and the additional image 526/5,440. Audio rose from 826/75,000 strict relation hits to 1,617/75,000 pooled hits, but all 791/75,000 pooled-only hits relied exclusively on the other channel. Puzzle rows rose from 0/4,284 row-local hits to 14/4,284 pooled hits, and all 14 were supported exclusively by another row.

This is evidence for explicit model sharing, not for causal within-stream prediction. Pooled context is therefore opt-in and cannot replace channel-local or row-local metrics. No production image default changed.

### 38. Measure exact model persistence and reuse cost — completed; no promotion

Step 38 is implemented in `scripts/tct_phase5_step38_model_persistence_reuse.py`. The full artifact is `working/phase5_step38_model_persistence_reuse.json`, SHA-256 `9d015672e94424707e0a83e0ce663d733e94ee72376eca04a0689182f69e1c7d`; the bounded real-data pilot is `working/phase5_step38_model_persistence_reuse_pilot.json`.

The analysis keeps payload and model bytes separate. It uses 3-byte raw addresses, 1-byte rank hits, 3-byte minimum literals, 1-byte escape plus 3-byte explicit literals, 7-byte frequency entries, and 10-byte relation edges. It reports both self-contained per-block models and frozen models trained at a checkpoint and reused through 8/8, including model bytes per transition and per declared reuse unit.

The full run used five real images, 300,000 frames of stereo PCM16 audio, and all 1,000 puzzle rows. At the 1/8 frozen-reuse checkpoint, OtOb was the positive reuse case: strict relation metadata was 12,550 bytes and payload was 99,594 bytes versus 172,032 raw payload bytes, for a net 59,888-byte saving. Its global-frequency view saved 75,543 bytes. The other four images remained metadata dominated. Audio relation metadata was 741,650 bytes for 1,572,768 payload bytes versus 1,575,000 raw; pooled audio reduced metadata to 737,350 bytes but remained dominated. Puzzle pooled global frequency was the smallest tested model at 7,980 bytes and reduced payload to 79,945 versus 80,925 raw, but total cost still exceeded raw by 7,000 bytes.

The reuse horizon matters. At later checkpoints, the suffix is shorter while the frozen model is larger; OtOb relation therefore becomes metadata dominated at 7/8. This establishes that persistence can convert payload savings into a net benefit only for sufficiently structured, repeatedly reused streams. No universal compression claim and no production image change are justified.

The next phase should use these measured reuse curves to define a conservative promotion rule, if any: a model may be reused only when its declared scope, boundary assumptions, model bytes, payload bytes, and exact replay contract are all recorded. Otherwise raw storage remains the honest baseline.

### 39. Apply a conservative model-use gate — completed; analysis only

Step 39 is implemented in `scripts/tct_phase5_step39_model_use_gate.py`. The pilot gate artifact is `working/phase5_step39_model_use_gate_pilot.json`, SHA-256 `021eafcd6abd41f168bfd8901141ce33c94323b51680471b7308437b48fbb205`. The full artifact is `working/phase5_step39_model_use_gate.json`, SHA-256 `29cf10c6bd00f26e4b4fb0bd15db60e0f705e70cae23f84e726f7b2ac01e8e04`.

The exact gate accepts only frozen-reuse rows with strict stream-local scope, positive model/payload/reuse denominators, and total model-plus-payload bytes below raw storage in both minimum-literal and explicit-token views. Pooled results remain diagnostic because they depend on an explicit cross-stream sharing assumption.

The pilot tested 42 strict rows and accepted 10. The full run tested 98 strict rows and accepted 10. Every accepted row came from OtOb; audio, puzzles, and the other four images had zero strict eligible rows. No production image path or default changed.

The result supports a narrowly scoped storage-use decision, not universal compression. Any future integration must carry the model scope, reuse horizon, model bytes, payload bytes, explicit-token result, and exact replay contract with the stored data.

### 40. Close the exact rank/escape token contract — completed; no promotion

Step 40 is implemented in `scripts/tct_phase5_step40_token_framing_contract.py`. The pilot artifact is `working/phase5_step40_token_framing_contract_pilot.json`, SHA-256 `f2c4f490ea7ebfbf157d1d9f621dbf5c7584e034d55d9199303c5d5f720e7db0`; the full artifact is `working/phase5_step40_token_framing_contract.json`, SHA-256 `17d460870d72e8b4d7ccdfc9c6d3d24c59fef5f5f2a497434b45dc70c1365d65`.

The one-byte rank plus one-byte escape abstraction cannot retain all 256 ranks without a collision. The concrete analysis therefore adds a miss bitmap: one bit per transition, one byte per hit rank, and three literal bytes per miss. Exact ceiling and byte-sum assertions passed.

The full run accepted 11 strict bitmap-framed rows, all from OtOb. No other image, audio, or puzzle row passed. A pilot-only pooled audio positive remains diagnostic and is not eligible for the strict result. This closes the accounting contract but does not yet implement a wire serializer or decoder; no production image default changed.

The next phase is an actual persisted-model encoder/decoder replay over the eligible real stream, with byte-for-byte model and payload records, bitmap framing, exact round-trip, and rejection tests for ineligible scopes.

### 41. Test reversible read perspectives — completed; audio delta path validated diagnostically

Step 41 is implemented in `scripts/tct_phase5_step41_reversible_read_perspectives.py`. The pilot artifact is `working/phase5_step41_reversible_read_perspectives_pilot.json`, SHA-256 `ba32df730ab7ce3c594d07717d621f5e21fe3e9fac144b057b860962740baa9e`; the full artifact is `working/phase5_step41_reversible_read_perspectives.json`, SHA-256 `c59f554a4ebf53fe2874d70132d85fa440bb9ee6279cf5bbea9c90aeca996632`.

The audio delta perspective uses an absolute first PCM16 sample and exact subsequent sample differences, shifted into the 24-bit address space. At the final rolling block it improved relation hits from 826/75,000 to 23,062/75,000 and global-frequency hits from 911/75,000 to 30,105/75,000. Bitmap-framed payload savings versus raw were +36,748 bytes for relation and +50,834 bytes for global frequency before model metadata. Exact channel-local reconstruction passed.

The puzzle gap perspective uses a sorted exact gap codebook and preserves row boundaries. It remained relation-zero and improved global hits only from 1/4,284 to 6/4,284; both original and gap payloads remained negative. This is an informative control against arbitrary perspective promotion.

This is not yet a production or persisted audio codec. The result supports a representation-dependent audio path, not a universal RGB claim. The next phase is exact model/payload encode/decode replay for the successful audio delta view, with absolute PCM as the ablation.

### 42. Persisted-model encoder/decoder replay for temporal-delta audio — completed; exact replay, no promotion

Step 42 is implemented in `scripts/tct_phase5_step42_persisted_audio_replay.py`. The pilot artifact is `working/phase5_step42_persisted_audio_replay_pilot.json`, SHA-256 `a9bbcb384bf94cc2b84e6d6119fa4d5147090ba8a94f2eab1bcb9786008766bf`; the full artifact is `working/phase5_step42_persisted_audio_replay.json`, SHA-256 `0489fcf3ebbd98b1701d0df56efea204fdbafa4c49f74d771f4af8b6dd8d14f6`.

The replay freezes a strict channel-local model, serializes it as a canonical JSON body with binary magic and length prefix, hashes and reloads it, then encodes a wire payload using the exact Step 40 bitmap contract: one miss bit per transition, one zero-based rank byte for a hit, and one three-byte literal address for a miss. The payload also carries stream position, training boundary, previous address, PCM predecessor state, channel, and perspective identity.

Both absolute PCM16 addressing and temporal-delta addressing were replayed over real stereo PCM16 audio, first 4,096 frames in the pilot and first 300,000 frames in the full run, at every rolling checkpoint. Exact decoded PCM16 samples matched the source for every channel, view, and checkpoint. Rejection tests passed for tampered model hashes, truncated payloads, wrong perspective, wrong orientation, and wrong position axis. The run completed with `production_change=false` in 17.67 seconds and peak RSS 112,768 KiB.

At the final 7/8 block over 75,000 transitions, absolute addressing had 826 relation hits and a payload delta of -7,774 bytes; temporal deltas had 23,062 relation hits and a payload-only delta of +36,698 bytes. However, strict persisted model metadata was 3,939,351 bytes for absolute addressing and 2,509,930 bytes for temporal deltas. Including the persisted model, total deltas were -3,947,125 and -2,473,232 bytes respectively. Therefore the temporal-delta wire replay is exact and materially better than the control, but it is not yet a storage promotion.

The position/orientation observation is now explicit in the contract: this experiment uses the `time` position axis and `forward_time` orientation. A future rotation, reversal, or other perspective-to-data adjustment must be a declared invertible transform and must change the model/payload identity; it cannot be silently applied.

### 43. Evaluate explicit persisted-model reuse horizons — completed; exact arithmetic audit passed, no net-storage promotion

Step 43 is implemented in `scripts/tct_phase5_step43_model_reuse_horizons.py`. The pilot artifact is `working/phase5_step43_model_reuse_horizons_pilot.json`, SHA-256 `b0266625c733fca9d66f0d70e6d4a3e7612ec97b634e3bf987412492b08a6357`; the full artifact is `working/phase5_step43_model_reuse_horizons.json`, SHA-256 `0046f167d1e96ebb365d67b403ef5de6456bfab837658020347b742ae361dac6`.

A model is frozen at an explicit 1/8 or 4/8 checkpoint and reused without updates for requested horizons of 1, 2, 4, or 7 blocks, clipped to the remaining stream. Each block carries a raw 32-byte SHA-256 digest binding it to the persisted model. The model is charged once per channel and horizon, while repeated digest bytes are charged in each payload.

The exact-arithmetic audit covered Step 43 and its Step 42 dependency. It found no float literals, `float()` calls, or true-division operators. All data, address, rank, count, byte, ratio, acceptance, and amortization quantities are integer-valued; only `elapsed_seconds` is a wall-clock diagnostic and RSS is an integer resource diagnostic. Full replay passed exact PCM16 reconstruction for every channel, perspective, anchor, horizon, and block.

For the best temporal-delta horizon, a model frozen at 1/8 and reused through 7 blocks covered 525,000 transitions. The model cost was 458,870 bytes; total persisted storage was 2,035,222 bytes versus 1,575,000 raw address bytes, a deficit of 460,222 bytes. The one-block, two-block, and four-block deficits were 459,570, 460,122, and 461,816 bytes. The absolute control at the same 7-block horizon had a 655,952-byte model and a 720,150-byte deficit. Reuse amortizes model cost relative to one block, but the tested horizon does not reach net storage savings.

The conclusion is exact and bounded: the temporal-delta perspective remains better than absolute PCM, and persisted-model reuse works across multiple blocks, but the current relation model does not amortize sufficiently over the tested 300,000-frame span. The next candidate is compact persisted model accounting or a longer reuse experiment, without weakening the exact wire or perspective identity contracts.

### 44. Compact persisted-model representation — completed; exact semantic equality, substantial overhead reduction, no promotion

Step 44 is implemented in `scripts/tct_phase5_step44_compact_persisted_model.py`. The pilot artifact is `working/phase5_step44_compact_persisted_model_pilot.json`, SHA-256 `d9428edbe03593430191ee5bedff2bbbd2313c93c74e086bb269164825bdeeb8`; the full artifact is `working/phase5_step44_compact_persisted_model.json`, SHA-256 `5aa434af10c4cfa6e8bef830a6b70422122affd4a62f961b7663eacfedc179e1`.

The compact record replaces only the canonical JSON persisted-model representation. It stores the declared perspective/channel/position/orientation identity, training boundary, sorted predecessor contexts, 24-bit predecessor addresses, 16-bit candidate counts, and 24-bit candidate addresses. Global-frequency state is omitted because this strict replay uses relation candidates only. The Step 42 candidate lists are the reference; the compact loader must reproduce them exactly before replay is allowed.

The pilot and full runs passed candidate-list equality, exact PCM16 reconstruction for both absolute and temporal-delta views, and rejection tests for truncated models, wrong model hashes, wrong perspectives, and wrong payload digests. The Step 44 arithmetic audit also passed for the script and Step 42 dependency; data and accounting values remain integer-only.

Over the full 7-block span from the 1/8 anchor, temporal-delta model bytes fell from 458,870 to 227,687, saving 231,183 bytes. Total persisted bytes fell from 2,035,222 to 1,804,039, reducing the raw-storage deficit from 460,222 to 229,039 bytes. Absolute PCM model bytes fell from 655,952 to 326,234, saving 329,718 bytes; its deficit fell from 720,150 to 390,432 bytes. Payload bytes and hit counts were unchanged because candidate order and the Step 40 payload contract were unchanged.

Conclusion: compact persisted state is a validated, representation-preserving improvement and removes roughly half of the temporal-delta model overhead in this run, but the current seven-block span remains net-negative. No production path changed.

#### Step 44 schema and overhead review — completed

The reproducible inspection is `scripts/tct_phase5_step44_schema_overhead_review.py`, with report `working/phase5_step44_compact_schema_overhead_review.json`, SHA-256 `695d8e6c2cca44a541fc936dff05cd9677e6f1dfcc9baf85afecf2595efc4641`.

The exact compact-model binary schema is big-endian:

```text
outer header = magic[6] + body_length[4]
body fixed   = perspective_code[1] + channel[1] + position_code[1]
               + orientation_code[1] + train_end[4] + context_count[4]
context      = predecessor_address[3] + candidate_count[2]
               + candidate_address[3] repeated candidate_count times
model bytes  = 10 + 12 + 5*context_count + 3*candidate_address_count
```

The position code is `0=time`; the orientation code is `0=forward_time`. Candidate addresses and predecessors are exact unsigned 24-bit RGB addresses. No floating point is used by the inspection.

Across both channels at the 1/8 anchor, the absolute control has 20 outer-header bytes, 24 fixed-body bytes, 103,695 context-record bytes, and 222,495 candidate-address bytes. Temporal delta has 20 outer-header bytes, 24 fixed-body bytes, 18,705 context-record bytes, and 208,938 candidate-address bytes.

Each of the seven aggregated blocks contains 225,000 raw address bytes, 50 fixed payload-header bytes, 9,376 bitmap bytes, and 64 repeated model-digest bytes. Absolute hit counts by block are `172, 200, 119, 175, 151, 134, 165`; wrapped payload sizes are `234,146, 234,090, 234,252, 234,140, 234,188, 234,222, 234,160`. Temporal-delta hit counts are `4,395, 4,469, 4,347, 4,296, 4,815, 5,120, 5,097`; wrapped payload sizes are `225,700, 225,552, 225,796, 225,898, 224,860, 224,250, 224,296`.

Seven-block totals are 525,000 transitions per aggregate view. Absolute payload components are 1,572,768 token bytes plus 65,632 bitmap bytes, 350 fixed-header bytes, and 448 digest bytes, totaling 1,639,198 wrapped payload bytes. Temporal-delta components are 1,509,922 token bytes plus the same 65,632 bitmap, 350 fixed-header, and 448 digest bytes, totaling 1,576,352 wrapped payload bytes.

The review confirms the compact representation is a full primitive record rather than an opaque lazy shortcut. It changes persisted representation only; candidate order, relation semantics, exact addresses, payload contract, and decoded PCM16 remain unchanged. Any future lazy layer should be added above this auditable primitive record, not substituted for it.
