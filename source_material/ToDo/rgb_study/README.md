# CubeCode RGB study

This folder contains the exact RGB fallback study and the current tested CubeCode Phase 5 deployment path. It is an experimental structured address-prediction system, not a claim of a general-purpose codec or universal coding law.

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

The remaining Python files in this folder are the local policy, shape, sparse-index, and benchmark dependencies required by those entry points. They are copied here so the study can be inspected and run as a self-contained source package.

### `working/`

This is for ongoing experiments, benchmark outputs, design notes, and rejected alternatives. Files here do not become the current system automatically. Promote a change only after exact candidate equality, record-hash equality, exact round-trip, relation-path validation, and memory/time evidence have passed.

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
5. Update this README and retain the reproducibility JSON in `working/`.

No GitHub commit should be treated as a production promotion unless these gates and the corresponding review have passed.

The capacity-sweep and single-run utilities are kept under `working/` because they support experiments rather than the promoted deployment path.
