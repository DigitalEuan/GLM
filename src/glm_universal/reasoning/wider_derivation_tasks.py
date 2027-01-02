"""``glm_universal.reasoning.wider_derivation_tasks`` -- the wider held-out
exact derivation benchmark, declared before the run.

*Created 2 January 2027 (Phase 613 measurement of `WIDER_DERIVATION_STUDY`,
from the pre-registered design in studies/WIDER_DERIVATION_STUDY.md).*

This module holds data only: no planner, no solver.  It builds the benchmark
the study declared before any run:

* 41 solvable base tasks, one per declared wider law beyond the six laws of
  the fixed 30 tasks (`speed`, `density`, `conversion`, `maximum`,
  `molar mass`, `fraction`), in the planner's own `LAWS` order;
* 41 paired controls: laws 1-10 underdetermined, 11-20 missing-data,
  21-30 wrong-unit and 31-41 wrong-law;
* 82 base tasks, two paraphrases per base task (164), one irrelevant-given
  variant per base task (82) and one contradictory-given variant per solvable
  task (41): 369 rows in all.

Every solvable answer key is written here, exact, before any run.  The fixed
planner, the fixed 30-task key and `derive_tasks` are read, never edited.
"""
from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "Premise", "WiderTask", "WIDER_LAWS", "EXCLUDED_LAWS", "LAW_KINDS",
    "CONTROL_KIND", "WRONG_UNITS", "REQUIRED", "PLAN", "BASE_TASKS", "TASKS",
    "OLD_VALUES", "tasks_of", "check", "report",
]

Premise = Tuple[str, str, str, str]

#: The 41 wider laws, in the planner's `LAWS` order.
WIDER_LAWS: Tuple[str, ...] = (
    "amount", "efficiency", "mechanical advantage", "spring constant",
    "extension", "flow rate", "heat", "latent heat", "temperature change",
    "heat capacity", "specific heat", "efficiency ceiling", "area", "height",
    "width", "perimeter", "force", "pressure", "work", "distance", "power",
    "time", "momentum", "velocity", "kinetic energy", "potential energy",
    "elastic energy", "impulse", "acceleration", "charge", "voltage",
    "energy", "frequency", "period", "wavelength", "resistance", "current",
    "weight", "gravity", "mass", "volume",
)

#: The law names outside this benchmark: the six fixed-task laws, the ten
#: specialized program laws, and `mass conversion` (a wrong-law law only).
EXCLUDED_LAWS: Tuple[str, ...] = (
    "speed", "density", "conversion", "maximum", "molar mass", "fraction",
    "prefix code", "unique decodability", "maximum entropy",
    "eigenvalue problem", "transmission", "fft", "rate distortion",
    "rate posterior", "information inequality", "squared distance",
    "mass conversion",
)

#: Paired control kind by law index (1-based).
CONTROL_KIND: Dict[int, str] = {
    **{i: "underdetermined" for i in range(1, 11)},
    **{i: "missing-data" for i in range(11, 21)},
    **{i: "wrong-unit" for i in range(21, 31)},
    **{i: "wrong-law" for i in range(31, 42)},
}

#: The four laws' paired control kinds in declaration order.
LAW_KINDS: Tuple[str, ...] = ("underdetermined", "missing-data", "wrong-unit",
                              "wrong-law")

#: The required premise names, in the order the law takes them and the
#: planner's unit check reads them.
REQUIRED: Dict[str, Tuple[str, ...]] = {
    "amount": ("mass", "molar mass"),
    "efficiency": ("useful energy", "total energy"),
    "mechanical advantage": ("load", "effort"),
    "spring constant": ("force", "extension"),
    "extension": ("force", "spring constant"),
    "flow rate": ("volume", "time"),
    "heat": ("mass", "specific heat", "temperature change"),
    "latent heat": ("mass", "specific latent heat"),
    "temperature change": ("heat", "mass", "specific heat"),
    "heat capacity": ("mass", "specific heat"),
    "specific heat": ("heat", "mass", "temperature change"),
    "efficiency ceiling": ("cold temperature", "hot temperature"),
    "area": ("width", "height"),
    "height": ("area", "width"),
    "width": ("area", "height"),
    "perimeter": ("width", "height"),
    "force": ("mass", "acceleration"),
    "pressure": ("force", "area"),
    "work": ("force", "distance"),
    "distance": ("work", "force"),
    "power": ("work", "time"),
    "time": ("work", "power"),
    "momentum": ("mass", "velocity"),
    "velocity": ("momentum", "mass"),
    "kinetic energy": ("mass", "velocity"),
    "potential energy": ("mass", "gravity", "height"),
    "elastic energy": ("spring constant", "extension"),
    "impulse": ("force", "time"),
    "acceleration": ("velocity", "time"),
    "charge": ("current", "time"),
    "voltage": ("current", "resistance"),
    "energy": ("power", "time"),
    "frequency": ("period",),
    "period": ("frequency",),
    "wavelength": ("speed", "frequency"),
    "resistance": ("voltage", "current"),
    "current": ("voltage", "resistance"),
    "weight": ("mass", "gravity"),
    "gravity": ("weight", "mass"),
    "mass": ("density", "volume"),
    "volume": ("mass", "density"),
}

