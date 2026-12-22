"""``glm_universal.reasoning.prose_shape_tasks`` -- the declared prose
definition shapes of Phase 305.

This module is the pre-registration for ``studies/PROSE_SHAPES_STUDY.md``.
It was written before the extraction and measurement code it measures.

Phase 303 read sentence-level and labelled definitions from one prose
document.  Phase 304 added bold-term bullets and YAML data.  This round
takes the next prose shapes beyond labelled definitions and bold-term
bullets:

* definition tables whose first column names the term and whose second
  column gives its meaning: an object table in one supplied squares document
  and a term table in one supplied compiler document;
* a plain-term colon bullet list in one declared section of a supplied
  preregistration, with no bold on the term.

The current 1,482 records and the marks of Phases 302, 303 and 304 stay
intact.

*Created 16 December 2026 (Phase 305; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima are unchanged).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the Phase 305 minima and marks
are unchanged).*

*Last altered 17 December 2026 (Phase 324: the object-table source moves with
the absorbed `squares_in_squares` item into `done/squares_in_squares`).*

*Last altered 17 December 2026 (Phase 322: the plain-term bullet source moves
with the absorbed `pirg_lattice` item into `done/pirg_lattice`).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "OBJECT_TABLE_SOURCE", "OBJECT_TABLE_HEADER",
    "OBJECT_TABLE_PATTERN", "OBJECT_TABLE_FIELDS", "OBJECT_TABLE_TERMS",
    "TERM_TABLE_SOURCE", "TERM_TABLE_HEADER", "TERM_TABLE_PATTERN",
    "TERM_TABLE_FIELDS", "TERM_TABLE_TERMS",
    "BULLET_SOURCE", "BULLET_SECTION", "BULLET_PATTERN", "BULLET_TERMS",
    "TABLE_SPECS", "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS",
]

PHASE: int = 305

#: Definition table with an object / definition / why-it-matters header.
OBJECT_TABLE_SOURCE: str = (
    "source_material/done/squares_in_squares/70-RELATIONAL.md"
)
OBJECT_TABLE_HEADER: Tuple[str, ...] = ("object", "definition",
                                        "why it matters")
OBJECT_TABLE_PATTERN: str = "table:object-definition"
OBJECT_TABLE_FIELDS: Tuple[str, ...] = ("why_it_matters",)
OBJECT_TABLE_TERMS: Tuple[str, ...] = (
    "contact", "pin", "bottleneck chain", "void pocket",
)

#: Definition table with a term / meaning / example header.
TERM_TABLE_SOURCE: str = (
    "source_material/ToDo/cent_compiler_v12/docs/"
    "TRANSFER_COMPILER_OBJECTIVE.md"
)
TERM_TABLE_HEADER: Tuple[str, ...] = ("Term", "Meaning", "Example")
TERM_TABLE_PATTERN: str = "table:term-meaning"
TERM_TABLE_FIELDS: Tuple[str, ...] = ("example",)
TERM_TABLE_TERMS: Tuple[str, ...] = (
    "operation contract", "primitive chain", "mechanism",
    "domain interpretation", "carrier / encoding", "transfer mapping",
    "artifact", "evidence level",
)

#: Plain-term colon bullets inside one declared section, with no bold.
BULLET_SOURCE: str = (
    "source_material/done/pirg_lattice/spec/"
    "PREREGISTRATION.md"
)
BULLET_SECTION: str = "## Event definitions"
BULLET_PATTERN: str = "bullet:term-colon"
BULLET_TERMS: Tuple[str, ...] = (
    "truth", "f64 baseline verdict", "pirg x verdict",
)

#: The declared table specifications, one per source.
TABLE_SPECS: Tuple[Tuple[str, Tuple[str, ...], str, Tuple[str, ...]], ...] = (
    (OBJECT_TABLE_SOURCE, OBJECT_TABLE_HEADER, OBJECT_TABLE_PATTERN,
     OBJECT_TABLE_FIELDS),
    (TERM_TABLE_SOURCE, TERM_TABLE_HEADER, TERM_TABLE_PATTERN,
     TERM_TABLE_FIELDS),
)

#: The number of new prose records declared before the run.
MINIMUM_NEW_RECORDS: int = 15

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("S1", "what is a contact?",
     ("best-axis slack is exactly 0", "70-RELATIONAL.md#l19"),
     "an object-table row of the relational squares document"),
    ("S2", "what is a pin?",
     ("wall cell whose contact", "must move away from",
      "70-RELATIONAL.md#l20"),
     "a second object-table row, with its why-it-matters column"),
    ("S3", "what is a bottleneck chain?",
     ("wall cell", "own pin", "shortest relational obstruction",
      "70-RELATIONAL.md#l21"),
     "a table row whose definition carries symbols"),
    ("S4", "what is a void pocket?",
     ("connected component", "positive inward room",
      "free space a coupled move", "70-RELATIONAL.md#l22"),
     "the last object-table row of that document"),
    ("S5", "what is an evidence level?",
     ("How strongly a claim is supported", "proposed, structural",
      "TRANSFER_COMPILER_OBJECTIVE.md#l91"),
     "a term table row with an example column"),
    ("S6", "what is a transfer mapping?",
     ("Explicit correspondence", "what is preserved",
      "Accumulator state", "TRANSFER_COMPILER_OBJECTIVE.md#l89"),
     "a term table row whose term also has a symbol facet"),
    ("S7", "what is the truth?",
     ("exact multiplier m = 1 - eta", "converge iff",
      "PREREGISTRATION.md#l5"),
     "a plain-term colon bullet with a wrapped continuation line"),
    ("S8", "what is the PIRG-X verdict?",
     ("exact predicate on the provenance pair", "Stern-Brocot bracket",
      "PREREGISTRATION.md#l8"),
     "a plain-term colon bullet with a hyphenated term"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("SR1", "what is the unit of the zarg shape?",
     "no harvested definition", ("zarg shape",)),
    ("SR2", "what is the unit of the flarg table?",
     "no harvested definition", ("flarg table",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is non-overlap?", "four outward normals"),
    ("O4", "what is the square table study?", "445 rows"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("S1", "S2", "S3", "S4", "S5", "S6")

#: Minimum counts after this round: 27 prose records (the 12 earlier ones
#: plus 15 new shape records), 258 YAML records (257 study manifests
#: including this round's own, plus 1 witness), and 257 study manifests.
PROSE_MINIMUM: int = 27
YAML_MINIMUM: int = 258
STUDY_MINIMUM: int = 257

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new prose records and this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM
