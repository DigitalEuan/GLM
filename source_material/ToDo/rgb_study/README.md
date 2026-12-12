# CubeCode RGB working space

CubeCode RGB is an experimental exact working space for storing, addressing, retrieving, and analysing data through a structured 24-bit RGB space. It treats colour values as exact addresses and attaches relations for proximity, position, local shape, context, and observed data history.

The current image address-prediction system is a working function of that space. It is the first real application used to test whether the addresses and relations are useful. Image prediction is therefore a measurement and development path, not the whole purpose of the system.

The longer-term function set is broader than prediction. The project will separately test exact address storage, deterministic address and relation lookup, certified proximity retrieval, spatial and shape analysis, and reversible mappings for non-image domains. Each function needs its own invariant and domain-appropriate baseline; success in image prediction does not automatically establish usefulness for storage, retrieval, or analysis.

This folder records a working research system. It is not presented as a general-purpose image codec, a universal coding law, or a claim that the current policy improves compression on all images.

## What it is

The core object is a 256 × 256 × 256 exact RGB working space. A packed 24-bit colour is an address in that space. The system can organise observed values into an atlas, RGB bins, Chebyshev shells, spatial cells, shape signatures, and causal relation histories.

The current image function queries that space to construct an ordered candidate list. Its fallback policy combines four sources in a fixed order:

```text
RGB proximity candidates [224]
shape candidates [16]
sparse-position candidates [16]
atlas fill to a maximum of 256 candidates
```

RGB candidates are gathered from exact width-4 RGB bins. The promoted implementation adds an LRU cache of populated Chebyshev shells around RGB bin centres. It precomputes `(R, G, B)` tuples for the observed palette, then retains exact squared-distance ordering and packed-value tie-breaking. These are working-space operations that the image function currently exercises.

## Why it exists

The aim is to build a usable RGB working space in which data can be stored and examined through exact addresses and explicit relations. The space should make it possible to ask which values are near one another, which values recur in a context, which spatial or shape relations are stable, and how much computation each relation requires.

Images provide a rich real-data test because they combine colour, position, repetition, edges, texture, and large address populations. The current predictor tests whether those structures can support exact retrieval of the next observed value. Its runtime bottleneck also gives the working-space design a concrete engineering target.

Exact equality and round-trip checks are part of the experiment. A speedup is not accepted if it changes candidate order, rank records, literals, relation-path behaviour, or decoded pixels.

## How it works

1. Real data supplies exact packed RGB values and the observed address population.
2. The system builds the working structures: atlas, RGB bins, shells, spatial cells, shape signatures, and causal relation histories.
3. A query combines relevant relations into an ordered set of exact candidate addresses.
4. The current image function traverses pixels causally and uses the candidate addresses to store either a bounded rank or an exact literal.
5. The decoder reconstructs the same stream using the same causal state.
6. The deployment entry point runs an unoptimized same-image reference pass and validates the promoted pass before writing its JSON artifact.

## Functions beyond image prediction

The first-class system functions are being developed as separate tracks. Exact address storage asks whether a finite sequence of packed addresses can be serialized and replayed with byte-for-byte or hash-for-hash equality. Address and relation lookup asks whether observed values, counts, predecessors, successors, positions, and causal histories can be indexed and reproduced deterministically. Proximity retrieval asks whether an indexed metric agrees with an exhaustive oracle and whether its completeness can be certified. Spatial and shape analysis measures structure without assuming that a descriptive relation is predictive. Reversible domain mappings test audio, puzzles, and other data only when the mapping and inverse are exact and the induced RGB geometry is compared with a native-domain baseline.

The design and acceptance contracts for this broader function track are recorded in `working/phase5_step30_non_prediction_functions_plan.md`. No image production default is changed by that plan.

## Current default

The current system in `scripts/` promotes:

```text
variant4_bounded_shell_cache_precomputed_tuples
RGB shell-cache capacity: 32,768
shell-cache storage: tuple-backed
precomputed RGB tuples: enabled
policy: RGB[224] + shape[16] + sparse[16] + atlas fill
```

The default was selected from a fresh-process dpisha width-256 sweep. It ran in 62.780 seconds for the integrated configuration and used 345,088 KiB peak RSS. Its output matched the reference record hash:

