"""``glm_universal.reasoning.wider_derivation`` -- run the wider benchmark under
the derive rule and record marks W1-W6.

*Created 2 January 2027 (Phase 613 measurement of `WIDER_DERIVATION_STUDY`).*

The 369 rows of :mod:`reasoning.wider_derivation_tasks` are put to the typed
planner unchanged, and every verdict is checked by a fresh interpreter under
the rule of :mod:`reasoning.derive_rule`: plain Python integers and
:class:`fractions.Fraction` only, no import of this package, and only the
row's declared premises on stdin.  Value rows compute the law's exact value
from the premises; refusal rows name the precondition the declared defect
fails first.

Marks W1-W6 are those declared in `studies/WIDER_DERIVATION_STUDY.md` §4.
A missed mark stays missed and a confident-wrong answer is named row by row.
No float is constructed anywhere (D7); the fixed planner, the fixed 30-task
key and `derive_tasks` are read, never edited.
"""
from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from . import derive_rule as rule
from . import wider_derivation_tasks as T
from .derivation_planner import (KIND_TO_PRECONDITION, LAWS as PLANNER_LAWS,
                                 _names, plan_task)
from .exactness import module_certain_float_divisions, module_float_sites

__all__ = [
    "VALUE_SCRIPTS", "records", "checked", "rows", "wider_derivation_report",
    "report", "main",
]

#: Read one premise's exact numeric token, e.g. ``"19 N"`` -> ``Fraction(19)``.
_PRE = ("def num(k):\n"
        "    return Fraction(p[k].split()[0])\n")


def _slug(name: str) -> str:
    return name.strip().lower().replace(" ", "_")


#: The value re-derivation of each wider law: the law's own formula over the
#: row's declared premises, never the answer key.
VALUE_SCRIPTS: Dict[str, str] = {
    "amount": "value = num('mass') / num('molar_mass')",
    "efficiency": "value = num('useful_energy') / num('total_energy')",
    "mechanical advantage": "value = num('load') / num('effort')",
    "spring constant": "value = num('force') / num('extension')",
    "extension": "value = num('force') / num('spring_constant')",
    "flow rate": "value = num('volume') / num('time')",
    "heat": "value = num('mass') * num('specific_heat') * num('temperature_change')",
    "latent heat": "value = num('mass') * num('specific_latent_heat')",
    "temperature change": "value = num('heat') / (num('mass') * num('specific_heat'))",
    "heat capacity": "value = num('mass') * num('specific_heat')",
    "specific heat": "value = num('heat') / (num('mass') * num('temperature_change'))",
    "efficiency ceiling": "value = 1 - num('cold_temperature') / num('hot_temperature')",
    "area": "value = num('width') * num('height')",
    "height": "value = num('area') / num('width')",
    "width": "value = num('area') / num('height')",
    "perimeter": "value = 2 * (num('width') + num('height'))",
    "force": "value = num('mass') * num('acceleration')",
    "pressure": "value = num('force') / num('area')",
    "work": "value = num('force') * num('distance')",
    "distance": "value = num('work') / num('force')",
    "power": "value = num('work') / num('time')",
    "time": "value = num('work') / num('power')",
    "momentum": "value = num('mass') * num('velocity')",
    "velocity": "value = num('momentum') / num('mass')",
    "kinetic energy": "value = num('mass') * num('velocity') * num('velocity') / 2",
    "potential energy": "value = num('mass') * num('gravity') * num('height')",
    "elastic energy": "value = num('spring_constant') * num('extension') * num('extension') / 2",
    "impulse": "value = num('force') * num('time')",
    "acceleration": "value = num('velocity') / num('time')",
    "charge": "value = num('current') * num('time')",
    "voltage": "value = num('current') * num('resistance')",
    "energy": "value = num('power') * num('time')",
    "frequency": "value = 1 / num('period')",
    "period": "value = 1 / num('frequency')",
    "wavelength": "value = num('speed') / num('frequency')",
    "resistance": "value = num('voltage') / num('current')",
    "current": "value = num('voltage') / num('resistance')",
    "weight": "value = num('mass') * num('gravity')",
    "gravity": "value = num('weight') / num('mass')",
    "mass": "value = num('density') * num('volume')",
    "volume": "value = num('mass') / num('density')",
}


