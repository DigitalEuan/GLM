"""Declared marks and controls for the ``leechlean`` parts round (Phase 354).

*Created 18 December 2026 (Phase 354; declared before the code of this round).*

The declarations in this module were written before the code of the round.
They take the Python half's declared figure, ``LEECHLEAN_STUDY.md`` §3 mark
I3: the share of the tree's Lean files that the supplied item's part lexer
round-trips byte-exact, whether every part receives a distinct address, and
the item's codebook with its addresses permuted as the control.

* **The rule.** The supplied item's part lexer is ported into
  :mod:`glm_universal.reasoning.lean_parts`; the supplied codebook
  (39,992 parts, 24-integer Leech addresses) is read exactly as the item's
  data, never rebuilt or written.  The part address book is offered through
  ``reasoning/leech_lean.py`` and ``tool lean parts``.
* **P1** every ``.lean`` file under ``src/lean`` round-trips byte-exact
  through the ported lexer, and no file changes.
* **P2** the supplied codebook's parts have distinct addresses, each in the
  Leech lattice, with the recorded integer energy ``norm2 // 8``.
* **P3** every distinct token part of the tree's Lean corpus that the
  codebook holds gets its codebook address; the parts it does not hold are
  counted and named and no address is invented for them.
* **P4** the permuted control loses the addressing: the exact rank agreement
  between lattice energy and part count drops by at least ``MIN_DROP`` for all
  parts and for undisplaced parts, and the real undisplaced agreement is at
  least ``MIN_UNDISPLACED``.
* **P5** the supplied codebook and the Lean files are unchanged by the
  report, the new path has no float site, and no held check or Lean
  verification is claimed.

Exact integers and :class:`fractions.Fraction` only; no float is read from
the codebook (its ``surprisal_bits`` copy is not read).
"""
from __future__ import annotations

from fractions import Fraction
from typing import Tuple

__all__ = [
    "MARKS", "ITEM", "CODEBOOK", "SEED", "BARS", "MIN_DROP",
    "MIN_UNDISPLACED", "SOURCES",
]

#: The supplied item's name under ``source_material``.
ITEM = "leechlean"

#: The codebook, relative to the supplied item's folder.
CODEBOOK = "data/codebook.json"

#: The fixed seed of the permuted control.
SEED = 20261218

#: The declared bars of P4.
MIN_DROP = Fraction(1, 10)
MIN_UNDISPLACED = Fraction(3, 4)

#: The bars as one mapping.
BARS = {"min_drop": MIN_DROP, "min_undisplaced": MIN_UNDISPLACED}

#: The new files P5 checks for float sites (relative to ``glm_universal``).
SOURCES = (
    "reasoning/lean_parts.py",
    "reasoning/leech_lean.py",
    "reasoning/leech_lean_parts_tasks.py",
)

#: The five marks declared before the first run.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("P1", "every `.lean` file under `src/lean` round-trips byte-exact through "
           "the ported part lexer, and no file changes"),
    ("P2", "every part of the supplied codebook has a distinct address, each "
           "address is a Leech lattice point, and its integer energy equals "
           "the recorded energy"),
    ("P3", "every distinct token part of the tree's Lean corpus that the "
           "codebook holds gets its codebook address; parts the codebook "
           "does not hold are counted and named"),
    ("P4", "the permuted control loses the addressing: the exact rank "
           "agreement between lattice energy and part count drops by at least "
           "1/10 for all parts and for undisplaced parts, and the real "
           "undisplaced agreement is at least 3/4"),
    ("P5", "the supplied codebook and the Lean files are unchanged by the "
           "report, the new path has no float site, and no held check or "
           "Lean verification is claimed"),
)
