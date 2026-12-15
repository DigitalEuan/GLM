"""``glm_universal.reasoning.spatial_read`` -- a read that says where the answer
stands (Phase 215, ``studies/RGB_STUDY.md`` §14).

The supplied RGB item is a *space*: an address is a point, and every relation
it offers is a relation of position -- a bin, a shell, a direction.  §12 and
§13 took its completeness certificate and put it on a word's nearest list.
That left the reading abstract.  It gave the distances and the completeness of
the list, and it said nothing about where the words lie.

This module makes the read literal.  A word's address is a point of the Leech
lattice, so the reading names three things the earlier rounds left out:

* **the place** -- the middle of the space is the coordinate 6 on every axis.
  The read says how far the point is from that middle (squared), how many
  coordinates are raised above it, how many are lowered, and which three rise
  most;
* **the bearing** -- the offsets, coordinate by coordinate, from the word's
  point to a neighbour's, largest first, so the answer says along which
  coordinates the nearest word is reached;
* **the tie type** -- what the end of the nearest list is, in four exact
  readings:

  ``no_tie``
      nothing but the last word lies at the last distance;
  ``shared_point``
      two listed words stand on one point, so the tie is a name tie, not a
      distance tie;
  ``shell``
      every point at the last distance lies inside the ball that distance
      draws around the word -- one narrow neighbourhood;
  ``cross_over``
      two points at the last distance are farther from each other than from
      the word, so the tie joins two separate neighbourhoods.  The tie is then
      a fact about the space, not an imperfection of the bound.

**Where the tied points come from.**  :meth:`certificate.Bucketed.at_distance`
visits the cells whose box bound is at most the distance, so it cannot miss a
point at that distance, and it does not measure the whole book to find one.
On a declared sample the set is checked against a full scan.

**One reading, one walk.**  An answer that has already walked the book passes
its walk in (``read``'s ``walk``), so the reading costs one certified walk and
not two (§16).

**Does the word's own point count?**  At a cutoff above zero the word's own
point stands at distance zero and is not in the tie set.  At a cutoff of zero
the word stands on a point that other words also stand on, so its own point is
in the set, and the word itself is counted on the listed side as well: one
point, and every name on it.  The rule keeps both sides of ``listed > points``
counting the same words.

**Marks, declared before the measurement (D13).**

``V1``
    every tie set ``at_distance`` returns equals the full scan's set over the
    same book, on every 97th word.  Pass: 0 mismatches.  The full scan shares
    no code with the cut.
``V2``
    the geometry adds up on every word: the bearing's squared offsets sum to
    the listed distance, and the raised, lowered and level coordinates count
    the point's own length.  Pass: 0 failures over the whole book.
``V3``
    every word of the book is classified into the four tie types, and the four
    counts sum to the word count.  Each ``certified_complete`` word is also
    checked for a real tie -- a point at exactly the cutoff that the list does
    not hold -- and the count is reported.
``V4``
    the census is reported as counts.  No direction is claimed for it: the
    measurement says what the end of each list is, not what it means.

Exactness
---------
Integers, strings and tuples of integers only (D7).  Nothing samples, and
nothing is a float.

*Created 12 December 2026 (the spatially oriented read round, from
studies/RGB_STUDY.md §14).*

*Last altered 12 December 2026 (Phase 216: ``read`` takes the walk it is given,
so one reading is one walk; the word's own point counts at a cutoff of zero
and the word counts with it -- `studies/RGB_STUDY.md` §16).*
"""
from __future__ import annotations

import json
from collections import Counter
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from ..knowledge import word_address as wa
from . import certificate as cert
from . import lean_address as la

__all__ = [
    "TIE_TYPES", "CONTROL_STRIDE", "place", "bearing", "tie_type", "read",
    "phrase", "compute", "combine", "report", "marks", "measure",
    "write_measurements", "measurements", "state", "module_digest", "DATA_PATH",
]

#: The four readings of the end of a nearest list, one definition (§14).
TIE_TYPES: Tuple[str, ...] = ("no_tie", "shared_point", "shell", "cross_over")

#: Every 97th word is checked against a full scan (V1).
CONTROL_STRIDE: int = 97

DATA_PATH: Path = Path(__file__).resolve().parent / "_data" / "spatial_read.json"

