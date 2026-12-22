"""``glm_universal.reasoning.prose_paragraph_tasks`` -- the declared prose
definition paragraphs of Phase 307.

This module is the pre-registration for
``studies/PROSE_PARAGRAPHS_STUDY.md``.  It was written before the extraction
and measurement code it measures.

Phase 306 read definitions carried by fenced code blocks.  The open note named
the remaining prose gap: definitions in later paragraphs and a general YAML
grammar.  This round takes the first: a labelled definition that appears in a
later blockquoted paragraph and continues over later quoted lines and
paragraphs, including a quoted fenced block, in one supplied report.

The earlier 1,510 records and the marks of Phases 302, 303, 304, 305 and 306
stay intact.

*Created 16 December 2026 (Phase 307; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima are unchanged).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the Phase 307 minima and marks
are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE", "SECTION", "PATTERN", "TERMS", "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS",
]

PHASE: int = 307

#: The one declared supplied report, read as supplied and never edited.
SOURCE: str = (
    "source_material/ToDo/lean_to_add/aristotle_01/"
    "SUBSTRATE_LIGHTSPEED_REPORT.md"
)

#: The section holding the seven blockquoted labelled definitions.
SECTION: str = "## 1. The exact definitions"
PATTERN: str = "paragraph:quoted-definition"

#: The seven terms declared before the run.
TERMS: Tuple[str, ...] = (
    "molar Planck constant", "work anchor", "work energy", "tick",
    "tick budget", "cell duration and cell length",
    "signal speed and refractive index",
)

#: The number of new prose records declared before the run.
MINIMUM_NEW_RECORDS: int = 7

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("Q1", "what is the molar Planck constant?",
     ("19 951 563 564 467 157 / (5 × 10²⁵)",
      "3.990 312 712 893 43",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l73"),
     "a blockquoted label whose body starts on the next quoted line"),
    ("Q2", "define the work anchor",
     ("joules", "190 000 J·mol⁻¹",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l79"),
     "a definition continued over later quoted lines"),
    ("Q3", "what is work energy?",
     ("E₁(κ) = κ / N_A", "joules per work unit",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l85"),
     "a one-line definition followed by a later definition in the same quote"),
    ("Q4", "what does the tick mean",
     ("τ(κ) = h / E₁(κ)", "Planck–Einstein period",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l87"),
     "a definition with later quoted sentences before the next label"),
    ("Q5", "what is the tick budget?",
     ("ν(T) = 24 + T", "24 bit-shifts", "T₀ = 3",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l91"),
     "a definition split across two quoted lines"),
    ("Q6", "what is the cell duration and cell length?",
     ("T_cell(κ,T) = ν(T)·τ(κ)",
      "ℓ_cell(κ,T) = c · T_cell(κ,T)", "metres",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l94"),
     "a definition whose formula sits on a later quoted line"),
    ("Q7", "what is the signal speed and refractive index?",
     ("24+T₀", "24+T", "Both are independent of",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l102"),
     "a definition with a quoted fenced block and a later quoted paragraph"),
    ("Q8", "define the tick budget",
     ("ν(T) = 24 + T", "T₀ = 3",
      "SUBSTRATE_LIGHTSPEED_REPORT.md#l91"),
     "the same term asked through another supported form"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("QR1", "what is the unit of the zarl paragraph?",
     "no harvested definition", ("zarl paragraph",)),
    ("QR2", "what is the unit of the flarg definition?",
     "no harvested definition", ("flarg definition",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is K(n)?", "ceil(sqrt n)"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("Q1", "Q2", "Q3", "Q4", "Q5", "Q6")

#: Minimum counts after this round: 45 prose records (the 38 earlier ones
#: plus 7 new paragraph records), 260 YAML records (259 study manifests
#: including this round's own, plus 1 witness), and 259 study manifests.
PROSE_MINIMUM: int = 45
YAML_MINIMUM: int = 260
STUDY_MINIMUM: int = 259

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new prose records and this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM
