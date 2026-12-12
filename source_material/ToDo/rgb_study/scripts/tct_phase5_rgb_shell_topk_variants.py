#!/usr/bin/env python3
"""Experimental RGB query variants for Phase 5.

Variant 1 caches populated RGB shell contents but keeps the reference set
 gather and full sort. Variant 2 keeps reference shell traversal and gathering
but uses exact bounded top-K selection. The validated RGB module is unchanged.
"""
from __future__ import annotations

import heapq
from array import array
from collections import OrderedDict

import tct_phase5_rgb_bins as reference

MAX_CANDIDATES = reference.MAX_CANDIDATES
RGB_BIN_COUNT = reference.RGB_BIN_COUNT
RGB_BIN_WIDTH = reference.RGB_BIN_WIDTH
_REFERENCE_QUERY = reference.rgb_bin_candidates

VARIANT_SHELL_CACHE = 'variant1_shell_cache'
VARIANT_BOUNDED_TOPK = 'variant2_bounded_topk'
VARIANT_BOUNDED_SHELL_CACHE = 'variant1_bounded_shell_cache'
VARIANT_PRECOMPUTED_TUPLES = 'variant3_precomputed_rgb_tuples'
VARIANT_BOUNDED_SHELL_TUPLES = 'variant4_bounded_shell_cache_precomputed_tuples'


def _distance_key(source_rgb: tuple[int, int, int], value: int) -> tuple[int, int]:
    r, g, b = reference.rgb_tuple(value)
    sr, sg, sb = source_rgb
    return ((r - sr) ** 2 + (g - sg) ** 2 + (b - sb) ** 2, value)


def _distance_key_cached(
    source_rgb: tuple[int, int, int], value: int, tuple_cache: dict[int, tuple[int, int, int]],
) -> tuple[int, int]:
    r, g, b = tuple_cache[value]
    sr, sg, sb = source_rgb
    return ((r - sr) ** 2 + (g - sg) ** 2 + (b - sb) ** 2, value)


def _ensure_variant_state(index: dict[str, object]) -> None:
    index.setdefault('rgb_shell_cache', {})
    stats = index.setdefault('rgb_variant_stats', {})
    stats.setdefault('shell_requests', 0)
    stats.setdefault('shell_cache_hits', 0)
    stats.setdefault('shell_cache_entries', 0)
    stats.setdefault('shell_values_materialized', 0)
    stats.setdefault('bounded_selection_calls', 0)
    stats.setdefault('bounded_selection_input_values', 0)
    stats.setdefault('full_sort_calls', 0)
    stats.setdefault('full_sort_input_values', 0)
    stats.setdefault('key_evaluations', 0)
    stats.setdefault('shell_cache_evictions', 0)
    stats.setdefault('shell_cache_capacity', None)
    stats.setdefault('tuple_cache_entries', 0)
    stats.setdefault('shell_value_length_histogram', {})
    stats.setdefault('shell_cache_hit_length_histogram', {})
    stats.setdefault('shell_cache_reuse_requests', 0)
    stats.setdefault('shell_cache_misses', 0)
    stats.setdefault('shell_cache_admitted', 0)
    stats.setdefault('shell_cache_probationary', 0)
    stats.setdefault('shell_cache_rejected_max_values', 0)


def _payload_value_count(storage: str, shell_values: object) -> int:
    if storage == 'bin_refs':
        return sum(len(group) for group in shell_values)
    if storage == 'bytes_u32':
        return len(shell_values) // 4
    return len(shell_values)


def _record_length(histogram: dict[str, int], value_count: int) -> None:
    key = str(value_count)
    histogram[key] = histogram.get(key, 0) + 1


def build_variant_state(
    index: dict[str, object], shell_cache_capacity: int | None = None,
    precompute_rgb_tuples: bool = False, shell_cache_storage: str = 'tuple',
    shell_cache_max_values: int | None = None, shell_cache_admission: str = 'first_use',
) -> dict[str, object]:
    """Attach isolated experiment caches and counters to a RGB index."""
    if shell_cache_capacity is not None and shell_cache_capacity <= 0:
        raise ValueError('shell_cache_capacity must be positive or None')
    if shell_cache_storage not in ('tuple', 'array_u32', 'bytes_u32', 'bin_refs', 'palette_indices'):
        raise ValueError("shell_cache_storage must be 'tuple', 'array_u32', 'bytes_u32', 'bin_refs', or 'palette_indices'")
    if shell_cache_max_values is not None and shell_cache_max_values <= 0:
        raise ValueError('shell_cache_max_values must be positive or None')
    if shell_cache_admission not in ('first_use', 'second_use'):
        raise ValueError("shell_cache_admission must be 'first_use' or 'second_use'")
    index['rgb_shell_cache'] = OrderedDict()
    index['rgb_shell_cache_capacity'] = shell_cache_capacity
    index['rgb_shell_cache_storage'] = shell_cache_storage
    index['rgb_shell_cache_max_values'] = shell_cache_max_values
    index['rgb_shell_cache_admission'] = shell_cache_admission
    index['rgb_shell_seen_keys'] = set()
    index['rgb_palette_values'] = tuple(index['palette'])
    index['rgb_palette_indices'] = {value: position for position, value in enumerate(index['rgb_palette_values'])}
    index['rgb_tuple_cache'] = {
        value: reference.rgb_tuple(value) for value in index['palette']
    } if precompute_rgb_tuples else {}
    index['rgb_variant_stats'] = {
        'shell_requests': 0,
        'shell_cache_hits': 0,
        'shell_cache_entries': 0,
        'shell_values_materialized': 0,
        'bounded_selection_calls': 0,
        'bounded_selection_input_values': 0,
        'full_sort_calls': 0,
        'full_sort_input_values': 0,
        'key_evaluations': 0,
        'shell_cache_evictions': 0,
        'shell_cache_capacity': shell_cache_capacity,
        'tuple_cache_entries': len(index['rgb_tuple_cache']),
        'shell_cache_storage': shell_cache_storage,
        'shell_cache_max_values': shell_cache_max_values,
        'shell_cache_admission': shell_cache_admission,
        'shell_cache_seen_keys': 0,
        'shell_value_length_histogram': {},
        'shell_cache_hit_length_histogram': {},
        'shell_cache_reuse_requests': 0,
        'shell_cache_misses': 0,
        'shell_cache_admitted': 0,
        'shell_cache_probationary': 0,
        'shell_cache_rejected_max_values': 0,
    }
    return index


def _shell_values(index: dict[str, object], center: tuple[int, int, int], radius: int) -> tuple[tuple[int, ...], int]:
    """Return values and populated-bin count for one RGB Chebyshev shell."""
    _ensure_variant_state(index)
    cache = index['rgb_shell_cache']
    stats = index['rgb_variant_stats']
    key = (center, radius)
    stats['shell_requests'] += 1
    if key in cache:
        stats['shell_cache_hits'] += 1
        cache.move_to_end(key)
        shell_values, populated = cache[key]
        value_count = _payload_value_count(index.get('rgb_shell_cache_storage', 'tuple'), shell_values)
        stats['shell_cache_reuse_requests'] += 1
        _record_length(stats['shell_value_length_histogram'], value_count)
        _record_length(stats['shell_cache_hit_length_histogram'], value_count)
        return shell_values, populated

    stats['shell_cache_misses'] += 1
    bins = index['rgb_bins']
    values: list[int] = []
    bin_refs: list[list[int]] = []
    populated = 0
    for bx in range(max(0, center[0] - radius), min(RGB_BIN_COUNT - 1, center[0] + radius) + 1):
        for by in range(max(0, center[1] - radius), min(RGB_BIN_COUNT - 1, center[1] + radius) + 1):
            for bz in range(max(0, center[2] - radius), min(RGB_BIN_COUNT - 1, center[2] + radius) + 1):
                if max(abs(bx - center[0]), abs(by - center[1]), abs(bz - center[2])) != radius:
                    continue
                cell_values = bins.get((bx, by, bz))
                if cell_values:
                    populated += 1
                    if index.get('rgb_shell_cache_storage', 'tuple') == 'bin_refs':
                        bin_refs.append(cell_values)
                    else:
                        values.extend(cell_values)
    storage = index.get('rgb_shell_cache_storage', 'tuple')
    if storage == 'bin_refs':
        shell_values = tuple(bin_refs)
    elif storage == 'palette_indices':
        palette_indices = index['rgb_palette_indices']
        shell_values = array('I', (palette_indices[value] for value in values))
    elif storage == 'array_u32':
        shell_values = array('I', values)
    elif storage == 'bytes_u32':
        shell_values = array('I', values).tobytes()
    else:
        shell_values = tuple(values)
    result = (shell_values, populated)
    materialized_values = sum(len(group) for group in bin_refs) if storage == 'bin_refs' else len(values)
    _record_length(stats['shell_value_length_histogram'], materialized_values)
    capacity = index.get('rgb_shell_cache_capacity')
    max_values = index.get('rgb_shell_cache_max_values')
    if max_values is not None and materialized_values > int(max_values):
        stats['shell_cache_rejected_max_values'] += 1
        stats['shell_values_not_admitted'] = stats.get('shell_values_not_admitted', 0) + 1
        stats['shell_values_not_admitted_total'] = stats.get('shell_values_not_admitted_total', 0) + materialized_values
        return result
    admission = index.get('rgb_shell_cache_admission', 'first_use')
    if admission == 'second_use' and key not in index['rgb_shell_seen_keys']:
        stats['shell_cache_probationary'] += 1
        index['rgb_shell_seen_keys'].add(key)
        stats['shell_cache_seen_keys'] = len(index['rgb_shell_seen_keys'])
        return result
    if admission == 'second_use':
        index['rgb_shell_seen_keys'].discard(key)
        stats['shell_cache_seen_keys'] = len(index['rgb_shell_seen_keys'])
    if capacity is not None and len(cache) >= int(capacity):
        cache.popitem(last=False)
        stats['shell_cache_evictions'] += 1
    cache[key] = result
    stats['shell_cache_entries'] = len(cache)
    stats['shell_values_materialized'] += materialized_values
    stats['shell_cache_admitted'] += 1
    return result


