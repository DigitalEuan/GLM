"""``glm_universal.reasoning.register_files`` -- the session's registers as
GLM-BAT files (Phase 153).

*Created 31 October 2026.*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation; rebuilt from studies/CARRIED_READ_STUDY.md
(§0, §1, §5, marks R1 and R2), MASTER_PLAN.md (Phase 153) and
RequestProject/GLM/CarriedRead.lean.*

*Last altered 6 December 2026 (the machine-reading round's L1:
:func:`membership_line`, :func:`membership`, :func:`memberships` and
:func:`membership_sets` -- one line, ``@<set>.<row>=member;``, saying which set
a row belongs to, read out of the same file as the entries, so a register file
that carries no membership line reads as no memberships rather than as a
failure; then L2: :data:`SLICE` and :data:`SETS` -- the declared slice of the
supplied radix grid, 576 cells of which 251 are exact -- with
:func:`slice_rows`, :func:`slice_terminates`, :func:`membership_file` and
:func:`read_membership`, which reads a whole set or refuses with one of the
three named reasons).*

Every declared **register** table of the field surface -- the ``element``
and ``molecule`` source tables, the ITS-90 fixed points, and the carrier
attributes of the session's default domains -- is written as
``reg/<table>.txt`` (a ``:`` in a table name written ``_``), one line
``@<row>.<field>=<value>;`` per scalar entry whose key and value avoid the
delimiters ``@ = ;`` and GLM-BAT's special characters ``< > | & % " ^``.
The ``lean``, ``python`` and ``function`` tables are not registers and are
not written.

The element table is written from the frozen snapshot
(``data_objects/_data/elements_118.json``) by this module's own reader
(:func:`snapshot_element_rows`), not from the loaded register, and compared
with the loaded register entry for entry (mark R1).

``FIND "@k=v;"`` finds a line exactly when the register holds ``(k, v)``
(``GLM.CarriedRead.find_iff_mem``), and with unique keys exactly when ``v``
is the register's value at ``k`` (``find_iff_eq``) -- which is why R1 checks
that the keys are unique.

Exactness
---------
Integers, :class:`fractions.Fraction` and strings only.
"""

from __future__ import annotations

import json
import re
from fractions import Fraction
from math import gcd
from pathlib import Path
from typing import (Callable, Dict, FrozenSet, List, Mapping, Optional,
                    Sequence, Tuple)

__all__ = [
    "REGISTER_KINDS", "NOT_REGISTERS", "MEMBERSHIP_VALUE", "table_path",
    "value_text", "key_ok", "entry_line", "membership_line", "membership",
    "memberships", "membership_sets", "membership_file", "read_membership",
    "SLICE", "SETS", "PRESENT_FIELD", "UNKNOWN_SET", "ROW_NOT_IN_SET",
    "EMPTY_SET", "slice_universe", "element_universe", "element_present_rows",
    "reduced_denominator", "base_ten_exact", "slice_cell", "slice_rows",
    "slice_terminates", "snapshot_element_rows", "snapshot_agreement",
    "register_tables", "register_files", "table_entries",
]

#: The field-surface kinds that are registers.
REGISTER_KINDS: Tuple[str, ...] = ("source", "carrier")

#: The declared tables that are not registers (never given to the machine).
NOT_REGISTERS: Tuple[str, ...] = ("lean", "python", "function")

_SPECIAL = set('<>|&%"^@=;')

_SNAPSHOT = Path(__file__).resolve().parent.parent / "data_objects" / \
    "_data" / "elements_118.json"

_cache: Dict[Tuple[str, ...], Dict[str, object]] = {}
_default: Dict[None, Dict[str, object]] = {}


def table_path(table: str) -> str:
    """The machine file of a register table."""
    return "reg/" + table.replace(":", "_") + ".txt"


def key_ok(text: str) -> bool:
    """A row or field name a register line can carry."""
    return bool(text) and text == text.strip() and not (set(text) & _SPECIAL)


def value_text(value: object) -> Optional[str]:
    """The text of a scalar value as a register line writes it (a number
    ``n`` or ``n/d``, a string as it is), or ``None`` for a value that is
    not sayable (a tuple, a mapping, a missing value, a special
    character)."""
    if value is None:
        return None
    if isinstance(value, bool):
        return str(value)
    if isinstance(value, int):
        return str(value)
    if isinstance(value, Fraction):
        return str(value.numerator) if value.denominator == 1 else \
            f"{value.numerator}/{value.denominator}"
    if isinstance(value, str):
        return value if key_ok(value) else None
    return None


