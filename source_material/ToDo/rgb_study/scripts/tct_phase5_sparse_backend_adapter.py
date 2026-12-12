#!/usr/bin/env python3
"""Explicit sparse retrieval backend boundary for the Phase 5 policy.

This adapter deliberately leaves both sparse implementations unchanged. The
baseline remains the default. The optimized backend is opt-in and must return
the same ordered candidate list for the same query before it can be promoted.
"""
from __future__ import annotations

from dataclasses import dataclass
from typing import Callable, Iterable

import tct_phase5_sparse_index as baseline
import tct_phase5_sparse_index_optimized as optimized

BASELINE_NAME = 'packed_rgb_baseline'
OPTIMIZED_NAME = 'sparse_site_optimized'


@dataclass(frozen=True)
class SparseBackend:
    name: str
    cache_key: str
    implementation_version: str
    build: Callable[[Iterable[int], int], dict[str, object]]
    query: Callable[[dict[str, object], int, int, int | None], tuple[list[int], dict[str, object]]]

    def metadata(self) -> dict[str, str]:
        return {
            'sparse_backend': self.name,
            'sparse_cache_key': self.cache_key,
            'sparse_backend_version': self.implementation_version,
        }


BASELINE_BACKEND = SparseBackend(
    name=BASELINE_NAME,
    cache_key='(source_rgb,max_candidates,shell_budget)',
    implementation_version='tct_phase5_sparse_index.py',
    build=baseline.build_spatial_index,
    query=baseline.sparse_candidates,
)

OPTIMIZED_BACKEND = SparseBackend(
    name=OPTIMIZED_NAME,
    cache_key='(source_sparse_site,max_candidates,shell_budget)',
    implementation_version='tct_phase5_sparse_index_optimized.py',
    build=optimized.build_optimized_index,
    query=optimized.optimized_sparse_candidates,
)

_BACKENDS = {
    BASELINE_NAME: BASELINE_BACKEND,
    OPTIMIZED_NAME: OPTIMIZED_BACKEND,
}


def get_backend(name: str = BASELINE_NAME) -> SparseBackend:
    try:
        return _BACKENDS[name]
    except KeyError as exc:
        raise ValueError(f'unknown sparse backend: {name!r}; choose {sorted(_BACKENDS)}') from exc


def build_backend(name: str, palette: Iterable[int], cell_width: int = baseline.SPATIAL_CELL_WIDTH) -> dict[str, object]:
    backend = get_backend(name)
    index = backend.build(palette, cell_width)
    index['backend_metadata'] = backend.metadata()
    return index


def query_backend(
    name: str,
    index: dict[str, object],
    source: int,
    max_candidates: int,
    shell_budget: int | None,
) -> tuple[list[int], dict[str, object]]:
    backend = get_backend(name)
    return backend.query(index, source, max_candidates, shell_budget)


def available_backends() -> tuple[str, ...]:
    return tuple(sorted(_BACKENDS))
