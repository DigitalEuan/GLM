

## Step 37 result: bounded context pooling with explicit boundary provenance

Implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`. The full real-data artifact is `working/phase5_step37_bounded_context_pooling.json` with SHA-256 `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`. A smaller real-data pilot is retained at `working/phase5_step37_bounded_context_pooling_pilot.json`.

The experiment compares strict per-stream relation tables with an opt-in pooled relation table. Pooled tables combine only causal prefix edges that were observed inside each source stream; they never synthesize a transition across a raster, audio-channel, or puzzle-row boundary. Each pooled-only hit is additionally labelled when its `(previous, target)` edge is supported only by another stream.

The pilot passed compilation, JSON parsing, reversible audio and puzzle mappings, and boundary checks. The structured OtOb raster was unchanged. In the pilot, audio relation hits increased from 11/1,024 strict to 24/1,024 pooled, but all 13 pooled-only hits used evidence from the other channel. The 32-row puzzle pilot produced one pooled-only hit, also supported only by another row.

The full run used five real images, the first 300,000 frames of real stereo PCM16 audio as two independent channel streams, and all 1,000 puzzle rows. At the final rolling block, image results were unchanged: OtOb was 7,251/8,192 under both modes; the photographic images remained at 0/4,096, 0/5,472, and 1/5,440; and the additional image remained 526/5,440. Audio increased from 826/75,000 strict relation hits to 1,617/75,000 pooled, with 791/75,000 pooled-only hits relying exclusively on the other channel. Puzzle rows increased from 0/4,284 row-local hits to 14/4,284 pooled hits, all 14 relying exclusively on another row.

Conclusion: pooled context is a model-sharing option, not a causal within-stream improvement. It may be valid when cross-stream training evidence is explicitly allowed, but it must not replace strict channel-local or row-local results. No production change is justified. The next phase will measure exact model persistence and reuse costs, keeping self-contained per-block, shared reusable, and amortized metadata views separate from payload bytes.
