#!/usr/bin/env python3
"""Phase 5.2 sparse-position index prototype.

This module is deliberately separate from the validated RGB-bin pipeline. It
indexes the exact 128^3 sparse RGB sites using width-4 spatial cells and
retrieves atlas colours by deterministic Chebyshev shell expansion.

The bounded query is a candidate heuristic. An exhaustive query over all
populated cells is also available and provides the independent correctness
oracle for the bounded implementation.
"""
from __future__ import annotations

import argparse
import json
from collections import defaultdict
from pathlib import Path
from typing import Iterable

from PIL import Image

SPARSE_AXIS = 128
SPATIAL_CELL_WIDTH = 4
SPATIAL_CELL_AXIS = SPARSE_AXIS // SPATIAL_CELL_WIDTH
DEFAULT_K = 256


def rgb_tuple(value: int) -> tuple[int, int, int]:
    return ((value >> 16) & 255, (value >> 8) & 255, value & 255)


def sparse_site_xyz(value: int) -> tuple[int, int, int]:
    r, g, b = rgb_tuple(value)
    return r // 2, g // 2, b // 2


def sparse_site_id(value: int) -> int:
    x, y, z = sparse_site_xyz(value)
    return (x << 14) | (y << 7) | z


def site_id_xyz(site_id: int) -> tuple[int, int, int]:
    return site_id >> 14, (site_id >> 7) & 127, site_id & 127


def residual_class(value: int) -> int:
    return (((value >> 16) & 1) << 2) | (((value >> 8) & 1) << 1) | (value & 1)


def spatial_cell(site: tuple[int, int, int], width: int = SPATIAL_CELL_WIDTH) -> tuple[int, int, int]:
    return site[0] // width, site[1] // width, site[2] // width


def chebyshev_distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    return max(abs(a[0] - b[0]), abs(a[1] - b[1]), abs(a[2] - b[2]))


def manhattan_distance(a: tuple[int, int, int], b: tuple[int, int, int]) -> int:
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def shell_offsets(radius: int) -> tuple[tuple[int, int, int], ...]:
    """Return one deterministic Chebyshev shell, including radius zero."""
    if radius < 0:
        raise ValueError('radius must be non-negative')
    offsets = []
    for dx in range(-radius, radius + 1):
        for dy in range(-radius, radius + 1):
            for dz in range(-radius, radius + 1):
                if max(abs(dx), abs(dy), abs(dz)) == radius:
                    offsets.append((dx, dy, dz))
    return tuple(offsets)


def build_shell_table(max_radius: int = SPATIAL_CELL_AXIS - 1) -> dict[int, tuple[tuple[int, int, int], ...]]:
    return {radius: shell_offsets(radius) for radius in range(max_radius + 1)}


def _entry_sort_key(entry: tuple[int, int, int]) -> tuple[int, int, int]:
    site_id, value, _residual = entry
    return site_id, value, _residual


