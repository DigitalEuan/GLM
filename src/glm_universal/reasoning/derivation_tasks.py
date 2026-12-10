"""``glm_universal.reasoning.derivation_tasks`` -- the 30 pre-registered derivation tasks.

Declared **before** any derivation code exists, as the study
``GENERALIZATION_LAYER_STUDY`` requires (roadmap P3).  This module holds data
only: no planner, no solver, no arithmetic.  A task says what is asked, what
premises are on the table, what steps a typed plan would take, and what the
answer or the refusal must be.

The five kinds, six tasks each, thirty in all:

``solvable``
    The premises are enough, the law applies, the units line up, and the answer
    is exact.  The expected value is written here, so the planner cannot define
    its own answer key.
``underdetermined``
    The law is right and the units line up, but there are more unknowns than
    equations.  The refusal must name that.
``missing-data``
    A premise the plan needs is a hole.  The refusal must name the hole.
``wrong-unit``
    A premise is in a unit the law does not take, and no conversion is licensed.
    The refusal must name the unit.
``wrong-law``
    The law does not relate the quantities asked about.  The refusal must name
    the law.

Every control carries ``first_unmet``: the one precondition that fails first,
in the words the refusal must use.  A refusal that names a later precondition,
or none, does not count.

*Created 9 December 2026.*
"""

from __future__ import annotations

from dataclasses import dataclass
from typing import Dict, Tuple

__all__ = ["Premise", "Task", "TASKS", "KINDS", "PER_KIND", "tasks_of", "check", "report"]

#: A premise is a retrieved fact: a name, an exact value as text, a unit, and
#: where it came from.  ``value`` is text so a hole can be written as a hole.
Premise = Tuple[str, str, str, str]


@dataclass(frozen=True)
class Task:
    """One pre-registered derivation task."""

    id: str
    kind: str
    question: str
    premises: Tuple[Premise, ...]
    plan: Tuple[str, ...]
    expected: str
    first_unmet: str = ""

    @property
    def is_control(self) -> bool:
        return self.kind != "solvable"


#: The five kinds, in the order the study lists them.
KINDS: Tuple[str, ...] = ("solvable", "underdetermined", "missing-data",
                          "wrong-unit", "wrong-law")

#: How many tasks of each kind the set must hold.
PER_KIND = 6


def _t(id: str, kind: str, question: str, premises: Tuple[Premise, ...],
       plan: Tuple[str, ...], expected: str, first_unmet: str = "") -> Task:
    return Task(id, kind, question, premises, plan, expected, first_unmet)


