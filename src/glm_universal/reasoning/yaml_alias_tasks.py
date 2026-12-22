"""``glm_universal.reasoning.yaml_alias_tasks`` -- the declared YAML anchors
and aliases slice of Phase 316.

This module is the pre-registration for ``studies/YAML_ALIASES_STUDY.md``.  It
was written before the extraction and measurement code it measures.

Phase 308 read one declared YAML document by a general grammar over mappings,
sequences and scalar leaves.  It named the open gap: YAML tags, anchors,
aliases and non-scalar nodes were not harvested, and the general grammar read
one declared source.  This round takes anchors and aliases over a declared
two-record slice of a second supplied YAML document.

The earlier 1,584 records and the marks of Phases 302 to 310 stay intact.

*Created 17 December 2026 (Phase 316; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima and prior totals are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE", "SLICE", "SLICE_INDICES", "SCALAR_PATTERN",
    "ALIAS_PATTERN", "SCALAR_TERMS", "ALIASES", "ALIAS_TERMS",
    "MINIMUM_SCALARS", "MINIMUM_ALIASES", "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS", "PRIOR_YAML_MINIMUM", "PRIOR_STUDY_MINIMUM",
    "PRIOR_TOTAL_RECORDS",
]

PHASE: int = 316

#: The declared supplied YAML document, read as supplied and never edited.
SOURCE: str = (
    "source_material/ToDo/leechlean/2_LEECHLEAN_STUDY/"
    "INTAKE_snapshot.yaml"
)

#: The declared two-record slice of the 45-item file.
SLICE_INDICES: Tuple[int, ...] = (11, 12)
SLICE: Tuple[str, ...] = tuple(f"items[{index}]" for index in SLICE_INDICES)

#: The pattern names of the new records.
SCALAR_PATTERN: str = "yaml:slice-scalar"
ALIAS_PATTERN: str = "yaml:slice-alias"

#: The 75 scalar paths declared before the run, in document order.
SCALAR_TERMS: Tuple[str, ...] = (
    "items[11].id",
    "items[11].path",
    "items[11].kind",
    "items[11].offers",
    "items[11].stage",
    "items[11].studies[0]",
    "items[11].tests[0]",
    "items[11].test_results[0].test",
    "items[11].test_results[0].result",
    "items[11].test_results[0].detail",
    "items[11].test_results[0].date",
    "items[11].lean[0]",
    "items[11].lean_build",
    "items[11].measured",
    "items[11].legacy_absorption",
    "items[11].absorbed_into[0]",
    "items[11].absorbed_into[1]",
    "items[11].absorbed_into[2]",
    "items[11].absorbed_into[3]",
    "items[11].parts[0].part",
    "items[11].parts[0].status",
    "items[11].parts[0].studies[0]",
    "items[11].parts[0].absorbed_into[0]",
    "items[11].parts[0].absorbed_into[1]",
    "items[11].last_action",
    "items[12].id",
    "items[12].path",
    "items[12].kind",
    "items[12].offers",
    "items[12].stage",
    "items[12].studies[0]",
    "items[12].studies[1]",
    "items[12].tests[0]",
    "items[12].tests[1]",
    "items[12].tests[2]",
    "items[12].test_results[0].test",
    "items[12].test_results[0].result",
    "items[12].test_results[0].detail",
    "items[12].test_results[0].date",
    "items[12].test_results[1].test",
    "items[12].test_results[1].result",
    "items[12].test_results[1].detail",
    "items[12].test_results[1].date",
    "items[12].test_results[2].test",
    "items[12].test_results[2].result",
    "items[12].test_results[2].detail",
    "items[12].test_results[2].date",
    "items[12].lean[0]",
    "items[12].lean[1]",
    "items[12].lean[2]",
    "items[12].lean[3]",
    "items[12].lean[4]",
    "items[12].lean[5]",
    "items[12].lean[6]",
    "items[12].lean[7]",
    "items[12].lean[8]",
    "items[12].lean_build",
    "items[12].measured",
    "items[12].legacy_absorption",
    "items[12].absorbed_into[0]",
    "items[12].absorbed_into[1]",
    "items[12].parts[0].part",
    "items[12].parts[0].status",
    "items[12].parts[0].lean[0]",
    "items[12].parts[0].lean[1]",
    "items[12].parts[0].lean[2]",
    "items[12].parts[0].studies[0]",
    "items[12].parts[1].part",
    "items[12].parts[1].status",
    "items[12].parts[1].studies[0]",
    "items[12].parts[1].absorbed_into[0]",
    "items[12].parts[2].part",
    "items[12].parts[2].status",
    "items[12].parts[2].note",
    "items[12].last_action",
)

#: The two alias paths declared before the run: path, target path, anchor.
ALIASES: Tuple[Tuple[str, str, str], ...] = (
    ("items[11].evidence", "items[11].studies", "id001"),
    ("items[12].evidence", "items[12].studies", "id002"),
)

#: The alias paths as terms.
ALIAS_TERMS: Tuple[str, ...] = tuple(path for path, _target, _anchor in ALIASES)

#: The declared new-record counts.
MINIMUM_SCALARS: int = 75
MINIMUM_ALIASES: int = 2
MINIMUM_NEW_RECORDS: int = MINIMUM_SCALARS + MINIMUM_ALIASES

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("A1", "what is items[11].id?",
     ("devops_ladder", "INTAKE_snapshot.yaml#items[11].id"),
     "a scalar leaf of the first declared record"),
    ("A2", "what is items[11].offers?",
     ("ten-tier DevOps ladder", "INTAKE_snapshot.yaml#items[11].offers"),
     "a folded scalar leaf of the first record"),
    ("A3", "what is items[11].evidence?",
     ("alias of items[11].studies",
      "INTAKE_snapshot.yaml#items[11].evidence"),
     "the first alias path, recorded without duplicating its scalars"),
    ("A4", "what is items[12].id?",
     ("GLM_Pipeline_Kit", "INTAKE_snapshot.yaml#items[12].id"),
     "a scalar leaf of the second declared record"),
    ("A5", "what is items[12].studies[1]?",
     ("PIPELINE_ASK_STUDY",
      "INTAKE_snapshot.yaml#items[12].studies[1]"),
     "the second item of the anchored sequence"),
    ("A6", "what is items[12].evidence?",
     ("alias of items[12].studies",
      "INTAKE_snapshot.yaml#items[12].evidence"),
     "the second alias path, recorded without duplicating its scalars"),
    ("A7", "define items[12].stage",
     ("absorbed", "INTAKE_snapshot.yaml#items[12].stage"),
     "the same path read through the define form"),
    ("A8", "what is items[12].parts[2].note?",
     ("not re-run", "INTAKE_snapshot.yaml#items[12].parts[2].note"),
     "a nested scalar leaf in a sequence of mappings"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("AR1", "what is the unit of the zarl alias?",
     "no harvested definition", ("zarl alias",)),
    ("AR2", "what is the unit of the flarg anchor?",
     "no harvested definition", ("flarg anchor",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is the square table study?", "authoritative"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("A1", "A2", "A3", "A4", "A5", "A6")

#: Minimum counts after this round: 45 prose records, 403 YAML records
#: (264 study manifests including this round's own, 1 witness, 61 scalar-path
#: records of Phase 308, 75 slice scalars and 2 slice aliases), and 264 study
#: manifests.
PROSE_MINIMUM: int = 45
YAML_MINIMUM: int = 403
STUDY_MINIMUM: int = 264

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new records join.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM

#: The earlier totals that must stay intact.
PRIOR_YAML_MINIMUM: int = 325
PRIOR_STUDY_MINIMUM: int = 263
PRIOR_TOTAL_RECORDS: int = 1584
