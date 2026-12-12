#!/usr/bin/env python3
"""Phase 5 RGB-bin-only fallback over the validated Phase 4 v2 pipeline.

This is an experiment in structured address prediction, not a general image
compressor. Relation counts are trained on the top half of a real image. The
complete observed colour vocabulary is transmitted as atlas metadata. Held-out
pixels are encoded as bounded ranked references or exact literals.
"""
from __future__ import annotations

import argparse
import hashlib
import json
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

from PIL import Image

BASE = Path('/home/ubuntu/tct_color_codec')
SOURCE_DEFAULT = BASE / 'masai_mara_landscape.jpg'
BASELINE_DEFAULT = BASE / 'phase3_unified_pipeline_full_atlas.json'
OUTPUT_DEFAULT = BASE / 'phase5_rgb_bins.json'
RIGHT, DOWN = 0, 1
MAX_CANDIDATES = 256
SMOOTHING_BASE = 16
RGB_BIN_WIDTH = 4
RGB_BIN_COUNT = 256 // RGB_BIN_WIDTH
LEVELS = (
    'neighbourhood_prior',
    'sparse_source',
    'sparse_source_residual_context',
    'sparse_source_sparse_context',
    'exact_source_sparse_context',
    'exact_source_exact_context',
)


def sparse_site_id(value: int) -> int:
    return ((value >> 17) << 14) | (((value >> 9) & 127) << 7) | ((value >> 1) & 127)


def residual_class(value: int) -> int:
    return (((value >> 16) & 1) << 2) | (((value >> 8) & 1) << 1) | (value & 1)


def rgb_tuple(value: int) -> tuple[int, int, int]:
    return ((value >> 16) & 255, (value >> 8) & 255, value & 255)


def rgb_bin_id(value: int, width: int = RGB_BIN_WIDTH) -> tuple[int, int, int]:
    r, g, b = rgb_tuple(value)
    return r // width, g // width, b // width


def interval_distance(value: int, low: int, high: int) -> int:
    if value < low:
        return low - value
    if value > high:
        return value - high
    return 0


def rgb_bin_lower_bound(source: tuple[int, int, int], cell: tuple[int, int, int], width: int = RGB_BIN_WIDTH) -> int:
    lower = tuple(axis * width for axis in cell)
    upper = tuple(min(255, (axis + 1) * width - 1) for axis in cell)
    return sum(interval_distance(value, low, high) ** 2 for value, low, high in zip(source, lower, upper))


def unvisited_rgb_lower_bound(source: tuple[int, int, int], center: tuple[int, int, int], radius: int, width: int = RGB_BIN_WIDTH) -> int | None:
    """Lower bound for any populated bin outside the visited Chebyshev shell."""
    best: int | None = None
    for axis, centre in enumerate(center):
        low_limit = centre - radius - 1
        if low_limit >= 0:
            cell = list(center)
            cell[axis] = low_limit
            bound = rgb_bin_lower_bound(source, tuple(cell), width)
            best = bound if best is None else min(best, bound)
        high_limit = centre + radius + 1
        if high_limit < RGB_BIN_COUNT:
            cell = list(center)
            cell[axis] = high_limit
            bound = rgb_bin_lower_bound(source, tuple(cell), width)
            best = bound if best is None else min(best, bound)
    return best


