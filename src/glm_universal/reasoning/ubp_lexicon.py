"""``glm_universal.reasoning.ubp_lexicon`` -- the two UBP knowledge bases, folded into one table.

The intake holds two supplied tables of the same shape: an eight-field record
per entry, keyed by a 64-hex address.

* ``ubp_system_kb.json`` -- 752 entries, 751 distinct ids (``LAW_BOND_TAXONOMY_001``
  appears twice), the system side: elements, laws, phases.
* ``ubp_lang_kb_combined_v4.json`` -- 1,086 entries, 1,041 distinct ids (44 ids
  appear twice, with a different text and grade each), the language side.

This module **folds** them into one table and reports the census.  It does not
merge entries and it does not choose between two entries that share an id: a
fold that silently picked one would hide the very thing the study has to look
at.  Shared **addresses** are a conflict and are counted, not resolved.

The eight fields are kept as the item states them, with one rule of this
package applied: the grade and the tax ratio are read as :class:`Fraction` from
their exact rational strings (D7 -- no float on a result path).  The item also
carries the grade a second time as a float; that copy is **not read**, because a
float is not a value this package reasons with.

*Created 9 December 2026.*
*Last altered 13 December 2026 (Phase 246): the marks, declared before the table
is read and printed by `tool ubp-lexicon` -- the line that reaches the module.*
"""

from __future__ import annotations

import json
from dataclasses import dataclass
from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Dict, Optional, Tuple

from glm_universal import constants as C

__all__ = ["Entry", "Table", "FIELDS", "load", "fold", "census", "check", "measure",
           "rank_agreement", "report", "SYSTEM", "COMBINED", "DECLARED_FOLD",
           "MARKS", "marks", "marks_report"]

#: The eight fields the tables declare, in their own order.
FIELDS: Tuple[str, ...] = ("ubp_id", "lexicon", "tags", "vector", "nrci_str",
                           "nrci_val", "tax_str", "mog_tensor")

#: The two supplied tables, by name, under the intake's folder.
SYSTEM = "ubp_system_kb.json"
COMBINED = "ubp_lang_kb_combined_v4.json"


@dataclass(frozen=True)
class Entry:
    """One record of a UBP table, with its exact figures."""

    address: str
    id: str
    lexicon: str
    tags: Tuple[str, ...]
    vector: Tuple[int, ...]
    grade: Fraction
    tax: Fraction
    tensor: Tuple[Tuple[object, ...], ...]
    source: str = ""

    @property
    def popcount(self) -> int:
        """The number of set bits in the 24-bit vector."""
        return sum(1 for bit in self.vector if bit)


@dataclass(frozen=True)
class Table:
    """A folded table: its entries, and where each came from."""

    entries: Tuple[Entry, ...]
    sources: Tuple[str, ...]

    def __len__(self) -> int:
        return len(self.entries)

    def ids(self) -> Tuple[str, ...]:
        return tuple(entry.id for entry in self.entries)

    def by_id(self) -> Dict[str, Tuple[Entry, ...]]:
        out: Dict[str, list] = {}
        for entry in self.entries:
            out.setdefault(entry.id, []).append(entry)
        return {key: tuple(value) for key, value in out.items()}

    def by_address(self) -> Dict[str, Entry]:
        return {entry.address: entry for entry in self.entries}


def _fraction(text: object) -> Fraction:
    """An exact rational from the item's own string form."""
    return Fraction(str(text))


def _path(name: str) -> Path:
    """The supplied file, at the one place this package defines that folder (D21)."""
    return C.SOURCE_TODO_DIR / name


@lru_cache(maxsize=4)
def _read(name: str) -> Tuple[Tuple[Entry, ...], Tuple[str, ...]]:
    data = json.loads(_path(name).read_text(encoding="utf-8"))
    fields = tuple(data.get("_fields") or FIELDS)
    if fields != FIELDS:
        raise ValueError(f"{name}: fields are {fields}, not the declared eight")
    entries = []
    for address, record in sorted(data["entries"].items()):
        if len(record) != len(FIELDS):
            raise ValueError(f"{name}: {address} carries {len(record)} fields")
        entries.append(Entry(
            address=address,
            id=str(record[0]),
            lexicon=str(record[1]),
            tags=tuple(record[2]),
            vector=tuple(int(bit) for bit in record[3]),
            grade=_fraction(record[4]),
            tax=_fraction(record[6]),
            tensor=tuple(tuple(row) if isinstance(row, list) else (row,)
                         for row in record[7]),
            source=name,
        ))
    return tuple(entries), fields


