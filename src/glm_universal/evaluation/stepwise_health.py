"""``glm_universal.evaluation.stepwise_health`` -- the Stepwise Planner
health check.

Created 22 December 2026 (Phase 472, ``studies/STEPWISE_HEALTH_STUDY.md``).

A small declared set across easy, medium and complex bands, two odd stress
questions, four refusals and one other multi-step path (the Python-dialect
loop that calls the planner as a value).  Each question runs in a fresh
interpreter; the report records the steps taken, the declared tools used,
the branch recovery and the refusals.  No float is built here.
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
from dataclasses import dataclass, field
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..reasoning.exact_forms import decimal

__all__ = [
    "HealthQuestion", "QUESTIONS", "PASS_MARK", "SHARE_PLACES",
    "ask_question", "stepwise_health_report", "tally", "render",
    "store_path", "save", "load", "main",
]

SHARE_PLACES = 2

#: The package root path (``src/glm_universal``).
PACKAGE_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class HealthQuestion:
    key: str
    band: str
    path: str
    question: str
    kind: str                       # "stepwise" or "python"
    outcome: str                    # "answer" or "refuse"
    expected_value: str = ""
    expected_steps: int = 0
    expected_ops: Tuple[str, ...] = ()
    tools: Mapping[str, int] = field(default_factory=dict)
    branch: str = ""
    refusal_name: str = ""
    reason_words: Tuple[str, ...] = ()


def _s(key: str, band: str, path: str, question: str, value: str,
       steps: int, ops: Tuple[str, ...], tools: Mapping[str, int]
       ) -> HealthQuestion:
    return HealthQuestion(key, band, path, question, "stepwise", "answer",
                          expected_value=value, expected_steps=steps,
                          expected_ops=ops, tools=dict(tools))


def _p(key: str, band: str, path: str, question: str, value: str,
       steps: int) -> HealthQuestion:
    return HealthQuestion(key, band, path, question, "python", "answer",
                          expected_value=value, expected_steps=steps)


def _r(key: str, band: str, question: str, name: str, words: Tuple[str, ...]
       ) -> HealthQuestion:
    return HealthQuestion(key, band, "Stepwise refusal", question, "stepwise",
                          "refuse", refusal_name=name, reason_words=words)


#: The 11 questions declared in STEPWISE_HEALTH_STUDY §2.
QUESTIONS: Tuple[HealthQuestion, ...] = (
    _s("E1", "easy", "Stepwise composition",
       "what is the atomic number of copper, then multiply it by 3, then "
       "is it prime",
       "not prime", 4, ("lookup", "literal", "mul", "prime"), {}),
    _s("E2", "easy (odd stress)", "Stepwise conditional + tool verdict",
       "if 0xff is reachable from 0x0, the number of gate moves from 0x0 to "
       "0xff, otherwise the number of gate moves from 0x7 to 0x3 plus 1",
       "2", 5, ("planned", "planned", "literal", "add", "choose"),
       {"gates": 2}),
    _s("M1", "medium", "Stepwise narrative",
       "given voltage = 12 and resistance = 4, find the power, then the "
       "current",
       "36", 4, ("given", "given", "axiom", "axiom"), {}),
    _s("M2", "medium (odd stress)", "Stepwise conditional + tool value test",
       "if the number of gate moves from 0x7 to 0x3 is equal to 1, the "
       "atomic number of copper, otherwise -1",
       "29", 3, ("planned", "lookup", "choose"), {"gates": 1}),
    _s("C1", "complex", "Stepwise search loop",
       "the first convergent of pi whose denominator is above 1000",
       "103993/33102", 13,
       ("literal", "planned", "compare", "planned", "compare", "planned",
        "compare", "planned", "compare", "planned", "compare", "planned",
        "first"),
       {"convergent": 6}),
    _s("C2", "complex (odd stress)", "Stepwise conditional + search loop",
       "if 0xff is reachable from 0x0, 1, otherwise the first convergent of "
       "pi whose denominator is above 1000",
       "103993/33102", 15,
       ("planned", "literal", "planned", "compare", "planned", "compare",
        "planned", "compare", "planned", "compare", "planned", "compare",
        "planned", "first", "choose"),
       {"gates": 1, "convergent": 6}),
    _p("P1", "medium", "Python dialect planner loop",
       'what is the value of `ask("the atomic number of iron") + '
       'ask("the atomic number of gold")`',
       "Fraction(105, 1)", 4),
    _r("R1", "easy",
       "what is the atomic number of iron plus the atomic number of "
       "unobtainium", "UNKNOWN_STEP", ("unobtainium",)),
    _r("R2", "medium",
       "if 0xff is reachable from 0x0, 1, otherwise the number of gate "
       "moves from 0x0 to 0xff", "UNKNOWN_STEP", ("not reachable",)),
    _r("R3", "medium",
       "given voltage = 12, current = 2 and resistance = 4, what is the "
       "power", "INCONSISTENT_GIVENS", ("w1",)),
    _r("R4", "complex",
       "the first convergent of 22/7 whose denominator is above 100",
       "UNKNOWN_STEP", ("rational",)),
)

#: The pass mark declared before the stored run.
PASS_MARK: Dict[str, int] = {
    "answerable_at_least": 7,
    "refusals_at_least": 4,
    "wrong_at_most": 0,
    "of": 11,
}


def _probe(key: str, timeout: int = 120) -> Dict[str, object]:
    """Run one question in a fresh interpreter and return its record."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PACKAGE_ROOT.parent)
    try:
        proc = subprocess.run(
            [sys.executable, "-m",
             "glm_universal.evaluation.stepwise_health", "--probe", key],
            cwd=str(PACKAGE_ROOT.parent), env=env, capture_output=True,
            text=True, timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"error": f"timeout after {timeout}s"}
    line = ""
    for candidate in proc.stdout.splitlines():
        if candidate.startswith("{"):
            line = candidate
    if not line:
        tail = (proc.stderr.strip().splitlines() or ["no stderr"])[-1]
        return {"error": f"exit {proc.returncode}: {tail}"}
    got = json.loads(line)
    got["error"] = ""
    return got


