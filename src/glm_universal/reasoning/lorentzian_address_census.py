"""``glm_universal.reasoning.lorentzian_address_census`` -- a short read-only
census of the Leech-level address tie certificate over the address book.

*Created 30 December 2026 (T22: the follow-up from the ``lorentzian-rest``
brainstorm, recorded in ``WORK.yaml`` item ``lorentzian-rest``).*

What it reads
-------------
The existing address feature table (``lean_address.feature_table``) gives
every Lean declaration a 24-coordinate feature vector.  At the raw Leech
scale (``lean_address.SCALE`` times each coordinate) the vector has a tie
class: one nearest Leech point, or several equally near.  This module runs
``lorentzian_holes.address_tie_certificate`` over every declaration and
reports, without writing anything:

* the tie-size histogram, counted per declaration, and the number of
  declarations decided by geometry alone versus by a tie;
* the largest tie class and its declarations;
* whether the equal-score identity holds on every checked declaration --
  every listed tied root has norm 2 and the same exact score
  ``1 - distance2 / 2``, the score matches the tied distance, the lift is
  null, and the tie class is not truncated.

Declarations that share a feature vector share one certificate, so the work
is done once per distinct vector and weighted back to declarations.  A class
above ``cap`` is reported as an unlisted tie and is never truncated; when
any class is unlisted the census does not claim that the score identity was
confirmed on every declaration.

This module is cold and read-only.  It changes no rule, stores no
measurement and writes no file.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

import os
from concurrent.futures import ProcessPoolExecutor
from fractions import Fraction
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from . import lean_address as la
from . import lorentzian_holes as lh

__all__ = [
    "DEFAULT_CAP", "address_census", "census_text", "main",
]

F = Fraction

#: The cap on a listed tie class; an unlisted class is reported, not cut.
DEFAULT_CAP: int = 4096

#: One row of ``_certify``: size, listed, equal_scores, score_matches,
#: roots_norm_two, lift_null and distance2.
_CertRow = Tuple[int, bool, Optional[bool], Optional[bool], Optional[bool],
                 bool, Fraction]


def _certify(item: Tuple[Tuple[int, ...], int]) -> _CertRow:
    """One distinct feature vector's certificate, as a small picklable row."""
    features, cap = item
    vector = tuple(F(int(value) * la.SCALE) for value in features)
    certificate = lh.address_tie_certificate(vector, cap=cap)
    return (
        int(certificate["size"]),
        bool(certificate["listed"]),
        certificate["equal_scores"],
        certificate["score_matches_distance"],
        certificate["roots_norm_two"],
        bool(certificate["lift_null"]),
        F(certificate["distance2"]),
    )


def address_census(limit: Optional[int] = None,
                   jobs: Optional[int] = None,
                   cap: int = DEFAULT_CAP,
                   table: Optional[Mapping[str, Sequence[int]]] = None
                   ) -> Dict[str, object]:
    """The read-only census of the address tie certificates.

    ``limit`` scans only the first declarations of the table, in table order.
    ``jobs`` controls worker processes; by default a large scan uses up to
    four processes and a small one runs in process.  ``table`` replaces the
    address feature table for a focused test; the default is
    ``lean_address.feature_table()``.
    """
    if limit is not None and limit < 0:
        raise ValueError("address census: limit is not negative")
    table = la.feature_table() if table is None else table
    names = list(table)
    if limit is not None:
        names = names[:limit]
    groups: Dict[Tuple[int, ...], List[str]] = {}
    for name in names:
        features = tuple(int(value) for value in table[name])
        groups.setdefault(features, []).append(name)
    items = sorted(groups.items(), key=lambda item: item[0])

    workers = jobs
    if workers is None:
        workers = 1 if len(items) < 64 else min(4, os.cpu_count() or 1)
    tasks = [(features, cap) for features, _names in items]
    if workers <= 1:
        rows = [_certify(task) for task in tasks]
    else:
        with ProcessPoolExecutor(max_workers=int(workers)) as pool:
            rows = list(pool.map(_certify, tasks, chunksize=8))

    histogram: Dict[int, int] = {}
    unique_declarations = 0
    tied_declarations = 0
    largest_size = 0
    largest_names: Tuple[str, ...] = ()
    worst_distance2 = F(0)
    worst_at = ""
    listed_count = 0
    unlisted_count = 0
    equal_count = 0
    score_count = 0
    roots_count = 0
    lift_count = 0
    for (features, group_names), row in zip(items, rows):
        size, listed, equal_scores, score_matches, roots_norm, lift_null, \
            distance2 = row
        count = len(group_names)
        histogram[size] = histogram.get(size, 0) + count
        if size > 1:
            tied_declarations += count
        else:
            unique_declarations += count
        if size > largest_size:
            largest_size = size
            largest_names = tuple(sorted(group_names))
        if distance2 > worst_distance2:
            worst_distance2 = distance2
            worst_at = sorted(group_names)[0]
        if listed:
            listed_count += 1
            equal_count += int(bool(equal_scores))
            score_count += int(bool(score_matches))
            roots_count += int(bool(roots_norm))
        else:
            unlisted_count += 1
        lift_count += int(lift_null)

    checked = len(items)
    all_equal = unlisted_count == 0 and equal_count == checked
    all_score_matches = unlisted_count == 0 and score_count == checked
    all_roots_norm_two = unlisted_count == 0 and roots_count == checked
    all_lift_null = lift_count == checked
    score_identity_holds = all_equal and all_score_matches and all_lift_null
    holds = (score_identity_holds and all_roots_norm_two
             and sum(histogram.values()) == len(names))
    return {
        "declarations": len(names),
        "distinct_feature_vectors": checked,
        "unique_declarations": unique_declarations,
        "tied_declarations": tied_declarations,
        "tie_size_histogram": dict(sorted(histogram.items())),
        "largest_tie_class": largest_size,
        "largest_tie_class_at": largest_names,
        "worst_distance2": worst_distance2,
        "worst_distance2_at": worst_at,
        "cap": cap,
        "certs_checked": checked,
        "certs_listed": listed_count,
        "certs_unlisted": unlisted_count,
        "equal_scores": equal_count,
        "score_matches_distance": score_count,
        "roots_norm_two": roots_count,
        "lift_null": lift_count,
        "all_equal_scores": all_equal,
        "all_score_matches_distance": all_score_matches,
        "all_roots_norm_two": all_roots_norm_two,
        "all_lift_null": all_lift_null,
        "score_identity_holds": score_identity_holds,
        "holds": holds,
        "method": (
            "lorentzian_holes.address_tie_certificate on every distinct "
            "feature vector of lean_address.feature_table at lean_address."
            "SCALE, weighted back to declarations; no file is written."),
    }


def census_text(report: Mapping[str, object]) -> List[str]:
    """A few short lines stating the census figures."""
    histogram = report["tie_size_histogram"]
    sizes = ", ".join(f"{size}: {count}"
                      for size, count in histogram.items())      # type: ignore[union-attr]
    largest_at = report["largest_tie_class_at"]
    example = ", ".join(largest_at[:3])                        # type: ignore[index]
    if len(largest_at) > 3:                                    # type: ignore[arg-type]
        example += f", ... ({len(largest_at)} declarations)"   # type: ignore[arg-type]
    return [
        (f"declarations {report['declarations']} "
         f"({report['distinct_feature_vectors']} distinct feature vectors)"),
        (f"unique nearest point {report['unique_declarations']}; "
         f"tied {report['tied_declarations']}"),
        f"tie size histogram (declarations): {sizes}",
        (f"largest tie class {report['largest_tie_class']} at {example}; "
         f"worst squared distance {report['worst_distance2']} at "
         f"{report['worst_distance2_at']}"),
        (f"certificates checked {report['certs_checked']}: listed "
         f"{report['certs_listed']}, unlisted {report['certs_unlisted']}"),
        (f"equal scores {report['equal_scores']}, score matches distance "
         f"{report['score_matches_distance']}, roots norm 2 "
         f"{report['roots_norm_two']}, lift null {report['lift_null']}"),
        (f"score identity holds: {report['score_identity_holds']}; "
         f"census holds: {report['holds']}"),
    ]


def main(argv: Optional[Sequence[str]] = None) -> int:
    """``--limit N --jobs J --json``; reads the table and prints the census."""
    import json
    import sys
    args = list(sys.argv[1:] if argv is None else argv)
    limit = int(args[args.index("--limit") + 1]) if "--limit" in args else None
    jobs = int(args[args.index("--jobs") + 1]) if "--jobs" in args else None
    report = address_census(limit=limit, jobs=jobs)
    if "--json" in args:
        print(json.dumps(report, default=str, indent=1, sort_keys=True))
    else:
        for line in census_text(report):
            print(line)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
