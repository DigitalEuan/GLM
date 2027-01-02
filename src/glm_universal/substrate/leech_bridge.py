"""Folder ``3_leech_bridge/`` of ``leechlean``, audited exactly.

Reads the supplied folder read-only: the flat codebook, the exported
442-file move corpus, the summary and the Python bridge source.  Every
finite claim is checked against the tree's own Leech substrate
(:mod:`glm_universal.substrate.leech2`), with integer and
:class:`fractions.Fraction` arithmetic only.  No supplied Python module is
imported and no supplied byte is changed.

Marks F1-F8 are declared in ``studies/LEECH_BRIDGE_STUDY.md`` before this
module exists.  The result is reached by ``tool leech bridge`` and
``tools leech-bridge``.

*Created 21 December 2026 (Phase 422).*
"""
from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from . import leech2

__all__ = ["ITEM", "EXPECTED_SNAPSHOT", "folder_snapshot", "audit"]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "leechlean" / "3_leech_bridge")
DATA_CODEBOOK = ITEM.parent / "data" / "codebook.json"
OUT_CODEBOOK = ITEM / "out" / "codebook.json"
OUT_CORPUS = ITEM / "out" / "leech-move-corpus.json"
OUT_SUMMARY = ITEM / "out" / "summary.json"

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 17,
    "bytes": 24944533,
    "python": 14,
    "json": 3,
    "sha256": "e17ca96c601c487d1c7521cdcce37319bfc08831039b241cefcc044f2b51c727",
}

DEMO_TOP5_COUNTS = (50931, 47193, 40012, 36325, 34112)
DEMO_TOP5_TYPES = (3, 3, 3, 3, 4)
DEMO_TOP5_NORMS = (176, 144, 208, 208, 128)
DEMO_MEAN = 654
DEMO_MEDIAN = 592
DEMO_TOP50_PERCENT = 39


def _folder_pairs() -> List[Tuple[str, Path]]:
    pairs = []
    for path in ITEM.rglob("*"):
        if not path.is_file():
            continue
        relative = path.relative_to(ITEM)
        if "__pycache__" in relative.parts or path.suffix == ".pyc":
            continue
        pairs.append((relative.as_posix(), path))
    return sorted(pairs)


def folder_snapshot() -> Dict[str, object]:
    """Count files, bytes, suffixes and the folder digest; no cache files."""
    pairs = _folder_pairs()
    digest = integrity_stream.sha256()
    counts = Counter()
    total_bytes = 0
    for relative, path in pairs:
        data = path.read_bytes()
        total_bytes += len(data)
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
        if path.suffix == ".py":
            counts["python"] += 1
        elif path.suffix == ".json":
            counts["json"] += 1
        else:
            counts["other"] += 1
    cache_files = [
        path.relative_to(ITEM).as_posix()
        for path in ITEM.rglob("*")
        if "__pycache__" in path.parts or path.suffix == ".pyc"
    ]
    got = {
        "files": len(pairs),
        "bytes": total_bytes,
        "python": counts["python"],
        "json": counts["json"],
        "other": counts["other"],
        "sha256": digest.hexdigest(),
        "cache_files": cache_files,
        "no_cache": not cache_files,
    }
    got["matches_recorded"] = all(
        got[key] == value for key, value in EXPECTED_SNAPSHOT.items())
    return got


def _load_json(path: Path) -> Dict[str, object]:
    return json.loads(path.read_text(encoding="utf-8"), parse_float=str)


def _norm2(vector: Sequence[int]) -> int:
    return sum(int(x) * int(x) for x in vector)


def _all_int_vectors(values: Sequence[object]) -> Tuple[bool, bool]:
    length_ok = True
    int_ok = True
    for value in values:
        if not isinstance(value, list) or len(value) != 24:
            length_ok = False
        if not isinstance(value, list) or any(
                not isinstance(x, int) or isinstance(x, bool) for x in value):
            int_ok = False
    return length_ok, int_ok