_SOURCES = (
    "reasoning/spatial_read.py", "reasoning/certificate.py",
    "reasoning/lean_address.py", "knowledge/word_address.py",
    "knowledge/model.py",
)


# ---------------------------------------------------------------------------
#  The place, the bearing, the tie
# ---------------------------------------------------------------------------

def place(point: Sequence[int], names: Sequence[str],
          middle: int) -> Dict[str, Any]:
    """The point's own position against the middle of the space.

    ``distance2`` is the squared distance from the middle, ``raised`` and
    ``lowered`` count the coordinates above and below it, ``level`` counts the
    ones on it, and ``highest`` names the three that rise most.
    """
    raised = [value for value in point if value > middle]
    lowered = [value for value in point if value < middle]
    level = sum(1 for value in point if value == middle)
    above = sorted(((name, value) for name, value in zip(names, point)
                    if value > middle),
                   key=lambda pair: (-pair[1], pair[0]))
    return {
        "middle": middle,
        "distance2": sum((value - middle) ** 2 for value in point),
        "raised": len(raised),
        "lowered": len(lowered),
        "level": level,
        "highest": tuple(above[:3]),
        "coordinates": len(point),
    }


def bearing(query: Sequence[int], point: Sequence[int],
            names: Sequence[str]) -> Dict[str, Any]:
    """The offsets from ``query`` to ``point``, largest move first.

    ``steps`` holds one ``(name, offset)`` pair for each coordinate that
    moves, so a reader can say along which coordinates a neighbour is
    reached.  ``distance2`` is the exact squared distance, the sum of the
    squared offsets.
    """
    steps = [(name, int(value) - int(here))
             for name, here, value in zip(names, query, point)]
    moved = [pair for pair in steps if pair[1]]
    moved.sort(key=lambda pair: (-abs(pair[1]), pair[0]))
    return {
        "steps": tuple(moved),
        "moved": len(moved),
        "distance2": sum(offset * offset for _name, offset in steps),
    }


def tie_type(tied_points: Sequence[Sequence[int]], cutoff: Optional[int],
             listed: int) -> Dict[str, Any]:  # noqa: D401
    """Which of the four readings the end of the list is (§14).

    ``tied_points`` is every point at exactly the cutoff distance,
    ``listed`` is how many of the listed words stand at it.  The tests are
    exact comparisons, in this declared order:

    1. fewer than two points and at most one listed word: ``no_tie``;
    2. more listed words than tied points: ``shared_point``;
    3. more than one point, all within the ball the cutoff draws: ``shell``;
    4. otherwise: ``cross_over``, since the widest pair is farther apart than
       the cutoff.

    ``listed`` counts every word at the cutoff, the word itself included when
    it stands on its own point at a cutoff of zero (see :func:`read`).
    """
    if cutoff is None:
        return {"tie": "no_tie", "points": 0, "listed": listed, "widest2": 0}
    count = len(tied_points)
    if count < 2 and listed <= 1:
        return {"tie": "no_tie", "points": count, "listed": listed,
                "widest2": 0}
    if listed > count:
        return {"tie": "shared_point", "points": count, "listed": listed,
                "widest2": 0}
    if count < 2:
        return {"tie": "no_tie", "points": count, "listed": listed,
                "widest2": 0}
    widest = 0
    for i in range(count):
        for j in range(i + 1, count):
            apart = la.squared_distance(tied_points[i], tied_points[j])
            if apart > widest:
                widest = apart
    kind = "cross_over" if widest > cutoff else "shell"
    return {"tie": kind, "points": count, "listed": listed, "widest2": widest}


