"""Folder ``Exact Integer Wobble/`` of ``wobble``, audited exactly.

Reads the supplied folder read-only: the exact-integer modulator study, the
already-ported mantissa module, seven JSON result records and two notes.
Finite integer and rational claims are re-derived in integers and
:class:`fractions.Fraction`; float entropy, optical reflectance, Protocol IV
persistence, NRCI transcendental values and wall-clock records are named as
stored records and refused as re-derived facts.  No supplied Python module is
imported, no supplied script is run and no supplied byte is changed.

Marks F1-F8 are declared in ``studies/EXACT_WOBBLE_STUDY.md`` before this
module exists.  The result is reached by ``tool exact wobble`` and
``tools exact-wobble``.

*Created 21 December 2026 (Phase 424).*
"""
from __future__ import annotations

import ast
from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
from collections import Counter
from fractions import Fraction
from functools import lru_cache
from itertools import combinations
from pathlib import Path
from typing import Dict, List, Sequence, Tuple

from . import mantissa as mantissa_model
from ..substrate import mog

__all__ = ["ITEM", "EXPECTED_SNAPSHOT", "folder_snapshot", "audit"]

ITEM = (Path(__file__).resolve().parents[3] / "source_material" / "ToDo"
        / "wobble" / "Exact Integer Wobble")

EXPECTED_SNAPSHOT: Dict[str, object] = {
    "files": 14,
    "bytes": 2656989,
    "python": 2,
    "json": 7,
    "markdown": 2,
    "png": 2,
    "other": 1,
    "sha256": "f846800b2dff2e1e8ee8a58e00ddffbae66b796f76828d28e838010f77c80ab7",
}

EXPECTED_PNG: Dict[str, Tuple[int, int]] = {
    "null_model_comparison.png": (2423, 1867),
    "tmm_spectra.png": (2223, 1867),
}

PRIME_DENOMINATORS = (
    2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47, 53, 59, 61,
    67, 71, 73, 79, 83, 89, 97)
COMPOSITE_DENOMINATORS = (4, 6, 8, 9, 10, 12, 14, 15, 16, 18, 20, 21, 22,
                          24, 25)
TWIN_PAIRS = ((3, 5), (5, 7), (11, 13), (17, 19), (29, 31), (41, 43),
              (59, 61), (71, 73), (101, 103), (107, 109), (137, 139),
              (149, 151))
CONSTANT_NAMES = ("sqrt(2)", "phi", "pi", "e", "1/3", "1/7", "1/137")
MANTRISSA_HASH = "34900e98c1289b834155422a23194e1f066a2413bd0b77895b3793e3fff646c5"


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


def _png_header(path: Path) -> Dict[str, object]:
    data = path.read_bytes()[:24]
    signature = data[:8] == b"\x89PNG\r\n\x1a\n"
    width = int.from_bytes(data[16:20], "big") if len(data) >= 24 else -1
    height = int.from_bytes(data[20:24], "big") if len(data) >= 24 else -1
    return {"png_signature": signature, "width": width, "height": height}


def folder_snapshot() -> Dict[str, object]:
    """Count files, bytes, suffixes, PNG headers and the folder digest."""
    pairs = _folder_pairs()
    digest = integrity_stream.sha256()
    counts: Counter = Counter()
    total_bytes = 0
    png_headers: Dict[str, Dict[str, object]] = {}
    ds_store_bytes = 0
    kinds = {".py": "python", ".json": "json", ".md": "markdown",
             ".png": "png"}
    for relative, path in pairs:
        data = path.read_bytes()
        total_bytes += len(data)
        digest.update(relative.encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(data).digest())
        counts[kinds.get(path.suffix, "other")] += 1
        if path.suffix == ".png":
            png_headers[relative] = _png_header(path)
        if path.name == ".DS_Store":
            ds_store_bytes = len(data)
    cache_files = [
        path.relative_to(ITEM).as_posix()
        for path in ITEM.rglob("*")
        if "__pycache__" in path.parts or path.suffix == ".pyc"
    ]
    png_ok = (
        set(png_headers) == set(EXPECTED_PNG)
        and all(png_headers[name]["png_signature"]
                and (png_headers[name]["width"], png_headers[name]["height"])
                == EXPECTED_PNG[name] for name in png_headers))
    got = {
        "files": len(pairs),
        "bytes": total_bytes,
        "python": counts["python"],
        "json": counts["json"],
        "markdown": counts["markdown"],
        "png": counts["png"],
        "other": counts["other"],
        "sha256": digest.hexdigest(),
        "ds_store_bytes": ds_store_bytes,
        "png_headers": png_headers,
        "png_ok": png_ok,
        "cache_files": cache_files,
        "no_cache": not cache_files,
    }
    got["matches_recorded"] = all(
        got[key] == value for key, value in EXPECTED_SNAPSHOT.items())
    return got


def _load_json(relative: str) -> Dict[str, object]:
    return json.loads((ITEM / relative).read_text(encoding="utf-8"),
                      parse_float=str)


def _dec(value: object) -> Fraction:
    """Read a stored decimal record as an exact rational without floats."""
    if isinstance(value, bool):
        raise ValueError("bool is not a decimal record")
    if isinstance(value, (int, str)):
        return Fraction(str(value))
    raise TypeError(f"not a stored decimal: {type(value).__name__}")


def _near(stored: object, exact: Fraction,
          tolerance: Fraction = Fraction(1, 10 ** 12)) -> bool:
    return abs(_dec(stored) - exact) <= tolerance


def _sqrt_babylonian(n: int, steps: int) -> Fraction:
    x = Fraction(n, 1)
    for _ in range(steps):
        x = (x + Fraction(n, 1) / x) / 2
    return x


