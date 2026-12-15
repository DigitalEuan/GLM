"""``glm_universal.reasoning.science_facts`` -- the four facts the forty needed.

Why this exists
---------------
Four of the owner's forty school questions were refused as *one register fact
away*: water's chemical symbol, the pH of pure water, the SI unit of force, and
the particle that sets an element's atomic number.  This module is that supply,
declared as rows, and the reading that answers a question from a row.

The supply was read before it was written, and it found that two of the four
facts were **already held**:

* ``data_objects.molecules.MOLECULES`` holds ``("water", "H2O")`` -- water's
  formula is a register row the tree keeps, and the first round's "one fact
  away" was wrong about it: the fact was there and no frame read it;
* ``data_objects.semantic_lexicon`` states ``force`` ``measured_in``
  ``newton`` -- force's SI unit is a relation the tree keeps, and the refusal
  was the same fault.

So those two rows are **read**, not copied (D21): this module names the
register it reads and holds no second copy of the value.  The other two are
supplied here, with the condition the fact holds at:

* the pH of pure water is 7, at 25 degrees Celsius (answer 5 of the forty);
* the proton is the particle that sets an element's atomic number (answer 15).

Each row declares the shape it answers, so a question is read only in the four
shapes below and only when the whole question is one of them: the patterns are
anchored, and a question that names a substance the rows do not hold is
refused with the substance named -- "one register row would supply it" is a
target, not an excuse.

Everything here is a declared string or a read register value; no float is
built (D7).

*Created 11 December 2026 (the school round's second target: the four register
facts the forty asked for, supplied through intake as ``school_facts``).*
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from typing import Dict, List, Optional, Tuple

__all__ = ["Fact", "SHAPES", "FACTS", "FACTS_BY_KEY", "FactRefusal", "read",
           "answer", "census", "KEYS"]


class FactRefusal(ValueError):
    """A fact asked outside its rows, or asked at a condition it does not hold."""


@dataclass(frozen=True)
class Shape:
    """One question shape a row answers, anchored to the whole question."""

    id: str
    says: str
    pattern: str


#: The four shapes, each an anchored pattern: ``subject`` is the thing the fact
#: is about, ``condition`` the condition the question states, where it states
#: one.  Anchoring is what makes a question half read refuse: a shape that does
#: not account for every word does not match at all.
SHAPES: Tuple[Shape, ...] = (
    Shape("chemical-symbol", "chemical symbol",
          r"(?:what is|what's|give|state|tell me)\s+(?:the\s+)?"
          r"(?:chemical\s+)?(?:symbol|formula)\s+(?:for|of)\s+"
          r"(?P<subject>[a-z][a-z ]*?)\s*\??"),
    Shape("ph", "pH",
          r"(?:what is|what's)\s+(?:the\s+)?ph\s+(?:of|for)\s+"
          r"(?P<subject>[a-z][a-z ]*?)"
          r"(?:\s+at\s+(?P<condition>[0-9][a-z0-9 .]*?))?\s*\??"),
    Shape("si-unit", "SI unit",
          r"(?:what is|what's)\s+(?:the\s+)?si unit\s+(?:of|for)\s+"
          r"(?P<subject>[a-z][a-z ]*?)\s*\??"),
    Shape("atomic-number-particle", "atomic number",
          r"which\s+(?:subatomic\s+)?(?:particle|particles)\s+"
          r"(?:determines|determine|sets|set|decides|decide|fixes|fix)\s+"
          r"(?:the\s+)?(?:atomic\s+)?number"
          r"(?:\s+of\s+(?:an?|the)\s+element)?\s*\??"),
)


@dataclass(frozen=True)
class Fact:
    """One register fact: what it is about, where its value comes from, and it."""

    id: str
    shape: str
    subject: str
    value: str
    source: str
    #: ``molecule-formula`` and ``measured-in`` read a register the tree keeps;
    #: an empty reader means the value above is supplied here.
    reader: str = ""
    #: The condition the value holds at, where it has one.
    condition: str = ""
    #: One sentence: what the fact says, in words an answer can quote.
    says: str = ""


FACTS: Tuple[Fact, ...] = (
    Fact("water-symbol", "chemical-symbol", "water", "",
         "data_objects.molecules.MOLECULES holds water as H2O",
         reader="molecule-formula",
         says="the chemical symbol for water is H2O"),
    Fact("pure-water-ph", "ph", "pure water", "7",
         "supplied 11 December 2026: answer 5 of the forty, C) 7",
         condition="25 degrees celsius",
         says="the pH of pure water at 25 degrees Celsius is 7"),
    Fact("force-unit", "si-unit", "force", "",
         "data_objects.semantic_lexicon states force measured_in newton",
         reader="measured-in",
         says="the SI unit of force is the newton"),
    Fact("atomic-number-particle", "atomic-number-particle", "", "proton",
         "supplied 11 December 2026: answer 15 of the forty, C) proton",
         says="the proton is the particle that sets an element's atomic number"),
)

FACTS_BY_KEY: Dict[Tuple[str, str], Fact] = {(f.shape, f.subject): f for f in FACTS}

#: The four facts, by id, in the order they are declared.
KEYS: Tuple[str, ...] = tuple(f.id for f in FACTS)

_BY_ID: Dict[str, Fact] = {f.id: f for f in FACTS}


def _molecule_formula(name: str) -> str:
    """Water's formula, read from the molecule register (not copied here)."""
    from ..data_objects.molecules import MOLECULES
    for held, formula in MOLECULES:
        if held.lower() == name.lower():
            return formula
    raise FactRefusal(f"the molecule register holds no entry called {name!r}")


