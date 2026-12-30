"""``glm_universal.reasoning.rule_induction_demos`` -- read an exact rule from demonstrations.

Created 30 December 2026 (Phase 513).

What it does
------------
It reads one rule from several worked demonstrations of a binary operation on
exact rational numbers.  Each demonstration gives two inputs and the worked
answer (``2, 3 -> 6``).  The module tries each declared operation on the
demonstration inputs and keeps the operations that reproduce every worked
answer.  When exactly one operation fits, it applies that operation to a new
pair of inputs and returns the exact answer.

It refuses rather than guesses:

* no demonstration is given, or a value is a hole or not a rational (data);
* no declared operation fits every demonstration (law);
* more than one declared operation fits every demonstration: the read is
  ambiguous and every tied operation is named (ambiguity);
* the new input is not two rationals (data), or the chosen operation divides
  by zero (data).

Every value is an exact :class:`fractions.Fraction` (D7); no float is used.
This is a reusable rule-induction mechanism on the ``rule-induction`` row: it
reads a rule from demonstrations and refuses when unsure, with no ARC grid or
score in it.
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = ["OPERATIONS", "parse_demonstration", "parse_inputs", "fits",
           "apply_rule", "induce_rule", "work_out"]

#: The declared operations, each as ``(name, says, described)``.
OPERATIONS: Tuple[Tuple[str, str, str], ...] = (
    ("add", "a + b", "{a} + {b}"),
    ("subtract", "a - b", "{a} - {b}"),
    ("reverse subtract", "b - a", "{b} - {a}"),
    ("multiply", "a * b", "{a} * {b}"),
    ("divide", "a / b", "{a} / {b}"),
    ("reverse divide", "b / a", "{b} / {a}"),
    ("average", "(a + b) / 2", "({a} + {b}) / 2"),
)

_NAMES: Tuple[str, ...] = tuple(name for name, _says, _text in OPERATIONS)

_SAYS: Dict[str, str] = {name: says for name, says, _text in OPERATIONS}

_DESCRIBED: Dict[str, str] = {name: text for name, _says, text in OPERATIONS}


def _refusal(precondition: str, text: str, witness: str = "",
             rule: str = "") -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "rule": rule,
            "says": _SAYS.get(rule, ""), "tied": [], "precondition": precondition,
            "witness": witness, "text": text}


def _number(text: str) -> Optional[Fraction]:
    """One exact rational, or ``None`` for a hole or a value not rational."""
    cleaned = text.strip()
    if not cleaned or cleaned.lower() in ("hole", "?", "x"):
        return None
    try:
        return Fraction(cleaned)
    except (ValueError, ZeroDivisionError):
        return None


def parse_demonstration(line: str) -> Optional[Tuple[Fraction, Fraction, Fraction]]:
    """Read ``a, b -> answer`` as three exact rationals; ``None`` if malformed."""
    parts = line.split("->")
    if len(parts) != 2:
        return None
    left = parts[0].split(",")
    if len(left) != 2:
        return None
    a, b, answer = (_number(left[0]), _number(left[1]), _number(parts[1]))
    if a is None or b is None or answer is None:
        return None
    return a, b, answer


def parse_inputs(line: str) -> Optional[Tuple[Fraction, Fraction]]:
    """Read ``a, b`` as two exact rationals; ``None`` if malformed."""
    parts = line.split(",")
    if len(parts) != 2:
        return None
    a, b = _number(parts[0]), _number(parts[1])
    if a is None or b is None:
        return None
    return a, b


def apply_rule(name: str, a: Fraction, b: Fraction) -> Optional[Fraction]:
    """Apply one declared operation exactly; ``None`` when a divisor is zero."""
    if name == "add":
        return a + b
    if name == "subtract":
        return a - b
    if name == "reverse subtract":
        return b - a
    if name == "multiply":
        return a * b
    if name == "divide":
        if b == 0:
            return None
        return a / b
    if name == "reverse divide":
        if a == 0:
            return None
        return b / a
    if name == "average":
        return (a + b) / 2
    raise ValueError(f"unknown operation {name!r}")


def fits(name: str, demonstrations: Sequence[Tuple[Fraction, Fraction, Fraction]]) -> bool:
    """Whether one operation reproduces every worked answer exactly."""
    for a, b, answer in demonstrations:
        got = apply_rule(name, a, b)
        if got is None or got != answer:
            return False
    return True


def induce_rule(demonstrations: Sequence[str]) -> Dict[str, object]:
    """Read the unique declared operation that fits every demonstration.

    Returns ``ok: True`` with the rule name and its words, or a refusal naming
    the precondition that failed: ``data`` for no demonstration or a value that
    is not a rational, ``law`` when no operation fits, and ``ambiguity`` when
    more than one fits (with every tied rule named).
    """
    if not demonstrations:
        return _refusal("data", "refused: no demonstration is given, so no "
                        "rule can be read", "no demonstration")
    parsed: List[Tuple[Fraction, Fraction, Fraction]] = []
    for line in demonstrations:
        got = parse_demonstration(line)
        if got is None:
            return _refusal("data", f"refused: the demonstration {line!r} is "
                            "not two rationals and a worked rational answer",
                            line)
        parsed.append(got)
    tied = [name for name in _NAMES if fits(name, parsed)]
    if not tied:
        return _refusal("law", "refused: no declared operation fits every "
                        "demonstration, so no rule is read",
                        "none of the declared operations")
    if len(tied) > 1:
        return {**_refusal("ambiguity",
                           "refused: more than one declared operation fits "
                           "every demonstration: " + ", ".join(tied),
                           ", ".join(tied)),
                "tied": tied}
    name = tied[0]
    return {"ok": True, "answer": "", "value": "", "rule": name,
            "says": _SAYS[name], "tied": [name], "precondition": "",
            "witness": "", "text": f"the rule is {name}: {_SAYS[name]}"}


def work_out(demonstrations: Sequence[str],
             new_input: str) -> Dict[str, object]:
    """Read the rule from the demonstrations and apply it to one new pair."""
    read = induce_rule(demonstrations)
    if not read["ok"]:
        return read
    name = str(read["rule"])
    pair = parse_inputs(new_input)
    if pair is None:
        return _refusal("data", f"refused: the new input {new_input!r} is "
                        "not two rationals", new_input, name)
    a, b = pair
    got = apply_rule(name, a, b)
    if got is None:
        return _refusal("data", "refused: the chosen operation divides by "
                        "zero on the new input, so no answer is defined",
                        new_input, name)
    rendered = (str(got.numerator) if got.denominator == 1
                else f"{got.numerator}/{got.denominator}")
    described = _DESCRIBED[name].format(a=render(a), b=render(b))
    return {"ok": True, "answer": rendered, "value": rendered, "rule": name,
            "says": _SAYS[name], "tied": [name], "precondition": "",
            "witness": "", "described": described,
            "text": f"{described} = {rendered}"}


def render(value: Fraction) -> str:
    """A rational as the working shows it: an integer or ``p/q``."""
    if value.denominator == 1:
        return str(value.numerator)
    return f"{value.numerator}/{value.denominator}"