def entry_line(row: str, field: str, value: object) -> Optional[str]:
    """``@row.field=value;`` or ``None`` when not sayable."""
    v = value_text(value)
    if v is None or not key_ok(str(row)) or not key_ok(str(field)):
        return None
    return f"@{row}.{field}={v};"


# ---------------------------------------------------------------------------
# membership -- which rows belong to a declared set (the machine-reading round)
# ---------------------------------------------------------------------------

#: The value a membership line carries.  A line says one thing only: this row
#: belongs to this set.  It is not a field of a row and it carries no number.
MEMBERSHIP_VALUE: str = "member"


def membership_line(set_name: str, row: str) -> Optional[str]:
    """``@<set>.<row>=member;`` or ``None`` when a name is not sayable.

    The shape ``FOLD_MACHINE_STUDY.md`` §7.4 asks for.  It is a register line
    in the tree's own grammar -- ``@`` a key, ``=`` a value, ``;`` the end --
    so a set reads inside the same file an entry line does, and a reader that
    knows entries does not mistake one for the other: a set name is not a row
    of a register, and ``member`` is not a value any register holds.
    """
    if not key_ok(str(set_name)) or not key_ok(str(row)):
        return None
    return f"@{set_name}.{row}={MEMBERSHIP_VALUE};"


def membership(line: str) -> Optional[Tuple[str, str]]:
    """``(set, row)`` a membership line declares, ``None`` for any other line."""
    text = str(line).strip()
    if not text.startswith("@") or not text.endswith(";") or "=" not in text:
        return None
    head, _, value = text[1:-1].partition("=")
    if value != MEMBERSHIP_VALUE or "." not in head:
        return None
    set_name, _, row = head.partition(".")
    if not key_ok(set_name) or not key_ok(row) or "." in row:
        return None
    return set_name, row


def memberships(lines: Sequence[str], set_name: str) -> Tuple[str, ...]:
    """The rows a file declares as members of one set, in file order.

    Lines of any other kind are skipped rather than refused, which is what
    lets one membership line be read inside a register file of entry lines.
    """
    out: List[str] = []
    for line in lines:
        got = membership(line)
        if got is not None and got[0] == set_name and got[1] not in out:
            out.append(got[1])
    return tuple(out)


#: The slice of the supplied radix grid this round reads: numerators and
#: denominators ``1..24`` of the item's ``256 x 256`` grid
#: (``source_material/ToDo/exact_arithmetic_study/radix_grid_pure_int/``, k = 12).
#: Declared here rather than absorbed: the item is supplied material at *Lean
#: written* in the intake ledger, so the tree enumerates the slice by its own
#: rule and the item stays where it is (D22), byte as supplied.
SLICE: Tuple[int, int] = (24, 24)

#: The field whose presence declares the element set below.
PRESENT_FIELD: str = "electronegativity_pauling"


def slice_universe() -> FrozenSet[str]:
    """Every cell of the declared slice: the rows ``radix_exact`` may name."""
    return frozenset(f"{n}/{d}" for n in range(1, SLICE[0] + 1)
                     for d in range(1, SLICE[1] + 1))


def element_universe() -> FrozenSet[str]:
    """Every symbol of the element register: the rows a set over it may name."""
    return frozenset(snapshot_element_rows())


def element_present_rows() -> Tuple[str, ...]:
    """The element rows that record :data:`PRESENT_FIELD`."""
    rows = snapshot_element_rows()
    return tuple(symbol for symbol, row in rows.items()
                 if row.get(PRESENT_FIELD) is not None)




#: The named reasons a membership reading refuses, one per case of §2.
UNKNOWN_SET: str = "unknown-set"
ROW_NOT_IN_SET: str = "row-not-in-set"
EMPTY_SET: str = "empty-set"


def reduced_denominator(n: int, d: int) -> int:
    """``d / gcd(n, d)`` -- the denominator of ``n/d`` in lowest terms."""
    if d <= 0:
        raise ValueError("a denominator must be positive")
    return int(d) // gcd(int(n), int(d))


