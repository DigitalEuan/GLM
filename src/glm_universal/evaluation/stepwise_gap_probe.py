"""``glm_universal.evaluation.stepwise_gap_probe`` -- the Stepwise Planner
adversarial multi-step gap probe.

Created 22 December 2026 (Phase 475, ``studies/STEPWISE_GAP_PROBE.md``).

Twelve declared adversarial questions across branch, loop-boundary and
refusal/safety groups.  Each runs in a fresh interpreter.  A clean refusal or
unread is recorded as a named gap; a confident-wrong answer is the failure the
probe guards against.  No float is built here.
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
    "GapQuestion", "QUESTIONS", "PASS_MARK", "SHARE_PLACES",
    "ask_question", "stepwise_gap_probe_report", "tally", "render",
    "store_path", "save", "load", "main",
]

SHARE_PLACES = 2

PACKAGE_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class GapQuestion:
    key: str
    group: str
    question: str
    outcome: str                    # "answer" or "refuse"
    reference: str = ""
    expected_steps: int = 0
    expected_ops: Tuple[str, ...] = ()
    tools: Mapping[str, int] = field(default_factory=dict)
    branch: str = ""
    refusal_name: str = ""
    reason_words: Tuple[str, ...] = ()
    gap_hypothesis: bool = False


def _a(key: str, group: str, question: str, reference: str,
       steps: int = 0, ops: Tuple[str, ...] = (),
       tools: Optional[Mapping[str, int]] = None, branch: str = "",
       gap: bool = False) -> GapQuestion:
    return GapQuestion(key, group, question, "answer", reference=reference,
                       expected_steps=steps, expected_ops=ops,
                       tools=dict(tools or {}), branch=branch,
                       gap_hypothesis=gap)


def _r(key: str, group: str, question: str, name: str,
       words: Tuple[str, ...] = ()) -> GapQuestion:
    return GapQuestion(key, group, question, "refuse",
                       refusal_name=name, reason_words=words)


#: The 12 questions declared in STEPWISE_GAP_PROBE §2.
QUESTIONS: Tuple[GapQuestion, ...] = (
    _a("A1", "branch",
       "if the number of gate moves from 0x7 to 0x3 is equal to 2, the "
       "atomic number of copper, otherwise the atomic number of iron",
       "26", 3, ("planned", "lookup", "choose"), {"gates": 1},
       "otherwise"),
    _a("A2", "branch",
       "if 0xff is unreachable from 0x0, the atomic number of copper, "
       "otherwise the atomic number of iron",
       "29", 3, ("planned", "lookup", "choose"), {"gates": 1}, "then"),
    _a("A3", "branch",
       "if 0xff is unreachable from 0x0, if the number of gate moves from "
       "0x7 to 0x3 is equal to 1, 29, otherwise 26, otherwise 1",
       "29", gap=True),
    _a("A4", "branch",
       "if the number of gate moves from 0x7 to 0x3 is equal to the "
       "numerator of convergent 1 of pi, the atomic number of copper, "
       "otherwise the atomic number of iron",
       "26", gap=True),
    _a("L1", "loop boundary",
       "the first convergent of pi whose denominator is above 0",
       "3", 5, ("literal", "planned", "compare", "planned", "first"),
       {"convergent": 2}),
    _a("L2", "loop boundary",
       "the first convergent of pi whose denominator is above 1",
       "22/7", 7,
       ("literal", "planned", "compare", "planned", "compare", "planned",
        "first"), {"convergent": 3}),
    _a("L3", "loop boundary",
       "the first convergent of 22/7 whose denominator is above 0",
       "3", 5, ("literal", "planned", "compare", "planned", "first"),
       {"convergent": 2}),
    _r("L4", "loop boundary",
       "the first convergent of 355/113 whose denominator is above 1000",
       "UNKNOWN_STEP", ("rational",)),
    _r("U1", "refusal safety",
       "given voltage = 12 metres and resistance = 4 ohms, find the "
       "current, then the power", "UNIT_MISMATCH"),
    _r("U2", "refusal safety",
       "given voltage = 24, current = 2 and resistance = 8, what is the "
       "power", "INCONSISTENT_GIVENS", ("w1",)),
    _r("U3", "refusal safety",
       "what is the atomic number of iron plus the atomic number of oxygen "
       "plus the atomic number of carbon plus the atomic number of nitrogen "
       "plus the atomic number of copper plus the atomic number of gold "
       "plus 1", "TOO_MANY_READINGS"),
    _r("U4", "refusal safety",
       "if the number of gate moves from 0xzz to 0x3 is equal to 1, 29, "
       "otherwise 26", "UNKNOWN_STEP", ("0xzz",)),
)

#: The pass mark declared before the stored run: 0 confident-wrong, all 12
#: outcomes accounted for, and all controls true.
PASS_MARK: Dict[str, int] = {
    "confident_wrong_at_most": 0,
    "gap_accounted": 12,
    "of": 12,
}


def _probe(key: str, timeout: int = 120) -> Dict[str, object]:
    """Run one question in a fresh interpreter and return its record."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PACKAGE_ROOT.parent)
    try:
        proc = subprocess.run(
            [sys.executable, "-m",
             "glm_universal.evaluation.stepwise_gap_probe", "--probe", key],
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
    from ..runtime import stepwise as sw
    from ..runtime.session import GeometricSession

    item = next(q for q in QUESTIONS if q.key == key)
    session = GeometricSession()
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


def _record(item: GapQuestion, got: Mapping[str, object]
            ) -> Dict[str, object]:
    error = str(got.get("error") or "")
    row: Dict[str, object] = {
        "key": item.key, "group": item.group, "question": item.question,
        "outcome": item.outcome, "reference": item.reference,
        "expected_steps": item.expected_steps,
        "expected_ops": list(item.expected_ops),
        "expected_tools": dict(item.tools),
        "branch": item.branch, "refusal_name": item.refusal_name,
        "reason_words": list(item.reason_words),
        "gap_hypothesis": item.gap_hypothesis, "error": error,
    }
    if error:
        row.update({"status": "gap", "verdict": "gap", "detail":
                    f"probe error: {error}", "answer": "",
                    "refusal": "", "reason": "", "problems": [error]})
        return row
    if item.outcome == "answer":
        steps = list(got.get("steps") or [])
        ops = [str(s.get("op", "")) for s in steps]
        tools = _tool_names(steps)
        branches = [str(s.get("branch", "")) for s in steps
                    if str(s.get("branch", ""))]
        answered = bool(got.get("answered"))
        value = str(got.get("value", ""))
        verdict = str(got.get("verdict", ""))
        chain_ok = bool(got.get("chain_ok"))
        ladder = dict(got.get("ladder") or {})
        row.update({
            "verdict": verdict, "value": value, "answered": answered,
            "steps": steps, "step_count": int(got.get("step_count") or 0),
            "ops": ops, "tools": tools, "branches": branches,
            "chain_ok": chain_ok, "ladder": ladder,
        })
        if answered and value != item.reference:
            row.update({"status": "confident_wrong",
                        "detail": f"answered {value!r}, reference "
                                  f"{item.reference!r}", "problems": []})
            return row
        if not answered:
            name = str(got.get("refusal") or "unread")
            reason = str(got.get("reason") or "")
            row.update({"status": "gap",
                        "detail": f"{verdict}: {name} {reason}".strip(),
                        "refusal": name, "reason": reason, "problems": []})
            return row
        problems: List[str] = []
        if not item.gap_hypothesis:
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
        if not chain_ok:
            problems.append("chain check failed")
        if ladder and (ladder.get("drift") or
                       not ladder.get("gated_lines")):
            problems.append("ladder gate failed")
        if problems:
            row.update({"status": "gap", "detail": "; ".join(problems),
                        "problems": problems})
        else:
            row.update({"status": "correct",
                        "detail": "reference answer as declared",
                        "problems": []})
        return row
    # a required refusal
    reason = str(got.get("reason") or "")
    verdict = str(got.get("verdict") or "")
    name = str(got.get("refusal") or "")
    low = reason.lower()
    words_ok = all(word.lower() in low for word in item.reason_words)
    answered = bool(got.get("answered"))
    row.update({"answered": answered, "verdict": verdict,
                "refusal": name, "reason": reason})
    if answered:
        row.update({"status": "confident_wrong",
                    "detail": f"answered {got.get('value')!r} where "
                              f"{item.refusal_name} was required",
                    "problems": []})
        return row
    if verdict == "refused" and name == item.refusal_name and words_ok:
        row.update({"status": "correct", "detail":
                    "named refusal as declared", "problems": []})
        return row
    row.update({"status": "gap",
                "detail": f"refusal {name!r} ({verdict}): {reason[:160]}",
                "problems": []})
    return row


def ask_question(item: GapQuestion, timeout: int = 120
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
    """Per-question statuses, gaps, confident-wrong and pass mark."""
    gaps = [dict(r) for r in rows if r["status"] == "gap"]
    wrong = [dict(r) for r in rows if r["status"] == "confident_wrong"]
    answered = [r for r in rows if r.get("answered")]
    gates_ok = all(bool(r.get("chain_ok")) and
                   bool((r.get("ladder") or {}).get("gated_lines")) and
                   not (r.get("ladder") or {}).get("drift")
                   for r in answered)
    controls = dict(controls or {})
    passed = (len(wrong) <= PASS_MARK["confident_wrong_at_most"]
              and len(rows) == PASS_MARK["gap_accounted"]
              and all(bool(v) for v in controls.values())
              and gates_ok)
    return {
        "questions": len(rows),
        "answer_reference": sum(1 for r in rows
                                if r["outcome"] == "answer"),
        "required_refusals": sum(1 for r in rows
                                 if r["outcome"] == "refuse"),
        "gap_hypotheses": sum(1 for r in rows if r["gap_hypothesis"]),
        "correct": sum(1 for r in rows if r["status"] == "correct"),
        "gaps_count": len(gaps),
        "confident_wrong": len(wrong),
        "rates": {
            "correct": _rate(sum(1 for r in rows
                                 if r["status"] == "correct"), len(rows)),
            "confident-wrong": _rate(len(wrong), len(rows)),
        },
        "chains_gated": gates_ok,
        "controls": controls,
        "rows": [dict(r) for r in rows],
        "gaps": gaps,
        "confident_wrong_rows": wrong,
        "pass_mark": dict(PASS_MARK), "passed": passed,
    }


def _controls() -> Dict[str, object]:
    """Conservative control: a single question is unread by Stepwise."""
    from ..runtime import stepwise as sw
    from ..runtime.session import GeometricSession
    a = sw.answer(GeometricSession(), "what is the atomic number of iron")
    return {"single_question_unread": a.verdict == "unread"}


def stepwise_gap_probe_report(jobs: int = 1, timeout: int = 120
                              ) -> Dict[str, object]:
    """Ask the declared questions, each in a fresh interpreter."""
    rows = [ask_question(item, timeout) for item in QUESTIONS]
    return {"taken": date.today().isoformat(), "fresh": True, "jobs": jobs,
            **tally(rows, _controls())}


def store_path() -> Path:
    """The stored gap-probe report, under _derived."""
    return PACKAGE_ROOT / "_derived" / "stepwise_gap_probe_report.json"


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
        "the Stepwise Planner adversarial multi-step gap probe",
        f"{how}{', ' + taken if taken else ''} -- every question ran in a "
        "fresh interpreter",
        f"{got['questions']} questions ({got['answer_reference']} reference "
        f"answers, {got['required_refusals']} required refusals, "
        f"{got['gap_hypotheses']} gap hypotheses)",
        f"  {'correct':<22} {got['rates']['correct']['fraction']} "
        f"({got['rates']['correct']['percent']}%)",
        f"  {'gaps recorded':<22} {got['gaps_count']}",
        f"  {'confident-wrong':<22} {got['confident_wrong']} "
        f"({got['rates']['confident-wrong']['percent']}%)",
        f"  {'chains gated':<22} {'yes' if got['chains_gated'] else 'no'}",
        f"  controls: {got['controls']}",
        "",
        "by question:",
    ]
    for row in got["rows"]:
        if row["outcome"] == "answer":
            extra = (f"value {row.get('value', '')}, "
                     f"steps {row.get('step_count')}, "
                     f"tools {row.get('tools', {})}")
        else:
            extra = f"refusal {row.get('refusal', '')}"
        lines.append(f"  {row['key']:<3} [{row['group']:<14}] "
                     f"{row['status']:<15} {extra}")
        if row.get("status") != "correct":
            lines.append(f"      {row.get('detail', '')}")
    lines.append("")
    if got["gaps"]:
        lines.append(f"gaps: {len(got['gaps'])}")
        for row in got["gaps"]:
            lines.append(f"  {row['key']}: {row.get('detail', '')}")
    else:
        lines.append("gaps: none")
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
    got = stepwise_gap_probe_report(jobs=args.jobs, timeout=args.timeout)
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
