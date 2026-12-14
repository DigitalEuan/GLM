"""``glm_universal.reasoning.derive_tasks`` -- the planner's thirty tasks put
under the derive rule, one record apiece.

*Created 14 December 2026 (Phase 272, step 2 of `studies/GLM_PATCH_REVIEW.md`,
directive D24). Last altered 14 December 2026 (one checked run serves the
report, the tally, `main` and the dashboard: thirty fresh interpreters are paid
once per process).*

What this does
--------------
:mod:`reasoning.derivation_planner` answers six solvable tasks and refuses
twenty-four controls, and reports that as marks K1 to K3.  Marks are the
planner's own report, so by the rule of D24 they may not enter the ledger: the
planner cannot be the interpreter that checks itself.

This module takes each of the thirty tasks and makes one record of the rule
:mod:`reasoning.derive_rule` holds:

* a **solvable** task claims a value.  The value is the planner's own answer,
  and the record refuses to build when that answer is not the task's answer
  key, so a drifted planner is named rather than counted.  A fresh interpreter
  then re-derives the value from the task's declared premises alone.
* a **control** task claims a refusal: that one named precondition fails
  first, so the premises give no value.  A fresh interpreter re-derives the
  refusal from the same premises, and the record is ``held`` only when it
  names the same precondition.

What the refusal records do and do not check
--------------------------------------------
They check the **declared premises**: that a hole is a hole, that two
quantities are unknown, that a unit is not the one the law takes, that the law
does not relate the quantities on the table.  They do not re-implement the
planner's code, so a planner bug that refused for a wrong reason would still
be held here if its verdict matched.  What the records do guard is the
declaration: a premise that changes silently, or a control whose first unmet
precondition moves, is caught.

No float on any path: the answers are parsed as :class:`fractions.Fraction`
and the premises travel as text (D7).
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, Optional, Tuple

from . import derive_rule as rule
from .derivation_planner import KIND_TO_PRECONDITION
from .derivation_tasks import TASKS

__all__ = ["records", "checked", "ledger", "tally", "report", "main"]

#: The helper every re-derivation script starts with: a premise as ``"150 m"``
#: reads its exact number.
_PRE = ("def num(k):\n"
        "    return Fraction(p[k].split()[0])\n")


def _slug(name: str) -> str:
    """A premise name as a key: ``"height a"`` becomes ``"height_a"``."""
    return name.strip().lower().replace(" ", "_")


def _premises(task) -> Dict[str, str]:
    """The task's own premises, as ``"<value> <unit>"`` text, plus the
    declarations a control's script needs (``_EXTRA``)."""
    out = {_slug(name): f"{value} {unit}"
           for name, value, unit, _source in task.premises}
    out.update(_EXTRA.get(task.id, {}))
    return out


def _exact(answer: str) -> Fraction:
    """The planner's answer text as an exact value: ``"6 m/s"`` is ``6``."""
    token = answer.split()[0]
    return Fraction(token)


#: The six solvable re-derivations.  Each works the value out from the declared
#: premises with ``Fraction`` arithmetic and no import of this package.
_VALUES: Dict[str, str] = {
    "S1": "value = num('distance') / num('time')\n",
    "S2": "value = num('mass') / num('volume')\n",
    "S3": "value = num('length') * num('factor')\n",
    "S4": ("a = num('height_a')\n"
           "b = num('height_b') * num('factor_cm')\n"
           "c = num('height_c') * num('factor_mm')\n"
           "value = max(a, b, c)\n"),
    "S5": ("formula = p['formula'].split()[0]\n"
           "counts = {}\n"
           "i = 0\n"
           "while i < len(formula):\n"
           "    symbol = formula[i]\n"
           "    i += 1\n"
           "    digits = ''\n"
           "    while i < len(formula) and formula[i].isdigit():\n"
           "        digits += formula[i]\n"
           "        i += 1\n"
           "    counts[symbol] = counts.get(symbol, 0) + int(digits or 1)\n"
           "value = counts['H'] * num('mass_h') + counts['O'] * num('mass_o')\n"),
    "S6": ("formula = p['formula'].split()[0]\n"
           "counts = {}\n"
           "i = 0\n"
           "while i < len(formula):\n"
           "    symbol = formula[i]\n"
           "    i += 1\n"
           "    digits = ''\n"
           "    while i < len(formula) and formula[i].isdigit():\n"
           "        digits += formula[i]\n"
           "        i += 1\n"
           "    counts[symbol] = counts.get(symbol, 0) + int(digits or 1)\n"
           "total = (counts['H'] * num('mass_h')\n"
           "         + counts['O'] * num('mass_o'))\n"
           "value = counts['O'] * num('mass_o') / total\n"),
}

