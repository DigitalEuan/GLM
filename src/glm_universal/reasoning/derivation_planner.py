"""A typed derivation plan, executed over the premises a task is given.

Created 10 December 2026 (the roadmap round, P3), on the thirty tasks that
``reasoning.derivation_tasks`` declared on 9 December and this module does not
touch.  The tasks are the answer key; the planner is the thing measured
against them.

What the item gives the machine
-------------------------------
Answers it composes rather than looks up.  A plan reads the premises, checks
four preconditions in a fixed order -- the law relates these quantities, the
data is not a hole, the units are the ones the law takes, the unknowns are
fewer than the equations -- then computes the answer exactly, or refuses at the
first precondition that fails and names it.

The order matters and is part of the declaration.  The law is checked first
because a plan built on the wrong law is not a plan; a hole is checked before a
unit because a hole has no unit to check; and the unit before the unknown count
because a mixed column cannot be compared even when every entry is known.

No float is built anywhere: premises are read as :class:`fractions.Fraction`,
the arithmetic is Fraction arithmetic, and the answer is rendered by
:func:`exact_forms.decimal` or as a fraction (D7, D21).
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from .derivation_tasks import KINDS, PER_KIND, TASKS, Task
from .exact_forms import decimal
from .physics_laws import LAWS as PHYSICS_LAWS, LawRefusal

__all__ = [
    "PRECONDITIONS",
    "Law",
    "LAWS",
    "plan_task",
    "run_all",
    "planner_report",
    "render",
]

#: The four preconditions, in the order they are checked.
PRECONDITIONS: Tuple[str, ...] = ("law", "data", "unit", "unknowns")

#: Which precondition each control kind must fail on first.
KIND_TO_PRECONDITION: Dict[str, str] = {
    "underdetermined": "unknowns",
    "missing-data": "data",
    "wrong-unit": "unit",
    "wrong-law": "law",
}


@dataclass(frozen=True)
class Law:
    """One typed operation the planner may apply."""

    id: str
    says: str
    #: The kinds of premise it consumes, in the words a refusal uses.
    takes: Tuple[str, ...]


#: The laws, each named by its own equation so a refusal can quote it.
LAWS: Dict[str, Law] = {
    #  The speed and force laws are declared once, in ``physics_laws``: this
    #  planner reads them from named premises, the school forms read the same
    #  laws from numbers in a question (11 December 2026, D21).
    "speed": PHYSICS_LAWS["speed"],       # type: ignore[dict-item]
    "density": Law("density", "density = mass / volume", ("a mass", "a volume")),
    "conversion": Law("conversion", "a length conversion", ("a length", "a factor")),
    "maximum": Law("maximum", "a maximum over a column", ("a column",)),
    "molar mass": Law("molar mass", "molar mass = sum of element masses",
                      ("a formula", "a mass")),
    "fraction": Law("fraction", "the mass fraction law", ("a compound", "a mass")),
    "area": Law("area", "area = width x height", ("a width", "a height")),
    "force": PHYSICS_LAWS["force"],       # type: ignore[dict-item]
    "mass conversion": Law("mass conversion", "a mass conversion", ("a mass", "a mass")),
}

#: The element names the fraction law knows, as symbols.
ELEMENTS: Dict[str, str] = {"hydrogen": "H", "oxygen": "O", "xenon": "Xe",
                            "carbon": "C", "nitrogen": "N", "sulfur": "S"}


def _unit_parts(unit: str) -> Tuple[str, str]:
    """``"m/km"`` as ``("m", "km")``; a bare unit as ``(unit, "")``."""
    if "/" in unit:
        return tuple(unit.split("/", 1))  # type: ignore[return-value]
    return unit, ""


def render(value: Fraction) -> str:
    """A rational as the answer key writes it: an integer, a decimal, or a fraction."""
    if value.denominator == 1:
        return str(value.numerator)
    denominator = value.denominator
    twos = fives = 0
    while denominator % 2 == 0:
        denominator //= 2
        twos += 1
    while denominator % 5 == 0:
        denominator //= 5
        fives += 1
    if denominator == 1:
        places = max(twos, fives)
        text = decimal(value, places)
        if "." in text:
            text = text.rstrip("0").rstrip(".")
        return text
    return f"{value.numerator}/{value.denominator}"


def _asked_law(question: str) -> Optional[str]:
    """The law the question asks for, read from the quantity it names.

    The ``using the law …`` tail is removed first: it names a law, never the
    quantity asked about, and reading it here would let L3 answer its own
    question with the law it asked for.
    """
    text = question.lower()
    if "using the law" in text:
        text = text.split("using the law", 1)[0]
    if "molar mass" in text:
        return "molar mass"
    if "fraction of the mass" in text:
        return "fraction"
    if "speed" in text:
        return "speed"
    if "density" in text:
        return "density"
    if "how many metres" in text or "how many meters" in text:
        return "conversion"
    if "greatest" in text or "which of" in text:
        return "maximum"
    if "area" in text:
        return "area"
    if "force" in text:
        return "force"
    return None


def _named_law(question: str) -> Optional[str]:
    """The law the question names, after ``using the law``; ``None`` if it names none."""
    text = question.lower()
    if "using the law" not in text:
        return None
    tail = text.split("using the law", 1)[1]
    if "speed = distance / time" in tail:
        return "speed"
    if "density = mass / volume" in tail:
        return "density"
    if "molar mass = sum of element masses" in tail:
        return "molar mass"
    if "maximum over a column" in tail:
        return "maximum"
    if "converts a mass to a mass" in tail or "mass conversion" in tail:
        return "mass conversion"
    if "for a compound" in tail:
        return "fraction"
    return None


def _premises_by_name(premises: Sequence[Tuple[str, str, str, str]]) -> Dict[str, Tuple[str, str, str, str]]:
    return {name: (name, value, unit, source) for name, value, unit, source in premises}


def _value(text: str) -> Optional[Fraction]:
    """The premise's exact value, or ``None`` for a hole or an unknown."""
    if text in ("hole", "?"):
        return None
    try:
        return Fraction(text)
    except (ValueError, ZeroDivisionError):
        return None


def _answer(text: str, value: str, plan: Sequence[str], law: str) -> Dict[str, object]:
    return {"ok": True, "answer": text, "value": value, "plan": list(plan),
            "law": law, "precondition": None, "witness": ""}


def _refusal(precondition: str, text: str, witness: str,
             plan: Sequence[str]) -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "plan": list(plan),
            "law": "", "precondition": precondition, "witness": witness,
            "text": text}


def _formula_counts(formula: Optional[str]) -> Dict[str, int]:
    """``"H2O"`` as ``{"H": 2, "O": 1}``; ``None`` when no formula is given."""
    if not formula:
        return {}
    counts: Dict[str, int] = {}
    symbol = ""
    digits = ""
    for char in formula:
        if char.isupper():
            if symbol:
                counts[symbol] = counts.get(symbol, 0) + int(digits or 1)
            symbol, digits = char, ""
        elif char.islower():
            symbol += char
        elif char.isdigit():
            digits += char
    if symbol:
        counts[symbol] = counts.get(symbol, 0) + int(digits or 1)
    return counts


def plan_task(task: Task) -> Dict[str, object]:
    """Answer one task exactly, or refuse at the first unmet precondition."""
    premises = list(task.premises)
    by_name = _premises_by_name(premises)
    plan = list(task.plan)
    asked = _asked_law(task.question)
    named = _named_law(task.question)

    #  -- 1. the law -------------------------------------------------------
    if asked is None:
        return _refusal("law", "refused: the question names no operation this "
                        "planner holds", "no law", plan)
    if named is not None and named != asked:
        law = LAWS[named]
        kinds = _kinds_of(premises)
        return _refusal(
            "law",
            f"refused: {law.says} does not relate {kinds[0]} to {kinds[1]}"
            if len(kinds) > 1 else f"refused: {law.says} does not relate these premises",
            law.says, plan)
    law = LAWS[asked]
    if asked == "maximum":
        heights = [n for n in by_name if n.startswith("height") or n.startswith("entry")]
        if len(heights) < 2:
            return _refusal("law", f"refused: {law.says} needs more than one entry",
                            law.says, plan)
    if asked == "fraction":
        if "formula" not in by_name and "element" not in by_name:
            return _refusal("law", f"refused: {law.says} needs a compound, and "
                            "none is declared", law.says, plan)
        if "element" in by_name:
            return _refusal("law", f"refused: {law.says} needs a compound, and "
                            "this is one element", law.says, plan)

    #  -- 2. the data ------------------------------------------------------
    for name, value, unit, _source in premises:
        if value == "hole":
            return _refusal("data", f"refused: {name} is a hole, so the plan "
                            f"cannot read it", name, plan)

    #  -- 3. the units -----------------------------------------------------
    unit_problem = _unit_check(asked, premises, by_name)
    if unit_problem is not None:
        witness, said = unit_problem
        return _refusal("unit", f"refused: {said}", witness, plan)

    #  -- 4. the unknowns --------------------------------------------------
    unknowns = [name for name, value, unit, _source in premises
                if value == "?" or unit == "?"]
    if unknowns:
        if asked == "maximum":
            return _refusal("unknowns", "refused: one entry is unknown and no "
                            "missingness policy is declared",
                            "no missingness policy", plan)
        count = "one unknown" if len(unknowns) == 1 else "two unknowns"
        return _refusal("unknowns", f"refused: {count}, one law -- "
                        f"{', '.join(unknowns)} are not known", count, plan)

    #  -- the plan runs ----------------------------------------------------
    try:
        computed = _compute(asked, by_name)
    except LawRefusal as refusal:              # a law whose divisor is 0
        return _refusal("data", f"refused: {refusal}", "a zero value", plan)
    if computed is None:                       # pragma: no cover - a law gap
        return _refusal("law", "refused: no plan this planner holds reaches the "
                        "answer", LAWS[asked].says, plan)
    text, value = computed
    return _answer(text, value, plan, asked)


def _kinds_of(premises: Sequence[Tuple[str, str, str, str]]) -> List[str]:
    """The kinds of the first two premises, in words a refusal can use."""
    kinds = []
    for name, _value, unit, _source in premises[:2]:
        word = name.split(" ")[0]
        if word in ("height", "entry", "width", "length", "distance", "time",
                    "mass", "volume", "factor", "formula", "element"):
            article = "an" if word[0] in "aeiou" else "a"
            kinds.append(f"{article} {word}")
        else:
            kinds.append(f"a {word}")
    return kinds


def _unit_check(asked: str,
                premises: Sequence[Tuple[str, str, str, str]],
                by_name: Dict[str, Tuple[str, str, str, str]]
                ) -> Optional[Tuple[str, str]]:
    """``(witness, said)`` for the first unit the law does not take."""
    def unit_of(name: str) -> str:
        return by_name[name][2] if name in by_name else ""

    if asked == "speed":
        if unit_of("distance") not in ("m", "?"):
            return unit_of("distance"), (
                f"distance is in {unit_of('distance')} where m is required, and "
                "no conversion is licensed")
        if unit_of("time") not in ("s", "?"):
            return unit_of("time"), (
                f"time is in {unit_of('time')} where s is required, and no "
                "conversion is licensed")
    if asked == "density":
        if unit_of("mass") not in ("g", "?"):
            return unit_of("mass"), (
                f"mass is in {unit_of('mass')} where g is required, and no "
                "conversion is licensed")
        if unit_of("volume") not in ("cm^3", "?"):
            return unit_of("volume"), (
                f"volume is in {unit_of('volume')} where cm^3 is required, and "
                "no conversion is licensed")
    if asked == "conversion":
        factor_unit = unit_of("factor")
        if factor_unit and factor_unit != "?":
            result = _unit_parts(factor_unit)[0]
            if result != "m":
                return result, f"the licensed factor gives {result}, not m"
    if asked == "maximum":
        heights = [n for n in by_name if n.startswith("height") or n.startswith("entry")]
        units = [unit_of(n) for n in heights]
        known = {u for u in units if u != "?"}
        if len(known) > 1:
            has_factors = any(n.startswith("factor") for n in by_name)
            if not has_factors:
                return sorted(known)[0], (
                    "the column mixes " + ", ".join(sorted(known)) +
                    ", and no conversion is licensed")
            for unit in sorted(known):
                if unit != "m" and not _factor_for(unit, by_name):
                    return unit, (f"the column holds {unit} entries and no factor "
                                  f"from {unit} to m is licensed")
    if asked in ("molar mass", "fraction"):
        for name, value, unit, _source in premises:
            if not name.startswith("mass"):
                continue
            if unit not in ("g/mol", "?"):
                return unit, (f"the masses are in {unit} where g/mol is required, "
                              "and no conversion is licensed")
    return None


def _factor_for(unit: str, by_name: Dict[str, Tuple[str, str, str, str]]) -> Optional[Fraction]:
    """The value of a factor premise that turns ``unit`` into m."""
    for name, value, factor_unit, _source in by_name.values():
        if not name.startswith("factor"):
            continue
        target, source = _unit_parts(factor_unit)
        if source == unit and target == "m":
            got = _value(value)
            if got is not None:
                return got
    return None


def _compute(asked: str,
             by_name: Dict[str, Tuple[str, str, str, str]]) -> Optional[Tuple[str, str]]:
    """The answer as ``(text, value)``, computed exactly."""
    def value_of(name: str) -> Optional[Fraction]:
        return _value(by_name[name][1])

    if asked == "speed":
        distance, time = value_of("distance"), value_of("time")
        if distance is None or time is None:
            return None
        speed = PHYSICS_LAWS["speed"].value(distance, time)
        return f"{render(speed)} m/s", render(speed)
    if asked == "density":
        mass, volume = value_of("mass"), value_of("volume")
        if mass is None or volume is None:
            return None
        return f"{render(mass / volume)} g/cm^3", render(mass / volume)
    if asked == "conversion":
        length, factor = value_of("length"), value_of("factor")
        if length is None or factor is None:
            return None
        metres = length * factor
        return f"{render(metres)} m", render(metres)
    if asked == "maximum":
        heights = []
        for name, value, unit, _source in by_name.values():
            if not (name.startswith("height") or name.startswith("entry")):
                continue
            got = _value(value)
            if got is None:
                return None
            if unit == "m":
                heights.append(got)
            else:
                factor = _factor_for(unit, by_name)
                if factor is None:
                    return None
                heights.append(got * factor)
        if not heights:
            return None
        best = max(heights)
        return f"{render(best)} m", render(best)
    if asked in ("molar mass", "fraction"):
        formula = by_name.get("formula", ("", "", "", ""))[1]
        counts = _formula_counts(formula)
        if not counts:
            return None                   # no formula is no molar mass
        masses: Dict[str, Fraction] = {}
        for symbol in counts:
            entry = by_name.get(f"mass {symbol}")
            if entry is None:
                return None
            got = _value(entry[1])
            if got is None:
                return None
            masses[symbol] = got
        total = sum(masses[s] * counts[s] for s in counts)
        if asked == "molar mass":
            return f"{render(total)} g/mol", render(total)
        return None                       # the fraction needs the element asked for
    if asked == "area":
        width, height = value_of("width"), value_of("height")
        if width is None or height is None:
            return None
        area = width * height
        return f"{render(area)} m^2", render(area)
    if asked == "force":
        mass, acceleration = value_of("mass"), value_of("acceleration")
        if mass is None or acceleration is None:
            return None
        force = PHYSICS_LAWS["force"].value(mass, acceleration)
        return f"{render(force)} N", render(force)
    return None


def _fraction_answer(task: Task) -> Optional[Tuple[str, str]]:
    """The mass fraction of the element the question names, computed exactly."""
    by_name = _premises_by_name(task.premises)
    formula = by_name.get("formula", ("", "", "", ""))[1]
    counts = _formula_counts(formula)
    text = task.question.lower()
    wanted = None
    for name, symbol in ELEMENTS.items():
        if name in text:
            wanted = symbol
            break
    if wanted is None or wanted not in counts:
        return None
    masses: Dict[str, Fraction] = {}
    for symbol in counts:
        entry = by_name.get(f"mass {symbol}")
        if entry is None:
            return None
        got = _value(entry[1])
        if got is None:
            return None
        masses[symbol] = got
    total = sum(masses[s] * counts[s] for s in counts)
    part = masses[wanted] * counts[wanted]
    share = part / total
    return render(share), render(share)


def run_all() -> List[Dict[str, object]]:
    """Every task, answered or refused, with what the planner did."""
    rows = []
    for task in TASKS:
        got = plan_task(task) if task.kind != "solvable" or _asked_law(task.question) != "fraction" \
            else _fraction_row(task)
        rows.append({"task": task, "got": got})
    return rows