```text
1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04
```

The production entry point is `scripts/tct_phase5_deployment_pipeline.py`. It runs a same-image reference pass and then checks exact round-trip, relation-path record equality, rank frontier, record count, cache capacity, and tuple-cache population before writing a JSON result.

## Folder layout

### `scripts/`

This is the reviewed system surface. Put the newest tested implementation here. The RGB oracle is `tct_phase5_rgb_bins.py`. The shell-cache and tuple implementation is `tct_phase5_rgb_shell_topk_variants.py`. The deployment entry point is `tct_phase5_deployment_pipeline.py`.

The remaining Python files in this folder are the local policy, shape, sparse-index, and benchmark dependencies required by those entry points. They are copied here so the study can be inspected and run as a source package.

### `working/`

This is for ongoing experiments, benchmark outputs, design notes, and rejected alternatives. Files here do not become the current system automatically. Promote a change only after exact candidate equality, record-hash equality, exact round-trip, relation-path validation, and memory/time evidence have passed.

The capacity-sweep and single-run utilities are kept under `working/` because they support experiments rather than the promoted deployment path.

See [Whiteboard.md](Whiteboard.md) for the development history, current decisions, and next steps.

## Reproducing the deployment check

Use Python 3.10 or newer and Pillow. Place a real RGB image at `data/dpishaB8rzyn.jpg`, or pass another image explicitly:

```bash
cd source_material/ToDo/rgb_study
python3 scripts/tct_phase5_deployment_pipeline.py \
  --source /path/to/image.jpg \
  --output working/phase5_production_default.json
```

The deployment command exits non-zero if any exactness gate fails. The output JSON contains the selected variant, policy parameters, metrics, cache statistics, record hash, and encoded test records.

For the shell-cache memory study:

```bash
python3 scripts/tct_phase5_rgb_shell_memory_benchmark.py \
  --source /path/to/image.jpg \
  --storage tuple \
  --output working/phase5_rgb_shell_memory_tuple.json
```

## Findings so far

The 32,768-entry cache is the speed winner among tested bounded capacities. A 16,384-entry cache is the memory-balanced alternative. Precomputed RGB tuples preserve exact output and were effectively wall-time neutral when added to the winning cache.

Compact `array('I')` and flat-byte cache representations preserved exactness but increased peak RSS and wall time on the tested workload. Selective admission of shells with at most 256 or 512 values reduced RSS, but neither established a no-regression improvement against the selected winner. Those alternatives remain in `working/` as experiments and are not the default.

The promoted function then passed a five-image real-data regression using dpisha, Masai Mara, OtOb, BV2, and an additional image. Every image passed exact round-trip, same-image relation-path equality, rank-frontier checks, and record-count checks. The promoted path was faster than the same-process reference on all five images.

| Image | Reference seconds | Promoted seconds | Promoted/reference | Relation mismatches |
|---|---:|---:|---:|---:|
| dpisha | 79.441 | 65.933 | 1.205× | 0 |
| Masai Mara | 94.064 | 80.698 | 1.166× | 0 |
| OtOb | 7.644 | 5.645 | 1.354× | 0 |
| BV2 | 62.732 | 47.923 | 1.309× | 0 |
| additional | 87.507 | 73.666 | 1.188× | 0 |

The per-image process RSS in this regression includes the reference pass and the promoted pass in one fresh subprocess. It is therefore an upper bound for the combined process, not a clean comparison of the two variants. The full results are in `working/phase5_rgb_multi_image_regression.json`.

The first non-prediction function has now been implemented independently of the image policy: exact ordered storage and replay of packed RGB addresses. Each address is stored as three big-endian bytes and reconstructed with hash equality. The five-image real regression passed all checks and is recorded in `working/phase5_step30_exact_address_storage_regression.json`; this establishes exact address storage and replay, not compression or semantic usefulness of RGB proximity.

Indexed address and relation lookup is now implemented in `scripts/tct_phase5_step31_indexed_address_relation_lookup.py`. It indexes exact counts, occurrence positions, internal predecessor/successor relations, and causal site context over one or more bounded streams. The validation covers the five image streams, two channel-separated streams from real PCM16 audio, and 1,000 puzzle-row streams. All deterministic observed/absent indexed queries matched exhaustive scans, all stream boundaries were respected, and the audio and puzzle mappings round-tripped exactly. The result is `working/phase5_step31_indexed_address_relation_lookup.json`.

