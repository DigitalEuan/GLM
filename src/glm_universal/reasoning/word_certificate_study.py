"""``glm_universal.reasoning.word_certificate_study`` -- every word of the
address book, certified (Phase 214, ``studies/RGB_STUDY.md`` §13).

Phase 213 put the certificate on every address reading and sampled 97 of the
book's words.  This module takes the whole book, and asks what a narrower cell
buys.

**Marks, declared before the measurement (D13).**

``T1``
    every word of the book, at cell width 4, is given the list :func:`knowledge.
    word_address.nearest` gives -- 0 disagreements, the full scan as the
    control (it shares no code with the walk).
``T2``
    every word's state is recorded at widths 4, 2 and 1, and the report names
    how many ``certified_complete`` states each width leaves and how many
    ``certified_tie_complete`` it wins.
``T3``
    the cost is stated as totals, not guessed: addresses measured and cells
    visited per width.  A narrower cell is reported to cost what it costs.

The cut is :class:`reasoning.certificate.Bucketed`; this module measures it and
adds nothing to it.  Stored beside the digest of its sources
(``python -m glm_universal.reasoning.word_certificate_study --write``).

Exactness
---------
Integers, strings and fractions only (D7).

*Created 12 December 2026 (the whole-book round, from studies/RGB_STUDY.md
§13).*
"""
from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from .. import integrity
from ..knowledge import word_address as wa
from . import certificate as cert

__all__ = ["WIDTHS", "K", "compute", "combine", "report", "module_digest",
           "measure", "measurements", "state", "DATA_PATH"]

#: The cell widths the study compares, and the words in a list.
WIDTHS: Sequence[int] = (4, 2, 1)
K: int = 10

DATA_PATH: Path = (Path(__file__).resolve().parent / "_data"
                   / "word_certificate.json")

_SOURCES = (
    "reasoning/word_certificate_study.py", "reasoning/certificate.py",
    "knowledge/word_address.py", "knowledge/model.py",
)


def compute(addresses: Dict[Any, Any], index: Dict[Any, List[str]],
            words: Sequence[str], widths: Sequence[int] = WIDTHS,
            k: int = K) -> Dict[str, Any]:
    """Certify every word in ``words`` at every width, against the full scan."""
    scans = {w: wa.nearest(w, addresses, index, k) for w in words}
    out: Dict[str, Any] = {"words": len(words), "k": k, "widths": {}}
    for width in widths:
        _distinct, bucket = wa.bucketed(index, cell=width)
        states = {state: 0 for state in cert.STATES}
        compared = cells = 0
        least: Optional[int] = None
        most = 0
        bad: List[str] = []
        for word in words:
            got = wa.nearest_certified(word, addresses, index, k, bucket)
            if got["neighbours"] != scans[word]:
                bad.append(word)
            states[got["state"]] += 1
            compared += got["compared"]
            cells += got["cells"]
            least = got["compared"] if least is None else min(least, got["compared"])
            most = max(most, got["compared"])
        out["widths"][str(width)] = {
            "states": states, "compared": compared, "cells": cells,
            "disagreements": bad, "least_compared": least,
            "most_compared": most, "addresses": len(index)}
    return out


