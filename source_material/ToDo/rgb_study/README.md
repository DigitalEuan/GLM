

## Step 37: bounded context pooling

The bounded context-pooling experiment is implemented in `scripts/tct_phase5_step37_bounded_context_pooling.py`, with the full result in `working/phase5_step37_bounded_context_pooling.json` and a smaller real-data pilot in `working/phase5_step37_bounded_context_pooling_pilot.json`. The full artifact SHA-256 is `64c96033b1138425fb15bc4888d9aee024581d412ee6331cb49d457fef1f377d`.

Strict mode keeps one causal predecessor table per stream. Pooled mode combines only edges observed within each stream's training prefix; it does not join raster, audio-channel, or puzzle-row boundaries. Pooled-only hits are separately identified when their edge evidence comes exclusively from another stream.

The full run used five real images, the first 300,000 frames of real stereo PCM16 audio as two channel-local streams, and all 1,000 puzzle rows. The final rolling block showed no image change. Audio increased from 826/75,000 strict relation hits to 1,617/75,000 pooled hits, but all 791 pooled-only hits came exclusively from the other channel. Puzzle rows increased from 0/4,284 strict hits to 14/4,284 pooled hits, all exclusively supported by another row. Thus pooling is an explicit model-sharing choice, not a causal within-stream gain, and it is not promoted into the production image path.

The next cost study will measure self-contained model cost, reusable shared-model cost, and amortized metadata cost separately. Payload bytes will remain distinct from model bytes, with raw addresses, minimum literals, explicit escape tokens, strict models, and pooled models all reported independently.
