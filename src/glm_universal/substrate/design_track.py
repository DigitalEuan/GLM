"""Folder ``design-track/`` of ``dimensions_aristotle``, audited exactly.

Reads the supplied folder read-only: the cyclic Golay benchmark, the sextet
mirror, the clarification and head-to-head records, the void records and the
census23 correction.  Finite combinatorial claims are re-derived in integers
and :class:`fractions.Fraction`; stored geometry and wall-clock counters are
named as stored records and refused as re-derived facts.  No supplied Python
module is imported and no supplied byte is changed.

Marks F1-F8 are declared in ``studies/DESIGN_TRACK_STUDY.md`` before this
module exists.  The result is reached by ``tool design track`` and
``tools design-track``.

*Created 21 December 2026 (Phase 423).*
"""
from __future__ import annotations

import ast
import csv
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import math
from collections import Counter, defaultdict
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from . import mog

__all__ = ["ITEM", "EXPECTED_SNAPSHOT", "folder_snapshot", "audit"]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "dimensions_aristotle" / "design-track")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 23,
    "bytes": 879674,
    "python": 4,
    "json": 5,
    "csv": 6,
    "markdown": 3,
    "text": 4,
    "html": 1,
    "other": 0,
    "sha256": "701f78bd8e9fdac17b5bcbba62f1ae2476a10b147117e87f3a3fa5daaec4e15d",
}

GENERATOR_MASK = ((1 << 0) | (1 << 1) | (1 << 5) | (1 << 6)
                  | (1 << 7) | (1 << 9) | (1 << 11))
GENERATOR_TEXT = "x^11+x^9+x^7+x^6+x^5+x+1"
ALL_ONES = (1 << 24) - 1
M24_ORDER = 244823040
OLD_M24_ORDER = 311351040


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
    counts: Counter = Counter()
    total_bytes = 0
    kinds = {
        ".py": "python",
        ".json": "json",
        ".csv": "csv",
        ".md": "markdown",
        ".txt": "text",
        ".html": "html",
    }
    for relative, path in pairs:
        data = path.read_bytes()
        total_bytes += len(data)
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
        counts[kinds.get(path.suffix, "other")] += 1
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
        "csv": counts["csv"],
        "markdown": counts["markdown"],
        "text": counts["text"],
        "html": counts["html"],
        "other": counts["other"],
        "sha256": digest.hexdigest(),
        "cache_files": cache_files,
        "no_cache": not cache_files,
    }
    got["matches_recorded"] = all(
        got[key] == value for key, value in EXPECTED_SNAPSHOT.items())
    return got


def _load_json(relative: str) -> Dict[str, object]:
    return json.loads((ITEM / relative).read_text(encoding="utf-8"),
                      parse_float=str)


def _read_csv(relative: str) -> List[Dict[str, str]]:
    with (ITEM / relative).open(newline="", encoding="utf-8") as handle:
        return list(csv.DictReader(handle))


def _poly_mod(value: int, divisor: int) -> int:
    while value and value.bit_length() >= divisor.bit_length():
        value ^= divisor << (value.bit_length() - divisor.bit_length())
    return value


def _poly_mul(left: int, right: int) -> int:
    result = 0
    while right:
        if right & 1:
            result ^= left
        right >>= 1
        left <<= 1
    return result


def _extend(word: int) -> int:
    return word | ((word.bit_count() & 1) << 23)


def _ceil_log2(value: int) -> int:
    bits = 0
    power = 1
    while power < value:
        power <<= 1
        bits += 1
    return bits


def _pct4(value: Fraction) -> str:
    """Truncated percentage to four decimal places, without a float."""
    scaled = (value.numerator * 100 * 10000) // value.denominator
    return f"{scaled // 10000}.{scaled % 10000:04d}%"


def _colex_rank(mask: int) -> int:
    bits = [i for i in range(24) if (mask >> i) & 1]
    return sum(math.comb(bits[i], i + 1) for i in range(len(bits)))


def _rotate23(mask: int) -> int:
    parity_bit = (mask >> 23) & 1
    low = mask & ((1 << 23) - 1)
    low = ((low << 1) & ((1 << 23) - 1)) | (low >> 22)
    return low | (parity_bit << 23)


