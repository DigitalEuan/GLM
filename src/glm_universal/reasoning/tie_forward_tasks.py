"""The twenty-four declared tie-forward dialogues of `BUILD_ORDER.md` item 5
(``studies/TIE_FORWARD_STUDY.md``).

Written on 15 December 2026 before any code of the round, from the roadmap's
tie-forward case: after a tie, keep a set-valued referent and route it to a
set-capable operation -- ``describe-many``, ``field-of-each`` or
``extremum-over-present`` -- without weakening ambiguity handling.

Four groups of six:

``MANY_CASES``     the set is described row by row, in the tie's order;
``EACH_CASES``     one field is read for every row: present rows keep their
                    exact value, absent rows are named, and a field no row
                    holds is refused;
``PRESENT_CASES``  one extremum over the rows that hold the field, naming
                    every winner and every omitted row, or refused when no
                    row holds the field;
``GUARD_CASES``    the ambiguity ask stays an ask, a plural set operation on
                    a single row refuses, a refusal is carried, and the old
                    tie column still answers.

Each case is ``(key, turns, expect, note)``.  The last turn's declared outcome
is one of:

* ``("many", members)`` -- every member described, in order;
* ``("each", ((row, exact), ...), absent)`` -- present cells and absent rows;
* ``("present-extremum", (end, field, exact, winners, omitted))`` -- an
  extremum over the present rows of the set;
* ``("ask", candidates)`` -- a clarification request, no answer;
* ``("refuse", reason, words)`` -- refused, the message names every word;
* ``("carry", reason)`` -- the earlier refusal is carried;
* ``("column", members)`` -- the older tie column, unchanged.
"""

from __future__ import annotations

from typing import Tuple

from .dialogue_tasks import ION_TIE, LEXICON_TIE

Expect = Tuple[str, object, Tuple[str, ...]]
Case = Tuple[str, Tuple[str, ...], Expect, str]

#: The lexicon tie's rows that hold a reading of each field, and the rest.
LEXICON_ELECTRONEG_PRESENT = ("C", "Cl")
LEXICON_ELECTRONEG_ABSENT = (
    "atom", "bond", "computer", "instrument", "ion", "liquid", "molecule",
    "neutron", "proton", "sky", "solid", "water")

LEXICON_WEIGHT_PRESENT = ("C", "Cl")
LEXICON_WEIGHT_ABSENT = LEXICON_ELECTRONEG_ABSENT

LEXICON_MOLAR_PRESENT = ("water",)
LEXICON_MOLAR_ABSENT = (
    "atom", "bond", "C", "Cl", "computer", "instrument", "ion", "liquid",
    "molecule", "neutron", "proton", "sky", "solid")

LEXICON_CHARGE_PRESENT = ("water",)
LEXICON_CHARGE_ABSENT = LEXICON_MOLAR_ABSENT


def _many(rows: Tuple[str, ...]) -> Expect:
    return ("many", tuple(rows), ())


def _each(present: Tuple[Tuple[str, str], ...],
          absent: Tuple[str, ...]) -> Expect:
    return ("each", (tuple(present), tuple(absent)), ())


def _present(end: str, field: str, exact: str, winners: Tuple[str, ...],
             omitted: Tuple[str, ...]) -> Expect:
    return ("present-extremum",
            (end, field, exact, tuple(winners), tuple(omitted)), ())


def _ask(rows: Tuple[str, ...]) -> Expect:
    return ("ask", tuple(rows), ())


def _refuse(reason: str, words: Tuple[str, ...] = ()) -> Expect:
    return ("refuse", reason, words)


def _carry(reason: str) -> Expect:
    return ("carry", reason, ())


def _column(rows: Tuple[str, ...]) -> Expect:
    return ("column", tuple(rows), ())