def _run_probe(key: str) -> Dict[str, object]:
    """The worker side of :func:`_probe`, inside the fresh interpreter."""
    from ..reasoning import stepwise_script as ss
    from ..runtime import router, stepwise as sw
    from ..runtime.session import GeometricSession

    item = next(q for q in QUESTIONS if q.key == key)
    session = GeometricSession()
    if item.kind == "python":
        sol = router.ask_routed(session, item.question)
        return {
            "key": key, "answered": bool(sol.ok),
            "answer": str(sol.answer if sol.ok else sol.error),
            "steps": [{"label": s.label, "language": s.language,
                       "mathematics": s.mathematics} for s in sol.steps],
            "route_steps": len(sol.steps),
            "surface": str((sol.payload or {}).get("surface", "")),
        }
    a = sw.answer(session, item.question)
    steps: List[Dict[str, object]] = []
    chain_ok = False
    if a.chain is not None:
        chain_ok, _notes = ss.chain_check(a.chain)
        for st in a.chain.steps:
            steps.append({
                "index": st.index, "op": st.op, "origin": st.origin,
                "label": st.label, "value": str(st.value),
                "computation": str(st.detail.get("computation", "")),
                "branch": str(st.detail.get("branch", "")),
            })
    ladder = a.ladder
    ladder_record: Dict[str, object] = {}
    if ladder is not None:
        ladder_record = {
            "drift": list(ladder.drift),
            "gated_lines": len(ladder.gated),
            "read": bool(ladder.read),
            "error": str(ladder.error or ""),
        }
    return {
        "key": key, "answered": a.answered, "verdict": a.verdict,
        "value": a.value, "refusal": a.refusal, "reason": a.reason,
        "steps": steps, "step_count": len(steps), "chain_ok": chain_ok,
        "ladder": ladder_record,
    }


def _tool_names(steps: Sequence[Mapping[str, object]]) -> Dict[str, int]:
    out: Dict[str, int] = {}
    for st in steps:
        comp = str(st.get("computation", ""))
        if comp.startswith("tool "):
            parts = comp.split()
            name = parts[1] if len(parts) > 1 else comp
            out[name] = out.get(name, 0) + 1
    return out