def base_ten_exact(n: int, d: int) -> bool:
    """Whether ``n/d`` is written exactly in base 10: its reduced denominator
    has no prime factor other than 2 and 5."""
    rest = reduced_denominator(n, d)
    while rest % 2 == 0:
        rest //= 2
    while rest % 5 == 0:
        rest //= 5
    return rest == 1


def slice_cell(n: int, d: int) -> Optional[str]:
    """The row name of a cell of the declared slice, ``None`` outside it."""
    if not (1 <= int(n) <= SLICE[0]) or not (1 <= int(d) <= SLICE[1]):
        return None
    return f"{int(n)}/{int(d)}"


def slice_rows(n_max: int = SLICE[0],
               d_max: int = SLICE[1]) -> Tuple[str, ...]:
    """The slice's exact cells, by the factor rule, in row order.

    The tree's own enumeration of ``radix_exact``: nothing is read from the
    supplied grid, and the slice is the declared one unless a caller says
    otherwise.
    """
    out: List[str] = []
    for n in range(1, n_max + 1):
        for d in range(1, d_max + 1):
            if base_ten_exact(n, d):
                out.append(f"{n}/{d}")
    return tuple(out)


def slice_terminates(n: int, d: int, places: int = 12) -> bool:
    """Whether long division of ``n/d`` reaches remainder 0 within ``places``
    digits -- the second route to the same set, written as the grid writes it."""
    r = int(n) % int(d)
    for _ in range(places):
        if r == 0:
            return True
        r = (r * 10) % int(d)
    return r == 0


#: The sets the machine declares: each with the rule it is read by, the
#: universe of rows it may name, and the rows the rule finds.  A set carries
#: its **own** universe -- validating an element set against the radix slice
#: would refuse every member it has -- and a set is declared or it is not.
SETS: Mapping[str, Tuple[str, Callable[[], FrozenSet[str]],
                          Callable[[], Tuple[str, ...]]]] = {
    "radix_exact": (
        "the n/d of the declared slice whose reduced denominator is 2^a 5^b, "
        "the cells base 10 resolves exactly",
        slice_universe, slice_rows),
    "electronegativity_present": (
        "the rows of the element register that record " + PRESENT_FIELD,
        element_universe, element_present_rows),
}


def membership_file(set_name: str, rows: Sequence[str]) -> Tuple[str, ...]:
    """The lines declaring ``rows`` members of ``set_name``."""
    return tuple(line for line in (membership_line(set_name, row)
                                   for row in rows) if line)


def read_membership(lines: Sequence[str],
                    set_name: str) -> Dict[str, object]:
    """Read one set's members out of a file, or refuse with a named reason.

    The three refusals of ``studies/MACHINE_READING_STUDY.md`` §2, each named:
    a set the machine does not declare (:data:`UNKNOWN_SET`), a row that is not
    a row of that set's declared universe (:data:`ROW_NOT_IN_SET`), and a set
    with no line at all (:data:`EMPTY_SET`).  A row of the universe that is not
    declared a member is simply not a member -- that is an answer, not a
    refusal.
    """
    if set_name not in SETS:
        return {"set": set_name, "members": (), "refusal": UNKNOWN_SET,
                "declared": False, "lines": 0}
    known = SETS[set_name][1]()
    found = memberships(lines, set_name)
    if not found:
        return {"set": set_name, "members": (), "refusal": EMPTY_SET,
                "declared": True, "lines": 0}
    outside = [row for row in found if row not in known]
    if outside:
        return {"set": set_name, "members": (), "refusal": ROW_NOT_IN_SET,
                "declared": True, "lines": len(found), "outside": outside}
    return {"set": set_name, "members": found, "refusal": None,
            "declared": True, "lines": len(found)}


def membership_sets(lines: Sequence[str]) -> Dict[str, Tuple[str, ...]]:
    """Every set a file declares, each with its members in file order."""
    out: Dict[str, List[str]] = {}
    for line in lines:
        got = membership(line)
        if got is None:
            continue
        out.setdefault(got[0], [])
        if got[1] not in out[got[0]]:
            out[got[0]].append(got[1])
    return {name: tuple(rows) for name, rows in out.items()}


# ---------------------------------------------------------------------------
# the element snapshot, read by this module itself
# ---------------------------------------------------------------------------

_FRACTION = re.compile(r"^-?\d+/\d+$")


