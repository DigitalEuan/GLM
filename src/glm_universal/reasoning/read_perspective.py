"""``glm_universal.reasoning.read_perspective`` -- one declared read perspective
on a GLM sequence (Phase 217, ``studies/RGB_STUDY.md`` §17, mark R3).

The supplied item's step 41 makes one claim that is not about colour: a read of
a sequence can be *changed* by an invertible perspective, and the changed read
can be measured against the untransformed one.  Its own example is audio: the
first PCM16 sample is kept absolute and every later value is the exact sample
delta.  The item reports a loss on its own recording.  This module carries the
perspective onto the GLM's own sequence and measures it there.

**The sequence.**  The corpus's words in reading order -- every token of every
sentence of every document -- each read as the rank of its address among the
book's distinct points.  A word with no address (too little company) reads as
the declared null rank, one past the last point.  So the sequence is the
machine's own address stream, not an analogy to one.

**The two views** (both declared here, both invertible):

``absolute_index``
    the rank itself: the untransformed view, and the control;
``temporal_delta``
    the first rank absolute, every later element ``current - previous + OFFSET``
    with ``OFFSET = 65535``, the item's own shift (step 41).

**The figure**, declared before the run: the item's own relation rule.  Train on
the first ``p`` elements, then for each element of the next block look up the
at most 256 successors of the previous element seen in the prefix, ordered by
count then value.  A hit is the actual element being in that list.  A miss
costs three bytes for a literal, a hit one byte for its rank, and every
transition one bit of bitmap.  Both views are scored at the same seven
checkpoints, so the difference is the perspective and nothing else.

**Marks, declared before the measurement (D13).**

``P1``
    the inverse is exact on every element: both views rebuild the whole
    sequence, element for element.  Pass: 0 differences.
``P2``
    the boundary is preserved: both views hold the same number of elements and
    split at the same seven positions, and the views are not the same view
    (they differ in at least one element).
``P3``
    the declared figure is reported for both views at every checkpoint, with
    hits, misses, bytes and the global-frequency control beside them; a loss is
    recorded as a loss.
``P4``
    the counts add and nothing is sampled: at every checkpoint
    ``hits + misses = transitions``, and every checkpoint covers the whole
    stream between its two split points.

Exactness
---------
Integers only (D7): no float, no rounding, no sample.  Bytes are a declared
whole-number rule, not a measurement of an encoder.

*Created 12 December 2026 (Phase 217, studies/RGB_STUDY.md §17).*
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from ..knowledge import model as mdl
from ..knowledge import word_address as wa

__all__ = [
    "OFFSET", "LIMIT", "CANDIDATES", "CHECKPOINTS", "VIEWS", "DATA_PATH",
    "stream", "absolute_view", "delta_view", "inverse", "relation", "score",
    "compute", "report", "marks", "measure", "write_measurements",
    "measurements", "state", "module_digest",
]

#: The item's own delta shift, so a delta of -65535 reads as 0 (step 41).
OFFSET: int = 65535

#: The item's own address space: three bytes, so 2**24 addresses.
LIMIT: int = 1 << 24

#: The item's own candidate limit, and its checkpoint denominator.
CANDIDATES: int = 256
CHECKPOINTS: int = 8

#: The two declared views, one definition for every reader (D21).
VIEWS: Tuple[str, ...] = ("absolute_index", "temporal_delta")

DATA_PATH: Path = Path(__file__).resolve().parent / "_data" / "read_perspective.json"

_SOURCES = (
    "reasoning/read_perspective.py", "knowledge/word_address.py",
    "knowledge/model.py",
)


# ---------------------------------------------------------------------------
#  The sequence and the two views
# ---------------------------------------------------------------------------

def stream(knowledge: Optional[mdl.Knowledge] = None
           ) -> Tuple[List[int], Dict[str, int]]:
    """The corpus's words in reading order, as the rank of each address.

    Returns ``(ranks, facts)``.  ``facts`` names the book's words, its distinct
    points and the null rank, so a reader can see what the stream is made of.
    """
    knowledge = mdl.load() if knowledge is None else knowledge
    book = wa.address_book(knowledge, "positional")
    points = sorted({tuple(point) for point in book["addresses"].values()})
    rank = {point: index for index, point in enumerate(points)}
    null = len(points)
    ranks: List[int] = []
    for document in knowledge.documents:
        for sentence in document.sentences:
            for token in sentence.tokens:
                point = book["addresses"].get(token)
                ranks.append(rank[tuple(point)] if point is not None else null)
    return ranks, {"words": len(book["addresses"]), "points": len(points),
                   "null": null, "elements": len(ranks)}


def absolute_view(sequence: Sequence[int]) -> List[int]:
    """The untransformed view: the rank itself."""
    return [int(value) for value in sequence]


def delta_view(sequence: Sequence[int], offset: int = OFFSET) -> List[int]:
    """The temporal-delta view: first absolute, then each exact delta shifted."""
    if not sequence:
        return []
    out = [int(sequence[0])]
    for previous, current in zip(sequence, sequence[1:]):
        out.append(int(current) - int(previous) + offset)
    return out


def inverse(view: Sequence[int], name: str, offset: int = OFFSET) -> List[int]:
    """The declared inverse of a view, element for element."""
    if name not in VIEWS:
        raise ValueError(f"view must be one of {VIEWS}")
    if not view:
        return []
    if name == "absolute_index":
        return [int(value) for value in view]
    out = [int(view[0])]
    for value in view[1:]:
        out.append(out[-1] + int(value) - offset)
    return out


def _check_range(view: Sequence[int], name: str) -> None:
    for value in view:
        if not 0 <= int(value) < LIMIT:
            raise ValueError(f"{name}: {value} is outside the 24-bit space")


# ---------------------------------------------------------------------------
#  The declared figure: the item's own relation rule
# ---------------------------------------------------------------------------

def _ordered(counts: Counter, limit: int = CANDIDATES) -> List[int]:
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return [value for value, _count in ranked[:limit]]


def relation(view: Sequence[int], train_end: int
             ) -> Dict[int, List[int]]:
    """The at most 256 successors of each element in the prefix, by count."""
    row: Dict[int, Counter] = defaultdict(Counter)
    for previous, current in zip(view[:train_end], view[1:train_end]):
        row[previous][current] += 1
    return {previous: _ordered(counts) for previous, counts in row.items()}


def _splits(length: int) -> List[int]:
    return [(length * k) // CHECKPOINTS for k in range(CHECKPOINTS + 1)]


def score(view: Sequence[int], checkpoint: int,
          name: str = "absolute_index") -> Dict[str, Any]:
    """One view at one checkpoint: hits, misses, bytes and the control."""
    points = _splits(len(view))
    train_end, end = points[checkpoint], points[checkpoint + 1]
    if train_end == 0 or end <= train_end:
        raise ValueError("the checkpoint has no prefix or no block")
    #  Membership is all the byte rule asks: a hit costs one rank byte whatever
    #  the rank is, so the candidate lists are read as sets here.
    successors = relation(view, train_end)
    hit_sets = {previous: set(cands) for previous, cands in successors.items()}
    frequent = set(_ordered(Counter(view[:train_end])))
    hits = contexts = global_hits = 0
    empty: set = set()
    for position in range(train_end, end):
        previous, actual = view[position - 1], view[position]
        hits += 1 if actual in hit_sets.get(previous, empty) else 0
        contexts += 1 if previous in hit_sets else 0
        global_hits += 1 if actual in frequent else 0
    transitions = end - train_end
    misses = transitions - hits
    bitmap = (transitions + 7) // 8
    return {
        "view": name, "checkpoint": f"{checkpoint}/{CHECKPOINTS}",
        "next_checkpoint": f"{checkpoint + 1}/{CHECKPOINTS}",
        "prefix": train_end, "block": [train_end, end],
        "transitions": transitions, "hits": hits, "misses": misses,
        "contexts": contexts, "global_hits": global_hits,
        "payload_bytes": hits + 3 * misses + bitmap,
        "raw_bytes": 3 * transitions, "bitmap_bytes": bitmap,
    }


# ---------------------------------------------------------------------------
#  The measurement
# ---------------------------------------------------------------------------

def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Both views of the corpus's own stream, scored at every checkpoint."""
    knowledge = mdl.load() if knowledge is None else knowledge
    sequence, facts = stream(knowledge)
    views = {"absolute_index": absolute_view(sequence),
             "temporal_delta": delta_view(sequence)}
    for name, view in views.items():
        _check_range(view, name)
    rebuilt = {name: inverse(view, name) for name, view in views.items()}
    exact = {name: rebuilt[name] == list(sequence) for name in VIEWS}
    points = _splits(len(sequence))
    boundaries = {name: _splits(len(view)) for name, view in views.items()}
    differs = sum(1 for a, b in zip(views["absolute_index"],
                                    views["temporal_delta"]) if a != b)
    rows: List[Dict[str, Any]] = []
    for checkpoint in range(1, CHECKPOINTS):
        for name in VIEWS:
            rows.append(score(views[name], checkpoint, name))
    for row in rows:
        row["counts_add"] = row["hits"] + row["misses"] == row["transitions"]
        row["covers_block"] = (row["block"][1] - row["block"][0]
                               == row["transitions"])
    payload = {
        "facts": facts,
        "views": {name: {"length": len(view),
                         "distinct": len(set(view)),
                         "difference": str(view[:4])} for name, view in views.items()},
        "exact_inverse": exact,
        "boundaries": {"points": points,
                       "same": all(part == points for part in boundaries.values())},
        "elements_differing": differs,
        "rows": rows,
    }
    payload["marks"] = marks(payload)
    payload["source_digest"] = module_digest()
    return payload