#: The declarations a control's script reads: a missingness policy, whether a
#: conversion is licensed, the law on the table and the quantities it takes.
_EXTRA: Dict[str, Dict[str, str]] = {
    "U6": {"policy": "none declared"},
    "W1": {"conversion": "none licensed"},
    "W4": {"conversion": "none licensed"},
    "L1": {"law": "speed = distance / time", "given": "formula,mass_h,mass_o"},
    "L2": {"law": "density = mass / volume", "given": "distance,time"},
    "L3": {"law": "molar mass = sum of element masses", "given": "length,factor"},
    "L4": {"law": "a maximum over a column", "given": "height_a"},
    "L5": {"law": "a mass conversion", "given": "length,factor"},
    "L6": {"law": "the compound mass fraction", "given": "element,mass_o"},
}

#: The data control: one shared script, because a hole is a hole whatever it is.
_HOLE = ("holes = sorted(k for k, v in p.items() if v.split()[0] == 'hole')\n"
         "if not holes:\n"
         "    raise SystemExit('no premise is a hole')\n"
         "precondition = 'data'\n")

#: The twenty-four refusal re-derivations, one per control task.  Each names
#: the fact that makes its precondition fail, and fails loudly when the fact
#: has moved.
_REFUSALS: Dict[str, str] = {
    # -- underdetermined: more unknowns than equations ----------------------
    "U1": ("if p['distance'].split()[0] != '?' or p['time'].split()[0] != '?':\n"
           "    raise SystemExit('the premises are not two unknowns')\n"
           "precondition = 'unknowns'\n"),
    "U2": ("if p['mass_x'].split()[0] != '?' or p['mass_y'].split()[0] != '?':\n"
           "    raise SystemExit('the premises are not two unknowns')\n"
           "precondition = 'unknowns'\n"),
    "U3": ("if p['width'].split()[0] != '?' or p['height'].split()[0] != '?':\n"
           "    raise SystemExit('the premises are not two unknowns')\n"
           "precondition = 'unknowns'\n"),
    "U4": ("if (p['mass'].split()[0] != '?'\n"
           "        or p['acceleration'].split()[0] != '?'):\n"
           "    raise SystemExit('the premises are not two unknowns')\n"
           "precondition = 'unknowns'\n"),
    "U5": ("if p['factor'].split()[0] != '?' or p['length'].split()[1] != '?':\n"
           "    raise SystemExit('the factor or the unit is known')\n"
           "precondition = 'unknowns'\n"),
    "U6": ("if p['entry_b'].split()[0] != '?' or p['policy'].split()[0] != 'none':\n"
           "    raise SystemExit('the column is known, or a policy is declared')\n"
           "precondition = 'unknowns'\n"),

    # -- missing-data: a premise the plan needs is a hole -------------------
    "M1": _HOLE, "M2": _HOLE, "M3": _HOLE, "M4": _HOLE, "M5": _HOLE, "M6": _HOLE,

    # -- wrong-unit: the law does not take this unit ------------------------
    "W1": ("if (p['distance'].split()[1] != 'cm'\n"
           "        or p['conversion'].split()[0] != 'none'):\n"
           "    raise SystemExit('the distance is in the law unit, or a '\n"
           "                     'conversion is licensed')\n"
           "precondition = 'unit'\n"),
    "W2": ("if p['mass'].split()[1] != 'kg' or p['volume'].split()[1] != 'cm^3':\n"
           "    raise SystemExit('a premise is in the law unit')\n"
           "precondition = 'unit'\n"),
    "W3": ("for key in ('mass_h', 'mass_o'):\n"
           "    if p[key].split()[1] != 'kg/mol':\n"
           "        raise SystemExit('a mass is not in kg/mol')\n"
           "precondition = 'unit'\n"),
    "W4": ("units = {p['height_a'].split()[1], p['height_b'].split()[1],\n"
           "         p['height_c'].split()[1]}\n"
           "if units != {'m', 'cm', 'mm'}:\n"
           "    raise SystemExit('the column does not mix three units')\n"
           "if p['conversion'].split()[0] != 'none':\n"
           "    raise SystemExit('a conversion is licensed')\n"
           "precondition = 'unit'\n"),
    "W5": ("if p['factor'].split()[1] != 'cm/km':\n"
           "    raise SystemExit('the licensed factor gives m, not cm')\n"
           "precondition = 'unit'\n"),
    "W6": ("for key in ('mass_h', 'mass_o'):\n"
           "    if p[key].split()[1] != 'mol':\n"
           "        raise SystemExit('a mass is not in mol')\n"
           "precondition = 'unit'\n"),

    # -- wrong-law: the law does not relate these quantities ----------------
    "L1": ("if p['law'] != 'speed = distance / time':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if {'distance', 'time'} & set(p['given'].split(',')):\n"
           "    raise SystemExit('the law takes a quantity that is on the table')\n"
           "precondition = 'law'\n"),
    "L2": ("if p['law'] != 'density = mass / volume':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if {'mass', 'volume'} & set(p['given'].split(',')):\n"
           "    raise SystemExit('the law takes a quantity that is on the table')\n"
           "precondition = 'law'\n"),
    "L3": ("if p['law'] != 'molar mass = sum of element masses':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if {'formula', 'mass'} & set(p['given'].split(',')):\n"
           "    raise SystemExit('the law takes a quantity that is on the table')\n"
           "precondition = 'law'\n"),
    "L4": ("if p['law'] != 'a maximum over a column':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if len(p['given'].split(',')) > 1:\n"
           "    raise SystemExit('the column holds more than one entry')\n"
           "precondition = 'law'\n"),
    "L5": ("if p['law'] != 'a mass conversion':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if {'mass'} & set(p['given'].split(',')):\n"
           "    raise SystemExit('a mass is on the table')\n"
           "precondition = 'law'\n"),
    "L6": ("if p['law'] != 'the compound mass fraction':\n"
           "    raise SystemExit('the declared law is not the one checked here')\n"
           "if 'compound' in p['given'].split(','):\n"
           "    raise SystemExit('a compound is on the table, so the law applies')\n"
           "precondition = 'law'\n"),
}