def snapshot_element_rows() -> Dict[str, Dict[str, object]]:
    """The element table read straight from the frozen snapshot: one row per
    symbol, every field of the register's ``Element`` record, a ``p/q``
    string read as an exact fraction and an integer kept as an integer."""
    from dataclasses import fields as dc_fields
    from ..data_objects.elements import Element
    names = [f.name for f in dc_fields(Element)]
    raw = json.loads(_SNAPSHOT.read_text(encoding="utf-8"))
    out: Dict[str, Dict[str, object]] = {}
    for rec in raw["elements"]:
        row: Dict[str, object] = {}
        for name in names:
            v = rec.get(name)
            if isinstance(v, str) and _FRACTION.match(v):
                v = Fraction(v)
            row[name] = v
        out[str(rec["symbol"])] = row
    return out


def snapshot_agreement(surface) -> Dict[str, object]:
    """The snapshot reading against the loaded element register, entry for
    entry over the scalar entries either side holds."""
    snap = snapshot_element_rows()
    loaded = surface.table_by_name("element").rows()
    pairs = agree = 0
    differ: List[str] = []
    for row in sorted(set(snap) | set(loaded)):
        a, b = snap.get(row, {}), loaded.get(row, {})
        for f in sorted(set(a) | set(b)):
            va, vb = value_text(a.get(f)), value_text(b.get(f))
            if va is None and vb is None:
                continue
            pairs += 1
            if va == vb:
                agree += 1
            else:
                differ.append(f"{row}.{f}")
    return {"pairs": pairs, "agree": agree, "differ": differ[:20]}


# ---------------------------------------------------------------------------
# the files
# ---------------------------------------------------------------------------

def register_tables(surface) -> List[object]:
    """The surface's register tables, in its priority order."""
    return [t for t in surface.tables()
            if t.kind in REGISTER_KINDS and t.name not in NOT_REGISTERS]


def table_entries(rows: Mapping[str, Mapping[str, object]]
                  ) -> Tuple[List[str], int, int]:
    """``(lines, left out, duplicated keys)`` of one table.  A field the row
    leaves empty (``None``) is no entry at all and is not counted as left
    out; *left out* counts the entries held but not sayable (a tuple, a
    special character).  A mapping field is written one level down, each
    coordinate as a dotted field (``primitives.abstract_concrete``), so a
    reading inside a mapping field can be verified by ``FIND`` like a direct
    field."""
    lines: List[str] = []
    keys: Dict[str, int] = {}
    left = 0

    def put(row: str, field: str, value: object) -> None:
        nonlocal left
        line = entry_line(row, field, value)
        if line is None:
            left += 1
            return
        key = line.split("=", 1)[0]
        keys[key] = keys.get(key, 0) + 1
        lines.append(line)

    for row in rows:
        for f, v in rows[row].items():
            if v is None:
                continue
            if isinstance(v, Mapping):
                for k in sorted(v, key=str):
                    inner = v[k]
                    if isinstance(inner, str) and \
                            re.fullmatch(r"-?\d+/\d+", inner):
                        inner = Fraction(inner)
                    put(str(row), f"{f}.{k}", inner)
                continue
            put(str(row), str(f), v)
    dup = sum(1 for n in keys.values() if n > 1)
    return lines, left, dup


def register_files(session=None) -> Dict[str, object]:
    """Every register table as a machine file: ``{"files": {path: lines},
    "tables": [{"table", "path", "entries", "left_out", "duplicated"}],
    "snapshot": ...}``.  Cached by the session's domains."""
    if session is None:
        if None in _default:
            return _default[None]
        from ..runtime.session import GeometricSession
        session = GeometricSession()
        _default[None] = register_files(session)
        return _default[None]
    surface = session.field_surface
    key = tuple(sorted(getattr(session, "_domains", ()) or ()))
    if key in _cache:
        return _cache[key]
    files: Dict[str, Tuple[str, ...]] = {}
    tables: List[Dict[str, object]] = []
    for t in register_tables(surface):
        rows = snapshot_element_rows() if t.name == "element" else t.rows()
        lines, left, dup = table_entries(rows)
        path = table_path(t.name)
        files[path] = tuple(lines)
        tables.append({"table": t.name, "path": path, "entries": len(lines),
                       "left_out": left, "duplicated": dup})
    out = {"files": files, "tables": tables,
           "snapshot": snapshot_agreement(surface)}
    _cache[key] = out
    return out