def read(word: str, addresses: Dict[str, Sequence[int]],
         index: Dict[Any, List[str]], bucket, names: Sequence[str],
         middle: int, k: Optional[int] = None,
         vectors: Optional[Dict[str, Sequence[int]]] = None,
         walk: Optional[Dict[str, Any]] = None
         ) -> Dict[str, Any]:
    """One word read as a place, a bearing and a tie (§14).

    ``bucket`` is ``word_address.bucketed``'s cut, so a book of words pays for
    the cutting once; ``names`` is ``word_address.coordinate_names``.  The
    place is read on the word's own coordinates (``vectors``), which run 0-12
    around ``middle``; the bearing and the tie are read on the address, the
    point the nearest list ranks.  Without ``vectors`` the place is read on
    the address as well, which is what a hand-made book can offer.

    ``walk`` is :func:`word_address.nearest_certified`'s result for this word
    (``neighbours`` and a ``state``).  A caller that has already walked the
    book passes it in, so one reading costs one walk and not two (§16).
    """
    k = wa.NEIGHBOURS if k is None else k
    here = tuple(addresses[word])
    got = walk if walk is not None else wa.nearest_certified(
        word, addresses, index, k, bucket)
    neighbours = got["neighbours"]
    #  The cutoff is the last listed distance.  The walk reports none when the
    #  book holds fewer points than it was asked for, and every point was
    #  measured then, so the list's own last distance is the cutoff either way.
    cutoff = neighbours[-1][1] if neighbours else None
    if cutoff is None:
        tied: Tuple[Sequence[int], ...] = ()
        listed = 0
    else:
        tied = tuple(bucket.points[at] for at in bucket.at_distance(here, cutoff))
        listed = sum(1 for _w, distance in neighbours if distance == cutoff)
        #  A cutoff of zero puts the word's own point in the tie set, because
        #  other words stand on it too.  The word is then one of the names on
        #  that point, so it counts on the listed side as well: one point, and
        #  every word on it, and the two sides still count the same words.
        if cutoff == 0:
            listed += 1
    nearest = None
    if neighbours:
        close = tuple(addresses[neighbours[0][0]])
        nearest = {"word": neighbours[0][0], **bearing(here, close, names)}
    spot = (tuple(vectors[word]) if vectors is not None and word in vectors
            else here)
    return {
        "word": word,
        "point": here,
        "place": place(spot, names, middle),
        "bearing": nearest,
        "tie": tie_type(tied, cutoff, listed),
        "cutoff": cutoff,
        "state": got["state"],
        "compared": got["compared"],
        "addresses": got["addresses"],
    }


def phrase(reading: Dict[str, Any]) -> str:
    """The reading as one sentence, for an answer to carry."""
    spot = reading["place"]
    nearest = reading["bearing"]
    text = (f"Where it stands: each of its {spot['coordinates']} coordinates "
            f"runs 0 to 12 around a middle of {spot['middle']}, and it lies "
            f"{spot['distance2']} from that middle squared, with "
            f"{spot['raised']} coordinates raised and {spot['lowered']} "
            f"lowered")
    if spot["highest"]:
        text += " (highest " + ", ".join(f"'{name}' at {value}"
                                         for name, value in spot["highest"]) + ")"
    if nearest is not None:
        text += (f"; the nearest word {nearest['word']!r} lies "
                 f"{nearest['distance2']} away on the lattice, reached along "
                 + ", ".join(f"'{name}' {offset:+d}"
                             for name, offset in nearest["steps"][:3]))
    said = {
        "no_tie": "nothing else stands at the last distance",
        "shared_point": "the list ends on one point that two words share",
        "shell": "every point at the last distance lies inside the ball that "
                 "distance draws",
        "cross_over": "two points at the last distance are farther from each "
                      "other than from this word, so the tie joins two "
                      "neighbourhoods",
    }[reading["tie"]["tie"]]
    return text + f"; the end of the list: {said}"


# ---------------------------------------------------------------------------
#  The measurement
# ---------------------------------------------------------------------------

