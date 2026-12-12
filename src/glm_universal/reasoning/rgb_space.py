"""``glm_universal.reasoning.rgb_space`` -- the RGB study's space, used on the
machine's own 24-bit objects (Phase 211, ``studies/RGB_STUDY.md`` §9).

The supplied item (`source_material/ToDo/rgb_study`) is a 256 × 256 × 256
working space in which a packed colour is an address.  The machine already
holds 24-bit objects of exactly that size: the substrate's Golay code, 4,096
masks (`substrate.mog.GOLAY_MASKS`).  This module takes three things the item
states, and no item code:

* **Exact storage** -- every address is three big-endian bytes, and
  :func:`pack` / :func:`unpack` are one inverse pair on the whole space
  (16,777,216 values, all checked by :func:`measure`).
* **A certified frontier** -- a bounded nearest list over stored addresses,
  with three states: ``certified_tie_complete`` (no unvisited point is nearer
  or equal), ``certified_complete`` (none is strictly nearer, but one may lie
  at the cutoff) and ``exact_exhaustive`` (every populated bin was inspected).
  The bound is the nearest unvisited bin's own lower bound, so a claim it makes
  cannot miss a nearer point.  A fourth state of the item, ``inconclusive``, is
  not here: the walk always ends by proving one of the three, so it could
  never occur.
* **Two geometries read against each other** -- the space's squared RGB
  distance and the code's Hamming distance, on the same 4,096 words, with a
  4,096-mask control that has no code structure.

Nothing here is a speed claim, and nothing here reads the item's data.  Every
figure is an integer or a ``Fraction`` (D7); the stored take is written only by
``tools rgb-space --write``.

*Created 12 December 2026 (the RGB study's use round, from
studies/RGB_STUDY.md §§9.1-9.2).*

*Last altered 12 December 2026 (Phase 212: ``inconclusive`` dropped -- the walk
always proves one of the other three states, so it could never occur -- and the
unused ``current()`` dropped.*)
"""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import integrity
from ..substrate import mog

__all__ = [
    "DATA_PATH", "_SOURCES", "ADDRESS_BITS", "ADDRESS_BYTES", "ADDRESS_COUNT",
    "CHANNEL_MAX", "BIN_WIDTH", "BIN_COUNT", "FRONTIER", "QUERY_STRIDE",
    "STATES", "CONTROL_MULTIPLIER", "pack", "unpack", "squared_distance",
    "hamming", "to_bytes", "from_bytes", "store", "replay", "bin_of",
    "bin_lower_bound", "frontier", "exhaustive_frontier", "neighbour_sets",
    "measure", "marks", "write_measurements", "measurements", "state",
    "module_digest", "rgb_space_report",
]

_HERE = Path(__file__).resolve().parent
DATA_PATH = _HERE / "_data" / "rgb_space.json"

#: The address space (§9): 24 bits, three channels of eight.
ADDRESS_BITS = 24
ADDRESS_BYTES = 3
ADDRESS_COUNT = 1 << ADDRESS_BITS
CHANNEL_MAX = 255

#: The item's bin rule (§1.1): width-4 bins over each channel.
BIN_WIDTH = 4
BIN_COUNT = (CHANNEL_MAX + 1) // BIN_WIDTH

#: The declared frontier and query sample of §9.1: the 16 nearest, every 64th
#: codeword asked (64 queries).
FRONTIER = 16
QUERY_STRIDE = 64

#: The certificate states this space can reach (§1.1).  The item's fourth,
#: ``inconclusive``, is dropped: the walk below always ends with a bound that
#: proves one of these three, so it could never be returned.
CERTIFIED_COMPLETE = "certified_complete"
CERTIFIED_TIE_COMPLETE = "certified_tie_complete"
EXACT_EXHAUSTIVE = "exact_exhaustive"
STATES: Tuple[str, ...] = (
    CERTIFIED_COMPLETE, CERTIFIED_TIE_COMPLETE, EXACT_EXHAUSTIVE,
)

#: The control of §9.2: 4,096 masks from a fixed integer permutation, so the
#: set has the code's size and none of its structure.
CONTROL_MULTIPLIER = 2_654_435_761

_SOURCES: Tuple[str, ...] = (
    "reasoning/rgb_space.py",
    "substrate/mog.py",
    "integrity.py",
)


# ---------------------------------------------------------------------------
# The address space
# ---------------------------------------------------------------------------