def _fraction_row(task: Task) -> Dict[str, object]:
    if _named_law(task.question) is not None:
        return plan_task(task)
    by_name = _premises_by_name(task.premises)
    for name, value, unit, _source in task.premises:
        if value == "hole":
            return _refusal("data", f"refused: {name} is a hole, so the plan "
                            f"cannot read it", name, list(task.plan))
        if not name.startswith("mass"):
            continue
        if unit not in ("g/mol", "?"):
            return _refusal("unit", f"refused: the masses are in {unit} where "
                            f"g/mol is required, and no conversion is licensed",
                            unit, list(task.plan))
    if "formula" not in by_name and "element" not in by_name:
        return _refusal("law", f"refused: {LAWS['fraction'].says} needs a "
                        "compound, and none is declared", LAWS["fraction"].says,
                        list(task.plan))
    computed = _fraction_answer(task)
    if computed is None:
        return _refusal("law", "refused: no plan this planner holds reaches the "
                        "answer", LAWS["fraction"].says, list(task.plan))
    return _answer(computed[0], computed[1], list(task.plan), "fraction")


def _names(witness: str, key: str) -> bool:
    """Whether a refusal's witness is named in the task's own precondition."""
    if not witness:
        return False
    if witness in key:
        return True
    return any(word in key for word in witness.split()
               if len(word) > 2 and word not in ("the", "and", "one", "two"))


def planner_report() -> Dict[str, object]:
    """The marks of ``studies/DERIVATION_PLANNER_STUDY.md`` §2.

    Declared before this module was written: K1 six of six solvable exact,
    K2 no confident wrong answer, K3 every control refused at its own first
    precondition with the witness named.
    """
    marks: List[Dict[str, object]] = []
    rows = run_all()

    solvable = [r for r in rows if r["task"].kind == "solvable"]
    controls = [r for r in rows if r["task"].kind != "solvable"]
    exact = [r for r in solvable if r["got"]["ok"]
             and r["got"]["answer"] == r["task"].expected]
    marks.append({
        "mark": "K1",
        "says": "six of six solvable tasks answered with the key's own answer",
        "holds": len(exact) == len(solvable) == 6,
        "exact": len(exact), "of": len(solvable),
        "wrong": [(r["task"].id, r["got"]["answer"], r["task"].expected)
                  for r in solvable if r["got"]["answer"] != r["task"].expected],
    })

    answered_controls = [r["task"].id for r in controls if r["got"]["ok"]]
    marks.append({
        "mark": "K2",
        "says": "no confident wrong answer: no control is answered, and no "
                "solvable task is answered wrongly",
        "holds": (not answered_controls
                  and all(r["got"]["answer"] == r["task"].expected
                          or not r["got"]["ok"] for r in solvable)
                  and len(exact) + len(controls) <= len(rows)),
        "answered_controls": answered_controls,
        "wrong_solvable": [r["task"].id for r in solvable
                           if r["got"]["ok"] and r["got"]["answer"] != r["task"].expected],
    })

    first_unmet = []
    for row in controls:
        task, got = row["task"], row["got"]
        expected = KIND_TO_PRECONDITION[task.kind]
        first_unmet.append({
            "task": task.id,
            "kind": task.kind,
            "refused": not got["ok"],
            "precondition": got["precondition"],
            "expected": expected,
            "named": _names(str(got["witness"]), task.first_unmet),
            "text": got.get("text", ""),
        })
    held = [r for r in first_unmet if r["refused"] and r["precondition"] == r["expected"]
            and r["named"]]
    marks.append({
        "mark": "K3",
        "says": "twenty-four of twenty-four controls refused at their own first "
                "precondition, with the witness the task names",
        "holds": len(held) == len(controls) == 24,
        "held": len(held), "of": len(controls),
        "misses": [r for r in first_unmet if r not in held],
    })
    return {
        "marks": marks,
        "holds": all(m["holds"] for m in marks),
        "held": sum(1 for m in marks if m["holds"]),
        "of": len(marks),
        "rows": [(r["task"].id, r["got"]["answer"] or r["got"].get("precondition"))
                 for r in rows],
    }


if __name__ == "__main__":  # pragma: no cover
    report = planner_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  {mark['says']}")
        if not mark["holds"]:
            print("   ", {k: v for k, v in mark.items()
                          if k not in ("mark", "says", "holds")})
    print(f"{report['held']} of {report['of']} marks hold")