def load(name: str) -> Table:
    """One table, read from the intake folder."""
    entries, _ = _read(name)
    return Table(entries, (name,))


def fold(*names: str) -> Table:
    """The tables together, in the order given.  Nothing is merged or dropped."""
    chosen = names or (SYSTEM, COMBINED)
    entries: list = []
    for name in chosen:
        entries.extend(_read(name)[0])
    return Table(tuple(entries), tuple(chosen))


def census(table: Table) -> Dict[str, object]:
    """The counts the study has to state before it measures anything."""
    ids = table.ids()
    counts: Dict[str, object] = {
        "entries": len(table.entries),
        "distinct ids": len(set(ids)),
        "distinct addresses": len(table.by_address()),
        "sources": ", ".join(table.sources),
    }
    duplicated = {key: len(value) for key, value in table.by_id().items() if len(value) > 1}
    counts["ids appearing more than once"] = len(duplicated)
    counts["duplicated ids"] = ", ".join(sorted(duplicated)) if duplicated else "none"
    short = tuple(entry.id for entry in table.entries if len(entry.vector) != 24)
    counts["entries without a 24-bit vector"] = len(short)
    counts["those entries"] = ", ".join(short) if short else "none"
    return counts


def check(table: Table) -> Tuple[str, ...]:
    """Every rule the folded table must keep.  Returns the problems, empty when it holds."""
    problems = []
    seen: Dict[str, str] = {}
    for entry in table.entries:
        if not entry.id:
            problems.append(f"{entry.address}: no id")
        if len(entry.vector) != 24:
            problems.append(f"{entry.id}: the vector is {len(entry.vector)} bits, not 24")
        if len(entry.tensor) != 24:
            problems.append(f"{entry.id}: the tiling has {len(entry.tensor)} rows, not 24")
        if not (Fraction(0) <= entry.grade <= Fraction(1)):
            problems.append(f"{entry.id}: the grade {entry.grade} is outside [0, 1]")
        if entry.address in seen:
            problems.append(f"{entry.address}: shared by {seen[entry.address]} and {entry.id}")
        seen[entry.address] = entry.id
    return tuple(problems)


def measure(table: Table) -> Dict[str, object]:
    """The study's declared figure: is the grade a popcount in disguise?

    Two counts, both exact, over the entries that carry a 24-bit vector:

    ``grade equals popcount/24``
        how many entries have a grade that is exactly the share of set bits;
    ``the same count, shuffled``
        the same test with each entry's grade read against the **next** entry's
        vector.  The pairing is a fixed cyclic shift, not a draw, so the control
        is the same on every run and the figure is a count, not a rate.

    The one entry with an empty vector is left out of both, and counted out.
    """
    rows = [entry for entry in table.entries if len(entry.vector) == 24]
    exact = sum(1 for entry in rows if entry.grade == Fraction(entry.popcount, 24))
    shifted = sum(1 for left, right in zip(rows, rows[1:] + rows[:1])
                  if left.grade == Fraction(right.popcount, 24))
    return {
        "entries with a 24-bit vector": len(rows),
        "entries left out": len(table.entries) - len(rows),
        "grade equals popcount/24": exact,
        "the same count, shuffled": shifted,
        "zeros in the table": sum(1 for entry in rows if entry.popcount == 0),
    }