def _exact(answer: str) -> Fraction:
    """The answer key's exact token: ``"3 mol"`` is ``3``."""
    return Fraction(answer.split()[0])


def _premises(task: T.WiderTask) -> Dict[str, str]:
    """The row's declared premises as ``"<value> <unit>"`` text.

    A repeated premise (the contradictory-given row) keeps its second entry
    under a ``#2`` key, so both declared values reach the fresh interpreter.
    """
    out: Dict[str, str] = {}
    seen: Dict[str, int] = {}
    for name, value, unit, _source in task.premises:
        key = _slug(name)
        seen[key] = seen.get(key, 0) + 1
        if seen[key] > 1:
            key = f"{key}#{seen[key]}"
        out[key] = f"{value} {unit}"
    if task.kind == "contradictory-given":
        out["_repeat"] = _slug(task.premises[0][0])
    if task.kind == "wrong-law":
        out["named_law"] = "speed = distance / time"
        out["asked_law"] = task.law
        out["given"] = ",".join(
            _slug(name) for name, _v, _u, _s in task.premises)
    return out


def _underdetermined_script(task: T.WiderTask) -> str:
    keys = [_slug(name) for name in T.REQUIRED[task.law][:2]]
    check = " or ".join(f"p[{key!r}].split()[0] != '?'" for key in keys)
    return _PRE + (f"if {check}:\n"
                   "    raise SystemExit('the premises are not two unknowns')\n"
                   "precondition = 'unknowns'\n")


def _missing_script(task: T.WiderTask) -> str:
    key = _slug(T.REQUIRED[task.law][0])
    return _PRE + (f"if p[{key!r}].split()[0] != 'hole':\n"
                   "    raise SystemExit('the premise is not a hole')\n"
                   "precondition = 'data'\n")


def _wrong_unit_script(task: T.WiderTask) -> str:
    name, wrong, law_unit = T.WRONG_UNITS[task.law]
    key = _slug(name)
    return _PRE + (f"if p[{key!r}].split()[1] != {wrong!r}:\n"
                   f"    raise SystemExit('the premise is not in {wrong}')\n"
                   f"if p[{key!r}].split()[0] in ('hole', '?'):\n"
                   "    raise SystemExit('the premise is not a value')\n"
                   "precondition = 'unit'\n")


_WRONG_LAW = _PRE + (
    "if p['named_law'] != 'speed = distance / time':\n"
    "    raise SystemExit('the named law is not the one checked here')\n"
    "if p['asked_law'] == 'speed':\n"
    "    raise SystemExit('the asked law is the named law')\n"
    "given = set(p['given'].split(','))\n"
    "if {'distance', 'time'} <= given:\n"
    "    raise SystemExit('the named law could relate the premises')\n"
    "precondition = 'law'\n"
)


_CONTRADICTION = _PRE + (
    "key = p['_repeat']\n"
    "dup = key + '#2'\n"
    "if key not in p or dup not in p:\n"
    "    raise SystemExit('the repeated premise is not declared twice')\n"
    "first, second = p[key].split(), p[dup].split()\n"
    "if first[1] != second[1] or Fraction(first[0]) == Fraction(second[0]):\n"
    "    raise SystemExit('the repeated premise does not conflict')\n"
    "precondition = 'data'\n"
)


