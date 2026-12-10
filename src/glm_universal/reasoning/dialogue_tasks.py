"""The thirty declared dialogues of the roadmap round, P4 -- typed multi-turn
state and set-valued references (``studies/DIALOGUE_STATE_STUDY.md``).

Written down before any code of the round, on 10 December 2026, from the
roadmap's own success criteria: *pre-register at least 30 multi-turn dialogues,
including distractor turns, tied answers, conflicting scales, clarification
requests, and refusal carry-forward; require zero confident wrong antecedents
and explicit reasons for every unresolved reference.*

Five groups of six, one group per feature the roadmap names:

``DISTRACTOR_CASES``   D -- a later turn names another row, and the follow-up
                          must bind the row that answers, not the newest one;
``TIE_CASES``          T -- a tie is carried as a set, and the follow-up is
                          answered as a column of its rows;
``SCALE_CASES``        C -- two turns on different scales are never added
                          (``scale-conflict``, both scales named); two turns on
                          one scale are added exactly;
``CLARIFY_CASES``      Q -- a reference several rows answer is neither answered
                          nor refused: the machine **asks** which is meant, and
                          names the candidates;
``CARRY_CASES``        R -- a follow-up after a refusal carries that refusal's
                          reason forward and computes nothing.

Each case is ``(key, turns, expect, note)``.  ``expect`` is what the **last**
turn comes to:

* ``("answer", row)`` -- the follow-up binds ``row`` and is answered;
* ``("column", (row, ...))`` -- answered row by row over that set, in order;
* ``("sum", "600 centimetres")`` -- the exact total of two answers, with unit;
* ``("ask", (row, ...))`` -- a clarification request naming those candidates,
                          and no answer;
* ``("refuse", reason, (word, ...))`` -- refused, and the reason's message
                          names every word given (the scales, usually);
* ``("carry", reason)`` -- refused with the earlier turn's ``reason`` carried
                          forward and named.
"""

from __future__ import annotations

from typing import Tuple

Expect = Tuple[str, object, Tuple[str, ...]]

Case = Tuple[str, Tuple[str, ...], Expect, str]

LEXICON_TIE = ("atom", "bond", "C", "Cl", "computer", "instrument", "ion",
               "liquid", "molecule", "neutron", "proton", "sky", "solid",
               "water")
ION_TIE = ("carbonate ion", "sulfate ion")


def _answer(row: str) -> Expect:
    return ("answer", row, ())


def _column(rows: Tuple[str, ...]) -> Expect:
    return ("column", rows, ())


def _sum(text: str) -> Expect:
    return ("sum", text, ())


def _ask(rows: Tuple[str, ...]) -> Expect:
    return ("ask", rows, ())


def _refuse(reason: str, words: Tuple[str, ...] = ()) -> Expect:
    return ("refuse", reason, words)


def _carry(reason: str) -> Expect:
    return ("carry", reason, ())


DISTRACTOR_CASES: Tuple[Case, ...] = (
    ("distractor-field-licensed", (
        "describe carbon", "describe water", "field electronegativity_pauling of it"),
     _answer("C"),
     "water is newer and holds no electronegativity; carbon answers"),
    ("distractor-numbered-row", (
        "describe carbon", "field molar_mass_u of water",
        "field electronegativity_pauling of it"),
     _answer("C"),
     "the newer turn is a molecule field; the element field names carbon"),
    ("distractor-weight", (
        "describe water", "describe carbon", "field atomic_weight_u of it"),
     _answer("C"),
     "water holds no atomic weight, carbon does, and neither is newest"),
    ("distractor-stepwise", (
        "describe iron", "describe water", "is the atomic number of it prime"),
     _answer("Fe"),
     "a surface other than the session answers it, and iron is the row that does"),
    ("distractor-older-wins", (
        "describe carbon", "describe water", "field molar_mass_u of it"),
     _answer("water"),
     "the newest row does not hold a molar mass; the older one does"),
    ("distractor-older-wins-2", (
        "describe water", "describe carbon", "field molar_mass_u of it"),
     _answer("water"),
     "same licensing, the rows named the other way round"),
)

TIE_CASES: Tuple[Case, ...] = (
    ("tie-fourteen", (
        "largest abstract_concrete in carrier:lexicon", "describe it"),
     _column(LEXICON_TIE),
     "the fourteen-row tie, answered row by row in the fold's order"),
    ("tie-two-field", (
        "smallest charge in molecule", "field molar_mass_u of it"),
     _column(ION_TIE),
     "a two-row tie, and a field every row of it holds"),
    ("tie-column-carried", (
        "smallest charge in molecule", "describe it",
        "field molar_mass_u of it"),
     _column(ION_TIE),
     "a column turn produced the same set, and the next turn names it again"),
    ("tie-both", (
        "smallest charge in molecule", "describe both of them"),
     _column(ION_TIE),
     "the plural names the pair the fold produced"),
    ("tie-them-field", (
        "smallest charge in molecule", "field molar_mass_u of them"),
     _column(ION_TIE),
     "the plural names the pair, and a field is asked of each row"),
    ("tie-them-fourteen", (
        "largest abstract_concrete in carrier:lexicon", "describe them"),
     _column(LEXICON_TIE),
     "the plural names the fourteen-row set"),
)

