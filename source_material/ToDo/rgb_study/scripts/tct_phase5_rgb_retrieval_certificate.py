#!/usr/bin/env python3
"""Conservative certificates for exact RGB-bin candidate frontiers.

This module is an audit layer. It independently traverses the populated RGB
bins in Chebyshev shells, reproduces the existing exact candidate ordering, and
reports whether the observed frontier is certified, exhaustive, or unresolved.
It does not alter the production RGB query function or cache.
"""
from __future__ import annotations

from collections import defaultdict
from hashlib import sha256
import json

import tct_phase5_rgb_bins as rgb

CERTIFIED_COMPLETE = "certified_complete"
CERTIFIED_TIE_COMPLETE = "certified_tie_complete"
EXACT_EXHAUSTIVE = "exact_exhaustive"
INCONCLUSIVE = "inconclusive"
CERTIFICATE_STATES = (
    CERTIFIED_COMPLETE,
    CERTIFIED_TIE_COMPLETE,
    EXACT_EXHAUSTIVE,
    INCONCLUSIVE,
)


def candidate_digest(values: list[int]) -> str:
    return sha256(json.dumps(values, separators=(",", ":")).encode()).hexdigest()


def build_rgb_index(palette: list[int]) -> dict[str, object]:
    bins: dict[tuple[int, int, int], list[int]] = defaultdict(list)
    for value in sorted(set(palette)):
        bins[rgb.rgb_bin_id(value)].append(value)
    return {"palette": sorted(set(palette)), "rgb_bins": dict(bins)}


def _shell_cells(center: tuple[int, int, int], radius: int):
    count = rgb.RGB_BIN_COUNT
    for bx in range(max(0, center[0] - radius), min(count - 1, center[0] + radius) + 1):
        for by in range(max(0, center[1] - radius), min(count - 1, center[1] + radius) + 1):
            for bz in range(max(0, center[2] - radius), min(count - 1, center[2] + radius) + 1):
                cell = (bx, by, bz)
                if max(abs(bx - center[0]), abs(by - center[1]), abs(bz - center[2])) == radius:
                    yield cell


def _maximum_radius(center: tuple[int, int, int]) -> int:
    return max(max(center), max(rgb.RGB_BIN_COUNT - 1 - axis for axis in center))


def _order(source: int, values: set[int]) -> list[int]:
    source_rgb = rgb.rgb_tuple(source)
    return sorted(
        values,
        key=lambda value: (
            sum((a - b) ** 2 for a, b in zip(rgb.rgb_tuple(value), source_rgb)),
            value,
        ),
    )


def retrieve_with_certificate(index: dict[str, object], source: int) -> tuple[list[int], dict[str, object]]:
    """Return the exact frontier and a conservative completeness certificate."""
    source_rgb = rgb.rgb_tuple(source)
    center = rgb.rgb_bin_id(source)
    bins = index["rgb_bins"]
    gathered: set[int] = set()
    populated_bins_visited = 0
    maximum_radius = _maximum_radius(center)
    frontier: list[int] = []
    cutoff_distance: int | None = None
    remaining_bound: int | None = None
    certified_radius: int | None = None
    distance_evaluations = 0

    for radius in range(maximum_radius + 1):
        for cell in _shell_cells(center, radius):
            values = bins.get(cell)
            if values:
                populated_bins_visited += 1
                gathered.update(values)
        distance_evaluations += len(gathered)
        ordered = _order(source, gathered)
        if len(ordered) >= rgb.MAX_CANDIDATES:
            frontier = ordered[:rgb.MAX_CANDIDATES]
            cutoff_distance = sum(
                (a - b) ** 2 for a, b in zip(rgb.rgb_tuple(frontier[-1]), source_rgb)
            )
            remaining_bound = rgb.unvisited_rgb_lower_bound(source_rgb, center, radius)
            if remaining_bound is None:
                break
            # Strict inequality is intentional. Equality can hide a smaller
            # packed-value tie outside the visited shell.
            if remaining_bound > cutoff_distance:
                certified_radius = radius
                break
        elif radius == maximum_radius:
            frontier = ordered
            remaining_bound = None
            break

    if certified_radius is not None:
        state = CERTIFIED_TIE_COMPLETE
    elif remaining_bound is None:
        state = EXACT_EXHAUSTIVE
    elif cutoff_distance is not None and remaining_bound == cutoff_distance:
        state = INCONCLUSIVE
    else:
        state = INCONCLUSIVE

    certificate = {
        "state": state,
        "source": source,
        "source_rgb": source_rgb,
        "center_bin": center,
        "maximum_radius": maximum_radius,
        "visited_radius": certified_radius if certified_radius is not None else (maximum_radius if remaining_bound is None else None),
        "populated_bins_visited": populated_bins_visited,
        "gathered_values": len(gathered),
        "distance_evaluations": distance_evaluations,
        "frontier_length": len(frontier),
        "cutoff_distance": cutoff_distance,
        "remaining_lower_bound": remaining_bound,
        "candidate_sha256": candidate_digest(frontier),
        "tie_rule": "squared_rgb_distance_then_packed_value",
        "strict_bound_required": True,
    }
    return frontier, certificate