def _build_golay() -> Tuple[Dict[str, object], set, List[int],
                            Dict[int, List[int]],
                            Dict[int, Tuple[int, List[int]]]]:
    """Build the extended cyclic Golay code and the weight<=4 syndrome census."""
    raw_words = [_extend(_poly_mul(message, GENERATOR_MASK))
                 for message in range(4096)]
    code_set = set(raw_words)
    basis = [_extend(_poly_mul(1 << i, GENERATOR_MASK)) for i in range(12)]
    span = {0}
    for word in basis:
        span |= {existing ^ word for existing in list(span)}

    def syndrome(vector: int) -> int:
        value = 0
        for i, word in enumerate(basis):
            if (vector & word).bit_count() & 1:
                value |= 1 << i
        return value

    messages: Dict[int, List[Tuple[int, int]]] = defaultdict(list)
    for weight in range(5):
        for positions in combinations(range(24), weight):
            mask = 0
            for position in positions:
                mask |= 1 << position
            messages[syndrome(mask)].append((weight, mask))
    leaders: Dict[int, List[int]] = {}
    all_leaders: Dict[int, Tuple[int, List[int]]] = {}
    for key, entries in messages.items():
        minimum = min(weight for weight, _ in entries)
        all_leaders[key] = (minimum, sorted(
            mask for weight, mask in entries if weight == minimum))
        if minimum == 4:
            leaders[key] = sorted(mask for weight, mask in entries if weight == 4)

    enumerator = Counter(word.bit_count() for word in raw_words)
    tree_enumerator = Counter(word.bit_count() for word in mog.GOLAY_MASKS)
    punctured_min = min(
        (word & ((1 << 23) - 1)).bit_count()
        for word in raw_words if word & ((1 << 23) - 1))
    perfect_terms = sum(math.comb(23, i) for i in range(4))
    report = {
        "generator": GENERATOR_TEXT,
        "generator_mask": GENERATOR_MASK,
        "divides_x23_plus_1": _poly_mod((1 << 23) | 1, GENERATOR_MASK) == 0,
        "codewords_raw": len(raw_words),
        "codewords_distinct": len(code_set),
        "weight_enumerator": {weight: enumerator[weight]
                              for weight in sorted(enumerator)},
        "octads": enumerator[8],
        "basis_spans_code": span == code_set,
        "self_dual_basis_pairs": sum(
            1 for a in basis for b in basis if (a & b).bit_count() & 1),
        "self_dual_basis_checks": 144,
        "self_dual_all_words": all(
            (word & b).bit_count() % 2 == 0
            for word in raw_words for b in basis),
        "syndrome_annihilates_code": all(
            syndrome(word) == 0 for word in raw_words),
        "minimum_distance": min(word.bit_count() for word in raw_words if word),
        "punctured_minimum_distance": punctured_min,
        "perfect_terms": perfect_terms,
        "perfect_identity": 4096 * perfect_terms == (1 << 23),
        "perfect_identity_value": 4096 * perfect_terms,
        "tree_enumerator_matches": tree_enumerator == enumerator,
        "tree_code_set_equal_cyclic": set(mog.GOLAY_MASKS) == code_set,
        "syndromes_hit": len(messages),
        "weight_le_4_patterns": sum(
            1 for weight in range(5) for _ in combinations(range(24), weight)),
        "min_weight_histogram": dict(sorted(Counter(
            min(weight for weight, _ in entries)
            for entries in messages.values()).items())),
        "weight4_cosets": len(leaders),
        "leaders_per_weight4": dict(sorted(Counter(
            len(value) for value in leaders.values()).items())),
    }
    return report, code_set, basis, leaders, all_leaders


def _cosets_report(code_set: set, basis: Sequence[int],
                   sextets: Dict[int, List[int]],
                   all_leaders: Dict[int, Tuple[int, List[int]]],
                   catalog_rows: Sequence[Dict[str, str]]) -> Dict[str, object]:
    """Verify one catalogue row per syndrome against derived leaders."""
    catalog_mismatches = 0
    for row in catalog_rows:
        key = int(row["syndrome_hex"], 16)
        expected_weight, expected_masks = all_leaders.get(key, (-1, []))
        stored_masks = sorted(int(part, 16)
                              for part in row["leader_masks_hex"].split("|"))
        if (int(row["min_leader_weight"]) != expected_weight
                or int(row["num_leaders"]) != len(expected_masks)
                or stored_masks != expected_masks):
            catalog_mismatches += 1
    syndrome_set = {int(row["syndrome_hex"], 16) for row in catalog_rows}
    sextet_ids = {}
    catalog_id_failures = 0
    for row in catalog_rows:
        key = int(row["syndrome_hex"], 16)
        is_weight4 = key in sextets
        if is_weight4:
            if not row["sextet_id"]:
                catalog_id_failures += 1
            else:
                sextet_ids[key] = int(row["sextet_id"])
        elif row["sextet_id"]:
            catalog_id_failures += 1
    contiguous_ids = sorted(sextet_ids.values()) == list(range(1771))
    return {
        "catalog_rows": len(catalog_rows),
        "catalog_columns": list(catalog_rows[0]) if catalog_rows else [],
        "syndrome_rows_distinct": len(syndrome_set),
        "all_syndromes_present": len(catalog_rows) == 4096
        and syndrome_set == set(range(4096)),
        "catalog_mismatches": catalog_mismatches,
        "catalog_matches_derived": catalog_mismatches == 0,
        "catalog_sextet_ids_contiguous": contiguous_ids,
        "catalog_sextet_id_failures": catalog_id_failures,
        "weight4_cosets": len(sextets),
        "weight4_leaders": sum(len(value) for value in sextets.values()),
        "tetrads_distinct": len({mask for value in sextets.values()
                                for mask in value}),
        "sextets_size_histogram": dict(sorted(Counter(
            len(value) for value in sextets.values()).items())),
        "sextet_id_by_syndrome": sextet_ids,
    }


