# CubeCode RGB study

CubeCode RGB is an experimental structured address-prediction system for images. It learns deterministic relationships between observed colours, spatial context, local shape, and sparse 3D colour-space positions. For each held-out pixel, it builds an ordered candidate list. The encoder stores either a bounded rank into that list or an exact literal when the target is absent.

This folder records a working research system. It is not presented as a general-purpose image codec, a universal coding law, or a claim that the current policy improves compression on all images.

## What it is

The system treats a packed 24-bit RGB colour as an exact address in a 256 × 256 × 256 colour space. The current fallback policy combines four sources in a fixed order:

```text
RGB proximity candidates [224]
shape candidates [16]
sparse-position candidates [16]
atlas fill to a maximum of 256 candidates
```

RGB candidates are gathered from exact width-4 RGB bins. The promoted implementation adds an LRU cache of populated Chebyshev shells around RGB bin centres. It precomputes `(R, G, B)` tuples for the observed palette, then retains exact squared-distance ordering and packed-value tie-breaking.

## Why it exists

The study tests whether image prediction improves when colour, position, and local structure are treated as linked exact relations rather than as an undifferentiated palette scan. The immediate engineering problem is practical: the RGB fallback was the dominant runtime bottleneck in Phase 5, so the work measures which exact caches and candidate-selection strategies reduce time without changing the encoded result.

The research aim is to learn which structured relations are useful, where they fail, and what computational cost they impose. Exact equality and round-trip checks are part of the experiment. A speedup is not accepted if it changes candidate order, rank records, literals, relation-path behaviour, or decoded pixels.

## How it works

1. A real RGB image is resized to the test width and split causally into training and held-out rows.
2. The training half builds the palette, RGB bins, spatial index, and local-shape statistics.
3. The held-out stream is traversed causally. Each target receives an ordered candidate list from the relation level or the RGB/shape/sparse fallback.
4. The encoder writes a rank when the target is present and an exact packed RGB literal otherwise.
5. The decoder reconstructs the same stream using the same causal state.
6. The deployment entry point runs an unoptimized same-image reference pass and validates the promoted pass before writing its JSON artifact.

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

## Update rule

1. Add a new experiment or benchmark output under `working/`.
2. Compare it with the current reference on real data.
3. Require exact candidate-list equality, record-hash equality, exact round-trip, relation-path equality, and explicit wall-time/RSS measurements.
4. Copy only the tested winner into `scripts/`.
5. Update this README and [Whiteboard.md](Whiteboard.md).
6. Retain the reproducibility JSON in `working/`.

No GitHub commit should be treated as a production promotion unless these gates and the corresponding review have passed.
