

## Step 33 result: exact spatial and shape analysis

Implemented in `scripts/tct_phase5_step33_spatial_shape_analysis.py`; reproducible output is `working/phase5_step33_spatial_shape_analysis.json` with SHA-256 `09a07ea63cb88b1b10c60f87c8a6894845427ef9b06e5b43668c4c87cbbd07bc`.

This pilot is analysis-only. It builds an exact address-feature index over five real images, two independent PCM16 channel streams, and 1,000 puzzle-row streams. Image features are four-neighbour raster masks and exact squared RGB neighbour geometry. Audio and puzzle features are predecessor/successor presence and exact native-integer deltas. A deterministic 128-observed-plus-one-absent query set per domain is checked against exhaustive feature scans.

All 903 indexed queries matched exhaustive results; all mapping round-trips and stream-boundary checks passed. The result establishes that spatial and local shape descriptors can share the address/relation/index contract without cross-stream transitions or floating-point arithmetic. It does not establish predictive gain. Next work is coverage/collision/conditional-distribution analysis against the Step 32 metric vector, followed by any causal predictive gate only if the descriptive evidence supports one.