def _codebook_report() -> Dict[str, object]:
    out = _load_json(OUT_CODEBOOK)
    data = _load_json(DATA_CODEBOOK)
    parts = data.get("parts", {})
    out_keys = set(out)
    data_keys = set(parts)
    shared = sorted(out_keys & data_keys)
    length_ok, int_ok = _all_int_vectors(list(out.values()))
    vectors = [tuple(int(x) for x in value) if isinstance(value, list) else ()
               for value in out.values()]
    distinct = len(set(vectors))
    not_in_lattice = sum(
        1 for vector in vectors
        if len(vector) == 24 and not leech2.in_leech(vector))
    wrong_length = sum(1 for vector in vectors if len(vector) != 24)
    addresses_match_data = all(
        out[key] == parts[key].get("address") for key in shared)
    energy_exact = sum(
        1 for vector in vectors
        if len(vector) == 24 and _norm2(vector) % 8 == 0)
    return {
        "entries": len(out),
        "data_entries": len(parts),
        "distinct_addresses": distinct,
        "keys_equal_data": out_keys == data_keys,
        "shared_keys": len(shared),
        "shared_addresses_match_data": addresses_match_data,
        "all_length_24": length_ok,
        "all_integers": int_ok,
        "wrong_length": wrong_length,
        "not_in_leech": not_in_lattice,
        "norm2_divisible_by_8": energy_exact,
        "all_in_leech": not_in_lattice == 0 and wrong_length == 0,
    }


def _move_corpus_report(codebook_entries: int) -> Tuple[Dict[str, object],
                                                         Dict[str, object]]:
    document = _load_json(OUT_CORPUS)
    summary = _load_json(OUT_SUMMARY)
    raw_moves = document.get("moves", {})
    sequences = document.get("sequences", [])
    ids = list(raw_moves)
    expected_ids = [f"m{i:05d}" for i in range(len(raw_moves))]
    ids_contiguous = sorted(ids) == expected_ids and len(ids) == 80361

    vectors: Dict[str, Tuple[int, ...]] = {}
    length_ok = True
    int_ok = True
    for move_id, entry in raw_moves.items():
        vector = entry.get("vector") if isinstance(entry, dict) else None
        if not isinstance(vector, list) or len(vector) != 24:
            length_ok = False
            vectors[move_id] = ()
            continue
        if any(not isinstance(x, int) or isinstance(x, bool) for x in vector):
            int_ok = False
        vectors[move_id] = tuple(int(x) for x in vector)

    counts: Counter = Counter()
    total_moves = 0
    for sequence in sequences:
        total_moves += len(sequence)
        counts.update(sequence)
    missing_refs = sorted(ref for ref in counts if ref not in raw_moves)
    not_in_lattice = sum(
        1 for vector in vectors.values()
        if len(vector) == 24 and not leech2.in_leech(vector))
    distinct_vectors = len({v for v in vectors.values() if len(v) == 24})
    corpus_bytes = OUT_CORPUS.stat().st_size
    computed = {
        "source_files": len(sequences),
        "source_tokens": total_moves + len(sequences),
        "inventory_parts": codebook_entries,
        "addresses": codebook_entries,
        "move_files": len(sequences),
        "distinct_moves": len(vectors),
        "total_moves": total_moves,
        "corpus_bytes": corpus_bytes,
    }
    summary_match = {
        key: summary.get(key) == value for key, value in computed.items()
    }
    elapsed = summary.get("elapsed_seconds")
    provenance = str(document.get("provenance", ""))
    structure = {
        "schema": document.get("schema"),
        "schema_ok": document.get("schema") == "cent-move-corpus/1",
        "provenance_mentions_442": "442 .lean files" in provenance,
        "moves": len(raw_moves),
        "sequences": len(sequences),
        "total_occurrences": total_moves,
        "distinct_vectors": distinct_vectors,
        "referenced_ids": len(counts),
        "missing_references": len(missing_refs),
        "first_id": ids[0] if ids else None,
        "last_id": sorted(ids)[-1] if ids else None,
        "ids_contiguous": ids_contiguous,
        "all_length_24": length_ok,
        "all_integers": int_ok,
        "all_in_leech": not_in_lattice == 0 and length_ok,
        "not_in_leech": not_in_lattice,
        "corpus_bytes": corpus_bytes,
        "stored_summary": {
            "source_files": summary.get("source_files"),
            "source_tokens": summary.get("source_tokens"),
            "inventory_parts": summary.get("inventory_parts"),
            "addresses": summary.get("addresses"),
            "move_files": summary.get("move_files"),
            "distinct_moves": summary.get("distinct_moves"),
            "total_moves": summary.get("total_moves"),
            "corpus_bytes": summary.get("corpus_bytes"),
            "elapsed_seconds": elapsed,
        },
        "computed_summary": computed,
        "summary_match": summary_match,
        "summary_matches": all(summary_match.values()),
        "source_tokens_is_total_plus_files":
            summary.get("source_tokens") == total_moves + len(sequences),
        "elapsed_seconds_refused": isinstance(elapsed, str),
    }
    raw = {
        "vectors": vectors,
        "counts": counts,
        "sequences": sequences,
        "total_moves": total_moves,
    }
    return structure, raw


