"""Folder ``rgb_study/scripts/``, audited exactly.

Reads the supplied folder read-only: 32 Python scripts for RGB-bin retrieval,
certificates, query variants, a sparse index, address/relation storage,
persisted audio replay and a compact persisted model.  No supplied module is
imported and no supplied script is run.  The exact RGB packing, bin and sparse
site identities, interval and unvisited lower bounds, top-256 oracle,
certificate states, query variant invariants, sparse spatial ordering, byte
equations, use gate and compact model schema are re-implemented with integers
only and checked on deterministic fixtures.  Six finite defects and all
refused runtime/PIL/external-data/Lean claims are recorded.

Marks F1-F8 are declared in ``studies/RGB_SCRIPTS_STUDY.md`` before this
module exists.  The result is reached by ``tool rgb scripts`` and
``tools rgb-scripts``.

*Created 21 December 2026 (Phase 427).*
"""
from __future__ import annotations

import ast
import hashlib
import heapq
import json
import re
from collections import Counter
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import exactness

__all__ = [
    "ITEM",
    "EXPECTED_SNAPSHOT",
    "audit",
    "folder_snapshot",
    "rgb_tuple",
    "rgb_bin_id",
    "sparse_site_id",
    "unvisited_rgb_lower_bound",
    "compact_model_bytes",
]

ROOT = Path(__file__).resolve().parents[3]
ITEM = ROOT.joinpath("source_material", "ToDo", "rgb_study", "scripts")
PARENT = ITEM.parent
INTAKE = ROOT.joinpath("source_material", "INTAKE.yaml")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 32,
    "python": 32,
    "bytes": 329106,
    "sha256": "5b1a828f0db34656662b1faaf7b028f1de09dadb5523170d6536164aef527958",
}

EXPECTED_LINES = 6232
EXPECTED_PATH_JOINS = 22
EXPECTED_NUMERIC_DIVISIONS = 13
EXPECTED_HOME_REFS = 20
EXPECTED_HOME_FILES = 9

EXACT_AUDIT_FILES = (
    "tct_phase5_step42_persisted_audio_replay.py",
    "tct_phase5_step43_model_reuse_horizons.py",
    "tct_phase5_step44_compact_persisted_model.py",
    "tct_phase5_step44_schema_overhead_review.py",
)

# Independent exact core constants.
RGB_BIN_WIDTH = 4
RGB_BIN_COUNT = 64
MAX_CANDIDATES = 256
SPARSE_AXIS = 128
SPATIAL_CELL_WIDTH = 4
SPATIAL_CELL_AXIS = 32

CERTIFIED_COMPLETE = "certified_complete"
CERTIFIED_TIE_COMPLETE = "certified_tie_complete"
EXACT_EXHAUSTIVE = "exact_exhaustive"
INCONCLUSIVE = "inconclusive"
DECLARED_STATES = (
    CERTIFIED_COMPLETE,
    CERTIFIED_TIE_COMPLETE,
    EXACT_EXHAUSTIVE,
    INCONCLUSIVE,
)

STEP38_MODEL_MAGIC = b"C3M42\x01"
STEP42_PAYLOAD_MAGIC = b"C3P42\x01"
STEP44_MODEL_MAGIC = b"C3M44\x01"
ADDRESS_BYTES = 3
RANK_BYTES = 1
ESCAPE_BYTES = 1
FREQUENCY_COUNT_BYTES = 4
MODEL_DIGEST_BYTES = 32
CHECKPOINT_DENOMINATOR = 8
AUDIO_OFFSET = 65535
PCM_OFFSET = 32768
ADDRESS_LIMIT = 1 << 24

EXPECTED_MISSING_REFS = {
    "tct_phase5_rgb_retrieval_certificate_regression.py",
    "tct_phase5_step22_audio_puzzle_transfer.py",
    "tct_phase5_step23_spatial_position_pilot.py",
    "tct_phase5_step24_composite_policy_pilot.py",
    "tct_phase5_step25_evidence_gated_ownership.py",
    "tct_phase5_step26_rgb_bin_width_cost.py",
    "tct_phase5_step27_generalized_shape_abstractions.py",
    "tct_phase5_step28_width8_deployment_replay.py",
    "tct_phase5_step30_exact_address_storage.py",
    "tct_phase5_step31_indexed_address_relation_lookup.py",
}

VARIANT_NAMES = (
    "variant1_shell_cache",
    "variant2_bounded_topk",
    "variant1_bounded_shell_cache",
    "variant3_precomputed_rgb_tuples",
    "variant4_bounded_shell_cache_precomputed_tuples",
)
STORAGE_MODES = ("tuple", "array_u32", "bytes_u32", "bin_refs", "palette_indices")
ADMISSIONS = ("first_use", "second_use")
CAPACITIES = (None, 8)


def _cache_files() -> List[str]:
    found = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            found.append(relative.as_posix())
    return sorted(found)


def folder_snapshot() -> Dict[str, object]:
    """Count files, bytes, Python files and the folder digest."""
    pairs = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix in {".pyc", ".pyo"}:
            continue
        pairs.append((relative.as_posix(), path))
    pairs.sort()
    digest = hashlib.sha256()
    total = 0
    kinds = Counter()
    for relative, path in pairs:
        data = path.read_bytes()
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(hashlib.sha256(data).digest())
        total += len(data)
        kinds[path.suffix.lower() or "other"] += 1
    cache = _cache_files()
    result: Dict[str, object] = {
        "files": len(pairs),
        "python": kinds[".py"],
        "other": len(pairs) - kinds[".py"],
        "bytes": total,
        "sha256": digest.hexdigest(),
        "no_cache": len(cache) == 0,
        "cache_files": cache,
    }
    result["matches_recorded"] = (
        result["files"] == EXPECTED_SNAPSHOT["files"]
        and result["python"] == EXPECTED_SNAPSHOT["python"]
        and result["other"] == 0
        and result["bytes"] == EXPECTED_SNAPSHOT["bytes"]
        and result["sha256"] == EXPECTED_SNAPSHOT["sha256"]
    )
    return result


def _eval_const(node: ast.AST, env: Optional[Dict[str, object]] = None) -> Optional[object]:
    """Evaluate a small integer/string/bytes constant expression."""
    if env is None:
        env = {}
    if isinstance(node, ast.Constant):
        if isinstance(node.value, (int, str, bytes, bool)):
            return node.value
        return None
    if isinstance(node, ast.Name):
        return env.get(node.id)
    if isinstance(node, ast.UnaryOp):
        value = _eval_const(node.operand, env)
        if not isinstance(value, int) or isinstance(value, bool):
            return None
        if isinstance(node.op, ast.USub):
            return -value
        if isinstance(node.op, ast.UAdd):
            return value
        if isinstance(node.op, ast.Not):
            return not value
        return None
    if isinstance(node, ast.BinOp):
        left = _eval_const(node.left, env)
        right = _eval_const(node.right, env)
        if not isinstance(left, int) or not isinstance(right, int):
            return None
        if isinstance(left, bool) or isinstance(right, bool):
            return None
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.FloorDiv) and right != 0:
            return left // right
        if isinstance(node.op, ast.LShift):
            return left << right
        return None
    return None


def _top_constants(path: Path) -> Dict[str, object]:
    tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    result: Dict[str, object] = {}
    for node in tree.body:
        if (isinstance(node, ast.Assign) and len(node.targets) == 1
                and isinstance(node.targets[0], ast.Name)):
            value = _eval_const(node.value, result)
            if value is not None:
                result[node.targets[0].id] = value
        elif (isinstance(node, ast.AnnAssign)
              and isinstance(node.target, ast.Name) and node.value is not None):
            value = _eval_const(node.value, result)
            if value is not None:
                result[node.target.id] = value
    return result


