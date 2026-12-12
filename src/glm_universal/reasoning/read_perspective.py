"""``glm_universal.reasoning.read_perspective`` -- one declared read perspective
on a GLM sequence (Phase 217, ``studies/RGB_STUDY.md`` §17, mark R3).

The supplied item's step 41 makes one claim that is not about colour: a read of
a sequence can be *changed* by an invertible perspective, and the changed read
can be measured against the untransformed one.  Its own example is audio: the
first PCM16 sample is kept absolute and every later value is the exact sample
delta.  This module carries the perspective onto the GLM's own sequence.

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
    nothing is sampled: each view's seven blocks chain, from the first split to
    the last, with no gap and no overlap, and inside every block the hits and
    misses count every transition.

Exactness
---------
Integers only (D7): no float, no rounding, no sample.  Bytes are a declared
whole-number rule, not a measurement of an encoder.

*Created 12 December 2026 (Phase 217, studies/RGB_STUDY.md §17).*

*Last altered 12 December 2026 (Phase 219: reviewed and simplified -- the range
guard reads the ends not every element, the views are one table, the hollow
"counts add" fields are gone, and P4 is checked by the blocks tiling the
stream).*
"""
from __future__ import annotations

import json
from collections import Counter, defaultdict
from pathlib import Path
from typing import Any, Callable, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from ..knowledge import model as mdl
from ..knowledge import word_address as wa

__all__ = [
    "OFFSET", "LIMIT", "CANDIDATES", "CHECKPOINTS", "VIEWS", "DATA_PATH",
    "stream", "absolute_view", "delta_view", "inverse", "relation", "score",
    "measure", "aggregate", "report", "marks", "write_measurements",
    "measurements", "state", "module_digest",
]

#: The item's own delta shift, so a delta of -65535 reads as 0 (step 41).
OFFSET: int = 65535

#: The item's own address space: three bytes, so 2**24 addresses.
LIMIT: int = 1 << 24

#: The item's own candidate limit, and its checkpoint denominator.
CANDIDATES: int = 256
CHECKPOINTS: int = 8

#: The two declared views: the name, and how it is written (D21).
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
    ranks = [rank[tuple(book["addresses"][token])]
             if token in book["addresses"] else null
             for document in knowledge.documents
             for sentence in document.sentences
             for token in sentence.tokens]
    return ranks, {"words": len(book["addresses"]), "points": len(points),
                   "null": null, "elements": len(ranks)}


def absolute_view(sequence: Sequence[int]) -> List[int]:
    """The untransformed view: the rank itself."""
    return [int(value) for value in sequence]


def delta_view(sequence: Sequence[int], offset: int = OFFSET) -> List[int]:
    """The temporal-delta view: first absolute, then each exact delta shifted."""
    if not sequence:
        return []
    return ([int(sequence[0])]
            + [int(current) - int(previous) + offset
               for previous, current in zip(sequence, sequence[1:])])


#: How each view is written (one table, D21); the inverse is :func:`inverse`.
_ENCODERS: Dict[str, Callable[[Sequence[int]], List[int]]] = {
    "absolute_index": absolute_view, "temporal_delta": delta_view,
}


def inverse(view: Sequence[int], name: str, offset: int = OFFSET) -> List[int]:
    """The declared inverse of a view, element for element."""
    if name not in VIEWS:
        raise ValueError(f"view must be one of {VIEWS}")
    if not view:
        return []
    if name == "absolute_index":
        return absolute_view(view)
    out = [int(view[0])]
    for value in view[1:]:
        out.append(out[-1] + int(value) - offset)
    return out


def _checked(view: Sequence[int], name: str) -> List[int]:
    """The view as integers, refused if an element leaves the 24-bit space."""
    if not view:
        return []
    low, high = min(view), max(view)
    if low < 0 or high >= LIMIT:
        raise ValueError(f"{name}: {low if low < 0 else high} is outside "
                         f"the 24-bit space")
    return [int(value) for value in view]