def _record_sort(index: dict[str, object], gathered: set[int], source_rgb: tuple[int, int, int], use_tuple_cache: bool = False) -> list[int]:
    stats = index['rgb_variant_stats']
    stats['full_sort_calls'] += 1
    stats['full_sort_input_values'] += len(gathered)
    stats['key_evaluations'] += len(gathered)
    tuple_cache = index['rgb_tuple_cache'] if use_tuple_cache else None
    key_fn = (lambda value: _distance_key_cached(source_rgb, value, tuple_cache)) if tuple_cache else (lambda value: _distance_key(source_rgb, value))
    return sorted(gathered, key=key_fn)


def _record_topk(index: dict[str, object], gathered: set[int], source_rgb: tuple[int, int, int], use_tuple_cache: bool = False) -> list[int]:
    stats = index['rgb_variant_stats']
    stats['bounded_selection_calls'] += 1
    stats['bounded_selection_input_values'] += len(gathered)
    stats['key_evaluations'] += len(gathered)
    tuple_cache = index['rgb_tuple_cache'] if use_tuple_cache else None
    key_fn = (lambda value: _distance_key_cached(source_rgb, value, tuple_cache)) if tuple_cache else (lambda value: _distance_key(source_rgb, value))
    return heapq.nsmallest(MAX_CANDIDATES, gathered, key=key_fn)


def _query(
    index: dict[str, object], source: int, use_shell_cache: bool,
    use_bounded_topk: bool, use_tuple_cache: bool = False,
) -> list[int]:
    _ensure_variant_state(index)
    cache = index['rgb_query_cache']
    if source in cache:
        return cache[source]

    source_rgb = reference.rgb_tuple(source)
    center = reference.rgb_bin_id(source)
    gathered: set[int] = set()
    maximum_radius = max(max(center), max(RGB_BIN_COUNT - 1 - axis for axis in center))
    stats = index['rgb_query_stats']
    stats['queries'] += 1

    for radius in range(maximum_radius + 1):
        if use_shell_cache:
            shell_values, populated = _shell_values(index, center, radius)
            if index.get('rgb_shell_cache_storage') == 'bin_refs':
                for cell_values in shell_values:
                    gathered.update(cell_values)
            elif index.get('rgb_shell_cache_storage') == 'palette_indices':
                palette_values = index['rgb_palette_values']
                gathered.update(palette_values[position] for position in shell_values)
            elif isinstance(shell_values, bytes):
                gathered.update(memoryview(shell_values).cast('I'))
            else:
                gathered.update(shell_values)
            if populated:
                stats['populated_bins_visited'] += populated
        else:
            bins = index['rgb_bins']
            for bx in range(max(0, center[0] - radius), min(RGB_BIN_COUNT - 1, center[0] + radius) + 1):
                for by in range(max(0, center[1] - radius), min(RGB_BIN_COUNT - 1, center[1] + radius) + 1):
                    for bz in range(max(0, center[2] - radius), min(RGB_BIN_COUNT - 1, center[2] + radius) + 1):
                        if max(abs(bx - center[0]), abs(by - center[1]), abs(bz - center[2])) != radius:
                            continue
                        values = bins.get((bx, by, bz))
                        if values:
                            gathered.update(values)
                            stats['populated_bins_visited'] += 1

        if len(gathered) >= MAX_CANDIDATES:
            ordered = _record_topk(index, gathered, source_rgb, use_tuple_cache) if use_bounded_topk else _record_sort(index, gathered, source_rgb, use_tuple_cache)
            kth_distance = _distance_key_cached(source_rgb, ordered[MAX_CANDIDATES - 1], index['rgb_tuple_cache'])[0] if use_tuple_cache else _distance_key(source_rgb, ordered[MAX_CANDIDATES - 1])[0]
            remaining_bound = reference.unvisited_rgb_lower_bound(source_rgb, center, radius)
            if remaining_bound is None or remaining_bound > kth_distance:
                stats['certified_queries'] += 1
                stats['max_shell_radius'] = max(stats['max_shell_radius'], radius)
                result = ordered[:MAX_CANDIDATES]
                cache[source] = result
                return result

    ordered = _record_topk(index, gathered, source_rgb, use_tuple_cache) if use_bounded_topk else _record_sort(index, gathered, source_rgb, use_tuple_cache)
    stats['max_shell_radius'] = max(stats['max_shell_radius'], maximum_radius)
    result = ordered[:MAX_CANDIDATES]
    cache[source] = result
    return result


