"""``glm_universal.reasoning.yaml_node_tasks`` -- the declared YAML non-scalar
nodes slice of Phase 318.

This module is the pre-registration for ``studies/YAML_NODES_STUDY.md``.  It
was written before the extraction and measurement code it measures.

Phase 308 read one supplied YAML document by a general grammar over mappings,
sequences and scalar leaves.  Phase 316 read anchors and aliases over a
declared slice of a second supplied YAML document.  Both named YAML tags and
non-scalar nodes as open gaps.  This round takes the non-scalar nodes: every
mapping and sequence below the root of the same supplied document of Phase 308,
including the empty collections that produce no scalar leaf.

The earlier 1,662 records and the marks of Phases 302 to 310 and 316 stay
intact.

*Created 17 December 2026 (Phase 318; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima and prior totals are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE", "PATTERN", "TERMS", "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS", "PRIOR_YAML_MINIMUM", "PRIOR_STUDY_MINIMUM",
    "PRIOR_TOTAL_RECORDS",
]

PHASE: int = 318

#: The declared supplied YAML document, read as supplied and never edited.
SOURCE: str = (
    "source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/"
    "LEECHLEAN_STUDY.yaml"
)

#: The pattern name of the non-scalar node records.
PATTERN: str = "yaml:non-scalar"

#: The 40 non-scalar nodes below the root, declared before the run, in
#: document order.
TERMS: Tuple[str, ...] = (
    "controls",                 # sequence 0
    "directives",               # sequence 1
    "evidence",                 # sequence 0
    "file_refs",                # mapping 8
    "file_refs.code",           # sequence 6
    "file_refs.lean",           # sequence 5
    "file_refs.lean_held",      # sequence 0
    "file_refs.lean_missing",   # sequence 0
    "file_refs.missing",        # sequence 5
    "file_refs.test",           # sequence 2
    "file_refs.wheel",          # sequence 0
    "follow_ups",               # sequence 0
    "hand_fields",              # sequence 0
    "junctions",                # sequence 0
    "layer",                    # mapping 4
    "layer.non_edges",          # sequence 0
    "layer.resolutions_tried",  # sequence 0
    "marks",                    # mapping 4
    "marks.amended",            # sequence 0
    "marks.declared",           # sequence 4
    "marks.met",                # sequence 2
    "marks.missed",             # sequence 0
    "perturbations",            # sequence 0
    "predecessors",             # sequence 0
    "related",                  # sequence 0
    "reversibility",            # mapping 1
    "sections",                 # sequence 10
    "sections[0]",              # mapping 2
    "sections[1]",              # mapping 2
    "sections[2]",              # mapping 2
    "sections[3]",              # mapping 2
    "sections[4]",              # mapping 2
    "sections[5]",              # mapping 2
    "sections[6]",              # mapping 2
    "sections[7]",              # mapping 2
    "sections[8]",              # mapping 2
    "sections[9]",              # mapping 2
    "successors",               # sequence 0
    "supersedes",               # sequence 0
    "wobble_deps",              # sequence 0
)

#: The number of new YAML records declared before the run.
MINIMUM_NEW_RECORDS: int = 40

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("N1", "what is controls?",
     ("sequence with 0 items", "LEECHLEAN_STUDY.yaml#controls"),
     "an empty sequence at the top level"),
    ("N2", "what is file_refs?",
     ("mapping with 8 entries", "LEECHLEAN_STUDY.yaml#file_refs"),
     "a non-empty mapping at the top level"),
    ("N3", "what is file_refs.wheel?",
     ("sequence with 0 items", "LEECHLEAN_STUDY.yaml#file_refs.wheel"),
     "an empty sequence nested in a mapping"),
    ("N4", "what is directives?",
     ("sequence with 1 item", "LEECHLEAN_STUDY.yaml#directives"),
     "a sequence with one item"),
    ("N5", "what is layer?",
     ("mapping with 4 entries", "LEECHLEAN_STUDY.yaml#layer"),
     "a nested mapping"),
    ("N6", "what is marks.declared?",
     ("sequence with 4 items", "LEECHLEAN_STUDY.yaml#marks.declared"),
     "a nested sequence with four items"),
    ("N7", "what is sections?",
     ("sequence with 10 items", "LEECHLEAN_STUDY.yaml#sections"),
     "a sequence of mappings"),
    ("N8", "define sections[0]",
     ("mapping with 2 entries", "LEECHLEAN_STUDY.yaml#sections[0]"),
     "a mapping inside a sequence, read through the define form"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("NR1", "what is the unit of the zarl node?",
     "no harvested definition", ("zarl node",)),
    ("NR2", "what is the unit of the flarg container?",
     "no harvested definition", ("flarg container",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is the square table study?", "authoritative"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("N1", "N2", "N3", "N4", "N5", "N6")

#: Minimum counts after this round: 45 prose records, 444 YAML records
#: (265 study manifests including this round's own, 1 witness, 61 scalar-path
#: records, 75 slice scalars, 2 slice aliases and 40 non-scalar nodes), and 265
#: study manifests.
PROSE_MINIMUM: int = 45
YAML_MINIMUM: int = 444
STUDY_MINIMUM: int = 265

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new records and this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM

#: The earlier totals that must stay intact.
PRIOR_YAML_MINIMUM: int = 403
PRIOR_STUDY_MINIMUM: int = 264
PRIOR_TOTAL_RECORDS: int = 1662