def unpack(value: int) -> Tuple[int, int, int]:
    """An address's three channels, high byte first."""
    return ((value >> 16) & CHANNEL_MAX, (value >> 8) & CHANNEL_MAX,
            value & CHANNEL_MAX)


def pack(red: int, green: int, blue: int) -> int:
    """The address of three channels; a channel outside 0-255 is refused."""
    for channel in (red, green, blue):
        if not 0 <= channel <= CHANNEL_MAX:
            raise ValueError(f"a channel is 0-255, not {channel}")
    return (red << 16) | (green << 8) | blue


def squared_distance(first: int, second: int) -> int:
    """Exact squared distance between two addresses, as integers."""
    ar, ag, ab = unpack(first)
    br, bg, bb = unpack(second)
    return (ar - br) ** 2 + (ag - bg) ** 2 + (ab - bb) ** 2


def hamming(first: int, second: int) -> int:
    """The Hamming distance between two 24-bit masks: how many bits differ."""
    return (first ^ second).bit_count()


def to_bytes(values: Sequence[int]) -> bytes:
    """Store addresses as three big-endian bytes each (§1.1's 3 bytes)."""
    out = bytearray(ADDRESS_BYTES * len(values))
    at = 0
    for value in values:
        out[at] = (value >> 16) & CHANNEL_MAX
        out[at + 1] = (value >> 8) & CHANNEL_MAX
        out[at + 2] = value & CHANNEL_MAX
        at += ADDRESS_BYTES
    return bytes(out)


def from_bytes(blob: bytes) -> Tuple[int, ...]:
    """Read the addresses back; a length that is not a multiple of 3 is refused."""
    if len(blob) % ADDRESS_BYTES:
        raise ValueError(f"a stored address is {ADDRESS_BYTES} bytes, "
                         f"and {len(blob)} is not a multiple of it")
    return tuple((blob[i] << 16) | (blob[i + 1] << 8) | blob[i + 2]
                 for i in range(0, len(blob), ADDRESS_BYTES))


def store(values: Sequence[int]) -> Dict[str, Any]:
    """The exact store: the blob, its count and its digest."""
    blob = to_bytes(values)
    return {"blob": blob, "count": len(values),
            "digest": integrity.sha256_hex(blob)}


def replay(stored: Mapping[str, Any]) -> Tuple[int, ...]:
    """The stored list, exactly; a digest that does not match is refused."""
    blob = stored["blob"]
    if integrity.sha256_hex(blob) != stored["digest"]:
        raise ValueError("the stored blob has changed since its digest was taken")
    return from_bytes(blob)


# ---------------------------------------------------------------------------
# The certified frontier
# ---------------------------------------------------------------------------