def _sextet_report(sextets: Dict[int, List[int]], code_set: set,
                   basis: Sequence[int], octads: Sequence[int],
                   mirror_rows: Sequence[Dict[str, str]],
                   mirror_json: Dict[str, object],
                   catalog_sextet_ids: Dict[int, int]) -> Dict[str, object]:
    """Verify sextet leaders, colex ranks, algebra, orbits and mirror records."""
    disjoint_failures = 0
    cover_failures = 0
    octad_union_failures = 0
    xor_failures = 0
    for key, leaders in sextets.items():
        if len(leaders) != 6:
            disjoint_failures += 1
            continue
        if any((a & b) != 0 for i, a in enumerate(leaders)
               for b in leaders[i + 1:]):
            disjoint_failures += 1
        union = 0
        for mask in leaders:
            union |= mask
        if union.bit_count() != 24:
            cover_failures += 1
        if any((a ^ b) not in code_set for i, a in enumerate(leaders)
               for b in leaders[i + 1:]):
            octad_union_failures += 1
        total = 0
        for mask in leaders:
            total ^= mask
        if total != ALL_ONES:
            xor_failures += 1

    stored_ids = {}
    leader_mismatches = 0
    rank_mismatches = 0
    profile_mismatches = 0
    profile_counts = Counter()
    stored_orbits: Dict[int, set] = defaultdict(set)
    for row in mirror_rows:
        key = int(row["syndrome_hex"], 16)
        if key not in sextets:
            leader_mismatches += 1
            continue
        leaders = sextets[key]
        stored = sorted(int(part, 16) for part in row["leaders_hex"].split("|"))
        if stored != leaders:
            leader_mismatches += 1
        ranks = [_colex_rank(mask) for mask in leaders]
        if "|".join(str(rank) for rank in ranks) != row["tetrad_ranks_colex"]:
            rank_mismatches += 1
        profile_counts[(row["prof_44"], row["prof_2222"],
                        row["prof_other"])] += 1
        if (row["prof_44"], row["prof_2222"], row["prof_other"]) != (
                "15", "360", "384"):
            profile_mismatches += 1
        stored_ids[key] = int(row["sextet_id"])
        stored_orbits[int(row["orbit_id"])].add(key)
    ids_contiguous = sorted(stored_ids.values()) == list(range(1771))
    ids_match_catalog = stored_ids == catalog_sextet_ids and all(
        int(row["sextet_id"]) == stored_ids.get(int(row["syndrome_hex"], 16), -1)
        for row in mirror_rows)

    canonical_key = sorted(sextets)[0]
    canonical_leaders = sextets[canonical_key]
    canonical_profile = Counter()
    for octad in octads:
        inherited = tuple(sorted(
            ((octad & tetrad).bit_count() for tetrad in canonical_leaders),
            reverse=True))
        if inherited == (4, 4, 0, 0, 0, 0):
            canonical_profile["(4,4)"] += 1
        elif inherited == (3, 1, 1, 1, 1, 1):
            canonical_profile["(3,1,1,1,1,1)"] += 1
        elif inherited == (2, 2, 2, 2, 0, 0):
            canonical_profile["(2,2,2,2)"] += 1
        else:
            canonical_profile["other"] += 1

    def syndrome(vector: int) -> int:
        value = 0
        for i, word in enumerate(basis):
            if (vector & word).bit_count() & 1:
                value |= 1 << i
        return value

    derived_orbits = []
    seen = set()
    orbit_rotation_failures = 0
    for key in sorted(sextets):
        if key in seen:
            continue
        orbit = set()
        current = key
        for _ in range(23):
            if current in orbit or current not in sextets:
                break
            orbit.add(current)
            seen.add(current)
            current = syndrome(_rotate23(sextets[current][0]))
        if current != key or len(orbit) != 23:
            orbit_rotation_failures += 1
        derived_orbits.append(frozenset(orbit))
    partition_matches = (
        set(derived_orbits) == {frozenset(value)
                                for value in stored_orbits.values()}
        and len(stored_orbits) == 77
        and all(len(value) == 23 for value in stored_orbits.values())
        and orbit_rotation_failures == 0)

    first_leader = sextets[canonical_key][0]
    coset_weights = Counter((first_leader ^ word).bit_count()
                            for word in code_set)
    computed_weight_atlas = {f"w{weight}": coset_weights[weight]
                             for weight in sorted(coset_weights)}
    structure = mirror_json.get("structure_layer", {})
    stored_weight_atlas = structure.get("per_coset_weight_distribution", {})
    negative = mirror_json.get("negative_space", {})
    mirror_words = int(negative.get("words_in_mirror_region", -1))
    mirror_cosets = int(negative.get("ambiguous_cosets", -1))
    total_cosets = int(negative.get("total_cosets", -1))
    fraction_text = f"{1771}/{4096}"
    return {
        "mirror_rows": len(mirror_rows),
        "mirror_columns": list(mirror_rows[0]) if mirror_rows else [],
        "leaders_match_derived": leader_mismatches == 0,
        "leader_mismatches": leader_mismatches,
        "ranks_match_derived": rank_mismatches == 0,
        "rank_mismatches": rank_mismatches,
        "sextet_ids_contiguous": ids_contiguous,
        "sextet_ids_match_catalog": ids_match_catalog,
        "profiles_match_stored": profile_mismatches == 0,
        "profile_row_counts": {f"{key[0]}/{key[1]}/{key[2]}": value
                               for key, value in sorted(profile_counts.items())},
        "disjoint_failures": disjoint_failures,
        "cover_failures": cover_failures,
        "octad_union_failures": octad_union_failures,
        "xor_all_failures": xor_failures,
        "sextet_algebra_all": (disjoint_failures == 0 and cover_failures == 0
                               and octad_union_failures == 0
                               and xor_failures == 0),
        "octads_total": len(octads),
        "canonical_sextet_syndrome": canonical_key,
        "canonical_profile": {
            "(4,4)": canonical_profile["(4,4)"],
            "(3,1,1,1,1,1)": canonical_profile["(3,1,1,1,1,1)"],
            "(2,2,2,2)": canonical_profile["(2,2,2,2)"],
            "other": canonical_profile["other"],
        },
        "canonical_profile_ok": (
            canonical_profile["(4,4)"] == 15
            and canonical_profile["(3,1,1,1,1,1)"] == 384
            and canonical_profile["(2,2,2,2)"] == 360
            and canonical_profile["other"] == 0
            and sum(canonical_profile.values()) == 759),
        "orbits_derived": len(derived_orbits),
        "orbit_size_histogram": dict(sorted(Counter(
            len(orbit) for orbit in derived_orbits).items())),
        "orbit_rotation_failures": orbit_rotation_failures,
        "orbit_partition_matches_stored": partition_matches,
        "mirror_negative_space": {
            "ambiguous_cosets": mirror_cosets,
            "total_cosets": total_cosets,
            "words_in_mirror_region": mirror_words,
            "computed_words": mirror_cosets * total_cosets,
            "words_match": mirror_words == mirror_cosets * total_cosets
            and mirror_cosets == 1771 and total_cosets == 4096,
            "fraction_exact": negative.get("fraction_exact"),
            "fraction_ok": negative.get("fraction_exact") == fraction_text,
            "ambiguous_fraction": negative.get("ambiguous_coset_fraction"),
            "computed_ambiguous_fraction": _pct4(Fraction(1771, 4096)),
            "fraction_text_match": (
                negative.get("ambiguous_coset_fraction")
                == _pct4(Fraction(1771, 4096))),
            "unique_cosets": negative.get("unique_cosets"),
            "unique_plus_ambiguous": (
                int(negative.get("unique_cosets", -1)) + mirror_cosets == 4096),
            "unique_fraction": negative.get("unique_fraction"),
            "computed_unique_fraction": _pct4(Fraction(2325, 4096)),
            "unique_fraction_match": (
                negative.get("unique_fraction")
                == _pct4(Fraction(2325, 4096))),
        },
        "weight_atlas": {
            "computed": computed_weight_atlas,
            "stored": stored_weight_atlas,
            "matches": computed_weight_atlas == stored_weight_atlas,
            "sum": sum(coset_weights.values()),
        },
        "stored_structure_layer": {
            "sextets": structure.get("sextets"),
            "tetrads_total": structure.get("tetrads_total"),
            "tetrads_distinct": structure.get("tetrads_distinct"),
            "profile_44_per_sextet": structure.get("profile_44_per_sextet"),
            "orbit_census": structure.get("orbit_census"),
            "num_orbits": structure.get("num_orbits"),
            "profile_census": structure.get("octad_profile_census"),
            "profile_census_ok": structure.get("octad_profile_census") == {
                "(4, 4)": 1771 * 15,
                "(3, 1, 1, 1, 1, 1)": 1771 * 384,
                "(2, 2, 2, 2)": 1771 * 360,
            },
            "orbit_census_ok": structure.get("orbit_census") == {"23": 77},
            "counts_ok": (
                structure.get("sextets") == 1771
                and structure.get("tetrads_total") == 10626
                and structure.get("tetrads_distinct") == 10626
                and structure.get("num_orbits") == 77
                and structure.get("profile_44_per_sextet") == 15),
        },
        "stored_checks": {
            "checks_pass": mirror_json.get("checks_pass"),
            "checks_total": mirror_json.get("checks_total"),
            "list_length": len(mirror_json.get("checks", [])),
            "all_pass": all(bool(item.get("pass"))
                            for item in mirror_json.get("checks", [])),
        },
    }


def _arm_b() -> Dict[str, int]:
    worst = 0
    best = 99
    for true_branch in range(6):
        queries = 0
        for probe in range(5):
            queries += 1
            if probe == true_branch:
                break
        worst = max(worst, queries)
        best = min(best, queries)
    return {"worst": worst, "best": best, "floor": 5}


def _clarification_report(sextets: Dict[int, List[int]],
                          clar_rows: Sequence[Dict[str, str]],
                          catalog_sextet_ids: Dict[int, int],
                          results_json: Dict[str, object]) -> Dict[str, object]:
    """Re-derive Lemma EIO, the 3-bit matrix, Arm B and the stored costs."""
    parity_failures = 0
    parity_checks = 0
    for leaders in sextets.values():
        for subset in range(1, 64):
            union = 0
            for i in range(6):
                if (subset >> i) & 1:
                    union |= leaders[i]
            for tetrad in leaders:
                parity_checks += 1
                if (union & tetrad).bit_count() & 1:
                    parity_failures += 1

    labels = [1, 2, 3, 4, 5, 6]
    label_set = set(labels)
    mask_incidences = 0
    distinct_coords = 0
    selection_ok = 0
    selection_total = 0
    incidence_values = set()
    coord_values = set()
    for leaders in sextets.values():
        reps = []
        for tetrad in leaders:
            lowest = tetrad & -tetrad
            reps.append(lowest.bit_length() - 1)
        masks = [0, 0, 0]
        for branch, label in enumerate(labels):
            for bit in range(3):
                if (label >> bit) & 1:
                    masks[bit] |= 1 << reps[branch]
        incidences = sum(mask.bit_count() for mask in masks)
        coords = (masks[0] | masks[1] | masks[2]).bit_count()
        incidence_values.add(incidences)
        coord_values.add(coords)
        mask_incidences += incidences
        distinct_coords += coords
        for branch, label in enumerate(labels):
            response = 0
            for bit in range(3):
                if (masks[bit] & leaders[branch]).bit_count() & 1:
                    response |= 1 << bit
            selection_total += 1
            if response == label and response in label_set:
                selection_ok += 1
    sextet_count = len(sextets)
    arm_b = _arm_b()
    floor_bits = _ceil_log2(6)

    constants = Counter(
        (row["armA_obs"], row["armA_bits"], row["armA_rounds"],
         row["armA_touches"], row["armB_worst"], row["armB_bits_worst"],
         row["armC_obs"], row["armC_bits"], row["armC_cert_ops_approx"])
        for row in clar_rows)
    csv_leader_match = True
    csv_id_match = True
    for row in clar_rows:
        key = int(row["syndrome_hex"], 16)
        if key not in sextets:
            csv_leader_match = False
            continue
        if sorted(int(part, 16) for part in row["leaders_hex"].split("|")) != sextets[key]:
            csv_leader_match = False
        if int(row["sextet_id"]) != catalog_sextet_ids.get(key, -1):
            csv_id_match = False
    stored = results_json.get("clarification", {})
    arm_a = stored.get("arm_A_parity", {})
    arm_b_stored = stored.get("arm_B_coordinates", {})
    arm_c = stored.get("arm_C_labels", {})
    json_agrees = (
        stored.get("ambiguous_cases") == 1771
        and stored.get("hypotheses_per_case") == 6
        and stored.get("information_floor_bits") == floor_bits
        and arm_a.get("observations") == 3
        and arm_a.get("answer_bits") == 3
        and arm_a.get("rounds") == 1
        and arm_a.get("coord_touches") == 9
        and arm_a.get("adaptive") is False
        and arm_a.get("verified_cases") == 10626
        and arm_b_stored.get("worst_case") == arm_b["worst"]
        and arm_b_stored.get("best_case") == arm_b["best"]
        and arm_b_stored.get("floor_this_family") == arm_b["floor"]
        and arm_c.get("observations") == 0
        and arm_c.get("transmitted_bits") == 3
        and "10626" in str(stored.get("lemma_EIO", "")))
    return {
        "sextets": sextet_count,
        "hypotheses": 6,
        "hypothesis_cases": sextet_count * 6,
        "information_floor_bits": floor_bits,
        "eio_cases": sextet_count * 6,
        "eio_unions_per_case": 63,
        "eio_parity_checks": parity_checks,
        "eio_parity_failures": parity_failures,
        "eio_holds": parity_failures == 0 and parity_checks == 669438,
        "arm_A": {
            "labels": labels,
            "excluded_codes": [0, 7],
            "observations": 3,
            "answer_bits": 3,
            "rounds": 1,
            "coordinate_touches": 9,
            "incidence_values": sorted(incidence_values),
            "coord_values": sorted(coord_values),
            "selection_ok": selection_ok,
            "selection_total": selection_total,
            "verified_cases": selection_ok,
            "all_incidences_nine": incidence_values == {9},
            "all_coords_six": coord_values == {6},
        },
        "arm_B": arm_b,
        "arm_C": {"observations": 0, "transmitted_bits": 3},
        "csv_rows": len(clar_rows),
        "csv_columns": list(clar_rows[0]) if clar_rows else [],
        "csv_constants": {"/".join(key): value
                          for key, value in sorted(constants.items())},
        "csv_constants_ok": list(constants) == [
            ("3", "3", "1", "9", "5", "5", "0", "3", "26")] and len(clar_rows) == 1771,
        "csv_leaders_match": csv_leader_match,
        "csv_sextet_ids_match": csv_id_match,
        "json_agrees": json_agrees,
    }