def _refusal_script(task: T.WiderTask) -> str:
    if task.kind == "underdetermined":
        return rule._refusal_script(_underdetermined_script(task))
    if task.kind == "missing-data":
        return rule._refusal_script(_missing_script(task))
    if task.kind == "wrong-unit":
        return rule._refusal_script(_wrong_unit_script(task))
    if task.kind == "wrong-law":
        return rule._refusal_script(_WRONG_LAW)
    if task.kind == "contradictory-given":
        return rule._refusal_script(_CONTRADICTION)
    raise rule.RuleError(f"{task.id}: no refusal script for kind {task.kind!r}")


def records() -> Tuple[rule.Derivation, ...]:
    """One fresh-interpreter record per row, in declaration order."""
    out: List[rule.Derivation] = []
    for task in T.TASKS:
        produced_by = f"derivation_planner row {task.id}"
        premises = _premises(task)
        if task.kind == "solvable":
            out.append(rule.Derivation(
                id=f"wider-{task.id}", claim=task.question,
                value=_exact(task.expected), premises=premises,
                produced_by=produced_by,
                rederive=rule._script(_PRE + VALUE_SCRIPTS[task.law])))
            continue
        refuses = ("data" if task.kind == "contradictory-given"
                   else KIND_TO_PRECONDITION[task.kind])
        out.append(rule.Derivation(
            id=f"wider-{task.id}", claim=task.question, value=None,
            premises=premises, produced_by=produced_by,
            rederive=_refusal_script(task), refuses=refuses))
    return tuple(out)


_CHECKED: Optional[Tuple[rule.Result, ...]] = None
_ROWS: Optional[Tuple[Tuple[T.WiderTask, Dict[str, object]], ...]] = None
_REPORT: Optional[Dict[str, object]] = None


def checked(refresh: bool = False) -> Tuple[rule.Result, ...]:
    """Every row checked once by a fresh interpreter."""
    global _CHECKED
    if _CHECKED is None or refresh:
        _CHECKED = rule.ledger(records())
    return _CHECKED


def rows(refresh: bool = False) -> Tuple[Tuple[T.WiderTask, Dict[str, object]], ...]:
    """Every row's planner verdict, computed once."""
    global _ROWS
    if _ROWS is None or refresh:
        _ROWS = tuple((task, plan_task(task)) for task in T.TASKS)
    return _ROWS


def _float_sites() -> Dict[str, Dict[str, object]]:
    return {
        "wider_derivation_tasks":
            module_float_sites(Path(T.__file__)),
        "wider_derivation":
            module_float_sites(Path(__file__)),
    }


def wider_derivation_report(refresh: bool = False) -> Dict[str, object]:
    """The marks W1-W6 of `studies/WIDER_DERIVATION_STUDY.md` §4."""
    global _REPORT
    if _REPORT is not None and not refresh:
        return _REPORT
    if refresh:
        checked(True)
        rows(True)
    got_by_id = {task.id: got for task, got in rows()}
    fresh_by_id = {item.id: item for item in checked()}
    base_by_id = {task.id: task for task in T.BASE_TASKS}

    def fresh(task: T.WiderTask) -> rule.Result:
        return fresh_by_id[f"wider-{task.id}"]

    value_rows = [task for task in T.TASKS if task.kind == "solvable"]
    control_rows = [task for task in T.TASKS
                    if task.kind in KIND_TO_PRECONDITION]
    contra_rows = [task for task in T.TASKS
                   if task.kind == "contradictory-given"]
    solvable_base = [task for task in T.TASKS
                     if task.variant == "base" and task.kind == "solvable"]
    control_base = [task for task in T.TASKS
                    if task.variant == "base" and task.kind in KIND_TO_PRECONDITION]

    problems = list(T.check())
    missing_laws = [law for law in T.WIDER_LAWS if law not in PLANNER_LAWS]
    if missing_laws:
        problems.append("laws not in the planner: " + ", ".join(missing_laws))
    leaks = [problem for problem in problems if "leaks" in problem]
    float_sites = _float_sites()
    float_count = sum(len(sites) for sites in float_sites.values())
    variant_counts = {name: sum(1 for task in T.TASKS if task.variant == name)
                      for name in ("base", "paraphrase1", "paraphrase2",
                                   "irrelevant", "contradictory")}
    w1_holds = (not problems and float_count == 0
                and len(T.TASKS) == 369
                and len(set(task.id for task in T.TASKS)) == 369)
    marks: List[Dict[str, object]] = [{
        "mark": "W1",
        "says": "the benchmark holds: 41 solvable tasks over the 41 wider laws "
                "and 41 controls (10 underdetermined, 10 missing-data, 10 "
                "wrong-unit, 11 wrong-law), 82 base tasks; 369 rows with 0 "
                "missing or duplicate rows, 0 leaks and 0 float sites",
        "holds": w1_holds,
        "base_tasks": len(T.BASE_TASKS),
        "rows": len(T.TASKS),
        "variant_counts": variant_counts,
        "leaks": leaks,
        "float_sites": float_sites,
        "float_site_count": float_count,
        "problems": problems,
    }]

    exact = [task for task in solvable_base
             if got_by_id[task.id]["ok"]
             and got_by_id[task.id]["answer"] == task.expected]
    wrong = [task.id for task in solvable_base
             if got_by_id[task.id]["ok"]
             and got_by_id[task.id]["answer"] != task.expected]
    value_derived = [task for task in value_rows
                     if fresh(task).status == "derived"
                     and fresh(task).rederived == _exact(task.expected)]
    value_refused = [task.id for task in value_rows
                     if fresh(task).status != "derived"]
    value_wrong = [task.id for task in value_rows
                   if got_by_id[task.id]["ok"]
                   and got_by_id[task.id]["answer"] != task.expected]
    w2_holds = (len(exact) == 41 and not wrong and len(value_derived) == 164
                and not value_refused and not value_wrong)
    marks.append({
        "mark": "W2",
        "says": "all 41 solvable base tasks answered with the key's exact "
                "value, 0 wrong; all 164 value rows re-derived by a fresh "
                "interpreter (164/164 derived, 0 refused records); 0 "
                "confident-wrong answers in the value rows",
        "holds": w2_holds,
        "solvable_base_exact": len(exact), "solvable_base_of": len(solvable_base),
        "wrong_solvable_base": wrong,
        "value_rows": len(value_rows), "value_derived": len(value_derived),
        "value_refused": value_refused, "value_wrong": value_wrong,
    })

    held = []
    for task in control_base:
        got = got_by_id[task.id]
        expected = KIND_TO_PRECONDITION[task.kind]
        named = _names(str(got.get("witness", "")), task.first_unmet)
        if (not got["ok"] and got.get("precondition") == expected and named):
            held.append(task.id)
    answered_controls = [task.id for task in control_base if got_by_id[task.id]["ok"]]
    fresh_held = [task.id for task in control_base
                  if fresh(task).status == "held"
                  and fresh(task).precondition == KIND_TO_PRECONDITION[task.kind]]
    w3_holds = (len(held) == 41 and len(fresh_held) == 41
                and not answered_controls)
    marks.append({
        "mark": "W3",
        "says": "all 41 controls refused by the planner at their own first "
                "unmet precondition with the witness named (41/41 held), and "
                "by the fresh interpreter (41/41 held), 0 controls answered",
        "holds": w3_holds,
        "held": len(held), "of": len(control_base),
        "fresh_held": len(fresh_held),
        "answered_controls": answered_controls,
        "misses": [task.id for task in control_base if task.id not in held],
    })

    paraphrase = [task for task in T.TASKS
                  if task.variant in ("paraphrase1", "paraphrase2")]
    para_value = [task for task in paraphrase if task.kind == "solvable"]
    para_control = [task for task in paraphrase if task.kind != "solvable"]
    para_value_ok = []
    para_value_wrong = []
    para_value_refused_records = []
    for task in para_value:
        got = got_by_id[task.id]
        if got["ok"] and got["answer"] == task.expected:
            para_value_ok.append(task.id)
        elif got["ok"]:
            para_value_wrong.append(task.id)
        if not (fresh(task).status == "derived"
                and fresh(task).rederived == _exact(task.expected)):
            para_value_refused_records.append(task.id)
    para_control_ok = []
    moved = []
    para_control_fresh_lost = []
    for task in para_control:
        got = got_by_id[task.id]
        base_got = got_by_id[task.base_id]
        same = (not got["ok"]
                and got.get("precondition") == base_got.get("precondition")
                and got.get("witness") == base_got.get("witness"))
        if same:
            para_control_ok.append(task.id)
        elif (not got["ok"]
              and got.get("precondition") != base_got.get("precondition")):
            moved.append(task.id)
        if not (fresh(task).status == "held"
                and fresh(task).precondition == base_got.get("precondition")):
            para_control_fresh_lost.append(task.id)
    para_agree = len(para_value_ok) + len(para_control_ok)
    w4_holds = (para_agree == 164 and not para_value_wrong and not moved
                and not para_value_refused_records
                and not para_control_fresh_lost
                and len(para_value_ok) == 82 and len(para_control_ok) == 82)
    marks.append({
        "mark": "W4",
        "says": "both paraphrases of every base task keep the base verdict: "
                "82/82 solvable paraphrase rows exact and re-derived, 82/82 "
                "control paraphrase rows keep the precondition and witness "
                "and are held; 164/164 rows agree",
        "holds": w4_holds,
        "rows": len(paraphrase), "agree": para_agree,
        "solvable_rows": len(para_value), "solvable_agree": len(para_value_ok),
        "wrong_values": para_value_wrong,
        "refused_records": para_value_refused_records,
        "control_rows": len(para_control), "control_agree": len(para_control_ok),
        "moved_preconditions": moved,
        "control_fresh_lost": para_control_fresh_lost,
    })

    irrelevant = [task for task in T.TASKS if task.variant == "irrelevant"]
    irr_value = [task for task in irrelevant if task.kind == "solvable"]
    irr_control = [task for task in irrelevant if task.kind != "solvable"]
    irr_value_ok = []
    irr_value_wrong = []
    irr_value_refused = []
    for task in irr_value:
        got = got_by_id[task.id]
        if got["ok"] and got["answer"] == task.expected:
            irr_value_ok.append(task.id)
        elif got["ok"]:
            irr_value_wrong.append(task.id)
        if not (fresh(task).status == "derived"
                and fresh(task).rederived == _exact(task.expected)):
            irr_value_refused.append(task.id)
    irr_control_ok = []
    irr_answered = []
    irr_moved = []
    irr_fresh_lost = []
    for task in irr_control:
        got = got_by_id[task.id]
        base_got = got_by_id[task.base_id]
        if got["ok"]:
            irr_answered.append(task.id)
        same = (not got["ok"]
                and got.get("precondition") == base_got.get("precondition")
                and got.get("witness") == base_got.get("witness"))
        if same:
            irr_control_ok.append(task.id)
        elif not got["ok"]:
            irr_moved.append(task.id)
        if not (fresh(task).status == "held"
                and fresh(task).precondition == base_got.get("precondition")):
            irr_fresh_lost.append(task.id)
    irr_unchanged = len(irr_value_ok) + len(irr_control_ok)
    w5_holds = (irr_unchanged == 82 and not irr_value_wrong and not irr_answered
                and not irr_moved and not irr_value_refused and not irr_fresh_lost
                and len(irr_value_ok) == 41 and len(irr_control_ok) == 41)
    marks.append({
        "mark": "W5",
        "says": "the irrelevant-given variant keeps every base verdict: "
                "41/41 solvable rows exact and re-derived, 41/41 control rows "
                "unchanged and held; 82/82 rows unchanged",
        "holds": w5_holds,
        "rows": len(irrelevant), "unchanged": irr_unchanged,
        "solvable_agree": len(irr_value_ok), "wrong_values": irr_value_wrong,
        "refused_records": irr_value_refused,
        "control_agree": len(irr_control_ok), "answered_controls": irr_answered,
        "moved_preconditions": irr_moved, "control_fresh_lost": irr_fresh_lost,
    })

    contra_held = []
    contra_answered = []
    contra_misses = []
    for task in contra_rows:
        got = got_by_id[task.id]
        named = _names(str(got.get("witness", "")), task.first_unmet)
        ok = (not got["ok"] and got.get("precondition") == "data" and named)
        if ok:
            contra_held.append(task.id)
        if got["ok"]:
            contra_answered.append(task.id)
        if not ok:
            contra_misses.append({
                "id": task.id, "answered": bool(got["ok"]),
                "answer": str(got.get("answer", "")),
                "precondition": str(got.get("precondition") or ""),
                "repeated": task.premises[0][0],
            })
    contra_fresh_held = [task.id for task in contra_rows
                         if fresh(task).status == "held"
                         and fresh(task).precondition == "data"]
    w6_holds = (len(contra_held) == 41 and not contra_answered
                and len(contra_fresh_held) == 41)
    marks.append({
        "mark": "W6",
        "says": "the contradictory-given variant of every solvable task is "
                "refused at the data precondition with the repeated premise "
                "named (41/41 held), 0 answered with a value, and the fresh "
                "interpreter re-derives the conflict (41/41)",
        "holds": w6_holds,
        "held": len(contra_held), "of": len(contra_rows),
        "answered": contra_answered,
        "fresh_conflict_derived": len(contra_fresh_held),
        "misses": contra_misses,
    })

    confident_wrong: List[Dict[str, object]] = [
        {"id": task.id, "kind": task.kind,
         "answer": str(got_by_id[task.id].get("answer", "")),
         "expected": task.expected}
        for task in value_rows
        if got_by_id[task.id]["ok"]
        and got_by_id[task.id]["answer"] != task.expected
    ]
    confident_wrong.extend(
        {"id": task.id, "kind": task.kind,
         "answer": str(got_by_id[task.id].get("answer", "")),
         "expected": task.expected}
        for task in T.TASKS
        if task.kind != "solvable" and got_by_id[task.id]["ok"]
    )
    summary = rule.summarise(checked())
    report: Dict[str, object] = {
        "marks": marks,
        "marks_met": [m["mark"] for m in marks if m["holds"]],
        "marks_missed": [m["mark"] for m in marks if not m["holds"]],
        "marks_holds": all(bool(m["holds"]) for m in marks),
        "confident_wrong": confident_wrong,
        "benchmark_holds": (all(bool(m["holds"]) for m in marks)
                            and not confident_wrong),
        "rows": len(T.TASKS),
        "fresh": summary,
        "marks_of": len(marks),
        "held_checks_run": False,
        "lean_verified": False,
    }
    _REPORT = report
    return report


def report() -> str:
    """The wider benchmark as text: one line per mark and the counts."""
    got = wider_derivation_report()
    lines = [
        f"WIDER DERIVATION (D24)  {len(got['marks_met'])} of {got['marks_of']} "
        f"marks met; {got['rows']} rows; fresh derived "
        f"{got['fresh']['derived']}, held {got['fresh']['held']}, refused "
        f"{got['fresh']['refused']}; confident-wrong "
        f"{len(got['confident_wrong'])}"
    ]
    for mark in got["marks"]:
        status = "met   " if mark["holds"] else "MISSED"
        lines.append(f"  [{status}] {mark['mark']}: {mark['says']}")
    if got["confident_wrong"]:
        ids = [row["id"] for row in got["confident_wrong"]]
        lines.append("  confident-wrong rows: " + ", ".join(ids))
    return "\n".join(lines)


def main() -> int:
    print(report())
    return 0 if wider_derivation_report()["benchmark_holds"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
