"""Declared controls and marks for ``DEFINE_DATA_RANK_STUDY.md`` (Phase 353).

*Created 18 December 2026 (Phase 353; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They fix the rule, the three small exact controls and the marks D1-D5 for
``define``'s treatment of stored measurements, as ``SOURCE_TIERS_STUDY.md``
§7.5 asks:

* **The rule.** A stored measurement (JSON or CSV) is a report of an earlier
  answer, not a definition source.  ``define`` skips candidates whose source
  is ``data file``; ``source_of`` keeps its classification for the other
  readings.  Old answers that do not rest on a data file stay.
* **EXCLUDED**: a data-file sentence with higher context support than the
  written sentence is excluded, and the written sentence answers in its
  place.
* **DATA_FILE_ONLY**: a term defined only in a stored data file now refuses
  with ``no sentence defines it``, where it was answered from the data file.
* **OLD_KEPT**: an old answer whose top is a written sentence keeps its
  address and text even when a data-file candidate is present.

Strings, paths and exact integer counts only; exactness stays with the
counted corpus.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

__all__ = [
    "MARKS", "WRITTEN_PATH", "DATA_PATH", "WRITTEN_PARAGRAPHS",
    "DATA_STRINGS", "EXCLUDED", "DATA_FILE_ONLY", "OLD_KEPT",
]

#: The five marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("D1", "`source_of` still names a JSON or CSV sentence `data file`, and "
           "`define` returns no answer whose source is a data file under "
           "either ranking"),
    ("D2", "a data-file sentence with higher context support is excluded, "
           "and the written sentence answers in its place"),
    ("D3", "a term defined only in a stored data file refuses with "
           "`no sentence defines it`"),
    ("D4", "an old answer that does not rest on a data file keeps its "
           "address and text"),
    ("D5", "the stored measurements are not retaken or changed, the path has "
           "no float site, and no held check or Lean claim is made"),
)

#: The written document of the synthetic control corpus.
WRITTEN_PATH = "notes/glossary.md"

#: The stored-measurement document of the synthetic control corpus.
DATA_PATH = "src/glm_universal/_data/measurement.json"

#: The written paragraphs, in order (p0 to p6).
WRITTEN_PARAGRAPHS: Tuple[str, ...] = (
    "A sprocket needs a gear for the chain.",
    "The sprocket carries a chain with a wheel.",
    "Every sprocket shows a drive and a wheel.",
    "One sprocket joins a gear to a chain.",
    "Sprocket is a gear.",
    "Cog is a toothed wheel.",
    "A cog turns with a gear.",
)

#: The JSON string values, in order (p0 to p2).
DATA_STRINGS: Dict[str, str] = {
    "sprocket": "Sprocket: a gear chain wheel drive unit.",
    "gauge": "Gauge: a stored report of a gauge reading.",
    "cog": "Cog: a stored report about cog rows.",
}

#: The higher-support data-file sentence loses to the written sentence.
EXCLUDED: Dict[str, Any] = {
    "term": "sprocket",
    "old_address": "src/glm_universal/_data/measurement.json#p0.s0",
    "old_source": "data file",
    "old_support": 4,
    "new_address": "notes/glossary.md#p4.s0",
    "new_source": "state document",
    "new_support": 1,
    "new_text": "Sprocket is a gear.",
}

#: A term defined only in the stored measurement now refuses.
DATA_FILE_ONLY: Dict[str, Any] = {
    "term": "gauge",
    "old_address": "src/glm_universal/_data/measurement.json#p1.s0",
    "old_source": "data file",
    "refusal_has": "no sentence defines it",
}

#: An old written answer stays when a data-file candidate is also present.
OLD_KEPT: Dict[str, Any] = {
    "term": "cog",
    "address": "notes/glossary.md#p5.s0",
    "source": "state document",
    "text": "Cog is a toothed wheel.",
    "data_address": "src/glm_universal/_data/measurement.json#p2.s0",
}