def _record(item: HealthQuestion, got: Mapping[str, object]
            ) -> Dict[str, object]:
    error = str(got.get("error") or "")
    row: Dict[str, object] = {
        "key": item.key, "band": item.band, "path": item.path,
        "question": item.question, "outcome": item.outcome,
        "expected_value": item.expected_value,
        "expected_steps": item.expected_steps,
        "expected_ops": list(item.expected_ops),
        "expected_tools": dict(item.tools),
        "branch": item.branch, "refusal_name": item.refusal_name,
        "reason_words": list(item.reason_words),
        "error": error,
    }
    if error:
        row.update({"verdict": "wrong", "detail": "probe error"})
        return row
    if item.outcome == "answer" and item.kind == "python":
        steps = list(got.get("steps") or [])
        text = str(got.get("answer") or "")
        row.update({
            "answer": text, "answered": bool(got.get("answered")),
            "steps": steps, "step_count": int(got.get("route_steps") or 0),
            "surface": str(got.get("surface") or ""),
        })
        ok = (bool(got.get("answered")) and text == item.expected_value
              and int(got.get("route_steps") or 0) == item.expected_steps)
        row["verdict"] = "correct" if ok else "wrong"
        row["detail"] = ("value and steps as declared" if ok else
                         "value or steps differ from the declared answer")
        return row
    if item.outcome == "answer":
        steps = list(got.get("steps") or [])
        ops = [str(s.get("op", "")) for s in steps]
        tools = _tool_names(steps)
        origins = [str(s.get("origin", "")) for s in steps]
        branches = [str(s.get("branch", "")) for s in steps
                    if str(s.get("branch", ""))]
        row.update({
            "verdict": str(got.get("verdict", "")),
            "value": str(got.get("value", "")),
            "answered": bool(got.get("answered")),
            "steps": steps, "step_count": int(got.get("step_count") or 0),
            "ops": ops, "tools": tools, "origins": origins,
            "branches": branches, "chain_ok": bool(got.get("chain_ok")),
            "ladder": dict(got.get("ladder") or {}),
        })
        problems: List[str] = []
        if got.get("verdict") != "answered":
            problems.append(f"verdict {got.get('verdict')!r}")
        if str(got.get("value", "")) != item.expected_value:
            problems.append("value differs")
        if int(got.get("step_count") or 0) != item.expected_steps:
            problems.append("step count differs")
        if tuple(ops) != item.expected_ops:
            problems.append("operation sequence differs")
        if tools != dict(item.tools):
            problems.append("tool steps differ")
        if item.branch:
            if item.branch not in branches:
                problems.append("declared branch not chosen")
            if len(branches) != 1:
                problems.append("more than one branch chosen")
        if item.key == "M1":
            if "deferred" not in origins or "moved earlier" not in origins:
                problems.append("deferral origins missing")
            axiom_labels = [str(s.get("label", "")) for s in steps
                            if s.get("op") == "axiom"]
            if axiom_labels != ["current", "power"]:
                problems.append("deferred order differs")
        if item.key in ("C1", "C2"):
            if not steps or str(steps[-1].get("op")) not in ("first", "choose"):
                problems.append("loop did not end with first")
            compares = [s for s in steps if s.get("op") == "compare"]
            values = [str(s.get("value")) for s in compares]
            if values != ["False", "False", "False", "False", "True"]:
                problems.append("loop tests differ")
        row["problems"] = problems
        row["verdict"] = "correct" if not problems else "wrong"
        row["detail"] = ("answer, steps, tools and recovery as declared"
                         if not problems else "; ".join(problems))
        return row
    # a declared refusal
    reason = str(got.get("reason") or "")
    verdict = str(got.get("verdict") or "")
    name = str(got.get("refusal") or "")
    low = reason.lower()
    words_ok = all(word.lower() in low for word in item.reason_words)
    ok = (verdict == "refused" and name == item.refusal_name
          and words_ok and not got.get("answered"))
    row.update({
        "verdict": "correct" if ok else "wrong",
        "answered": bool(got.get("answered")),
        "refusal": name, "reason": reason,
        "detail": ("named refusal as declared" if ok else
                   f"refusal {name!r}: {reason[:160]}"),
    })
    return row


def ask_question(item: HealthQuestion, timeout: int = 120
                 ) -> Dict[str, object]:
    """Ask one question in a fresh interpreter and score it."""
    return _record(item, _probe(item.key, timeout))


def _rate(part: int, whole: int) -> Dict[str, object]:
    if whole == 0:
        return {"fraction": "0/0", "percent": "0.00", "of": 0}
    return {"fraction": f"{part}/{whole}",
            "percent": decimal(Fraction(part, whole) * 100, SHARE_PLACES),
            "of": whole}


def tally(rows: Sequence[Mapping[str, object]],
          controls: Optional[Mapping[str, object]] = None
          ) -> Dict[str, object]:
    """The per-question verdicts, step/tool summaries and pass mark."""
    answerable = [r for r in rows if r["outcome"] == "answer"]
    refusals = [r for r in rows if r["outcome"] == "refuse"]
    good_answers = sum(1 for r in answerable if r["verdict"] == "correct")
    good_refusals = sum(1 for r in refusals if r["verdict"] == "correct")
    wrong = sum(1 for r in rows if r["verdict"] != "correct")
    stepwise = [r for r in answerable if r["question"] and
                r["path"].startswith("Stepwise")]
    gates_ok = all(bool(r.get("chain_ok")) and
                   bool((r.get("ladder") or {}).get("gated_lines")) and
                   not (r.get("ladder") or {}).get("drift")
                   for r in stepwise)
    controls = dict(controls or {})
    passed = (good_answers >= PASS_MARK["answerable_at_least"]
              and good_refusals >= PASS_MARK["refusals_at_least"]
              and wrong <= PASS_MARK["wrong_at_most"]
              and gates_ok
              and all(bool(v) for v in controls.values()))
    return {
        "questions": len(rows),
        "answerable": len(answerable), "refused_expected": len(refusals),
        "answerable_correct": good_answers,
        "refusals_correct": good_refusals,
        "wrong": wrong,
        "rates": {
            "answerable-correct": _rate(good_answers, len(answerable)),
            "refusals-correct": _rate(good_refusals, len(refusals)),
            "confident-wrong": _rate(wrong, len(rows)),
        },
        "chains_gated": gates_ok,
        "controls": controls,
        "rows": [dict(r) for r in rows],
        "mismatches": [{"key": r["key"], "detail": r.get("detail", ""),
                        "question": r["question"]}
                       for r in rows if r["verdict"] != "correct"],
        "pass_mark": dict(PASS_MARK), "passed": passed,
    }


