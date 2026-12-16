"""``glm_universal.reasoning.school_phrase_tasks`` -- the declared spoken
power phrases of Phase 309.

This module is the pre-registration for ``studies/SCHOOL_PHRASES_STUDY.md``.
It was written before the reader change it measures.

Random questions put to the GLM exposed a wiring gap in the school forms:
``what is the derivative of x cubed?`` and ``what is the integral from 0 to 2
of x squared dx?`` refused because the polynomial readers accepted ``x^2`` and
``x^3`` but not the ordinary English power phrases.  This round reads those
phrases in the existing school-form expression readers, with no new form and
no change to the forty supplied cases.

The earlier 1,580 language records and the marks of Phases 302 to 308 stay
intact, apart from this round's own study manifest.

*Created 16 December 2026 (Phase 309; pre-registered before code).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "PHRASES", "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS",
    "MARKS", "LANGUAGE_TOTAL", "YAML_TOTAL", "STUDY_TOTAL",
]

PHASE: int = 309

#: The English power phrases declared before the code.
PHRASES: Tuple[Tuple[str, str], ...] = (
    ("squared", "^2"),
    ("cubed", "^3"),
    ("to the fourth power", "^4"),
    ("to the power 2", "^2"),
)

#: Eight questions from the random probe, with the fragments their answers
#: must carry.  Each is asked through the ordinary routed question path.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("E1", "what is the derivative of x cubed?",
     ("3x^2", "school form derivative")),
    ("E2", "what is the derivative of 2x squared + 3x?",
     ("4x + 3", "school form derivative")),
    ("E3", "what is the integral from 0 to 2 of x squared dx?",
     ("8/3", "school form definite-integral")),
    ("E4", "simplify x squared + 2x + x squared",
     ("2x^2 + 2x", "school form like-terms")),
    ("E5", "find the roots of x squared - 5x + 6 = 0",
     ("x = 2", "x = 3", "school form quadratic-roots")),
    ("E6", "what is the derivative of x to the fourth power?",
     ("4x^3", "school form derivative")),
    ("E7", "what is the integral from 1 to 3 of x cubed dx?",
     ("20", "school form definite-integral")),
    ("E8", "simplify 3x to the power 2 + x to the power 2",
     ("4x^2", "school form like-terms")),
)

#: Two malformed or non-polynomial expressions must keep refusing by name.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("ER1", "what is the derivative of x to the banana power?",
     "not a polynomial", ("not a polynomial",)),
    ("ER2", "what is the derivative of sin(x) squared?",
     "not a polynomial", ("not a polynomial",)),
)

#: Four held answers must keep their fragments.
OLD_CONTROLS: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("O1", "find the derivative of f(x) = 4x^3 - 2x^2 + 7x - 9",
     ("12x^2 - 4x + 7",)),
    ("O2", "evaluate the definite integral: the integral from 0 to 2 of "
           "(3x^2 + 2x) dx", ("12",)),
    ("O3", "simplify the expression: 2(3x - 4) + 5x", ("11x - 8",)),
    ("O4", "find the roots of x^2 - 5x + 6 = 0", ("x = 2", "x = 3")),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("E1", "E2", "E3", "E4", "E5", "E6")

#: The language harvest after this round's study manifest joins it.
LANGUAGE_TOTAL: int = 1581
YAML_TOTAL: int = 323
STUDY_TOTAL: int = 261
