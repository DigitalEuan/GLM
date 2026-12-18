"""Declared controls and marks for ``TIER_READERS_STUDY.md`` (Phase 355).

*Created 18 December 2026 (Phase 355; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They fix the small control corpus and the marks R1-R5 for the other corpus
readers read by tier, as ``SOURCE_TIERS_STUDY.md`` §7.5 asks: ``similar``,
the word address, context sets and the respeller's vocabulary.

* **The control corpus**: 24 written documents in ``notes/`` (12 about
  ``alpha``, 12 about ``beta``, each with the same filler sentence of 20
  content words so that the window scheme has its 24 anchors) and 14 supplied
  documents under ``source_material/todo/`` about ``gamma``, one sentence of
  which also uses ``alpha`` and ``joins``.  The written slice has 24
  documents and the whole corpus 38.
* **CONTROL**: the exact answer of each reader on the written slice and on the
  whole corpus: ``similar``, the context sets, the word address book and its
  nearest lists, and the respeller's known words and coordinates.
* **PROBE_WORDS**: the declared probe words: ``alpha`` and the twelve number
  words.

Strings, paths and exact integer counts only; exactness stays with the
counted corpus.
"""
from __future__ import annotations

from typing import Any, Dict, Tuple

__all__ = [
    "MARKS", "FILLER_SENTENCE", "WRITTEN_SENTENCE", "SUPPLIED_SENTENCES",
    "WRITTEN_PREFIXES", "SUPPLIED_PREFIX", "PROBE_WORDS", "CONTROL",
]

#: The five marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("R1", "a tier slice gives each reader only that tier's documents: on the "
           "control corpus each of the four readers gives its declared "
           "written answer and changes as declared when the supplied "
           "documents are added"),
    ("R2", "`similar` is read on the whole corpus and the written slice for "
           "the declared probe words, and each probe's whole and written "
           "neighbour lists are reported with the same and changed counts"),
    ("R3", "the word address book of each slice has one address per distinct "
           "vector, and the whole and written books are compared word for "
           "word and probe for probe with kept and changed counts"),
    ("R4", "context sets and the respeller's vocabulary are read on the whole "
           "corpus and the written slice; written words are a subset of whole "
           "words in both, and the sets that grew and the words lost are "
           "counted"),
    ("R5", "the stored measurements are not retaken or changed, the path has "
           "no float site, and no held check or Lean claim is made"),
)

#: The filler sentence, in every control document (20 content words).
FILLER_SENTENCE = (
    "calm river stone path wind flame leaf door brick glass hound ember "
    "frost grain honey ivory jolly kettle lemon mirth."
)

#: The written sentences, by word; each appears in 12 documents.
WRITTEN_SENTENCE: Dict[str, str] = {
    "alpha": "the alpha runs fast.",
    "beta": "the beta runs fast.",
}

#: The supplied sentences, repeated in 14 supplied documents.
SUPPLIED_SENTENCES: Tuple[str, ...] = (
    "the gamma runs fast.",
    "alpha joins gamma.",
)

#: The written document paths: 12 about alpha and 12 about beta.
WRITTEN_PREFIXES: Tuple[Tuple[str, str], ...] = (
    ("notes/a{:02d}.md", "alpha"),
    ("notes/b{:02d}.md", "beta"),
)

#: The supplied document path prefix: 14 documents.
SUPPLIED_PREFIX = "source_material/todo/s{:02d}.md"
SUPPLIED_COUNT = 14
WRITTEN_COUNT = 12

#: The declared probe words: the control word and the twelve number words.
PROBE_WORDS: Tuple[str, ...] = (
    "alpha", "beta", "one", "two", "three", "four", "five", "six",
    "seven", "eight", "nine", "ten", "eleven", "twelve",
)

#: The declared control answers, written slice against whole corpus.
CONTROL: Dict[str, Any] = {
    "documents": {"written": 24, "supplied": 14, "whole": 38},
    "similar": {
        "alpha": {"written": ("beta",),
                  "whole": ("beta", "gamma", "calm", "the")},
        "beta": {"written": ("alpha",),
                 "whole": ("gamma", "alpha")},
    },
    "context_sets": {
        "words": {"written": 24, "whole": 26},
        "shared": 24,
        "same_sets": 21,
        "written_only": (),
        "alpha": {"written": ("fast", "runs"),
                  "whole": ("fast", "gamma", "joins", "runs")},
    },
    "address": {
        "book_words": {"written": 24, "whole": 26},
        "written_only": (),
        "whole_extra": ("gamma", "joins"),
        "distinct_vectors": {"written": 24, "whole": 26},
        "distinct_addresses": {"written": 24, "whole": 26},
        "nearest": {
            "alpha": {
                "written": (("runs", 7776), ("fast", 7776),
                            ("beta", 23328), ("mirth", 54432),
                            ("calm", 54432), ("lemon", 59616),
                            ("river", 59616), ("kettle", 64800),
                            ("stone", 64800), ("jolly", 69984)),
                "whole": (("gamma", 2816), ("runs", 4448),
                          ("fast", 4640), ("joins", 8544),
                          ("beta", 17504), ("mirth", 62464),
                          ("calm", 62464), ("lemon", 68864),
                          ("river", 68864), ("kettle", 75264)),
            },
            "beta": {
                "written": (("runs", 7776), ("fast", 7776),
                            ("alpha", 23328), ("mirth", 54432),
                            ("calm", 54432), ("lemon", 59616),
                            ("river", 59616), ("kettle", 64800),
                            ("stone", 64800), ("jolly", 69984)),
                "whole": (("runs", 10080), ("fast", 10080),
                          ("gamma", 16992), ("alpha", 17504),
                          ("joins", 25600), ("mirth", 50720),
                          ("calm", 50720), ("lemon", 57120),
                          ("river", 57120), ("kettle", 63520)),
            },
        },
    },
    "respell": {
        "documents_read": {"written": 24, "whole": 38},
        "documents_left_out": {"written": 0, "whole": 0},
        "known": {"written": 25, "whole": 27},
        "lost": ("gamma", "joins"),
        "gained": (),
        "coordinate_words": {"written": 24, "whole": 26},
        "shared_coordinates": 24,
        "same_coordinates": 0,
        "alpha_coordinates_differ": True,
    },
}