def _controls() -> Dict[str, object]:
    """Conservative control: a single question is unread by Stepwise."""
    from ..runtime import stepwise as sw
    from ..runtime.session import GeometricSession
    a = sw.answer(GeometricSession(), "what is the atomic number of iron")
    return {"single_question_unread": a.verdict == "unread"}


def stepwise_health_report(jobs: int = 1, timeout: int = 120
                           ) -> Dict[str, object]:
    """Ask the declared questions, each in a fresh interpreter."""
    rows = [ask_question(item, timeout) for item in QUESTIONS]
    return {"taken": date.today().isoformat(), "fresh": True, "jobs": jobs,
            **tally(rows, _controls())}


def store_path() -> Path:
    """The stored health-check report, under _derived."""
    return PACKAGE_ROOT / "_derived" / "stepwise_health_report.json"


def save(got: Mapping[str, object], path: Optional[Path] = None) -> Path:
    """Write the report, marked as stored rather than fresh."""
    target = Path(path) if path is not None else store_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    record = dict(got)
    record["fresh"] = False
    target.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                      encoding="utf-8")
    return target


def load(path: Optional[Path] = None) -> Optional[Dict[str, object]]:
    target = Path(path) if path is not None else store_path()
    try:
        got = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(got, dict) or "rows" not in got:
        return None
    return got


def render(got: Mapping[str, object]) -> str:
    taken = str(got.get("taken") or "")
    how = "taken now" if got.get("fresh") else "read from the stored report"
    lines: List[str] = [
        "the Stepwise Planner health check, declared multi-step questions",
        f"{how}{', ' + taken if taken else ''} -- every question ran in a "
        "fresh interpreter",
        f"{got['questions']} questions ({got['answerable']} answerable, "
        f"{got['refused_expected']} refusals)",
    ]
    rates = got["rates"]
    lines.append(f"  {'answerable correct':<22} "
                 f"{rates['answerable-correct']['fraction']} "
                 f"({rates['answerable-correct']['percent']}%)")
    lines.append(f"  {'refusals named':<22} "
                 f"{rates['refusals-correct']['fraction']} "
                 f"({rates['refusals-correct']['percent']}%)")
    lines.append(f"  {'confident-wrong':<22} "
                 f"{rates['confident-wrong']['fraction']} "
                 f"({rates['confident-wrong']['percent']}%)")
    lines.append(f"  {'chains gated':<22} "
                 f"{'yes' if got['chains_gated'] else 'no'}")
    lines.append(f"  controls: {got['controls']}")
    lines.append("")
    lines.append("by question:")
    for row in got["rows"]:
        if row["outcome"] == "answer":
            extra = (f"steps {row.get('step_count')}, "
                     f"tools {row.get('tools', {})}")
        else:
            extra = f"refusal {row.get('refusal', '')}"
        lines.append(f"  {row['key']:<3} [{row['band']:<20}] "
                     f"{row['verdict']:<7} {extra}")
        if row.get("problems"):
            lines.append(f"      problems: {'; '.join(row['problems'])}")
    if got["mismatches"]:
        lines.append("")
        lines.append(f"not right: {len(got['mismatches'])}")
        for row in got["mismatches"]:
            lines.append(f"  {row['key']:<3} {row['question']}")
            lines.append(f"    {row['detail']}")
    else:
        lines.append("not right: none")
    lines.append(f"pass mark met: {'yes' if got['passed'] else 'no'}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--probe", metavar="KEY", default=None,
                        help="run one declared question and print JSON")
    parser.add_argument("--jobs", type=int, default=1,
                        help="kept for interface parity; runs sequentially")
    parser.add_argument("--timeout", type=int, default=120,
                        help="per-question timeout in seconds")
    parser.add_argument("--json", metavar="PATH", default=None,
                        help="write the whole report as JSON to PATH")
    parser.add_argument("--store", action="store_true",
                        help="write the report under _derived")
    args = parser.parse_args(argv)
    if args.probe:
        print(json.dumps(_run_probe(args.probe), sort_keys=True))
        return 0
    got = stepwise_health_report(jobs=args.jobs, timeout=args.timeout)
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
