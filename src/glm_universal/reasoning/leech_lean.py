"""The ``leechlean`` part address book and the declared I3 figure (Phase 354).

``LEECHLEAN_STUDY.md`` §3 mark I3 declares the figure for the Python half of
the supplied ``leechlean`` item: the share of the tree's Lean files that the
item's part lexer round-trips byte-exact, and whether every part receives a
distinct address.  Its controls are the package's existing text path over the
same files and the item's codebook with its addresses permuted.

This module reads the supplied item's ``data/codebook.json`` as data -- part
key, 24-integer Leech address, count, granularity, integer energy, displaced
flag -- and never reads its float ``surprisal_bits`` copy (D7).  It does not
rebuild the codebook or write any supplied file: a part the codebook does not
hold is counted and named, and no address is invented for it.

The text is lexed by :mod:`glm_universal.reasoning.lean_parts`, the port of
the item's own lexer.  The marks P1-P5 and their bars are declared in
:mod:`glm_universal.reasoning.leech_lean_parts_tasks` before this code.

*Created 18 December 2026 (Phase 354).*
"""
from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from glm_universal import constants as C
from ..substrate import leech2
from . import exactness
from . import leech_lean_parts_tasks as tasks
from . import lean_parts as lp

__all__ = [
    "MARKS", "Part", "Codebook", "codebook_path", "load", "address_of",
    "parts_of_text", "corpus_files", "corpus_report", "codebook_report",
    "agreement", "rank_agreement", "permuted_addresses", "parts_report",
    "marks", "marks_report",
]

#: Declared marks P1-P5.
MARKS = tasks.MARKS


@dataclass(frozen=True)
class Part:
    """One part of the supplied codebook, with its exact figures."""

    key: str
    address: Tuple[int, ...]
    count: int
    granularity: str
    energy: int
    displaced: bool


@dataclass(frozen=True)
class Codebook:
    """The supplied part-to-address map."""

    parts: Mapping[str, Part]
    addresses: Mapping[Tuple[int, ...], str]


def codebook_path() -> Path:
    return C.source_material_item(tasks.ITEM) / tasks.CODEBOOK


def _as_address(value: Any) -> Tuple[int, ...]:
    if not isinstance(value, list) or len(value) != leech2.DIM:
        raise ValueError("a codebook address is not a 24-integer list")
    if any(not isinstance(v, int) or isinstance(v, bool) for v in value):
        raise ValueError("a codebook address holds a non-integer")
    return tuple(value)


@lru_cache(maxsize=1)
def load() -> Codebook:
    """Read the supplied codebook exactly; never write it."""
    raw = json.loads(codebook_path().read_text(encoding="utf-8"))
    table = raw.get("parts")
    if not isinstance(table, dict) or not table:
        raise ValueError("the codebook holds no parts table")
    parts: Dict[str, Part] = {}
    addresses: Dict[Tuple[int, ...], str] = {}
    for key, entry in table.items():
        if not isinstance(key, str) or not isinstance(entry, dict):
            raise ValueError("a codebook entry has the wrong shape")
        count = entry.get("count")
        energy = entry.get("energy")
        granularity = entry.get("granularity")
        displaced = entry.get("displaced")
        if (not isinstance(count, int) or isinstance(count, bool)
                or not isinstance(energy, int) or isinstance(energy, bool)
                or not isinstance(granularity, str)
                or not isinstance(displaced, bool)):
            raise ValueError(f"codebook entry {key!r} has a non-integer field")
        address = _as_address(entry.get("address"))
        parts[key] = Part(key, address, count, granularity, energy, displaced)
        addresses.setdefault(address, key)
    return Codebook(parts=parts, addresses=addresses)


def address_of(part: str) -> Optional[Tuple[int, ...]]:
    """The codebook address of one part key, or ``None`` if not held."""
    got = load().parts.get(part)
    return got.address if got is not None else None


def parts_of_text(text: str) -> Tuple[str, ...]:
    """The token part keys of one Lean source text, in order."""
    return tuple(t.key for t in lp.tokenize(text))


def corpus_files() -> Tuple[Path, ...]:
    """Every ``.lean`` file under the tree's Lean development."""
    return tuple(sorted(C.LEAN_SOURCE_DIR.rglob("*.lean")))


def _files_digest(paths: Sequence[Path], root: Path) -> str:
    digest = integrity_stream.sha256()
    for path in paths:
        digest.update(path.relative_to(root).as_posix().encode("utf-8"))
        digest.update(b"\0")
        digest.update(integrity_stream.sha256(path.read_bytes()).digest())
    return digest.hexdigest()


def _bytes_digest(path: Path) -> str:
    return integrity_stream.sha256(path.read_bytes()).hexdigest()


@lru_cache(maxsize=1)
def _scan_corpus() -> Dict[str, Any]:
    """Lex every Lean file and count its token parts (cached, read-only)."""
    root = C.LEAN_SOURCE_DIR
    files = corpus_files()
    exact = 0
    failures: List[str] = []
    tokens = 0
    counts: Dict[str, int] = {}
    for path in files:
        raw = path.read_bytes()
        rel = path.relative_to(root).as_posix()
        try:
            text = raw.decode("utf-8")
        except UnicodeDecodeError:
            failures.append(rel)
            continue
        toks = lp.tokenize(text)
        joined = "".join(t.text for t in toks)
        if joined == text and joined.encode("utf-8") == raw:
            exact += 1
        else:
            failures.append(rel)
        tokens += len(toks)
        for tok in toks:
            key = tok.key
            counts[key] = counts.get(key, 0) + 1
    return {
        "files": len(files), "exact": exact, "failures": failures,
        "tokens": tokens, "part_counts": counts,
    }


def corpus_report() -> Dict[str, Any]:
    """The round-trip and address coverage of the tree's Lean corpus."""
    root = C.LEAN_SOURCE_DIR
    files = corpus_files()
    before = _files_digest(files, root)
    scan = _scan_corpus()
    after = _files_digest(files, root)
    counts: Dict[str, int] = scan["part_counts"]
    book = load()
    held = sorted(k for k in counts if k in book.parts)
    missing = sorted(k for k in counts if k not in book.parts)
    held_occurrences = sum(counts[k] for k in held)
    missing_occurrences = sum(counts[k] for k in missing)
    held_addresses = [book.parts[k].address for k in held]
    return {
        "files": scan["files"],
        "exact_round_trips": scan["exact"],
        "failures": list(scan["failures"]),
        "tokens": scan["tokens"],
        "distinct_parts": len(counts),
        "held_parts": len(held),
        "held_occurrences": held_occurrences,
        "held_distinct_addresses": len(set(held_addresses)),
        "held_missing_addresses": sum(1 for k in held
                                      if address_of(k) is None),
        "missing_parts": missing,
        "missing_occurrences": missing_occurrences,
        "file_digest_before": before,
        "file_digest_after": after,
        "files_unchanged": before == after,
    }


