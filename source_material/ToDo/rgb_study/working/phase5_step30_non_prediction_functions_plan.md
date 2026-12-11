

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
