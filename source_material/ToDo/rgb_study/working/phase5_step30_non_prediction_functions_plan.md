

## Step 32 result: certificate-backed metric-vector retrieval

Implemented in `scripts/tct_phase5_step32_certificate_metric_retrieval.py`; reproducible output is `working/phase5_step32_certificate_metric_retrieval.json` with SHA-256 `ae4a315b2b1b2675bf7e7e2961503a3da690dc838f830b522bc0a9afd7e10fcf`.

The report uses real sources only: five images, the first 300,000 frames of `rain_london.wav` as two independent PCM16 channel streams, and all 1,000 puzzle rows. Every stream is midpoint-split with row/channel boundaries preserved. Expensive proximity scans use an evenly spaced deterministic sample of 256 held-out transitions per domain; each report retains both available and tested denominators.

The report now satisfies the metric-vector contract: source and replay hashes; address/mapping round-trip; RGB and native candidate recall; weighted rank; literal/escape count; certificate states; relation and global-frequency baselines; exact operation counts; wall time; and process peak RSS. The RGB certificate returned `certified_tie_complete` for all 1,792 sampled RGB queries and matched exhaustive RGB top-256 candidates with zero mismatches. Native audio/puzzle scans are explicitly `exact_exhaustive` and are not represented as RGB certificates.

The native comparison is decisive about interpretation, not about universal performance. On the audio sample, RGB recalled 19/256 and native absolute PCM-amplitude distance recalled 95/256; the causal relation and global-frequency baselines each recalled 5/256. On puzzles, RGB and native integer-distance retrieval each recalled 0/256 because the held-out values were absent from the midpoint training palette; all 256 queries escaped. The puzzle ordinal mapping is reversible, but no semantic proximity claim is allowed. These results validate the report and mapping contracts, not a universal RGB retrieval metric.

Acceptance status: source/replay/mapping checks passed; RGB certificate oracle checks passed; relation paths remained stream-local; exact operation identities passed; no production image code or default changed. Remaining limitation: the native scans are bounded-sample measurements because full quadratic scans over every held-out transition are not a practical production retrieval algorithm. Next work is spatial/shape analysis over the same index and a coverage-aware, row-local/monotone puzzle retrieval baseline.

## Step 33 result: exact spatial and shape analysis

Implemented in `scripts/tct_phase5_step33_spatial_shape_analysis.py`; reproducible output is `working/phase5_step33_spatial_shape_analysis.json` with SHA-256 `09a07ea63cb88b1b10c60f87c8a6894845427ef9b06e5b43668c4c87cbbd07bc`.

This pilot is analysis-only. It builds an exact address-feature index over five real images, two independent PCM16 channel streams, and 1,000 puzzle-row streams. Image features are four-neighbour raster masks and exact squared RGB neighbour geometry. Audio and puzzle features are predecessor/successor presence and exact native-integer deltas. A deterministic 128-observed-plus-one-absent query set per domain is checked against exhaustive feature scans.

All 903 indexed queries matched exhaustive results; all mapping round-trips and stream-boundary checks passed. The result establishes that spatial and local shape descriptors can share the address/relation/index contract without cross-stream transitions or floating-point arithmetic. It does not establish predictive gain. Next work is coverage/collision/conditional-distribution analysis against the Step 32 metric vector, followed by any causal predictive gate only if the descriptive evidence supports one.

## Step 34 result: feature coverage and puzzle-native monotone baseline

Implemented in `scripts/tct_phase5_step34_feature_coverage_monotone.py`; output is `working/phase5_step34_feature_coverage_monotone.json` with SHA-256 `715b4e98d452e57fed6808241c0f7ed95dfe1fdb1bc7c498c1e19dbe3681b80d`.

The diagnostic separates causal context from full-neighbourhood shape. Across real images, independent PCM16 channels, and row-local puzzles, it reports train/test context coverage, target concentration, collision distributions, and exact integer operation counts. Full-neighbourhood shape is explicitly non-causal and descriptive only.

OtOb had 218/256 sampled causal contexts covered and 203/218 exact target hits; the four photographic samples had 0/256 covered contexts. Audio had 68/256 covered contexts and 0/68 target hits. Puzzles had 0/256 covered contexts. The full row-local puzzle baseline over 15,460 transitions recalled 42 with global frequency, 31 with row-local observed successors, and 1/21 available transitions with the native monotone successor. Only 3/15,460 targets were present in the same row's training values.

Acceptance status: real-source, mapping, boundary, and deterministic split requirements passed; no production change. Next work is rolling/prequential coverage analysis, not unconditional shape or monotone promotion.

## Step 35 result: rolling and prequential coverage