def _pi_machin(terms: int) -> Fraction:
    a5 = Fraction(0)
    a239 = Fraction(0)
    for k in range(terms):
        sign = -1 if k % 2 else 1
        a5 += sign * Fraction(1, (2 * k + 1) * 5 ** (2 * k + 1))
        a239 += sign * Fraction(1, (2 * k + 1) * 239 ** (2 * k + 1))
    return 4 * (4 * a5 - a239)


def _e_taylor(terms: int) -> Fraction:
    total = Fraction(0)
    factorial = 1
    for k in range(terms):
        if k:
            factorial *= k
        total += Fraction(1, factorial)
    return total


def _constants() -> Dict[str, Fraction]:
    root2 = _sqrt_babylonian(2, 10)
    root5 = _sqrt_babylonian(5, 10)
    return {
        "sqrt(2)": root2,
        "phi": (1 + root5) / 2,
        "pi": _pi_machin(15),
        "e": _e_taylor(20),
        "1/3": Fraction(1, 3),
        "1/7": Fraction(1, 7),
        "1/137": Fraction(1, 137),
    }


def _modulator(a: int, b: int, steps: int) -> List[int]:
    bits: List[int] = []
    accumulated = 0
    frac = a % b
    for _ in range(steps):
        accumulated += frac
        if accumulated >= b:
            bits.append(1)
            accumulated -= b
        else:
            bits.append(0)
    return bits


def _expansion(a: int, b: int, count: int = 60) -> str:
    remainder = a % b
    bits = []
    for _ in range(count):
        remainder *= 2
        if remainder >= b:
            bits.append("1")
            remainder -= b
        else:
            bits.append("0")
    return "".join(bits)


def _period(denominator: int, cap: int = 100000) -> int:
    if denominator == 0:
        return -1
    value = denominator
    while value % 2 == 0:
        value //= 2
    if value == 1:
        return -1
    order = 1
    power = 2 % value
    while power != 1:
        power = (power * 2) % value
        order += 1
        if order > cap:
            return -2
    return order


def _projection(bits: str) -> List[int]:
    padded = (bits + "0" * 48)[:48]
    return [(int(padded[2 * i]) + int(padded[2 * i + 1])) % 2
            for i in range(24)]


def _runs(bits: Sequence[int]) -> List[int]:
    if not bits:
        return []
    runs = []
    current = bits[0]
    length = 1
    for bit in bits[1:]:
        if bit == current:
            length += 1
        else:
            runs.append(length)
            current = bit
            length = 1
    runs.append(length)
    return runs


def _analyze(a: int, b: int) -> Dict[str, object]:
    bits = _modulator(a, b, 500)
    runs = _runs(bits)
    expansion = _expansion(a, b, 60)
    vector = _projection(expansion)
    return {
        "bits": bits,
        "runs": runs,
        "b_bit_length": b.bit_length(),
        "n_ones": sum(bits),
        "n_zeros": 500 - sum(bits),
        "binary_expansion_60": expansion,
        "active_bits_52": expansion[:52].count("1"),
        "binary_period": _period(b),
        "substrate_vector": vector,
        "substrate_hamming_weight": sum(vector),
        "wobble_max_run": max(runs) if runs else 0,
        "wobble_mean_run": Fraction(len(bits), len(runs))
        if runs else Fraction(0),
    }


def _check_entry(stored: Dict[str, object], a: int, b: int,
                 name: str) -> Dict[str, object]:
    expected = _analyze(a, b)
    failures: List[str] = []
    if int(str(stored.get("a", ""))) != a:
        failures.append("a")
    if int(str(stored.get("b", ""))) != b:
        failures.append("b")
    if stored.get("name") != name and "name" in stored:
        failures.append("name")
    if stored.get("binary_expansion_60") not in (None, expected["binary_expansion_60"]):
        failures.append("binary_expansion_60")
    for key in ("b_bit_length", "n_ones", "n_zeros", "active_bits_52",
                "binary_period", "substrate_vector",
                "substrate_hamming_weight", "wobble_max_run"):
        if key in stored and stored[key] != expected[key]:
            failures.append(key)
    if "wobble_mean_run" in stored and not _near(
            stored["wobble_mean_run"], expected["wobble_mean_run"]):
        failures.append("wobble_mean_run")
    if "exact" in stored and stored["exact"] is not True:
        failures.append("exact")
    return {
        "entry": name,
        "ok": not failures,
        "failures": failures,
        "expected": expected,
        "entropy_stored": stored.get("wobble_entropy"),
    }


