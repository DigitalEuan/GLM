#!/usr/bin/env python3
"""Phase 5.3 causal shape layer integrated with the Phase 5.2 sparse index.

The module is separate from both the validated RGB-bin pipeline and the sparse
index. Shape keys use only raster-causal pixels before the target coordinate.
The target value is never read while a predictor signature is constructed.
"""
from __future__ import annotations

import argparse
import cProfile
import json
import pstats
import statistics
import time
from collections import Counter, defaultdict
from io import StringIO
from pathlib import Path
from typing import Iterable

import tct_phase5_sparse_index as spatial

RIGHT, DOWN = 0, 1
DEFAULT_SHAPE_QUOTA = 64
DEFAULT_SPATIAL_QUOTA = 64


def residual_xyz(residual: int) -> tuple[int, int, int]:
    return (residual >> 2) & 1, (residual >> 1) & 1, residual & 1


def residual_class(value: int) -> int:
    return (((value >> 16) & 1) << 2) | (((value >> 8) & 1) << 1) | (value & 1)


def face_adjacencies(points: set[tuple[int, int, int]]) -> int:
    return sum((x + 1, y, z) in points or (x, y + 1, z) in points or (x, y, z + 1) in points for x, y, z in points)


def edge_adjacencies(points: set[tuple[int, int, int]]) -> int:
    return sum(
        1
        for p in points
        for q in points
        if p < q and sum(abs(a - b) for a, b in zip(p, q)) == 2
    )


def connected_components(points: set[tuple[int, int, int]]) -> int:
    remaining = set(points)
    components = 0
    while remaining:
        components += 1
        todo = [remaining.pop()]
        while todo:
            point = todo.pop()
            x, y, z = point
            for neighbour in ((x + 1, y, z), (x - 1, y, z), (x, y + 1, z), (x, y - 1, z), (x, y, z + 1), (x, y, z - 1)):
                if neighbour in remaining:
                    remaining.remove(neighbour)
                    todo.append(neighbour)
    return components


def topology_fields(residuals: Iterable[int]) -> tuple[int, int, int, int, int]:
    values = sorted(set(int(value) for value in residuals))
    mask = sum(1 << value for value in values)
    points = {residual_xyz(value) for value in values}
    if not points:
        return mask, 0, 0, 0, 0
    return mask, len(points), connected_components(points), face_adjacencies(points), edge_adjacencies(points)


def boundary_class(target_x: int, target_y: int, width: int, height: int) -> int:
    return (
        int(target_x == 0)
        | (int(target_x == width - 1) << 1)
        | (int(target_y == 0) << 2)
        | (int(target_y == height - 1) << 3)
    )


def _known_local_values(
    pixels: list[int], width: int, height: int, target_x: int, target_y: int,
) -> list[tuple[int, int, int]]:
    """Return known local values around a target under raster causality.

    A pixel is known when it is in an earlier row or in the same row at an
    earlier column. The target itself and all later pixels are excluded.
    """
    values = []
    for dy in (-1, 0, 1):
        for dx in (-1, 0, 1):
            x, y = target_x + dx, target_y + dy
            if not (0 <= x < width and 0 <= y < height):
                continue
            if y < target_y or (y == target_y and x < target_x):
                values.append((x, y, pixels[y * width + x]))
    return values


def causal_shape_signature(
    pixels: list[int], width: int, height: int, target_x: int, target_y: int, direction: int,
) -> tuple[int, ...]:
    """Construct a leakage-safe exact shape signature for a target coordinate."""
    known = _known_local_values(pixels, width, height, target_x, target_y)
    residuals = [residual_class(value) for _x, _y, value in known]
    residual_mask, residual_cardinality, components, face_count, edge_count = topology_fields(residuals)

    source_x, source_y = (target_x - 1, target_y) if direction == RIGHT else (target_x, target_y - 1)
    if 0 <= source_x < width and 0 <= source_y < height:
        source_site = spatial.sparse_site_xyz(pixels[source_y * width + source_x])
    else:
        source_site = (0, 0, 0)

    occupancy_mask = 0
    for bit, (_x, _y, value) in enumerate(known):
        site = spatial.sparse_site_xyz(value)
        dx, dy, dz = site[0] - source_site[0], site[1] - source_site[1], site[2] - source_site[2]
        if -1 <= dx <= 1 and -1 <= dy <= 1 and -1 <= dz <= 1:
            position = ((dz + 1) * 9) + ((dy + 1) * 3) + (dx + 1)
            occupancy_mask |= 1 << position

    return (
        residual_mask,
        occupancy_mask,
        residual_cardinality,
        components,
        face_count,
        edge_count,
        int(direction),
        boundary_class(target_x, target_y, width, height),
    )


def edge_target(
    x: int, y: int, direction: int,
) -> tuple[int, int]:
    return (x + 1, y) if direction == RIGHT else (x, y + 1)


def edge_context(pixels: list[int], width: int, x: int, y: int, direction: int) -> int | None:
    if direction == RIGHT:
        return pixels[(y - 1) * width + x] if y > 0 else None
    return pixels[y * width + x - 1] if x > 0 else None


def build_shape_index(
    pixels: list[int], width: int, height: int, split_y: int,
) -> dict[str, object]:
    """Build causal counters from the training prefix."""
    counters = {
        'shape_source': defaultdict(Counter),
        'shape_source_context': defaultdict(Counter),
        'shape_residual': defaultdict(Counter),
    }
    shape_counts = Counter()
    training_edges = 0
    for y in range(split_y):
        for x in range(width):
            for direction in (RIGHT, DOWN):
                tx, ty = edge_target(x, y, direction)
                if not (0 <= tx < width and 0 <= ty < split_y):
                    continue
                source = pixels[y * width + x]
                target = pixels[ty * width + tx]
                context = edge_context(pixels, width, x, y, direction)
                signature = causal_shape_signature(pixels, width, height, tx, ty, direction)
                source_site = spatial.sparse_site_id(source)
                context_site = spatial.sparse_site_id(context) if context is not None else -1
                key1 = (signature, source_site, direction)
                key2 = (signature, source_site, context_site, direction)
                key3 = (signature, residual_class(source), direction)
                counters['shape_source'][key1][target] += 1
                counters['shape_source_context'][key2][target] += 1
                counters['shape_residual'][key3][target] += 1
                shape_counts[signature] += 1
                training_edges += 1
    return {
        'counters': counters,
        'shape_counts': shape_counts,
        'training_edges': training_edges,
        'signature_count': len(shape_counts),
    }


def shape_candidates(
    shape_index: dict[str, object], signature: tuple[int, ...], source: int,
    context: int | None, direction: int, max_candidates: int = DEFAULT_SHAPE_QUOTA,
) -> tuple[list[int], dict[str, object]]:
    source_site = spatial.sparse_site_id(source)
    context_site = spatial.sparse_site_id(context) if context is not None else -1
    counters = shape_index['counters']
    lookups = (
        counters['shape_source_context'].get((signature, source_site, context_site, direction), Counter()),
        counters['shape_source'].get((signature, source_site, direction), Counter()),
        counters['shape_residual'].get((signature, residual_class(source), direction), Counter()),
    )
    merged = Counter()
    for counter in lookups:
        merged.update(counter)
    ordered = sorted(merged, key=lambda value: (-merged[value], spatial.sparse_site_id(value), value))[:max_candidates]
    return ordered, {
        'shape_evidence_levels': sum(bool(counter) for counter in lookups),
        'shape_target_count': len(merged),
        'returned_candidates': len(ordered),
    }


def integrated_candidates(
    shape_index: dict[str, object], spatial_index: dict[str, object], signature: tuple[int, ...],
    source: int, context: int | None, direction: int, spatial_shell_budget: int = 6,
    shape_quota: int = DEFAULT_SHAPE_QUOTA, spatial_quota: int = DEFAULT_SPATIAL_QUOTA,
) -> tuple[list[int], dict[str, object]]:
    shape_values, shape_stats = shape_candidates(shape_index, signature, source, context, direction, shape_quota)
    spatial_values, spatial_stats = spatial.sparse_candidates(spatial_index, source, spatial_quota, spatial_shell_budget)
    result = []
    provenance = {}
    for family, values in (('shape', shape_values), ('sparse', spatial_values)):
        for value in values:
            provenance[value] = provenance.get(value, 0) | (1 if family == 'shape' else 2)
            if value not in result and len(result) < 256:
                result.append(value)
    return result, {
        'shape': shape_stats,
        'sparse': spatial_stats,
        'returned_candidates': len(result),
        'overlap': sum(mask == 3 for mask in provenance.values()),
        'shape_only': sum(mask == 1 for mask in provenance.values()),
        'sparse_only': sum(mask == 2 for mask in provenance.values()),
    }


