#!/usr/bin/env python3
"""Unified Phase 5 quota experiment: RGB[224] + shape[16] + sparse[16]."""
from __future__ import annotations

import hashlib
import json
from collections import Counter
from pathlib import Path

import tct_phase4_backoff_pipeline_v2 as v2
import tct_phase5_rgb_bins as rgb
import tct_phase5_shape_layers as shape
import tct_phase5_sparse_index as spatial
import tct_phase5_sparse_index_optimized as optimized_spatial
import tct_phase5_unified_pipeline as unified

RGB_QUOTA = 224
SHAPE_QUOTA = 16
SPATIAL_QUOTA = 16
MAX_CANDIDATES = 256
DEFAULT_FAMILY_ORDER = ('rgb', 'shape', 'sparse')
DEFAULT_OWNERSHIP_RULE = 'rgb_first'
OWNERSHIP_RULES = ('rgb_first', 'selective_sparse')
SELECTIVE_SPARSE_MAX_RANK = 3
SELECTIVE_SPARSE_MIN_RGB_RANK_GAP = 32


def policy_candidates(index, source, context, direction, causal_pixels, width, height, target_x, target_y, family_order=DEFAULT_FAMILY_ORDER, ownership_rule=DEFAULT_OWNERSHIP_RULE):
    if unified.relation_supported(index['base'], source, context, direction):
        candidates, model = v2.candidate_list(index['base'], source, context, direction)
        return candidates, model, {'relation_supported': True, 'family_selected': {'relation': len(candidates)}}
    signature = shape.causal_shape_signature(causal_pixels, width, height, target_x, target_y, direction)
    key = (source, context, direction, signature)
    if key in index['fallback_cache']:
        candidates, model, diagnostics = index['fallback_cache'][key]
        return list(candidates), model, diagnostics
    shape_counter = unified._shape_scores_direct(index['shape'], signature, source, context, direction)
    shape_values = sorted(shape_counter, key=lambda value: (-shape_counter[value], spatial.sparse_site_id(value), value))[:SHAPE_QUOTA]
    sparse_values, sparse_stats = index['spatial_query'](index['spatial'], source, SPATIAL_QUOTA, index['spatial_shell_budget'])
    rgb_values = rgb.rgb_bin_candidates(index['base'], source)[:RGB_QUOTA]
    family_values = {'rgb': rgb_values, 'shape': shape_values, 'sparse': sparse_values}
    if ownership_rule not in OWNERSHIP_RULES:
        raise ValueError(ownership_rule)
    if ownership_rule == 'selective_sparse':
        shape_set = set(shape_values)
        rgb_rank = {value: rank for rank, value in enumerate(rgb_values)}
        promoted_sparse = [
            value for sparse_rank, value in enumerate(sparse_values)
            if sparse_rank <= SELECTIVE_SPARSE_MAX_RANK
            and value not in shape_set
            and value in rgb_rank
            and rgb_rank[value] - sparse_rank >= SELECTIVE_SPARSE_MIN_RGB_RANK_GAP
        ]
        family_order_values = [
            ('sparse', promoted_sparse),
            ('rgb', [value for value in rgb_values if value not in promoted_sparse]),
            ('shape', shape_values),
            ('sparse', [value for value in sparse_values if value not in promoted_sparse]),
        ]
    else:
        promoted_sparse = []
        family_order_values = [(family, family_values[family]) for family in family_order]
    result = []
    owner = {}
    for family, values in family_order_values:
        for value in values:
            if value not in owner:
                owner[value] = family
                result.append(value)
    for value in index['base']['palette']:
        if value not in owner:
            owner[value] = 'atlas'
            result.append(value)
            if len(result) == MAX_CANDIDATES:
                break
    diagnostics = {
        'relation_supported': False,
        'shape_signature': signature,
        'family_order': list(family_order),
        'ownership_rule': ownership_rule,
        'promoted_sparse_count': len(promoted_sparse),
        'family_counts': {'rgb': len(rgb_values), 'shape': len(shape_values), 'sparse': len(sparse_values), 'merged': len(result)},
        'family_selected': dict(Counter(owner[value] for value in result)),
        'spatial_query': sparse_stats,
    }
    result_tuple = (result[:MAX_CANDIDATES], 'rgb224_shape16_sparse16_fallback', diagnostics)
    index['fallback_cache'][key] = result_tuple
    return result_tuple


def encode_decode(width, height, pixels, split_y, index, family_order=DEFAULT_FAMILY_ORDER, ownership_rule=DEFAULT_OWNERSHIP_RULE):
    records = []
    usage = Counter()
    family_usage = Counter()
    rank_hist = Counter()
    literal = 0
    rank_sum = 0
    rank_max = 0
    relation_states = 0
    diagnostics_sample = []
    for phase in ('encode', 'decode'):
        working = pixels[:] if phase == 'encode' else pixels[:split_y * width]
        record_index = 0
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
                candidates, model, diagnostics = policy_candidates(index, source, context, direction, working, width, height, x, y, family_order, ownership_rule)
                if phase == 'encode':
                    usage[model] += 1
                    if diagnostics.get('relation_supported'):
                        relation_states += 1
                    elif len(diagnostics_sample) < 8:
                        diagnostics_sample.append(diagnostics)
                    family_usage.update(diagnostics.get('family_selected', {}))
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
                    record = records[record_index]
                    value = candidates[int(record['rank']) - 1] if record['mode'] == 'rank' else int(record['rgb'])
                    working.append(value)
                    record_index += 1
        if phase == 'decode':
            assert working == pixels
    test_pixels = width * (height - split_y)
    return records, {
        'test_pixels': test_pixels,
        'rank_records': test_pixels - literal,
        'literal_records': literal,
        'rank_coverage': unified.frac(test_pixels - literal, test_pixels),
        'literal_fraction': unified.frac(literal, test_pixels),
        'weighted_mean_rank': unified.frac(rank_sum, test_pixels - literal) if rank_sum else unified.frac(0, 1),
        'maximum_rank': rank_max,
        'rank_histogram': {str(k): v for k, v in sorted(rank_hist.items())},
        'backoff_level_usage': dict(sorted(usage.items())),
        'family_usage': dict(sorted(family_usage.items())),
        'relation_supported_states': relation_states,
        'fallback_cache_entries': len(index['fallback_cache']),
        'rgb_query_stats': dict(index['base']['rgb_query_stats']),
        'sparse_query_stats': dict(index['spatial']['query_stats']),
        'shape_training_edges': index['shape']['training_edges'],
        'shape_signatures': index['shape']['signature_count'],
        'fallback_diagnostics_sample': diagnostics_sample,
        'exact_roundtrip': True,
    }


