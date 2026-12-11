#!/usr/bin/env python3
"""Unified Phase 5 structured address-prediction pipeline.

This is a new candidate file. It leaves Phase 4 v2 and the validated RGB-bin
pipeline unchanged. Relation-supported states delegate to the Phase 4 v2
candidate path. Relation-empty states use causal shape, sparse position, RGB
bins, and a deterministic atlas fill under a 256-entry frontier.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from fractions import Fraction
from pathlib import Path

import tct_phase4_backoff_pipeline_v2 as v2
import tct_phase5_rgb_bins as rgb
import tct_phase5_shape_layers as shape
import tct_phase5_sparse_index as spatial

MAX_CANDIDATES = 256
SHAPE_QUOTA = 64
SPATIAL_QUOTA = 64
RGB_QUOTA = 128
DEFAULT_SPATIAL_SHELL = 2


def frac(n: int, d: int) -> dict[str, int]:
    value = Fraction(n, d)
    return {'numerator': value.numerator, 'denominator': value.denominator}


def rgb_distance(source: int, target: int) -> int:
    sr, sg, sb = rgb.rgb_tuple(source)
    tr, tg, tb = rgb.rgb_tuple(target)
    dr, dg, db = sr - tr, sg - tg, sb - tb
    return dr * dr + dg * dg + db * db


def spatial_key(source: int, target: int) -> tuple[int, int, int, int]:
    source_site = spatial.sparse_site_xyz(source)
    target_site = spatial.sparse_site_xyz(target)
    return (
        spatial.manhattan_distance(source_site, target_site),
        spatial.chebyshev_distance(source_site, target_site),
        spatial.sparse_site_id(target),
        target,
    )


def shape_scores(shape_index: dict[str, object], signature: tuple[int, ...], source: int, context: int | None, direction: int) -> Counter[int]:
    source_site = spatial.sparse_site_id(source)
    context_site = spatial.sparse_site_id(context) if context is not None else -1
    counters = shape_index['counters']
    merged = Counter()
    for key in (
        (signature, source_site, context_site, direction),
        (signature, source_site, direction),
        (signature, shape.residual_class(source), direction),
    ):
        if len(key) == 4:
            merged.update(counters['shape_source_context'].get(key, Counter()))
        elif isinstance(key[1], int) and key[1] == source_site:
            merged.update(counters['shape_source'].get(key, Counter()))
        else:
            merged.update(counters['shape_residual'].get(key, Counter()))
    return merged


def _shape_scores_direct(shape_index: dict[str, object], signature: tuple[int, ...], source: int, context: int | None, direction: int) -> Counter[int]:
    source_site = spatial.sparse_site_id(source)
    context_site = spatial.sparse_site_id(context) if context is not None else -1
    counters = shape_index['counters']
    merged = Counter()
    merged.update(counters['shape_source_context'].get((signature, source_site, context_site, direction), Counter()))
    merged.update(counters['shape_source'].get((signature, source_site, direction), Counter()))
    merged.update(counters['shape_residual'].get((signature, shape.residual_class(source), direction), Counter()))
    return merged


def relation_supported(base_index: dict[str, object], source: int, context: int | None, direction: int) -> bool:
    return any(counter for counter in v2.get_level_counters(base_index, source, context, direction))


def family_candidates(
    unified_index: dict[str, object], source: int, context: int | None, direction: int,
    causal_pixels: list[int], width: int, height: int, target_x: int, target_y: int,
) -> tuple[list[int], str, dict[str, object]]:
    base = unified_index['base']
    if relation_supported(base, source, context, direction):
        candidates, model = v2.candidate_list(base, source, context, direction)
        return candidates, model, {'relation_supported': True, 'family_counts': {'relation': len(candidates)}}

    signature = shape.causal_shape_signature(causal_pixels, width, height, target_x, target_y, direction)
    shape_counter = _shape_scores_direct(unified_index['shape'], signature, source, context, direction)
    shape_values = sorted(shape_counter, key=lambda value: (-shape_counter[value], spatial.sparse_site_id(value), value))[:SHAPE_QUOTA]
    spatial_values, spatial_stats = spatial.sparse_candidates(unified_index['spatial'], source, SPATIAL_QUOTA, unified_index['spatial_shell_budget'])
    rgb_values = rgb.rgb_bin_candidates(base, source)[:RGB_QUOTA]

    rows: dict[int, tuple[int, tuple[int, ...], str]] = {}
    for rank, value in enumerate(shape_values):
        rows.setdefault(value, (0, (-shape_counter[value], rank, spatial.sparse_site_id(value), value), 'shape'))
    for value in spatial_values:
        rows.setdefault(value, (1, spatial_key(source, value), 'sparse'))
    for rank, value in enumerate(rgb_values):
        rows.setdefault(value, (2, (rgb_distance(source, value), rank, value), 'rgb'))
    for value in base['palette']:
        rows.setdefault(value, (3, (0, 0, value), 'atlas'))
        if len(rows) >= MAX_CANDIDATES * 2:
            break

    ordered_rows = sorted(rows.items(), key=lambda item: (item[1][0], item[1][1], item[0]))
    ordered = [value for value, _row in ordered_rows[:MAX_CANDIDATES]]
    provenance = Counter(row[2] for _value, row in ordered_rows[:MAX_CANDIDATES])
    return ordered, 'shape_sparse_rgb_fallback', {
        'relation_supported': False,
        'shape_signature': signature,
        'family_counts': {'shape': len(shape_values), 'sparse': len(spatial_values), 'rgb': len(rgb_values), 'merged': len(ordered)},
        'family_selected': dict(provenance),
        'spatial_query': spatial_stats,
    }


def build_unified_index(width: int, height: int, pixels: list[int], split_y: int, smoothing_base: int, spatial_shell_budget: int) -> dict[str, object]:
    # Build the base with the preserved v2 implementation. Add only the new
    # RGB-bin fields needed by the relation-empty fallback.
    base = v2.build_index(width, height, pixels, split_y, smoothing_base)
    rgb_bins = rgb.defaultdict(list)
    for colour in base['palette']:
        rgb_bins[rgb.rgb_bin_id(colour)].append(colour)
    base['rgb_bins'] = dict(rgb_bins)
    base['rgb_query_cache'] = {}
    base['rgb_query_stats'] = {'queries': 0, 'certified_queries': 0, 'populated_bins_visited': 0, 'max_shell_radius': 0}
    sparse_index = spatial.build_spatial_index(base['palette'])
    shape_index = shape.build_shape_index(pixels, width, height, split_y)
    return {
        'base': base,
        'spatial': sparse_index,
        'shape': shape_index,
        'spatial_shell_budget': spatial_shell_budget,
        'fallback_cache': {},
    }


def get_candidates(
    unified_index: dict[str, object], source: int, context: int | None, direction: int,
    causal_pixels: list[int], width: int, height: int, target_x: int, target_y: int,
) -> tuple[list[int], str, dict[str, object]]:
    if relation_supported(unified_index['base'], source, context, direction):
        return family_candidates(unified_index, source, context, direction, causal_pixels, width, height, target_x, target_y)
    signature = shape.causal_shape_signature(causal_pixels, width, height, target_x, target_y, direction)
    key = (source, context, direction, signature)
    cache = unified_index['fallback_cache']
    if key in cache:
        candidates, model, diagnostics = cache[key]
        return list(candidates), model, diagnostics
    result = family_candidates(unified_index, source, context, direction, causal_pixels, width, height, target_x, target_y)
    cache[key] = result
    return result


def encode_decode(width: int, height: int, pixels: list[int], split_y: int, unified_index: dict[str, object]) -> tuple[list[dict[str, object]], dict[str, object]]:
    records = []
    usage = Counter()
    family_usage = Counter()
    rank_hist = Counter()
    literal = 0
    rank_sum = 0
    rank_max = 0
    relation_equal_checks = 0
    fallback_diagnostics = []

    for phase in ('encode', 'decode'):
        working = pixels[:] if phase == 'encode' else pixels[:split_y * width]
        if phase == 'decode':
            index_record = 0
            decoded = working
        for y in range(split_y, height):
            for x in range(width):
                actual = pixels[y * width + x] if phase == 'encode' else None
                if x > 0:
                    source = working[y * width + x - 1]
                    context = working[(y - 1) * width + x - 1] if y > 0 else None
                    direction = v2.RIGHT
                else:
                    source = working[(y - 1) * width + x]
                    context = None
                    direction = v2.DOWN
                candidates, model, diagnostics = get_candidates(unified_index, source, context, direction, working, width, height, x, y)
                if phase == 'encode':
                    if diagnostics.get('relation_supported'):
                        relation_equal_checks += 1
                    else:
                        if len(fallback_diagnostics) < 8:
                            fallback_diagnostics.append(diagnostics)
                    usage[model] += 1
                    selected_family = model if model != 'shape_sparse_rgb_fallback' else 'fallback'
                    family_usage[selected_family] += 1
                    if actual in candidates:
                        rank = candidates.index(actual) + 1
                        records.append({'mode': 'rank', 'rank': rank, 'level': model})
                        rank_hist[rank] += 1
                        rank_sum += rank
                        rank_max = max(rank_max, rank)
                    else:
                        records.append({'mode': 'literal', 'rgb': actual, 'level': model})
                        literal += 1
                else:
                    record = records[index_record]
                    if record['mode'] == 'rank':
                        rank = int(record['rank'])
                        value = candidates[rank - 1]
                    else:
                        value = int(record['rgb'])
                    decoded.append(value)
                    index_record += 1
        if phase == 'decode':
            assert decoded == pixels

    test_pixels = width * (height - split_y)
    return records, {
        'test_pixels': test_pixels,
        'rank_records': test_pixels - literal,
        'literal_records': literal,
        'rank_coverage': frac(test_pixels - literal, test_pixels),
        'literal_fraction': frac(literal, test_pixels),
        'weighted_mean_rank': frac(rank_sum, test_pixels - literal) if rank_sum else frac(0, 1),
        'maximum_rank': rank_max,
        'rank_histogram': {str(k): v for k, v in sorted(rank_hist.items())},
        'backoff_level_usage': dict(sorted(usage.items())),
        'family_usage': dict(sorted(family_usage.items())),
        'relation_supported_states': relation_equal_checks,
        'fallback_cache_entries': len(unified_index['fallback_cache']),
        'rgb_query_stats': dict(unified_index['base']['rgb_query_stats']),
        'sparse_query_stats': dict(unified_index['spatial']['query_stats']),
        'shape_training_edges': unified_index['shape']['training_edges'],
        'shape_signatures': unified_index['shape']['signature_count'],
        'fallback_diagnostics_sample': fallback_diagnostics,
        'exact_roundtrip': True,
    }


def run(source: Path, width: int, output: Path, smoothing_base: int, spatial_shell_budget: int) -> dict[str, object]:
    sample_width, sample_height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = sample_height // 2
    index = build_unified_index(sample_width, sample_height, pixels, split_y, smoothing_base, spatial_shell_budget)
    records, metrics = encode_decode(sample_width, sample_height, pixels, split_y, index)
    result = {
        'format': 'C3R5-UNIFIED-SHAPE-SPARSE-RGB-JSON',
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'sample': {'width': sample_width, 'height': sample_height, 'pixel_sha256': hashlib.sha256(raw).hexdigest(), 'train_rows': split_y, 'test_rows': sample_height - split_y},
        'definitions': {
            'relation_path': 'Phase 4 v2 candidate_list delegated unchanged when any relation counter is nonempty',
            'fallback_frontier': MAX_CANDIDATES,
            'family_quotas': {'shape': SHAPE_QUOTA, 'sparse': SPATIAL_QUOTA, 'rgb': RGB_QUOTA, 'atlas_fill': 'remaining slots'},
            'family_order': ['shape', 'sparse', 'rgb', 'atlas'],
            'spatial_shell_budget': spatial_shell_budget,
            'shape_key': 'causal raster-known local residual and sparse occupancy/topology signature',
            'literal_escape': 'exact packed RGB value',
            'perspective': 'experimental structured address prediction; not a standard codec claim',
        },
        'metrics': metrics,
        'index_metrics': {
            'palette': len(index['base']['palette']),
            'rgb_populated_bins': len(index['base']['rgb_bins']),
            'spatial_populated_cells': len(index['spatial']['cells']),
            'spatial_populated_sites': len(index['spatial']['site_entries']),
            'shape_signatures': index['shape']['signature_count'],
        },
        'encoded_test_records': records,
    }
    output.write_text(json.dumps(result, indent=2) + '\n')
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path('/home/ubuntu/tct_color_codec/masai_mara_landscape.jpg'))
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_unified.json'))
    parser.add_argument('--smoothing-base', type=int, default=16)
    parser.add_argument('--spatial-shell-budget', type=int, default=DEFAULT_SPATIAL_SHELL)
    args = parser.parse_args()
    result = run(args.source, args.width, args.output, args.smoothing_base, args.spatial_shell_budget)
    print(json.dumps({'metrics': {key: result['metrics'][key] for key in ('test_pixels', 'rank_records', 'literal_records', 'rank_coverage', 'literal_fraction', 'weighted_mean_rank', 'maximum_rank', 'exact_roundtrip')}, 'index_metrics': result['index_metrics'], 'output': str(args.output)}, indent=2))


if __name__ == '__main__':
    main()
