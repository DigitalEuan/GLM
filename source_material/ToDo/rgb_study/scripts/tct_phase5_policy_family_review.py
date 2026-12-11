#!/usr/bin/env python3
"""Review candidate-family ownership in the active RGB/shape/sparse policy."""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter
from pathlib import Path

from PIL import Image

import tct_phase5_rgb_shell_topk_variants as variants
import tct_phase5_rgb_bins as rgb
import tct_phase5_unified_pipeline as unified
import tct_phase5_unified_policy_experiment as policy
import tct_phase5_sparse_backend_adapter as sparse_adapter


def review(source: Path, width: int, shell_budget: int) -> dict[str, object]:
    sample_width, height, raw = rgb.load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = height // 2
    index = unified.build_unified_index(sample_width, height, pixels, split_y, 16, shell_budget)
    index['spatial'] = sparse_adapter.build_backend(sparse_adapter.BASELINE_NAME, index['base']['palette'])
    index['spatial_query'] = lambda spatial_index, source_value, max_candidates, shell: sparse_adapter.query_backend(
        sparse_adapter.BASELINE_NAME, spatial_index, source_value, max_candidates, shell
    )
    variants.prepare_index(index['base'], 32768, True, 'tuple', None, 'first_use')
    original = rgb.rgb_bin_candidates
    rgb.rgb_bin_candidates = variants.bounded_shell_tuple_candidates
    try:
        records, metrics = policy.encode_decode(sample_width, height, pixels, split_y, index)
    finally:
        rgb.rgb_bin_candidates = original

    fallback_entries = list(index['fallback_cache'].values())
    unique_input_counts = Counter()
    unique_selected_counts = Counter()
    duplicate_overlap = 0
    for _candidates, _model, diagnostics in fallback_entries:
        counts = diagnostics['family_counts']
        selected = diagnostics['family_selected']
        for family in ('rgb', 'shape', 'sparse'):
            unique_input_counts[family] += counts.get(family, 0)
            unique_selected_counts[family] += selected.get(family, 0)
        duplicate_overlap += sum(counts.get(family, 0) for family in ('rgb', 'shape', 'sparse')) - sum(
            selected.get(family, 0) for family in ('rgb', 'shape', 'sparse')
        )

    source_hash = hashlib.sha256(source.read_bytes()).hexdigest()
    return {
        'label': source.stem,
        'source': str(source),
        'source_sha256': source_hash,
        'sample': {'width': sample_width, 'height': height, 'pixel_sha256': hashlib.sha256(raw).hexdigest()},
        'policy': {
            'order': ['rgb', 'shape', 'sparse', 'atlas_fill'],
            'quotas': {'rgb': policy.RGB_QUOTA, 'shape': policy.SHAPE_QUOTA, 'sparse': policy.SPATIAL_QUOTA},
            'frontier': policy.MAX_CANDIDATES,
            'selection_rule': 'first owner wins; later duplicate family values are omitted',
        },
        'exact_roundtrip': metrics['exact_roundtrip'] is True,
        'record_sha256': hashlib.sha256(json.dumps(records, sort_keys=True, separators=(',', ':')).encode()).hexdigest(),
        'metrics': {
            'test_pixels': metrics['test_pixels'],
            'relation_supported_states': metrics['relation_supported_states'],
            'fallback_cache_entries': metrics['fallback_cache_entries'],
            'family_usage': metrics['family_usage'],
            'rank_records': metrics['rank_records'],
            'literal_records': metrics['literal_records'],
            'weighted_mean_rank': metrics['weighted_mean_rank'],
            'maximum_rank': metrics['maximum_rank'],
        },
        'unique_fallback_family_inputs': dict(unique_input_counts),
        'unique_fallback_family_selected': dict(unique_selected_counts),
        'unique_fallback_duplicate_overlap': duplicate_overlap,
        'cache_stats': dict(index['base']['rgb_variant_stats']),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--image', action='append', required=True, metavar='LABEL=PATH')
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--shell-budget', type=int, default=2)
    parser.add_argument('--output', type=Path, required=True)
    args = parser.parse_args()
    images = []
    for item in args.image:
        label, separator, path = item.partition('=')
        if not separator or not label or not path:
            raise SystemExit(f'Invalid --image value: {item!r}')
        source = Path(path).expanduser().resolve()
        if not source.is_file():
            raise SystemExit(f'Missing image: {source}')
        result = review(source, args.width, args.shell_budget)
        result['label'] = label
        images.append(result)
    payload = {
        'format': 'C3R5-RGB-POLICY-FAMILY-REVIEW-JSON',
        'method': {'fresh_process': False, 'active_policy': 'RGB224+shape16+sparse16', 'real_images': True},
        'images': sorted(images, key=lambda item: item['label']),
        'all_exact': all(item['exact_roundtrip'] for item in images),
    }
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(payload, indent=2) + '\n')
    print(json.dumps({'output': str(args.output), 'all_exact': payload['all_exact'], 'images': [
        {'label': item['label'], 'family_usage': item['metrics']['family_usage'], 'duplicate_overlap': item['unique_fallback_duplicate_overlap']}
        for item in payload['images']
    ]}, indent=2))
    if not payload['all_exact']:
        raise SystemExit(1)


if __name__ == '__main__':
    main()