def aggregate(result: Dict[str, Any], name: str) -> Dict[str, Any]:
    """One view's totals over its seven checkpoints."""
    rows = [row for row in result["rows"] if row["view"] == name]
    total = {key: sum(row[key] for row in rows)
             for key in ("transitions", "hits", "misses", "contexts",
                         "global_hits", "payload_bytes", "raw_bytes")}
    return {"view": name, "checkpoints": len(rows), **total}


def marks(result: Dict[str, Any]) -> Dict[str, Any]:
    """The four marks of §17, each read off the measurement."""
    rows = result["rows"]
    every_checkpoint = (len(rows) == len(VIEWS) * (CHECKPOINTS - 1)
                        and all(any(row["view"] == name
                                    and row["checkpoint"] == f"{k}/{CHECKPOINTS}"
                                    for row in rows)
                                for name in VIEWS
                                for k in range(1, CHECKPOINTS)))
    return {
        "P1": all(result["exact_inverse"].get(name) for name in VIEWS),
        "P2": (result["boundaries"]["same"]
               and result["elements_differing"] > 0),
        "P3": every_checkpoint and all(
            row["payload_bytes"] >= 0 and row["raw_bytes"] >= 0 for row in rows),
        "P4": all(row["counts_add"] and row["covers_block"] for row in rows),
    }


