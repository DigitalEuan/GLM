"""The item's Hensel square anchors, read exactly: one rational, a ladder of residues.

The folder ``expand/`` of the supplied ``pirg_lattice`` package holds three
layers, and ``anchor.py`` is the one worth taking: it carries an exact rational
into a modulus ``m``, lifts the modulus by squaring (``m, m^2, m^4, ...``), and
audits any claimed residue against the value.  The point it makes is the item's
own D9 point, in a form the tree did not hold: *precision is a budget, modulus
is a certificate*.  Four levels of the ladder reach
``97^8 = 7,837,433,594,376,961`` from a modulus of 97.

What this module takes:

* :func:`embed` — ``x mod m`` as an integer residue, and ``None`` when the
  denominator is not invertible mod ``m`` (a split modulus: not defined there,
  never a false residue);
* :func:`congruent` — the test of a claimed residue, done on the numerator
  because ``%`` on a ``Fraction`` is not divisibility;
* :func:`lift_level` — ``m -> m^2``;
* :func:`anchor` — the ladder, its residues and the levels that fail;
* :func:`audit` — a claimed residue checked at a modulus;
* :func:`certified_upto` — the last level whose residue exists, or ``None``.

**The defect in the item's own code.** Its ``Anchor.certified_upto`` returns
``levels[hats.index(None)]``, which is the first level that *fails*, not the
last one that works.  With ``x = 1/3`` and ``m0 = 6`` the item reports "certified
up to 6" when nothing is certified.  The corrected rule is taken here, and the
difference is a mark (:func:`check`, W4).  The ladder cannot fail *above* a
level that works, because ``gcd(d, m) = 1`` gives ``gcd(d, m^2) = 1``, so the
error appears only at the first level.

``depth.py`` in the same folder is a four-line helper with no caller in the
package (its docstring hands the identity check to a caller that does not
exist), and ``extent.py``'s ``dilate`` returns its input unchanged.  Neither is
ported; §6 of ``studies/PIRG_LATTICE_STUDY.md`` says so.

Everything here is integer arithmetic on a ``Fraction``'s own numerator and
denominator (D7); no float is made.

Created 13 December 2026 (Phase 258, D23: the folder `expand/` read properly).
"""

from fractions import Fraction
from math import gcd
from typing import Dict, List, Optional

__all__ = [
    "lift_level", "embed", "congruent", "anchor", "audit", "certified_upto",
    "check",
]

#: The item's own ladder, from its ``Anchor(Fraction(1, 3), 97)`` and three
#: lifts (spec/THEOREM_LEDGER.md, "Hensel ladder 97 -> 9409 -> 88,529,281 ->
#: 7.84e15 certifies in 3 lifts").
ITEM_LEVELS = (97, 9409, 88_529_281, 7_837_433_594_376_961)

#: The ladder the item's test uses as its split case.
SPLIT_MODULUS = 6


def lift_level(m: int) -> int:
    """One rung: the modulus squares."""
    return m * m


def embed(x: Fraction, m: int) -> Optional[int]:
    """``x mod m`` as an integer residue; ``None`` when ``d`` is not invertible."""
    x = Fraction(x)
    if gcd(x.denominator, m) != 1:
        return None
    return x.numerator * pow(x.denominator, -1, m) % m


def congruent(x: Fraction, xhat: int, m: int) -> bool:
    """``x = xhat (mod m)``, decided on the numerator (a Fraction's ``%`` is not)."""
    x = Fraction(x)
    return (x.numerator - xhat * x.denominator) % m == 0


def anchor(x: Fraction, m0: int, lifts: int = 0) -> Dict[str, object]:
    """The ladder of residues for ``x`` at ``m0`` and ``lifts`` squarings."""
    x = Fraction(x)
    levels: List[int] = [m0]
    hats: List[Optional[int]] = [embed(x, m0)]
    for _ in range(lifts):
        m = lift_level(levels[-1])
        levels.append(m)
        hats.append(embed(x, m))
    return {"levels": levels, "hats": hats, "certified": certified_upto(levels, hats)}


def audit(x: Fraction, yhat: int, m: int) -> bool:
    """A claimed residue ``yhat`` holds at ``m``: it is defined, and it agrees."""
    xh = embed(x, m)
    return xh is not None and (xh - yhat) % m == 0


def certified_upto(levels: List[int], hats: List[Optional[int]]) -> Optional[int]:
    """The last level whose residue exists; ``None`` when none does."""
    good = [m for m, h in zip(levels, hats) if h is not None]
    return good[-1] if good else None


def item_certified_upto(levels: List[int], hats: List[Optional[int]]) -> Optional[int]:
    """The item's own rule, kept only to measure the difference (W4).

    ``Anchor.certified_upto`` in ``expand/anchor.py`` returns the level at which
    the residue is ``None`` -- the first level that fails.
    """
    return levels[hats.index(None)] if None in hats else levels[-1]


def check() -> Dict[str, object]:
    """The four marks, measured.  W4 is the item's defect, measured."""
    x = Fraction(1, 3)
    ladder = anchor(x, ITEM_LEVELS[0], lifts=len(ITEM_LEVELS) - 1)
    levels, hats = ladder["levels"], ladder["hats"]
    congruent_all = all(h is not None and congruent(x, h, m)
                        for m, h in zip(levels, hats))

    # The split-modulus sweep: undefined exactly when the denominator shares a
    # factor with the modulus, and never a false residue when it is defined.
    sweep = list(range(2, 61))
    defined = [m for m in sweep if embed(x, m) is not None]
    undefined = [m for m in sweep if embed(x, m) is None]
    split_matches_gcd = set(undefined) == {m for m in sweep if gcd(3, m) != 1}
    no_false_residue = all(congruent(x, embed(x, m), m)  # type: ignore[arg-type]
                           for m in defined)

    # The audit: the true residue holds at every level, a wrong one is refused.
    true_audits = sum(1 for m, h in zip(levels, hats) if audit(x, h, m))  # type: ignore[arg-type]
    wrong_audits = sum(1 for m, h in zip(levels, hats)
                       if audit(x, (h + 1) % m, m))  # type: ignore[arg-type]

    # W4: the corrected rule against the item's own, on the split case.
    split = anchor(x, SPLIT_MODULUS, lifts=3)
    split_levels, split_hats = split["levels"], split["hats"]
    corrected = certified_upto(split_levels, split_hats)
    item = item_certified_upto(split_levels, split_hats)

    marks = {
        "W1": levels == list(ITEM_LEVELS) and congruent_all,
        "W2": split_matches_gcd and no_false_residue,
        "W3": true_audits == len(levels) and wrong_audits == 0,
        "W4": corrected is None and item == SPLIT_MODULUS,
    }
    return {
        "marks": marks,
        "met": sum(1 for ok in marks.values() if ok),
        "ladder": levels,
        "hats": hats,
        "top": levels[-1],
        "defined": len(defined),
        "undefined": len(undefined),
        "sweep": len(sweep),
        "true_audits": true_audits,
        "wrong_audits": wrong_audits,
        "corrected": corrected,
        "item": item,
    }