def _protocol_report(labels: Sequence[int],
                     sextets: Dict[int, List[int]]) -> Dict[str, object]:
    """Simulate one Arm-A label matrix on every sextet and every branch."""
    label_set = set(labels)
    excluded = [value for value in range(8) if value not in label_set]
    incidences_values = set()
    coord_values = set()
    selection_ok = 0
    selection_total = 0
    for leaders in sextets.values():
        reps = []
        for tetrad in leaders:
            lowest = tetrad & -tetrad
            reps.append(lowest.bit_length() - 1)
        masks = [0, 0, 0]
        for branch, label in enumerate(labels):
            for bit in range(3):
                if (label >> bit) & 1:
                    masks[bit] |= 1 << reps[branch]
        incidences_values.add(sum(mask.bit_count() for mask in masks))
        coord_values.add((masks[0] | masks[1] | masks[2]).bit_count())
        for branch, label in enumerate(labels):
            response = 0
            for bit in range(3):
                if (masks[bit] & leaders[branch]).bit_count() & 1:
                    response |= 1 << bit
            selection_total += 1
            if response == label and response in label_set:
                selection_ok += 1
    per_branch = []
    single_detected = 0
    double_detected = 0
    triple_detected = 0
    triple_swap = []
    for label in labels:
        detected = 0
        for bit in range(3):
            if (label ^ (1 << bit)) not in label_set:
                detected += 1
                single_detected += 1
        per_branch.append(detected)
        for first in range(3):
            for second in range(first + 1, 3):
                if (label ^ (1 << first) ^ (1 << second)) not in label_set:
                    double_detected += 1
        if (label ^ 7) not in label_set:
            triple_detected += 1
        if (label ^ 7) in label_set:
            triple_swap.append(list(labels).index(label ^ 7))
    sextets_count = len(sextets)
    return {
        "label_codes": list(labels),
        "excluded_codes": excluded,
        "mask_incidences": sorted(incidences_values)[0]
        if len(incidences_values) == 1 else -1,
        "incidence_values": sorted(incidences_values),
        "distinct_sensor_coords": sorted(coord_values)[0]
        if len(coord_values) == 1 else -1,
        "coord_values": sorted(coord_values),
        "selection_ok": selection_ok,
        "selection_total": selection_total,
        "branch_trials": selection_total,
        "single_flip_detected": sextets_count * single_detected,
        "single_flip_total": sextets_count * len(labels) * 3,
        "single_flip_fraction": _pct4(Fraction(
            sextets_count * single_detected,
            sextets_count * len(labels) * 3)),
        "per_branch_detection": [count * sextets_count for count in per_branch],
        "double_flip_detected": sextets_count * double_detected,
        "double_flip_total": sextets_count * len(labels) * 3,
        "double_flip_fraction": _pct4(Fraction(
            sextets_count * double_detected,
            sextets_count * len(labels) * 3)),
        "triple_flip_detected": sextets_count * triple_detected,
        "triple_flip_total": sextets_count * len(labels),
        "triple_swap_indices": triple_swap,
        "triple_swap_is_antipodal": (
            len(triple_swap) == len(labels)
            and triple_swap == [len(labels) - 1 - i for i in range(len(labels))]),
    }