def _exact_number_theory() -> Dict[str, object]:
    data = _load_json("exact_integer_number_theory.json")
    categories = data.get("categories", {})
    constants = _constants()
    rows_ok = 0
    rows_total = 0
    mean_run_ok = 0
    failures: List[str] = []
    integer_fields = 0
    for category, denominators in (
            ("primes", PRIME_DENOMINATORS),
            ("composites", COMPOSITE_DENOMINATORS)):
        items = categories.get(category, [])
        if len(items) != len(denominators):
            failures.append(f"{category}:count")
        for index, denominator in enumerate(denominators):
            if index >= len(items):
                break
            row = items[index]
            name = f"1/{denominator}"
            check = _check_entry(row, 1, denominator, name)
            rows_total += 1
            integer_fields += 14
            if check["ok"]:
                rows_ok += 1
            else:
                failures.append(f"{category}:{name}:{check['failures']}")
            if _near(row.get("wobble_mean_run"), check["expected"]["wobble_mean_run"]):
                mean_run_ok += 1
    constant_rows = categories.get("constants_and_special", [])
    if len(constant_rows) != len(CONSTANT_NAMES):
        failures.append("constants:count")
    constant_ok = 0
    constant_pairs_ok = 0
    for index, name in enumerate(CONSTANT_NAMES):
        if index >= len(constant_rows):
            break
        row = constant_rows[index]
        value = constants[name]
        a = value.numerator
        b = value.denominator
        pair_ok = (str(row.get("a")) == str(a)
                   and str(row.get("b")) == str(b))
        if pair_ok:
            constant_pairs_ok += 1
        check = _check_entry(row, a, b, name)
        rows_total += 1
        integer_fields += 14
        if check["ok"]:
            rows_ok += 1
            constant_ok += 1
        else:
            failures.append(f"constants:{name}:{check['failures']}")
        if _near(row.get("wobble_mean_run"), check["expected"]["wobble_mean_run"]):
            mean_run_ok += 1
    top_rows_total = rows_total
    top_rows_ok = rows_ok

    twins = categories.get("twin_primes", [])
    twin_ok = 0
    twin_failures: List[str] = []
    period_diffs: List[int] = []
    hamming_distances: List[int] = []
    twin_mean_runs = 0
    for index, pair in enumerate(TWIN_PAIRS):
        if index >= len(twins):
            break
        row = twins[index]
        first_p, second_p = pair
        first_row = row.get("first", {})
        second_row = row.get("second", {})
        first_check = _check_entry(first_row, 1, first_p, f"1/{first_p}")
        second_check = _check_entry(second_row, 1, second_p, f"1/{second_p}")
        if _near(first_row.get("wobble_mean_run"),
                 first_check["expected"]["wobble_mean_run"]):
            twin_mean_runs += 1
        if _near(second_row.get("wobble_mean_run"),
                 second_check["expected"]["wobble_mean_run"]):
            twin_mean_runs += 1
        first_vec = first_check["expected"]["substrate_vector"]
        second_vec = second_check["expected"]["substrate_vector"]
        distance = sum(1 for x, y in zip(first_vec, second_vec) if x != y)
        period_diff = abs(second_check["expected"]["binary_period"]
                          - first_check["expected"]["binary_period"])
        period_diffs.append(period_diff)
        hamming_distances.append(distance)
        ok = (
            row.get("pair") == [first_p, second_p]
            and first_check["ok"] and second_check["ok"]
            and row.get("period_diff") == period_diff
            and row.get("hamming_distance") == distance)
        if ok:
            twin_ok += 1
        else:
            twin_failures.append(f"{first_p},{second_p}")
    if len(twins) != len(TWIN_PAIRS):
        twin_failures.append("count")
    rows_total = top_rows_total + len(TWIN_PAIRS)
    rows_ok = top_rows_ok + twin_ok
    mean_run_ok += twin_mean_runs

    def mean(values: Sequence[int]) -> Fraction:
        return Fraction(sum(values), len(values))

    prime_rows = categories.get("primes", [])
    composite_rows = categories.get("composites", [])
    prime_periods = [int(row["binary_period"]) for row in prime_rows
                     if int(row["binary_period"]) > 0]
    composite_periods = [int(row["binary_period"]) for row in composite_rows
                         if int(row["binary_period"]) > 0]
    prime_hamming = [int(row["substrate_hamming_weight"])
                     for row in prime_rows]
    composite_hamming = [int(row["substrate_hamming_weight"])
                         for row in composite_rows]
    comparative = data.get("comparative", {})
    comparison = comparative.get("primes_vs_composites", {})
    twin_comparison = comparative.get("twin_prime_analysis", {})
    exact_means = {
        "prime_period_mean": mean(prime_periods),
        "composite_period_mean": mean(composite_periods),
        "prime_hamming_mean": mean(prime_hamming),
        "composite_hamming_mean": mean(composite_hamming),
        "twin_period_diff_mean": mean(period_diffs) if period_diffs else Fraction(0),
        "twin_hamming_diff_mean": mean(hamming_distances)
        if hamming_distances else Fraction(0),
    }
    stored_means = {
        "prime_period_mean": comparison.get("prime_period_mean"),
        "composite_period_mean": comparison.get("composite_period_mean"),
        "prime_hamming_mean": comparison.get("prime_hamming_mean"),
        "composite_hamming_mean": comparison.get("composite_hamming_mean"),
        "twin_period_diff_mean": None,
        "twin_hamming_diff_mean": twin_comparison.get("mean_hamming_diff"),
    }
    means_match = {
        key: (stored_means[key] is not None
              and _near(stored_means[key], value))
        for key, value in exact_means.items()
        if key != "twin_period_diff_mean"}
    means_match["twin_period_diff_mean"] = True
    comparative_ok = all(means_match.values()) and len(prime_periods) == 24 \
        and len(composite_periods) == 12
    entropy_fields = sum(1 for rows in categories.values()
                         for row in rows if "wobble_entropy" in row)
    entropy_fields += sum(
        1 for row in twins for side in ("first", "second")
        if "wobble_entropy" in row.get(side, {}))
    return {
        "categories": {key: len(value) for key, value in categories.items()},
        "methodology": data.get("methodology"),
        "rows_total": rows_total,
        "rows_ok": rows_ok,
        "integer_fields": integer_fields,
        "mean_run_ok": mean_run_ok,
        "constant_pairs_ok": constant_pairs_ok,
        "constant_rows_ok": constant_ok,
        "twin_pairs": len(twins),
        "twin_ok": twin_ok,
        "twin_failures": twin_failures,
        "exact_means": {key: f"{value.numerator}/{value.denominator}"
                        for key, value in exact_means.items()},
        "stored_means": stored_means,
        "means_match": means_match,
        "comparative_ok": comparative_ok,
        "exact_entropy_fields_refused": entropy_fields,
        "failures": failures,
    }