def shell_cache_candidates(index: dict[str, object], source: int) -> list[int]:
    """Variant 1: shell-content cache, reference set gathering and full sort."""
    return _query(index, source, use_shell_cache=True, use_bounded_topk=False)


def bounded_topk_candidates(index: dict[str, object], source: int) -> list[int]:
    """Variant 2: reference gathering and exact bounded top-K selection."""
    return _query(index, source, use_shell_cache=False, use_bounded_topk=True)


def bounded_shell_cache_candidates(index: dict[str, object], source: int) -> list[int]:
    """Variant 1 with a deterministic FIFO/LRU shell-cache capacity."""
    return _query(index, source, use_shell_cache=True, use_bounded_topk=False)


def precomputed_tuple_candidates(index: dict[str, object], source: int) -> list[int]:
    """Separate tuple-precomputation variant with reference full sorting."""
    return _query(index, source, use_shell_cache=False, use_bounded_topk=False, use_tuple_cache=True)


def bounded_shell_tuple_candidates(index: dict[str, object], source: int) -> list[int]:
    """Winning bounded-shell configuration plus precomputed RGB tuples."""
    return _query(index, source, use_shell_cache=True, use_bounded_topk=False, use_tuple_cache=True)


def reference_candidates(index: dict[str, object], source: int) -> list[int]:
    """Reference query wrapper for uniform harness dispatch."""
    return _REFERENCE_QUERY(index, source)


def prepare_index(
    index: dict[str, object], shell_cache_capacity: int | None = None,
    precompute_rgb_tuples: bool = False, shell_cache_storage: str = 'tuple',
    shell_cache_max_values: int | None = None, shell_cache_admission: str = 'first_use',
) -> dict[str, object]:
    """Clear query and variant caches before a fresh variant run."""
    index['rgb_query_cache'] = {}
    index['rgb_query_stats'] = {
        'queries': 0,
        'certified_queries': 0,
        'populated_bins_visited': 0,
        'max_shell_radius': 0,
    }
    return build_variant_state(index, shell_cache_capacity, precompute_rgb_tuples, shell_cache_storage, shell_cache_max_values, shell_cache_admission)


def variant_metadata(name: str) -> dict[str, str]:
    if name == VARIANT_SHELL_CACHE:
        return {
            'variant': name,
            'shell_cache': 'enabled, keyed by (center_bin,radius)',
            'selection': 'full sort by (squared_rgb_distance,packed_value)',
        }
    if name == VARIANT_BOUNDED_TOPK:
        return {
            'variant': name,
            'shell_cache': 'disabled',
            'selection': 'heapq.nsmallest(256) by (squared_rgb_distance,packed_value)',
        }
    if name == VARIANT_BOUNDED_SHELL_CACHE:
        return {
            'variant': name,
            'shell_cache': 'deterministic LRU, capacity supplied by benchmark',
            'selection': 'full sort by (squared_rgb_distance,packed_value)',
        }
    if name == VARIANT_PRECOMPUTED_TUPLES:
        return {
            'variant': name,
            'shell_cache': 'disabled',
            'selection': 'full sort with precomputed RGB tuples',
        }
    if name == VARIANT_BOUNDED_SHELL_TUPLES:
        return {
            'variant': name,
            'shell_cache': 'deterministic LRU, capacity supplied by benchmark',
            'selection': 'full sort with precomputed RGB tuples',
        }
    raise ValueError(name)