def rgb_bin_candidates(index: dict[str, object], source: int) -> list[int]:
    cache = index['rgb_query_cache']
    if source in cache:
        return cache[source]
    source_rgb = rgb_tuple(source)
    center = rgb_bin_id(source)
    bins = index['rgb_bins']
    gathered: set[int] = set()
    maximum_radius = max(max(center), max(RGB_BIN_COUNT - 1 - axis for axis in center))
    stats = index['rgb_query_stats']
    stats['queries'] += 1
    for radius in range(maximum_radius + 1):
        for bx in range(max(0, center[0] - radius), min(RGB_BIN_COUNT - 1, center[0] + radius) + 1):
            for by in range(max(0, center[1] - radius), min(RGB_BIN_COUNT - 1, center[1] + radius) + 1):
                for bz in range(max(0, center[2] - radius), min(RGB_BIN_COUNT - 1, center[2] + radius) + 1):
                    cell = (bx, by, bz)
                    if max(abs(bx - center[0]), abs(by - center[1]), abs(bz - center[2])) != radius:
                        continue
                    values = bins.get(cell)
                    if values:
                        gathered.update(values)
                        stats['populated_bins_visited'] += 1
        if len(gathered) >= MAX_CANDIDATES:
            ordered = sorted(gathered, key=lambda value: (sum((a - b) ** 2 for a, b in zip(rgb_tuple(value), source_rgb)), value))
            kth_distance = sum((a - b) ** 2 for a, b in zip(rgb_tuple(ordered[MAX_CANDIDATES - 1]), source_rgb))
            remaining_bound = unvisited_rgb_lower_bound(source_rgb, center, radius)
            if remaining_bound is None or remaining_bound > kth_distance:
                stats['certified_queries'] += 1
                stats['max_shell_radius'] = max(stats['max_shell_radius'], radius)
                result = ordered[:MAX_CANDIDATES]
                cache[source] = result
                return result
    ordered = sorted(gathered, key=lambda value: (sum((a - b) ** 2 for a, b in zip(rgb_tuple(value), source_rgb)), value))
    stats['max_shell_radius'] = max(stats['max_shell_radius'], maximum_radius)
    result = ordered[:MAX_CANDIDATES]
    cache[source] = result
    return result


def load_sample(source: Path, width: int) -> tuple[int, int, bytes]:
    with Image.open(source) as image:
        image = image.convert('RGB')
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        return image.width, image.height, image.tobytes()


def sort_counter(counter: Counter[int]) -> list[tuple[int, int]]:
    return sorted(counter.items(), key=lambda pair: (-pair[1], pair[0]))


def frac(n: int, d: int) -> dict[str, int]:
    value = Fraction(n, d)
    return {'numerator': value.numerator, 'denominator': value.denominator}


def build_index(width: int, height: int, pixels: list[int], split_y: int, smoothing_base: int) -> dict[str, object]:
    palette = sorted(set(pixels))
    palette_set = set(palette)
    rgb_bins: dict[tuple[int, int, int], list[int]] = defaultdict(list)
    for colour in palette:
        rgb_bins[rgb_bin_id(colour)].append(colour)
    counters = {level: defaultdict(Counter) for level in LEVELS}
    training_source_sites: dict[int, Counter[int]] = defaultdict(Counter)
    training_edges = 0

    def add(source: int, target: int, context: int | None, direction: int) -> None:
        nonlocal training_edges
        source_site = sparse_site_id(source)
        target_site = sparse_site_id(target)
        training_source_sites[source_site][target] += 1
        if context is not None:
            context_site = sparse_site_id(context)
            counters['sparse_source_sparse_context'][(source_site, context_site, direction)][target] += 1
            counters['exact_source_sparse_context'][(source, context_site, direction)][target] += 1
            counters['exact_source_exact_context'][(source, context, direction)][target] += 1
            counters['sparse_source_residual_context'][(source_site, residual_class(context), direction)][target] += 1
        counters['sparse_source'][(source_site, direction)][target] += 1
        training_edges += 1

    for y in range(split_y):
        for x in range(width):
            source = pixels[y * width + x]
            if x + 1 < width:
                add(source, pixels[y * width + x + 1], pixels[(y - 1) * width + x] if y > 0 else None, RIGHT)
            if y + 1 < split_y and x > 0:
                add(source, pixels[(y + 1) * width + x], pixels[y * width + x - 1], DOWN)

    # Neighbourhood prior is derived lazily from exact source-site counters.
    return {
        'palette': palette,
        'palette_set': palette_set,
        'counters': counters,
        'training_source_sites': training_source_sites,
        'neighbour_cache': {},
        'candidate_cache': {},
        'rgb_bins': dict(rgb_bins),
        'rgb_query_cache': {},
        'rgb_query_stats': {'queries': 0, 'certified_queries': 0, 'populated_bins_visited': 0, 'max_shell_radius': 0},
        'training_edges': training_edges,
        'smoothing_base': smoothing_base,
    }


def neighbour_counter(index: dict[str, object], source_site: int, direction: int) -> Counter[int]:
    key = (source_site, direction)
    cache = index['neighbour_cache']
    if key in cache:
        return cache[key]
    x, y, z = source_site >> 14, (source_site >> 7) & 127, source_site & 127
    result = Counter()
    source_sites = index['training_source_sites']
    for dx, dy, dz in ((1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (0, 0, 1), (0, 0, -1)):
        nx, ny, nz = x + dx, y + dy, z + dz
        if 0 <= nx < 128 and 0 <= ny < 128 and 0 <= nz < 128:
            neighbour = (nx << 14) | (ny << 7) | nz
            result.update(source_sites.get(neighbour, Counter()))
    cache[key] = result
    return result


def get_level_counters(index: dict[str, object], source: int, context: int | None, direction: int) -> list[Counter[int]]:
    source_site = sparse_site_id(source)
    counters = index['counters']
    if context is None:
        return [neighbour_counter(index, source_site, direction), counters['sparse_source'].get((source_site, direction), Counter())]
    context_site = sparse_site_id(context)
    return [
        neighbour_counter(index, source_site, direction),
        counters['sparse_source'].get((source_site, direction), Counter()),
        counters['sparse_source_residual_context'].get((source_site, residual_class(context), direction), Counter()),
        counters['sparse_source_sparse_context'].get((source_site, context_site, direction), Counter()),
        counters['exact_source_sparse_context'].get((source, context_site, direction), Counter()),
        counters['exact_source_exact_context'].get((source, context, direction), Counter()),
    ]


def candidate_list(index: dict[str, object], source: int, context: int | None, direction: int) -> tuple[list[int], str]:
    key = (source, context, direction)
    if key in index['candidate_cache']:
        return index['candidate_cache'][key]
    counters = get_level_counters(index, source, context, direction)
    nonempty = [counter for counter in counters if counter]
    # With no relation evidence, every seeded palette target has the same
    # score and the old sort returns the existing palette prefix unchanged.
    if not nonempty:
        result = (rgb_bin_candidates(index, source), 'rgb_bin_fallback')
        index['candidate_cache'][key] = result
        return result

    # Relation-supported targets all outrank the score-1 palette prior. Sort
    # only their small union, then append unseen palette values in RGB order.
    relation_targets = set()
    for counter in nonempty:
        relation_targets.update(counter)
    scored = []
    for target in relation_targets:
        score = 1 if target in index['palette_set'] else 0
        highest = 0
        for level_index, counter in enumerate(counters):
            count = counter.get(target, 0)
            if count:
                score = count * index['smoothing_base'] + score
                highest = level_index + 1
        scored.append((-score, -highest, target, highest))
    scored.sort(key=lambda row: row[:3])
    ordered = []
    seen = set()
    for _neg_score, _neg_highest, target, _highest in scored:
        if len(ordered) >= MAX_CANDIDATES:
            break
        ordered.append(target)
        seen.add(target)
    if len(ordered) < MAX_CANDIDATES:
        for target in index['palette']:
            if target not in seen:
                ordered.append(target)
                if len(ordered) >= MAX_CANDIDATES:
                    break
    strongest = max((row[3] for row in scored[:MAX_CANDIDATES]), default=0)
    model = LEVELS[strongest - 1] if strongest else 'global_atlas'
    result = (ordered, model)
    index['candidate_cache'][key] = result
    return result


def encode_decode(width: int, height: int, pixels: list[int], split_y: int, index: dict[str, object]):
    records = []
    usage = Counter()
    rank_hist = Counter()
    literal = 0
    rank_sum = 0
    rank_max = 0
    for y in range(split_y, height):
        for x in range(width):
            actual = pixels[y * width + x]
            if x > 0:
                source = pixels[y * width + x - 1]
                context = pixels[(y - 1) * width + x - 1] if y > 0 else None
                direction = RIGHT
            else:
                source = pixels[(y - 1) * width + x]
                context = None
                direction = DOWN
            candidates, model = candidate_list(index, source, context, direction)
            usage[model] += 1
            if actual in candidates:
                rank = candidates.index(actual) + 1
                records.append({'mode': 'rank', 'rank': rank, 'level': model})
                rank_hist[rank] += 1
                rank_sum += rank
                rank_max = max(rank_max, rank)
            else:
                records.append({'mode': 'literal', 'rgb': actual, 'level': model})
                literal += 1

    decoded = list(pixels[:split_y * width])
    index_record = 0
    for y in range(split_y, height):
        for x in range(width):
            record = records[index_record]
            if x > 0:
                source = decoded[y * width + x - 1]
                context = decoded[(y - 1) * width + x - 1] if y > 0 else None
                direction = RIGHT
            else:
                source = decoded[(y - 1) * width + x]
                context = None
                direction = DOWN
            candidates, _model = candidate_list(index, source, context, direction)
            if record['mode'] == 'rank':
                rank = int(record['rank'])
                assert candidates[rank - 1] in index['palette_set']
                value = candidates[rank - 1]
            else:
                value = int(record['rgb'])
            decoded.append(value)
            index_record += 1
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
        'exact_roundtrip': True,
    }


