"""Folder ``01/`` of ``catenary_hodge_package``, audited exactly.

Reads the supplied folder read-only and separates its exact finite claims from
its sampled, fitted and constructed ones.  The audit uses the tree's own Golay
and ternary Golay substrate, integer and :class:`fractions.Fraction` arithmetic
only, and no supplied Python module is imported.

Marks F1-F8 are declared in ``studies/CATENARY_FOLDER_ONE_STUDY.md`` before
this module exists.  The result is reached by ``tool catenary folder one`` and
``tools catenary-folder-one``.

*Created 21 December 2026 (Phase 421).*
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

from . import ghost_census as G
from . import golay_paley as GP
from . import mog as M

__all__ = ["ITEM", "EXPECTED_SNAPSHOT", "folder_snapshot", "audit"]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "catenary_hodge_package" / "01")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 39,
    "bytes": 1221823,
    "python": 21,
    "json": 7,
    "png": 6,
    "markdown": 2,
    "ds_store": 3,
    "sha256": "7a29440f90b5aca0e96699d178a624b46552d2cab330f94286759e70095c97a5",
}

RESULT_FILES = (
    "module1_catenary_ladder.json",
    "module2_ghost_states.json",
    "module3_z4_projection.json",
    "module4_dispersion.json",
    "module5_leech_harmonic.json",
    "capstone_master_system.json",
)

GRAY: Tuple[Tuple[int, int], ...] = (
    (0, 0), (0, 1), (1, 1), (1, 0),
)
GRAY_INV = {pair: symbol for symbol, pair in enumerate(GRAY)}


def _popcount(value: int) -> int:
    return bin(value).count("1")


def _comb(n: int, k: int) -> int:
    if k < 0 or k > n:
        return 0
    k = min(k, n - k)
    numerator = 1
    denominator = 1
    for i in range(1, k + 1):
        numerator *= n - k + i
        denominator *= i
    return numerator // denominator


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
        if path.name == ".DS_Store":
            counts["ds_store"] += 1
        elif path.suffix == ".py":
            counts["python"] += 1
        elif path.suffix == ".json":
            counts["json"] += 1
        elif path.suffix == ".png":
            counts["png"] += 1
        elif path.suffix in (".md", ".markdown"):
            counts["markdown"] += 1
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
        "png": counts["png"],
        "markdown": counts["markdown"],
        "ds_store": counts["ds_store"],
        "other": counts["other"],
        "sha256": digest.hexdigest(),
        "cache_files": cache_files,
        "no_cache": not cache_files,
    }
    got["matches_recorded"] = all(
        got[key] == value for key, value in EXPECTED_SNAPSHOT.items())
    return got


def _stored(name: str) -> Dict[str, object]:
    text = (ITEM / "results" / name).read_text(encoding="utf-8")
    return json.loads(text, parse_float=str)


def _item_ternary_block() -> Tuple[Tuple[int, ...], ...]:
    source = (ITEM / "catenary_hodge" / "engines" / "ladder.py").read_text(
        encoding="utf-8")
    for node in ast.parse(source).body:
        targets: Sequence[ast.AST] = ()
        value = None
        if isinstance(node, ast.Assign):
            targets = node.targets
            value = node.value
        elif isinstance(node, ast.AnnAssign):
            targets = (node.target,)
            value = node.value
        if (value is not None
                and any(isinstance(target, ast.Name)
                        and target.id == "B12_TERNARY"
                        for target in targets)):
            raw = ast.literal_eval(value)
            return tuple(tuple(int(x) for x in row) for row in raw)
    raise ValueError("B12_TERNARY not found in supplied ladder.py")


def _span_masks(rows: Sequence[int]) -> Tuple[int, ...]:
    words = {0}
    for row in rows:
        words |= {word ^ row for word in tuple(words)}
    return tuple(sorted(words))


def _enum_weights(weights: Sequence[int]) -> Dict[int, int]:
    counts = Counter(weights)
    return dict(sorted(counts.items()))


def _weight_enum(words: Sequence[int]) -> Dict[int, int]:
    return _enum_weights([_popcount(word) for word in words])


def _and_closure(words: Sequence[int]) -> Tuple[int, int]:
    wordset = set(words)
    hits = sum(1 for a in words for b in words if (a & b) in wordset)
    return hits, len(words) ** 2


def _ladder(stored_rows: List[Dict[str, object]]) -> Dict[str, object]:
    rows4 = [5, 10]
    words4 = _span_masks(rows4)
    we4 = _weight_enum(words4)
    and4 = _and_closure(words4)

    rows8 = []
    for i in range(4):
        row = [1 if j == i else 0 for j in range(4)] + [
            0 if j == i else 1 for j in range(4)]
        rows8.append(sum(bit << j for j, bit in enumerate(row)))
    words8 = _span_masks(rows8)
    we8 = _weight_enum(words8)
    and8 = _and_closure(words8)

    item_block = _item_ternary_block()
    matrix_matches_tree = item_block == GP.TERNARY_BLOCK
    ternary_report = GP.ternary_report()["extended"]
    ternary_words = GP.ternary_codewords(GP.TERNARY_BLOCK)
    ternary_we = _enum_weights(
        [sum(1 for x in word if x) for word in ternary_words])
    ternary_set = set(ternary_words)
    add_hits = 0
    xor_hits = 0
    and_hits = 0
    for a in ternary_words:
        for b in ternary_words:
            if tuple((x + y) % 3 for x, y in zip(a, b)) in ternary_set:
                add_hits += 1
            if tuple(x ^ y for x, y in zip(a, b)) in ternary_set:
                xor_hits += 1
            if tuple(x & y for x, y in zip(a, b)) in ternary_set:
                and_hits += 1
    ternary_total = len(ternary_words) ** 2

    rows14 = [
        sum(1 << j for j in range(14) if M.GOLAY.G[i][j])
        for i in range(7)
    ]
    words14 = _span_masks(rows14)
    we14 = _weight_enum(words14)
    and14 = _and_closure(words14)

    hodge = G.hodge_audit()
    golay_ring = hodge["ring"]
    words24 = M.GOLAY_MASKS
    we24 = M.GOLAY.weight_enumerator()

    computed_we = {
        "[4,2,2]": we4,
        "[8,4,4]": we8,
        "[12,6,6]": ternary_we,
        "[14,7,2]": we14,
        "[24,12,8]": we24,
    }
    stored_we = {
        str(row["code"]): {int(k): int(v)
                           for k, v in row["weight_enumerator"].items()}
        for row in stored_rows
    }
    return {
        "4_2_2": {
            "code": "[4,2,2]", "words": len(words4), "d": 2,
            "weight_enumerator": we4,
            "and_in_code": and4[0], "and_total": and4[1],
            "and_rate": str(Fraction(and4[0], and4[1])),
        },
        "8_4_4": {
            "code": "[8,4,4]", "words": len(words8), "d": 4,
            "weight_enumerator": we8,
            "and_in_code": and8[0], "and_total": and8[1],
            "and_rate": str(Fraction(and8[0], and8[1])),
        },
        "12_6_6": {
            "code": "[12,6,6]", "field": "GF(3)",
            "words": len(ternary_words), "d": 6,
            "weight_enumerator": ternary_we,
            "tree_report": ternary_report,
            "matrix_matches_tree": matrix_matches_tree,
            "add_in_code": add_hits, "add_total": ternary_total,
            "add_rate": str(Fraction(add_hits, ternary_total)),
            "bitwise_xor_hits": xor_hits,
            "bitwise_xor_rate": str(Fraction(xor_hits, ternary_total)),
            "bitwise_and_hits": and_hits,
            "bitwise_and_rate": str(Fraction(and_hits, ternary_total)),
        },
        "14_7": {
            "code": "[14,7,2]", "words": len(words14), "d": 2,
            "weight_enumerator": we14,
            "and_in_code": and14[0], "and_total": and14[1],
            "and_rate": str(Fraction(and14[0], and14[1])),
        },
        "24_12_8": {
            "code": "[24,12,8]", "words": len(words24), "d": 8,
            "weight_enumerator": we24,
            "and_in_code": int(golay_ring["and_in_code"]),
            "and_total": int(golay_ring["and_total"]),
            "and_rate": str(golay_ring["and_rate"]),
        },
        "stored_enumerators": stored_we,
        "stored_enumerators_match": stored_we == computed_we,
        "stored_rows": {
            str(row["code"]): {
                "d_over_n": row["d_over_n"],
                "beta_xor": row["beta_xor"],
                "beta_and": row["beta_and"],
                "beta_proj": row["beta_proj"],
                "integrated_curvature": row["integrated_curvature"],
                "n_codewords": row["n_codewords"],
            }
            for row in stored_rows
        },
    }


def _gray_and_projection(stored3: Dict[str, object]) -> Dict[str, object]:
    images = set(GRAY)
    symbol_round_trip = all(GRAY[GRAY_INV[pair]] == pair for pair in GRAY)
    isometry_pairs = 0
    for a in range(4):
        for b in range(4):
            lee = min((a - b) % 4, (b - a) % 4)
            hamming = sum(x != y for x, y in zip(GRAY[a], GRAY[b]))
            if lee == hamming:
                isometry_pairs += 1

    projections = Counter()
    for mask in M.GOLAY_MASKS:
        projections[(
            _popcount(mask & 0xFF),
            _popcount((mask >> 8) & 0xFF),
            _popcount((mask >> 16) & 0xFF),
        )] += 1
    unique = len(projections)
    nrci = stored3.get("nrci_field", {})
    trace = nrci.get("trace_g")
    try:
        trace_zero = Fraction(str(trace)) == 0
    except (ValueError, ZeroDivisionError):
        trace_zero = False
    improvement = str(stored3.get("improvement_factor_min_over_and"))
    return {
        "gray": {
            "bijection": images == {(0, 0), (0, 1), (1, 0), (1, 1)},
            "symbol_round_trip": symbol_round_trip,
            "symbols": 4,
            "isometry_pairs": isometry_pairs,
            "isometry_total": 16,
            "lee_isometry": isometry_pairs == 16,
            "all_vectors_by_symbol_bijection": (
                images == {(0, 0), (0, 1), (1, 0), (1, 1)}
                and symbol_round_trip),
            "stored_round_trip_ok": bool(stored3.get("gray_round_trip_ok")),
        },
        "projections": {
            "unique_projections": unique,
            "sum_counts": sum(projections.values()),
            "blocks": [8, 8, 8],
            "stored_unique": stored3.get("unique_projections"),
            "stored_matches": unique == stored3.get("unique_projections"),
        },
        "stored": {
            "gf2_and_closure": stored3.get("gf2_and_closure"),
            "z4_additive_closure": stored3.get("z4_additive_closure"),
            "z4_min_closure": stored3.get("z4_min_closure"),
            "improvement_factor_min_over_and": improvement,
            "improvement_below_2": Fraction(improvement) < 2,
            "verdict": stored3.get("verdict"),
            "nrci_field_mean": nrci.get("nrci_field_mean"),
            "nrci_field_min": nrci.get("nrci_field_min"),
            "nrci_field_max": nrci.get("nrci_field_max"),
            "nrci_field_std": nrci.get("nrci_field_std"),
            "trace_g": trace,
            "trace_zero": trace_zero,
            "non_zero_curvature": nrci.get("non_zero_curvature"),
        },
        "sample_note": (
            "stored module3 closure rates are samples (default 500 pairs, "
            "seed 42); they are read as stored and not retaken"),
    }


def _midpoint(ns: Sequence[int], vals: Sequence[Fraction]) -> Fraction:
    best_abs = None
    best_mid = Fraction(ns[0]) if ns else Fraction(0)
    for i in range(len(ns) - 1):
        slope = (vals[i + 1] - vals[i]) / (ns[i + 1] - ns[i])
        magnitude = abs(slope)
        if best_abs is None or magnitude > best_abs:
            best_abs = magnitude
            best_mid = Fraction(ns[i] + ns[i + 1], 2)
    return best_mid


def _n_c(stored_rows: List[Dict[str, object]],
         stored_n_c: Dict[str, object]) -> Dict[str, object]:
    ns = [int(row["n"]) for row in stored_rows]
    dn = [Fraction(str(row["d_over_n"])) for row in stored_rows]
    beta_and = [Fraction(str(row["beta_and"])) for row in stored_rows]
    beta_proj = [Fraction(str(row["beta_proj"])) for row in stored_rows]
    computed = {
        "from_d_over_n": str(_midpoint(ns, dn)),
        "from_beta_and": str(_midpoint(ns, beta_and)),
        "from_beta_proj": str(_midpoint(ns, beta_proj)),
    }
    stored = {key: str(Fraction(str(value)))
              for key, value in stored_n_c.items()}
    return {
        "computed": computed,
        "stored": stored,
        "all_match": computed == stored,
        "criterion": (
            "midpoint of the steepest adjacent-table slope; the stored "
            "beta_proj rate is sampled on 50 projections and the ladder has "
            "five rungs; this is table geometry, not a derived dimension law"),
    }


def _module2() -> Dict[str, object]:
    stored = _stored("module2_ghost_states.json")
    census = G.report()
    identity = census["identity"]
    tree = census["tree"]
    octads = tree.get("octads", {})
    return {
        "stored": {
            "noise_zero_count": stored["noise_zero_count"],
            "codewords_in_noise_zero": stored["codewords_in_noise_zero"],
            "ghost_count": stored["ghost_count"],
            "perm_used": stored["perm_used"],
            "cardinalities_match_lpp": stored["cardinalities_match_lpp"],
            "expected_counts_lpp": stored["expected_counts_lpp"],
            "mean_ghost_radius": stored["mean_ghost_radius"],
            "mean_random_radius": stored["mean_random_radius"],
            "ghost_radius_lower_than_random":
                stored["ghost_radius_lower_than_random"],
            "octad_verdict": stored["octad_chi2"]["verdict"],
            "octad_chi2": stored["octad_chi2"]["chi2"],
            "octad_dof": stored["octad_chi2"]["dof"],
            "snap_orbit_convergence_rate":
                stored["snap_orbit"]["convergence_rate"],
            "verdict": stored["verdict"],
        },
        "identity": {
            "noise_zero": identity["noise_zero"],
            "codewords": identity["codewords"],
            "ghosts": identity["ghosts"],
            "ghost_mean": identity["ghost_distance"]["mean"],
            "ghost_radius": identity["ghost_distance"]["minimum"],
        },
        "tree": {
            "noise_zero": tree["noise_zero"],
            "codewords": tree["codewords"],
            "ghosts": tree["ghosts"],
            "ghost_mean": tree["ghost_distance"]["mean"],
            "random_mean": tree["random_control"]["mean"],
            "distance_lower_than_random":
                bool(tree["random_control"]["distance_lower_than_random"]),
            "octad_hits": len(octads.get("hits", [])),
            "octad_chi2": octads.get("chi2"),
            "octad_dof": octads.get("dof"),
            "octad_non_uniform_at_1pc": bool(octads.get("non_uniform_at_1pc")),
        },
        "stored_matches_identity": (
            stored["noise_zero_count"] == identity["noise_zero"]
            and stored["codewords_in_noise_zero"] == identity["codewords"]
            and stored["ghost_count"] == identity["ghosts"]
            and stored["perm_used"] == "identity"),
        "stored_lower_than_random": bool(
            stored["ghost_radius_lower_than_random"]),
    }


def _energy_and_capstone(stored4: Dict[str, object],
                         stored_cap: Dict[str, object]) -> Dict[str, object]:
    zero = sum(1 for mask in M.GOLAY_MASKS
               if M.GOLAY.syndrome_int(mask) == 0)
    nonzero_zero = sum(1 for mask in M.GOLAY_MASKS
                       if mask and M.GOLAY.syndrome_int(mask) == 0)
    hgt_zero = all(
        sum(M.GOLAY.H[i][k] * M.GOLAY.G[j][k] for k in range(24)) % 2 == 0
        for i in range(12) for j in range(12))
    octads = M.OCTAD_MASKS
    intersection_weights = sorted({
        _popcount(a & b) for a in octads for b in octads
    })
    d2 = stored_cap["d_squared_zero_axiom"]
    counts = stored_cap["mapping_count"]
    return {
        "codewords": len(M.GOLAY_MASKS),
        "zero_energy_codewords": zero,
        "nonzero_codewords_zero_energy": nonzero_zero,
        "H_GT_zero_mod2": hgt_zero,
        "octad_intersection_weights": intersection_weights,
        "octad_subset_of_0248": set(intersection_weights) <= {0, 2, 4, 8},
        "stored4": {
            "push9_alignment_ok": stored4["push9_alignment_ok"],
            "zero_energy_codewords": stored4["zero_energy_codewords"],
            "total_codewords": stored4["total_codewords"],
            "energy_matches": (
                stored4["zero_energy_codewords"] == zero
                and stored4["total_codewords"] == len(M.GOLAY_MASKS)),
        },
        "stored_capstone": {
            "axis_1_form_degree": len(stored_cap["axis_1_form_degree"]),
            "axis_2_projection_kernels": len(
                stored_cap["axis_2_projection_kernels"]),
            "axis_3_substrate_hierarchy": len(
                stored_cap["axis_3_substrate_hierarchy"]),
            "rosetta_entries": len(stored_cap["rosetta_stone"]),
            "total_3axis_cells": counts["total_3axis_cells"],
            "H_GT_zero_mod2": d2["H_GT_zero_mod2"],
            "all_codewords_zero_syndrome":
                d2["all_codewords_zero_syndrome"],
            "n_codewords_tested": d2["n_codewords_tested"],
            "octad_intersection_weights":
                list(d2["octad_intersection_weights"]),
            "steiner_intersection_subset_of_0248":
                d2["steiner_intersection_subset_of_0248"],
            "d_squared_zero_axiom_holds": d2["d_squared_zero_axiom_holds"],
        },
    }


def _stored_fits(stored3: Dict[str, object], stored4: Dict[str, object],
                 stored5: Dict[str, object],
                 stored_ladder: Dict[str, object],
                 stored_rows: List[Dict[str, object]]) -> Dict[str, object]:
    n_c_parsed = {
        key: str(Fraction(str(value)))
        for key, value in stored_ladder.get("n_c", {}).items()
    } if isinstance(stored_ladder.get("n_c"), dict) else {}
    r2_e2 = stored4["dispersion_fit"]["r_squared_E2_vs_RHS"]
    r2_e = stored4["dispersion_fit"]["r_squared_E_vs_RHS"]
    r2_fail = (Fraction(str(r2_e2)) < Fraction(95, 100)
               and Fraction(str(r2_e)) < Fraction(95, 100))
    bsc = stored4["bsc_melting"]["T_c_decode_below_0p50"]
    bsc_band = Fraction(str(bsc)) < Fraction(1, 6)
    leech = stored5
    bridge = leech["ternary_binary_bridge"]
    stored_ternary_we = {
        int(key): int(value) for key, value in bridge["ternary_we"].items()
    }
    tree_ternary_we = {
        int(key): int(value)
        for key, value in GP.ternary_report()["extended"][
            "weight_distribution"].items()
    }
    first12 = Counter(
        sum((mask >> i) & 1 for i in range(12))
        for mask in M.GOLAY_MASKS)
    binomial = {k: _comb(12, k) for k in range(13)}
    stored_first12 = {
        int(key): int(value)
        for key, value in bridge["binary_first12_we"].items()
    }
    verdict = str(leech.get("verdict", ""))
    return {
        "n_c": _n_c(stored_rows, n_c_parsed),
        "z4": {
            "improvement_factor_min_over_and":
                stored3.get("improvement_factor_min_over_and"),
            "fails_2x": (
                Fraction(str(stored3.get("improvement_factor_min_over_and")))
                < 2),
            "verdict": stored3.get("verdict"),
        },
        "dispersion": {
            "r_squared_E2_vs_RHS": r2_e2,
            "r_squared_E_vs_RHS": r2_e,
            "falsified_below_0_95": r2_fail,
            "residual_mean": stored4["dispersion_fit"].get("residual_mean"),
            "residual_std": stored4["dispersion_fit"].get("residual_std"),
            "n_samples": stored4["dispersion_fit"].get("n_samples"),
            "verdict": stored4.get("verdict"),
        },
        "bsc": {
            "T_c_decode_below_0p50": bsc,
            "T_c_nrci_below_0p60":
                stored4["bsc_melting"].get("T_c_nrci_below_0p60"),
            "scan_points": len(stored4["bsc_melting"].get("scan_points", [])),
            "below_d_over_2n": bsc_band,
            "stored_sample": True,
        },
        "leech": {
            "n_leech_points": leech.get("n_leech_points"),
            "full_kissing_shell": 196560,
            "is_full_shell": leech.get("n_leech_points") == 196560,
            "n_sphere_points": leech.get("n_sphere_points"),
            "top3_eigenvalues": leech.get("top3_eigenvalues"),
            "top3_isotropic_stored": leech.get("top3_isotropic"),
            "verdict_says_isotropic":
                "has isotropic top-3 eigenvalues" in verdict,
            "verdict_contradiction": (
                leech.get("top3_isotropic") is False
                and "has isotropic top-3 eigenvalues" in verdict),
            "power_fraction_below_Y":
                leech["harmonic_spectrum"].get("power_fraction_below_Y"),
            "peaks": leech["harmonic_spectrum"].get("peaks"),
            "stored_verdict": verdict,
            "ternary_we_stored": stored_ternary_we,
            "ternary_we_tree": tree_ternary_we,
            "ternary_we_matches": stored_ternary_we == tree_ternary_we,
            "binary_first12_matches_binomial":
                stored_first12 == binomial,
            "stored_ternary_binary_match":
                bool(bridge.get("ternary_binary_match")),
            "taken_as_physical": False,
        },
        "ubp": {
            "taken_as_physical": False,
            "note": (
                "Y, w, L, U_e, NRCI, BSC temperature and integrated "
                "curvature are constructed or float readings and are not "
                "taken; the exact identities Y*Y_INV = 1 and L = w/13 do "
                "not make them derived laws"),
        },
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """The read-only exact audit of folder 01; marks F1-F8 first."""
    folder = folder_snapshot()
    stored1 = _stored("module1_catenary_ladder.json")
    stored3 = _stored("module3_z4_projection.json")
    stored4 = _stored("module4_dispersion.json")
    stored5 = _stored("module5_leech_harmonic.json")
    stored_cap = _stored("capstone_master_system.json")
    stored_rows = stored1["ladder_rows"]

    ladder = _ladder(stored_rows)
    gray = _gray_and_projection(stored3)
    module2 = _module2()
    energy = _energy_and_capstone(stored4, stored_cap)
    fits = _stored_fits(stored3, stored4, stored5, stored1, stored_rows)

    t = ladder["12_6_6"]
    l4 = ladder["4_2_2"]
    l8 = ladder["8_4_4"]
    l14 = ladder["14_7"]
    l24 = ladder["24_12_8"]
    met = {
        "F1": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and folder["files"] == 39
               and folder["python"] == 21
               and folder["json"] == 7
               and folder["png"] == 6
               and folder["markdown"] == 2
               and folder["ds_store"] == 3),
        "F2": (l4["weight_enumerator"] == {0: 1, 2: 2, 4: 1}
               and l8["weight_enumerator"] == {0: 1, 4: 14, 8: 1}
               and t["weight_enumerator"] == {0: 1, 6: 264, 9: 440, 12: 24}
               and t["d"] == 6
               and bool(t["matrix_matches_tree"])
               and l14["weight_enumerator"] == {
                   0: 1, 2: 12, 3: 20, 4: 26, 5: 40, 6: 20, 7: 4, 8: 5}
               and l14["d"] == 2
               and l24["weight_enumerator"] == {
                   0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
               and bool(ladder["stored_enumerators_match"])),
        "F3": (l4["and_in_code"] == 16 and l4["and_total"] == 16
               and l8["and_in_code"] == 88 and l8["and_total"] == 256
               and l14["and_in_code"] == 5248 and l14["and_total"] == 16384
               and l24["and_in_code"] == 115648
               and l24["and_total"] == 16777216
               and t["add_in_code"] == t["add_total"] == 531441
               and t["bitwise_xor_hits"] == 3769
               and t["bitwise_and_hits"] == 32481),
        "F4": (bool(gray["gray"]["bijection"])
               and bool(gray["gray"]["lee_isometry"])
               and gray["gray"]["isometry_pairs"] == 16
               and bool(gray["gray"]["stored_round_trip_ok"])
               and gray["projections"]["unique_projections"] == 117
               and gray["projections"]["sum_counts"] == 4096
               and bool(gray["projections"]["stored_matches"])
               and bool(gray["stored"]["improvement_below_2"])),
        "F5": (energy["zero_energy_codewords"] == 4096
               and energy["nonzero_codewords_zero_energy"] == 4095
               and bool(energy["H_GT_zero_mod2"])
               and energy["octad_subset_of_0248"]
               and energy["octad_intersection_weights"] == [0, 2, 4, 8]
               and energy["stored4"]["energy_matches"]
               and energy["stored_capstone"]["axis_1_form_degree"] == 4
               and energy["stored_capstone"]["axis_2_projection_kernels"] == 4
               and energy["stored_capstone"]["axis_3_substrate_hierarchy"] == 5
               and energy["stored_capstone"]["rosetta_entries"] == 5
               and energy["stored_capstone"]["total_3axis_cells"] == 80
               and bool(energy["stored_capstone"][
                   "d_squared_zero_axiom_holds"])),
        "F6": (module2["identity"]["noise_zero"] == 262144
               and module2["identity"]["codewords"] == 128
               and module2["identity"]["ghosts"] == 262016
               and module2["tree"]["noise_zero"] == 262144
               and module2["tree"]["codewords"] == 2048
               and module2["tree"]["ghosts"] == 260096
               and bool(module2["stored_matches_identity"])
               and not module2["stored_lower_than_random"]
               and module2["stored"]["octad_verdict"] == "UNIFORM"
               and not module2["tree"]["octad_non_uniform_at_1pc"]),
        "F7": (fits["n_c"]["computed"]["from_d_over_n"] == "13"
               and fits["n_c"]["computed"]["from_beta_and"] == "6"
               and fits["n_c"]["computed"]["from_beta_proj"] == "13"
               and bool(fits["n_c"]["all_match"])
               and bool(fits["z4"]["fails_2x"])
               and bool(fits["dispersion"]["falsified_below_0_95"])
               and bool(fits["bsc"]["below_d_over_2n"])
               and fits["leech"]["top3_isotropic_stored"] is False
               and bool(fits["leech"]["verdict_contradiction"])
               and fits["leech"]["n_leech_points"] == 28936
               and not fits["leech"]["is_full_shell"]
               and bool(fits["leech"]["ternary_we_matches"])
               and bool(fits["leech"]["binary_first12_matches_binomial"])
               and fits["leech"]["stored_ternary_binary_match"] is False
               and not fits["ubp"]["taken_as_physical"]),
        "F8": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "ladder": ladder,
        "gray_and_projection": gray,
        "module2": module2,
        "energy_and_capstone": energy,
        "stored_fits": fits,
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