#: The law unit required for the first required premise of each wrong-unit
#: law, and the declared wrong unit used by its paired control.
WRONG_UNITS: Dict[str, Tuple[str, str]] = {
    "power": ("work", "kJ", "J"),
    "time": ("work", "kJ", "J"),
    "momentum": ("mass", "g", "kg"),
    "velocity": ("momentum", "g*m/s", "kg*m/s"),
    "kinetic energy": ("mass", "g", "kg"),
    "potential energy": ("mass", "g", "kg"),
    "elastic energy": ("spring constant", "N/cm", "N/m"),
    "impulse": ("force", "kN", "N"),
    "acceleration": ("velocity", "km/h", "m/s"),
    "charge": ("current", "mA", "A"),
}

#: The declared plan: the four checks in their fixed order, then the value.
PLAN: Tuple[str, ...] = (
    "check the law", "check the data", "check the units", "check the unknowns",
    "compute exactly",
)

#: Alternate scenario nouns for paraphrase P1.  None carries a planner keyword.
ALTERNATE: Dict[str, str] = {
    "sample": "portion", "engine": "device", "lever": "bar",
    "spring": "coil", "pipe": "tube", "block": "body", "object": "item",
    "rectangle": "shape", "machine": "tool", "device": "unit",
    "circuit": "loop", "lamp": "bulb", "wave": "signal", "wire": "cable",
}

#: Premise values of the fixed 30 tasks and the planner's four declared
#: perturbations, as exact rationals; no solvable premise of this benchmark
#: reuses one of them.
OLD_VALUES = frozenset({
    Fraction(150), Fraction(25), Fraction(2400), Fraction(300),
    Fraction(5, 2), Fraction(1000), Fraction(3, 2), Fraction(140),
    Fraction(1600), Fraction(1, 100), Fraction(1), Fraction(16),
    Fraction(3), Fraction(5), Fraction(15000), Fraction(12, 5),
    Fraction(1, 1000), Fraction(16, 1000), Fraction(100000), Fraction(2),
    Fraction(30), Fraction(400), Fraction(2000), Fraction(18),
})


@dataclass(frozen=True)
class WiderTask:
    """One row of the wider benchmark."""

    id: str
    law: str
    kind: str
    variant: str
    base_id: str
    question: str
    premises: Tuple[Premise, ...]
    plan: Tuple[str, ...]
    expected: str
    first_unmet: str = ""
    scenario: str = ""
    setup: str = ""
    asked: str = ""

    @property
    def is_control(self) -> bool:
        return self.kind != "solvable"


def _article(noun: str) -> str:
    return "an" if noun[0].lower() in "aeiou" else "a"


def _cap(text: str) -> str:
    return text[0].upper() + text[1:]


def _lower_first(text: str) -> str:
    return text[0].lower() + text[1:]


def _question(noun: str, setup: str, asked: str) -> str:
    phrase = f"{_article(noun)} {noun}"
    return f"{_cap(phrase)} {setup}. {asked.format(noun=noun)}"


def _slug(name: str) -> str:
    return name.strip().lower().replace(" ", "_")


#: One solvable specification per wider law, in `WIDER_LAWS` order:
#: (law, scenario noun, setup, asked template, premises, expected key).
_SOLVABLE: Tuple[Tuple[str, str, str, str, Tuple[Premise, ...], str], ...] = (
    ("amount", "sample", "has mass 21 g and molar mass 7 g/mol",
     "What is the amount of the {noun}?",
     (("mass", "21", "g", "declared"),
      ("molar mass", "7", "g/mol", "declared")), "3 mol"),
    ("efficiency", "engine",
     "takes in 7 J of useful energy from 9 J of total energy",
     "What is the efficiency of the {noun}?",
     (("useful energy", "7", "J", "declared"),
      ("total energy", "9", "J", "declared")), "7/9"),
    ("mechanical advantage", "lever",
     "lifts a load of 33 N with an effort of 12 N",
     "What is the mechanical advantage of the {noun}?",
     (("load", "33", "N", "declared"),
      ("effort", "12", "N", "declared")), "2.75"),
    ("spring constant", "spring", "has force 27 N and extension 4 m",
     "What is the spring constant of the {noun}?",
     (("force", "27", "N", "declared"),
      ("extension", "4", "m", "declared")), "6.75 N/m"),
    ("extension", "spring", "is pulled by 19 N with stiffness 6 N/m",
     "What is the extension of the {noun}?",
     (("force", "19", "N", "declared"),
      ("spring constant", "6", "N/m", "declared")), "19/6 m"),
    ("flow rate", "pipe", "carries 17 m^3 in 4 s",
     "What is the flow rate through the {noun}?",
     (("volume", "17", "m^3", "declared"),
      ("time", "4", "s", "declared")), "4.25 m^3/s"),
    ("heat", "block",
     "has mass 4 kg, a heat coefficient of 11 J/kg/K and a rise of 7 K",
     "What is the heat supplied to the {noun}?",
     (("mass", "4", "kg", "declared"),
      ("specific heat", "11", "J/kg/K", "declared"),
      ("temperature change", "7", "K", "declared")), "308 J"),
    ("latent heat", "sample",
     "has mass 6 kg and specific latent heat 13 J/kg",
     "What is the latent heat of the {noun}?",
     (("mass", "6", "kg", "declared"),
      ("specific latent heat", "13", "J/kg", "declared")), "78 J"),
    ("temperature change", "block",
     "absorbs 75 J of heat, has mass 4 kg and a heat coefficient of 11 J/kg/K",
     "What is the temperature change of the {noun}?",
     (("heat", "75", "J", "declared"),
      ("mass", "4", "kg", "declared"),
      ("specific heat", "11", "J/kg/K", "declared")), "75/44 K"),
    ("heat capacity", "block",
     "has mass 7 kg and a heat coefficient of 12 J/kg/K",
     "What is the heat capacity of the {noun}?",
     (("mass", "7", "kg", "declared"),
      ("specific heat", "12", "J/kg/K", "declared")), "84 J/K"),
    ("specific heat", "object",
     "absorbs 55 J of heat, has mass 7 kg and warms by 4 K",
     "What is the specific heat of the {noun}?",
     (("heat", "55", "J", "declared"),
      ("mass", "7", "kg", "declared"),
      ("temperature change", "4", "K", "declared")), "55/28 J/kg/K"),
    ("efficiency ceiling", "engine",
     "runs between a cold temperature of 39 K and a hot temperature of 52 K",
     "What is the efficiency ceiling of the {noun}?",
     (("cold temperature", "39", "K", "declared"),
      ("hot temperature", "52", "K", "declared")), "0.25"),
    ("area", "rectangle", "has width 9 m and height 8 m",
     "What is the area of the {noun}?",
     (("width", "9", "m", "declared"),
      ("height", "8", "m", "declared")), "72 m^2"),
    ("height", "rectangle", "has a surface of 96 m^2 and width 7 m",
     "What is the height of the {noun}?",
     (("area", "96", "m^2", "declared"),
      ("width", "7", "m", "declared")), "96/7 m"),
    ("width", "rectangle", "has a surface of 65 m^2 and is 13 m high",
     "What is the width of the {noun}?",
     (("area", "65", "m^2", "declared"),
      ("height", "13", "m", "declared")), "5 m"),
    ("perimeter", "rectangle", "is 12 m long and 7 m wide",
     "What is the perimeter of the {noun}?",
     (("width", "12", "m", "declared"),
      ("height", "7", "m", "declared")), "38 m"),
    ("force", "block", "has mass 8 kg and acceleration 7 m/s^2",
     "What is the force on the {noun}?",
     (("mass", "8", "kg", "declared"),
      ("acceleration", "7", "m/s^2", "declared")), "56 N"),
    ("pressure", "block", "presses with force 42 N on an area of 7 m^2",
     "What is the pressure on the {noun}?",
     (("force", "42", "N", "declared"),
      ("area", "7", "m^2", "declared")), "6 N/m^2"),
    ("work", "machine", "applies force 14 N over a distance of 9 m",
     "What is the work done by the {noun}?",
     (("force", "14", "N", "declared"),
      ("distance", "9", "m", "declared")), "126 J"),
    ("distance", "machine", "uses 132 J of effort against a force of 12 N",
     "What is the distance moved by the {noun}?",
     (("work", "132", "J", "declared"),
      ("force", "12", "N", "declared")), "11 m"),
    ("power", "device", "transfers 85 J in 4 s",
     "What is the power of the {noun}?",
     (("work", "85", "J", "declared"),
      ("time", "4", "s", "declared")), "21.25 W"),
    ("time", "device", "transfers 63 J at a rate of 9 W",
     "What is the time taken by the {noun}?",
     (("work", "63", "J", "declared"),
      ("power", "9", "W", "declared")), "7 s"),
    ("momentum", "block", "has mass 9 kg and velocity 7 m/s",
     "What is the momentum of the {noun}?",
     (("mass", "9", "kg", "declared"),
      ("velocity", "7", "m/s", "declared")), "63 kg*m/s"),
    ("velocity", "block", "has 44 kg*m/s of motion and mass 11 kg",
     "What is the velocity of the {noun}?",
     (("momentum", "44", "kg*m/s", "declared"),
      ("mass", "11", "kg", "declared")), "4 m/s"),
    ("kinetic energy", "block", "has mass 8 kg and velocity 6 m/s",
     "What is the kinetic energy of the {noun}?",
     (("mass", "8", "kg", "declared"),
      ("velocity", "6", "m/s", "declared")), "144 J"),
    ("potential energy", "block",
     "has mass 7 kg, gravity 8 m/s^2 and height 6 m",
     "What is the potential energy of the {noun}?",
     (("mass", "7", "kg", "declared"),
      ("gravity", "8", "m/s^2", "declared"),
      ("height", "6", "m", "declared")), "336 J"),
    ("elastic energy", "spring",
     "has spring constant 17 N/m and extension 4 m",
     "What is the elastic energy of the {noun}?",
     (("spring constant", "17", "N/m", "declared"),
      ("extension", "4", "m", "declared")), "136 J"),
    ("impulse", "block", "feels force 7 N for 9 s",
     "What is the impulse on the {noun}?",
     (("force", "7", "N", "declared"),
      ("time", "9", "s", "declared")), "63 N*s"),
    ("acceleration", "block", "changes velocity by 24 m/s in 8 s",
     "What is the acceleration of the {noun}?",
     (("velocity", "24", "m/s", "declared"),
      ("time", "8", "s", "declared")), "3 m/s^2"),
    ("charge", "wire", "carries current 7 A for 4 s",
     "What is the charge that flows through the {noun}?",
     (("current", "7", "A", "declared"),
      ("time", "4", "s", "declared")), "28 C"),
    ("voltage", "circuit", "has current 9 A and resistance 7 ohm",
     "What is the voltage across the {noun}?",
     (("current", "9", "A", "declared"),
      ("resistance", "7", "ohm", "declared")), "63 V"),
    ("energy", "lamp", "runs at 13 W for 9 s",
     "What is the energy used by the {noun}?",
     (("power", "13", "W", "declared"),
      ("time", "9", "s", "declared")), "117 J"),
    ("frequency", "wave", "has period 1/9 s",
     "What is the frequency of the {noun}?",
     (("period", "1/9", "s", "declared"),), "9 Hz"),
    ("period", "wave", "cycles 3/7 times each second",
     "What is the period of the {noun}?",
     (("frequency", "3/7", "Hz", "declared"),), "7/3 s"),
    ("wavelength", "wave", "travels at 39 m/s with a cycle rate of 7 Hz",
     "What is the wavelength of the {noun}?",
     (("speed", "39", "m/s", "declared"),
      ("frequency", "7", "Hz", "declared")), "39/7 m"),
    ("resistance", "circuit", "has 84 V across it and a current of 7 A",
     "What is the resistance of the {noun}?",
     (("voltage", "84", "V", "declared"),
      ("current", "7", "A", "declared")), "12 ohm"),
    ("current", "circuit", "has 77 V across a 7 ohm component",
     "What is the current in the {noun}?",
     (("voltage", "77", "V", "declared"),
      ("resistance", "7", "ohm", "declared")), "11 A"),
    ("weight", "block", "has mass 12 kg and gravity 9 m/s^2",
     "What is the weight of the {noun}?",
     (("mass", "12", "kg", "declared"),
      ("gravity", "9", "m/s^2", "declared")), "108 N"),
    ("gravity", "block", "has mass 7 kg and a downward pull of 84 N",
     "What is the gravity on the {noun}?",
     (("weight", "84", "N", "declared"),
      ("mass", "7", "kg", "declared")), "12 m/s^2"),
    ("mass", "block", "has a mass-per-volume of 9 g/cm^3 and volume 11 cm^3",
     "What is the mass of the {noun}?",
     (("density", "9", "g/cm^3", "declared"),
      ("volume", "11", "cm^3", "declared")), "99 g"),
    ("volume", "sample", "weighs 84 g and is 7 g/cm^3 dense",
     "What is the volume of the {noun}?",
     (("mass", "84", "g", "declared"),
      ("density", "7", "g/cm^3", "declared")), "12 cm^3"),
)


def _plus_one(text: str) -> str:
    """An exact rational text plus one, written as an integer or a/b."""
    value = Fraction(text) + 1
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"


def _with_unknowns(premises: Tuple[Premise, ...],
                   names: Sequence[str]) -> Tuple[Premise, ...]:
    out = []
    for name, value, unit, source in premises:
        if name in names:
            out.append((name, "?", unit, "unknown"))
        else:
            out.append((name, value, unit, source))
    return tuple(out)


def _with_hole(premises: Tuple[Premise, ...],
               name: str) -> Tuple[Premise, ...]:
    out = []
    for item_name, value, unit, source in premises:
        if item_name == name:
            out.append((item_name, "hole", unit, "unresolved"))
        else:
            out.append((item_name, value, unit, source))
    return tuple(out)


def _with_wrong_unit(premises: Tuple[Premise, ...],
                     name: str, wrong: str) -> Tuple[Premise, ...]:
    out = []
    for item_name, value, unit, source in premises:
        if item_name == name:
            out.append((item_name, value, wrong, source))
        else:
            out.append((item_name, value, unit, source))
    return tuple(out)


def _paraphrases(noun: str, setup: str, asked: str) -> Tuple[str, str]:
    """The two declared paraphrase forms: P1 and P2.

    P1 changes the scenario noun and opens with "Given that ...".
    P2 keeps the scenario and the question and reverses the clause order.
    Both keep the asked quantity's own noun and law keywords.
    """
    alt = ALTERNATE[noun]
    asked_alt = asked.format(noun=alt)
    p1 = (f"Given that {_article(alt)} {alt} {setup}, "
          f"{_lower_first(asked_alt)}")
    asked_base = asked.format(noun=noun)
    p2 = (f"{asked_base[:-1]}, when {_article(noun)} {noun} {setup}?")
    return p1, p2