MANY_CASES: Tuple[Case, ...] = (
    ("many-fourteen", (
        "largest abstract_concrete in carrier:lexicon", "describe them all"),
     _many(LEXICON_TIE),
     "the fourteen-row tie, described row by row in the fold's order"),
    ("many-two", (
        "smallest charge in molecule", "describe them all"),
     _many(ION_TIE),
     "the two-row ion tie, described row by row"),
    ("many-comparison", (
        "order atomic_weight_u of carbon and oxygen", "describe them all"),
     _many(("C", "O")),
     "the two members of a comparison are a set the plural names"),
    ("many-after-ask", (
        "order atomic_weight_u of carbon and oxygen", "describe it",
        "describe them all"),
     _many(("C", "O")),
     "an ask still names the candidates, and the plural set operation takes them"),
    ("many-after-column", (
        "largest abstract_concrete in carrier:lexicon", "describe it",
        "describe them all"),
     _many(LEXICON_TIE),
     "the column turn carried the set, and the next turn names it again"),
    ("many-after-each", (
        "largest abstract_concrete in carrier:lexicon",
        "field electronegativity_pauling of each of them", "describe them all"),
     _many(LEXICON_TIE),
     "the field-of-each turn carried the set, and the next turn names it again"),
)

EACH_CASES: Tuple[Case, ...] = (
    ("each-electroneg-lexicon", (
        "largest abstract_concrete in carrier:lexicon",
        "field electronegativity_pauling of each of them"),
     _each((("C", "51/20"), ("Cl", "79/25")), LEXICON_ELECTRONEG_ABSENT),
     "two of the fourteen rows hold the field; the other twelve are named absent"),
    ("each-weight-lexicon", (
        "largest abstract_concrete in carrier:lexicon",
        "field atomic_weight_u of each of them"),
     _each((("C", "12011/1000"), ("Cl", "709/20")), LEXICON_WEIGHT_ABSENT),
     "atomic weight is on two rows of the tie and absent on twelve"),
    ("each-molar-lexicon", (
        "largest abstract_concrete in carrier:lexicon",
        "field molar_mass_u of each of them"),
     _each((("water", "3603/200"),), LEXICON_MOLAR_ABSENT),
     "only water holds a molar mass; thirteen rows are named absent"),
    ("each-charge-lexicon", (
        "largest abstract_concrete in carrier:lexicon",
        "field charge of each of them"),
     _each((("water", "0"),), LEXICON_CHARGE_ABSENT),
     "only water holds a charge; the exact zero cell is kept"),
    ("each-molar-ions", (
        "smallest charge in molecule", "field molar_mass_u of each of them"),
     _each((("carbonate ion", "7501/125"), ("sulfate ion", "48033/500")), ()),
     "both rows of the ion tie hold the field; no row is absent"),
    ("each-absent", (
        "largest abstract_concrete in carrier:lexicon",
        "field boiling_point of each of them"),
     _refuse("field-absent", ("boiling_point",)),
     "no row of the tie holds a boiling point, so the field is refused"),
)

PRESENT_CASES: Tuple[Case, ...] = (
    ("present-electroneg-largest", (
        "largest abstract_concrete in carrier:lexicon",
        "which of them has the largest electronegativity_pauling"),
     _present("largest", "electronegativity_pauling", "79/25", ("Cl",),
              LEXICON_ELECTRONEG_ABSENT),
     "Cl is the largest of the two present rows; twelve rows are left out"),
    ("present-electroneg-smallest", (
        "largest abstract_concrete in carrier:lexicon",
        "which of them has the smallest electronegativity_pauling"),
     _present("smallest", "electronegativity_pauling", "51/20", ("C",),
              LEXICON_ELECTRONEG_ABSENT),
     "C is the smallest of the two present rows; twelve rows are left out"),
    ("present-molar-lexicon", (
        "largest abstract_concrete in carrier:lexicon",
        "which of them has the largest molar_mass_u"),
     _present("largest", "molar_mass_u", "3603/200", ("water",),
              LEXICON_MOLAR_ABSENT),
     "water is the only present row; thirteen rows are named omitted"),
    ("present-molar-ions", (
        "smallest charge in molecule",
        "which of them has the smallest molar_mass_u"),
     _present("smallest", "molar_mass_u", "7501/125", ("carbonate ion",), ()),
     "carbonate ion is the smallest; no row is omitted"),
    ("present-charge-ions", (
        "smallest charge in molecule",
        "which of them has the largest charge"),
     _present("largest", "charge", "-2", ION_TIE, ()),
     "both ions tie at -2, and both are named as winners"),
    ("present-absent", (
        "largest abstract_concrete in carrier:lexicon",
        "which of them has the largest boiling_point"),
     _refuse("field-absent", ("boiling_point",)),
     "no row holds the field, so there is no present row to order"),
)

