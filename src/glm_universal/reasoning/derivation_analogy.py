"""``glm_universal.reasoning.derivation_analogy`` -- a small analogy pilot.

Created 29 December 2026 (T8, Stage 1 batch 33: the analogy pilot of the
week's T8 row -- a new question worked out from one worked task).

What it does
------------
It reads one worked task (``S1``: a train covers 150 m in 25 s, answer
6 m/s), works out which single arithmetic operation and output unit reproduce
the worked answer from the worked premises, and applies that same operation
and output unit to a new declared question whose premises match the worked
task by name and by unit.

It refuses when the match is not clear: no unique operation fits the worked
task, the worked task's own plan does not name the operation, the new question
asks for a law the planner already holds, the premise names do not match, a
value is a hole or unknown, a unit differs, or the divisor is zero.  Every
value is an exact :class:`fractions.Fraction` (D7); no float is used.

The pilot does not write a new law into the planner's table.  It answers one
new question by copying the worked task's operation, and says which worked
task it copied and why the match was clear.

Reached from the GLM
--------------------
The batch surface ``-q``, the connected surface ``-a/--ask``, the
conversation surface ``--converse``, the result model ``--result`` and the
interactive surface ``--interactive`` reach the pilot through the toolbox's
phrased surface, after the typed planner refuses.  The interactive surface
uses the same router as ``-q``.  Only the plain planner flag ``--plan`` and
the grammar flag ``--grammar`` read the text without the router and refuse
the same sentence as malformed (``parse_query``: it holds two top-level
``=`` signs).  Without the words "by analogy" the declared path answers a
law it holds and refuses a new word at the law precondition ("the question
names no operation this planner holds").  The tests that record these
surfaces are ``TestTheAnalogyOnTheGLChatSurfaces`` in
``tests/test_derivation_planner.py``.

*Last altered 29 December 2026 (T8 batch 36: the interactive surface now
routes through the router, so the pilot answers there; this docstring and
``TestTheAnalogyOnTheGLChatSurfaces`` record that and keep the two plain
flag refusals).*

*Last altered 29 December 2026 (T8 batch 35: the GLM surfaces and the plain
paths' refusals for the pilot's question are recorded in this docstring and
in ``TestTheAnalogyOnTheGLChatSurfaces``).*

*Last altered 29 December 2026 (T8 batch 34: the pilot is reached by the GLM
as ``tool plan analogy <premises> at <question>`` and by the English sentence
``work out <premises> at <question> by analogy`` through
``runtime/toolbox.py``).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Tuple

from . import derivation_planner as dp
from .derivation_tasks import TASKS, Task

__all__ = ["WORKED_ID", "infer_operation", "read_operation", "plan_analogy"]

#: The one worked task the pilot reads its operation and units from.
WORKED_ID = "S1"

#: The operations the pilot can read; ``divide`` refuses a zero divisor.
_OPERATIONS: Tuple[Tuple[str, str, str], ...] = (
    ("add", "add {a} and {b}", "{a} + {b}"),
    ("subtract", "subtract {b} from {a}", "{a} - {b}"),
    ("multiply", "multiply {a} by {b}", "{a} * {b}"),
    ("divide", "divide {a} by {b}", "{a} / {b}"),
)


def _refusal(precondition: str, text: str, witness: str = "",
             source: str = WORKED_ID) -> Dict[str, object]:
    return {"ok": False, "answer": "", "value": "", "operation": "",
            "inputs": [], "units": [], "output_unit": "", "source": source,
            "plan": [], "precondition": precondition, "witness": witness,
            "text": text}


def _apply(kind: str, a: Fraction, b: Fraction) -> Optional[Fraction]:
    """Apply one operation exactly; ``None`` when a divisor is zero."""
    if kind == "add":
        return a + b
    if kind == "subtract":
        return a - b
    if kind == "multiply":
        return a * b
    if kind == "divide":
        if b == 0:
            return None
        return a / b
    raise ValueError(f"unknown operation {kind!r}")


def _parse_expected(expected: str) -> Optional[Tuple[Fraction, str]]:
    parts = expected.strip().rsplit(None, 1)
    if len(parts) != 2:
        return None
    value_text, unit = parts[0].strip(), parts[1].strip()
    if not value_text or not unit:
        return None
    try:
        return Fraction(value_text), unit
    except (ValueError, ZeroDivisionError):
        return None


def infer_operation(worked: Task) -> Dict[str, object]:
    """Read the unique operation and units of one worked task.

    The operation is read by trying the four exact operations over the worked
    premises and keeping the one that reproduces the worked answer.  When no
    operation or more than one operation fits, the read is refused as not
    clear and the operation is not guessed.
    """
    worked_id = worked.id
    if len(worked.premises) != 2:
        return _refusal("law",
                        f"refused: worked task {worked_id} has "
                        f"{len(worked.premises)} premises where the pilot reads "
                        "two", str(len(worked.premises)), worked_id)
    names: List[str] = []
    units: List[str] = []
    values: List[Fraction] = []
    for name, value_text, unit, _origin in worked.premises:
        try:
            values.append(Fraction(value_text))
        except (ValueError, ZeroDivisionError):
            return _refusal("law",
                            f"refused: ground {name} of worked task "
                            f"{worked_id} is not a number", name, worked_id)
        names.append(name)
        units.append(unit)
    parsed = _parse_expected(worked.expected)
    if parsed is None:
        return _refusal("law",
                        f"refused: worked task {worked_id} has no readable "
                        "answer with a unit", worked.expected, worked_id)
    expected_value, output_unit = parsed
    a, b = values
    fits: List[Tuple[str, str, str]] = []
    for kind, label, _formula in _OPERATIONS:
        got = _apply(kind, a, b)
        if got is not None and got == expected_value:
            fits.append((kind, label.format(a=names[0], b=names[1]),
                         f"source {worked_id}"))
    if len(fits) != 1:
        labels = "; ".join(label for _kind, label, _w in fits)
        return _refusal("law",
                        f"refused: the operation of worked task {worked_id} is "
                        f"not clear: {len(fits)} operations fit its answer",
                        labels or "none fits", worked_id)
    kind, label, _w = fits[0]
    if worked.plan and label not in worked.plan:
        return _refusal("law",
                        f"refused: the plan of worked task {worked_id} does "
                        f"not name {label}", label, worked_id)
    return {"ok": True, "answer": worked.expected, "value": _render(expected_value),
            "operation": label, "kind": kind, "inputs": names, "units": units,
            "output_unit": output_unit, "source": worked_id,
            "plan": list(worked.plan), "precondition": None, "witness": "",
            "text": f"the operation of worked task {worked_id} is {label}, "
                    f"giving {output_unit}"}


def _render(value: Fraction) -> str:
    return dp.render(value)


def read_operation(worked_id: str = WORKED_ID) -> Dict[str, object]:
    """Read the operation and units of one worked task by its id."""
    worked = next((t for t in TASKS if t.id == worked_id), None)
    if worked is None:
        return _refusal("law", f"refused: no worked task named {worked_id!r}",
                        worked_id, worked_id)
    return infer_operation(worked)


def plan_analogy(text: str, worked_id: str = WORKED_ID) -> Dict[str, object]:
    """Answer one new declaration by the operation of one worked task.

    The new text is ``name=value unit; ... at question``.  The question must
    not ask for a law the planner already holds (the planner answers those).
    The premise names and units must match the worked task exactly, one for
    one; the values may be different numbers.  The same operation is then
    applied with exact fractions, and the answer carries the worked task's
    output unit.
    """
    worked = read_operation(worked_id)
    if not worked["ok"]:
        return worked
    try:
        task = dp.parse_declared(text)
    except ValueError as error:
        return _refusal("declaration", f"refused: {error}", "", worked_id)
    asked = dp._asked_law(task.question)
    if asked is not None:
        return _refusal(
            "law",
            f"refused: the question asks for {asked}, which the planner "
            "already holds; use plan_declared",
            asked, worked_id)
    names = [p[0] for p in task.premises]
    if len(names) != len(set(names)):
        return _refusal("law",
                        f"refused: the declaration repeats a premise name where "
                        f"worked task {worked_id} has one of each",
                        ", ".join(sorted(n for n in names if names.count(n) > 1)),
                        worked_id)
    by_name: Dict[str, Tuple[str, str]] = {p[0]: (p[1], p[2])
                                           for p in task.premises}
    inputs: List[str] = list(worked["inputs"])
    missing = [n for n in inputs if n not in by_name]
    extra = [n for n in names if n not in inputs]
    if missing or extra:
        parts = []
        if missing:
            parts.append("missing " + ", ".join(missing))
        if extra:
            parts.append("extra " + ", ".join(extra))
        return _refusal(
            "law",
            f"refused: the premises do not match worked task {worked_id}: "
            + "; ".join(parts),
            "; ".join(parts), worked_id)
    for name in inputs:
        if by_name[name][0] == "hole":
            return _refusal(
                "data",
                f"refused: {name} is a hole, so no answer is worked out",
                name, worked_id)
    worked_units = dict(zip(inputs, list(worked["units"])))
    for name in inputs:
        want = worked_units[name]
        got = by_name[name][1]
        if got != want:
            return _refusal(
                "unit",
                f"refused: {name} is in {got} where {want} is required by "
                f"worked task {worked_id}",
                got, worked_id)
    for name in inputs:
        if by_name[name][0] == "?":
            return _refusal(
                "unknowns",
                f"refused: {name} is not known, so no answer is worked out",
                name, worked_id)
    a = Fraction(by_name[inputs[0]][0])
    b = Fraction(by_name[inputs[1]][0])
    kind = str(worked["kind"])
    value = _apply(kind, a, b)
    if value is None:
        return _refusal(
            "data",
            f"refused: {inputs[1]} is zero, so no answer is defined",
            f"{inputs[1]}=0", worked_id)
    rendered = _render(value)
    answer = f"{rendered} {worked['output_unit']}"
    operation = str(worked["operation"])
    return {
        "ok": True,
        "answer": answer,
        "value": rendered,
        "operation": operation,
        "inputs": inputs,
        "units": list(worked["units"]),
        "output_unit": worked["output_unit"],
        "source": worked_id,
        "plan": ["read worked task " + worked_id,
                 "read " + " and ".join(inputs),
                 operation],
        "precondition": None,
        "witness": "",
        "text": f"answer {answer} by analogy with worked task {worked_id}: "
                f"{operation}",
    }
