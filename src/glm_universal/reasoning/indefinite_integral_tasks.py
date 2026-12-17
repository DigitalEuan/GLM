"""``glm_universal.reasoning.indefinite_integral_tasks`` -- the declared
indefinite-integral school form of Phase 310.

This module is the pre-registration for ``studies/INDEFINITE_INTEGRAL_STUDY.md``.
It was written before the reader and form change it measures.

Random questions put to the GLM exposed a wiring gap in the school forms:
``what is the integral of x squared?`` refused while the definite integral
``what is the integral from 0 to 2 of x squared dx?`` answered.  This round
declares one new school form, ``indefinite-integral``, over the exact
polynomial antiderivative the definite-integral form already uses.

The earlier 1,581 language records and the marks of Phases 302 to 309 stay
intact, apart from this round's new form and its own study manifest.

*Created 16 December 2026 (Phase 310; pre-registered before code).*

*Last altered 16 December 2026 (Phase 312: declared totals follow the ARC_AGI_STUDY
manifest: 1,584 language records, 325 YAML and 263 study manifests).*
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "PHASE", "DIALOGUES", "REFUSAL_CONTROLS", "OLD_CONTROLS", "MARKS",
    "FORM_TOTAL", "LANGUAGE_TOTAL", "STRUCTURED_TOTAL", "YAML_TOTAL",
    "STUDY_TOTAL",
]

PHASE: int = 310

#: The dictionary questions from the random probe, with the fragments their
#: answers must carry.  Each is asked through the ordinary routed path.
DIALOGUES: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("I1", "what is the integral of x squared?",
     ("(1/3)x^3 + C", "school form indefinite-integral")),
    ("I2", "what is the integral of 2x dx?",
     ("x^2 + C", "school form indefinite-integral")),
    ("I3", "what is the integral of 6x^2 + 2x dx?",
     ("2x^3 + x^2 + C", "school form indefinite-integral")),
    ("I4", "what is the indefinite integral of 5 dx?",
     ("5x + C", "school form indefinite-integral")),
    ("I5", "find the integral of x to the fourth power dx",
     ("0.2x^5 + C", "school form indefinite-integral")),
    ("I6", "what is the integral of 3x cubed dx?",
     ("0.75x^4 + C", "school form indefinite-integral")),
    ("I7", "what is the integral of (2x + 3) dx?",
     ("x^2 + 3x + C", "school form indefinite-integral")),
    ("I8", "what is the integral of 3x^2 - 4x + 1 dx?",
     ("x^3 - 2x^2 + x + C", "school form indefinite-integral")),
)

#: Two non-polynomial integrands must keep refusing by name.
REFUSAL_CONTROLS: Tuple[Tuple[str, str, str, Tuple[str, ...]], ...] = (
    ("IR1", "what is the integral of sin(x) dx?",
     "not a polynomial", ("not a polynomial",)),
    ("IR2", "what is the integral of 1/x dx?",
     "not a polynomial", ("not a polynomial",)),
)

#: Four held answers must keep their fragments, including the definite form.
OLD_CONTROLS: Tuple[Tuple[str, str, Tuple[str, ...]], ...] = (
    ("O1", "evaluate the definite integral: the integral from 0 to 2 of "
           "(3x^2 + 2x) dx", ("12",)),
    ("O2", "what is the derivative of x cubed?", ("3x^2",)),
    ("O3", "simplify the expression: 2(3x - 4) + 5x", ("11x - 8",)),
    ("O4", "find the roots of x^2 - 5x + 6 = 0", ("x = 2", "x = 3")),
)

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("I1", "I2", "I3", "I4", "I5", "I6")

#: The declared form count after this round.
FORM_TOTAL: int = 22

#: The language harvest after this round's form and study manifest join it.
LANGUAGE_TOTAL: int = 1584
STRUCTURED_TOTAL: int = 1214
YAML_TOTAL: int = 325
STUDY_TOTAL: int = 263
