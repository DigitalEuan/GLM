#!/usr/bin/env python3
"""Run exact fixed-order versus adaptive family ownership on a real image."""
from __future__ import annotations

import argparse
import hashlib
import json
import resource
import time
from pathlib import Path

import tct_phase5_rgb_bins as rgb
import tct_phase5_sparse_backend_adapter as sparse_adapter
import tct_phase5_unified_pipeline as unified
import tct_phase5_unified_policy_experiment as policy

ORDERS = {
    'rgb_first': ('rgb', 'shape', 'sparse'),
    'sparse_first': ('sparse', 'shape', 'rgb'),
}


def relation_record_digest(width: int, height: int, pixels: list[int], split_y: int, records: list[dict[str, object]], index: dict[str, object]) -> tuple[str, int]:
    relation_records = []
    position = 0
    for y in range(split_y, height):
        for x in range(width):
            if x > 0:
                source = pixels[y * width + x - 1]
                context = pixels[(y - 1) * width + x - 1] if y > 0 else None
                direction = 0
            else:
                source = pixels[(y - 1) * width + x]
                context = None
                direction = 1
            if unified.relation_supported(index['base'], source, context, direction):
                relation_records.append(records[position])
            position += 1
    encoded = json.dumps(relation_records, sort_keys=True, separators=(',', ':')).encode()
    return hashlib.sha256(encoded).hexdigest(), len(relation_records)


def fallback_digest(index: dict[str, object]) -> str:
    rows = []
    for key, (candidates, _model, _diagnostics) in index['fallback_cache'].items():
        rows.append((repr(key), list(candidates)))
    rows.sort(key=lambda row: row[0])
    return hashlib.sha256(json.dumps(rows, separators=(',', ':')).encode()).hexdigest()


def run(source: Path, width: int, shell_budget: int, order_name: str, ownership_rule: str) -> dict[str, object]:
    family_order = ORDERS[order_name]
    sample_width, height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = height // 2
    index = unified.build_unified_index(sample_width, height, pixels, split_y, 16, shell_budget)
    index['spatial'] = sparse_adapter.build_backend(sparse_adapter.BASELINE_NAME, index['base']['palette'])
    index['spatial_query'] = lambda spatial_index, source_value, max_candidates, shell: sparse_adapter.query_backend(
        sparse_adapter.BASELINE_NAME, spatial_index, source_value, max_candidates, shell
    )
    started = time.perf_counter()
    records, metrics = policy.encode_decode(sample_width, height, pixels, split_y, index, family_order, ownership_rule)
    elapsed = time.perf_counter() - started
    usage = resource.getrusage(resource.RUSAGE_SELF)
    diagnostics = [value[2] for value in index['fallback_cache'].values()]
    unique_input = {family: sum(d['family_counts'].get(family, 0) for d in diagnostics) for family in ('rgb', 'shape', 'sparse')}
    unique_selected = {family: sum(d['family_selected'].get(family, 0) for d in diagnostics) for family in ('rgb', 'shape', 'sparse')}
    return {
        'label': source.stem,
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'order_name': order_name,
        'family_order': list(family_order),
        'ownership_rule': ownership_rule,
        'sample': {'width': sample_width, 'height': height, 'pixel_sha256': hashlib.sha256(raw).hexdigest()},
        'wall_seconds': elapsed,
        'peak_rss_kib': usage.ru_maxrss,
        'record_sha256': hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
        'fallback_candidate_sha256': fallback_digest(index),
        'relation_record_sha256': relation_record_digest(sample_width, height, pixels, split_y, records, index)[0],
        'relation_record_count': relation_record_digest(sample_width, height, pixels, split_y, records, index)[1],
        'exact_roundtrip': metrics['exact_roundtrip'] is True,
        'metrics': {key: metrics[key] for key in ('test_pixels', 'rank_records', 'literal_records', 'rank_coverage', 'literal_fraction', 'weighted_mean_rank', 'maximum_rank', 'family_usage', 'relation_supported_states')},
        'fallback_cache_entries': len(index['fallback_cache']),
        'unique_fallback_family_inputs': unique_input,
        'unique_fallback_family_selected': unique_selected,
        'rgb_query_stats': dict(index['base']['rgb_query_stats']),
        'sparse_query_stats': dict(index['spatial']['query_stats']),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, required=True)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--family-order', choices=tuple(ORDERS), required=True)
    parser.add_argument('--ownership-rule', choices=policy.OWNERSHIP_RULES, default=policy.DEFAULT_OWNERSHIP_RULE)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    result = run(args.source.resolve(), args.width, args.shell_budget, args.family_order, args.ownership_rule)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps({'format': 'C3R5-ADAPTIVE-FAMILY-EXPERIMENT-JSON', 'result': result}, indent=2) + '\n')
    print(json.dumps({'label': result['label'], 'order': result['order_name'], 'record_sha256': result['record_sha256'], 'relation_record_sha256': result['relation_record_sha256'], 'exact_roundtrip': result['exact_roundtrip']}, indent=2))
    if not result['exact_roundtrip']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