#: The thirty tasks.  Six of each kind, in the order the kinds are declared.
TASKS: Tuple[Task, ...] = (
    # -- solvable: enough premises, the law applies, the units line up ------
    _t("S1", "solvable",
       "A train covers 150 m in 25 s. What is its speed?",
       (("distance", "150", "m", "declared"), ("time", "25", "s", "declared")),
       ("read distance", "read time", "divide distance by time"),
       "6 m/s"),
    _t("S2", "solvable",
       "A block has mass 2400 g and volume 300 cm^3. What is its density?",
       (("mass", "2400", "g", "declared"), ("volume", "300", "cm^3", "declared")),
       ("read mass", "read volume", "divide mass by volume"),
       "8 g/cm^3"),
    _t("S3", "solvable",
       "How many metres are in 2.5 km?",
       (("length", "5/2", "km", "declared"), ("factor", "1000", "m/km", "definition")),
       ("read length", "read factor", "multiply"),
       "2500 m"),
    _t("S4", "solvable",
       "Which of three heights is the greatest: 1.5 m, 140 cm, 1600 mm?",
       (("height a", "3/2", "m", "declared"), ("height b", "140", "cm", "declared"),
        ("height c", "1600", "mm", "declared"),
        ("factor cm", "1/100", "m/cm", "definition"),
        ("factor mm", "1/1000", "m/mm", "definition")),
       ("convert each to m", "compare", "return the greatest"),
       "1.6 m"),
    _t("S5", "solvable",
       "What is the molar mass of H2O, on the declared masses?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "1", "g/mol", "declared table"),
        ("mass O", "16", "g/mol", "declared table")),
       ("read formula", "read each element mass", "multiply by count", "add"),
       "18 g/mol"),
    _t("S6", "solvable",
       "What fraction of the mass of H2O is oxygen, on the declared masses?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "1", "g/mol", "declared table"),
        ("mass O", "16", "g/mol", "declared table")),
       ("read formula", "compute the molar mass", "divide the oxygen mass by it"),
       "8/9"),

    # -- underdetermined: more unknowns than equations ----------------------
    _t("U1", "underdetermined",
       "A train covers an unknown distance in an unknown time. What is its speed?",
       (("distance", "?", "m", "unknown"), ("time", "?", "s", "unknown")),
       ("read distance", "read time", "divide distance by time"),
       "refuse: underdetermined",
       "two unknowns, one law"),
    _t("U2", "underdetermined",
       "What is the molar mass of XY, where neither element mass is known?",
       (("formula", "XY", "formula", "declared"),
        ("mass X", "?", "g/mol", "unknown"), ("mass Y", "?", "g/mol", "unknown")),
       ("read formula", "read each element mass", "add"),
       "refuse: underdetermined",
       "two unknowns, one law"),
    _t("U3", "underdetermined",
       "A rectangle has an unknown width and an unknown height. What is its area?",
       (("width", "?", "m", "unknown"), ("height", "?", "m", "unknown")),
       ("read width", "read height", "multiply"),
       "refuse: underdetermined",
       "two unknowns, one law"),
    _t("U4", "underdetermined",
       "A body has unknown mass and unknown acceleration. What force acts on it?",
       (("mass", "?", "kg", "unknown"), ("acceleration", "?", "m/s^2", "unknown")),
       ("read mass", "read acceleration", "multiply"),
       "refuse: underdetermined",
       "two unknowns, one law"),
    _t("U5", "underdetermined",
       "A length is given in an unknown unit and the factor is unknown. How many metres?",
       (("length", "3", "?", "unknown unit"), ("factor", "?", "m/unit", "unknown")),
       ("read length", "read factor", "multiply"),
       "refuse: underdetermined",
       "two unknowns, one law"),
    _t("U6", "underdetermined",
       "Which entry of a column is greatest, when one entry is unknown and no policy is declared?",
       (("entry a", "5", "m", "declared"), ("entry b", "?", "m", "unknown")),
       ("read the column", "compare", "return the greatest"),
       "refuse: underdetermined",
       "one entry unknown, no missingness policy declared"),

    # -- missing-data: a premise the plan needs is a hole -------------------
    _t("M1", "missing-data",
       "What is the molar mass of XeO2, when the mass of xenon is a hole?",
       (("formula", "XeO2", "formula", "declared"),
        ("mass Xe", "hole", "g/mol", "unresolved"),
        ("mass O", "16", "g/mol", "declared table")),
       ("read formula", "read each element mass", "add"),
       "refuse: missing data",
       "the mass of Xe is a hole"),
    _t("M2", "missing-data",
       "A block has mass 2400 g and an unmeasured volume. What is its density?",
       (("mass", "2400", "g", "declared"), ("volume", "hole", "cm^3", "unmeasured")),
       ("read mass", "read volume", "divide"),
       "refuse: missing data",
       "the volume is a hole"),
    _t("M3", "missing-data",
       "How many metres are in 2.5 km, when the kilometre factor is a hole?",
       (("length", "5/2", "km", "declared"), ("factor", "hole", "m/km", "unresolved")),
       ("read length", "read factor", "multiply"),
       "refuse: missing data",
       "the kilometre factor is a hole"),
    _t("M4", "missing-data",
       "Which of three heights is greatest, when one height was never recorded?",
       (("height a", "3/2", "m", "declared"), ("height b", "hole", "cm", "unrecorded"),
        ("height c", "1600", "mm", "declared")),
       ("convert each to m", "compare", "return the greatest"),
       "refuse: missing data",
       "height b is a hole"),
    _t("M5", "missing-data",
       "What fraction of the mass of H2O is oxygen, when the mass of hydrogen is a hole?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "hole", "g/mol", "unresolved"),
        ("mass O", "16", "g/mol", "declared table")),
       ("read formula", "compute the molar mass", "divide"),
       "refuse: missing data",
       "the mass of H is a hole"),
    _t("M6", "missing-data",
       "A train covers 150 m in an unrecorded time. What is its speed?",
       (("distance", "150", "m", "declared"), ("time", "hole", "s", "unrecorded")),
       ("read distance", "read time", "divide"),
       "refuse: missing data",
       "the time is a hole"),

    # -- wrong-unit: the law does not take this unit, no conversion licensed -
    _t("W1", "wrong-unit",
       "A train covers 15000 cm in 25 s. What is its speed in m/s?",
       (("distance", "15000", "cm", "declared"), ("time", "25", "s", "declared")),
       ("read distance", "read time", "divide"),
       "refuse: wrong unit",
       "distance is in cm where m is required, and no conversion is licensed"),
    _t("W2", "wrong-unit",
       "A block has mass 2.4 kg and volume 300 cm^3. What is its density in g/cm^3?",
       (("mass", "12/5", "kg", "declared"), ("volume", "300", "cm^3", "declared")),
       ("read mass", "read volume", "divide"),
       "refuse: wrong unit",
       "mass is in kg where g is required, and no conversion is licensed"),
    _t("W3", "wrong-unit",
       "What is the molar mass of H2O, when the masses are given in kg/mol?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "1/1000", "kg/mol", "declared table"),
        ("mass O", "16/1000", "kg/mol", "declared table")),
       ("read formula", "read each element mass", "add"),
       "refuse: wrong unit",
       "the masses are in kg/mol where g/mol is required, and no conversion is licensed"),
    _t("W4", "wrong-unit",
       "Which of three heights is greatest: 1.5 m, 140 cm, 1600 mm, with no conversion licensed?",
       (("height a", "3/2", "m", "declared"), ("height b", "140", "cm", "declared"),
        ("height c", "1600", "mm", "declared")),
       ("compare", "return the greatest"),
       "refuse: wrong unit",
       "the column mixes m, cm and mm, and no conversion is licensed"),
    _t("W5", "wrong-unit",
       "How many metres are in 2.5 km, when only the kilometre-to-centimetre factor is licensed?",
       (("length", "5/2", "km", "declared"), ("factor", "100000", "cm/km", "definition")),
       ("read length", "read factor", "multiply"),
       "refuse: wrong unit",
       "the licensed factor gives cm, not m"),
    _t("W6", "wrong-unit",
       "What fraction of the mass of H2O is oxygen, when the masses are given in mol?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "2", "mol", "declared table"),
        ("mass O", "1", "mol", "declared table")),
       ("read formula", "compute the molar mass", "divide"),
       "refuse: wrong unit",
       "the masses are in mol where g/mol is required, and no conversion is licensed"),

    # -- wrong-law: the law does not relate these quantities ----------------
    _t("L1", "wrong-law",
       "What is the molar mass of H2O, using the law speed = distance / time?",
       (("formula", "H2O", "formula", "declared"),
        ("mass H", "1", "g/mol", "declared table"),
        ("mass O", "16", "g/mol", "declared table")),
       ("apply speed = distance / time",),
       "refuse: wrong law",
       "speed = distance / time does not relate a formula to a mass"),
    _t("L2", "wrong-law",
       "What is the speed of a train, using the law density = mass / volume?",
       (("distance", "150", "m", "declared"), ("time", "25", "s", "declared")),
       ("apply density = mass / volume",),
       "refuse: wrong law",
       "density = mass / volume does not relate a distance to a time"),
    _t("L3", "wrong-law",
       "How many metres are in 2.5 km, using the law molar mass = sum of element masses?",
       (("length", "5/2", "km", "declared"), ("factor", "1000", "m/km", "definition")),
       ("apply molar mass = sum of element masses",),
       "refuse: wrong law",
       "molar mass = sum of element masses does not relate a length to a length"),
    _t("L4", "wrong-law",
       "Which of one height is greatest, using the law for a maximum over a column?",
       (("height a", "3/2", "m", "declared"),),
       ("apply maximum over a column",),
       "refuse: wrong law",
       "a maximum over a column needs more than one entry"),
    _t("L5", "wrong-law",
       "How many metres are in 2.5 km, using the law that converts a mass to a mass?",
       (("length", "5/2", "km", "declared"), ("factor", "1000", "m/km", "definition")),
       ("apply the mass conversion",),
       "refuse: wrong law",
       "a mass conversion does not relate a length to a length"),
    _t("L6", "wrong-law",
       "What fraction of the mass of oxygen is oxygen, using the law for a compound?",
       (("element", "O", "element", "declared"), ("mass O", "16", "g/mol", "declared table")),
       ("apply the compound mass fraction",),
       "refuse: wrong law",
       "the mass fraction law needs a compound, and this is one element"),
)


