#!/usr/bin/env python3
"""CubeCode Phase 5 production-default deployment pipeline.

The validated Phase 5 policy remains unchanged. This entry point opts into the
exact combined RGB optimization: bounded LRU shell caching at capacity 32,768
plus precomputed RGB tuples. It keeps the baseline experiment available for
comparison and emits a self-contained validation artifact.
"""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import time
from collections import Counter
from pathlib import Path

import tct_phase5_rgb_bins as rgb
import tct_phase5_rgb_shell_topk_variants as variants
import tct_phase5_sparse_backend_adapter as sparse_adapter
import tct_phase5_unified_pipeline as unified
import tct_phase5_unified_policy_experiment as policy

STUDY_ROOT = Path(__file__).resolve().parents[1]
DEFAULT_SOURCE = STUDY_ROOT / 'data' / 'dpishaB8rzyn.jpg'
DEFAULT_OUTPUT = STUDY_ROOT / 'working' / 'phase5_production_default.json'
DEFAULT_SHELL_CACHE_CAPACITY = 32768
DEFAULT_SHELL_BUDGET = 2
EXPECTED_DPISHA_RECORD_HASH = '1beda5fa12ed11f689eb71e1bf0dae6cc5b779c242caf6c423be857186454f04'


def build_index(width: int, height: int, pixels: list[int], split_y: int, shell_budget: int) -> dict[str, object]:
    index = unified.build_unified_index(width, height, pixels, split_y, 16, shell_budget)
    index['spatial'] = sparse_adapter.build_backend(sparse_adapter.BASELINE_NAME, index['base']['palette'])
    index['spatial_query'] = lambda spatial_index, source, max_candidates, shell: sparse_adapter.query_backend(
        sparse_adapter.BASELINE_NAME, spatial_index, source, max_candidates, shell
    )
    variants.prepare_index(
        index['base'], DEFAULT_SHELL_CACHE_CAPACITY, True, 'tuple'
    )
    return index


def run(source: Path, output: Path, width: int = 256, shell_budget: int = DEFAULT_SHELL_BUDGET) -> dict[str, object]:
    sample_width, sample_height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = sample_height // 2
    reference_index = build_index(sample_width, sample_height, pixels, split_y, shell_budget)
    original_query = rgb.rgb_bin_candidates
    rgb.rgb_bin_candidates = variants.reference_candidates
    reference_started = time.perf_counter()
    try:
        reference_records, reference_metrics = policy.encode_decode(
            sample_width, sample_height, pixels, split_y, reference_index
        )
    finally:
        rgb.rgb_bin_candidates = original_query
    reference_wall_seconds = time.perf_counter() - reference_started

    index = build_index(sample_width, sample_height, pixels, split_y, shell_budget)
    rgb.rgb_bin_candidates = variants.bounded_shell_tuple_candidates
    promoted_started = time.perf_counter()
    try:
        records, metrics = policy.encode_decode(sample_width, sample_height, pixels, split_y, index)
    finally:
        rgb.rgb_bin_candidates = original_query
    promoted_wall_seconds = time.perf_counter() - promoted_started
    process_peak_rss_kib = resource.getrusage(resource.RUSAGE_SELF).ru_maxrss

    relation_states, mismatches = policy.relation_validation(
        sample_width, sample_height, pixels, split_y, index, records, reference_records
    )
    checks = {
        'exact_roundtrip': metrics['exact_roundtrip'] is True,
        'relation_record_equality': not mismatches,
        'rank_frontier': max((int(record['rank']) for record in records if record['mode'] == 'rank'), default=0) <= 256,
        'record_count': len(records) == metrics['test_pixels'],
        'production_variant': index['base']['rgb_variant_stats']['shell_cache_capacity'] == DEFAULT_SHELL_CACHE_CAPACITY,
        'precomputed_tuple_cache': index['base']['rgb_variant_stats']['tuple_cache_entries'] == len(index['base']['palette']),
        'same_image_reference_record_count': len(reference_records) == len(records),
    }
    record_hash = hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    shell_cache = index['base']['rgb_shell_cache']
    result = {
        'format': 'C3R5-PRODUCTION-DEFAULT-RGB-SHELL-TUPLES-JSON',
        'deployment': {
            'active_variant': variants.VARIANT_BOUNDED_SHELL_TUPLES,
            'shell_cache_capacity': DEFAULT_SHELL_CACHE_CAPACITY,
            'shell_cache_storage': 'tuple',
            'precomputed_rgb_tuples': True,
            'sparse_backend': sparse_adapter.BASELINE_NAME,
            'policy_order': ['rgb', 'shape', 'sparse', 'atlas_fill'],
            'quotas': {'rgb': 224, 'shape': 16, 'sparse': 16},
        },
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'performance': {
            'reference_wall_seconds': reference_wall_seconds,
            'promoted_wall_seconds': promoted_wall_seconds,
            'process_peak_rss_kib': process_peak_rss_kib,
        },
        'sample': {
            'width': sample_width, 'height': sample_height,
            'pixel_sha256': hashlib.sha256(raw).hexdigest(),
            'train_rows': split_y, 'test_rows': sample_height - split_y,
        },
        'checks': checks,
        'all_checks_pass': all(checks.values()),
        'relation_supported_states': relation_states,
        'relation_record_mismatch_count': len(mismatches),
        'same_image_reference_record_sha256': hashlib.sha256(json.dumps(reference_records, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
        'same_image_reference_metrics': reference_metrics,
        'record_sha256': record_hash,
        'expected_dpisha_record_sha256': EXPECTED_DPISHA_RECORD_HASH,
        'record_hash_matches_dpisha_reference': record_hash == EXPECTED_DPISHA_RECORD_HASH if source == DEFAULT_SOURCE else None,
        'metrics': metrics,
        'rgb_variant_stats': dict(index['base']['rgb_variant_stats']),
        'shell_cache_entries': len(shell_cache),
        'shell_cache_value_references': sum(len(values) for values, _populated in shell_cache.values()),
        'encoded_test_records': records,
    }
    output.write_text(json.dumps(result, indent=2) + '\n')
    if not result['all_checks_pass']:
        raise SystemExit(1)
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=DEFAULT_SOURCE)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=DEFAULT_SHELL_BUDGET)
    parser.add_argument('--output', type=Path, default=DEFAULT_OUTPUT)
    args = parser.parse_args()
    result = run(args.source, args.output, args.width, args.shell_budget)
    print(json.dumps({
        'output': str(args.output),
        'active_variant': result['deployment']['active_variant'],
        'all_checks_pass': result['all_checks_pass'],
        'record_sha256': result['record_sha256'],
        'metrics': {key: result['metrics'][key] for key in ('test_pixels', 'rank_records', 'literal_records', 'exact_roundtrip')},
    }, indent=2))


if __name__ == '__main__':
    main()