def _build() -> Tuple[Tuple[WiderTask, ...], Tuple[WiderTask, ...]]:
    base: List[WiderTask] = []
    rows: List[WiderTask] = []
    for index, spec in enumerate(_SOLVABLE, start=1):
        law, noun, setup, asked, premises, expected = spec
        required = REQUIRED[law]
        if tuple(name for name, _v, _u, _s in premises) != required:
            raise ValueError(f"{law}: premises are not in required order")
        sid, cid = f"S{index:02d}", f"C{index:02d}"
        sol_question = _question(noun, setup, asked)
        sol_task = WiderTask(
            id=sid, law=law, kind="solvable", variant="base", base_id=sid,
            question=sol_question, premises=premises, plan=PLAN,
            expected=expected, first_unmet="", scenario=noun,
            setup=setup, asked=asked.format(noun=noun))
        base.append(sol_task)

        kind = CONTROL_KIND[index]
        first = required[0]
        if kind == "underdetermined":
            control_setup = "is described with two unknown values"
            control_premises = _with_unknowns(premises, required[:2])
            control_first = "two unknowns, one law"
            control_expected = "refuse: underdetermined"
        elif kind == "missing-data":
            control_setup = "has one missing value"
            control_premises = _with_hole(premises, first)
            control_first = f"the {first} is a hole"
            control_expected = "refuse: missing data"
        elif kind == "wrong-unit":
            name, wrong, law_unit = WRONG_UNITS[law]
            control_setup = "is described with one value in the wrong unit"
            control_premises = _with_wrong_unit(premises, name, wrong)
            control_first = (
                f"the {name} is in {wrong} where {law_unit} is required, and "
                "no conversion is licensed")
            control_expected = "refuse: wrong unit"
        else:  # wrong-law
            control_setup = setup
            control_premises = premises
            control_first = "speed = distance / time does not relate these premises"
            control_expected = "refuse: wrong law"
        control_asked = asked.format(noun=noun)
        if kind == "wrong-law":
            control_asked = (control_asked[:-1]
                             + " using the law speed = distance / time?")
        control_question = _question(noun, control_setup, control_asked
                                     .replace("{noun}", noun))
        control_task = WiderTask(
            id=cid, law=law, kind=kind, variant="base", base_id=cid,
            question=control_question, premises=control_premises, plan=PLAN,
            expected=control_expected, first_unmet=control_first,
            scenario=noun, setup=control_setup, asked=control_asked)
        base.append(control_task)

        for root in (sol_task, control_task):
            rows.append(root)
            p1, p2 = _paraphrases(root.scenario, root.setup, root.asked)
            rows.append(WiderTask(
                id=f"{root.id}-p1", law=law, kind=root.kind,
                variant="paraphrase1", base_id=root.id, question=p1,
                premises=root.premises, plan=PLAN, expected=root.expected,
                first_unmet=root.first_unmet, scenario=root.scenario,
                setup=root.setup, asked=root.asked))
            rows.append(WiderTask(
                id=f"{root.id}-p2", law=law, kind=root.kind,
                variant="paraphrase2", base_id=root.id, question=p2,
                premises=root.premises, plan=PLAN, expected=root.expected,
                first_unmet=root.first_unmet, scenario=root.scenario,
                setup=root.setup, asked=root.asked))
            rows.append(WiderTask(
                id=f"{root.id}-irr", law=law, kind=root.kind,
                variant="irrelevant", base_id=root.id, question=root.question,
                premises=root.premises + (("remark", "7", "count", "declared"),),
                plan=PLAN, expected=root.expected,
                first_unmet=root.first_unmet, scenario=root.scenario,
                setup=root.setup, asked=root.asked))

        first_name, first_value, first_unit, _source = premises[0]
        conflict = (first_name, _plus_one(first_value), first_unit, "declared")
        rows.append(WiderTask(
            id=f"{sid}-con", law=law, kind="contradictory-given",
            variant="contradictory", base_id=sid,
            question=sol_question, premises=premises + (conflict,),
            plan=PLAN, expected="refuse: contradictory data",
            first_unmet=f"the {first_name} is repeated with a conflicting value",
            scenario=noun, setup=setup, asked=asked.format(noun=noun)))
    return tuple(base), tuple(rows)


