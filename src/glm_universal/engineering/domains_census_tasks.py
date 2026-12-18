"""Declared controls and marks for ``DOMAIN_CENSUS_STUDY.md`` (Phase 349).

*Created 18 December 2026 (Phase 349; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They fix the two small exact controls and the marks C1-C4 that read the union
census against the words of ``DOMAIN_WHEELS_STUDY.md`` §2.5 and §7.3:

* **one_wheel**: a single wheel derives a target from the inputs it names while
  the third input is unused; the licensed union gives that answer from one
  wheel, so it must count as in-wheel, not gained.
* **label_multiple**: three gained rows over five names carry one declared
  label; one rearrangement matches only up to a non-zero multiple, so the
  any-multiple reading counts three right and the positive-multiple comparison
  counts two.

Strings, names, labels and expected counts only; exactness stays with the
census and its relation arithmetic.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

__all__ = ["MARKS", "ONE_WHEEL", "LABEL_MULTIPLE"]

#: The four marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("C1", "the census counts an answer the licensed union gives from one "
           "wheel alone as in-wheel, not gained, so every gained row uses "
           "more than one wheel"),
    ("C2", "the census compares labels up to any non-zero multiple on its "
           "main counts, and reports the positive-multiple comparison beside "
           "them"),
    ("C3", "the old domain frame, answers and report hold, and the stored "
           "census is not retaken or changed"),
    ("C4", "the path has no float site and no held check or Lean claim is "
           "made"),
)

#: The one-wheel control: W13 answers frequency from period and ignores area.
ONE_WHEEL: Dict[str, Any] = {
    "key": "one_wheel",
    "names": ("frequency", "period", "area"),
    "labels": ("frequency = 1 / period",),
    "expected": {
        "questions": 3, "in_wheel": 2, "one_wheel_in_wheel": 2,
        "gained": 0, "gained_right": 0, "positive_gained_right": 0,
    },
}

#: The label-multiple control: three multi-wheel gained rows, one label.
LABEL_MULTIPLE: Dict[str, Any] = {
    "key": "label_multiple",
    "names": ("volume", "volume_flow_rate", "time", "area", "length"),
    "labels": ("volume_flow_rate = volume / time",),
    "expected": {
        "questions": 30, "in_wheel": 3, "one_wheel_in_wheel": 0,
        "gained": 3, "gained_right": 3, "positive_gained_right": 2,
        "naive_new": 0, "naive_refused": 0,
        "positive_naive_new": 0, "positive_naive_refused": 0,
    },
}