def relation_validation(width, height, pixels, split_y, index, records, v2_records):
    mismatches = []
    relation_states = 0
    position = 0
    for y in range(split_y, height):
        for x in range(width):
            if x > 0:
                source = pixels[y * width + x - 1]
                context = pixels[(y - 1) * width + x - 1] if y > 0 else None
                direction = v2.RIGHT
            else:
                source = pixels[(y - 1) * width + x]
                context = None
                direction = v2.DOWN
            if unified.relation_supported(index['base'], source, context, direction):
                relation_states += 1
                if records[position] != v2_records[position]:
                    mismatches.append(position)
            position += 1
    return relation_states, mismatches


def run(source: Path, output: Path, width: int = 256, smoothing_base: int = 16, spatial_shell_budget: int = 2, optimized_sparse: bool = False):
    sample_width, sample_height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = sample_height // 2
    index = unified.build_unified_index(sample_width, sample_height, pixels, split_y, smoothing_base, spatial_shell_budget)
    if optimized_sparse:
        index['spatial'] = optimized_spatial.build_optimized_index(index['base']['palette'])
        index['spatial_query'] = optimized_spatial.optimized_sparse_candidates
    else:
        index['spatial_query'] = spatial.sparse_candidates
    records, metrics = encode_decode(sample_width, sample_height, pixels, split_y, index)
    v2_output = json.loads((Path('/home/ubuntu/tct_color_codec/phase4_backoff_pipeline_v2.json')).read_text())
    relation_states, mismatches = relation_validation(sample_width, sample_height, pixels, split_y, index, records, v2_output['encoded_test_records'])
    metrics['relation_supported_states'] = relation_states
    checks = {
        'exact_roundtrip': metrics['exact_roundtrip'] is True,
        'relation_record_equality': not mismatches,
        'rank_frontier': max((int(r['rank']) for r in records if r['mode'] == 'rank'), default=0) <= MAX_CANDIDATES,
        'record_count': len(records) == metrics['test_pixels'],
    }
    baseline = {}
    for name, path in [('v2', '/home/ubuntu/tct_color_codec/phase4_backoff_pipeline_v2.json'), ('rgb_only', '/home/ubuntu/tct_color_codec/phase5_rgb_bins.json'), ('prior_unified', '/home/ubuntu/tct_color_codec/phase5_unified.json')]:
        baseline[name] = json.loads(Path(path).read_text())['metrics']
    result = {
        'format': 'C3R5-RGB224-SHAPE16-SPARSE16-JSON',
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'sample': {'width': sample_width, 'height': sample_height, 'pixel_sha256': hashlib.sha256(raw).hexdigest(), 'train_rows': split_y, 'test_rows': sample_height - split_y},
        'policy': {'order': ['rgb', 'shape', 'sparse', 'atlas_fill'], 'quotas': {'rgb': RGB_QUOTA, 'shape': SHAPE_QUOTA, 'sparse': SPATIAL_QUOTA}, 'spatial_shell_budget': spatial_shell_budget, 'optimized_sparse': optimized_sparse},
        'checks': checks,
        'relation_record_mismatch_count': len(mismatches),
        'metrics': metrics,
        'index_metrics': {'palette': len(index['base']['palette']), 'rgb_populated_bins': len(index['base']['rgb_bins']), 'spatial_populated_cells': len(index['spatial']['cells']), 'spatial_populated_sites': len(index['spatial']['site_entries']), 'shape_signatures': index['shape']['signature_count']},
        'comparison_baselines': {name: {key: data[key] for key in ('rank_records', 'literal_records', 'weighted_mean_rank', 'exact_roundtrip')} for name, data in baseline.items()},
        'encoded_test_records': records,
    }
    result['all_checks_pass'] = all(checks.values())
    result['record_sha256'] = hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest()
    output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'metrics': {key: metrics[key] for key in ('test_pixels', 'rank_records', 'literal_records', 'rank_coverage', 'literal_fraction', 'weighted_mean_rank', 'maximum_rank', 'exact_roundtrip')}, 'checks': checks, 'comparison': result['comparison_baselines'], 'output': str(output)}, indent=2))
    if not result['all_checks_pass']:
        raise SystemExit(1)


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path('/home/ubuntu/tct_color_codec/masai_mara_landscape.jpg'))
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_unified_rgb224_shape16_sparse16.json'))
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--spatial-shell-budget', type=int, default=2)
    parser.add_argument('--optimized-sparse', action='store_true')
    args = parser.parse_args()
    run(args.source, args.output, args.width, 16, args.spatial_shell_budget, args.optimized_sparse)