def _headtohead_report(sextets: Dict[int, List[int]],
                       head_json: Dict[str, object]) -> Dict[str, object]:
    """Re-derive the v1 defect and the corrected v2 matrix and compare."""
    v1 = _protocol_report([0, 1, 2, 3, 4, 5], sextets)
    v2 = _protocol_report([1, 2, 3, 4, 5, 6], sextets)
    stored_v1 = head_json.get("armA_audit_v1", {})
    stored_v2 = head_json.get("armA_v2", {})
    v1["documented_touches"] = stored_v1.get("documented_touches")
    v1["defect_documented_vs_implemented"] = (
        stored_v1.get("documented_touches") != v1["mask_incidences"])
    v1["defect_branch_indices"] = [0, 1]
    v1["matches_stored"] = (
        v1["label_codes"] == stored_v1.get("implemented_label_codes")
        and v1["excluded_codes"] == stored_v1.get("excluded_codes")
        and v1["mask_incidences"] == stored_v1.get("mask_incidences")
        and v1["distinct_sensor_coords"] == stored_v1.get("distinct_sensor_coords")
        and v1["documented_touches"] == 9
        and v1["selection_ok"] == stored_v1.get("selection_ok")
        and v1["single_flip_detected"] == stored_v1.get("single_flip_detected")
        and v1["single_flip_total"] == stored_v1.get("single_flip_total")
        and v1["single_flip_fraction"]
        == stored_v1.get("single_flip_detected_fraction")
        and v1["per_branch_detection"]
        == stored_v1.get("per_branch_detection")
        and "7" in str(stored_v1.get("defect", ""))
        and "9" in str(stored_v1.get("defect", "")))
    v2["matches_stored"] = (
        v2["label_codes"] == stored_v2.get("label_codes")
        and v2["excluded_codes"] == stored_v2.get("excluded_codes")
        and v2["mask_incidences"] == stored_v2.get("mask_incidences")
        and v2["distinct_sensor_coords"] == stored_v2.get("distinct_sensor_coords")
        and v2["selection_ok"] == stored_v2.get("selection_ok")
        and v2["single_flip_detected"] == stored_v2.get("single_flip_detected")
        and v2["single_flip_fraction"] == stored_v2.get("single_flip_fraction")
        and v2["double_flip_detected"] == stored_v2.get("double_flip_detected")
        and v2["triple_flip_detected"] == stored_v2.get("triple_flip_detected")
        and "j -> 5-j" in str(stored_v2.get("triple_flip_silent_swap", ""))
        and v2["triple_swap_is_antipodal"])
    v1["defect"] = stored_v1.get("defect")
    v2["triple_flip_silent_swap"] = stored_v2.get("triple_flip_silent_swap")
    stored_checks = head_json.get("checks", [])
    return {
        "v1": v1,
        "v2": v2,
        "v1_matches_stored": v1["matches_stored"],
        "v2_matches_stored": v2["matches_stored"],
        "stored_checks": {
            "checks_pass": head_json.get("checks_pass"),
            "checks_total": head_json.get("checks_total"),
            "list_length": len(stored_checks),
            "all_pass": all(bool(item.get("pass")) for item in stored_checks),
        },
    }


def _records_report(results_json: Dict[str, object],
                    head_json: Dict[str, object],
                    mirror_json: Dict[str, object],
                    void_json: Dict[str, object],
                    census_json: Dict[str, object],
                    rows: Dict[str, List[Dict[str, str]]]) -> Dict[str, object]:
    """Check stored check counts, CSV rows, hole joins and the M24 erratum."""
    anchors = results_json.get("anchors", [])
    counts = {
        "design_anchors": {
            "total": len(anchors),
            "passed": sum(1 for item in anchors if item.get("pass")),
            "declared_total": results_json.get("anchors_total"),
            "declared_pass": results_json.get("anchors_pass"),
        },
        "headtohead_checks": {
            "total": len(head_json.get("checks", [])),
            "passed": sum(1 for item in head_json.get("checks", [])
                          if item.get("pass")),
            "declared_total": head_json.get("checks_total"),
            "declared_pass": head_json.get("checks_pass"),
        },
        "mirror_checks": {
            "total": len(mirror_json.get("checks", [])),
            "passed": sum(1 for item in mirror_json.get("checks", [])
                          if item.get("pass")),
            "declared_total": mirror_json.get("checks_total"),
            "declared_pass": mirror_json.get("checks_pass"),
        },
        "void_checks": {
            "total": len(void_json.get("checks", [])),
            "passed": sum(1 for item in void_json.get("checks", [])
                          if item.get("pass")),
        },
        "census23_checks": {
            "total": len(census_json.get("checks", [])),
            "passed": sum(1 for item in census_json.get("checks", [])
                          if item.get("pass")),
        },
    }
    all_checks_pass = (
        counts["design_anchors"]["total"] == 26
        and counts["design_anchors"]["passed"] == 26
        and counts["design_anchors"]["declared_total"] == 26
        and counts["design_anchors"]["declared_pass"] == 26
        and counts["headtohead_checks"]["total"] == 22
        and counts["headtohead_checks"]["passed"] == 22
        and counts["headtohead_checks"]["declared_total"] == 22
        and counts["headtohead_checks"]["declared_pass"] == 22
        and counts["mirror_checks"]["total"] == 22
        and counts["mirror_checks"]["passed"] == 22
        and counts["mirror_checks"]["declared_total"] == 22
        and counts["mirror_checks"]["declared_pass"] == 22
        and counts["void_checks"]["total"] == 43
        and counts["void_checks"]["passed"] == 43
        and counts["census23_checks"]["total"] == 3
        and counts["census23_checks"]["passed"] == 3)

    csv_rows = {
        "claims.csv": len(rows["claims"]),
        "clarification_costs.csv": len(rows["clarification"]),
        "coset_catalog.csv": len(rows["cosets"]),
        "mirror_sextets.csv": len(rows["mirror"]),
        "void_hole_candidates.csv": len(rows["void_holes"]),
        "census23/census23_candidates.csv": len(rows["census_holes"]),
    }
    csv_counts_ok = csv_rows == {
        "claims.csv": 80,
        "clarification_costs.csv": 1771,
        "coset_catalog.csv": 4096,
        "mirror_sextets.csv": 1771,
        "void_hole_candidates.csv": 16,
        "census23/census23_candidates.csv": 16,
    }

    old_rows = rows["void_holes"]
    new_rows = rows["census_holes"]
    old_map = {row["class"]: row for row in old_rows}
    new_map = {row["class"]: row for row in new_rows}
    void_holes = void_json.get("hole_types", [])
    void_map = {row["class"]: row for row in void_holes}
    class_lists_equal = (len(old_map) == 16 and len(new_map) == 16
                         and len(void_map) == 16
                         and set(old_map) == set(new_map) == set(void_map))

    def normalized(value):
        return "" if value is None else str(value)

    old_matches_void = class_lists_equal
    for class_name, old_row in old_map.items():
        stored = void_map[class_name]
        for field in ("boundary_min", "nearest_total",
                      "diagram_match", "marks_consistent"):
            if normalized(stored.get(field)) != old_row.get(field, ""):
                old_matches_void = False

    changed_fields = ("boundary_min", "nearest_total",
                      "diagram_match", "marks_consistent")
    changed_classes = []
    for class_name in new_map:
        old_row = old_map[class_name]
        new_row = new_map[class_name]
        if any(old_row.get(field) != new_row.get(field)
               for field in changed_fields):
            changed_classes.append(class_name)
    unchanged_classes = [name for name in new_map
                         if name not in changed_classes]
    erratum = census_json.get("erratum", {})
    erratum_classes = [item.get("class") for item in erratum.get("per_class", [])]
    erratum_classes_match = (
        len(erratum_classes) == 14
        and set(erratum_classes) == set(changed_classes)
        and unchanged_classes == ["AA", "CC0"])
    corrected_fields_ok = all(
        row["is_deep"] == "True"
        and row["boundary_min"] == "46"
        and row["nearest_total"] == "48"
        and row["nearest_rank"] == "24"
        and row["is_vertex"] == "True"
        and row["diagram_match"] == "A1^24"
        and row["marks_consistent"] == "True"
        for row in new_rows)
    audit_rows = [item for item in census_json.get("audit", [])
                  if item.get("class") in new_map]
    audit_fields = ("phi2_num", "phi2_den", "is_deep", "boundary_min",
                    "nearest_total", "n48_extra", "nearest_rank",
                    "is_vertex", "edges", "doubles", "diagram_match",
                    "marks_consistent")
    audit_matches = len(audit_rows) == 16 and all(
        all(normalized(audit[field]) == new_map[audit["class"]].get(field)
            for field in audit_fields)
        for audit in audit_rows)

    m24_ok = (M24_ORDER == 2 ** 10 * 3 ** 3 * 5 * 7 * 11 * 23
              and M24_ORDER != OLD_M24_ORDER)
    void_group_order = void_json.get("group", {}).get("order")
    erratum_void = void_json.get("errata", [])
    erratum_void_ok = (
        len(erratum_void) == 1
        and erratum_void[0].get("id") == "ERR-VP-1"
        and "244,823,040" in str(erratum_void[0].get("correction", ""))
        and "311,351,040" in str(erratum_void[0].get("claim", ""))
        and void_group_order == M24_ORDER)
    protocol_paths = ["Void-Complex_Protocol_v1.md",
                      "census23/Void-Complex_Protocol_v1.md"]
    protocol = {}
    for relative in protocol_paths:
        text = (ITEM / relative).read_text(encoding="utf-8")
        protocol[relative] = {
            "has_corrected_order": "244,823,040" in text,
            "has_old_order": "311,351,040" in text,
            "body_old_anchor": any(
                "311,351,040" in line and "literature anchor" in line
                for line in text.splitlines()),
        }
    protocol_erratum_ok = all(
        item["has_corrected_order"] and item["has_old_order"]
        and item["body_old_anchor"] for item in protocol.values())
    mismatches_ok = (
        erratum.get("mismatched_vectors_delivered") == 98304
        and erratum.get("mismatched_vectors_corrected") == 0)
    return {
        "stored_checks": counts,
        "all_stored_checks_pass": all_checks_pass,
        "csv_rows": csv_rows,
        "csv_counts_ok": csv_counts_ok,
        "hole_records": {
            "old_rows": len(old_rows),
            "new_rows": len(new_rows),
            "void_json_rows": len(void_holes),
            "class_lists_equal": class_lists_equal,
            "old_matches_void_json": old_matches_void,
            "new_all_corrected": corrected_fields_ok,
            "audit_rows": len(audit_rows),
            "new_matches_census_audit": audit_matches,
            "changed_classes": sorted(changed_classes),
            "unchanged_classes": unchanged_classes,
            "erratum_classes": sorted(erratum_classes),
            "erratum_classes_match": erratum_classes_match,
            "delivered_mismatches": erratum.get("mismatched_vectors_delivered"),
            "corrected_mismatches": erratum.get("mismatched_vectors_corrected"),
            "mismatches_ok": mismatches_ok,
        },
        "m24_order": {
            "corrected": M24_ORDER,
            "old_wrong": OLD_M24_ORDER,
            "factorization": "2^10 * 3^3 * 5 * 7 * 11 * 23",
            "factorization_ok": m24_ok,
            "void_group_order": void_group_order,
            "erratum_record_ok": erratum_void_ok,
            "protocols": protocol,
            "protocols_have_erratum_and_old_anchor": protocol_erratum_ok,
        },
        "geometry_rederived": False,
        "geometry_status": "stored record only; not re-derived in this round",
        "_audit_rows": audit_rows,
    }