def bin_of(value: int) -> Tuple[int, int, int]:
    """The width-4 bin that holds an address."""
    red, green, blue = unpack(value)
    return (red // BIN_WIDTH, green // BIN_WIDTH, blue // BIN_WIDTH)


def bin_lower_bound(query: int, cell: Tuple[int, int, int]) -> int:
    """The least squared distance from ``query`` to any address in ``cell``."""
    total = 0
    for channel, index in zip(unpack(query), cell):
        low = index * BIN_WIDTH
        high = low + BIN_WIDTH - 1
        if channel < low:
            gap = low - channel
        elif channel > high:
            gap = channel - high
        else:
            gap = 0
        total += gap * gap
    return total


def _shell_cells(center: Tuple[int, int, int], radius: int):
    """The bins at Chebyshev radius ``radius`` from ``center``, in order."""
    lo = [max(0, axis - radius) for axis in center]
    hi = [min(BIN_COUNT - 1, axis + radius) for axis in center]
    for rx in range(lo[0], hi[0] + 1):
        for ry in range(lo[1], hi[1] + 1):
            for rz in range(lo[2], hi[2] + 1):
                cell = (rx, ry, rz)
                if max(abs(rx - center[0]), abs(ry - center[1]),
                       abs(rz - center[2])) == radius:
                    yield cell


def _outside_bound(query: int, center: Tuple[int, int, int],
                   radius: int) -> Optional[int]:
    """A lower bound on every populated bin outside the visited shell.

    Any bin outside the Chebyshev shell of ``radius`` is at least
    ``radius + 1`` bins away on some axis, and moving one axis out by one bin
    is the least such move, so the minimum over the six axis neighbours of the
    shell is a lower bound on every unvisited bin.  ``None`` means no bin lies
    outside the shell.
    """
    best: Optional[int] = None
    for axis in range(3):
        for step in (-1, 1):
            cell = list(center)
            cell[axis] = center[axis] + step * (radius + 1)
            if not 0 <= cell[axis] < BIN_COUNT:
                continue
            bound = bin_lower_bound(query, (cell[0], cell[1], cell[2]))
            best = bound if best is None else min(best, bound)
    return best


def frontier(values: Sequence[int], query: int,
             k: int = FRONTIER) -> Dict[str, Any]:
    """The ``k`` nearest stored addresses, with a completeness certificate.

    The bins are visited in Chebyshev shells around the query.  Once ``k``
    addresses are gathered, the cutoff is the k-th squared distance and the
    bound is the least distance any unvisited bin can hold; the walk stops
    when the bound can no longer change the list, and the state says what the
    bound proved.  Every claim is checked against :func:`exhaustive_frontier`
    by :func:`measure`.
    """
    if not values:
        return {"frontier": (), "state": EXACT_EXHAUSTIVE, "cutoff": None,
                "bins_visited": 0, "radius": 0}
    bins: Dict[Tuple[int, int, int], List[int]] = {}
    for value in values:
        bins.setdefault(bin_of(value), []).append(value)
    center = bin_of(query)
    maximum = max([center[axis] for axis in range(3)]
                  + [BIN_COUNT - 1 - center[axis] for axis in range(3)])
    gathered: Dict[int, None] = {}
    visited = 0
    for radius in range(maximum + 1):
        for cell in _shell_cells(center, radius):
            points = bins.get(cell)
            if points:
                visited += 1
                for value in points:
                    gathered[value] = None
        if len(gathered) < k:
            continue
        ordered = sorted(gathered, key=lambda v: (squared_distance(query, v), v))
        cutoff = squared_distance(query, ordered[k - 1])
        bound = _outside_bound(query, center, radius)
        if bound is None:
            state = EXACT_EXHAUSTIVE
        elif bound > cutoff:
            state = CERTIFIED_TIE_COMPLETE
        elif bound == cutoff:
            state = CERTIFIED_COMPLETE
        else:
            continue
        return {"frontier": tuple(ordered[:k]), "state": state,
                "cutoff": cutoff, "bins_visited": visited, "radius": radius}
    ordered = sorted(gathered, key=lambda v: (squared_distance(query, v), v))
    return {"frontier": tuple(ordered[:k]), "state": EXACT_EXHAUSTIVE,
            "cutoff": (squared_distance(query, ordered[k - 1])
                       if len(ordered) >= k else None),
            "bins_visited": visited, "radius": maximum}


def exhaustive_frontier(values: Sequence[int], query: int,
                        k: int = FRONTIER) -> Tuple[int, ...]:
    """The definition of :func:`frontier`, by full sort -- the control."""
    ordered = sorted(values, key=lambda v: (squared_distance(query, v), v))
    return tuple(ordered[:k])


# ---------------------------------------------------------------------------
# The two geometries
# ---------------------------------------------------------------------------

def neighbour_sets(values: Sequence[int]) -> Dict[str, Any]:
    """For each value, its nearest others under RGB distance and under Hamming.

    The RGB answer is every tied nearest (ties included).  The Hamming answer
    is the least weight among the same others, and how many carry it.  The
    agreement asked by U3 is whether *every* RGB-nearest neighbour sits at the
    code's own least weight: a set with one distant member is a disagreement.
    """
    triples = [unpack(value) for value in values]
    pool = list(values)
    rows: List[Dict[str, Any]] = []
    weights_seen: List[int] = []
    for index, query in enumerate(pool):
        qr, qg, qb = triples[index]
        best: Optional[int] = None
        tied: List[int] = []
        least_hamming: Optional[int] = None
        for other in range(len(pool)):
            if other == index:
                continue
            orr, og, ob = triples[other]
            distance = (qr - orr) ** 2 + (qg - og) ** 2 + (qb - ob) ** 2
            if best is None or distance < best:
                best, tied = distance, [other]
            elif distance == best:
                tied.append(other)
            weight = hamming(query, pool[other])
            least_hamming = (weight if least_hamming is None
                             else min(least_hamming, weight))
        weights = [hamming(query, pool[other]) for other in tied]
        weights_seen.append(least_hamming)
        rows.append({"value": query, "distance": int(best),
                     "ties": tuple(pool[other] for other in tied),
                     "weights": tuple(weights),
                     "agrees": all(weight == least_hamming
                                   for weight in weights)})
    answers = [w for w in weights_seen if w is not None]
    return {"rows": rows, "least_weight": min(answers) if answers else None}


def _control_values(count: int) -> Tuple[int, ...]:
    """4,096 masks from a fixed integer permutation (§9.2)."""
    return tuple((index * CONTROL_MULTIPLIER) % ADDRESS_COUNT
                 for index in range(count))


def _geometry(values: Sequence[int]) -> Dict[str, Any]:
    """One geometry's summary, with the agreement rate as a Fraction."""
    sets = neighbour_sets(values)
    rows = sets["rows"]
    agree = sum(1 for row in rows if row["agrees"])
    return {
        "values": len(rows),
        "least_weight": sets["least_weight"],
        "agree": agree,
        "rate": Fraction(agree, len(rows)) if rows else Fraction(0),
        "tied_sets": sum(1 for row in rows if len(row["ties"]) > 1),
        "max_ties": max((len(row["ties"]) for row in rows), default=0),
        "disagreement": next(({"value": row["value"],
                               "distance": row["distance"],
                               "weights": list(row["weights"])}
                              for row in rows if not row["agrees"]), None),
    }


# ---------------------------------------------------------------------------
# The measurement
# ---------------------------------------------------------------------------

def measure(values: Optional[Sequence[int]] = None) -> Dict[str, Any]:
    """Take the four marks of §9.1 on the machine's own 24-bit objects."""
    words = tuple(mog.GOLAY_MASKS if values is None else values)
    identity = all(pack(*unpack(value)) == value
                   for value in range(ADDRESS_COUNT))
    stored = store(words)
    replayed = replay(stored)
    queries = tuple(words[index] for index in range(0, len(words), QUERY_STRIDE))
    states: Counter = Counter()
    mismatches: List[int] = []
    for query in queries:
        got = frontier(words, query)
        states[got["state"]] += 1
        if got["frontier"] != exhaustive_frontier(words, query):
            mismatches.append(query)
    code = _geometry(words)
    control = _geometry(_control_values(len(words)))
    report = {
        "values": len(words),
        "addresses": ADDRESS_COUNT,
        "identity_holds": bool(identity),
        "stored_bytes": len(stored["blob"]),
        "stored_digest": stored["digest"],
        "replay_holds": replayed == words,
        "queries": len(queries),
        "frontier_mismatches": len(mismatches),
        "states": {state: states.get(state, 0) for state in STATES},
        "code": code,
        "control": control,
    }
    report["marks"] = marks(report)
    return report


def marks(report: Mapping[str, Any]) -> Dict[str, bool]:
    """The four marks of §9.1, each read off the measurement."""
    return {
        "U1": bool(report["identity_holds"] and report["replay_holds"]),
        "U2": report["frontier_mismatches"] == 0
              and sum(report["states"].values()) == report["queries"],
        "U3": report["code"]["values"] == report["values"]
              and report["code"]["least_weight"] is not None,
        "U4": None,  # read by the round's gate, not by the measurement
    }


def module_digest() -> str:
    """The digest of the sources this take was made under."""
    root = _HERE.parent
    return integrity.tree_digest([root / name for name in sorted(set(_SOURCES))],
                                 root)


def write_measurements(path: Optional[Path] = None) -> Path:
    """Take the measurement and store it, with the digest of its sources."""
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    report = _plain(measure())
    report["source_digest"] = module_digest()
    out.write_text(json.dumps(report, indent=1, sort_keys=True) + "\n",
                   encoding="utf-8")
    return out


def _plain(value: Any) -> Any:
    if isinstance(value, Fraction):
        return str(value)
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    return value


def measurements(path: Optional[Path] = None) -> Optional[Dict[str, Any]]:
    source = path if path is not None else DATA_PATH
    try:
        data = json.loads(source.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    return data if isinstance(data, dict) else None


def state(path: Optional[Path] = None) -> Dict[str, Any]:
    """Whether the stored take is present and current with its sources."""
    stored = measurements(path)
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    stored_digest = stored.get("source_digest")
    fresh = bool(stored_digest) and stored_digest == live
    return {"present": True, "fresh": fresh,
            "verdict": "current" if fresh else "stale",
            "live_digest": live, "stored_digest": stored_digest}


def rgb_space_report() -> Dict[str, Any]:
    """The take as read: the stored figures, and whether the record is current."""
    got = measurements()
    if got is None:
        return {"available": False,
                "reason": "the measurement is not stored; run "
                          "`python3 -m glm_universal.tools rgb-space --write`"}
    return {"available": True, "record": state(), **got}
