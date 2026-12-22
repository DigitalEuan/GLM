"""``glm_universal.reasoning.prose_code_tasks`` -- the declared code-block
prose definition shapes of Phase 306.

This module is the pre-registration for
``studies/PROSE_CODEBLOCKS_STUDY.md``.  It was written before the extraction
and measurement code it measures.

Phase 303 read labelled and copula sentences from one prose document.
Phase 304 added bold-term bullets and YAML data.  Phase 305 added definition
tables and plain-term colon bullets.  This round takes the next named gap:
definitions that are carried by a fenced code block, in two declared shapes:

* a notation block in the appendix of the supplied canonical squares
  document, where each non-single-letter line gives a symbol and its gloss;
* a fenced ``text`` equation block introduced by a named statement in the
  ``## Definition`` section of two supplied evidence READMEs.

The earlier 1,498 records and the marks of Phases 302, 303, 304 and 305 stay
intact.

*Created 16 December 2026 (Phase 306; pre-registered before code).*

*Last altered 22 December 2026 (Phase 478, LANGUAGE_PIN_LEVEL_STUDY:
STRUCTURED_TOTAL rises from 1,214 to 1,290 to match the live structured
harvest; the declared v1 minima are unchanged).*

*Last altered 17 December 2026 (Phase 324: the notation source moves with the
absorbed `squares_in_squares` item into `done/squares_in_squares`).*

*Last altered 16 December 2026 (Phase 310: one new school form raises the
structured harvest total from 1,213 to 1,214; the Phase 306 minima and marks
are unchanged).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "NOTATION_SOURCE", "NOTATION_SECTION", "NOTATION_PATTERN",
    "NOTATION_TERMS", "EQUATION_SOURCES", "EQUATION_SECTION",
    "EQUATION_PATTERN", "EQUATION_FENCE", "EQUATION_TERMS",
    "MINIMUM_NEW_RECORDS",
    "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "PROSE_MINIMUM", "YAML_MINIMUM", "STUDY_MINIMUM", "STRUCTURED_TOTAL",
    "TOTAL_RECORDS",
]

PHASE: int = 306

#: The notation block in the supplied canonical squares document.
NOTATION_SOURCE: str = (
    "source_material/done/squares_in_squares/"
    "128-EXACT-SYSTEM-DEFINITION.md"
)
NOTATION_SECTION: str = "### Appendix: the notation, in one block"
NOTATION_PATTERN: str = "codeblock:notation-line"
NOTATION_TERMS: Tuple[str, ...] = (
    "K(n)", "r(n)", "L(S)", "(c_i, s_i)", "h_i", "(p, q)", "Q(d)", "gate(S)",
)

#: The two supplied evidence READMEs whose Definition section carries a
#: fenced equation block after a named statement.
EQUATION_SOURCES: Tuple[str, ...] = (
    "source_material/ToDo/cent_compiler_v12/docs/evidence/"
    "bresenham/README.md",
    "source_material/ToDo/cent_compiler_v12/docs/evidence/"
    "nematic-q-tensor/README.md",
)
EQUATION_SECTION: str = "## Definition"
EQUATION_PATTERN: str = "codeblock:equation-definition"
EQUATION_FENCE: str = "text"
EQUATION_TERMS: Tuple[str, ...] = (
    "integer DDA member of the Bresenham error-accumulation family",
    "one-tick floor delta-sigma reconstruction",
    "symmetric traceless Q-tensor",
)

#: The number of new prose records declared before the run.
MINIMUM_NEW_RECORDS: int = 11

#: Definition questions: id, question, required fragments, note.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...], str], ...] = (
    ("C1", "what is K(n)?",
     ("ceil(sqrt n)", "128-EXACT-SYSTEM-DEFINITION.md#l518"),
     "a notation-block line for the grid ceiling"),
    ("C2", "what is r(n)?",
     ("K^2 - n", "grid deficit",
      "128-EXACT-SYSTEM-DEFINITION.md#l519"),
     "a notation-block line whose gloss carries an equation"),
    ("C3", "what is gate(S)?",
     ("exact sign tests", "128-EXACT-SYSTEM-DEFINITION.md#l525"),
     "the last declared notation-block line"),
    ("C4", "what is (c_i, s_i)?",
     ("spinor of cell i", "c^2 + s^2 = 1",
      "128-EXACT-SYSTEM-DEFINITION.md#l521"),
     "a punctuation-carrying notation term"),
    ("C5", "what is (p, q)?",
     ("primitive spinor parameters", "d = p^2+q^2",
      "128-EXACT-SYSTEM-DEFINITION.md#l523"),
     "a second punctuation-carrying notation term"),
    ("C6", "what is the integer DDA member of the Bresenham "
     "error-accumulation family?",
     ("floor(n * dy / dx)", "bresenham/README.md#l12"),
     "a fenced equation block under a Definition heading"),
    ("C7", "what is the one-tick floor delta-sigma reconstruction?",
     ("r += dy / dx", "q = floor(r)", "bresenham/README.md#l23"),
     "a second fenced equation block in the same section"),
    ("C8", "what is the symmetric traceless Q-tensor?",
     ("2 n n^T - I2", "nematic-q-tensor/README.md#l12"),
     "a fenced equation block introduced by a use statement"),
)

#: A term with no meaning must still refuse with the named gap.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("CR1", "what is the unit of the zarg block?",
     "no harvested definition", ("zarg block",)),
    ("CR2", "what is the unit of the flarg equation?",
     "no harvested definition", ("flarg equation",)),
)

#: Earlier answers already held must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("O1", "what is acceleration?", "rate of change of velocity"),
    ("O2", "what is a packing?", "finite set of unit squares"),
    ("O3", "what is a contact?", "best-axis slack is exactly 0"),
    ("O4", "what is the PIRG-X verdict?", "Stern-Brocot bracket"),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("C1", "C2", "C3", "C4", "C5", "C6")

#: Minimum counts after this round: 38 prose records (the 27 earlier ones
#: plus 11 new code-block records), 259 YAML records (258 study manifests
#: including this round's own, plus 1 witness), and 258 study manifests.
PROSE_MINIMUM: int = 38
YAML_MINIMUM: int = 259
STUDY_MINIMUM: int = 258

#: The structured harvest total, declared from Phase 302; leveled to the live
#: 1,290 in Phase 478.
STRUCTURED_TOTAL: int = 1290

#: The expected total after the new prose records and this round's manifest.
TOTAL_RECORDS: int = STRUCTURED_TOTAL + PROSE_MINIMUM + YAML_MINIMUM