def _supplied_static() -> Dict[str, object]:
    files = sorted(ITEM.rglob("*.py"))
    parse_errors: List[str] = []
    float_literals = 0
    float_calls = 0
    numpy_files: List[str] = []
    random_files: List[str] = []
    time_files: List[str] = []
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
        if "random" in imports:
            random_files.append(relative)
        if "time" in imports:
            time_files.append(relative)
    return {
        "python_files": len(files),
        "parse_errors": parse_errors,
        "all_parse": len(parse_errors) == 0 and len(files) == 4,
        "float_literals": float_literals,
        "float_calls": float_calls,
        "numpy_files": numpy_files,
        "random_files": random_files,
        "time_files": time_files,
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
        "void_geometry_refused": True,
        "census23_geometry_refused": True,
        "wall_clock_time_s_refused": True,
        "op_latency_counters_refused": True,
        "protocol_v1_old_m24_anchor_refused": True,
        "supplied_scripts_not_run": True,
        "held_checks_run": False,
        "lean_verified": False,
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """The read-only exact audit of folder design-track; marks F1-F8 first."""
    folder = folder_snapshot()
    golay, code_set, basis, sextets, all_leaders = _build_golay()
    rows = {
        "claims": _read_csv("claims.csv"),
        "clarification": _read_csv("clarification_costs.csv"),
        "cosets": _read_csv("coset_catalog.csv"),
        "mirror": _read_csv("mirror_sextets.csv"),
        "void_holes": _read_csv("void_hole_candidates.csv"),
        "census_holes": _read_csv("census23/census23_candidates.csv"),
    }
    results_json = _load_json("results.json")
    head_json = _load_json("headtohead_results.json")
    mirror_json = _load_json("mirror_results.json")
    void_json = _load_json("void_complex_results.json")
    census_json = _load_json("census23/census23_audit.json")

    cosets = _cosets_report(
        code_set, basis, sextets, all_leaders, rows["cosets"])
    catalog_sextet_ids = cosets.pop("sextet_id_by_syndrome")
    octads = [word for word in sorted(code_set) if word.bit_count() == 8]
    sextet_report = _sextet_report(
        sextets, code_set, basis, octads, rows["mirror"], mirror_json,
        catalog_sextet_ids)
    clarification = _clarification_report(
        sextets, rows["clarification"], catalog_sextet_ids, results_json)
    headtohead = _headtohead_report(sextets, head_json)
    records = _records_report(
        results_json, head_json, mirror_json, void_json, census_json, rows)
    records.pop("_audit_rows", None)
    static = _supplied_static()
    self_static = _self_static()
    refusals = _refusals()

    expected_hist = {0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}
    met = {
        "F1": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0),
        "F2": (bool(golay["divides_x23_plus_1"])
               and golay["codewords_distinct"] == 4096
               and golay["weight_enumerator"] == {
                   0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
               and bool(golay["basis_spans_code"])
               and golay["self_dual_basis_pairs"] == 0
               and bool(golay["self_dual_all_words"])
               and bool(golay["syndrome_annihilates_code"])
               and golay["minimum_distance"] == 8
               and golay["punctured_minimum_distance"] == 7
               and bool(golay["perfect_identity"])
               and bool(golay["tree_enumerator_matches"])),
        "F3": (golay["syndromes_hit"] == 4096
               and golay["weight_le_4_patterns"] == 12951
               and golay["min_weight_histogram"] == expected_hist
               and golay["weight4_cosets"] == 1771
               and golay["leaders_per_weight4"] == {6: 1771}
               and cosets["all_syndromes_present"]
               and cosets["catalog_matches_derived"]
               and cosets["catalog_sextet_ids_contiguous"]
               and cosets["catalog_sextet_id_failures"] == 0
               and sextet_report["leaders_match_derived"]
               and sextet_report["ranks_match_derived"]
               and sextet_report["sextet_ids_contiguous"]
               and sextet_report["sextet_ids_match_catalog"]
               and sextet_report["profiles_match_stored"]
               and sextet_report["sextet_algebra_all"]
               and cosets["tetrads_distinct"] == 10626
               and sextet_report["canonical_profile_ok"]
               and sextet_report["orbits_derived"] == 77
               and sextet_report["orbit_size_histogram"] == {23: 77}
               and sextet_report["orbit_partition_matches_stored"]
               and sextet_report["mirror_negative_space"]["words_match"]
               and sextet_report["weight_atlas"]["matches"]),
        "F4": (clarification["sextets"] == 1771
               and clarification["hypothesis_cases"] == 10626
               and clarification["information_floor_bits"] == 3
               and bool(clarification["eio_holds"])
               and clarification["arm_A"]["selection_ok"] == 10626
               and clarification["arm_A"]["all_incidences_nine"]
               and clarification["arm_A"]["all_coords_six"]
               and clarification["arm_B"] == {
                   "worst": 5, "best": 1, "floor": 5}
               and clarification["arm_C"] == {
                   "observations": 0, "transmitted_bits": 3}
               and clarification["csv_rows"] == 1771
               and bool(clarification["csv_constants_ok"])
               and bool(clarification["csv_leaders_match"])
               and bool(clarification["csv_sextet_ids_match"])
               and bool(clarification["json_agrees"])),
        "F5": (bool(headtohead["v1_matches_stored"])
               and bool(headtohead["v2_matches_stored"])
               and headtohead["v1"]["mask_incidences"] == 7
               and headtohead["v1"]["distinct_sensor_coords"] == 5
               and headtohead["v1"]["single_flip_detected"] == 7084
               and headtohead["v1"]["single_flip_total"] == 31878
               and headtohead["v1"]["per_branch_detection"]
               == [0, 0, 1771, 1771, 1771, 1771]
               and headtohead["v1"]["defect_documented_vs_implemented"]
               and headtohead["v2"]["mask_incidences"] == 9
               and headtohead["v2"]["distinct_sensor_coords"] == 6
               and headtohead["v2"]["selection_ok"] == 10626
               and headtohead["v2"]["single_flip_detected"] == 10626
               and headtohead["v2"]["double_flip_detected"] == 10626
               and headtohead["v2"]["triple_flip_detected"] == 0
               and headtohead["v2"]["triple_swap_is_antipodal"]
               and headtohead["stored_checks"]["all_pass"]),
        "F6": (bool(records["all_stored_checks_pass"])
               and bool(records["csv_counts_ok"])
               and records["hole_records"]["class_lists_equal"]
               and bool(records["hole_records"]["old_matches_void_json"])
               and bool(records["hole_records"]["new_all_corrected"])
               and bool(records["hole_records"]["new_matches_census_audit"])
               and bool(records["hole_records"]["erratum_classes_match"])
               and bool(records["hole_records"]["mismatches_ok"])
               and bool(records["m24_order"]["factorization_ok"])
               and bool(records["m24_order"]["erratum_record_ok"])
               and bool(records["m24_order"]["protocols_have_erratum_and_old_anchor"])
               and records["geometry_rederived"] is False),
        "F7": (bool(static["all_parse"])
               and static["python_files"] == 4
               and static["float_literals"] == 0
               and static["float_calls"] == 0
               and static["numpy_files"] == []
               and static["random_files"] == []
               and self_static["float_sites"] == 0
               and self_static["inexact_imports"] == []
               and not self_static["imports_supplied"]
               and all(value is True for key, value in refusals.items()
                       if key not in ("held_checks_run", "lean_verified"))
               and refusals["held_checks_run"] is False
               and refusals["lean_verified"] is False),
        "F8": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "golay": golay,
        "cosets": cosets,
        "sextets": sextet_report,
        "clarification": clarification,
        "headtohead": headtohead,
        "records": records,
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