def load_sample(source: Path, width: int = 256) -> tuple[int, int, list[int]]:
    with spatial.Image.open(source) as image:
        image = image.convert('RGB')
        height = round(image.height * width / image.width)
        image = image.resize((width, height), spatial.Image.Resampling.LANCZOS)
        raw = image.tobytes()
    return width, height, [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]


def _workload(source: Path, width: int, queries: int, shell_budget: int) -> tuple[dict[str, object], dict[str, object], list[tuple[int, tuple[int, ...], int | None, int]]]:
    sample_width, height, pixels = load_sample(source, width)
    palette = sorted(set(pixels))
    split_y = height // 2
    spatial_index = spatial.build_spatial_index(palette)
    shape_index = build_shape_index(pixels, sample_width, height, split_y)
    workload = []
    for i in range(queries):
        x = (i * 37) % sample_width
        y = split_y + ((i * 53) % max(1, height - split_y))
        source_value = pixels[(y - 1) * sample_width + x] if x == 0 else pixels[y * sample_width + x - 1]
        direction = DOWN if x == 0 else RIGHT
        tx, ty = (x, y) if x == 0 else (x, y)
        signature = causal_shape_signature(pixels, sample_width, height, tx, ty, direction)
        context = pixels[y * sample_width + x - 1] if direction == DOWN and x > 0 else None
        workload.append((source_value, signature, context, direction))
    return spatial_index, shape_index, workload


def benchmark(source: Path, width: int = 256, queries: int = 512, shell_budget: int = 6) -> dict[str, object]:
    spatial_index, shape_index, workload = _workload(source, width, queries, shell_budget)

    def time_call(fn):
        start = time.perf_counter()
        result = [fn(item) for item in workload]
        return time.perf_counter() - start, result

    sparse_seconds, sparse_results = time_call(lambda item: spatial.sparse_candidates(spatial_index, item[0], 256, shell_budget))
    shape_seconds, shape_results = time_call(lambda item: shape_candidates(shape_index, item[1], item[0], item[2], item[3]))
    spatial_index['query_cache'].clear()
    integrated_seconds, integrated_results = time_call(lambda item: integrated_candidates(shape_index, spatial_index, item[1], item[0], item[2], item[3], shell_budget))

    profiler = cProfile.Profile()
    spatial_index['query_cache'].clear()
    profiler.enable()
    for item in workload:
        spatial.sparse_candidates(spatial_index, item[0], 256, shell_budget)
    profiler.disable()
    profile_text = StringIO()
    pstats.Stats(profiler, stream=profile_text).strip_dirs().sort_stats('cumulative').print_stats(20)

    return {
        'format': 'C3R5-SHAPE-SPARSE-BENCHMARK-JSON',
        'source': str(source),
        'parameters': {'width': width, 'queries': queries, 'shell_budget': shell_budget, 'shape_quota': DEFAULT_SHAPE_QUOTA, 'spatial_quota': DEFAULT_SPATIAL_QUOTA},
        'index': {'palette': len(spatial_index['palette']), 'populated_cells': len(spatial_index['cells']), 'sparse_sites': len(spatial_index['site_entries']), 'shape_training_edges': shape_index['training_edges'], 'shape_signatures': shape_index['signature_count']},
        'timings_seconds': {'sparse_only': sparse_seconds, 'shape_only': shape_seconds, 'shape_plus_sparse': integrated_seconds},
        'per_query_ms': {key: value * 1000 / queries for key, value in {'sparse_only': sparse_seconds, 'shape_only': shape_seconds, 'shape_plus_sparse': integrated_seconds}.items()},
        'candidate_counts': {'sparse_mean': statistics.mean(len(result[0]) for result in sparse_results), 'shape_mean': statistics.mean(len(result[0]) for result in shape_results), 'integrated_mean': statistics.mean(len(result[0]) for result in integrated_results)},
        'query_stats': dict(spatial_index['query_stats']),
        'sparse_profile_cumulative_top20': profile_text.getvalue(),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path('/home/ubuntu/tct_color_codec/masai_mara_landscape.jpg'))
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--queries', type=int, default=512)
    parser.add_argument('--shell-budget', type=int, default=6)
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_shape_sparse_benchmark.json'))
    args = parser.parse_args()
    result = benchmark(args.source, args.width, args.queries, args.shell_budget)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({'index': result['index'], 'timings_seconds': result['timings_seconds'], 'per_query_ms': result['per_query_ms'], 'output': str(args.output)}, indent=2))


if __name__ == '__main__':
    main()