def compute(addresses: Dict[str, Sequence[int]], index: Dict[Any, List[str]],
            words: Sequence[str], names: Sequence[str], middle: int,
            cell: int = cert.CELL, k: Optional[int] = None,
            vectors: Optional[Dict[str, Sequence[int]]] = None
            ) -> Dict[str, Any]:
    """Every word of ``words`` read as a place, a bearing and a tie."""
    k = wa.NEIGHBOURS if k is None else k
    _distinct, bucket = wa.bucketed(index, cell=cell)
    ties: Counter = Counter()
    states: Counter = Counter()
    hidden = {"certified_complete": 0, "with_tie": 0, "with_cross_over": 0}
    failures: List[str] = []
    control: List[str] = []
    checked = 0
    examples: Dict[str, List[Dict[str, Any]]] = {kind: [] for kind in TIE_TYPES}
    widest_tie = 0
    zero_cutoff = 0
    for position, word in enumerate(words):
        got = read(word, addresses, index, bucket, names, middle, k, vectors)
        states[got["state"]] += 1
        ties[got["tie"]["tie"]] += 1
        if got["cutoff"] == 0:
            zero_cutoff += 1
        if got["tie"]["widest2"] > widest_tie:
            widest_tie = got["tie"]["widest2"]
        # V2: the geometry adds up, or the read is wrong.
        spot = got["place"]
        if spot["raised"] + spot["lowered"] + spot["level"] != spot["coordinates"]:
            failures.append(f"{word}: place does not count the point")
        if got["bearing"] is not None:
            apart = la.squared_distance(got["point"],
                                        addresses[got["bearing"]["word"]])
            if got["bearing"]["distance2"] != apart:
                failures.append(f"{word}: the offsets do not sum to the "
                                f"distance")
            if got["cutoff"] is not None and apart > got["cutoff"]:
                failures.append(f"{word}: the nearest word is past the cutoff")
        # V3: a weaker state that hides a real tie is counted, not hidden.
        if got["state"] == cert.CERTIFIED_COMPLETE:
            hidden["certified_complete"] += 1
            if got["tie"]["tie"] in ("shell", "cross_over"):
                hidden["with_tie"] += 1
                if got["tie"]["tie"] == "cross_over":
                    hidden["with_cross_over"] += 1
        if len(examples[got["tie"]["tie"]]) < 8:
            examples[got["tie"]["tie"]].append({
                "word": word, "cutoff": got["cutoff"],
                "points": got["tie"]["points"], "listed": got["tie"]["listed"],
                "widest2": got["tie"]["widest2"], "state": got["state"]})
        # V1: every 97th word, the tie set by full scan.
        if position % CONTROL_STRIDE == 0 and got["cutoff"] is not None:
            here = got["point"]
            scan = tuple(sorted(i for i, point in enumerate(bucket.points)
                                if la.squared_distance(here, point) == got["cutoff"]))
            found = bucket.at_distance(here, got["cutoff"])
            checked += 1
            if scan != found:
                control.append(word)
    return {
        "words": len(words), "k": k, "cell": cell,
        "cells": len(bucket.cells), "addresses": len(bucket.points),
        "states": {state: states.get(state, 0) for state in cert.STATES},
        "tie_types": {kind: ties.get(kind, 0) for kind in TIE_TYPES},
        "widest_tie2": widest_tie, "zero_cutoff": zero_cutoff,
        "hidden": hidden,
        "examples": examples,
        "failures": failures[:20],
        "control": {"words": checked, "mismatches": control[:20],
                    "stride": CONTROL_STRIDE},
    }


