#!/usr/bin/env python3
"""Optimized sparse-position retrieval candidate.

The public ordering is identical to tct_phase5_sparse_index.py. The changes
are implementation-only: target site coordinates are stored in each entry,
populated shell contents are cached by source cell and shell budget, final
results are cached by source sparse site, and heapq.nsmallest avoids sorting
all gathered entries when only K candidates are required.
"""
from __future__ import annotations

import heapq
from collections import defaultdict
from typing import Iterable

import tct_phase5_sparse_index as baseline

SPARSE_AXIS = baseline.SPARSE_AXIS
SPATIAL_CELL_WIDTH = baseline.SPATIAL_CELL_WIDTH
DEFAULT_K = baseline.DEFAULT_K


def build_optimized_index(palette: Iterable[int], cell_width: int = SPATIAL_CELL_WIDTH) -> dict[str, object]:
    if cell_width <= 0 or SPARSE_AXIS % cell_width:
        raise ValueError('cell_width must divide the 128-site axis')
    palette_sorted = sorted(set(int(value) for value in palette))
    if not palette_sorted:
        raise ValueError('palette must not be empty')
    cells = defaultdict(list)
    site_entries = defaultdict(list)
    for value in palette_sorted:
        x, y, z = baseline.sparse_site_xyz(value)
        site_id = (x << 14) | (y << 7) | z
        # x,y,z are stored to avoid site_id unpacking inside every key call.
        entry = (x, y, z, site_id, value, baseline.residual_class(value))
        cells[(x // cell_width, y // cell_width, z // cell_width)].append(entry)
        site_entries[site_id].append(entry)
    frozen_cells = {cell: tuple(sorted(entries, key=lambda row: (row[3], row[4], row[5]))) for cell, entries in sorted(cells.items())}
    shell_table = baseline.build_shell_table(SPARSE_AXIS // cell_width - 1)
    return {
        'cell_width': cell_width,
        'cell_axis': SPARSE_AXIS // cell_width,
        'cells': frozen_cells,
        'palette': tuple(palette_sorted),
        'palette_set': frozenset(palette_sorted),
        'site_entries': {site_id: tuple(entries) for site_id, entries in sorted(site_entries.items())},
        'shell_table': shell_table,
        'cell_shell_cache': {},
        'query_cache': {},
        'query_stats': {
            'queries': 0,
            'cache_hits': 0,
            'cell_shell_cache_hits': 0,
            'populated_cells_visited': 0,
            'candidate_entries_seen': 0,
            'bounded_queries': 0,
            'exhaustive_queries': 0,
            'maximum_shell_radius': 0,
        },
    }


def _max_cell_radius(center: tuple[int, int, int], cell_axis: int) -> int:
    return max(max(center), max(cell_axis - 1 - axis for axis in center))


def _shell_entries(index: dict[str, object], center: tuple[int, int, int], budget: int) -> tuple[tuple[tuple[int, int, int, int, int, int], ...], dict[str, int]]:
    key = (center, budget)
    cache = index['cell_shell_cache']
    if key in cache:
        index['query_stats']['cell_shell_cache_hits'] += 1
        return cache[key]
    cells = index['cells']
    shell_table = index['shell_table']
    cell_axis = int(index['cell_axis'])
    entries = []
    visited = 0
    for radius in range(budget + 1):
        for dx, dy, dz in shell_table[radius]:
            cell = (center[0] + dx, center[1] + dy, center[2] + dz)
            if not (0 <= cell[0] < cell_axis and 0 <= cell[1] < cell_axis and 0 <= cell[2] < cell_axis):
                continue
            cell_entries = cells.get(cell)
            if cell_entries:
                visited += 1
                entries.extend(cell_entries)
    value = (tuple(entries), {'populated_cells_visited': visited, 'candidate_entries_seen': len(entries)})
    cache[key] = value
    return value


def _entry_key(source_site: tuple[int, int, int], entry: tuple[int, int, int, int, int, int]) -> tuple[int, int, int, int]:
    sx, sy, sz = source_site
    x, y, z, site_id, value, _residual = entry
    dx, dy, dz = sx - x, sy - y, sz - z
    return abs(dx) + abs(dy) + abs(dz), max(abs(dx), abs(dy), abs(dz)), site_id, value


def optimized_sparse_candidates(index: dict[str, object], source: int, max_candidates: int = DEFAULT_K, max_shell_radius: int | None = None) -> tuple[list[int], dict[str, object]]:
    if max_candidates <= 0:
        raise ValueError('max_candidates must be positive')
    source_site = baseline.sparse_site_xyz(source)
    center = baseline.spatial_cell(source_site, int(index['cell_width']))
    maximum_radius = _max_cell_radius(center, int(index['cell_axis']))
    budget = maximum_radius if max_shell_radius is None else min(max(0, max_shell_radius), maximum_radius)
    # Spatial ordering depends on source sparse site, not RGB residual bits.
    cache_key = (source_site, int(max_candidates), int(budget))
    if cache_key in index['query_cache']:
        index['query_stats']['cache_hits'] += 1
        candidates, stats = index['query_cache'][cache_key]
        return list(candidates), dict(stats)
    entries, shell_stats = _shell_entries(index, center, budget)
    # Entries are unique by packed RGB because the input palette is unique.
    selected = heapq.nsmallest(max_candidates, entries, key=lambda entry: _entry_key(source_site, entry))
    result = [entry[4] for entry in selected]
    certified = budget == maximum_radius
    stats = {
        'source': int(source),
        'source_site': source_site,
        'center_cell': center,
        'shell_radius': budget,
        'maximum_radius': maximum_radius,
        'populated_cells_visited': shell_stats['populated_cells_visited'],
        'candidate_entries_seen': shell_stats['candidate_entries_seen'],
        'unique_candidates': len(entries),
        'returned_candidates': len(result),
        'certified': certified,
    }
    index['query_stats']['queries'] += 1
    index['query_stats']['populated_cells_visited'] += shell_stats['populated_cells_visited']
    index['query_stats']['candidate_entries_seen'] += shell_stats['candidate_entries_seen']
    index['query_stats']['maximum_shell_radius'] = max(index['query_stats']['maximum_shell_radius'], budget)
    index['query_stats']['exhaustive_queries' if certified else 'bounded_queries'] += 1
    index['query_cache'][cache_key] = (tuple(result), dict(stats))
    return result, stats