def run(source: Path, baseline_path: Path, width: int, output: Path, smoothing_base: int) -> dict[str, object]:
    sample_width, sample_height, raw = load_sample(source, width)
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    split_y = sample_height // 2
    index = build_index(sample_width, sample_height, pixels, split_y, smoothing_base)
    records, metrics = encode_decode(sample_width, sample_height, pixels, split_y, index)
    metrics['rgb_bin_query_stats'] = dict(index['rgb_query_stats'])
    metrics['rgb_bin_width'] = RGB_BIN_WIDTH
    metrics['rgb_populated_bins'] = len(index['rgb_bins'])
    baseline = json.loads(baseline_path.read_text())['metrics'] if baseline_path.exists() else {}
    result = {
        'format': 'C3R4-BACKOFF-SMOOTHED-JSON',
        'source': str(source),
        'source_sha256': hashlib.sha256(source.read_bytes()).hexdigest(),
        'baseline_input': str(baseline_path),
        'sample': {'width': sample_width, 'height': sample_height, 'pixel_sha256': hashlib.sha256(raw).hexdigest(), 'train_rows': split_y, 'test_rows': sample_height - split_y},
        'definitions': {
            'backoff_levels_high_to_low': ['exact_relation_levels_unchanged', 'rgb_bin_fallback', 'exact_rgb_literal'],
            'smoothing_rule': 'score starts at global atlas support 1; each matching child count contributes child_count*smoothing_base + parent_score',
            'smoothing_base': smoothing_base,
            'candidate_frontier': MAX_CANDIDATES,
            'rgb_bin_width': RGB_BIN_WIDTH,
            'rgb_bin_count_per_axis': RGB_BIN_COUNT,
            'rgb_query': 'Chebyshev shell expansion with exact squared-RGB bin lower-bound certification',
            'literal_escape': 'exact RGB when actual target is outside bounded candidates',
            'perspective': 'experimental structured address prediction; not claimed as a standard codec or universal law',
        },
        'metrics': metrics,
        'phase3_baseline_metrics': baseline,
        'encoded_test_records': records,
    }
    output.write_text(json.dumps(result, indent=2))
    return result


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=SOURCE_DEFAULT)
    parser.add_argument('--baseline', type=Path, default=BASELINE_DEFAULT)
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--output', type=Path, default=OUTPUT_DEFAULT)
    parser.add_argument('--smoothing-base', type=int, default=SMOOTHING_BASE)
    args = parser.parse_args()
    result = run(args.source, args.baseline, args.width, args.output, args.smoothing_base)
    print('FORMAT=%s' % result['format'])
    for key in ('test_pixels', 'rank_records', 'literal_records', 'rank_coverage', 'literal_fraction', 'weighted_mean_rank', 'maximum_rank', 'exact_roundtrip'):
        print('%s=%s' % (key.upper(), result['metrics'][key]))
    print('BACKOFF_USAGE=%s' % result['metrics']['backoff_level_usage'])
    print('OUTPUT=%s' % args.output)


if __name__ == '__main__':
    main()