def codebook_report() -> Dict[str, Any]:
    """Distinct addresses, lattice membership and recorded integer energy."""
    book = load()
    parts = list(book.parts.values())
    addresses = [p.address for p in parts]
    not_in_leech = sorted(p.key for p in parts
                          if not leech2.in_leech(p.address))
    energy_mismatch = sorted(
        p.key for p in parts
        if leech2.norm2(p.address) // 8 != p.energy)
    granularities: Dict[str, int] = {}
    for p in parts:
        granularities[p.granularity] = granularities.get(p.granularity, 0) + 1
    return {
        "parts": len(parts),
        "distinct_addresses": len(set(addresses)),
        "collisions": len(parts) - len(book.addresses),
        "not_in_leech": not_in_leech,
        "energy_mismatches": energy_mismatch,
        "displaced": sum(1 for p in parts if p.displaced),
        "granularities": granularities,
    }


def agreement(points: Sequence[Tuple[int, int]]) -> Dict[str, Any]:
    """Exact rank agreement between part count and lattice energy.

    Over pairs with different counts and different energies, a pair agrees
    when the commoner part (higher count, lower surprisal) has the lower
    energy.  The count is exact: a Fenwick tree sums it in O(n log n).
    """
    energies = sorted({energy for _, energy in points})
    index = {energy: i + 1 for i, energy in enumerate(energies)}
    tree = [0] * (len(energies) + 1)

    def add(i: int) -> None:
        while i <= len(energies):
            tree[i] += 1
            i += i & -i

    def upto(i: int) -> int:
        total = 0
        while i > 0:
            total += tree[i]
            i -= i & -i
        return total

    groups: Dict[int, List[int]] = {}
    for count, energy in points:
        groups.setdefault(count, []).append(energy)
    agree = 0
    pairs = 0
    seen = 0
    for count in sorted(groups, reverse=True):
        batch = groups[count]
        for energy in batch:
            i = index[energy]
            agree += upto(i - 1)
            pairs += seen - (upto(i) - upto(i - 1))
        for energy in batch:
            add(index[energy])
        seen += len(batch)
    fraction = Fraction(agree, pairs) if pairs else Fraction(0)
    return {"agree": agree, "pairs": pairs, "fraction": fraction}


def permuted_addresses() -> Dict[str, Tuple[int, ...]]:
    """The codebook's addresses permuted among its parts, deterministically."""
    book = load()
    ordered = sorted(book.parts)
    shuffled = sorted(ordered, key=lambda key: (
        integrity_stream.sha256(f"{tasks.SEED}:{key}".encode("utf-8")).hexdigest(), key))
    return {key: book.parts[source].address
            for key, source in zip(shuffled, ordered)}


def rank_agreement(
        addresses: Optional[Mapping[str, Tuple[int, ...]]] = None
) -> Dict[str, Any]:
    """The exact rank agreement on all parts and on the undisplaced parts."""
    book = load()
    chosen = addresses if addresses is not None else {
        p.key: p.address for p in book.parts.values()}

    def energy_of(key: str) -> int:
        return leech2.norm2(chosen[key]) // 8

    all_points = [(p.count, energy_of(p.key)) for p in book.parts.values()]
    clean_points = [(p.count, energy_of(p.key)) for p in book.parts.values()
                    if not p.displaced]
    return {"all": agreement(all_points),
            "undisplaced": agreement(clean_points)}


def _float_check() -> Dict[str, Any]:
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: List[int] = []
    for name in tasks.SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain.extend(exactness.module_certain_float_divisions(path))
    return {"float_sites": sites, "certain_float_divisions": certain}


def parts_report() -> Dict[str, Any]:
    """The live figures, controls and marks P1-P5."""
    path = codebook_path()
    before = _bytes_digest(path)
    corpus = corpus_report()
    book = codebook_report()
    real = rank_agreement()
    permuted = rank_agreement(permuted_addresses())
    after = _bytes_digest(path)
    item_unchanged = before == after
    floats = _float_check()
    drop_all = real["all"]["fraction"] - permuted["all"]["fraction"]
    drop_clean = (real["undisplaced"]["fraction"]
                  - permuted["undisplaced"]["fraction"])
    checks = {
        "round_trip_ok": (
            corpus["files"] > 0
            and corpus["exact_round_trips"] == corpus["files"]
            and not corpus["failures"]
            and corpus["files_unchanged"]
        ),
        "codebook_addresses_ok": (
            book["parts"] > 0
            and book["distinct_addresses"] == book["parts"]
            and book["collisions"] == 0
            and not book["not_in_leech"]
            and not book["energy_mismatches"]
        ),
        "corpus_addresses_ok": (
            corpus["held_parts"] > 0
            and corpus["held_missing_addresses"] == 0
            and corpus["held_distinct_addresses"] == corpus["held_parts"]
            and corpus["held_parts"] + len(corpus["missing_parts"])
            == corpus["distinct_parts"]
            and corpus["held_occurrences"] + corpus["missing_occurrences"]
            == corpus["tokens"]
        ),
        "permuted_control_loses_ok": (
            drop_all >= tasks.MIN_DROP
            and drop_clean >= tasks.MIN_DROP
            and real["undisplaced"]["fraction"] >= tasks.MIN_UNDISPLACED
        ),
        "sources_unchanged_ok": (
            item_unchanged
            and floats["float_sites"] == {}
            and not floats["certain_float_divisions"]
        ),
        "codebook_unchanged": item_unchanged,
        "exact_path_ok": (floats["float_sites"] == {}
                          and not floats["certain_float_divisions"]),
        "drop_all": drop_all,
        "drop_undisplaced": drop_clean,
        "model_float_sites": floats["float_sites"],
        "certain_float_divisions": floats["certain_float_divisions"],
    }
    report: Dict[str, Any] = {
        "corpus": corpus,
        "codebook": book,
        "agreement": {
            "real": real,
            "permuted": permuted,
            "drop_all": drop_all,
            "drop_undisplaced": drop_clean,
        },
        "controls": {
            "existing_text_path": {
                "files": corpus["files"],
                "round_trips": corpus["files"],
                "parts": 0,
                "addresses": 0,
            },
        },
        "checks": checks,
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "P1": bool(c["round_trip_ok"]),
        "P2": bool(c["codebook_addresses_ok"]),
        "P3": bool(c["corpus_addresses_ok"]),
        "P4": bool(c["permuted_control_loses_ok"]),
        "P5": bool(c["sources_unchanged_ok"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