def _f2_rank(words: Sequence[int]) -> int:
    pivots: Dict[int, int] = {}
    for word in words:
        while word:
            high = word.bit_length() - 1
            if high in pivots:
                word ^= pivots[high]
            else:
                pivots[high] = word
                break
    return len(pivots)


def _class_report(vectors: Dict[str, Tuple[int, ...]],
                  counts: Counter,
                  sequences: Sequence[Sequence[str]]) -> Dict[str, object]:
    classes = {vector: leech2.class_of(vector)
               for vector in set(vectors.values()) if len(vector) == 24}
    words = list(classes.values())
    zero_class = [vector for vector, word in classes.items() if word == 0]
    zero_vector = (0,) * 24
    zero_occurrences = sum(
        counts[move_id] for move_id, vector in vectors.items()
        if classes.get(vector) == 0)
    homomorphism_failures = 0
    for sequence in sequences:
        xor = 0
        summed = [0] * 24
        for move_id in sequence:
            vector = vectors[move_id]
            xor ^= classes[vector]
            for index in range(24):
                summed[index] += vector[index]
        if leech2.class_of(summed) != xor:
            homomorphism_failures += 1
    return {
        "distinct_moves": len(classes),
        "distinct_class_words": len(set(words)),
        "f2_rank": _f2_rank(list(set(words))),
        "zero_class_distinct": len(zero_class),
        "zero_class_is_zero_vector":
            len(zero_class) == 1 and zero_class[0] == zero_vector,
        "zero_class_occurrences": zero_occurrences,
        "homomorphism_sequences": len(sequences),
        "homomorphism_failures": homomorphism_failures,
        "classes": classes,
    }


def _class_type(cls: int, q: int, type2: frozenset) -> int:
    if cls == 0:
        return 0
    if cls in type2:
        return 2
    if q == 1:
        return 3
    return 4