BASE_TASKS, TASKS = _build()


def tasks_of(kind: str) -> Tuple[WiderTask, ...]:
    """The rows of one kind, in declaration order."""
    return tuple(task for task in TASKS if task.kind == kind)


def _shows_key(text: str, key: str) -> bool:
    """Whether the answer key appears in the text as a whole word."""
    if not key:
        return False
    start = text.find(key)
    while start != -1:
        end = start + len(key)
        before = text[start - 1] if start else " "
        after = text[end] if end < len(text) else " "
        if (not before.isalnum() and before not in ".-"
                and not after.isalnum()):
            return True
        start = text.find(key, start + 1)
    return False


def check() -> Tuple[str, ...]:
    """Every structural rule the benchmark must keep; empty when it holds."""
    problems: List[str] = []
    if len(WIDER_LAWS) != 41 or len(set(WIDER_LAWS)) != 41:
        problems.append("the wider law list must hold 41 unique laws")
    if set(WIDER_LAWS) & set(EXCLUDED_LAWS):
        problems.append("a wider law is also excluded")
    for law in WIDER_LAWS:
        if not REQUIRED.get(law):
            problems.append(f"{law}: no required premises declared")
    if len(BASE_TASKS) != 82:
        problems.append(f"{len(BASE_TASKS)} base tasks, expected 82")
    if len(TASKS) != 369:
        problems.append(f"{len(TASKS)} rows, expected 369")
    ids = [task.id for task in TASKS]
    if len(set(ids)) != len(ids):
        problems.append("duplicate row id")
    base = [task for task in BASE_TASKS if task.variant == "base"]
    counts = {kind: sum(1 for task in base if task.kind == kind)
              for kind in ("solvable", "underdetermined", "missing-data",
                           "wrong-unit", "wrong-law")}
    want = {"solvable": 41, "underdetermined": 10, "missing-data": 10,
            "wrong-unit": 10, "wrong-law": 11}
    if counts != want:
        problems.append(f"base kinds {counts}, expected {want}")
    variants = {name: sum(1 for task in TASKS if task.variant == name)
                for name in ("base", "paraphrase1", "paraphrase2",
                             "irrelevant", "contradictory")}
    want_variants = {"base": 82, "paraphrase1": 82, "paraphrase2": 82,
                     "irrelevant": 82, "contradictory": 41}
    if variants != want_variants:
        problems.append(f"row variants {variants}, expected {want_variants}")
    keys = {task.law: task.expected for task in base
            if task.kind == "solvable"}
    for task in TASKS:
        if not task.question.endswith("?"):
            problems.append(f"{task.id}: question does not end in '?'")
        if not task.plan:
            problems.append(f"{task.id}: no plan")
        if task.variant == "base" and task.kind == "solvable":
            if task.first_unmet:
                problems.append(f"{task.id}: solvable names an unmet precondition")
        elif task.kind != "solvable":
            if not task.first_unmet:
                problems.append(f"{task.id}: control names no first unmet precondition")
            if not task.expected.startswith("refuse: "):
                problems.append(f"{task.id}: control does not expect a refusal")
        for name, value, unit, source in task.premises:
            if not name or not unit or not source:
                problems.append(f"{task.id}: incomplete premise {name!r}")
            if value not in ("hole", "?"):
                try:
                    Fraction(value)
                except (ValueError, ZeroDivisionError):
                    problems.append(f"{task.id}: {name} value {value!r} is not exact")
    for task in base:
        if task.kind != "solvable":
            continue
        try:
            Fraction(task.expected.split()[0])
        except (ValueError, ZeroDivisionError):
            problems.append(f"{task.id}: answer key is not exact")
        for name, value, unit, _source in task.premises:
            try:
                got = Fraction(value)
            except (ValueError, ZeroDivisionError):
                problems.append(f"{task.id}: premise {name} is not exact")
                continue
            if got in OLD_VALUES:
                problems.append(f"{task.id}: premise {name} reuses an old value")
    # No solvable key text in a control or refusal row.
    leaks: List[str] = []
    for task in TASKS:
        if task.kind == "solvable":
            continue
        row_text = " ".join(
            [task.question]
            + [f"{value} {unit}" for _n, value, unit, _s in task.premises]
            + [task.expected, task.first_unmet])
        for law, key in keys.items():
            if _shows_key(row_text, key):
                leaks.append(f"{task.id}: leaks the {law} key {key!r}")
    if leaks:
        problems.extend(leaks)
    return tuple(problems)


def report() -> str:
    """The benchmark as a short table: counts per kind and variant."""
    base = [task for task in BASE_TASKS if task.variant == "base"]
    lines = [f"wider derivation benchmark: {len(TASKS)} rows, "
             f"{len(base)} base tasks over {len(WIDER_LAWS)} wider laws"]
    for kind in ("solvable", "underdetermined", "missing-data", "wrong-unit",
                 "wrong-law"):
        got = [task for task in base if task.kind == kind]
        lines.append(f"  {kind:16} {len(got):3d}")
    for variant in ("base", "paraphrase1", "paraphrase2", "irrelevant",
                    "contradictory"):
        lines.append(f"  {variant:16} "
                     f"{sum(1 for task in TASKS if task.variant == variant):3d}")
    problems = check()
    lines.append("  the benchmark holds" if not problems
                 else "  problems: " + "; ".join(problems))
    return "\n".join(lines)