_CACHE: Optional[Tuple[rule.Derivation, ...]] = None


def records() -> Tuple[rule.Derivation, ...]:
    """One record per task: the planner's answer or refusal, and its check.

    :raises rule.RuleError: when the planner no longer matches the task's own
        answer or first unmet precondition.  A drifted planner is named, never
        counted.
    """
    global _CACHE
    if _CACHE is not None:
        return _CACHE
    from .derivation_planner import run_all

    got = {row["task"].id: row["got"] for row in run_all()}
    out = []
    for task in TASKS:
        row = got[task.id]
        produced_by = f"derivation_planner task {task.id}"
        premises = _premises(task)
        if task.kind == "solvable":
            if not row.get("ok") or row.get("answer") != task.expected:
                raise rule.RuleError(
                    f"task {task.id}: the planner answered "
                    f"{row.get('answer')!r} where the key says "
                    f"{task.expected!r}")
            out.append(rule.Derivation(
                id=f"task-{task.id}", claim=task.question,
                value=_exact(task.expected), premises=premises,
                produced_by=produced_by,
                rederive=rule._script(_PRE + _VALUES[task.id])))
            continue
        first = KIND_TO_PRECONDITION[task.kind]
        if row.get("ok") or row.get("precondition") != first:
            raise rule.RuleError(
                f"task {task.id}: the planner refused at "
                f"{row.get('precondition')!r} where the task declares {first!r}")
        out.append(rule.Derivation(
            id=f"task-{task.id}", claim=task.question, value=None,
            premises=premises, produced_by=produced_by,
            rederive=rule._refusal_script(_PRE + _REFUSALS[task.id]),
            refuses=first))
    _CACHE = tuple(out)
    return _CACHE


#: The checked run: thirty fresh interpreters cost about four seconds, so one
#: run serves every reader -- the report, the tally, the dashboard and the
#: brief.  The records are immutable, so a second run would only repeat work.
_CHECKED: Optional[Tuple[rule.Result, ...]] = None


def checked() -> Tuple[rule.Result, ...]:
    """Every task record, checked once by a fresh interpreter apiece."""
    global _CHECKED
    if _CHECKED is None:
        _CHECKED = rule.ledger(records())
    return _CHECKED


def ledger() -> Tuple[rule.Result, ...]:
    """The checked run, for a caller that reads the rows (``checked`` does)."""
    return checked()


def tally() -> Dict[str, int]:
    """The three verdicts over the thirty tasks, from the one checked run."""
    return rule.summarise(checked())


def report() -> str:
    """The task ledger as text: one line per task, then the count."""
    rows = checked()
    got = rule.summarise(rows)
    out = [f"DERIVE TASKS (D24)  {got['derived']} of {got['of']} re-derived as "
           f"values; {got['held']} of {got['of'] - got['derived']} refusals "
           f"held; {got['refused']} refused"]
    for item in rows:
        out.append(f"  [{item.status:<7}] {item.id}: {item.detail}")
    return "\n".join(out)


def main() -> int:
    print(report())
    return 0 if tally()["refused"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