def _type_report(vectors: Dict[str, Tuple[int, ...]],
                 counts: Counter, classes: Dict[Tuple[int, ...], int],
                 sequences_total: int) -> Dict[str, object]:
    type2 = leech2.type2_classes()
    type_distinct: Counter = Counter()
    type_weighted: Counter = Counter()
    q_mismatches = 0
    vector_counts: Counter = Counter()
    for move_id, count in counts.items():
        vector_counts[vectors[move_id]] += count
    for vector, occurrences in vector_counts.items():
        cls = classes[vector]
        norm = _norm2(vector)
        q = (norm // 16) % 2
        if q != leech2.q_form(cls):
            q_mismatches += 1
        kind = _class_type(cls, q, type2)
        type_distinct[kind] += 1
        type_weighted[kind] += occurrences
    type_map = {vector: _class_type(classes[vector],
                                    (_norm2(vector) // 16) % 2, type2)
                for vector in classes}
    return {
        "type2_classes": len(type2),
        "distinct_census": {key: type_distinct[key]
                            for key in sorted(type_distinct)},
        "weighted_census": {key: type_weighted[key]
                            for key in sorted(type_weighted)},
        "q_mismatches": q_mismatches,
        "distinct_total": sum(type_distinct.values()),
        "weighted_total": sum(type_weighted.values()),
        "sequences_total": sequences_total,
        "type_map": type_map,
    }


def _round_nearest(frac: Fraction, scale: int = 1) -> int:
    numerator = frac.numerator * scale
    denominator = frac.denominator
    return (2 * numerator + denominator) // (2 * denominator)


def _stats_report(vectors: Dict[str, Tuple[int, ...]],
                  counts: Counter, type_map: Dict[Tuple[int, ...], int]
                  ) -> Dict[str, object]:
    vector_counts: Counter = Counter()
    for move_id, count in counts.items():
        vector_counts[vectors[move_id]] += count
    norms = sorted(_norm2(vector) for vector in vector_counts)
    distinct_total = len(norms)
    mean = Fraction(sum(norms), distinct_total)
    if distinct_total % 2:
        median = Fraction(norms[distinct_total // 2])
    else:
        median = Fraction(
            norms[distinct_total // 2 - 1] + norms[distinct_total // 2], 2)
    weighted_mean = Fraction(
        sum(_norm2(vector) * count for vector, count in vector_counts.items()),
        sum(vector_counts.values()))
    ordered = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    top5 = []
    for move_id, count in ordered[:5]:
        vector = vectors[move_id]
        top5.append({
            "id": move_id,
            "count": count,
            "norm2": _norm2(vector),
            "type": type_map[vector],
        })
    top50_sum = sum(count for _, count in ordered[:50])
    top50_share = Fraction(top50_sum, sum(counts.values()))
    mean_rounded = _round_nearest(mean)
    median_rounded = _round_nearest(median)
    top50_percent = _round_nearest(top50_share, 100)
    demo_match = (
        tuple(item["count"] for item in top5) == DEMO_TOP5_COUNTS
        and tuple(item["type"] for item in top5) == DEMO_TOP5_TYPES
        and tuple(item["norm2"] for item in top5) == DEMO_TOP5_NORMS
        and mean_rounded == DEMO_MEAN
        and median_rounded == DEMO_MEDIAN
        and top50_percent == DEMO_TOP50_PERCENT
    )
    return {
        "distinct_moves": distinct_total,
        "mean_norm2": str(mean),
        "mean_norm2_rounded": mean_rounded,
        "median_norm2": str(median),
        "median_norm2_rounded": median_rounded,
        "weighted_mean_norm2": str(weighted_mean),
        "top50_occurrences": top50_sum,
        "top50_share": str(top50_share),
        "top50_percent_rounded": top50_percent,
        "top5": top5,
        "demo_expected": {
            "mean": DEMO_MEAN,
            "median": DEMO_MEDIAN,
            "top50_percent": DEMO_TOP50_PERCENT,
            "top5_counts": list(DEMO_TOP5_COUNTS),
            "top5_types": list(DEMO_TOP5_TYPES),
            "top5_norms": list(DEMO_TOP5_NORMS),
        },
        "matches_demo": demo_match,
    }


def _supplied_static() -> Dict[str, object]:
    files = sorted(ITEM.rglob("*.py"))
    parse_errors: List[str] = []
    float_literals = 0
    float_calls = 0
    numpy_files: List[str] = []
    scipy_files: List[str] = []
    random_files: List[str] = []
    kdtree_files: List[str] = []
    svd_files: List[str] = []
    float_imports: List[str] = []
    for path in files:
        relative = path.relative_to(ITEM).as_posix()
        source = path.read_text(encoding="utf-8")
        try:
            tree = ast.parse(source)
        except SyntaxError:
            parse_errors.append(relative)
            continue
        imports = set()
        for node in ast.walk(tree):
            if isinstance(node, ast.Import):
                imports.update(alias.name.split(".")[0] for alias in node.names)
            elif isinstance(node, ast.ImportFrom) and node.module:
                imports.add(node.module.split(".")[0])
            if (isinstance(node, ast.Constant)
                    and isinstance(node.value, float)
                    and not isinstance(node.value, bool)):
                float_literals += 1
            if (isinstance(node, ast.Call)
                    and isinstance(node.func, ast.Name)
                    and node.func.id == "float"):
                float_calls += 1
        if "numpy" in imports:
            numpy_files.append(relative)
        if "scipy" in imports:
            scipy_files.append(relative)
        if "numpy" in imports or "scipy" in imports:
            float_imports.append(relative)
        if "default_rng" in source or "np.random" in source:
            random_files.append(relative)
        if "cKDTree" in source:
            kdtree_files.append(relative)
        if "svd" in source.lower():
            svd_files.append(relative)
    return {
        "python_files": len(files),
        "parse_errors": parse_errors,
        "all_parse": len(parse_errors) == 0 and len(files) == 14,
        "float_literals": float_literals,
        "float_calls": float_calls,
        "numpy_files": numpy_files,
        "scipy_files": scipy_files,
        "inexact_import_files": float_imports,
        "random_files": random_files,
        "kdtree_files": kdtree_files,
        "svd_files": svd_files,
    }


def _self_static() -> Dict[str, object]:
    tree = ast.parse(Path(__file__).read_text(encoding="utf-8"))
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
    return {
        "float_literals": literals,
        "float_calls": calls,
        "float_sites": literals + calls,
        "inexact_imports": sorted(
            name for name in imports
            if name in {"numpy", "scipy", "statistics", "decimal", "random"}),
        "imports_supplied": False,
    }


def _refusals() -> Dict[str, object]:
    return {
        "svd_embedding_refused": True,
        "kdtree_correction_refused": True,
        "random_corruption_refused": True,
        "closure_null_refused": True,
        "elapsed_seconds_refused": True,
        "old_442_file_snapshot_refused": True,
        "demo_percentages_refused": True,
        "held_checks_run": False,
        "lean_verified": False,
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """The read-only exact audit of folder 3_leech_bridge; marks F1-F8 first."""
    folder = folder_snapshot()
    codebook = _codebook_report()
    structure, raw = _move_corpus_report(codebook["entries"])
    vectors = raw["vectors"]
    counts = raw["counts"]
    sequences = raw["sequences"]
    classes_report = _class_report(vectors, counts, sequences)
    classes = classes_report.pop("classes")
    type_report = _type_report(vectors, counts, classes,
                               structure["sequences"])
    type_map = type_report.pop("type_map")
    stats = _stats_report(vectors, counts, type_map)
    static = _supplied_static()
    self_static = _self_static()
    refusals = _refusals()

    expected_types = {0: 1, 2: 526, 3: 39992, 4: 39842}
    met = {
        "F1": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0),
        "F2": (codebook["entries"] == 39992
               and codebook["distinct_addresses"] == 39992
               and bool(codebook["keys_equal_data"])
               and codebook["shared_keys"] == 39992
               and bool(codebook["shared_addresses_match_data"])
               and bool(codebook["all_in_leech"])
               and bool(codebook["all_integers"])
               and codebook["not_in_leech"] == 0
               and codebook["wrong_length"] == 0),
        "F3": (bool(structure["schema_ok"])
               and bool(structure["provenance_mentions_442"])
               and bool(structure["ids_contiguous"])
               and structure["moves"] == 80361
               and structure["sequences"] == 442
               and structure["total_occurrences"] == 1487183
               and structure["distinct_vectors"] == 80361
               and structure["referenced_ids"] == 80361
               and structure["missing_references"] == 0
               and bool(structure["all_in_leech"])
               and bool(structure["all_integers"])
               and bool(structure["summary_matches"])
               and bool(structure["source_tokens_is_total_plus_files"])),
        "F4": (classes_report["distinct_class_words"] == 63257
               and classes_report["f2_rank"] == 24
               and classes_report["zero_class_distinct"] == 1
               and bool(classes_report["zero_class_is_zero_vector"])
               and classes_report["zero_class_occurrences"] == 8824
               and classes_report["homomorphism_sequences"] == 442
               and classes_report["homomorphism_failures"] == 0),
        "F5": (type_report["type2_classes"] == 98280
               and type_report["distinct_census"] == expected_types
               and type_report["q_mismatches"] == 0
               and type_report["distinct_total"] == 80361
               and type_report["weighted_total"] == 1487183),
        "F6": (bool(stats["matches_demo"])
               and stats["top50_occurrences"] == 581288
               and stats["mean_norm2"] == "17509696/26787"
               and stats["median_norm2"] == "592"),
        "F7": (bool(static["all_parse"])
               and self_static["float_sites"] == 0
               and self_static["inexact_imports"] == []
               and not self_static["imports_supplied"]
               and all(value is True for key, value in refusals.items()
                       if key not in ("held_checks_run", "lean_verified"))
               and refusals["held_checks_run"] is False
               and refusals["lean_verified"] is False),
        "F8": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "codebook": codebook,
        "corpus": structure,
        "class_map": classes_report,
        "class_types": type_report,
        "stats": stats,
        "static": static,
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