def combine(parts: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """Add up part results taken over disjoint word slices."""
    out: Dict[str, Any] = {"words": 0, "k": K, "widths": {},
                           "parts": len(parts)}
    for part in parts:
        out["words"] += part["words"]
        out["k"] = part["k"]
        for width, row in part["widths"].items():
            into = out["widths"].setdefault(width, {
                "states": {state: 0 for state in cert.STATES},
                "compared": 0, "cells": 0, "disagreements": [],
                "least_compared": None, "most_compared": 0,
                "addresses": row["addresses"]})
            for state, count in row["states"].items():
                into["states"][state] += count
            into["compared"] += row["compared"]
            into["cells"] += row["cells"]
            into["disagreements"].extend(row["disagreements"])
            least = row["least_compared"]
            if least is not None:
                into["least_compared"] = (least if into["least_compared"] is None
                                          else min(into["least_compared"], least))
            into["most_compared"] = max(into["most_compared"],
                                        row["most_compared"])
    return out


def report(result: Dict[str, Any]) -> List[str]:
    """One line per width, as the study quotes them."""
    lines = [f"words {result['words']}; k {result['k']}"]
    for width in sorted(result["widths"], key=int):
        row = result["widths"][width]
        states = ", ".join(f"{state} {row['states'][state]}"
                           for state in cert.STATES)
        lines.append(
            f"width {width}: {states}; disagreements "
            f"{len(row['disagreements'])}; compared {row['compared']}/"
            f"{result['words'] * row['addresses']} ({row['least_compared']}.."
            f"{row['most_compared']}); cells {row['cells']}")
        if row["disagreements"]:
            lines.append("  first disagreements: "
                         + ", ".join(row["disagreements"][:10]))
    return lines


def module_digest() -> str:
    """One digest over the sources this measurement is taken from."""
    root = Path(__file__).resolve().parent.parent
    return integrity.tree_digest([root / name for name in _SOURCES], root)


def measure(words: Optional[Sequence[str]] = None) -> Dict[str, Any]:
    """The whole book, certified, with the digest of what it was taken from."""
    from ..knowledge import model as mdl
    knowledge = mdl.load()
    book = wa.address_book(knowledge, "positional")
    index = wa._index(book["addresses"], knowledge.model.unigram)
    payload = compute(book["addresses"], index,
                      words if words is not None else book["words"])
    payload["source_digest"] = module_digest()
    return payload


def measurements() -> Optional[Dict[str, Any]]:
    if not DATA_PATH.is_file():
        return None
    return json.loads(DATA_PATH.read_text())


def state() -> Dict[str, Any]:
    """Present, and taken from the sources as they stand?"""
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "live_digest": live,
                "stored_digest": None, "verdict": "absent"}
    same = stored.get("source_digest") == live
    return {"present": True, "fresh": same, "live_digest": live,
            "stored_digest": stored.get("source_digest"),
            "verdict": "fresh" if same else "stale"}


def main(argv: Optional[Sequence[str]] = None) -> int:
    args = list(sys.argv[1:] if argv is None else argv)
    if "--merge" in args:
        files = [a for a in args[args.index("--merge") + 1:] if not a.startswith("--")]
        parts = [json.loads(Path(f).read_text()) for f in files]
        payload = combine(parts)
        payload["source_digest"] = module_digest()
        if "--write" in args:
            DATA_PATH.write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n")
            print(f"wrote {DATA_PATH}")
        for line in report(payload):
            print(line)
        return 0
    if "--write" in args:
        from ..knowledge import model as mdl
        knowledge = mdl.load()
        book = wa.address_book(knowledge, "positional")
        index = wa._index(book["addresses"], knowledge.model.unigram)
        payload = compute(book["addresses"], index, book["words"])
        payload["source_digest"] = module_digest()
        DATA_PATH.write_text(json.dumps(payload, indent=1, sort_keys=True) + "\n")
        print(f"wrote {DATA_PATH}")
        for line in report(payload):
            print(line)
        return 0
    if "--state" in args:
        print(json.dumps(state(), indent=1, sort_keys=True))
        return 0
    if "--part" in args:
        here = args.index("--part")
        part, parts = int(args[here + 1]), int(args[here + 2])
        out = args[args.index("--out") + 1] if "--out" in args else None
        from ..knowledge import model as mdl
        knowledge = mdl.load()
        book = wa.address_book(knowledge, "positional")
        index = wa._index(book["addresses"], knowledge.model.unigram)
        words = book["words"][part::parts]
        payload = compute(book["addresses"], index, words)
        text = json.dumps(payload, indent=1, sort_keys=True) + "\n"
        if out:
            Path(out).write_text(text)
        for line in report(payload):
            print(line)
        return 0
    print(__doc__.strip().splitlines()[-1] if __doc__ else "")
    for line in report(measure()):
        print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
