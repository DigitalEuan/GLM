#!/usr/bin/env python3
"""Measure exact RGB shell-cache storage representations on a real image."""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import time
from pathlib import Path

import tct_phase5_rgb_bins as rgb
import tct_phase5_rgb_shell_topk_variants as variants
import tct_phase5_sparse_backend_adapter as sparse_adapter
import tct_phase5_unified_pipeline as unified
import tct_phase5_unified_policy_experiment as policy

EXPECTED_HASH = '1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04'
DEFAULT_SOURCE = Path('/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg')
CAPACITY = 32768


def run(storage: str, source: Path, width: int, shell_budget: int, max_values: int | None, admission: str) -> dict:
    sample_width, height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = height // 2
    index = unified.build_unified_index(sample_width, height, pixels, split_y, 16, shell_budget)
    index['spatial'] = sparse_adapter.build_backend(sparse_adapter.BASELINE_NAME, index['base']['palette'])
    index['spatial_query'] = lambda spatial_index, source_value, max_candidates, shell: sparse_adapter.query_backend(
        sparse_adapter.BASELINE_NAME, spatial_index, source_value, max_candidates, shell
    )
    variants.prepare_index(index['base'], CAPACITY, True, storage, max_values, admission)
    original = rgb.rgb_bin_candidates
    rgb.rgb_bin_candidates = variants.bounded_shell_tuple_candidates
    before = resource.getrusage(resource.RUSAGE_SELF)
    started = time.perf_counter()
    try:
        records, metrics = policy.encode_decode(sample_width, height, pixels, split_y, index)
    finally:
        rgb.rgb_bin_candidates = original
    elapsed = time.perf_counter() - started
    after = resource.getrusage(resource.RUSAGE_SELF)
    record_hash = hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    cache = index['base']['rgb_shell_cache']
    if storage == 'bin_refs':
        references = sum(sum(len(group) for group in values) for values, _populated in cache.values())
    else:
        references = sum(len(values) for values, _populated in cache.values())
    return {
        'storage': storage,
        'wall_seconds': elapsed,
        'user_seconds': after.ru_utime - before.ru_utime,
        'system_seconds': after.ru_stime - before.ru_stime,
        'peak_rss_kib': after.ru_maxrss,
        'record_sha256': record_hash,
        'record_hash_matches_expected': record_hash == EXPECTED_HASH,
        'exact_roundtrip': metrics['exact_roundtrip'] is True,
        'metrics': {key: metrics[key] for key in ('rank_records', 'literal_records', 'weighted_mean_rank', 'maximum_rank')},
        'rgb_variant_stats': dict(index['base']['rgb_variant_stats']),
        'shell_cache_entries': len(cache),
        'shell_cache_value_references': references,
        'parameters': {'source': str(source), 'width': width, 'shell_budget': shell_budget, 'capacity': CAPACITY, 'max_values': max_values, 'admission': admission},
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--storage', choices=('tuple', 'array_u32', 'bytes_u32', 'bin_refs', 'palette_indices'), default='tuple')
    parser.add_argument('--max-values', type=int)
    parser.add_argument('--admission', choices=('first_use', 'second_use'), default='first_use')
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run(args.storage, args.source, args.width, args.shell_budget, args.max_values, args.admission)
    args.output.write_text(json.dumps({'format': 'C3R5-RGB-SHELL-MEMORY-BENCHMARK-JSON', 'result': result}, indent=2) + '\n')
    print(json.dumps(result, indent=2))
    if not (result['record_hash_matches_expected'] and result['exact_roundtrip']):
        raise SystemExit(1)


if __name__ == '__main__':
    main()