Implemented in `scripts/tct_phase5_step35_rolling_prequential_coverage.py`; output is `working/phase5_step35_rolling_prequential_coverage.json` with SHA-256 `fbe60561b49e5f08cd030782a3c8dfaa65716ae4559986a050b9a2ebfe794431`.

Each independent stream uses seven fixed rational checkpoints. The prefix before each block is frozen training history and the following half-open block is evaluated without within-block updates. The report separates target-address coverage, predecessor coverage, relation top-256 hits, global-frequency hits, and puzzle-native monotone availability.

OtOb retains high rolling relation recall; audio address coverage grows from 38,263/75,000 to 74,309/75,000 while relation hits remain sparse; photographic image results are uneven and late-improving. Puzzle row-local target coverage and relation recall remain zero at every checkpoint, confirming that row-local value novelty—not merely RGB geometry—is the main limitation under this protocol. The corrected artifact passes all checks and changes no production default.

Next work is exact storage/literal-cost analysis over the rolling blocks, followed by carefully justified context pooling only where it does not violate channel, row, raster, or causal boundaries.

## Step 36 result: exact rolling storage and literal-cost accounting

Implemented in `scripts/tct_phase5_step36_rolling_storage_literal_cost.py`; output is `working/phase5_step36_rolling_storage_literal_cost.json` with SHA-256 `b9c4fafff5aa1d72f52011306b317df2cd350198f917af64e1f99e6f51cd8d55`.

The declared byte contract is 3 bytes per raw address, 1 byte per candidate rank, and either 3 literal bytes on a minimum-payload view or 1 escape plus 3 literal bytes on an explicit-token view. Global-frequency and relation-table metadata are separate measured fields. Across rolling blocks, OtOb had enough candidate coverage for large payload savings; photographic images, audio, and puzzles did not. Explicit escape tokens made sparse cases larger than raw storage. Metadata dominates when tables are counted independently per block, so no compression promotion is justified.

Acceptance status: exact integer byte arithmetic, real-source mappings, rolling stream boundaries, JSON parsing, and no-production-change checks passed. Future storage evaluation must define table reuse and persistence before total-cost comparison.

## Step 37 result: bounded context pooling with explicit boundary provenance

Implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`. The full real-data artifact is `working/phase5_step37_bounded_context_pooling.json` with SHA-256 `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`. A smaller real-data pilot is retained at `working/phase5_step37_bounded_context_pooling_pilot.json`.

The experiment compares strict per-stream relation tables with an opt-in pooled relation table. Pooled tables combine only causal prefix edges that were observed inside each source stream; they never synthesize a transition across a raster, audio-channel, or puzzle-row boundary. Each pooled-only hit is additionally labelled when its `(previous, target)` edge is supported only by another stream.

The pilot passed compilation, JSON parsing, reversible audio and puzzle mappings, and boundary checks. The structured OtOb raster was unchanged. In the pilot, audio relation hits increased from 11/1,024 strict to 24/1,024 pooled, but all 13 pooled-only hits used evidence from the other channel. The 32-row puzzle pilot produced one pooled-only hit, also supported only by another row.

The full run used five real images, the first 300,000 frames of real stereo PCM16 audio as two independent channel streams, and all 1,000 puzzle rows. At the final rolling block, image results were unchanged: OtOb was 7,251/8,192 under both modes; the photographic images remained at 0/4,096, 0/5,472, and 1/5,440; and the additional image remained 526/5,440. Audio increased from 826/75,000 strict relation hits to 1,617/75,000 pooled, with 791/75,000 pooled-only hits relying exclusively on the other channel. Puzzle rows increased from 0/4,284 row-local hits to 14/4,284 pooled hits, all 14 relying exclusively on another row.

Conclusion: pooled context is a model-sharing option, not a causal within-stream improvement. It may be valid when cross-stream training evidence is explicitly allowed, but it must not replace strict channel-local or row-local results. No production change is justified. The next phase will measure exact model persistence and reuse costs, keeping self-contained per-block, shared reusable, and amortized metadata views separate from payload bytes.

## Step 38 result: exact model persistence and reuse accounting

Implemented in `scripts/tct_phase5_step38_model_persistence_reuse.py`. The pilot is `working/phase5_step38_model_persistence_reuse_pilot.json`; the full real-data artifact is `working/phase5_step38_model_persistence_reuse.json` with SHA-256 `9d015672e94424707e0a83e0ce663d733e94ee72376eca04a0689182f69e1c7d`.

The byte contract is explicit and exact: packed-address payloads remain 3 bytes per raw address; a candidate hit is 1 rank byte; a miss is either 3 literal bytes or 1 escape byte plus 3 literal bytes. Frequency metadata uses 7 bytes per address-count entry and relation metadata uses 10 bytes per previous-target-count edge. Model bytes and payload bytes are never combined into a hidden ratio.

For each rolling checkpoint, the report measures two views. The self-contained view charges a model trained on the prefix for the immediately following block. The frozen-reuse view charges that model once and evaluates every later block through 8/8 without updating it. It reports model bytes per evaluated transition and per declared reuse unit. Strict models remain one per stream. Pooled models are one opt-in domain model assembled only from within-stream prefix edges; they are not presented as row-local or channel-local evidence.

The pilot passed compilation, JSON parsing, exact byte identities, audio and puzzle mapping round-trips, and all model/payload arithmetic checks. The full run used five real images, 300,000 frames of real stereo PCM16 audio, and all 1,000 puzzle rows. At the 1/8 frozen-reuse checkpoint using the minimum-literal view:

- OtOb was the positive image reuse case: 12,550 model bytes plus 99,594 payload bytes against 172,032 raw payload bytes, a net 59,888-byte saving. Its global-frequency view charged 3,647 model bytes and 92,842 payload bytes, a net 75,543-byte saving.
- The other four image cases remained model-cost dominated. Their strict relation deltas versus raw payload were -54,388, -39,726, -53,794, and -50,490 bytes respectively; negative means model metadata exceeded payload savings.
- Audio strict relation charged 741,650 model bytes and 1,572,768 payload bytes against 1,575,000 raw bytes; pooled relation reduced model cost slightly to 737,350 bytes but remained metadata dominated. Pooled global frequency reduced model cost to 87,269 bytes, but remained 73,459 bytes above raw after payload accounting.
- Puzzles were sparse under the relation method. Strict relation charged 24,560 model bytes for 80,925 raw payload bytes with no payload reduction. Pooled global frequency reduced metadata to 7,980 bytes and payload to 79,945 bytes, but still remained 7,000 bytes above raw.

The structured OtOb result is the positive reuse case, but it is not universal: later checkpoints shorten the reuse horizon while model metadata grows, and even OtOb becomes metadata dominated at 7/8 for relation pooling. The result validates model-persistence accounting and identifies when reuse can matter; it does not justify a general compression claim or production change.

## Step 39 result: conservative model-use gate — analysis only; no promotion

Implemented in `scripts/tct_phase5_step39_model_use_gate.py`. The bounded pilot gate artifact is `working/phase5_step39_model_use_gate_pilot.json`, SHA-256 `021eafcd6abd41f168bfd8901141ce33c94323b51680471b7308437b48fbb205`. The full gate artifact is `working/phase5_step39_model_use_gate.json`, SHA-256 `29cf10c6bd00f26e4b4fb0bd15db60e0f705e70cae23f84e726f7b2ac01e8e04`.

The gate is deliberately conservative. It considers only frozen-reuse rows; requires strict stream-local scope; requires total bytes including model metadata to be below raw payload in both the minimum-literal and explicit-token views; and requires positive model, payload, and reuse denominators. Pooled-domain rows are reported as diagnostics only and never enter the strict eligible result.

The pilot tested 42 strict rows and accepted 10; all accepted rows came from the OtOb image. The full run tested 98 strict rows and accepted 10; again all 10 came from OtOb. No photographic image, audio stream, or puzzle-row model passed both byte views. The pooled diagnostic set also contained 10 positive rows, but those do not alter the conservative decision because pooling is a separate cross-stream model-sharing assumption.

This gate is an auditable storage-use decision, not a production codec change. It establishes that model reuse may be used for a specific structured stream and declared horizon only when the full model-inclusive byte contract remains net-positive under explicit escape-token accounting. No general compression claim and no image production promotion are justified.

## Step 40 result: exact bitmap-framed token contract — analysis only

Implemented in `scripts/tct_phase5_step40_token_framing_contract.py`. The pilot artifact is `working/phase5_step40_token_framing_contract_pilot.json`, SHA-256 `f2c4f490ea7ebfbf157d1d9f621dbf5c7584e034d55d9199303c5d5f720e7db0`. The full artifact is `working/phase5_step40_token_framing_contract.json`, SHA-256 `17d460870d72e8b4d7ccdfc9c6d3d24c59fef5f5f2a497434b45dc70c1365d65`.

Step 39 exposed a wire-format ambiguity: one byte has 256 values, so it cannot represent all 256 rank values and also reserve a distinct escape byte. Step 40 evaluates a concrete alternative that preserves the full rank alphabet: one miss bitmap bit per transition, one rank byte for each hit, and three literal bytes for each miss. Bitmap cost is exactly `ceil(transitions / 8)` bytes, with exact ceiling and byte-sum assertions.

The full run tested 98 strict frozen-reuse rows and accepted 11 under the bitmap-framed net-savings condition. All 11 were OtOb rows. No other image, audio, or puzzle row passed strict bitmap-framed accounting. The pilot accepted 11 strict rows; it also produced one pooled audio diagnostic, but pooled results remain outside the conservative gate.

The bitmap-framed result is not a production serializer or decoder yet. It closes the byte-accounting ambiguity while preserving all 256 rank values. The legacy one-byte escape view remains an abstract comparison only and is explicitly marked not wire-complete. No production image change is justified.

## Step 41 result: reversible read perspectives for broader applicability

Implemented in `scripts/tct_phase5_step41_reversible_read_perspectives.py`. The pilot artifact is `working/phase5_step41_reversible_read_perspectives_pilot.json`, SHA-256 `ba32df730ab7ce3c594d07717d621f5e21fe3e9fac144b057b860962740baa9e`. The full artifact is `working/phase5_step41_reversible_read_perspectives.json`, SHA-256 `c59f554a4ebf53fe2874d70132d85fa440bb9ee6279cf5bbea9c90aeca996632`.

This phase treats a read perspective as a declared reversible representation, not an unreported change to the data. Audio retains independent channel boundaries and uses an absolute first PCM16 sample followed by exact temporal deltas shifted into 24-bit addresses. Puzzles retain row boundaries and use the first exact ordinal value followed by a sorted exact gap codebook. Both inverses were checked over the real inputs.

The audio result is substantial. At the final 7/8 rolling block over 75,000 transitions, the original absolute-sample view produced 826/75,000 relation hits and 911/75,000 global-frequency hits. The reversible temporal-delta view produced 23,062/75,000 relation hits and 30,105/75,000 global-frequency hits. Under bitmap-framed payload accounting, absolute relation/global deltas versus raw were -7,724/-7,554 bytes, while temporal-delta relation/global deltas were +36,748/+50,834 bytes before model metadata.

The puzzle result is a useful negative control. At the final block over 4,284 transitions, ordinal-value relation recall remained 0 and global recall was 1; the gap perspective remained relation-zero and increased global recall only to 6. Both views were payload-negative after bitmap framing by 1,000 bytes for relation and by 998/988 bytes for ordinal/gap global frequency. The gap perspective therefore does not solve the row-local novelty problem.

Conclusion: the RGB working space can be more broadly useful when the read perspective exposes a stationary reversible feature, such as temporal deltas. The gain belongs to the declared delta representation and cannot be claimed for absolute PCM amplitude or for RGB universally. The next phase should integrate an exact persisted-model encoder/decoder for the successful audio delta view, with the original absolute view retained as an ablation.

## Step 42 result: persisted-model encoder/decoder replay for temporal-delta audio

Implemented in `scripts/tct_phase5_step42_persisted_audio_replay.py`. The pilot artifact is `working/phase5_step42_persisted_audio_replay_pilot.json`, SHA-256 `a9bbcb384bf94cc2b84e6d6119fa4d5147090ba8a94f2eab1bcb9786008766bf`; the full artifact is `working/phase5_step42_persisted_audio_replay.json`, SHA-256 `0489fcf3ebbd98b1701d0df56efea204fdbafa4c49f74d771f4af8b6dd8d14f6`.

This phase implements an actual byte-level replay. A strict channel-local relation model is frozen, canonically serialized, SHA-256 hashed, reloaded, and used by the encoder. The payload contains the training boundary, previous address, previous PCM state, channel and perspective code, a miss bitmap, rank bytes, and three-byte literals. The decoder reloads the model, validates all identity fields, reconstructs addresses, and applies the exact inverse perspective to PCM16.

Both the absolute PCM16 control and temporal-delta perspective passed exact replay over real stereo audio at all seven checkpoints. Pilot and full rejection tests passed for model-hash tampering, payload truncation, wrong perspective, wrong orientation, and wrong position axis. Position and orientation are explicit metadata: this run uses time/forward_time; future rotations or reversals must be separately declared invertible transforms.

At the final full-run block, temporal deltas retained 23,062/75,000 relation hits and achieved a payload-only saving of 36,698 bytes versus raw addresses. The absolute control had 826/75,000 hits and a payload loss of 7,774 bytes. After charging exact persisted model bytes, temporal deltas were still 2,473,232 bytes larger than raw addresses, versus 3,947,125 bytes larger for absolute PCM. The successful conclusion is exact persisted interoperability and a strong relative improvement, not yet net storage compression. Next work should reduce or amortize model metadata and test explicit reuse horizons before any promotion.

## Step 43 result: explicit persisted-model reuse horizons

Implemented in `scripts/tct_phase5_step43_model_reuse_horizons.py`. The pilot artifact is `working/phase5_step43_model_reuse_horizons_pilot.json`, SHA-256 `b0266625c733fca9d66f0d70e6d4a3e7612ec97b634e3bf987412492b08a6357`; the full artifact is `working/phase5_step43_model_reuse_horizons.json`, SHA-256 `0046f167d1e96ebb365d67b403ef5de6456bfab837658020347b742ae361dac6`.

This phase freezes a strict channel-local model at checkpoint 1/8 or 4/8 and reuses it over explicit 1-, 2-, 4-, and 7-block horizons, with no within-horizon updates. Each payload carries the raw 32-byte persisted-model digest; model bytes are charged once per channel and horizon. Exact decoding was checked for every reused block.

The exact arithmetic method was explicitly audited. Step 43 and Step 42 contain no float literals, `float()` calls, or true-division operators. All experiment arithmetic uses integers and integer numerator/denominator records. Only wall-clock duration is a float observational field; it is not used by any data, payload, model, ratio, or acceptance calculation.

At the strongest temporal-delta case, anchor 1/8 reused for 7 blocks over 525,000 transitions. Model bytes were 458,870; total persisted bytes were 2,035,222 versus 1,575,000 raw address bytes, leaving a -460,222-byte total delta. The absolute control left -720,150 bytes at the same horizon. The temporal-delta view is consistently better, but current model metadata and payload framing still do not achieve net storage savings. Next work should target compact persisted model representation or a longer real-data reuse horizon.

## Step 44 result: compact persisted-model representation

Implemented in `scripts/tct_phase5_step44_compact_persisted_model.py`. The pilot artifact is `working/phase5_step44_compact_persisted_model_pilot.json`, SHA-256 `d9428edbe03593430191ee5bedff2bbbd2313c93c74e086bb269164825bdeeb8`; the full artifact is `working/phase5_step44_compact_persisted_model.json`, SHA-256 `5aa434af10c4cfa6e8bef830a6b70422122affd4a62f961b7663eacfedc179e1`.

The compact representation is deterministic binary state for the strict relation model: sorted predecessor addresses, 16-bit candidate counts, and 24-bit candidate addresses, with explicit perspective, channel, position, orientation, and training-boundary identity. It omits the unused global-frequency table. The candidate lists are compared against Step 42 before any payload is decoded.

Exact candidate-list equality, exact PCM16 replay, compact model reload, and malformed-record rejection all passed for the real stereo source over the full seven-block span. The Step 44 arithmetic audit found no float literals, `float()` calls, or true-division operators in Step 44 or Step 42.

Temporal-delta compact model bytes fell from 458,870 to 227,687, saving 231,183 bytes. Total persisted bytes fell from 2,035,222 to 1,804,039; the deficit versus 1,575,000 raw address bytes fell from 460,222 to 229,039. Absolute PCM improved from a 720,150-byte deficit to 390,432 bytes. Payload semantics, candidate ordering, hit counts, and exact reconstructed PCM16 data were unchanged. The compact model is therefore a validated improvement but not yet net-storage-positive.

### Step 44 schema/overhead review

The reproducible inspection is `scripts/tct_phase5_step44_schema_overhead_review.py`; its full report is `working/phase5_step44_compact_schema_overhead_review.json`, SHA-256 `695d8e6c2cca44a541fc936dff05cd9677e6f1dfcc9baf85afecf2595efc4641`.

The compact model is exactly `10 + 12 + 5*context_count + 3*candidate_address_count` bytes: a six-byte magic and four-byte body length, followed by one-byte perspective/channel/position/orientation fields, four-byte training boundary and context count, then 24-bit predecessor addresses, two-byte candidate counts, and 24-bit candidate addresses. The seven-block report separates model bytes from fixed payload headers, bitmap bytes, repeated model digests, rank tokens, and literal tokens.

For temporal delta over both channels, the model breakdown is 20 outer-header bytes, 24 fixed-body bytes, 18,705 context-record bytes, and 208,938 candidate-address bytes. The seven-block payload breakdown is 1,509,922 token bytes, 65,632 bitmap bytes, 350 fixed payload-header bytes, and 448 model-digest bytes. The corresponding absolute control token total is 1,572,768 bytes.

This review reinforces the base-primitive policy: the compact record is fully inspectable and exact. A future lazy representation may be layered over it only after equality and replay validation, never as a replacement for the primitive schema.