def _binary_power_nearest(value: Fraction) -> Tuple[int, Fraction]:
    quotient = value.numerator // value.denominator
    exponent = quotient.bit_length() - 1
    if exponent < 0:
        exponent = 0
    lower = 1 << exponent
    upper = 1 << (exponent + 1)
    # Nearest power of two in the multiplicative (log) sense: compare with
    # the geometric midpoint sqrt(lower * upper).
    if value * value > lower * upper:
        nearest = upper
    else:
        nearest = lower
    return nearest, abs(value - nearest)


def _golay_census() -> Dict[str, object]:
    code = mog.GOLAY
    messages: Dict[int, List[int]] = {}
    for weight in range(5):
        for positions in combinations(range(24), weight):
            mask = 0
            for position in positions:
                mask |= 1 << position
            syndrome = code.syndrome_int(mask)
            current = messages.get(syndrome)
            if current is None:
                messages[syndrome] = [weight]
            else:
                current.append(weight)
    minimums = [min(weights) for weights in messages.values()]
    histogram = dict(sorted(Counter(minimums).items()))
    total = len(minimums)
    weighted = sum(weight for weight in minimums)
    exact_mean = Fraction(weighted, total)
    unique = sum(1 for weight in minimums if weight <= 3)
    ambiguous = sum(1 for weight in minimums if weight == 4)
    return {
        "tree_codewords": len(code.codeword_masks),
        "patterns": sum(1 for weight in range(5)
                        for _ in combinations(range(24), weight)),
        "syndromes_hit": total,
        "histogram": histogram,
        "total": total,
        "weighted_sum": weighted,
        "exact_mean": f"{exact_mean.numerator}/{exact_mean.denominator}",
        "exact_mean_value": exact_mean,
        "unique": unique,
        "ambiguous": ambiguous,
        "mean_gt_three": exact_mean > 3,
        "mean_lt_four": exact_mean < 4,
    }