def rank_agreement(table: Table) -> Dict[str, object]:
    """Kendall's rank agreement between the exact grade and the popcount.

    The study's first figure -- the count of entries whose grade is exactly
    ``popcount/24`` -- returned ``0`` against ``0``: no grade in either table is
    a share of 24, because each is a ratio of two very large integers.  A count
    that cannot tell the two cases apart settles nothing, so the study declares
    a second figure and this function takes it.

    It is a count of pairs, so it needs no float: ``concordant - discordant``
    over ``n(n-1)/2``, reported as the exact fraction, with ties counted
    separately.

    **The control pairs grades and vectors far apart**: each entry's grade is
    read against the vector of the entry **half the table away** in address
    order.  A pairing of neighbours would keep most of the relation by accident;
    the antipodal one destroys it while leaving both lists as they are.

    **The count is by value, not by pair.**  Grades and popcounts take few
    distinct values (20 and 17 in the folded table), so the pairs are counted
    from a table of how many entries carry each (bits, grade) cell.  That is
    ``340`` cells instead of ``1,686,366`` pairs, and it gives the same counts
    with integer arithmetic only.
    """
    from collections import Counter

    rows = [entry for entry in table.entries if len(entry.vector) == 24]
    n = len(rows)
    pairs = n * (n - 1) // 2

    def _tau(grade_of_bits: Sequence[Tuple[Fraction, int]]) -> Tuple[int, int, int]:
        cells = Counter(grade_of_bits)
        by_grade = Counter(grade for grade, _ in grade_of_bits)
        by_bits = Counter(bits for _, bits in grade_of_bits)
        same_grade = sum(c * (c - 1) // 2 for c in by_grade.values())
        same_bits = sum(c * (c - 1) // 2 for c in by_bits.values())
        same_both = sum(c * (c - 1) // 2 for c in cells.values())
        ties = same_grade + same_bits - same_both
        concordant = discordant = 0
        keys = sorted(cells, key=lambda cell: (cell[1], cell[0]))
        for left in range(len(keys)):
            grade_a, bits_a = keys[left]
            for right in range(left + 1, len(keys)):
                grade_b, bits_b = keys[right]
                if bits_a == bits_b or grade_a == grade_b:
                    continue          # a tie, already counted above
                count = cells[keys[left]] * cells[keys[right]]
                if (grade_a < grade_b) == (bits_a < bits_b):
                    concordant += count
                else:
                    discordant += count
        return concordant, discordant, ties

    real = [(entry.grade, entry.popcount) for entry in rows]
    far = [(entry.grade, rows[(index + n // 2) % n].popcount) for index, entry in enumerate(rows)]
    concordant, discordant, ties = _tau(real)
    f_concordant, f_discordant, f_ties = _tau(far)
    return {
        "entries": n,
        "pairs": pairs,
        "concordant": concordant,
        "discordant": discordant,
        "ties": ties,
        "tau": Fraction(concordant - discordant, pairs),
        "far-apart concordant": f_concordant,
        "far-apart discordant": f_discordant,
        "far-apart ties": f_ties,
        "far-apart tau": Fraction(f_concordant - f_discordant, pairs),
    }


def report(table: Table) -> str:
    """The folded table as a short table of counts, with the study's figure."""
    counts = census(table)
    lines = ["the UBP tables, folded"]
    for key, value in counts.items():
        lines.append(f"  {key:28} {value}")
    problems = check(table)
    lines.append("  the table holds" if not problems else "  problems: " + "; ".join(problems))
    lines.append("the study's figure")
    for key, value in measure(table).items():
        lines.append(f"  {key:32} {value}")
    return "\n".join(lines)


#: The count the study declares for the fold (``UBP_LANG_KB_STUDY`` §8): 1,086
#: entries in the combined table and 752 in the system table, none merged.
DECLARED_FOLD = 1086 + 752

#: The marks this line declares before it reads the table (D13).  Three are the
#: study's (§3); U2 is the package's own rule for the grade, and U3 is the figure
#: the study replaced when the first one could not discriminate.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("U1", "the two tables fold to 1,838 entries at 1,838 distinct addresses, nothing merged"),
    ("U2", "every grade is an exact rational in [0, 1], and the float copy is not read"),
    ("U3", "the declared equality count tells the tables apart from the shuffled count"),
    ("U4", "the grade falls as the popcount rises, and by more than the far-apart control"),
)


def marks(table: Optional[Table] = None) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, the declared statement, held)`` for each mark, read on the fold."""
    folded = table if table is not None else fold()
    counts = census(folded)
    figures = measure(folded)
    ranks = rank_agreement(folded)
    rows = [entry for entry in folded.entries if len(entry.vector) == 24]
    held = {
        "U1": (int(counts["entries"]) == DECLARED_FOLD
                and int(counts["distinct addresses"]) == DECLARED_FOLD),
        "U2": (all(Fraction(0) <= entry.grade <= Fraction(1) for entry in rows)
                and "nrci_val" not in Entry.__dataclass_fields__),
        "U3": (int(figures["grade equals popcount/24"])
                > int(figures["the same count, shuffled"])),
        "U4": Fraction(ranks["tau"]) < Fraction(ranks["far-apart tau"]),
    }
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(table: Optional[Table] = None) -> Dict[str, object]:
    """The marks, counted: how many hold, and which ones miss."""
    got = marks(table)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}
