"""``glm_universal.reasoning.language_tasks`` -- the declared language sources
of Phase 304.

This module is the pre-registration for ``studies/LANGUAGE_SOURCES_STUDY.md``.
It was written before the extraction and measurement code it measures.

Phase 303 read one declared prose document with sentence-level definitions.
This round takes the next step of the same direction: the harvest reads data
as a language.  It declares three source families beyond the Phase 303
document:

* a second supplied prose document whose definitions are bold-term bullets;
* every study manifest ``studies/*.yaml``, whose declared fields (its title,
  question, verdict and deciding figure) are read as a record of the study;
* one supplied packing-witness YAML, whose exact rational fields define that
  packing instance.

*Created 16 December 2026 (Phase 304; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared language minima are unchanged).*

*Last altered 17 December 2026 (Phase 324: the witness source moves with the
absorbed `squares_in_squares` item to `source_material/done/squares_in_squares`;
the declared source path is this file's only change).*

*Last altered 17 December 2026 (Phase 323: the bullet source moves with the
absorbed `hiding_in_floats` item to `source_material/done/hiding_in_floats`; the
declared source path is this file's only change).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the declared language minima
and Phase 304 marks are unchanged).*

*Last altered 16 December 2026 (review: declares the study address field and
the witness counts used by the reader and the report).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "BULLET_SOURCE", "BULLET_TERMS", "YAML_STUDY_GLOB",
    "YAML_STUDY_FIELDS", "YAML_WITNESS", "YAML_WITNESS_TERM",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "LANGUAGE_MINIMUMS", "STUDY_MINIMUM", "STRUCTURED_TOTAL", "TOTAL_RECORDS",
]

PHASE: int = 304

#: The second declared prose source: bold-term bullet definitions, supplied
#: and read as given; never edited.
BULLET_SOURCE: str = (
    "source_material/done/hiding_in_floats/sqloop/vendor/"
    "PACKBODY-CONTACT-MODEL.md"
)

#: The six terms its bullet definitions name.
BULLET_TERMS: Tuple[str, ...] = (
    "walls", "non-overlap", "removal", "l-strip", "squeeze",
    "choice of moves",
)

#: Every study manifest in studies/ joins the harvest with these fields.
YAML_STUDY_GLOB: str = "studies/*.yaml"
YAML_STUDY_FIELDS: Tuple[str, ...] = (
    "id", "title", "question", "verdict", "deciding_figure",
)

#: The declared study field whose value is the record's address and gloss.
STUDY_ADDRESS_FIELD: str = "verdict"

#: The declared witness counts the record must equal.
YAML_WITNESS_N: int = 299
YAML_WITNESS_SQUARES: int = 299

#: The one declared supplied packing-witness YAML, read exactly.
YAML_WITNESS: str = (
    "source_material/done/squares_in_squares/workspace/sources/"
    "s299_T263.yaml"
)
YAML_WITNESS_TERM: str = "W-candidate-n299"

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("L1", "what is non-overlap?",
     ("owner", "four outward normals", "m_Af",
      "PACKBODY-CONTACT-MODEL.md#l40"),
     "a bullet-prose definition of the contact model"),
    ("L2", "what are the walls?",
     ("coordinates", "[0, L]", "PACKBODY-CONTACT-MODEL.md#l39"),
     "the second bullet definition of the same document"),
    ("L3", "what is removal?",
     ("deleting a square keeps the side",
      "PACKBODY-CONTACT-MODEL.md#l100"),
     "a later bullet definition, so the shape is general over the document"),
    ("L4", "what is l-strip?",
     ("unit strip", "S + 1", "PACKBODY-CONTACT-MODEL.md#l101"),
     "a hyphenated term read through the normaliser"),
    ("L5", "what is squeeze?",
     ("linear program", "contact forces",
      "PACKBODY-CONTACT-MODEL.md#l113"),
     "a wrapped bullet definition joined across its lines"),
    ("L6", "what is the square table study?",
     ("authoritative", "445 rows", "555",
      "studies/SQUARE_TABLE_STUDY.yaml#verdict"),
     "a study manifest YAML read as a record of that study"),
    ("L7", "what is the rotated frame study?",
     ("555 rotated rows", "295,465",
      "studies/ROTATED_FRAME_STUDY.yaml#verdict"),
     "another manifest record, with its own address"),
    ("L8", "what is W-candidate-n299?",
     ("299 unit squares", "center-basis",
      "3560247706795812422293947620670679551",
      "s299_T263.yaml#witness"),
     "the supplied packing-witness YAML read with exact rational fields"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("LR1", "what is the unit of W-candidate-n999?",
     "no harvested definition", ("w-candidate-n999",)),
    ("LR2", "what is the unit of the flarg study?",
     "no harvested definition", ("flarg study",)),
)

#: Structured and prose answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is the SI unit of force?", "newton"),
    ("O3", "what is a packing?", "finite set of unit squares"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("L1", "L2", "L3", "L4", "L5", "L6")

#: Minimum language records by kind, declared before the run: 6 prose
#: records from Phase 303 plus 6 bullet prose records, and 257 YAML records
#: (256 study manifests including this round's own, plus 1 witness).
LANGUAGE_MINIMUMS = {"prose": 12, "yaml": 257}

#: The study-manifest minimum: every manifest on disk, this study included.
STUDY_MINIMUM: int = 256

#: The structured harvest total before prose joins, declared from Phase 302;
#: leveled to the live 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the language records join.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + LANGUAGE_MINIMUMS["prose"] + \
    LANGUAGE_MINIMUMS["yaml"]