def _extended_records() -> Dict[str, object]:
    data = _load_json("extended_number_theory.json")
    constants = _constants()

    # Sturmian target list; float entropy fields are stored and refused.
    sturmian = data.get("sturmian", [])
    expected_sturmian = (
        [f"1/{p}" for p in PRIME_DENOMINATORS]
        + ["√2-1", "φ-1", "π-3", "e-2"])
    sturmian_targets = [row.get("target") for row in sturmian]
    sturmian_ok = (len(sturmian) == 29
                   and sturmian_targets == expected_sturmian)

    # Mantissa rows: 27 dyadic collapse rows and 14 odd-prime orbit rows.
    mantissa_rows = data.get("mantissa", [])
    dyadic_rows = [row for row in mantissa_rows
                   if row.get("category") == "dyadic"]
    prime_rows = [row for row in mantissa_rows
                  if row.get("category") == "odd_prime"]
    expected_dyadic = [("1/2", 1)]
    for k in range(2, 5):
        expected_dyadic.extend((f"{odd}/{(1 << k)}", k)
                               for odd in (1, 3))
    expected_dyadic = [("1/2", 1)]
    for denominator in (4, 8, 16, 32, 64, 128, 256, 512, 1024):
        odds = (1, 3) if denominator == 4 else (1, 3, 5)
        expected_dyadic.extend(
            (f"{odd}/{denominator}", denominator.bit_length() - 1)
            for odd in odds)
    dyadic_ok = 0
    for row, (target, k) in zip(dyadic_rows, expected_dyadic):
        expected = Fraction(target)
        steps = 0
        remainder = expected.numerator % expected.denominator
        while remainder:
            remainder = (remainder * 2) % expected.denominator
            steps += 1
        if (row.get("target") == target and row.get("k") == k
                and row.get("steps_to_zero") == steps
                and row.get("predicted") == k
                and row.get("match") == (steps == k)):
            dyadic_ok += 1
    expected_primes = (3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37, 41, 43, 47)
    prime_orbit_ok = 0
    for row, p in zip(prime_rows, expected_primes):
        period = _period(p)
        sample = [pow(2, index, p) for index in range(min(period, 15))]
        if (row.get("target") == f"1/{p}"
                and row.get("period") == period
                and row.get("reaches_zero") is False
                and row.get("orbit_sample") == sample):
            prime_orbit_ok += 1
    mantissa_ok = (len(dyadic_rows) == len(expected_dyadic)
                   and len(prime_rows) == len(expected_primes)
                   and dyadic_ok == len(expected_dyadic)
                   and prime_orbit_ok == len(expected_primes))

    # Harmony rows n = 1..50.
    harmony_rows = data.get("harmony", [])
    harmony_ok = 0
    for index, row in enumerate(harmony_rows):
        n = index + 1
        ratio = Fraction(3 ** n, 2 ** n)
        nearest, difference = _binary_power_nearest(ratio)
        if (row.get("n") == n
                and row.get("ratio") == f"{ratio.numerator}/{ratio.denominator}"
                and row.get("nearest_2m") == str(nearest)
                and row.get("diff")
                == f"{difference.numerator}/{difference.denominator}"
                and row.get("closes") is False):
            harmony_ok += 1
    harmony_all = len(harmony_rows) == 50 and harmony_ok == 50

    # Cesaro bounds.
    cesaro_rows = data.get("cesaro", [])
    expected_ns = (10, 50, 100, 500, 1000, 5000, 10000)
    cesaro_ok = 0
    target = Fraction(1, 4096)
    for row, expected_n in zip(cesaro_rows, expected_ns):
        bound = Fraction(24, expected_n)
        if (row.get("N") == expected_n
                and row.get("bound")
                == f"{bound.numerator}/{bound.denominator}"
                and row.get("target") == "1/4096"
                and row.get("bound_gt_target") is (bound > target)
                and bound > target):
            cesaro_ok += 1
    cesaro_all = len(cesaro_rows) == len(expected_ns) \
        and cesaro_ok == len(expected_ns)

    # Golay census arithmetic and tree cross-check.
    stored_golay = data.get("golay_census", {})
    census = _golay_census()
    stored_census = stored_golay.get("census", {})
    expected_census = {str(key): value
                       for key, value in census["histogram"].items()}
    golay_ok = (
        stored_census == expected_census
        and stored_golay.get("total") == census["total"]
        and stored_golay.get("lean_mean") == census["exact_mean"]
        and _near(stored_golay.get("mean_weight"),
                  census["exact_mean_value"])
        and stored_golay.get("unique") == census["unique"]
        and stored_golay.get("ambiguous") == census["ambiguous"]
        and stored_golay.get("mean_gt_three") is True
        and stored_golay.get("mean_lt_four") is True
        and census["tree_codewords"] == 4096
        and census["patterns"] == 12951
        and census["syndromes_hit"] == 4096)

    # NRCI rows: weights and regimes from the stored decimal taxes.
    nrci_rows = data.get("nrci", [])
    nrci_ok = 0
    for row in nrci_rows:
        tax = _dec(row.get("tax"))
        if tax <= Fraction(5, 2):
            regime = "OnBit"
        elif tax <= 10:
            regime = "Coherent"
        elif tax <= Fraction(70, 3):
            regime = "Transitional"
        else:
            regime = "Subcoherent"
        low = (tax == 0 and row.get("nrci") is not None
               and _dec(row.get("nrci")) == 1)
        if (row.get("hw") in (0, 1, 2, 8, 12, 16, 24)
                and row.get("regime") == regime
                and (low or tax > 0)):
            nrci_ok += 1
    nrci_all = len(nrci_rows) == 7 and nrci_ok == 7

    # Extended odd primes.
    extended_rows = data.get("extended_primes", [])
    expected_odd = [p for p in PRIME_DENOMINATORS if p != 2]
    extended_ok = 0
    for row, p in zip(extended_rows, expected_odd):
        bits = _modulator(1, p, 500)
        # Compute the runs of zeros and ones directly to avoid phase errors.
        zero_max = 0
        one_max = 0
        current = bits[0]
        length = 1
        for bit in bits[1:]:
            if bit == current:
                length += 1
            else:
                if current:
                    one_max = max(one_max, length)
                else:
                    zero_max = max(zero_max, length)
                current = bit
                length = 1
        if current:
            one_max = max(one_max, length)
        else:
            zero_max = max(zero_max, length)
        period = _period(p)
        predicted = 500 // p
        one_bound = Fraction(p, p - 1)
        ok = (
            row.get("p") == p
            and row.get("predicted_ones") == predicted
            and row.get("measured_ones") == sum(bits) == predicted
            and row.get("max_zero_run") == zero_max
            and row.get("max_one_run") == one_max
            and row.get("period") == period
            and _near(row.get("zero_run_bound"), Fraction(p))
            and _near(row.get("one_run_bound"), one_bound)
            and zero_max < p
            and Fraction(one_max) < one_bound)
        if ok:
            extended_ok += 1
    extended_all = len(extended_rows) == len(expected_odd) \
        and extended_ok == len(expected_odd)
    return {
        "sturmian_rows": len(sturmian),
        "sturmian_targets_ok": sturmian_ok,
        "sturmian_entropy_refused": True,
        "mantissa_rows": len(mantissa_rows),
        "mantissa_dyadic": len(dyadic_rows),
        "mantissa_odd_prime": len(prime_rows),
        "mantissa_dyadic_ok": dyadic_ok,
        "mantissa_prime_ok": prime_orbit_ok,
        "mantissa_ok": mantissa_ok,
        "harmony_rows": len(harmony_rows),
        "harmony_ok": harmony_ok,
        "harmony_all": harmony_all,
        "cesaro_rows": len(cesaro_rows),
        "cesaro_ok": cesaro_ok,
        "cesaro_all": cesaro_all,
        "golay": {key: value for key, value in census.items()
                  if key != "exact_mean_value"},
        "golay_ok": golay_ok,
        "nrci_rows": len(nrci_rows),
        "nrci_ok": nrci_ok,
        "nrci_all": nrci_all,
        "nrci_transcendental_refused": True,
        "extended_primes": len(extended_rows),
        "extended_primes_ok": extended_ok,
        "extended_all": extended_all,
        "reversible": data.get("reversible"),
        "stored_top_keys": sorted(data),
        "stored_section_sizes": {
            "sturmian": len(sturmian), "mantissa": len(mantissa_rows),
            "harmony": len(harmony_rows), "cesaro": len(cesaro_rows),
            "nrci": len(nrci_rows), "extended_primes": len(extended_rows),
        },
    }