# ---------------------------------------------------------------------------
#  The declared figure: the item's own relation rule
# ---------------------------------------------------------------------------

def _ordered(counts: Counter, limit: int = CANDIDATES) -> List[int]:
    ranked = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return [value for value, _count in ranked[:limit]]


def relation(view: Sequence[int], train_end: int) -> Dict[int, List[int]]:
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
    successors = {previous: set(cands)
                  for previous, cands in relation(view, train_end).items()}
    frequent = set(_ordered(Counter(view[:train_end])))
    hits = contexts = global_hits = 0
    empty: set = set()
    for position in range(train_end, end):
        previous, actual = view[position - 1], view[position]
        hits += 1 if actual in successors.get(previous, empty) else 0
        contexts += 1 if previous in successors else 0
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

def _tiles(result: Dict[str, Any]) -> bool:
    """Each view's seven blocks chain from the first split to the last."""
    points = result["boundaries"]["points"]
    for name in VIEWS:
        blocks = sorted(row["block"] for row in result["rows"]
                        if row["view"] == name)
        if len(blocks) != CHECKPOINTS - 1:
            return False
        if blocks[0][0] != points[1] or blocks[-1][1] != points[-1]:
            return False
        for block, following in zip(blocks, blocks[1:]):
            if block[1] != following[0] or block[1] <= block[0]:
                return False
    return True


def marks(result: Dict[str, Any]) -> Dict[str, Any]:
    """The four marks of §17, each read off the measurement."""
    rows = result["rows"]
    seen = {(row["view"], row["checkpoint"]) for row in rows}
    return {
        "P1": all(result["exact_inverse"].get(name) for name in VIEWS),
        "P2": (len({result["views"][name]["length"] for name in VIEWS}) == 1
               and result["boundaries"]["same"]
               and result["elements_differing"] > 0),
        "P3": len(seen) == len(VIEWS) * (CHECKPOINTS - 1)
              and all(row["payload_bytes"] >= row["bitmap_bytes"] >= 0
                      for row in rows),
        "P4": _tiles(result) and all(
            row["hits"] + row["misses"] == row["transitions"]
            and row["misses"] >= 0 for row in rows),
    }


def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Both views of the corpus's own stream, scored at every checkpoint."""
    knowledge = mdl.load() if knowledge is None else knowledge
    sequence, facts = stream(knowledge)
    views = {name: _checked(_ENCODERS[name](sequence), name) for name in VIEWS}
    points = _splits(len(sequence))
    lengths = {name: len(view) for name, view in views.items()}
    payload = {
        "facts": facts,
        "views": {name: {"length": lengths[name],
                         "distinct": len(set(view))}
                  for name, view in views.items()},
        "exact_inverse": {name: inverse(view, name) == list(sequence)
                          for name, view in views.items()},
        "boundaries": {"points": points,
                       "same": len(set(lengths.values())) == 1},
        "elements_differing": sum(1 for a, b in
                                  zip(views["absolute_index"],
                                      views["temporal_delta"]) if a != b),
        "rows": [score(views[name], checkpoint, name)
                 for checkpoint in range(1, CHECKPOINTS) for name in VIEWS],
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
        "exact inverse: " + ", ".join(
            f"{name} {result['exact_inverse'][name]}" for name in VIEWS)
        + f"; boundaries same {result['boundaries']['same']}; "
          f"elements differing {result['elements_differing']}",
    ]
    last = f"{CHECKPOINTS - 1}/{CHECKPOINTS}"
    for name in VIEWS:
        got = aggregate(result, name)
        lines.append(
            f"  {name}: hits {got['hits']} of {got['transitions']}, "
            f"misses {got['misses']}, payload {got['payload_bytes']} B "
            f"against raw {got['raw_bytes']} B (model bytes not counted)")
        row = next(row for row in result["rows"]
                   if row["view"] == name and row["checkpoint"] == last)
        lines.append(f"    at {last}: hits {row['hits']} of "
                     f"{row['transitions']}, global control {row['global_hits']}")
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