Certificate-backed metric-vector retrieval is now implemented in `scripts/tct_phase5_step32_certificate_metric_retrieval.py`, with the reproducible result in `working/phase5_step32_certificate_metric_retrieval.json`. Across five images, two independent PCM16 channel streams, and 1,000 puzzle rows, all sampled RGB certificate results matched exhaustive top-256 RGB oracles with zero mismatches and all reversible mapping/replay checks passed. The audio comparison recalled 19/256 targets under RGB distance versus 95/256 under exact native absolute PCM-amplitude distance; the puzzle sample recalled 0/256 under both metrics because held-out values were absent from the midpoint training palette. These are metric-vector measurements, not evidence for a universal RGB semantic metric. Native scans are explicitly marked exact-exhaustive, and no image production default changed.

The first spatial/shape analysis pilot is implemented in `scripts/tct_phase5_step33_spatial_shape_analysis.py`, with output in `working/phase5_step33_spatial_shape_analysis.json`. It attaches exact four-neighbour raster geometry to image addresses and exact predecessor/successor plus native-integer deltas to audio and puzzle addresses. All 903 deterministic indexed feature queries matched exhaustive scans, all stream boundaries were preserved, and all mappings remained reversible. This is descriptive evidence only; no shape or spatial predictive gate was opened.

## Update rule

1. Add a new experiment or benchmark output under `working/`.
2. Compare it with the current reference on real data.
3. Require exact candidate-list equality, record-hash equality, exact round-trip, relation-path equality, and explicit wall-time/RSS measurements.
4. Copy only the tested winner into `scripts/`.
5. Update this README and [Whiteboard.md](Whiteboard.md).
6. Retain the reproducibility JSON in `working/`.

No GitHub commit should be treated as a production promotion unless these gates and the corresponding review have passed.

Step 34 measured feature coverage and collision structure while keeping causal and non-causal features separate. The structured OtOb image had 218/256 sampled causal contexts covered and 203/218 exact target hits, while the four photographic samples had no repeated sampled causal contexts. Audio had 68/256 covered contexts with no exact target hits; puzzle rows had none. A full row-local puzzle baseline recalled 42/15,460 targets by global frequency, 31/15,460 by observed row-local successors, and 1/21 available monotone-successor cases. This is diagnostic evidence about coverage, not a prediction promotion or a claim that RGB proximity is semantic.

Step 35 adds rolling/prequential coverage analysis at fixed 1/8 checkpoints. Each block uses only the preceding stream prefix as frozen history, with no within-block updates or cross-stream joins. OtOb retained high relation recall, audio target-address coverage increased from 38,263/75,000 to 74,309/75,000 while relation hits remained sparse, and puzzle row-local coverage stayed zero at every checkpoint. The result confirms that coverage evolves by domain and that midpoint results cannot be treated as universal retrieval evidence.

Step 36 adds exact rolling storage/literal-cost accounting with an explicit byte contract: 3 bytes per raw address, 1 byte per candidate rank, and either 3 literal bytes or an explicit escape byte plus 3 literal bytes on misses. OtOb achieved substantial payload savings because its rolling candidate coverage was high; sparse photographic, audio, and puzzle cases did not. Metadata is reported separately and no compression or production promotion is claimed.

## Step 37: bounded context pooling

The bounded context-pooling experiment is implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`, with the full result in `working/phase5_step37_bounded_context_pooling.json` and a smaller real-data pilot in `working/phase5_step37_bounded_context_pooling_pilot.json`. The full artifact SHA-256 is `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`.

Strict mode keeps one causal predecessor table per stream. Pooled mode combines only edges observed within each stream's training prefix; it does not join raster, audio-channel, or puzzle-row boundaries. Pooled-only hits are separately identified when their edge evidence comes exclusively from another stream.

The full run used five real images, the first 300,000 frames of real stereo PCM16 audio as two channel-local streams, and all 1,000 puzzle rows. The final rolling block showed no image change. Audio increased from 826/75,000 strict relation hits to 1,617/75,000 pooled hits, but all 791 pooled-only hits came exclusively from the other channel. Puzzle rows increased from 0/4,284 strict hits to 14/4,284 pooled hits, all exclusively supported by another row. Thus pooling is an explicit model-sharing choice, not a causal within-stream gain, and it is not promoted into the production image path.

## Step 38: exact model persistence and reuse accounting

Step 38 is implemented in `scripts/tct_phase5_step38_model_persistence_reuse.py`. The pilot is `working/phase5_step38_model_persistence_reuse_pilot.json`; the full reproducible artifact is `working/phase5_step38_model_persistence_reuse.json` with SHA-256 `9d015672e94424707e0a83e0ce663d733e94ee72376eca04a0689182f69e1c7d`.

This phase separates model metadata from payload bytes. The exact contract is 3 bytes per raw packed address, 1 byte per rank hit, 3 literal bytes on a minimum miss, 1 escape byte plus 3 literal bytes on an explicit miss, 7 bytes per frequency-table entry, and 10 bytes per relation edge. It measures self-contained per-block models and frozen models trained at a checkpoint and reused through the remaining rolling blocks. Model cost is reported once, per evaluated transition, and per declared reuse unit.

The full run used five real images, 300,000 frames of real stereo PCM16 audio, and all 1,000 puzzle rows. Structured OtOb was the positive reuse case at the 1/8 checkpoint: strict relation metadata was 12,550 bytes and the frozen payload was 99,594 bytes versus 172,032 raw payload bytes, a net 59,888-byte saving. Its global-frequency view saved 75,543 bytes. The other image cases were metadata dominated. Audio pooling slightly reduced relation metadata but remained metadata dominated. Pooled puzzle global-frequency metadata fell to 7,980 bytes and payload to 79,945 bytes versus 80,925 raw, but total cost still exceeded raw by 7,000 bytes.

Persistence is therefore conditional rather than universal. Early training plus a long reuse horizon can make metadata worthwhile for a structured stream; later checkpoints, photographic data, sparse audio relation history, and puzzles do not automatically benefit. No production image default was changed.

## Step 39: conservative model-use gate

The analysis-only gate is implemented in `scripts/tct_phase5_step39_model_use_gate.py`. Its bounded pilot result is `working/phase5_step39_model_use_gate_pilot.json`, SHA-256 `021eafcd6abd41f168bfd8901141ce33c94323b51680471b7308437b48fbb205`. The full result is `working/phase5_step39_model_use_gate.json`, SHA-256 `29cf10c6bd00f26e4b4fb0bd15db60e0f705e70cae23f84e726f7b2ac01e8e04`.

The gate accepts only frozen-reuse, strict stream-local rows whose model-inclusive total is below raw storage in both the minimum-literal and explicit-token views. It also requires positive payload, model, and reuse denominators. Pooled-domain rows are retained as diagnostics and are not eligible for the conservative result.

The full artifact tested 98 strict rows and accepted 10. All accepted rows were from the structured OtOb image. No photographic image, audio stream, or puzzle row passed. This is a scoped storage-use rule, not a universal compression result, and it does not modify the production image pipeline or defaults.

## Step 40: exact bitmap-framed token contract

Step 40 is implemented in `scripts/tct_phase5_step40_token_framing_contract.py`. The pilot result is `working/phase5_step40_token_framing_contract_pilot.json`, SHA-256 `f2c4f490ea7ebfbf157d1d9f621dbf5c7584e034d55d9199303c5d5f720e7db0`. The full result is `working/phase5_step40_token_framing_contract.json`, SHA-256 `17d460870d72e8b4d7ccdfc9c6d3d24c59fef5f5f2a497434b45dc70c1365d65`.

A one-byte rank alphabet cannot also reserve a distinct escape value while retaining all 256 ranks. Step 40 closes that ambiguity with a concrete bitmap-framed accounting contract: one miss bit per transition, one rank byte per hit, and three literal bytes per miss. The bitmap is charged exactly as `ceil(transitions / 8)`.

The full run accepted 11 strict frozen-reuse rows, all from the structured OtOb image. No other image, audio, or puzzle row passed. This is still accounting, not a deployed wire serializer. The next phase is exact persisted-model encode/decode replay with byte-for-byte model and payload records and exact round-trip checks.

## Step 41: reversible read perspectives

Step 41 is implemented in `scripts/tct_phase5_step41_reversible_read_perspectives.py`. The pilot result is `working/phase5_step41_reversible_read_perspectives_pilot.json`, SHA-256 `ba32df730ab7ce3c594d07717d621f5e21fe3e9fac144b057b860962740baa9e`. The full result is `working/phase5_step41_reversible_read_perspectives.json`, SHA-256 `c59f554a4ebf53fe2874d70132d85fa440bb9ee6279cf5bbea9c90aeca996632`.

A read perspective is accepted only when it is declared, reversible, boundary-preserving, and compared with the original representation. For audio, the perspective is absolute first PCM16 sample plus exact temporal deltas. For puzzles, it is first ordinal value plus a sorted exact row-local gap codebook.

The full audio run showed a real broader path: at the final rolling block, temporal deltas improved relation hits from 826/75,000 to 23,062/75,000 and global-frequency hits from 911/75,000 to 30,105/75,000. Bitmap-framed payload deltas versus raw were +36,748 and +50,834 bytes for relation and global frequency, respectively, before model metadata. The puzzle gap perspective remained relation-zero and payload-negative. The audio result belongs to the delta representation and is not a universal RGB claim.

The next phase is exact persisted-model encode/decode replay for the audio delta view, keeping absolute PCM as the ablation.

## Step 42: persisted-model audio replay

Step 42 is implemented in `scripts/tct_phase5_step42_persisted_audio_replay.py`. The pilot result is `working/phase5_step42_persisted_audio_replay_pilot.json`, SHA-256 `a9bbcb384bf94cc2b84e6d6119fa4d5147090ba8a94f2eab1bcb9786008766bf`. The full result is `working/phase5_step42_persisted_audio_replay.json`, SHA-256 `0489fcf3ebbd98b1701d0df56efea204fdbafa4c49f74d771f4af8b6dd8d14f6`.

This is the first actual persisted wire replay for the broader audio path. The model is strict channel-local state serialized canonically, hashed, reloaded, and used by a decoder. The payload uses a complete bitmap-framed contract: one miss bit per transition, one rank byte for each hit, and one three-byte RGB address for each literal miss. The decoder validates model hash, stream boundary, channel, perspective, position, orientation, address range, rank range, and payload length.

The absolute PCM16 view is the control. The temporal-delta view stores the first PCM16 sample absolutely and subsequent exact sample differences. Both views reconstructed every tested PCM16 sample exactly over real stereo audio, across seven checkpoints and both channels. Pilot and full rejection tests also passed.

At the final block, temporal deltas achieved 23,062/75,000 relation hits and saved 36,698 payload bytes before model metadata. The absolute control achieved 826/75,000 hits and lost 7,774 payload bytes. Exact model metadata changed the result: temporal deltas used 2,509,930 model bytes and were 2,473,232 bytes above raw total storage; absolute addressing used 3,939,351 model bytes and was 3,947,125 bytes above raw. Thus Step 42 validates exact persisted interoperability and confirms a substantial relative improvement, but does not justify a storage promotion.

Position and orientation are declared as `time` and `forward_time`. The broader perspective idea is supported, but any rotation, reversal, or other adjustment must be an explicit invertible transform included in the persisted identity rather than an implicit reinterpretation.

## Step 43: explicit model reuse horizons and exact-arithmetic audit

Step 43 is implemented in `scripts/tct_phase5_step43_model_reuse_horizons.py`. The pilot result is `working/phase5_step43_model_reuse_horizons_pilot.json`, SHA-256 `b0266625c733fca9d66f0d70e6d4a3e7612ec97b634e3bf987412492b08a6357`. The full result is `working/phase5_step43_model_reuse_horizons.json`, SHA-256 `0046f167d1e96ebb365d67b403ef5de6456bfab837658020347b742ae361dac6`.

Step 43 freezes a strict channel-local model at a declared checkpoint and reuses it over multiple rolling blocks without model updates. Reuse horizons of 1, 2, 4, and 7 blocks were tested from 1/8 and 4/8 anchors. Every payload includes a 32-byte SHA-256 model digest, making the model binding explicit; the model itself is charged once per channel and horizon.

The full experiment passed exact PCM16 decoding for both absolute and temporal-delta views over all tested channels, anchors, horizons, and blocks. The arithmetic audit found no float literals, `float()` calls, or true-division operators in Step 42 or Step 43. All data and accounting calculations are integer-only. Wall-clock time is retained solely as an observational diagnostic.

The best temporal-delta case froze its model at 1/8 and reused it through 7 blocks, covering 525,000 transitions. It charged 458,870 model bytes and produced 2,035,222 total persisted bytes against 1,575,000 raw address bytes, leaving a 460,222-byte deficit. The absolute control left a 720,150-byte deficit at the same horizon. Thus reuse amortizes the temporal-delta model relative to short horizons and remains materially better than absolute PCM, but the current exact persisted representation is not yet net storage-positive.

Position and orientation remain explicit as `time` and `forward_time`; reuse never silently rotates or reinterprets the stream. Any future perspective transform must remain an exact, declared, invertible part of the model and payload identity.

## Step 44: compact persisted-model representation

Step 44 is implemented in `scripts/tct_phase5_step44_compact_persisted_model.py`. The pilot result is `working/phase5_step44_compact_persisted_model_pilot.json`, SHA-256 `d9428edbe03593430191ee5bedff2bbbd2313c93c74e086bb269164825bdeeb8`. The full result is `working/phase5_step44_compact_persisted_model.json`, SHA-256 `5aa434af10c4cfa6e8bef830a6b70422122affd4a62f961b7663eacfedc179e1`.

Step 44 reduces model overhead without changing the learned relation candidates or payload contract. The compact binary record stores sorted predecessor addresses, candidate counts, and 24-bit candidate addresses, plus explicit perspective, channel, position, orientation, and training boundary metadata. It omits only the unused global-frequency table. The compact loader is accepted only when every candidate list equals the Step 42 reference list exactly.

The full seven-block replay over real stereo PCM16 passed candidate equality, exact PCM16 reconstruction, and malformed-model/payload rejection tests. Temporal-delta model bytes fell from 458,870 to 227,687, saving 231,183 bytes. Total persisted bytes fell from 2,035,222 to 1,804,039, reducing the raw-storage deficit from 460,222 to 229,039 bytes. Absolute PCM improved from a 720,150-byte deficit to 390,432 bytes. Payload bytes, hit counts, stream boundaries, position, orientation, and exact output remained unchanged.

This is a real compactness improvement, not a semantic or predictive change. The seven-block temporal-delta path is still net-negative, so no production promotion is justified. The next phase should test whether compact state plus longer reuse or a further exact structural encoding can cross the storage boundary.

### Step 44 schema and overhead review

The reproducible review is implemented in `scripts/tct_phase5_step44_schema_overhead_review.py`. Its report is `working/phase5_step44_compact_schema_overhead_review.json`, SHA-256 `695d8e6c2cca44a541fc936dff05cd9677e6f1dfcc9baf85afecf2595efc4641`.

The compact model has a precise big-endian schema:

```text
model = magic[6] + body_length[4]
      + perspective[1] + channel[1] + position[1] + orientation[1]
      + train_end[4] + context_count[4]
      + repeated context records
context = predecessor_address[3] + candidate_count[2]
        + candidate_address[3] repeated candidate_count times
```

Therefore the exact size is `10 + 12 + 5*context_count + 3*candidate_address_count` bytes. The model is a strict relation record; it does not persist unused global-frequency state.

Across both channels, the temporal-delta model contains 20 outer-header bytes, 24 fixed-body bytes, 18,705 context-record bytes, and 208,938 candidate-address bytes. Across the seven blocks, temporal payloads contain 1,509,922 rank/literal token bytes, 65,632 bitmap bytes, 350 fixed payload-header bytes, and 448 repeated model-digest bytes. The total wrapped payload is 1,576,352 bytes. The absolute control has 1,572,768 token bytes and 1,639,198 total wrapped payload bytes.

The block-level report confirms that the compact representation is not a hidden lazy shortcut: every primitive byte category is accounted for, candidate order is retained, and exact replay remains the acceptance criterion. A lazy layer can be added later above this base record if it preserves the same equality and round-trip contracts.
