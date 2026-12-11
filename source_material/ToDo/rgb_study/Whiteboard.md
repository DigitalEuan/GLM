

### 37. Test bounded context pooling — completed; no promotion

Step 37 is implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`; the full reproducible result is `working/phase5_step37_bounded_context_pooling.json`, SHA-256 `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`. The pilot is retained in `working/phase5_step37_bounded_context_pooling_pilot.json`.

Strict mode builds one predecessor table per stream. The pooled mode combines only within-stream causal prefix edges from all streams at the same checkpoint. It never creates transitions across raster, audio-channel, or puzzle-row boundaries. Pooled-only hits are provenance-labelled when the `(previous, target)` edge is supported only by another stream.

All compilation, JSON, reversible-mapping, and boundary checks passed. At the final rolling block, pooled and strict image results were identical: OtOb 7,251/8,192, the three photographic samples 0/4,096, 0/5,472, and 1/5,440, and the additional image 526/5,440. Audio rose from 826/75,000 strict relation hits to 1,617/75,000 pooled hits, but all 791/75,000 pooled-only hits relied exclusively on the other channel. Puzzle rows rose from 0/4,284 row-local hits to 14/4,284 pooled hits, and all 14 were supported exclusively by another row.

This is evidence for explicit model sharing, not for causal within-stream prediction. Pooled context is therefore opt-in and cannot replace channel-local or row-local metrics. No production image default changed.

### 38. Specify exact model persistence and reuse accounting — next

Measure three separate cost views over the same rolling blocks: (1) self-contained per-block models, where each block pays its own frequency/relation metadata; (2) one reusable model trained once and reused across later blocks or streams under an explicit training boundary; and (3) amortized metadata cost, where model bytes are divided by the declared number of reuse units. Payload bytes remain separate from model bytes. The comparison must retain raw 3-byte addresses, minimum literal misses, explicit escape-token misses, strict stream-local models, and explicitly labelled pooled models. No pooled model may be presented as row-local or channel-local evidence.
