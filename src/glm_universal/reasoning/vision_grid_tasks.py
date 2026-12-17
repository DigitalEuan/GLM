"""``glm_universal.reasoning.vision_grid_tasks`` -- the declared grid-half task.

Pre-registration for ``studies/VISION_INSPECTION_STUDY.md`` §8 (Phase 313),
written before ``reasoning/vision_grid.py`` and the tool route.  The supplied
``ARC_AGI/ARC_50`` item now carries the 50 ARC training tasks; this round
measures the ported grid facilities at scale on those files without changing
their vocabulary or filter.

*Created 17 December 2026 (Phase 313; pre-registered before code).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Tuple

__all__ = [
    "PHASE", "DATA_REL", "TASKS", "TEST_PAIRS", "MARK_COUNT", "MARKS",
    "CUT_BAR", "PHRASE",
]

PHASE: int = 313

#: The supplied ARC_50 task directory, read through ``source_material_item``.
DATA_REL: str = "ARC_AGI/ARC_50/data/training"

#: The declared size of the supplied set and its test entries.
TASKS: int = 50
TEST_PAIRS: int = 53

#: The six marks declared before the first run.
MARK_COUNT: int = 6
MARKS: Tuple[str, ...] = ("V1", "V2", "V3", "V4", "V5", "V6")

#: The declared bar: the filter must cut more than half of the proposals.
CUT_BAR: Fraction = Fraction(1, 2)

#: The English route the tool answers through.
PHRASE: str = "read the vision grid report"
