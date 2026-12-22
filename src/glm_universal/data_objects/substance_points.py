"""The substance phase-point register: sourced normal boiling points.

Created 22 December 2026 (Phase 456, ``studies/REACH_GAPS_STUDY.md``).

Why this register
-----------------
The ITS-90 fixed-point register (:mod:`glm_universal.data_objects.fixed_points`)
holds fourteen *defining* fixed points, and water's triple point (0.01 degree
Celsius) is one of them.  A normal boiling point at standard pressure is not a
defining fixed point of ITS-90, so it is not added there.  Water is not an
element either, so the element register cannot hold it.  The molecule register
holds only composition-derived fields and no measurement.

This register holds the one source-bound property the remaining reach gap asks
for: the normal boiling point of water at 101.325 kPa, 373.15 K, with the
source written on the row.  A value held here is recalled, not derived, and the
answer says so.

Every number is an exact :class:`fractions.Fraction` parsed from the decimal
string, so nothing is a binary float.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from typing import Dict, Mapping, Tuple

__all__ = ["SOURCE", "SubstancePoint", "SUBSTANCE_POINTS",
           "load_substance_point_register", "substance_point_rows"]

#: Where the number was written down.
SOURCE = ("NIST Chemistry WebBook, SRD 69: water, normal boiling point "
          "373.15 K at 101.325 kPa")


@dataclass(frozen=True)
class SubstancePoint:
    """One sourced normal boiling point, as the register holds it."""

    key: str                 # 'water'
    formula: str             # 'H2O'
    state: str               # 'boiling point'
    boiling_point_K: Fraction
    pressure_kPa: Fraction
    source: str

    def fields(self) -> Mapping[str, object]:
        """The row as the field surface addresses it."""
        return {"name": self.key, "formula": self.formula, "state": self.state,
                "boiling_point_K": self.boiling_point_K,
                "pressure_kPa": self.pressure_kPa, "source": self.source}


#: **The register.**  One row: water's normal boiling point at 101.325 kPa.
SUBSTANCE_POINTS: Tuple[SubstancePoint, ...] = (
    SubstancePoint("water", "H2O", "boiling point",
                   Fraction(37315, 100), Fraction(101325, 1000), SOURCE),
)


@lru_cache(maxsize=1)
def load_substance_point_register() -> Tuple[SubstancePoint, ...]:
    """The one row."""
    return SUBSTANCE_POINTS


def substance_point_rows() -> Dict[str, Mapping[str, object]]:
    """Row key -> fields, for :mod:`glm_universal.runtime.fields`."""
    return {row.key: dict(row.fields())
            for row in load_substance_point_register()}
