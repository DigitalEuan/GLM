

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
