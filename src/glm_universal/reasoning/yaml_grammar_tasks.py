"""``glm_universal.reasoning.yaml_grammar_tasks`` -- the declared general YAML
grammar of Phase 308.

This module is the pre-registration for ``studies/YAML_GRAMMAR_STUDY.md``.  It
was written before the extraction and measurement code it measures.

Phase 304 read YAML data through two schemas: the declared fields of every
study manifest and the witness fields of one packing witness.  Phase 307 left
one named language-source gap: a general YAML grammar.  This round takes that
gap: one supplied YAML document is read by a grammar over its nested mappings,
sequences and scalar leaves, with the YAML path as the term and address.

The earlier 1,518 records and the marks of Phases 302 to 307 stay intact.

*Created 16 December 2026 (Phase 308; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima are unchanged).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the Phase 308 declared minima
and the 61 scalar paths are unchanged).*

*Last altered 16 December 2026 (Phase 309: the new SCHOOL_PHRASES_STUDY
manifest joins the live YAML set; the Phase 308 declared minima and the 61
scalar paths are unchanged).**
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE", "PATTERN", "TERMS", "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS",
]

PHASE: int = 308

#: The one declared supplied YAML document, read as supplied and never edited.
SOURCE: str = (
    "source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/"
    "LEECHLEAN_STUDY.yaml"
)

#: The pattern name of the scalar-path records.
PATTERN: str = "yaml:scalar-path"

#: The 61 scalar paths declared before the run, in document order.
TERMS: Tuple[str, ...] = (
    "deciding_figure",
    "directives[0]",
    "faculty",
    "file_refs.code[0]",
    "file_refs.code[1]",
    "file_refs.code[2]",
    "file_refs.code[3]",
    "file_refs.code[4]",
    "file_refs.code[5]",
    "file_refs.lean[0]",
    "file_refs.lean[1]",
    "file_refs.lean[2]",
    "file_refs.lean[3]",
    "file_refs.lean[4]",
    "file_refs.missing[0]",
    "file_refs.missing[1]",
    "file_refs.missing[2]",
    "file_refs.missing[3]",
    "file_refs.missing[4]",
    "file_refs.prose",
    "file_refs.test[0]",
    "file_refs.test[1]",
    "id",
    "last_altered",
    "layer.primary",
    "layer.refinement_of",
    "marks.declared[0]",
    "marks.declared[1]",
    "marks.declared[2]",
    "marks.declared[3]",
    "marks.met[0]",
    "marks.met[1]",
    "phase",
    "question",
    "recomputed_by",
    "reversibility.class",
    "schema",
    "sections[0].anchor", "sections[0].heading",
    "sections[1].anchor", "sections[1].heading",
    "sections[2].anchor", "sections[2].heading",
    "sections[3].anchor", "sections[3].heading",
    "sections[4].anchor", "sections[4].heading",
    "sections[5].anchor", "sections[5].heading",
    "sections[6].anchor", "sections[6].heading",
    "sections[7].anchor", "sections[7].heading",
    "sections[8].anchor", "sections[8].heading",
    "sections[9].anchor", "sections[9].heading",
    "status",
    "superseded_by",
    "title",
    "verdict",
)

#: The number of new YAML records declared before the run.
MINIMUM_NEW_RECORDS: int = 61

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("Y1", "what is deciding_figure?",
     ("15 of 15 questions answered right", "LEECHLEAN_STUDY.yaml#deciding_figure"),
     "a top-level folded scalar with a long gloss"),
    ("Y2", "what is file_refs.prose?",
     ("LEECHLEAN_STUDY.md", "LEECHLEAN_STUDY.yaml#file_refs.prose"),
     "a scalar under a nested mapping"),
    ("Y3", "what is file_refs.lean[3]?",
     ("IntakeChecks/LeechLeanCodec",
      "LEECHLEAN_STUDY.yaml#file_refs.lean[3]"),
     "a scalar inside a sequence under a mapping"),
    ("Y4", "what is marks.met[1]?",
     ("I3", "LEECHLEAN_STUDY.yaml#marks.met[1]"),
     "the second item of a nested list"),
    ("Y5", "what is phase?",
     ("0", "LEECHLEAN_STUDY.yaml#phase"),
     "an integer scalar read through the exact loader"),
    ("Y6", "what is sections[4].heading?",
     ("3. The marks, declared before the code",
      "LEECHLEAN_STUDY.yaml#sections[4].heading"),
     "a scalar in a sequence of mappings"),
    ("Y7", "what is title?",
     ("LEECHLEAN_STUDY — the supplied", "LEECHLEAN_STUDY.yaml#title"),
     "a top-level scalar with punctuation and backticks"),
    ("Y8", "define verdict",
     ("442 of 442 files", "LEECHLEAN_STUDY.yaml#verdict"),
     "the same path read through the define form"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("YR1", "what is the unit of the zarl yaml?",
     "no harvested definition", ("zarl yaml",)),
    ("YR2", "what is the unit of the flarg path?",
     "no harvested definition", ("flarg path",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is the square table study?", "authoritative"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("Y1", "Y2", "Y3", "Y4", "Y5", "Y6")

#: Minimum counts after this round: 45 prose records, 322 YAML records
#: (260 study manifests including this round's own, 1 witness and 61 general
#: scalar-path records), and 260 study manifests.
PROSE_MINIMUM: int = 45
YAML_MINIMUM: int = 322
STUDY_MINIMUM: int = 260

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new YAML records and this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM
