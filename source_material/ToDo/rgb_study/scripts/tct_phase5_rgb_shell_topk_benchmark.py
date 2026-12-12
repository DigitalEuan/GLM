#!/usr/bin/env python3
"""Benchmark exact RGB shell/top-K variants on the dynamic policy stream."""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import time
from pathlib import Path

import tct_phase5_rgb_bins as rgb
import tct_phase5_sparse_index as sparse
import tct_phase5_sparse_backend_adapter as sparse_adapter
import tct_phase5_rgb_shell_topk_variants as variants
import tct_phase5_unified_pipeline as unified
import tct_phase5_unified_policy_experiment as policy

DEFAULT_SOURCE = Path('/home/ubuntu/upload/search_images/dpishaB8rzyn.jpg')
CURRENT_SHELL_CACHE_CAPACITY = 32768


def cpu_snapshot():
    usage = resource.getrusage(resource.RUSAGE_SELF)
    return usage.ru_utime, usage.ru_stime, usage.ru_maxrss


def load_sample(path: Path, width: int):
    sample_width, height, raw = rgb.load_sample(path, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    return sample_width, height, raw, pixels


def build_policy_index(width, height, pixels, shell_budget):
    split_y = height // 2
    index = unified.build_unified_index(width, height, pixels, split_y, 16, shell_budget)
    index['spatial'] = sparse_adapter.build_backend(sparse_adapter.BASELINE_NAME, index['base']['palette'])
    index['spatial_query'] = lambda spatial_index, source, max_candidates, shell: sparse_adapter.query_backend(
        sparse_adapter.BASELINE_NAME, spatial_index, source, max_candidates, shell
    )
    return index, split_y


def run_policy(width, height, pixels, shell_budget, variant_name: str):
    index, split_y = build_policy_index(width, height, pixels, shell_budget)
    query = rgb.rgb_bin_candidates
    if variant_name == 'reference':
        query = variants.reference_candidates
        shell_cache_capacity = None
        precompute_rgb_tuples = False
    elif variant_name == variants.VARIANT_SHELL_CACHE:
        query = variants.shell_cache_candidates
        shell_cache_capacity = None
        precompute_rgb_tuples = False
    elif variant_name == variants.VARIANT_BOUNDED_SHELL_CACHE:
        query = variants.bounded_shell_cache_candidates
        shell_cache_capacity = CURRENT_SHELL_CACHE_CAPACITY
        precompute_rgb_tuples = False
    elif variant_name == variants.VARIANT_BOUNDED_TOPK:
        query = variants.bounded_topk_candidates
        shell_cache_capacity = None
        precompute_rgb_tuples = False
    elif variant_name == variants.VARIANT_PRECOMPUTED_TUPLES:
        query = variants.precomputed_tuple_candidates
        shell_cache_capacity = None
        precompute_rgb_tuples = True
    elif variant_name == variants.VARIANT_BOUNDED_SHELL_TUPLES:
        query = variants.bounded_shell_tuple_candidates
        shell_cache_capacity = CURRENT_SHELL_CACHE_CAPACITY
        precompute_rgb_tuples = True
    else:
        raise ValueError(variant_name)
    variants.prepare_index(index['base'], shell_cache_capacity, precompute_rgb_tuples)
    original = rgb.rgb_bin_candidates
    rgb.rgb_bin_candidates = query
    before_cpu = cpu_snapshot()
    started = time.perf_counter()
    try:
        records, metrics = policy.encode_decode(width, height, pixels, split_y, index)
    finally:
        rgb.rgb_bin_candidates = original
    wall = time.perf_counter() - started
    after_cpu = cpu_snapshot()
    record_hash = hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    return {
        'variant': variant_name,
        'records': records,
        'record_sha256': record_hash,
        'metrics': metrics,
        'wall_seconds': wall,
        'user_seconds': after_cpu[0] - before_cpu[0],
        'system_seconds': after_cpu[1] - before_cpu[1],
        'peak_rss_kib': after_cpu[2],
        'rgb_query_stats': dict(index['base']['rgb_query_stats']),
        'rgb_variant_stats': dict(index['base']['rgb_variant_stats']),
        'shell_cache_entries': len(index['base']['rgb_shell_cache']),
        'shell_cache_value_references': sum(len(values) for values, _populated in index['base']['rgb_shell_cache'].values()),
    }


def strip_run(run):
    return {key: value for key, value in run.items() if key != 'records'}


def run_case(source: Path, width: int, shell_budget: int, shell_cache_capacity: int):
    global CURRENT_SHELL_CACHE_CAPACITY
    CURRENT_SHELL_CACHE_CAPACITY = shell_cache_capacity
    sample_width, height, raw, pixels = load_sample(source, width)
    runs = [run_policy(sample_width, height, pixels, shell_budget, name) for name in ('reference', variants.VARIANT_SHELL_CACHE, variants.VARIANT_BOUNDED_SHELL_CACHE, variants.VARIANT_BOUNDED_TOPK, variants.VARIANT_PRECOMPUTED_TUPLES, variants.VARIANT_BOUNDED_SHELL_TUPLES)]
    reference_run = runs[0]
    comparisons = {}
    for run in runs[1:]:
        comparisons[run['variant']] = {
            'candidate_record_equal': run['records'] == reference_run['records'],
            'record_hash_equal': run['record_sha256'] == reference_run['record_sha256'],
            'exact_roundtrip': run['metrics']['exact_roundtrip'] is True,
            'rank_records_equal': run['metrics']['rank_records'] == reference_run['metrics']['rank_records'],
            'literal_records_equal': run['metrics']['literal_records'] == reference_run['metrics']['literal_records'],
            'weighted_mean_rank_equal': run['metrics']['weighted_mean_rank'] == reference_run['metrics']['weighted_mean_rank'],
            'maximum_rank_equal': run['metrics']['maximum_rank'] == reference_run['metrics']['maximum_rank'],
            'rgb_query_stats_equal': run['rgb_query_stats'] == reference_run['rgb_query_stats'],
        }
    return {
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'sample': {'width': sample_width, 'height': height, 'pixels': len(pixels), 'palette_size': len(set(pixels)), 'test_pixels': sample_width * (height - height // 2)},
        'parameters': {'shell_budget': shell_budget, 'shell_cache_capacity': shell_cache_capacity, 'rgb_bin_width': rgb.RGB_BIN_WIDTH, 'max_candidates': rgb.MAX_CANDIDATES},
        'runs': [strip_run(run) for run in runs],
        'comparisons_to_reference': comparisons,
        'all_checks_pass': all(all(checks.values()) for checks in comparisons.values()),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--shell-cache-capacity', type=int, default=32768)
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_rgb_shell_topk_benchmark.json'))
    args = parser.parse_args()
    case = run_case(args.source, args.width, args.shell_budget, args.shell_cache_capacity)
    payload = {
        'format': 'C3R5-RGB-SHELL-TOPK-BENCHMARK-JSON',
        'method': {
            'reference': 'tct_phase5_rgb_bins.rgb_bin_candidates',
            'variant1': variants.variant_metadata(variants.VARIANT_SHELL_CACHE),
            'variant2': variants.variant_metadata(variants.VARIANT_BOUNDED_TOPK),
            'bounded_shell_cache': variants.variant_metadata(variants.VARIANT_BOUNDED_SHELL_CACHE),
            'precomputed_tuples': variants.variant_metadata(variants.VARIANT_PRECOMPUTED_TUPLES),
            'bounded_shell_tuples': variants.variant_metadata(variants.VARIANT_BOUNDED_SHELL_TUPLES),
            'sparse_backend': sparse_adapter.BASELINE_NAME,
            'full_policy_timed': True,
        },
        'cases': [case],
    }
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_checks_pass': payload['cases'][0]['all_checks_pass'], 'runs': [strip_run(run) for run in case['runs']]}, indent=2))
    if not payload['cases'][0]['all_checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