def build_spatial_index(
    palette: Iterable[int],
    cell_width: int = SPATIAL_CELL_WIDTH,
) -> dict[str, object]:
    """Build an immutable sparse-position index from an RGB palette."""
    palette_sorted = sorted(set(int(value) for value in palette))
    if not palette_sorted:
        raise ValueError('palette must not be empty')
    if cell_width <= 0 or SPARSE_AXIS % cell_width:
        raise ValueError('cell_width must divide the 128-site axis')

    cells: dict[tuple[int, int, int], list[tuple[int, int, int]]] = defaultdict(list)
    site_entries: dict[int, list[tuple[int, int, int]]] = defaultdict(list)
    for value in palette_sorted:
        site = sparse_site_xyz(value)
        site_id = (site[0] << 14) | (site[1] << 7) | site[2]
        entry = (site_id, value, residual_class(value))
        cells[spatial_cell(site, cell_width)].append(entry)
        site_entries[site_id].append(entry)

    frozen_cells = {
        cell: tuple(sorted(entries, key=_entry_sort_key))
        for cell, entries in sorted(cells.items())
    }
    for site_id in site_entries:
        site_entries[site_id].sort(key=_entry_sort_key)

    return {
        'cell_width': cell_width,
        'cell_axis': SPARSE_AXIS // cell_width,
        'cells': frozen_cells,
        'palette': tuple(palette_sorted),
        'palette_set': frozenset(palette_sorted),
        'site_entries': {site_id: tuple(entries) for site_id, entries in sorted(site_entries.items())},
        'shell_table': build_shell_table(SPARSE_AXIS // cell_width - 1),
        'query_cache': {},
        'query_stats': {
            'queries': 0,
            'cache_hits': 0,
            'populated_cells_visited': 0,
            'candidate_entries_seen': 0,
            'bounded_queries': 0,
            'exhaustive_queries': 0,
            'maximum_shell_radius': 0,
        },
    }


def _max_cell_radius(center: tuple[int, int, int], cell_axis: int) -> int:
    return max(max(center), max(cell_axis - 1 - axis for axis in center))


def _candidate_key(source_site: tuple[int, int, int], entry: tuple[int, int, int]) -> tuple[int, int, int, int]:
    site_id, value, _residual = entry
    target_site = site_id_xyz(site_id)
    return (
        manhattan_distance(source_site, target_site),
        chebyshev_distance(source_site, target_site),
        site_id,
        value,
    )


def sparse_candidates(
    index: dict[str, object],
    source: int,
    max_candidates: int = DEFAULT_K,
    max_shell_radius: int | None = None,
) -> tuple[list[int], dict[str, object]]:
    """Retrieve spatial candidates by deterministic Chebyshev cell shells.

    If ``max_shell_radius`` is supplied, the result is a bounded heuristic and
    ``certified`` is false unless the budget reaches the complete cell cube.
    With no budget, every populated cell is visited and the result is an exact
    top-K result under the spatial ordering.
    """
    if max_candidates <= 0:
        raise ValueError('max_candidates must be positive')
    source_site = sparse_site_xyz(source)
    center = spatial_cell(source_site, int(index['cell_width']))
    cell_axis = int(index['cell_axis'])
    maximum_radius = _max_cell_radius(center, cell_axis)
    budget = maximum_radius if max_shell_radius is None else min(max(0, max_shell_radius), maximum_radius)
    cache_key = (int(source), int(max_candidates), int(budget))
    cache = index['query_cache']
    if cache_key in cache:
        index['query_stats']['cache_hits'] += 1
        cached_candidates, cached_stats = cache[cache_key]
        return list(cached_candidates), dict(cached_stats)

    cells = index['cells']
    shell_table = index['shell_table']
    gathered: dict[int, tuple[int, int, int]] = {}
    visited_cells = 0
    entries_seen = 0
    for radius in range(budget + 1):
        for dx, dy, dz in shell_table[radius]:
            cell = (center[0] + dx, center[1] + dy, center[2] + dz)
            if not (0 <= cell[0] < cell_axis and 0 <= cell[1] < cell_axis and 0 <= cell[2] < cell_axis):
                continue
            entries = cells.get(cell)
            if not entries:
                continue
            visited_cells += 1
            entries_seen += len(entries)
            for entry in entries:
                gathered[entry[1]] = entry

    ordered_entries = sorted(gathered.values(), key=lambda entry: _candidate_key(source_site, entry))
    result = [entry[1] for entry in ordered_entries[:max_candidates]]
    certified = budget == maximum_radius
    stats = {
        'source': int(source),
        'source_site': source_site,
        'center_cell': center,
        'shell_radius': budget,
        'maximum_radius': maximum_radius,
        'populated_cells_visited': visited_cells,
        'candidate_entries_seen': entries_seen,
        'unique_candidates': len(gathered),
        'returned_candidates': len(result),
        'certified': certified,
    }
    index['query_stats']['queries'] += 1
    index['query_stats']['populated_cells_visited'] += visited_cells
    index['query_stats']['candidate_entries_seen'] += entries_seen
    index['query_stats']['maximum_shell_radius'] = max(index['query_stats']['maximum_shell_radius'], budget)
    index['query_stats']['exhaustive_queries' if certified else 'bounded_queries'] += 1
    cache[cache_key] = (tuple(result), dict(stats))
    return result, stats


def brute_force_spatial_candidates(
    palette: Iterable[int],
    source: int,
    max_candidates: int = DEFAULT_K,
) -> list[int]:
    source_site = sparse_site_xyz(source)
    entries = []
    for value in sorted(set(int(value) for value in palette)):
        site_id = sparse_site_id(value)
        entries.append((site_id, value, residual_class(value)))
    entries.sort(key=lambda entry: _candidate_key(source_site, entry))
    return [entry[1] for entry in entries[:max_candidates]]


def load_palette(source: Path, width: int = 256) -> tuple[int, int, list[int]]:
    with Image.open(source) as image:
        image = image.convert('RGB')
        height = round(image.height * width / image.width)
        image = image.resize((width, height), Image.Resampling.LANCZOS)
        raw = image.tobytes()
    pixels = [int.from_bytes(raw[i:i + 3], 'big') for i in range(0, len(raw), 3)]
    return width, height, pixels


def pilot(source: Path, width: int = 256, sample_count: int = 32, shell_budget: int = 6) -> dict[str, object]:
    sample_width, sample_height, pixels = load_palette(source, width)
    palette = sorted(set(pixels))
    index = build_spatial_index(palette)
    sources = [palette[(i * 7919) % len(palette)] for i in range(min(sample_count, len(palette)))]
    bounded = []
    exhaustive = []
    for value in sources:
        bounded_result, bounded_stats = sparse_candidates(index, value, max_shell_radius=shell_budget)
        exact_result, exact_stats = sparse_candidates(index, value, max_shell_radius=None)
        oracle = brute_force_spatial_candidates(palette, value)
        bounded.append({'source': value, 'stats': bounded_stats, 'candidate_count': len(bounded_result)})
        exhaustive.append({'source': value, 'stats': exact_stats, 'matches_oracle': exact_result == oracle})
    return {
        'format': 'C3R5-SPARSE-POSITION-PILOT-JSON',
        'source': str(source),
        'sample': {'width': sample_width, 'height': sample_height, 'pixels': len(pixels), 'palette': len(palette)},
        'parameters': {'cell_width': SPATIAL_CELL_WIDTH, 'shell_budget': shell_budget, 'max_candidates': DEFAULT_K},
        'index': {'populated_cells': len(index['cells']), 'indexed_palette': len(index['palette']), 'indexed_sites': len(index['site_entries'])},
        'bounded_queries': bounded,
        'exhaustive_queries': exhaustive,
        'all_exhaustive_match_oracle': all(row['matches_oracle'] for row in exhaustive),
        'query_stats': dict(index['query_stats']),
    }


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument('--source', type=Path, default=Path('/home/ubuntu/tct_color_codec/masai_mara_landscape.jpg'))
    parser.add_argument('--width', type=int, default=256)
    parser.add_argument('--sample-count', type=int, default=32)
    parser.add_argument('--shell-budget', type=int, default=6)
    parser.add_argument('--output', type=Path, default=Path('/home/ubuntu/tct_color_codec/phase5_sparse_index_pilot.json'))
    args = parser.parse_args()
    result = pilot(args.source, args.width, args.sample_count, args.shell_budget)
    args.output.write_text(json.dumps(result, indent=2) + '\n')
    print(json.dumps({
        'palette': result['sample']['palette'],
        'populated_cells': result['index']['populated_cells'],
        'all_exhaustive_match_oracle': result['all_exhaustive_match_oracle'],
        'output': str(args.output),
    }, indent=2))


if __name__ == '__main__':
    main()
