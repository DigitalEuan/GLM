"""``glm_universal.reasoning.prose_definition_tasks`` -- the declared prose
definition harvest of Phase 303.

This module is the pre-registration for ``studies/PROSE_DEFINITIONS_STUDY.md``.
It was written before the extraction and measurement code it measures.

The open note of Phase 302 was that the meaning harvest covered declared
structured sources only, not prose definitions.  This round takes one declared
prose source -- the supplied canonical system definition of the square packing
item -- and declares what a prose definition record must carry, which terms
are asked, and which failures must stay refused.

*Created 16 December 2026 (Phase 303; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared prose minimum is unchanged).*

*Last altered 17 December 2026 (Phase 324: the canonical prose source moves
with the absorbed `squares_in_squares` item into `done/squares_in_squares`).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the Phase 303 minima and marks
are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE", "TERMS", "COPULA_TERMS", "DIALOGUES",
    "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS", "PROSE_MINIMUMS",
    "STRUCTURED_TOTAL", "TOTAL_RECORDS",
]

PHASE: int = 303

#: The one declared prose source, read as supplied and never edited.
SOURCE: str = (
    "source_material/done/squares_in_squares/"
    "128-EXACT-SYSTEM-DEFINITION.md"
)

#: The six terms this round declares.  Four are labelled definitions
#: (``Definition N (term)``); two are copula definitions in the prose.
TERMS: Tuple[str, ...] = (
    "packing", "legality", "state", "side", "rational spinor", "deficit",
)

#: The terms whose definition is found by the corpus reader's copula/opening
#: patterns; the other four are found by their explicit definition labels.
COPULA_TERMS: Tuple[str, ...] = ("packing", "legality")

#: Definition questions: id, question, required fragments.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("Q1", "what is a packing?",
     ("finite set of unit squares", "spinor", "cos θ_i")),
    ("Q2", "what is legality?",
     ("two families of predicates", "containment", "separation",
      "separating-axis theorem")),
    ("Q3", "what is a state?",
     ("n ≥ 1", "S = ((x_i", "x_i, y_i, θ_i")),
    ("Q4", "what is the side?",
     ("L(S) = max(W(S), H(S))", "smallest axis-aligned square",
      "affine functions")),
    ("Q5", "what is a rational spinor?",
     ("t = tan(θ/2)", "∈ Q")),
    ("Q6", "what is the deficit?",
     ("K(n) = ceil(√n)", "K² − n", "unit cells missing")),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("R1", "what is the unit of flarg?", "no harvested definition", ("flarg",)),
)

#: Structured answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is the SI unit of force?", "newton"),
    ("O3", "what is hot in tea?", "363 K"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("P1", "P2", "P3", "P4", "P5", "P6")

#: Minimum prose records by kind, declared before the run.
PROSE_MINIMUMS = {"prose": 6}

#: The structured harvest total before prose joins, declared from Phase 302;
#: leveled to the live 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the six prose records join.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUMS["prose"]