GUARD_CASES: Tuple[Case, ...] = (
    ("guard-ask", (
        "order atomic_weight_u of carbon and oxygen", "describe it"),
     _ask(("C", "O")),
     "the ambiguity ask is not weakened by the set operations"),
    ("guard-many-single", (
        "describe carbon", "describe them all"),
     _refuse("number-mismatch", ("C",)),
     "a plural set operation cannot use a single row"),
    ("guard-each-single", (
        "describe carbon", "field electronegativity_pauling of each of them"),
     _refuse("number-mismatch", ("C",)),
     "field-of-each cannot use a single row"),
    ("guard-present-single", (
        "describe carbon", "which of them has the largest electronegativity_pauling"),
     _refuse("number-mismatch", ("C",)),
     "extremum-over-present cannot use a single row"),
    ("guard-carry", (
        "largest abstract_concrete in carrier:lexicon",
        "field electronegativity_pauling of it",
        "which of them has the largest electronegativity_pauling"),
     _carry("column-incomplete"),
     "a refusal after the tie is carried instead of walked past"),
    ("guard-tie-column", (
        "largest abstract_concrete in carrier:lexicon", "describe it"),
     _column(LEXICON_TIE),
     "the older tie column still answers all fourteen rows"),
)

GROUPS = ("many", "each", "present-extremum", "guard")

ALL_CASES: Tuple[Tuple[str, Tuple[Case, ...]], ...] = (
    ("many", MANY_CASES),
    ("each", EACH_CASES),
    ("present-extremum", PRESENT_CASES),
    ("guard", GUARD_CASES),
)

#: The groups whose behaviour this round adds.
NEW_GROUPS: Tuple[str, ...] = ("many", "each", "present-extremum")

#: The guard group the new operations must not move.
GUARD_GROUP: Tuple[str, ...] = ("guard",)

REASONS = ("number-mismatch", "field-absent", "mixed-scale", "not-ordered",
           "no-antecedent", "unlicensed", "column-incomplete",
           "ambiguous-antecedent", "scale-conflict", "refusal-carried",
           "no-scale")


def all_cases() -> Tuple[Case, ...]:
    out = []
    for _group, cases in ALL_CASES:
        out.extend(cases)
    return tuple(out)


def check() -> Tuple[str, ...]:
    """The declaration's own consistency."""
    problems = []
    seen = set()
    for group, cases in ALL_CASES:
        if len(cases) != 6:
            problems.append(f"{group}: {len(cases)} cases, not 6")
        for key, turns, expect, _note in cases:
            if key in seen:
                problems.append(f"{key}: a duplicate key")
            seen.add(key)
            if not isinstance(turns, tuple) or len(turns) < 2:
                problems.append(f"{key}: fewer than two turns")
            if expect[0] not in ("many", "each", "present-extremum", "ask",
                                 "refuse", "carry", "column"):
                problems.append(f"{key}: unknown expectation {expect[0]!r}")
            if expect[0] in ("refuse", "carry") and expect[1] not in REASONS:
                problems.append(f"{key}: unknown reason {expect[1]!r}")
    if len(all_cases()) != 24:
        problems.append(f"{len(all_cases())} cases, not 24")
    return tuple(problems)


def report() -> dict:
    """The census: groups, cases, and what each group is for."""
    return {
        "cases": len(all_cases()),
        "groups": {group: len(cases) for group, cases in ALL_CASES},
        "new": len([c for g in NEW_GROUPS for c in dict(ALL_CASES)[g]]),
        "guard": len([c for g in GUARD_GROUP for c in dict(ALL_CASES)[g]]),
        "problems": check(),
    }