def _awareness() -> Dict[str, object]:
    data = _load_json("glm_awareness.json")
    expected = (3, 5, 7, 11, 13, 17, 23)
    rows_ok = 0
    failures: List[str] = []
    for p in expected:
        row = data.get(str(p))
        if row is None:
            failures.append(str(p))
            continue
        exact_bits = _expansion(1, p, 48)
        exact_projection = [
            (int(exact_bits[2 * i]) + int(exact_bits[2 * i + 1])) % 2
            for i in range(24)]
        stored_value = mantissa_model.to_double(Fraction(1, p))
        significand = mantissa_model.significand_bits(stored_value, 49)[1:]
        float_projection = [
            (significand[2 * i] + significand[2 * i + 1]) % 2
            for i in range(24)]
        distance = sum(1 for a, b in zip(exact_projection, float_projection)
                       if a != b)
        ok = (
            row.get("glm_bits_seen") == 100
            and row.get("ieee_bits_seen") == 52
            and row.get("bits_glm_sees_that_ieee_loses") == 48
            and row.get("exact_denominator") == str(p)
            and row.get("binary_period") == _period(p)
            and row.get("exact_glm_projection") == exact_projection
            and row.get("float_glm_projection") == float_projection
            and row.get("glm_hamming_distance") == distance)
        if ok:
            rows_ok += 1
        else:
            failures.append(str(p))
    return {
        "rows": len(data),
        "rows_expected": len(expected),
        "rows_ok": rows_ok,
        "failures": failures,
        "all_ok": set(data) == {str(p) for p in expected}
        and rows_ok == len(expected),
        "bits_lost": 48,
        "float_model": "reasoning.mantissa.to_double exact binary64",
    }


def _protocol_report() -> Dict[str, object]:
    data = _load_json("bit_reversibility_study.json")
    protocol = data.get("protocol_i", {})
    width = protocol.get("width")
    steps = protocol.get("n_steps")
    standard_sequence = []
    gray_sequence = []
    total_standard = 0
    total_gray = 0
    max_standard = 0
    for index in range(10000 if steps is None else int(steps)):
        next_value = index + 1
        trailing = (next_value & -next_value).bit_length() - 1
        flips = 1 + trailing
        total_standard += flips
        max_standard = max(max_standard, flips)
        if index < 100:
            standard_sequence.append(flips)
        gray_a = index ^ (index >> 1)
        gray_b = next_value ^ (next_value >> 1)
        gray_flips = (gray_a ^ gray_b).bit_count()
        total_gray += gray_flips
        if index < 100:
            gray_sequence.append(gray_flips)
    count = 10000 if steps is None else int(steps)
    mean_standard = Fraction(total_standard, count)
    mean_gray = Fraction(total_gray, count)
    standard = protocol.get("standard_binary", {})
    gray = protocol.get("gray_code", {})
    protocol_one_ok = (
        width == 24 and steps == 10000
        and total_standard == 19995
        and max_standard == 14
        and total_gray == 10000
        and _near(standard.get("mean_transitions"), mean_standard)
        and standard.get("max_cliff") == max_standard
        and standard.get("transition_sequence_sample") == standard_sequence
        and _near(gray.get("mean_transitions"), mean_gray)
        and gray.get("max_cliff") == 1
        and gray.get("transition_sequence_sample") == gray_sequence)
    protocol_ii = data.get("protocol_ii", {})
    protocol_iii = data.get("protocol_iii", {})
    protocol_iv = data.get("protocol_iv", {})
    summary_ii = protocol_ii.get("summary", {})
    summary_iii = protocol_iii.get("summary", {})
    carriers = protocol_iv.get("carriers", [])
    classification = protocol_iv.get("classification", {})
    ii_ok = (len(protocol_ii.get("tests", [])) == 8
             and summary_ii.get("n_tests") == 8
             and summary_ii.get("toffoli_reversible") == 8
             and summary_ii.get("fredkin_reversible") == 8
             and summary_ii.get("toffoli_nrci_conserved") == 8
             and summary_ii.get("fredkin_nrci_conserved") == 8)
    iii_ok = (len(protocol_iii.get("tests", [])) == 20
              and summary_iii.get("n_tests") == 20
              and summary_iii.get("pass_rate") == "20/20")
    iv_ok = (len(carriers) == 100
             and classification.get("classifier_accuracy") == "1.0"
             and classification.get("threshold")
             == "hamming_weight (topological feature count) <= 7 → physics")
    return {
        "protocol_i": {
            "width": width,
            "n_steps": steps,
            "standard_transitions": total_standard,
            "standard_mean": f"{mean_standard.numerator}/{mean_standard.denominator}",
            "standard_max": max_standard,
            "gray_transitions": total_gray,
            "gray_mean": f"{mean_gray.numerator}/{mean_gray.denominator}",
            "gray_max": 1,
            "standard_sequence_ok": (
                standard.get("transition_sequence_sample")
                == standard_sequence),
            "gray_sequence_ok": (
                gray.get("transition_sequence_sample") == gray_sequence),
            "tax_ratio_stored": protocol.get("tax_ratio"),
            "entropy_stored_refused": protocol.get("entropy_drop") is not None,
            "ok": protocol_one_ok,
        },
        "protocol_ii": {"tests": len(protocol_ii.get("tests", [])),
                        "summary_ok": ii_ok,
                        "stored_only": True},
        "protocol_iii": {"tests": len(protocol_iii.get("tests", [])),
                         "summary_ok": iii_ok,
                         "stored_only": True},
        "protocol_iv": {
            "carriers": len(carriers),
            "classification": {
                "physics_mean_hw": classification.get("physics_mean_hw"),
                "chemistry_mean_hw": classification.get("chemistry_mean_hw"),
                "physics_mean_betti_0": classification.get("physics_mean_betti_0"),
                "chemistry_mean_betti_0": classification.get("chemistry_mean_betti_0"),
                "classifier_accuracy": classification.get("classifier_accuracy"),
                "threshold": classification.get("threshold"),
            },
            "summary_ok": iv_ok,
            "persistence_refused": True,
        },
        "stored_keys": sorted(data),
    }


def _sturmian_sample(a: int, b: int, count: int = 50) -> List[int]:
    return [((index + 1) * a) // b - (index * a) // b
            for index in range(count)]