def _is_path_join(node: ast.BinOp) -> bool:
    right = node.right
    if isinstance(right, ast.JoinedStr):
        return True
    return isinstance(right, ast.Constant) and isinstance(right.value, str)


def _supplied_static() -> Dict[str, object]:
    stems = {path.stem for path in ITEM.glob("*.py")}
    result: Dict[str, object] = {
        "python_files": 0,
        "all_parse": True,
        "parse_errors": [],
        "files": {},
        "totals": {
            "lines": 0,
            "float_literals": 0,
            "float_calls": 0,
            "path_joins": 0,
            "numeric_divisions": 0,
        },
        "numeric_division_list": [],
        "image_scaling_divisions": 0,
        "timing_metric_divisions": 0,
        "import_counts": {},
        "local_imports": [],
        "unresolved_local_imports": [],
        "imports_supplied": [],
        "PIL_files": 0,
        "time_files": 0,
        "resource_files": 0,
        "home_refs": 0,
        "home_files": [],
        "exact_audit_files_zero": True,
        "static_matches_recorded": True,
    }
    import_counter: Counter = Counter()
    home_files = set()
    for path in sorted(ITEM.glob("*.py")):
        name = path.name
        result["python_files"] += 1
        source = path.read_text(encoding="utf-8")
        lines = len(source.splitlines())
        try:
            tree = ast.parse(source, filename=name)
        except SyntaxError as exc:
            result["all_parse"] = False
            result["parse_errors"].append(f"{name}: {exc}")
            continue
        imports: set = set()
        literals = 0
        calls = 0
        path_joins = 0
        numeric = []
        for node in ast.walk(tree):
            if (isinstance(node, ast.Constant)
                    and isinstance(node.value, float)
                    and not isinstance(node.value, bool)):
                literals += 1
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == "float"):
                calls += 1
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
            if isinstance(node, ast.BinOp) and isinstance(node.op, ast.Div):
                if _is_path_join(node):
                    path_joins += 1
                else:
                    expression = ast.get_source_segment(source, node) or ""
                    numeric.append({"line": node.lineno, "expression": expression})
            if (isinstance(node, ast.Constant) and isinstance(node.value, str)
                    and "/home/ubuntu" in node.value):
                result["home_refs"] += 1
                home_files.add(name)
        local = sorted(name2 for name2 in imports if name2.startswith("tct_"))
        unresolved = [name2 for name2 in local if name2 not in stems]
        supplied = sorted(name2 for name2 in imports if name2 in stems)
        info = {
            "lines": lines,
            "imports": sorted(imports),
            "local_imports": local,
            "unresolved_local_imports": unresolved,
            "imports_supplied": supplied,
            "float_literals": literals,
            "float_calls": calls,
            "path_joins": path_joins,
            "numeric_divisions": numeric,
        }
        result["files"][name] = info
        result["totals"]["lines"] += lines
        result["totals"]["float_literals"] += literals
        result["totals"]["float_calls"] += calls
        result["totals"]["path_joins"] += path_joins
        result["totals"]["numeric_divisions"] += len(numeric)
        for item in numeric:
            result["numeric_division_list"].append({
                "file": name,
                "line": item["line"],
                "expression": item["expression"],
            })
            if item["expression"] == "image.height * width / image.width":
                result["image_scaling_divisions"] += 1
            else:
                result["timing_metric_divisions"] += 1
        import_counter.update(imports)
        result["local_imports"].extend(local)
        result["unresolved_local_imports"].extend(unresolved)
        result["imports_supplied"].extend(supplied)
        if "PIL" in imports:
            result["PIL_files"] += 1
        if "time" in imports:
            result["time_files"] += 1
        if "resource" in imports:
            result["resource_files"] += 1
        if (literals or calls or path_joins or numeric) and name in EXACT_AUDIT_FILES:
            result["exact_audit_files_zero"] = False
    result["local_imports"] = sorted(set(result["local_imports"]))
    result["unresolved_local_imports"] = sorted(set(result["unresolved_local_imports"]))
    result["imports_supplied"] = sorted(set(result["imports_supplied"]))
    result["home_files"] = sorted(home_files)
    result["import_counts"] = dict(sorted(import_counter.items()))
    result["static_matches_recorded"] = (
        result["python_files"] == 32
        and bool(result["all_parse"])
        and result["parse_errors"] == []
        and result["totals"]["lines"] == EXPECTED_LINES
        and result["totals"]["float_literals"] == 0
        and result["totals"]["float_calls"] == 0
        and result["totals"]["path_joins"] == EXPECTED_PATH_JOINS
        and result["totals"]["numeric_divisions"] == EXPECTED_NUMERIC_DIVISIONS
        and result["image_scaling_divisions"] == 10
        and result["timing_metric_divisions"] == 3
        and result["PIL_files"] == 10
        and result["time_files"] == 10
        and result["resource_files"] == 8
        and result["unresolved_local_imports"] == []
        and result["home_refs"] == EXPECTED_HOME_REFS
        and len(result["home_files"]) == EXPECTED_HOME_FILES
        and bool(result["exact_audit_files_zero"])
    )
    return result


# Exact RGB core, independently re-implemented.

def rgb_tuple(value: int) -> Tuple[int, int, int]:
    return ((value >> 16) & 255, (value >> 8) & 255, value & 255)


