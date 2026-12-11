

### 33. Exact spatial and shape analysis over the stream/index contract — pilot completed

Step 33 is implemented in `scripts/tct_phase5_step33_spatial_shape_analysis.py`. It is deliberately analysis-only: it does not assign candidate ownership, change prediction quotas, or modify the production image path. The pilot uses the five real image streams, two independent PCM16 channel streams from 300,000 frames, and 1,000 row-local puzzle streams.

The reproducible artifact is `working/phase5_step33_spatial_shape_analysis.json`, SHA-256 `09a07ea63cb88b1b10c60f87c8a6894845427ef9b06e5b43668c4c87cbbd07bc`. For each domain, a deterministic set of 128 observed addresses plus one absent address was queried. The index stores exact site features and shape signatures; every indexed result was compared with an exhaustive scan. All 903 indexed queries matched, all mapping round-trips passed, and all first/last stream boundary checks passed.

Image shape uses exact four-neighbour raster geometry: coordinate, neighbour-presence mask, and squared RGB distance to each present neighbour. Audio and puzzle shape uses exact one-dimensional predecessor/successor presence and native integer deltas. The resulting signature counts were 42,656, 32,327, 43,732, 38,312, and 14,349 for the five images; 244,099 for the two-channel audio stream set; and 28,779 for the puzzle rows. These are descriptive structure counts, not evidence that the signatures predict held-out targets.

The pilot establishes that spatial/shape features can be attached to the same exact address/relation/index contract without joining streams or introducing floating-point arithmetic. The next step is to analyse feature coverage, collision rates, and conditional distributions against the Step 32 metric vector. Any predictive use must still pass a frozen causal validation gate; no such gate is opened by Step 33.
