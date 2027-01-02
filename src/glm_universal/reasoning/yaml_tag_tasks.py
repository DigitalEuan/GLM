"""``glm_universal.reasoning.yaml_tag_tasks`` -- the declared YAML tags census
of Phase 319.

This module is the pre-registration for ``studies/YAML_TAGS_STUDY.md``.  It
was written before the scanner and measurement code it measures.

Phase 308 read the scalar leaves of one supplied YAML document, Phase 316 read
anchors and aliases over a declared slice of a second supplied YAML document,
and Phase 318 read the non-scalar nodes of the first.  All three left YAML
tags as an open gap, recorded as ``Q-004``: how should tags be read when the
supplied documents carry none?  This round inspects every supplied YAML file
under ``source_material/`` for explicit tags before it builds a reader.  The
inspection of the declared files found no explicit tag, so the round records
that zero with a scanner proved by positive and negative controls, adds no
tag record and closes ``Q-004``.

The earlier 1,703 records and the marks of Phases 302 to 310, 316 and 318
stay intact; this round's study manifest raises the harvest to 1,704 records.

*Created 17 December 2026 (Phase 319; pre-registered before code).*

*Last altered 1 January 2027 (Phase 606, LANGUAGE_PIN_LEVEL_TWO_STUDY:
YAML_MINIMUM rises from 542 to 570 and STUDY_MINIMUM from 363 to 391 with
the study manifests added since Phase 487, so TOTAL_RECORDS reads the live
1,905; the supplied-YAML census floor follows the live 51 files (2 ToDo,
48 done) after the supplied Landauer study YAML joined; the declared prose
minimum, STRUCTURED_TOTAL and prior totals are unchanged).*

*Last altered 28 December 2026 (T12 bookkeeping: YAML_MINIMUM rises from
541 to 542 and STUDY_MINIMUM from 362 to 363 with the new study manifest, so
TOTAL_RECORDS reads the live 1,877; the declared prose minimum,
STRUCTURED_TOTAL and prior totals are unchanged).*

*Last altered 23 December 2026 (Phase 487, COLOUR_CONVERSATION_FULL_STUDY:
YAML_MINIMUM rises from 535 to 541 and STUDY_MINIMUM from 356 to 362 with
the new study manifest, so TOTAL_RECORDS reads the live 1,876; the declared
prose minimum, STRUCTURED_TOTAL and prior totals are unchanged).*

*Last altered 23 December 2026 (Phase 479, WIRING_ROUND_STUDY:
YAML_MINIMUM rises from 534 to 535 and STUDY_MINIMUM from 355 to 356 with
the new study manifest, so TOTAL_RECORDS reads the live 1,870; the declared
prose minimum, STRUCTURED_TOTAL and prior totals are unchanged).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
YAML_MINIMUM rises from 445 to 534, STUDY_MINIMUM from 266 to 355 and
STRUCTURED_TOTAL from 1,214 to 1,290, so TOTAL_RECORDS reads the live 1,869;
the declared prose minimum and prior totals are unchanged).*

*Last altered 17 December 2026 (Phase 324: the supplied `squares_in_squares`
item is absorbed and filed in `done/`, moving its 31 YAML files from `ToDo/`
to `done/`; the bucket floors follow the filing move to 2 `ToDo` and 47
`done`, while the total floor 50, line floor 78,890, 0 parse errors and 0 tags
are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "SOURCE_ROOT", "LEDGER", "PATTERN", "FILES_MINIMUM",
    "TODO_MINIMUM", "DONE_MINIMUM", "LINE_MINIMUM",
    "POSITIVE_CONTROLS", "NEGATIVE_CONTROLS", "REFUSAL_CONTROLS",
    "OLD_CONTROLS", "MARKS", "PROSE_MINIMUM", "YAML_MINIMUM",
    "STUDY_MINIMUM", "STRUCTURED_TOTAL", "TOTAL_RECORDS",
    "PRIOR_YAML_MINIMUM", "PRIOR_STUDY_MINIMUM", "PRIOR_TOTAL_RECORDS",
]

PHASE: int = 319

#: The supplied tree that is scanned, as supplied and never edited.
SOURCE_ROOT: str = "source_material"

#: The intake ledger, the one supplied YAML file outside ``ToDo/`` and ``done/``.
LEDGER: str = "source_material/INTAKE.yaml"

#: The pattern name reserved for explicit-tag records.  This round adds no
#: record of this pattern, because the supplied documents carry no explicit tag.
PATTERN: str = "yaml:tag"

#: The supplied YAML census declared before the run: at least 51 files -- 2
#: under ``ToDo/``, 48 under ``done/`` and the ledger -- and at least 78,890
#: lines read from them, with 0 parse errors.  Amended 17 December 2026
#: (Phase 324) when the absorbed ``squares_in_squares`` item moved 31 supplied
#: YAML files from ``ToDo/`` to ``done/``; amended 1 January 2027 (Phase 606)
#: when the supplied Landauer study YAML joined ``done/`` (50 -> 51 files,
#: 47 -> 48 done); the line floor is unchanged.
FILES_MINIMUM: int = 51
TODO_MINIMUM: int = 2
DONE_MINIMUM: int = 48
LINE_MINIMUM: int = 78890

#: Positive controls: id, name, YAML text, expected tags (in event order).
POSITIVE_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("P1", "scalar-str", "a: !!str 5\n", ("tag:yaml.org,2002:str",)),
    ("P2", "scalar-int", 'a: !!int "7"\n', ("tag:yaml.org,2002:int",)),
    ("P3", "local", "a: !custom x\n", ("!custom",)),
    ("P4", "seq", "a: !!seq [1, 2]\n", ("tag:yaml.org,2002:seq",)),
    ("P5", "map", "a: !!map {x: 1}\n", ("tag:yaml.org,2002:map",)),
    ("P6", "key", "!!str key: value\n", ("tag:yaml.org,2002:str",)),
    ("P7", "root", "--- !!map\nx: 1\n", ("tag:yaml.org,2002:map",)),
)

#: Negative controls: id, name, YAML text.  None carries an explicit tag.
NEGATIVE_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("N1", "implicit-types", "a: 5\nb: true\nc: null\nd: 1.5\n"),
    ("N2", "anchor-alias", "a: &x [1, 2]\nb: *x\n"),
    ("N3", "quoted-and-comment",
     "a: '!not a tag'\nb: \"!!str\"\n# !comment\n"),
    ("N4", "block-sequence", "- one\n- two\n"),
    ("N5", "literal-block", "key: |\n  !not_a_tag inside block\n"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("TR1", "what is the unit of the zarl tag?",
     "no harvested definition", ("zarl tag",)),
    ("TR2", "what is the unit of the flarg tag?",
     "no harvested definition", ("flarg tag",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is the square table study?", "authoritative"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("T1", "T2", "T3", "T4", "T5", "T6")

#: Minimum counts leveled in Phase 487: 45 prose records, 541 live YAML
#: records (362 study manifests including this round's own, 1 witness, 61
#: scalar-path records, 75 slice scalars, 2 slice aliases and 40 non-scalar
#: nodes), and 362 study manifests.
PROSE_MINIMUM: int = 45
YAML_MINIMUM: int = 570
STUDY_MINIMUM: int = 391

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM

#: The earlier totals that must stay intact.
PRIOR_YAML_MINIMUM: int = 444
PRIOR_STUDY_MINIMUM: int = 265
PRIOR_TOTAL_RECORDS: int = 1703