def _measured_in(subject: str) -> str:
    """The unit a quantity is measured in, read from the semantic lexicon."""
    from ..data_objects.semantic_lexicon import SEMANTIC_SAMPLE_CONCEPTS
    for concept in SEMANTIC_SAMPLE_CONCEPTS:
        if concept.subject.lower() != subject.lower():
            continue
        for predicate, obj in concept.relations:
            if predicate == "measured_in":
                return obj
        raise FactRefusal(f"the lexicon states no unit for {subject!r}; one "
                          f"relation would supply it")
    raise FactRefusal(f"the semantic lexicon holds no concept called "
                      f"{subject!r}; one row would supply it")


def value(fact: Fact) -> str:
    """The fact's value: read from the register it names, or supplied here."""
    if fact.reader == "molecule-formula":
        return _molecule_formula(fact.subject)
    if fact.reader == "measured-in":
        return _measured_in(fact.subject)
    return fact.value


def _said(fact: Fact) -> str:
    """The fact's sentence, with the value read."""
    got = value(fact)
    if fact.shape == "ph":
        return (f"the pH of {fact.subject} at "
                f"{fact.condition or 'the declared condition'} is {got}")
    if fact.shape == "si-unit":
        return f"the SI unit of {fact.subject} is the {got}"
    if fact.shape == "atomic-number-particle":
        return f"the {got} is the particle that sets an element's atomic number"
    return f"the chemical symbol for {fact.subject} is {got}"


def read(text: str) -> Optional[Tuple[str, str, str]]:
    """``(fact id, the subject read, the condition read)``, or ``None``.

    A shape that matches and a subject the rows do not hold raises
    :class:`FactRefusal` with the subject named, so a missing fact is a
    refusal with a target in it rather than a silent fall-through.
    """
    low = " ".join((text or "").lower().split())
    for shape in SHAPES:
        match = re.fullmatch(shape.pattern, low)
        if not match:
            continue
        groups = match.groupdict()
        subject = " ".join((groups.get("subject") or "").split())
        condition = " ".join((groups.get("condition") or "").split())
        fact = FACTS_BY_KEY.get((shape.id, subject))
        if fact is None:
            raise FactRefusal(
                f"the tree holds no {shape.says} for "
                f"{subject or 'that question'}; one register row would supply it")
        if fact.condition and condition and condition != fact.condition:
            raise FactRefusal(
                f"the row holds {fact.subject}'s {shape.says} at "
                f"{fact.condition}, and the question asks at {condition}")
        return fact.id, subject, condition
    return None


def answer(fact_id: str, subject: str = "", condition: str = "") -> Tuple[str, str]:
    """The value and the sentence of one fact, or :class:`FactRefusal`."""
    fact = _BY_ID.get(fact_id)
    if fact is None:                                   # pragma: no cover
        raise FactRefusal(f"no fact is declared as {fact_id!r}")
    if fact.condition and condition and condition != fact.condition:
        raise FactRefusal(
            f"the row holds {fact.subject}'s fact at {fact.condition}, and the "
            f"question asks at {condition}")
    got = value(fact)
    return got, f"{_said(fact)} [declared fact: {fact.source}]"


def census() -> List[dict]:
    """Every row: what it says, where its value comes from, and the value."""
    return [{"id": f.id, "shape": f.shape, "subject": f.subject,
             "value": f.value, "source": f.source, "reader": f.reader,
             "condition": f.condition, "says": f.says} for f in FACTS]