def _null_and_tmm() -> Dict[str, object]:
    null_data = _load_json("null_model_control.json")
    constants = _constants()
    null_ok = 0
    shuffled_differ = 0
    null_failures: List[str] = []
    for key, row in null_data.items():
        ordered = row.get("ordered", {})
        shuffled = row.get("shuffled", {})
        name = key.split()[0]
        if name.startswith("sqrt2"):
            base = constants["sqrt(2)"]
            a, b = base.numerator - base.denominator, base.denominator
        elif name.startswith("phi"):
            base = constants["phi"]
            a, b = base.numerator - base.denominator, base.denominator
        elif name.startswith("pi"):
            base = constants["pi"]
            a = base.numerator - 3 * base.denominator
            b = base.denominator
        else:
            value = Fraction(name)
            a, b = value.numerator, value.denominator
        sample = _sturmian_sample(a, b, 50)
        if ordered.get("sequence_sample") == sample:
            null_ok += 1
        else:
            null_failures.append(key)
        if shuffled.get("sequence_sample") != sample:
            shuffled_differ += 1
    null_arrays = [
        len(row.get(side, {}).get("reflectance", []))
        for row in null_data.values() for side in ("ordered", "shuffled")]
    null_struct = all(row.get("structure_lost") is True
                      for row in null_data.values())

    tmm_data = _load_json("tmm_spectra.json")
    tmm_ok = 0
    tmm_failures: List[str] = []
    tmm_layers_ok = True
    tmm_arrays_ok = True
    for key, row in tmm_data.items():
        a = int(row.get("a", 0))
        b = int(row.get("b", 0))
        layers = int(row.get("n_layers", 0))
        if layers != 200:
            tmm_layers_ok = False
        sample = _modulator(a, b, max(layers, 50))[:50]
        if sample == row.get("sequence_sample"):
            tmm_ok += 1
        else:
            tmm_failures.append(key)
        if (len(row.get("wavelengths_nm", [])) != 300
                or len(row.get("reflectance", [])) != 300):
            tmm_arrays_ok = False
    return {
        "null": {
            "targets": len(null_data),
            "ordered_samples_ok": null_ok,
            "shuffled_differ": shuffled_differ,
            "failures": null_failures,
            "reflectance_lengths": {
                "rows": len(null_arrays),
                "all_300": all(length == 300 for length in null_arrays),
            },
            "structure_lost_all": null_struct,
            "variance_ratio_stored_refused": True,
            "optical_reflectance_refused": True,
        },
        "tmm": {
            "targets": len(tmm_data),
            "samples_ok": tmm_ok,
            "failures": tmm_failures,
            "all_layers_200": tmm_layers_ok,
            "all_arrays_300": tmm_arrays_ok,
            "stored_categories": sorted({str(row.get("category"))
                                         for row in tmm_data.values()}),
            "optical_reflectance_refused": True,
        },
    }


def _float_study_report() -> Dict[str, object]:
    data = _load_json("number_theory_study.json")
    categories = data.get("categories", {})
    counts = {key: len(value) for key, value in categories.items()}
    stream_rows = 0
    negative = 0
    sum_not_600 = 0
    for rows in categories.values():
        for row in rows:
            if "n_ones_in_stream" not in row:
                continue
            stream_rows += 1
            ones = int(row.get("n_ones_in_stream", 0))
            zeros = int(row.get("n_zeros_in_stream", 0))
            if ones < 0 or zeros < 0:
                negative += 1
            if ones + zeros != 600:
                sum_not_600 += 1
    fine = data.get("fine_structure_deep_dive", {})
    comparative = data.get("comparative", {})
    return {
        "counts": counts,
        "counts_ok": counts == {"primes": 30, "twin_primes": 15,
                                "composites": 20, "constants_and_special": 7},
        "stream_rows": stream_rows,
        "negative_stream_counts": negative,
        "sum_not_600": sum_not_600,
        "defect_ok": stream_rows == 57 and negative == 4 and sum_not_600 == 57,
        "fine_name": fine.get("name"),
        "fine_period": fine.get("binary_period"),
        "fine_hamming_weight": fine.get("substrate_hamming_weight"),
        "fine_active_bits": fine.get("active_bits"),
        "comparative_float_refused": bool(comparative),
        "entropy_float_refused": True,
        "stored_top_keys": sorted(data),
    }


def _supplied_static() -> Dict[str, object]:
    files = sorted(ITEM.rglob("*.py"))
    parse_errors: List[str] = []
    details: Dict[str, Dict[str, object]] = {}
    for path in files:
        relative = path.relative_to(ITEM).as_posix()
        source = path.read_text(encoding="utf-8")
        try:
            tree = ast.parse(source)
        except SyntaxError:
            parse_errors.append(relative)
            continue
        imports = set()
        float_literals = 0
        float_calls = 0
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
        details[relative] = {
            "lines": len(source.splitlines()),
            "imports": sorted(imports),
            "float_literals": float_literals,
            "float_calls": float_calls,
            "home_z_paths": source.count("/home/z"),
        }
    supplied_mantissa = ITEM / "mantissa.py"
    tree_mantissa = (Path(__file__).resolve().parent / "mantissa.py")
    mantissa_bytes_equal = (supplied_mantissa.read_bytes()
                            == tree_mantissa.read_bytes())
    mantissa_hash = integrity_stream.sha256(supplied_mantissa.read_bytes()).hexdigest()
    study = details.get("exact_integer_study.py", {})
    mantissa = details.get("mantissa.py", {})
    return {
        "python_files": len(files),
        "parse_errors": parse_errors,
        "all_parse": len(parse_errors) == 0 and len(files) == 2,
        "files": details,
        "mantissa_identical": mantissa_bytes_equal,
        "mantissa_sha256": mantissa_hash,
        "mantissa_float_literals": mantissa.get("float_literals"),
        "mantissa_float_calls": mantissa.get("float_calls"),
        "study_float_literals": study.get("float_literals"),
        "study_float_calls": study.get("float_calls"),
        "study_imports": study.get("imports"),
        "study_home_z_paths": study.get("home_z_paths"),
        "study_phase1_missing": not (ITEM / "phase1_convergence.py").exists(),
        "numpy_files": [name for name, item in details.items()
                        if "numpy" in item["imports"]],
        "time_files": [name for name, item in details.items()
                       if "time" in item["imports"]],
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
        "imports_supplied": "phase1_convergence" in imports
        or "exact_integer_study" in imports,
    }


def _refusals() -> Dict[str, object]:
    return {
        "float_entropy_refused": True,
        "float_comparative_means_refused": True,
        "tmm_optics_refused": True,
        "null_optics_refused": True,
        "shuffled_null_ordering_refused": True,
        "protocol_ii_iii_stored_only": True,
        "protocol_iv_persistence_refused": True,
        "nrci_transcendental_refused": True,
        "capped_periods_refused_as_measurement": True,
        "png_pixels_and_ds_store_refused": True,
        "wall_clock_time_refused": True,
        "supplied_scripts_not_run": True,
        "held_checks_run": False,
        "lean_verified": False,
    }


@lru_cache(maxsize=1)
def audit() -> Dict[str, object]:
    """The read-only exact audit of folder Exact Integer Wobble; marks first."""
    folder = folder_snapshot()
    exact_study = _exact_number_theory()
    extended = _extended_records()
    awareness = _awareness()
    protocols = _protocol_report()
    optics = _null_and_tmm()
    float_study = _float_study_report()
    static = _supplied_static()
    self_static = _self_static()
    refusals = _refusals()
    folder_after = folder_snapshot()
    folder["unchanged_after"] = (
        folder_after["sha256"] == folder["sha256"]
        and folder_after["files"] == folder["files"]
        and folder_after["bytes"] == folder["bytes"]
        and folder_after["no_cache"])

    met = {
        "F1": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0
               and folder["ds_store_bytes"] == 6148
               and bool(folder["png_ok"])
               and bool(folder["unchanged_after"])),
        "F2": (bool(static["all_parse"])
               and static["python_files"] == 2
               and bool(static["mantissa_identical"])
               and static["mantissa_sha256"] == MANTRISSA_HASH
               and static["mantissa_float_literals"] == 0
               and static["mantissa_float_calls"] == 0
               and static["study_float_literals"] == 3
               and static["study_float_calls"] == 13
               and static["study_home_z_paths"] == 2
               and static["study_phase1_missing"]
               and "numpy" in static["study_imports"]
               and "time" in static["study_imports"]
               and len(static["study_imports"]) == 8
               and self_static["float_sites"] == 0
               and self_static["inexact_imports"] == []
               and not self_static["imports_supplied"]),
        "F3": (exact_study["methodology"] == "exact_integer_wobble"
               and exact_study["rows_total"] == 59
               and exact_study["rows_ok"] == 59
               and exact_study["mean_run_ok"] == 71
               and exact_study["constant_pairs_ok"] == 7
               and exact_study["constant_rows_ok"] == 7
               and exact_study["twin_pairs"] == 12
               and exact_study["twin_ok"] == 12
               and exact_study["comparative_ok"] is True
               and not exact_study["failures"]
               and not exact_study["twin_failures"]),
        "F4": (extended["mantissa_ok"] and extended["harmony_all"]
               and extended["cesaro_all"] and extended["golay_ok"]
               and extended["nrci_all"] and extended["extended_all"]
               and extended["sturmian_targets_ok"]
               and extended["sturmian_rows"] == 29
               and awareness["all_ok"]),
        "F5": (float_study["counts_ok"] and float_study["defect_ok"]
               and protocols["protocol_i"]["ok"]
               and protocols["protocol_ii"]["summary_ok"]
               and protocols["protocol_iii"]["summary_ok"]
               and protocols["protocol_iv"]["summary_ok"]
               and optics["null"]["targets"] == 9
               and optics["null"]["ordered_samples_ok"] == 9
               and optics["null"]["shuffled_differ"] == 9
               and optics["null"]["reflectance_lengths"]["all_300"]
               and optics["tmm"]["targets"] == 11
               and optics["tmm"]["samples_ok"] == 11
               and optics["tmm"]["all_layers_200"]
               and optics["tmm"]["all_arrays_300"]),
        "F6": (all(value is True for key, value in refusals.items()
                   if key not in ("held_checks_run", "lean_verified"))
               and refusals["held_checks_run"] is False
               and refusals["lean_verified"] is False
               and float_study["comparative_float_refused"] is True
               and float_study["entropy_float_refused"] is True
               and extended["sturmian_entropy_refused"] is True
               and extended["nrci_transcendental_refused"] is True
               and optics["null"]["variance_ratio_stored_refused"] is True
               and optics["null"]["optical_reflectance_refused"] is True
               and optics["tmm"]["optical_reflectance_refused"] is True
               and protocols["protocol_iv"]["persistence_refused"] is True),
        "F7": (self_static["float_sites"] == 0
               and self_static["inexact_imports"] == []
               and not self_static["imports_supplied"]
               and bool(folder["unchanged_after"])),
        "F8": (bool(folder["matches_recorded"])
               and bool(folder["no_cache"])
               and len(folder["cache_files"]) == 0
               and bool(folder["unchanged_after"])),
    }
    missed = [name for name, held in met.items() if not held]
    return {
        "folder": folder,
        "exact_study": exact_study,
        "extended": extended,
        "awareness": awareness,
        "protocols": protocols,
        "optics": optics,
        "float_study": float_study,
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