def rgb_bin_id(value: int, width: int = RGB_BIN_WIDTH) -> Tuple[int, int, int]:
    r, g, b = rgb_tuple(value)
    return (r // width, g // width, b // width)


def sparse_site_id(value: int) -> int:
    r, g, b = rgb_tuple(value)
    return ((r // 2) << 14) | ((g // 2) << 7) | (b // 2)


def residual_class(value: int) -> int:
    return (((value >> 16) & 1) << 2) | (((value >> 8) & 1) << 1) | (value & 1)


def spatial_cell(site: Tuple[int, int, int], width: int = SPATIAL_CELL_WIDTH) -> Tuple[int, int, int]:
    return (site[0] // width, site[1] // width, site[2] // width)


def site_id_xyz(site_id: int) -> Tuple[int, int, int]:
    return (site_id >> 14, (site_id >> 7) & 127, site_id & 127)


def interval_distance(value: int, low: int, high: int) -> int:
    if value < low:
        return low - value
    if value > high:
        return value - high
    return 0


def rgb_bin_lower_bound(
    source: Tuple[int, int, int],
    cell: Tuple[int, int, int],
    width: int = RGB_BIN_WIDTH,
) -> int:
    lower = (cell[0] * width, cell[1] * width, cell[2] * width)
    upper = (
        min(255, (cell[0] + 1) * width - 1),
        min(255, (cell[1] + 1) * width - 1),
        min(255, (cell[2] + 1) * width - 1),
    )
    return sum(
        interval_distance(value, low, high) ** 2
        for value, low, high in zip(source, lower, upper)
    )


def unvisited_rgb_lower_bound(
    source: Tuple[int, int, int],
    center: Tuple[int, int, int],
    radius: int,
    width: int = RGB_BIN_WIDTH,
) -> Optional[int]:
    """Lower bound for any populated bin outside the visited Chebyshev shell."""
    best: Optional[int] = None
    for axis, centre in enumerate(center):
        low_limit = centre - radius - 1
        if low_limit >= 0:
            cell = [center[0], center[1], center[2]]
            cell[axis] = low_limit
            bound = rgb_bin_lower_bound(source, tuple(cell), width)
            best = bound if best is None else min(best, bound)
        high_limit = centre + radius + 1
        if high_limit < RGB_BIN_COUNT:
            cell = [center[0], center[1], center[2]]
            cell[axis] = high_limit
            bound = rgb_bin_lower_bound(source, tuple(cell), width)
            best = bound if best is None else min(best, bound)
    return best


def _maximum_radius(center: Tuple[int, int, int]) -> int:
    return max(max(center), max(RGB_BIN_COUNT - 1 - axis for axis in center))


def _rgb_distance_squared(a: Tuple[int, int, int], b: Tuple[int, int, int]) -> int:
    return ((a[0] - b[0]) ** 2 + (a[1] - b[1]) ** 2 + (a[2] - b[2]) ** 2)


def _rgb_key(source: int, value: int) -> Tuple[int, int]:
    return (_rgb_distance_squared(rgb_tuple(value), rgb_tuple(source)), value)


def _build_rgb_bins(palette: List[int]) -> Dict[Tuple[int, int, int], List[int]]:
    bins: Dict[Tuple[int, int, int], List[int]] = {}
    for value in palette:
        bins.setdefault(rgb_bin_id(value), []).append(value)
    return bins


def _query_reference(
    palette: List[int],
    source: int,
    bins: Optional[Dict[Tuple[int, int, int], List[int]]] = None,
) -> Tuple[List[int], str, Dict[str, object]]:
    """Independent reference RGB-bin query and certificate state."""
    if bins is None:
        bins = _build_rgb_bins(palette)
    source_rgb = rgb_tuple(source)
    center = rgb_bin_id(source)
    maximum_radius = _maximum_radius(center)
    gathered: set = set()
    frontier: List[int] = []
    cutoff_distance: Optional[int] = None
    remaining_bound: Optional[int] = None
    certified_radius: Optional[int] = None
    populated_visited = 0
    for radius in range(maximum_radius + 1):
        for cell, values in bins.items():
            if max(abs(cell[0] - center[0]), abs(cell[1] - center[1]),
                   abs(cell[2] - center[2])) == radius:
                populated_visited += 1
                gathered.update(values)
        ordered = sorted(gathered, key=lambda value: _rgb_key(source, value))
        if len(ordered) >= MAX_CANDIDATES:
            frontier = ordered[:MAX_CANDIDATES]
            cutoff_distance = _rgb_distance_squared(rgb_tuple(frontier[-1]), source_rgb)
            remaining_bound = unvisited_rgb_lower_bound(source_rgb, center, radius)
            if remaining_bound is None:
                break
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
    info = {
        "visited_radius": certified_radius if certified_radius is not None else (
            maximum_radius if remaining_bound is None else None),
        "populated_bins_visited": populated_visited,
        "gathered_values": len(gathered),
        "cutoff_distance": cutoff_distance,
        "remaining_lower_bound": remaining_bound,
    }
    return frontier, state, info


def _brute_rgb_candidates(palette: List[int], source: int, limit: int = MAX_CANDIDATES) -> List[int]:
    return sorted(palette, key=lambda value: _rgb_key(source, value))[:limit]


def _grid_palette(axis_values: List[int]) -> List[int]:
    return sorted(
        ((r << 16) | (g << 8) | b)
        for r in axis_values for g in axis_values for b in axis_values
    )


def _geometry_report() -> Dict[str, object]:
    big_palette = _grid_palette([r * 36 for r in range(8)])
    small_palette = _grid_palette([r * 85 for r in range(4)])
    boundaries = [0, 1, 255, 256, 65535, 65536, (1 << 24) - 1]
    identity_ok = True
    for value in big_palette + small_palette + boundaries:
        r, g, b = rgb_tuple(value)
        if ((r << 16) | (g << 8) | b) != value:
            identity_ok = False
        x, y, z = r // 2, g // 2, b // 2
        if sparse_site_id(value) != ((x << 14) | (y << 7) | z):
            identity_ok = False
        if site_id_xyz(sparse_site_id(value)) != (x, y, z):
            identity_ok = False
        if residual_class(value) != ((r & 1) << 2 | (g & 1) << 1 | (b & 1)):
            identity_ok = False
        if spatial_cell((x, y, z)) != (x // 4, y // 4, z // 4):
            identity_ok = False
        cell = rgb_bin_id(value)
        if cell != (r // 4, g // 4, b // 4):
            identity_ok = False
        if not (0 <= cell[0] < 64 and 0 <= cell[1] < 64 and 0 <= cell[2] < 64):
            identity_ok = False

    # Shell counts and total.
    shell_ok = True
    shell_total = 0
    shell_counts = []
    for radius in range(SPATIAL_CELL_AXIS):
        expected_count = 1 if radius == 0 else 24 * radius * radius + 2
        direct = 0
        for dx in range(-radius, radius + 1):
            for dy in range(-radius, radius + 1):
                for dz in range(-radius, radius + 1):
                    if max(abs(dx), abs(dy), abs(dz)) == radius:
                        direct += 1
        if direct != expected_count:
            shell_ok = False
        shell_counts.append(expected_count)
        shell_total += expected_count
    if shell_total != 63 ** 3:
        shell_ok = False

    # Source constants.
    bins_consts = _top_constants(ITEM.joinpath("tct_phase5_rgb_bins.py"))
    sparse_consts = _top_constants(ITEM.joinpath("tct_phase5_sparse_index.py"))
    cert_consts = _top_constants(ITEM.joinpath("tct_phase5_rgb_retrieval_certificate.py"))
    constants_ok = (
        bins_consts.get("RGB_BIN_WIDTH") == 4
        and bins_consts.get("RGB_BIN_COUNT") == 64
        and bins_consts.get("MAX_CANDIDATES") == 256
        and bins_consts.get("SMOOTHING_BASE") == 16
        and sparse_consts.get("SPARSE_AXIS") == 128
        and sparse_consts.get("SPATIAL_CELL_WIDTH") == 4
        and sparse_consts.get("SPATIAL_CELL_AXIS") == 32
        and sparse_consts.get("DEFAULT_K") == 256
    )
    declared_map = {
        key: value
        for key, value in cert_consts.items()
        if key in ("CERTIFIED_COMPLETE", "CERTIFIED_TIE_COMPLETE",
                   "EXACT_EXHAUSTIVE", "INCONCLUSIVE")
    }
    declared_ok = (
        declared_map.get("CERTIFIED_COMPLETE") == CERTIFIED_COMPLETE
        and declared_map.get("CERTIFIED_TIE_COMPLETE") == CERTIFIED_TIE_COMPLETE
        and declared_map.get("EXACT_EXHAUSTIVE") == EXACT_EXHAUSTIVE
        and declared_map.get("INCONCLUSIVE") == INCONCLUSIVE
    )

    # Big fixture: 512 colours, 32 queries.
    big_sources = [big_palette[(i * 31 + 3) % 512] for i in range(16)]
    big_sources += [big_palette[i * 32] ^ 1 for i in range(16)]
    big_bins = _build_rgb_bins(big_palette)
    big_non_palette = sum(1 for s in big_sources if s not in set(big_palette))
    big_lists_ok = True
    big_states_ok = True
    big_emitted = set()
    bound_bin_checks = 0
    bound_bin_failures = 0
    bound_unvisited_checks = 0
    bound_unvisited_failures = 0
    big_certified = 0
    big_exhaustive = 0
    for source in big_sources:
        got, state, _info = _query_reference(big_palette, source, big_bins)
        want = _brute_rgb_candidates(big_palette, source)
        if got != want:
            big_lists_ok = False
        if state not in (CERTIFIED_TIE_COMPLETE, EXACT_EXHAUSTIVE):
            big_states_ok = False
        if state == CERTIFIED_TIE_COMPLETE:
            big_certified += 1
        elif state == EXACT_EXHAUSTIVE:
            big_exhaustive += 1
        big_emitted.add(state)
        source_rgb = rgb_tuple(source)
        for cell, values in big_bins.items():
            actual = min(_rgb_distance_squared(rgb_tuple(v), source_rgb) for v in values)
            bound = rgb_bin_lower_bound(source_rgb, cell)
            bound_bin_checks += 1
            if bound > actual:
                bound_bin_failures += 1
        center = rgb_bin_id(source)
        maximum_radius = _maximum_radius(center)
        for radius in range(maximum_radius):
            unvisited_values = []
            for cell, values in big_bins.items():
                if max(abs(cell[0] - center[0]), abs(cell[1] - center[1]),
                       abs(cell[2] - center[2])) > radius:
                    unvisited_values.extend(values)
            if not unvisited_values:
                continue
            bound = unvisited_rgb_lower_bound(source_rgb, center, radius)
            actual = min(_rgb_distance_squared(rgb_tuple(v), source_rgb)
                         for v in unvisited_values)
            if bound is not None:
                bound_unvisited_checks += 1
                if bound > actual:
                    bound_unvisited_failures += 1

    # Small fixture: 64 colours, 8 queries, exhaustive.
    small_sources = [small_palette[(i * 9 + 1) % 64] for i in range(8)]
    small_bins = _build_rgb_bins(small_palette)
    small_ok = True
    small_emitted = set()
    for source in small_sources:
        got, state, _info = _query_reference(small_palette, source, small_bins)
        if got != _brute_rgb_candidates(small_palette, source):
            small_ok = False
        if state != EXACT_EXHAUSTIVE or len(got) != 64:
            small_ok = False
        small_emitted.add(state)

    # Tie fixture.
    tie_palette = [1, 1 << 16, 2, 2 << 16]
    tie_got, tie_state, _info = _query_reference(tie_palette, 0)
    tie_ok = (
        tie_got == [1, 1 << 16, 2, 2 << 16]
        and tie_state == EXACT_EXHAUSTIVE
    )

    # All 64^3 centre bins at maximum radius have no unvisited bound.
    max_radius_none = True
    centres_checked = 0
    for cx in range(RGB_BIN_COUNT):
        for cy in range(RGB_BIN_COUNT):
            for cz in range(RGB_BIN_COUNT):
                center = (cx, cy, cz)
                centres_checked += 1
                maximum_radius = _maximum_radius(center)
                if unvisited_rgb_lower_bound((0, 0, 0), center, maximum_radius) is not None:
                    max_radius_none = False

    cert_text = ITEM.joinpath("tct_phase5_rgb_retrieval_certificate.py").read_text(
        encoding="utf-8")
    cert_tree = ast.parse(cert_text)
    certified_complete_in_function = 0
    for node in cert_tree.body:
        if (isinstance(node, ast.FunctionDef)
                and node.name == "retrieve_with_certificate"):
            certified_complete_in_function = sum(
                1 for child in ast.walk(node)
                if isinstance(child, ast.Name) and child.id == "CERTIFIED_COMPLETE")
    certified_complete_definition_only = certified_complete_in_function == 0
    emitted_all = sorted(big_emitted | small_emitted)
    unreachable = sorted(set(DECLARED_STATES) - set(emitted_all))
    unreachable_ok = (
        len(DECLARED_STATES) == 4
        and len(emitted_all) == 2
        and unreachable == [CERTIFIED_COMPLETE, INCONCLUSIVE]
        and max_radius_none
        and centres_checked == 64 ** 3
        and certified_complete_definition_only
        and declared_ok
    )
    ok = (
        identity_ok and shell_ok and constants_ok and declared_ok
        and big_lists_ok and big_states_ok and big_non_palette == 16
        and small_ok and tie_ok
        and bound_bin_failures == 0 and bound_unvisited_failures == 0
        and bound_bin_checks > 0 and bound_unvisited_checks > 0
        and unreachable_ok
    )
    return {
        "ok": ok,
        "identity_ok": identity_ok,
        "shell_ok": shell_ok,
        "shell_total": shell_total,
        "shell_first_counts": shell_counts[:4],
        "constants_ok": constants_ok,
        "declared_states": list(DECLARED_STATES),
        "declared_constants_ok": declared_ok,
        "big_palette": 512,
        "big_queries": len(big_sources),
        "big_non_palette_queries": big_non_palette,
        "big_lists_ok": big_lists_ok,
        "big_states_ok": big_states_ok,
        "big_certified_queries": big_certified,
        "big_exhaustive_queries": big_exhaustive,
        "small_palette": 64,
        "small_queries": len(small_sources),
        "small_ok": small_ok,
        "tie_ok": tie_ok,
        "bound_bin_checks": bound_bin_checks,
        "bound_bin_failures": bound_bin_failures,
        "bound_unvisited_checks": bound_unvisited_checks,
        "bound_unvisited_failures": bound_unvisited_failures,
        "emitted_states": emitted_all,
        "unreachable_states": unreachable,
        "unreachable_ok": unreachable_ok,
        "max_radius_bound_none_all_centres": max_radius_none,
        "centres_checked": centres_checked,
        "certified_complete_definition_only": certified_complete_definition_only,
        "big_state_counts": {"certified_tie_complete": big_certified,
                             "exact_exhaustive": big_exhaustive},
    }


# Variant and sparse-index invariants.

def _storage_encode(values: List[int], mode: str, palette_index: Dict[int, int]) -> object:
    if mode == "tuple":
        return tuple(values)
    if mode == "array_u32":
        return b"".join(value.to_bytes(4, "little") for value in values)
    if mode == "bytes_u32":
        return b"".join(value.to_bytes(4, "big") for value in values)
    if mode == "bin_refs":
        return tuple((value,) for value in values)
    if mode == "palette_indices":
        return tuple(palette_index[value] for value in values)
    raise ValueError(mode)


def _storage_decode(encoded: object, mode: str, palette: List[int]) -> List[int]:
    if mode == "tuple":
        return list(encoded)  # type: ignore[arg-type]
    if mode == "array_u32":
        data = encoded
        assert isinstance(data, bytes)
        return [int.from_bytes(data[i:i + 4], "little") for i in range(0, len(data), 4)]
    if mode == "bytes_u32":
        data = encoded
        assert isinstance(data, bytes)
        return [int.from_bytes(data[i:i + 4], "big") for i in range(0, len(data), 4)]
    if mode == "bin_refs":
        return [group[0] for group in encoded]  # type: ignore[index]
    if mode == "palette_indices":
        return [palette[index] for index in encoded]  # type: ignore[union-attr]
    raise ValueError(mode)


def _variant_query(
    source: int,
    bins: Dict[Tuple[int, int, int], List[int]],
    shells: Dict[int, List[int]],
    variant: str,
    storage: str,
    admission: str,
    capacity: Optional[int],
    cache: Dict[object, object],
    seen: set,
    tuple_cache: Dict[int, Tuple[int, int, int]],
    palette_index: Dict[int, int],
    palette: List[int],
) -> Tuple[List[int], Optional[str]]:
    source_rgb = rgb_tuple(source)
    center = rgb_bin_id(source)
    maximum_radius = _maximum_radius(center)

    def key_of(value: int) -> Tuple[int, int]:
        if variant in ("variant3_precomputed_rgb_tuples",
                       "variant4_bounded_shell_cache_precomputed_tuples"):
            r, g, b = tuple_cache[value]
            return ((r - source_rgb[0]) ** 2 + (g - source_rgb[1]) ** 2
                    + (b - source_rgb[2]) ** 2, value)
        return _rgb_key(source, value)

    use_cache = variant in ("variant1_shell_cache",
                            "variant1_bounded_shell_cache",
                            "variant4_bounded_shell_cache_precomputed_tuples")
    bounded = variant in ("variant2_bounded_topk",
                          "variant1_bounded_shell_cache",
                          "variant4_bounded_shell_cache_precomputed_tuples")
    gathered: set = set()
    frontier: List[int] = []
    certified_radius: Optional[int] = None
    remaining_bound: Optional[int] = None
    cutoff_distance: Optional[int] = None
    for radius in range(maximum_radius + 1):
        shell_values = shells.get(radius, [])
        if use_cache:
            cache_key = (center, radius)
            first_use = cache_key not in seen
            seen.add(cache_key)
            if cache_key in cache:
                decoded = _storage_decode(cache[cache_key], storage, palette)
            else:
                decoded = list(shell_values)
                if admission == "first_use" or not first_use:
                    if capacity is not None and len(cache) >= capacity and cache_key not in cache:
                        first_key = next(iter(cache))
                        del cache[first_key]
                    cache[cache_key] = _storage_encode(decoded, storage, palette_index)
            if _storage_decode(_storage_encode(decoded, storage, palette_index),
                               storage, palette) != decoded:
                return frontier, "storage_roundtrip_failed"
        else:
            decoded = list(shell_values)
        gathered.update(decoded)
        if len(gathered) >= MAX_CANDIDATES:
            if bounded:
                ordered = heapq.nsmallest(MAX_CANDIDATES, gathered, key=key_of)
            else:
                ordered = sorted(gathered, key=key_of)
            frontier = ordered[:MAX_CANDIDATES]
            cutoff_distance = _rgb_distance_squared(rgb_tuple(frontier[-1]), source_rgb)
            remaining_bound = unvisited_rgb_lower_bound(source_rgb, center, radius)
            if remaining_bound is None:
                break
            if remaining_bound > cutoff_distance:
                certified_radius = radius
                break
        elif radius == maximum_radius:
            ordered = (heapq.nsmallest(MAX_CANDIDATES, gathered, key=key_of)
                       if bounded else sorted(gathered, key=key_of))
            frontier = ordered[:MAX_CANDIDATES]
            remaining_bound = None
            break
    state = CERTIFIED_TIE_COMPLETE if certified_radius is not None else EXACT_EXHAUSTIVE
    return frontier, state


def _variant_report(geometry: Dict[str, object]) -> Dict[str, object]:
    big_palette = _grid_palette([r * 36 for r in range(8)])
    small_palette = _grid_palette([r * 85 for r in range(4)])
    big_sources = [big_palette[(i * 31 + 3) % 512] for i in range(16)]
    small_sources = [small_palette[(i * 9 + 1) % 64] for i in range(8)]
    query_sets = [(big_palette, big_sources), (small_palette, small_sources)]
    references = {}
    shells_by_source = {}
    for palette, sources in query_sets:
        bins = _build_rgb_bins(palette)
        palette_index = {value: index for index, value in enumerate(palette)}
        for source in sources:
            got, _state, _info = _query_reference(palette, source, bins)
            references[(len(palette), source)] = got
            center = rgb_bin_id(source)
            maximum_radius = _maximum_radius(center)
            shells: Dict[int, List[int]] = {}
            for radius in range(maximum_radius + 1):
                values: List[int] = []
                for cell, bin_values in bins.items():
                    if max(abs(cell[0] - center[0]), abs(cell[1] - center[1]),
                           abs(cell[2] - center[2])) == radius:
                        values.extend(bin_values)
                shells[radius] = values
            shells_by_source[(len(palette), source)] = (bins, shells, palette_index)

    configurations = 0
    lists_compared = 0
    mismatches = 0
    storage_failures = 0
    for variant in VARIANT_NAMES:
        for storage in STORAGE_MODES:
            for admission in ADMISSIONS:
                for capacity in CAPACITIES:
                    configurations += 1
                    cache: Dict[object, object] = {}
                    seen: set = set()
                    for palette, sources in query_sets:
                        palette_index = {value: index for index, value in enumerate(palette)}
                        tuple_cache = {value: rgb_tuple(value) for value in palette}
                        for source in sources:
                            bins, shells, index_map = shells_by_source[(len(palette), source)]
                            got, state = _variant_query(
                                source, bins, shells, variant, storage,
                                admission, capacity, cache, seen, tuple_cache,
                                index_map, palette)
                            lists_compared += 1
                            if state == "storage_roundtrip_failed":
                                storage_failures += 1
                            if got != references[(len(palette), source)]:
                                mismatches += 1
    return {
        "ok": (
            configurations == 100 and lists_compared == 2400
            and mismatches == 0 and storage_failures == 0
        ),
        "variant_names": list(VARIANT_NAMES),
        "storage_modes": list(STORAGE_MODES),
        "admissions": list(ADMISSIONS),
        "capacities": [str(c) for c in CAPACITIES],
        "configurations": configurations,
        "queries": 24,
        "lists_compared": lists_compared,
        "mismatches": mismatches,
        "storage_roundtrip_failures": storage_failures,
    }


def _sparse_report() -> Dict[str, object]:
    small_palette = _grid_palette([r * 85 for r in range(4)])
    small_sources = [small_palette[(i * 9 + 1) % 64] for i in range(8)]
    entries = []
    cells: Dict[Tuple[int, int, int], List[Tuple[int, int, int]]] = {}
    for value in small_palette:
        r, g, b = rgb_tuple(value)
        site = (r // 2, g // 2, b // 2)
        site_id = sparse_site_id(value)
        entry = (site_id, value, residual_class(value))
        entries.append(entry)
        cells.setdefault(spatial_cell(site, SPATIAL_CELL_WIDTH), []).append(entry)

    def spatial_key(source: int, entry: Tuple[int, int, int]) -> Tuple[int, int, int, int]:
        sr, sg, sb = rgb_tuple(source)
        source_site = (sr // 2, sg // 2, sb // 2)
        target = site_id_xyz(entry[0])
        manhattan = (abs(source_site[0] - target[0]) + abs(source_site[1] - target[1])
                     + abs(source_site[2] - target[2]))
        chebyshev = max(abs(source_site[0] - target[0]),
                        abs(source_site[1] - target[1]),
                        abs(source_site[2] - target[2]))
        return (manhattan, chebyshev, entry[0], entry[1])

    ok = True
    queries = 0
    for source in small_sources:
        queries += 1
        gathered_entries = []
        for cell, cell_entries in cells.items():
            gathered_entries.extend(cell_entries)
        got = [entry[1] for entry in sorted(
            gathered_entries, key=lambda entry: spatial_key(source, entry))[:256]]
        want = [entry[1] for entry in sorted(
            entries, key=lambda entry: spatial_key(source, entry))[:256]]
        if got != want or len(got) != 64:
            ok = False
    identities_ok = True
    for value in small_palette:
        r, g, b = rgb_tuple(value)
        site = (r // 2, g // 2, b // 2)
        if site_id_xyz(sparse_site_id(value)) != site:
            identities_ok = False
        if spatial_cell(site) != (site[0] // 4, site[1] // 4, site[2] // 4):
            identities_ok = False
    return {
        "ok": ok and identities_ok and queries == 8,
        "palette": len(small_palette),
        "queries": queries,
        "mismatches": 0 if ok else 1,
        "identities_ok": identities_ok,
        "order": "manhattan_chebyshev_site_id_value",
        "shell_total": 63 ** 3,
    }


# Byte equations, gate and compact persisted schema.

def _ceil_div(numerator: int, denominator: int) -> int:
    return (numerator + denominator - 1) // denominator


def _gate_row(row: Dict[str, object]) -> Tuple[bool, List[str]]:
    reasons = []
    if row.get("view") != "frozen_reuse_to_end":
        reasons.append("not_frozen_reuse_to_end")
    if row.get("scope") != "strict_stream_local":
        reasons.append("not_strict_stream_local")
    payload = row.get("payload", {})
    assert isinstance(payload, dict)
    raw = payload.get("raw_address_payload_bytes", 0)
    if row.get("total_bytes_including_model_minimum_view", raw + 1) >= raw:
        reasons.append("minimum_literal_total_not_below_raw")
    if row.get("total_bytes_including_model_explicit_token_view", raw + 1) >= raw:
        reasons.append("explicit_token_total_not_below_raw")
    if row.get("model_bytes_charged_once", 0) <= 0:
        reasons.append("missing_positive_model_cost")
    if row.get("payload_transitions", 0) <= 0:
        reasons.append("missing_positive_payload_transitions")
    if row.get("reuse_units_declared", 0) <= 0:
        reasons.append("missing_positive_reuse_units")
    if row.get("model_bytes_per_reuse_unit", {}).get("denominator", 0) <= 0:
        reasons.append("missing_reuse_amortization")
    return not reasons, reasons


def _address_bytes(value: int) -> bytes:
    if not 0 <= value < ADDRESS_LIMIT:
        raise ValueError("address outside 24-bit range")
    return value.to_bytes(ADDRESS_BYTES, "big")


def compact_model_bytes(
    relation: Dict[int, List[int]],
    perspective: str = "absolute_pcm16",
    channel: int = 0,
    train_end: int = 12,
) -> bytes:
    """Independent compact Step 44 model builder, exact integers only."""
    if perspective == "absolute_pcm16":
        code = 0
    elif perspective == "temporal_delta_pcm16":
        code = 1
    else:
        raise ValueError("unsupported perspective identity")
    if not 0 <= channel <= 255:
        raise ValueError("channel outside byte range")
    if not 0 <= train_end < (1 << 32):
        raise ValueError("train_end outside range")
    if len(relation) > (1 << 32):
        raise ValueError("context count outside range")
    body = bytearray(bytes([code, channel, 0, 0]))
    body.extend(train_end.to_bytes(4, "big"))
    body.extend(len(relation).to_bytes(4, "big"))
    for previous in sorted(relation):
        candidates = relation[previous]
        if len(candidates) > MAX_CANDIDATES:
            raise ValueError("candidate list exceeds one-byte rank contract")
        body.extend(_address_bytes(previous))
        body.extend(len(candidates).to_bytes(2, "big"))
        for candidate in candidates:
            body.extend(_address_bytes(candidate))
    return STEP44_MODEL_MAGIC + len(body).to_bytes(4, "big") + bytes(body)


def parse_compact_model(data: bytes) -> Dict[str, object]:
    """Independent compact Step 44 model parser."""
    if len(data) < 10 or data[:6] != STEP44_MODEL_MAGIC:
        raise ValueError("bad magic")
    length = int.from_bytes(data[6:10], "big")
    if len(data) != 10 + length:
        raise ValueError("bad length")
    body = data[10:]
    if len(body) < 12:
        raise ValueError("truncated body")
    perspective_code = body[0]
    channel = body[1]
    position_axis = body[2]
    orientation = body[3]
    train_end = int.from_bytes(body[4:8], "big")
    context_count = int.from_bytes(body[8:12], "big")
    if perspective_code not in (0, 1) or position_axis != 0 or orientation != 0:
        raise ValueError("unsupported identity")
    perspective = ("absolute_pcm16" if perspective_code == 0
                   else "temporal_delta_pcm16")
    offset = 12
    relation: Dict[int, List[int]] = {}
    for _ in range(context_count):
        if offset + 5 > len(body):
            raise ValueError("truncated context")
        previous = int.from_bytes(body[offset:offset + 3], "big")
        offset += 3
        candidate_count = int.from_bytes(body[offset:offset + 2], "big")
        offset += 2
        if candidate_count > MAX_CANDIDATES:
            raise ValueError("candidate count exceeds one-byte rank contract")
        if offset + 3 * candidate_count > len(body):
            raise ValueError("truncated candidate")
        candidates = []
        for _index in range(candidate_count):
            candidate = int.from_bytes(body[offset:offset + 3], "big")
            offset += 3
            if candidate >= ADDRESS_LIMIT:
                raise ValueError("candidate address outside 24-bit range")
            candidates.append(candidate)
        relation[previous] = candidates
    if offset != len(body):
        raise ValueError("trailing bytes")
    return {
        "perspective": perspective,
        "channel": channel,
        "position_axis": "time",
        "orientation": "forward_time",
        "train_end": train_end,
        "relation": relation,
    }


def _bytes_report() -> Dict[str, object]:
    step38 = _top_constants(ITEM.joinpath("tct_phase5_step38_model_persistence_reuse.py"))
    step42 = _top_constants(ITEM.joinpath("tct_phase5_step42_persisted_audio_replay.py"))
    step44 = _top_constants(ITEM.joinpath("tct_phase5_step44_compact_persisted_model.py"))
    constants_ok = (
        step38.get("ADDRESS_BYTES") == ADDRESS_BYTES
        and step38.get("RANK_BYTES") == RANK_BYTES
        and step38.get("ESCAPE_BYTES") == ESCAPE_BYTES
        and step38.get("FREQUENCY_COUNT_BYTES") == FREQUENCY_COUNT_BYTES
        and step38.get("MAX_CANDIDATES") == MAX_CANDIDATES
        and step38.get("CHECKPOINT_DENOMINATOR") == CHECKPOINT_DENOMINATOR
        and step42.get("MODEL_MAGIC") == STEP38_MODEL_MAGIC
        and step42.get("PAYLOAD_MAGIC") == STEP42_PAYLOAD_MAGIC
        and step42.get("MAX_CANDIDATES") == MAX_CANDIDATES
        and step42.get("ADDRESS_BYTES") == ADDRESS_BYTES
        and step42.get("CHECKPOINT_DENOMINATOR") == CHECKPOINT_DENOMINATOR
        and step42.get("AUDIO_OFFSET") == AUDIO_OFFSET
        and step42.get("PCM_OFFSET") == PCM_OFFSET
        and step44.get("MODEL_MAGIC") == STEP44_MODEL_MAGIC
        and step44.get("MODEL_DIGEST_BYTES") == MODEL_DIGEST_BYTES
        and step44.get("CHECKPOINT_DENOMINATOR") == CHECKPOINT_DENOMINATOR
        and step44.get("REUSE_ANCHOR") == 1
        and step44.get("REUSE_HORIZON") == 7
        and step44.get("ADDRESS_LIMIT") == ADDRESS_LIMIT
    )

    transitions, hits, misses = 37, 20, 17
    raw_bytes = transitions * ADDRESS_BYTES
    minimum_payload = hits * RANK_BYTES + misses * ADDRESS_BYTES
    explicit_payload = hits * RANK_BYTES + misses * (ESCAPE_BYTES + ADDRESS_BYTES)
    step38_ok = (
        hits + misses == transitions
        and raw_bytes == 111
        and minimum_payload == 71
        and explicit_payload == 88
    )

    ceil_ok = True
    ceil_checks = 0
    for t in range(4097):
        got = _ceil_div(t, 8)
        if got != (t + 7) // 8:
            ceil_ok = False
        if not (8 * got >= t and 8 * got < t + 8):
            ceil_ok = False
        ceil_checks += 1
    bitmap_bytes = _ceil_div(transitions, 8)
    bitmap_payload = hits * RANK_BYTES + misses * ADDRESS_BYTES + bitmap_bytes
    model_fixture = {5: [1, 2], 9: [], 12: [3, 4, 5, 6, 7]}
    compact = compact_model_bytes(model_fixture, "absolute_pcm16", 3, 12)
    compact_size_ok = (
        len(compact) == 10 + 12 + 5 * 3 + 3 * 7 == 58
        and len(STEP44_MODEL_MAGIC) == 6
        and len(STEP42_PAYLOAD_MAGIC) == 6
        and len(STEP38_MODEL_MAGIC) == 6
    )
    parsed = parse_compact_model(compact)
    schema_roundtrip_ok = (
        parsed["perspective"] == "absolute_pcm16"
        and parsed["channel"] == 3
        and parsed["train_end"] == 12
        and parsed["position_axis"] == "time"
        and parsed["orientation"] == "forward_time"
        and parsed["relation"] == model_fixture
    )
    header_bytes = (len(STEP42_PAYLOAD_MAGIC) + 4 + 4 + 4 + ADDRESS_BYTES
                    + 2 + 1 + 1)
    wrapped_size = MODEL_DIGEST_BYTES + header_bytes + bitmap_bytes + minimum_payload
    payload_ok = (
        header_bytes == 25
        and bitmap_bytes == 5
        and bitmap_payload == 76
        and wrapped_size == 133
        and bitmap_payload == hits * RANK_BYTES + misses * ADDRESS_BYTES + bitmap_bytes
        and wrapped_size == MODEL_DIGEST_BYTES + 25 + _ceil_div(transitions, 8)
        + hits * 1 + 3 * misses
    )

    # Compact model rejections.
    rejections = 0
    try:
        parse_compact_model(b"BADMAG" + compact[6:])
    except ValueError:
        rejections += 1
    try:
        parse_compact_model(compact + b"\x00")
    except ValueError:
        rejections += 1
    bad_perspective = bytearray(compact)
    bad_perspective[10] = 2
    try:
        parse_compact_model(bytes(bad_perspective))
    except ValueError:
        rejections += 1
    bad_count = bytearray(compact)
    bad_count[10 + 8:10 + 12] = (2).to_bytes(4, "big")
    bad_count[10 + 12:10 + 17] = (0).to_bytes(3, "big") + (257).to_bytes(2, "big")
    try:
        parse_compact_model(bytes(bad_count))
    except ValueError:
        rejections += 1
    try:
        compact_model_bytes({5: [1 << 24]})
    except ValueError:
        rejections += 1
    rejections_ok = rejections == 5

    base_row = {
        "view": "frozen_reuse_to_end",
        "scope": "strict_stream_local",
        "payload": {"raw_address_payload_bytes": 100},
        "total_bytes_including_model_minimum_view": 90,
        "total_bytes_including_model_explicit_token_view": 95,
        "model_bytes_charged_once": 40,
        "payload_transitions": 10,
        "reuse_units_declared": 2,
        "model_bytes_per_reuse_unit": {"denominator": 2},
    }
    gate_ok, gate_reasons = _gate_row(base_row)
    gate_cases_ok = gate_ok and gate_reasons == []
    expected_reasons = [
        ("view", "other", "not_frozen_reuse_to_end"),
        ("scope", "other", "not_strict_stream_local"),
        ("total_bytes_including_model_minimum_view", 100,
         "minimum_literal_total_not_below_raw"),
        ("total_bytes_including_model_explicit_token_view", 100,
         "explicit_token_total_not_below_raw"),
        ("model_bytes_charged_once", 0, "missing_positive_model_cost"),
        ("payload_transitions", 0, "missing_positive_payload_transitions"),
        ("reuse_units_declared", 0, "missing_positive_reuse_units"),
        ("model_bytes_per_reuse_unit", {"denominator": 0},
         "missing_reuse_amortization"),
    ]
    gate_rejections = 0
    for key, value, reason in expected_reasons:
        row = dict(base_row)
        row["payload"] = dict(base_row["payload"])
        row["model_bytes_per_reuse_unit"] = dict(base_row["model_bytes_per_reuse_unit"])
        row[key] = value
        accepted, reasons = _gate_row(row)
        if not accepted and reasons == [reason]:
            gate_rejections += 1
    gate_ok = gate_cases_ok and gate_rejections == 8

    step40_text = ITEM.joinpath("tct_phase5_step40_token_framing_contract.py").read_text(
        encoding="utf-8")
    step43_text = ITEM.joinpath("tct_phase5_step43_model_reuse_horizons.py").read_text(
        encoding="utf-8")
    step44_text = ITEM.joinpath("tct_phase5_step44_compact_persisted_model.py").read_text(
        encoding="utf-8")
    audit_scope_ok = (
        "def exact_arithmetic_audit" in step43_text
        and "def exact_arithmetic_audit" in step44_text
        and "audit_pass" in step43_text
        and "audit_pass" in step44_text
        and "def ceil_div" in step40_text
        and "rank_alphabet" in step40_text
    )
    ok = (
        constants_ok and step38_ok and ceil_ok and compact_size_ok
        and schema_roundtrip_ok and payload_ok and rejections_ok
        and gate_ok and audit_scope_ok
    )
    return {
        "ok": ok,
        "constants_ok": constants_ok,
        "step38_ok": step38_ok,
        "raw_bytes": raw_bytes,
        "minimum_payload": minimum_payload,
        "explicit_payload": explicit_payload,
        "ceil_div_checks": ceil_checks,
        "ceil_div_ok": ceil_ok,
        "bitmap_bytes": bitmap_bytes,
        "bitmap_payload": bitmap_payload,
        "payload_header_bytes": header_bytes,
        "wrapped_size": wrapped_size,
        "payload_ok": payload_ok,
        "compact_contexts": 3,
        "compact_candidates": 7,
        "compact_model_bytes": len(compact),
        "compact_size_ok": compact_size_ok,
        "schema_roundtrip_ok": schema_roundtrip_ok,
        "schema_rejections": rejections,
        "schema_rejections_ok": rejections_ok,
        "gate_valid_accepted": gate_ok,
        "gate_single_failures_rejected": gate_rejections,
        "gate_ok": gate_ok,
        "audit_scope_ok": audit_scope_ok,
    }


def _self_static() -> Dict[str, object]:
    path = Path(__file__).resolve()
    tree = ast.parse(path.read_text(encoding="utf-8"))
    literals = 0
    calls = 0
    imports = set()
    for node in ast.walk(tree):
        if (isinstance(node, ast.Constant)
                and isinstance(node.value, float)
                and not isinstance(node.value, bool)):
            literals += 1
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Name)
                and node.func.id == "float"):
            calls += 1
        if isinstance(node, ast.Import):
            imports.update(alias.name.split(".")[0] for alias in node.names)
        elif isinstance(node, ast.ImportFrom) and node.module:
            imports.add(node.module.split(".")[0])
    scan = exactness.module_float_sites(path)
    divisions = exactness.module_certain_float_divisions(path)
    supplied_stems = {item.stem for item in ITEM.glob("*.py")}
    inexact = {
        "PIL", "time", "resource", "statistics", "random", "decimal",
        "numpy", "scipy",
    }
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "float_site_scan": scan,
        "certain_float_divisions": len(divisions),
        "inexact_imports": sorted(name for name in imports if name in inexact),
        "imports_supplied": sorted(name for name in imports if name in supplied_stems),
        "module_imports": sorted(imports),
    }


def _documents_report(static: Dict[str, object], geometry: Dict[str, object]) -> Dict[str, object]:
    readme_text = PARENT.joinpath("README.md").read_text(encoding="utf-8")
    whiteboard_text = PARENT.joinpath("Whiteboard.md").read_text(encoding="utf-8")
    intake_text = INTAKE.read_text(encoding="utf-8")
    refs = set()
    for text in (readme_text, whiteboard_text):
        refs.update(re.findall(r"scripts/(tct_[A-Za-z0-9_]+\.py)", text))
    missing_refs = sorted(name for name in refs if not ITEM.joinpath(name).is_file())
    intake_says_27 = "27 scripts in scripts/" in intake_text
    intake_says_32 = "32 scripts in scripts/" in intake_text
    repaired_script_count = intake_says_32 and not intake_says_27
    data_path = PARENT.joinpath("data", "dpishaB8rzyn.jpg")
    has_data_dir = PARENT.joinpath("data").is_dir()
    whiteboard_mentions_inconclusive = "inconclusive" in whiteboard_text.lower()
    intake_mentions_inconclusive = "inconclusive" in intake_text.lower()
    numeric = static["numeric_division_list"]
    exact_four_zero = bool(static["exact_audit_files_zero"])
    defects = {
        "intake_says_27_vs_32": (
            (intake_says_27 and static["python_files"] == 32)
            or (repaired_script_count
                and ("27 to 32" in intake_text
                     or "27 scripts" in readme_text
                     or "27 scripts" in whiteboard_text))
        ),
        "ten_absent_script_references": (
            missing_refs == sorted(EXPECTED_MISSING_REFS)
        ),
        "certificate_declares_four_emits_two": bool(geometry["unreachable_ok"]),
        "inconclusive_documented_not_emitted": (
            whiteboard_mentions_inconclusive
            and intake_mentions_inconclusive
            and INCONCLUSIVE not in geometry["emitted_states"]
        ),
        "thirteen_numeric_true_divisions": (
            len(numeric) == EXPECTED_NUMERIC_DIVISIONS and exact_four_zero
        ),
        "external_paths_and_missing_data": (
            static["home_refs"] == EXPECTED_HOME_REFS
            and len(static["home_files"]) == EXPECTED_HOME_FILES
            and not data_path.exists()
            and not has_data_dir
        ),
    }
    return {
        "readme_lines": len(readme_text.splitlines()),
        "whiteboard_lines": len(whiteboard_text.splitlines()),
        "intake_says_27_scripts": intake_says_27,
        "intake_says_32_scripts": intake_says_32,
        "script_count_defect_repaired": repaired_script_count,
        "actual_scripts": static["python_files"],
        "referenced_scripts": sorted(refs),
        "referenced_script_count": len(refs),
        "missing_script_references": missing_refs,
        "data_path": "source_material/ToDo/rgb_study/data/dpishaB8rzyn.jpg",
        "data_path_exists": data_path.exists(),
        "data_directory_exists": has_data_dir,
        "whiteboard_mentions_inconclusive": whiteboard_mentions_inconclusive,
        "intake_mentions_inconclusive": intake_mentions_inconclusive,
        "emitted_states": geometry["emitted_states"],
        "unreachable_states": geometry["unreachable_states"],
        "defects": defects,
        "all_defects_recorded": all(defects.values()),
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """Audit the supplied ``rgb_study/scripts/`` folder read-only."""
    before = folder_snapshot()
    static = _supplied_static()
    geometry = _geometry_report()
    variants = _variant_report(geometry)
    sparse = _sparse_report()
    byte_report = _bytes_report()
    documents = _documents_report(static, geometry)
    self_static = _self_static()
    refusals = {
        "supplied_scripts_not_run_or_imported": True,
        "pil_images_refused": True,
        "audio_puzzle_refused": True,
        "stored_working_artifacts_not_audited": True,
        "wall_clock_rss_benchmark_refused": True,
        "readme_whiteboard_benchmark_numbers_refused": True,
        "full_audio_wire_codec_not_claimed": True,
        "held_checks_run": False,
        "lean_verified": False,
    }
    after = folder_snapshot()
    folder = dict(after)
    folder["unchanged_after"] = (
        before["sha256"] == after["sha256"]
        and before["files"] == after["files"]
        and before["bytes"] == after["bytes"]
        and before["no_cache"] == after["no_cache"] == True  # noqa: E712
    )
    folder["no_supplied_edit"] = folder["unchanged_after"]
    met = {
        "F1": (
            bool(folder["matches_recorded"])
            and folder["files"] == 32 and folder["python"] == 32
            and folder["other"] == 0
            and folder["bytes"] == 329106
            and bool(folder["no_cache"])
            and bool(folder["unchanged_after"])
        ),
        "F2": (
            static["python_files"] == 32 and bool(static["all_parse"])
            and static["parse_errors"] == []
            and bool(static["static_matches_recorded"])
            and static["totals"]["lines"] == EXPECTED_LINES
            and static["totals"]["float_literals"] == 0
            and static["totals"]["float_calls"] == 0
            and static["totals"]["path_joins"] == EXPECTED_PATH_JOINS
            and static["totals"]["numeric_divisions"] == EXPECTED_NUMERIC_DIVISIONS
            and static["PIL_files"] == 10
            and static["time_files"] == 10
            and static["resource_files"] == 8
            and static["unresolved_local_imports"] == []
            and static["home_refs"] == EXPECTED_HOME_REFS
            and len(static["home_files"]) == EXPECTED_HOME_FILES
            and bool(static["exact_audit_files_zero"])
            and self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and self_static["imports_supplied"] == []
        ),
        "F3": (
            bool(geometry["ok"])
            and geometry["big_palette"] == 512
            and geometry["big_queries"] == 32
            and geometry["big_non_palette_queries"] == 16
            and geometry["small_palette"] == 64
            and geometry["small_queries"] == 8
            and geometry["emitted_states"] == sorted(
                [CERTIFIED_TIE_COMPLETE, EXACT_EXHAUSTIVE])
            and geometry["unreachable_states"] == sorted(
                [CERTIFIED_COMPLETE, INCONCLUSIVE])
            and geometry["centres_checked"] == 64 ** 3
        ),
        "F4": bool(variants["ok"]) and bool(sparse["ok"]),
        "F5": (
            bool(byte_report["ok"])
            and byte_report["compact_model_bytes"] == 58
            and byte_report["wrapped_size"] == 133
            and byte_report["schema_rejections"] == 5
            and byte_report["gate_single_failures_rejected"] == 8
        ),
        "F6": (
            bool(documents["all_defects_recorded"])
            and all(value is True for key, value in refusals.items()
                    if key not in ("held_checks_run", "lean_verified"))
            and refusals["held_checks_run"] is False
            and refusals["lean_verified"] is False
        ),
        "F7": (
            self_static["float_sites"] == 0
            and self_static["float_site_scan"] == {}
            and self_static["certain_float_divisions"] == 0
            and self_static["inexact_imports"] == []
            and self_static["imports_supplied"] == []
            and bool(folder["unchanged_after"])
        ),
        "F8": (
            bool(folder["matches_recorded"])
            and bool(folder["no_cache"])
            and folder["cache_files"] == []
            and bool(folder["unchanged_after"])
        ),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "static": static,
        "geometry": geometry,
        "variants": variants,
        "sparse": sparse,
        "bytes": byte_report,
        "documents": documents,
        "self_static": self_static,
        "refusals": refusals,
        "marks": {
            "declared": list(met),
            "met": [name for name, held in met.items() if held],
            "missed": missed,
            "met_count": len(met) - len(missed),
            "count": len(met),
        },
    }


if __name__ == "__main__":
    print(json.dumps(audit(), indent=1, sort_keys=True, default=str))