def combine(parts: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Add up part results taken over disjoint word slices."""
    out: Dict[str, Any] = {
        "words": 0, "k": None, "cell": None,
        "states": {state: 0 for state in cert.STATES},
        "tie_types": {kind: 0 for kind in TIE_TYPES},
        "widest_tie2": 0, "zero_cutoff": 0, "cells": 0, "addresses": 0,
        "parts": len(parts),
        "hidden": {"certified_complete": 0, "with_tie": 0,
                   "with_cross_over": 0},
        "examples": {kind: [] for kind in TIE_TYPES},
        "failures": [],
        "control": {"words": 0, "mismatches": [], "stride": CONTROL_STRIDE},
    }
    for part in parts:
        out["words"] += part["words"]
        out["k"] = part["k"]
        out["cell"] = part["cell"]
        out["cells"] = part["cells"]
        out["addresses"] = part["addresses"]
        for state, count in part["states"].items():
            out["states"][state] += count
        for kind, count in part["tie_types"].items():
            out["tie_types"][kind] += count
        out["widest_tie2"] = max(out["widest_tie2"], part["widest_tie2"])
        out["zero_cutoff"] += part.get("zero_cutoff", 0)
        for key in out["hidden"]:
            out["hidden"][key] += part["hidden"][key]
        for kind, rows in part["examples"].items():
            room = 8 - len(out["examples"][kind])
            out["examples"][kind].extend(rows[:max(0, room)])
        out["failures"].extend(part.get("failures", []))
        out["control"]["words"] += part["control"]["words"]
        out["control"]["mismatches"].extend(part["control"]["mismatches"])
    out["failures"] = out["failures"][:20]
    out["control"]["mismatches"] = out["control"]["mismatches"][:20]
    return out


def marks(result: Dict[str, Any]) -> Dict[str, Any]:
    """The four marks of §14, each read off the measurement."""
    total = sum(result["tie_types"].values())
    return {
        "V1": (result["control"]["words"] > 0
               and not result["control"]["mismatches"]),
        "V2": not result["failures"],
        "V3": total == result["words"],
        "V4": None,  # read by the round, not by the measurement
    }


def report(result: Dict[str, Any]) -> List[str]:
    """The measurement as lines, as the study quotes them."""
    states = ", ".join(f"{state} {result['states'][state]}"
                       for state in cert.STATES)
    ties = ", ".join(f"{kind} {result['tie_types'][kind]}"
                     for kind in TIE_TYPES)
    hidden = result["hidden"]
    lines = [
        f"words {result['words']}; cell {result['cell']}; k {result['k']}; "
        f"book {result['addresses']} addresses in {result['cells']} cells",
        f"states: {states}",
        f"tie types: {ties} (widest tie {result['widest_tie2']} squared)",
        f"hidden: {hidden['with_tie']} of {hidden['certified_complete']} "
        f"certified_complete words hold a tie at their cutoff "
        f"({hidden['with_cross_over']} of them a cross-over)",
        f"control: {result['control']['words']} words by full scan, "
        f"{len(result['control']['mismatches'])} mismatches; "
        f"geometry failures {len(result['failures'])}",
        f"own point at the cutoff: {result.get('zero_cutoff', 0)} words",
    ]
    for kind in TIE_TYPES:
        if result["examples"][kind]:
            first = result["examples"][kind][0]
            lines.append(f"  {kind}: e.g. {first['word']} "
                         f"(cutoff {first['cutoff']}, points "
                         f"{first['points']}, widest {first['widest2']})")
    return lines


def module_digest() -> str:
    """The digest of the sources this take was made under."""
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def measure(words: Optional[Sequence[str]] = None,
            cell: int = cert.CELL) -> Dict[str, Any]:
    """The whole address book, read as places, bearings and ties."""
    from ..knowledge import model as mdl
    knowledge = mdl.load()
    book = wa.address_book(knowledge, "positional")
    index = wa._index(book["addresses"], knowledge.model.unigram)
    names = wa.coordinate_names(book["anchors"], "positional")
    payload = compute(book["addresses"], index,
                      words if words is not None else book["words"],
                      names, wa.CENTRE, cell=cell,
                      vectors=book["vectors"])
    payload["source_digest"] = module_digest()
    return payload


def write_measurements(path: Optional[Path] = None) -> Path:
    """Take the measurement and store it, with the digest of its sources."""
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    payload = measure()
    payload["marks"] = marks(payload)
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
    """``--part i n --out F``, ``--merge F …``, ``--write``, ``--state``."""
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    if "--state" in args:
        print(json.dumps(state(), indent=1, sort_keys=True))
        return 0
    if "--merge" in args:
        files = [a for a in args[args.index("--merge") + 1:]
                 if not a.startswith("--")]
        payload = combine([json.loads(Path(f).read_text()) for f in files])
        payload["source_digest"] = module_digest()
        payload["marks"] = marks(payload)
        if "--write" in args:
            DATA_PATH.write_text(
                json.dumps(payload, indent=1, sort_keys=True) + "\n")
            print(f"wrote {DATA_PATH}")
        for line in report(payload):
            print(line)
        return 0
    if "--part" in args:
        here = args.index("--part")
        part, parts = int(args[here + 1]), int(args[here + 2])
        out = args[args.index("--out") + 1] if "--out" in args else None
        from ..knowledge import model as mdl
        knowledge = mdl.load()
        book = wa.address_book(knowledge, "positional")
        index = wa._index(book["addresses"], knowledge.model.unigram)
        names = wa.coordinate_names(book["anchors"], "positional")
        payload = compute(book["addresses"], index, book["words"][part::parts],
                          names, wa.CENTRE, vectors=book["vectors"])
        text = json.dumps(payload, indent=1, sort_keys=True) + "\n"
        if out:
            Path(out).write_text(text)
        for line in report(payload):
            print(line)
        return 0
    if "--write" in args:
        print(f"wrote {write_measurements()}")
        for line in report(measurements() or {}):
            print(line)
        return 0
    print(json.dumps(measurements() or {}, indent=1, sort_keys=True)
          if "--json" in args else "\n".join(report(measurements() or {})))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