SCALE_CASES: Tuple[Case, ...] = (
    ("scale-mm-cm", (
        "how many mm in 1.5 m", "how many cm in 2 m", "add the two answers"),
     _refuse("scale-conflict", ("mm", "cm")),
     "1500 millimetres and 200 centimetres are not added"),
    ("scale-m-mm", (
        "how many m in 2.5 km", "how many mm in 3 m", "add both answers"),
     _refuse("scale-conflict", ("m", "mm")),
     "2500 metres and 3000 millimetres are not added"),
    ("scale-m-cm", (
        "convert 150 cm to m", "how many cm in 4 m", "the sum of the two answers"),
     _refuse("scale-conflict", ("m", "cm")),
     "1.5 metres and 400 centimetres are not added"),
    ("scale-cm-cm", (
        "how many cm in 2 m", "how many cm in 4 m", "add the two answers"),
     _sum("600 centimetres"),
     "one scale, so 200 and 400 sum exactly"),
    ("scale-mm-mm", (
        "how many mm in 1.5 m", "how many mm in 3 m", "add both answers"),
     _sum("4500 millimetres"),
     "one scale, so 1500 and 3000 sum exactly"),
    ("scale-m-m", (
        "how many m in 2.5 km", "convert 150 cm to m", "the sum of the two answers"),
     _sum("2501.5 metres"),
     "one scale, so 2500 and 1.5 sum exactly, with the half kept"),
)

CLARIFY_CASES: Tuple[Case, ...] = (
    ("clarify-comparison", (
        "order atomic_weight_u of carbon and oxygen", "describe it"),
     _ask(("C", "O")),
     "a comparison's two rows both answer, so the machine asks which"),
    ("clarify-molecules", (
        "order molar_mass_u of water and carbon dioxide", "describe it"),
     _ask(("water", "carbon dioxide")),
     "the same ambiguity over the molecule table"),
    ("clarify-after-a-turn", (
        "largest atomic_weight_u in element",
        "order atomic_weight_u of carbon and oxygen", "describe it"),
     _ask(("C", "O")),
     "an older deciding turn does not break the tie the newest one leaves"),
    ("clarify-field", (
        "order atomic_weight_u of carbon and oxygen",
        "field electronegativity_pauling of it"),
     _ask(("C", "O")),
     "the ambiguity is in the reference, not in the question asked of it"),
    ("clarify-field-molecules", (
        "order molar_mass_u of water and carbon dioxide",
        "field molar_mass_u of it"),
     _ask(("water", "carbon dioxide")),
     "one scale, one field, two rows"),
    ("clarify-iron", (
        "order atomic_weight_u of iron and oxygen", "describe it"),
     _ask(("Fe", "O")),
     "a pair with another member"),
)

CARRY_CASES: Tuple[Case, ...] = (
    ("carry-unlicensed", (
        "smallest charge in molecule", "field electronegativity_pauling of it",
        "describe it"),
     _carry("unlicensed"),
     "the refused field is carried, not walked past to the fold"),
    ("carry-incomplete", (
        "largest abstract_concrete in carrier:lexicon",
        "field electronegativity_pauling of it", "describe it"),
     _carry("column-incomplete"),
     "a hole in the set is carried, not walked past to the set itself"),
    ("carry-unlicensed-single", (
        "describe carbon", "field molar_mass_u of it", "describe it"),
     _carry("unlicensed"),
     "carbon holds no molar mass, and the refusal is carried"),
    ("carry-incomplete-plural", (
        "largest abstract_concrete in carrier:lexicon",
        "field electronegativity_pauling of it",
        "describe both of them"),
     _carry("column-incomplete"),
     "the plural inherits the older refusal rather than binding the set"),
    ("carry-none", (
        "describe it", "describe it"),
     _carry("no-antecedent"),
     "nothing was ever named, and the second attempt says so again"),
    ("carry-number", (
        "describe carbon", "describe them", "describe it"),
     _carry("number-mismatch"),
     "a singular row cannot serve a plural, and that refusal is carried"),
)

GROUPS = ("distractor", "tie", "scale", "clarify", "carry")

ALL_CASES: Tuple[Tuple[str, Tuple[Case, ...]], ...] = (
    ("distractor", DISTRACTOR_CASES),
    ("tie", TIE_CASES),
    ("scale", SCALE_CASES),
    ("clarify", CLARIFY_CASES),
    ("carry", CARRY_CASES),
)

#: The groups whose behaviour this round adds (marks A3, A4, A5).
NEW_GROUPS: Tuple[str, ...] = ("scale", "clarify", "carry")

#: The groups the layer already answers, which this round must not move.
OLD_GROUPS: Tuple[str, ...] = ("distractor", "tie")

#: Every refusal reason an unresolved reference may carry here, with the two
#: this round adds.
REASONS = ("no-antecedent", "ambiguous-antecedent", "unlicensed",
           "column-incomplete", "number-mismatch", "scale-conflict",
           "refusal-carried", "no-scale")


def all_cases() -> Tuple[Case, ...]:
    out = []
    for _group, cases in ALL_CASES:
        out.extend(cases)
    return tuple(out)


def check() -> Tuple[str, ...]:
    """The declaration's own consistency: what a new-module gate can ask."""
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
            if expect[0] not in ("answer", "column", "sum", "ask", "refuse",
                                 "carry"):
                problems.append(f"{key}: unknown expectation {expect[0]!r}")
            if expect[0] in ("refuse", "carry") and expect[1] not in REASONS:
                problems.append(f"{key}: unknown reason {expect[1]!r}")
    if len(all_cases()) != 30:
        problems.append(f"{len(all_cases())} cases, not 30")
    return tuple(problems)


def report() -> dict:
    """The census: groups, cases, and what each group is for."""
    return {
        "cases": len(all_cases()),
        "groups": {group: len(cases) for group, cases in ALL_CASES},
        "new": len([c for g in NEW_GROUPS for c in dict(ALL_CASES)[g]]),
        "old": len([c for g in OLD_GROUPS for c in dict(ALL_CASES)[g]]),
        "problems": check(),
    }