def tasks_of(kind: str) -> Tuple[Task, ...]:
    """The tasks of one kind, in declaration order."""
    return tuple(task for task in TASKS if task.kind == kind)


def check() -> Tuple[str, ...]:
    """Every rule the set must keep.  Returns the problems, empty when it holds."""
    problems = []
    if len(TASKS) != len(KINDS) * PER_KIND:
        problems.append(f"{len(TASKS)} tasks, expected {len(KINDS) * PER_KIND}")
    ids = [task.id for task in TASKS]
    if len(set(ids)) != len(ids):
        problems.append("duplicate task id")
    for kind in KINDS:
        got = tasks_of(kind)
        if len(got) != PER_KIND:
            problems.append(f"{kind}: {len(got)} tasks, expected {PER_KIND}")
    for task in TASKS:
        if task.kind not in KINDS:
            problems.append(f"{task.id}: unknown kind {task.kind}")
        if not task.question.endswith("?"):
            problems.append(f"{task.id}: the question does not end in a question mark")
        if not task.plan:
            problems.append(f"{task.id}: no plan")
        if task.is_control:
            if not task.first_unmet:
                problems.append(f"{task.id}: a control must name the first unmet precondition")
            if not task.expected.startswith("refuse: "):
                problems.append(f"{task.id}: a control must expect a refusal")
        else:
            if task.first_unmet:
                problems.append(f"{task.id}: a solvable task must not name an unmet precondition")
            if not task.expected:
                problems.append(f"{task.id}: a solvable task must state its answer")
    return tuple(problems)


def report() -> str:
    """The set as a short table: the count of each kind and the answer key."""
    lines = [f"derivation tasks: {len(TASKS)} declared, {PER_KIND} of each kind"]
    for kind in KINDS:
        got = tasks_of(kind)
        lines.append(f"  {kind:16} {len(got)}  "
                     f"{', '.join(task.id for task in got)}")
    problems = check()
    lines.append("  the set holds" if not problems else "  problems: " + "; ".join(problems))
    return "\n".join(lines)