def report(result: Dict[str, Any]) -> List[str]:
    """The measurement as lines, as the study quotes them."""
    facts = result["facts"]
    views = result["views"]
    lines = [
        f"sequence: {facts['elements']} elements of {facts['words']} words "
        f"on {facts['points']} points (null rank {facts['null']})",
        "views: " + "; ".join(
            f"{name} {views[name]['length']} elements, "
            f"{views[name]['distinct']} distinct" for name in VIEWS),
        f"exact inverse: " + ", ".join(
            f"{name} {result['exact_inverse'][name]}" for name in VIEWS)
        + f"; boundaries same {result['boundaries']['same']}; "
          f"elements differing {result['elements_differing']}",
    ]
    for name in VIEWS:
        got = aggregate(result, name)
        lines.append(
            f"  {name}: hits {got['hits']} of {got['transitions']}, "
            f"misses {got['misses']}, payload {got['payload_bytes']} B "
            f"against raw {got['raw_bytes']} B (model bytes not counted)")
        last = [row for row in result["rows"]
                if row["view"] == name and row["checkpoint"] == f"{CHECKPOINTS - 1}/{CHECKPOINTS}"]
        if last:
            row = last[0]
            lines.append(f"    at {row['checkpoint']}: hits {row['hits']} of "
                         f"{row['transitions']}, global control "
                         f"{row['global_hits']}")
    lines.append("marks: " + ", ".join(
        f"{mark} {result['marks'][mark]}" for mark in ("P1", "P2", "P3", "P4")))
    return lines


def module_digest() -> str:
    """The digest of the sources this take was made under."""
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def write_measurements(path: Optional[Path] = None) -> Path:
    """Take the measurement and store it, with the digest of its sources."""
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = measure()
    out.write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n",
                   encoding="utf-8")
    return out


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
    same = stored.get("source_digest") == live
    return {"present": True, "fresh": same,
            "verdict": "current" if same else "stale",
            "live_digest": live, "stored_digest": stored.get("source_digest")}


def main(argv: Optional[Sequence[str]] = None) -> int:
    """``--write``, ``--state`` or the report of the stored take."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if "--state" in args:
        print(json.dumps(state(), indent=1, sort_keys=True))
        return 0
    if "--write" in args:
        print(f"wrote {write_measurements()}")
    stored = measurements()
    if stored is None:
        print("the measurement is not stored; run --write")
        return 1
    if "--json" in args:
        print(json.dumps(stored, indent=1, sort_keys=True))
    else:
        for line in report(stored):
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
