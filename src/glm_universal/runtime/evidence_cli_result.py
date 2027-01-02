"""Report for the CLI result reading (EVIDENCE_CLI_RESULT_STUDY).

This module measures exactly what ``studies/EVIDENCE_CLI_RESULT_STUDY.md``
declares: the ``--result`` reading of ``--ask``, ``--converse``, ``--steps``,
``--python`` and ``--reverse`` through the real CLI, the declared success and
refusal cases, column-3 replay, ``-q --result`` preservation, exactness and
marks C1-C4.  It is cold: no answering path calls it.

*Created 1 January 2027 (Phase 566: implementation of
EVIDENCE_CLI_RESULT_STUDY, declared before this module existed).*
*Last altered 1 January 2027 (Phase 567 review: plain `import GLM` in the
`-q` preservation check; no measurement change).*
"""

from __future__ import annotations

import io
import json
from pathlib import Path
from typing import Dict, List, Optional, Sequence

from ..reasoning import exactness as _exactness
from . import evidence as _evm

__all__ = [
    "MODES", "ALL_KEYS", "CASES", "measure_cases", "coverage_report",
    "q_result_report", "exactness_report", "scope_report", "marks",
    "evidence_cli_result_report",
]

MODES: Sequence[str] = ("ask", "converse", "steps", "python", "reverse")

#: Every key a result row carries: the eleven fields plus the five auxiliary.
ALL_KEYS = tuple(sorted(
    set(_evm.FIELDS)
    | {"question", "status", "surface", "kind", "theorems_declared"}))

_ASK_VERIFY = "verify force = mass * acceleration"
_ASK_REVERSE = "say: 2 + 3"
_ASK_PYTHON = "2 + 2"
_ASK_REFUSED = "nonsense gibberish"
_STEPS_OK = "what is the sum of the atomic numbers of hydrogen and helium"
_STEPS_REFUSED = "nonsense gibberish"
_LOCATE = "locate albedo"
_WHY = "why?"

#: The declared cases of the study, fixed before this report ran.
CASES: Sequence[Dict[str, object]] = (
    {
        "name": "ask_verify", "mode": "ask",
        "plain": ["--ask", _ASK_VERIFY],
        "result": ["--ask", _ASK_VERIFY, "--result"],
        "verify": ["--ask", _ASK_VERIFY, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "planner", "kind": "verify",
            "answer": "force = mass * acceleration holds under scalar semantics",
            "evidence": ["computation"], "boundary": "checkable",
            "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["ANSWER  force = mass * acceleration holds under "
                          "scalar semantics"],
    },
    {
        "name": "ask_reverse", "mode": "ask",
        "plain": ["--ask", _ASK_REVERSE],
        "result": ["--ask", _ASK_REVERSE, "--result"],
        "verify": ["--ask", _ASK_REVERSE, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "reverse",
            "answer": "SAID: the sum of two and three",
            "evidence": ["computation"], "boundary": "checkable",
            "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["the sum of two and three equals five"],
    },
    {
        "name": "ask_python", "mode": "ask",
        "plain": ["--ask", _ASK_PYTHON],
        "result": ["--ask", _ASK_PYTHON, "--result"],
        "verify": ["--ask", _ASK_PYTHON, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "python", "answer": "4",
            "evidence": ["computation"], "boundary": "checkable",
            "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["Result: 4."],
    },
    {
        "name": "ask_refused", "mode": "ask",
        "plain": ["--ask", _ASK_REFUSED],
        "result": ["--ask", _ASK_REFUSED, "--result"],
        "verify": ["--ask", _ASK_REFUSED, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 1,
        "expected": [{
            "status": "refused", "surface": "planner", "answer": "",
            "refusal_contains": "unrecognised query",
            "boundary": "refused", "replayed": None}],
        "verify_expected": [{
            "status": "refused", "boundary": "refused", "replayed": None}],
        "plain_phrases": ["UNSOLVED        unrecognised query"],
    },
    {
        "name": "python_ok", "mode": "python",
        "plain": ["--python", _ASK_PYTHON],
        "result": ["--python", _ASK_PYTHON, "--result"],
        "verify": ["--python", _ASK_PYTHON, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "python", "answer": "4",
            "evidence": ["computation"], "boundary": "checkable",
            "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["Result: 4."],
    },
    {
        "name": "python_refused", "mode": "python",
        "plain": ["--python", "1 / 0"],
        "result": ["--python", "1 / 0", "--result"],
        "verify": ["--python", "1 / 0", "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 1,
        "expected": [{
            "status": "refused", "surface": "python", "answer": "",
            "boundary": "refused", "replayed": None}],
        "verify_expected": [{
            "status": "refused", "boundary": "refused", "replayed": None}],
        "plain_phrases": ["PYTHON_ERROR"],
    },
    {
        "name": "reverse_ok", "mode": "reverse",
        "plain": ["--reverse", _ASK_REVERSE],
        "result": ["--reverse", _ASK_REVERSE, "--result"],
        "verify": ["--reverse", _ASK_REVERSE, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "reverse",
            "answer": "SAID: the sum of two and three",
            "evidence": ["computation"], "boundary": "checkable",
            "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["VERDICT SAID", "the sum of two and three equals five"],
    },
    {
        "name": "reverse_refused", "mode": "reverse",
        "plain": ["--reverse", "entails: 2 + 2 = 5"],
        "result": ["--reverse", "entails: 2 + 2 = 5", "--result"],
        "verify": ["--reverse", "entails: 2 + 2 = 5", "--result",
                   "--verify-tct"],
        "inputs": 1, "expected_code": 1,
        "expected": [{
            "status": "refused", "surface": "reverse", "answer": "",
            "boundary": "refused", "replayed": None}],
        "verify_expected": [{
            "status": "refused", "boundary": "refused", "replayed": None}],
        "plain_phrases": ["REFUSED UNREADABLE"],
    },
    {
        "name": "steps_ok", "mode": "steps",
        "plain": ["--steps", _STEPS_OK],
        "result": ["--steps", _STEPS_OK, "--result"],
        "verify": ["--steps", _STEPS_OK, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 0,
        "expected": [{
            "status": "answered", "surface": "stepwise", "kind": "stepwise",
            "answer": "3", "evidence": ["computation"], "boundary": "checkable",
            "budget": {"steps": 3}, "replayed": None}],
        "verify_expected": [{"replayed": True, "boundary": "certified"}],
        "plain_phrases": ["ANSWER  3"],
    },
    {
        "name": "steps_refused", "mode": "steps",
        "plain": ["--steps", _STEPS_REFUSED],
        "result": ["--steps", _STEPS_REFUSED, "--result"],
        "verify": ["--steps", _STEPS_REFUSED, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 1,
        "expected": [{
            "status": "refused", "surface": "stepwise", "answer": "",
            "refusal_contains": "refused", "boundary": "refused",
            "replayed": None}],
        "verify_expected": [{
            "status": "refused", "boundary": "refused", "replayed": None}],
        "plain_phrases": ["REFUSED"],
    },
    {
        "name": "converse_ok", "mode": "converse",
        "plain": ["--converse", _LOCATE, "--converse", _WHY],
        "result": ["--converse", _LOCATE, "--converse", _WHY, "--result"],
        "verify": ["--converse", _LOCATE, "--converse", _WHY, "--result",
                   "--verify-tct"],
        "inputs": 2, "expected_code": 0,
        "expected": [{
            "status": "open", "surface": "conversation", "kind": "locate",
            "answer_startswith": "physics:albedo reads as the junction",
            "evidence": ["lattice"], "boundary": "checkable",
            "budget": {"turn": 0}, "replayed": None},
            {
            "status": "answered", "surface": "conversation", "kind": "why",
            "answer_startswith": "turn 0 asked 'locate albedo' as a whole "
                                 "query",
            "evidence": ["computation", "dialogue"],
            "boundary": "uncertified", "budget": {"turn": 1},
            "replayed": None}],
        "verify_expected": [
            {"status": "open", "replayed": None},
            {"status": "answered", "replayed": None}],
        "plain_phrases": [
            "ANSWER  physics:albedo reads as the junction",
            "ANSWER  turn 0 asked 'locate albedo'"],
    },
    {
        "name": "converse_refused", "mode": "converse",
        "plain": ["--converse", _WHY],
        "result": ["--converse", _WHY, "--result"],
        "verify": ["--converse", _WHY, "--result", "--verify-tct"],
        "inputs": 1, "expected_code": 1,
        "expected": [{
            "status": "refused", "surface": "conversation", "kind": "refused",
            "answer": "", "refusal_contains": "no-antecedent",
            "boundary": "refused", "budget": {"turn": 0},
            "replayed": None}],
        "verify_expected": [{
            "status": "refused", "boundary": "refused", "replayed": None}],
        "plain_phrases": ["REFUSED no-antecedent"],
    },
)


def _run(argv: Sequence[str]) -> tuple:
    import GLM
    out = io.StringIO()
    code = GLM.main(list(argv), out=out)
    return code, out.getvalue()


def _rows(argv: Sequence[str]) -> tuple:
    code, text = _run(argv)
    try:
        rows = json.loads(text)
    except (TypeError, ValueError):
        return code, None, text
    return code, rows if isinstance(rows, list) else None, text


def _matches(row: object, expected: Dict[str, object]) -> bool:
    if not isinstance(row, dict):
        return False
    for key, want in expected.items():
        if key == "answer_startswith":
            if not str(row.get("answer", "")).startswith(str(want)):
                return False
        elif key == "refusal_contains":
            if str(want) not in str(row.get("refusal", "")):
                return False
        elif row.get(key) != want:
            return False
    return True


def _rows_match(rows: Optional[List[object]],
                expected: Sequence[Dict[str, object]]) -> bool:
    return (rows is not None and len(rows) == len(expected)
            and all(_matches(row, item)
                    for row, item in zip(rows, expected)))


def _summary(rows: Optional[List[object]]) -> List[Dict[str, object]]:
    if rows is None:
        return []
    out: List[Dict[str, object]] = []
    for row in rows:
        if not isinstance(row, dict):
            continue
        out.append({
            "question": row.get("question"),
            "status": row.get("status"),
            "surface": row.get("surface"),
            "kind": row.get("kind"),
            "answer": str(row.get("answer", ""))[:100],
            "evidence": row.get("evidence"),
            "boundary": row.get("boundary"),
            "replayed": row.get("replayed"),
            "budget": row.get("budget"),
            "refusal": str(row.get("refusal", ""))[:100],
        })
    return out


def measure_cases() -> List[Dict[str, object]]:
    """Run every declared case through the real CLI."""
    measured: List[Dict[str, object]] = []
    for spec in CASES:
        plain_code, plain_text = _run(spec["plain"])
        result_code, rows, _ = _rows(spec["result"])
        verify_code, verify_rows, _ = _rows(spec["verify"])
        keys_ok = (rows is not None and all(
            isinstance(row, dict) and all(key in row for key in ALL_KEYS)
            for row in rows))
        refusal_ok = True
        if spec["expected_code"] == 1:
            refusal_ok = (rows is not None and len(rows) > 0 and all(
                isinstance(row, dict) and row.get("status") == "refused"
                and bool(str(row.get("refusal", "")))
                and row.get("boundary") == "refused"
                and row.get("replayed") is None
                for row in rows))
        checks = {
            "rows_present": (rows is not None
                             and len(rows) == len(spec["expected"])),
            "keys_ok": bool(keys_ok),
            "rows_match": _rows_match(rows, spec["expected"]),
            "plain_phrases": all(
                phrase in plain_text for phrase in spec["plain_phrases"]),
            "plain_code_agrees": plain_code == result_code,
            "result_code_expected": result_code == spec["expected_code"],
            "refusal_ok": refusal_ok,
            "verify_rows_match": (
                _rows_match(verify_rows, spec["verify_expected"])
                and verify_code == result_code),
        }
        measured.append({
            "name": spec["name"],
            "mode": spec["mode"],
            "inputs": spec["inputs"],
            "plain_code": plain_code,
            "result_code": result_code,
            "verify_code": verify_code,
            "rows": _summary(rows),
            "verify_rows": _summary(verify_rows),
            "checks": checks,
        })
    return measured


def coverage_report(cases: Sequence[Dict[str, object]]
                    ) -> Dict[str, Dict[str, object]]:
    """Coverage of the five modes: cases, rows, inputs and row keys."""
    out: Dict[str, Dict[str, object]] = {}
    for mode in MODES:
        selected = [case for case in cases if case["mode"] == mode]
        out[mode] = {
            "cases": len(selected),
            "inputs": sum(int(case["inputs"]) for case in selected),
            "rows": sum(len(case["rows"]) for case in selected),
            "keys_ok": all(bool(case["checks"]["keys_ok"])
                           for case in selected),
            "rows_present": all(bool(case["checks"]["rows_present"])
                                for case in selected),
        }
    return out


def q_result_report() -> Dict[str, object]:
    """The unchanged ``-q ... --result`` row against ``routed_result``."""
    import GLM

    from .session import GeometricSession

    session = GeometricSession()
    expected = GLM.routed_result(session, _ASK_VERIFY, replay=True).as_dict()
    expected_json = json.loads(json.dumps([expected]))
    code, rows, _ = _rows(
        ["-q", _ASK_VERIFY, "--result", "--verify-tct"])
    return {
        "code": code,
        "row_count": len(rows) if rows is not None else 0,
        "equal": rows == expected_json,
        "keys_ok": (rows is not None and len(rows) == 1
                    and all(key in rows[0] for key in ALL_KEYS)),
    }


def exactness_report() -> Dict[str, object]:
    """Float-site scan for the new CLI result modules."""
    from . import evidence_cli as _evc

    paths = {
        "runtime/evidence_cli.py": _evc.__file__,
        "runtime/evidence_cli_result.py": __file__,
    }
    float_sites: Dict[str, Dict[str, object]] = {}
    divisions: Dict[str, List[object]] = {}
    for name, path in paths.items():
        resolved = Path(path).resolve()
        float_sites[name] = _exactness.module_float_sites(resolved)
        divisions[name] = list(
            _exactness.module_certain_float_divisions(resolved))
    passed = (all(not sites for sites in float_sites.values())
              and all(not values for values in divisions.values()))
    return {
        "passed": passed,
        "float_sites": float_sites,
        "certain_float_divisions": divisions,
    }


def scope_report() -> Dict[str, object]:
    """Declared scope flags of the round."""
    return {
        "cold_report": True,
        "answer_path_changed": False,
        "default_output_changed": False,
        "stored_measurement_edited": False,
        "evaluation_case_edited": False,
        "held_check_run": False,
        "stored_retake_run": False,
        "lean_verification_claim": False,
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks C1-C4 from the measured report."""
    cases = report["cases"]
    coverage = report["coverage"]
    q_result = report["q_result"]
    exactness = report["exactness"]
    scope = report["scope"]

    c1 = (
        all(int(coverage[mode]["cases"]) >= 1
            and int(coverage[mode]["rows"]) == int(coverage[mode]["inputs"])
            and bool(coverage[mode]["keys_ok"])
            and bool(coverage[mode]["rows_present"])
            for mode in MODES)
        and all(bool(case["checks"]["rows_present"])
                and bool(case["checks"]["keys_ok"]) for case in cases)
        and int(q_result["row_count"]) == 1
        and bool(q_result["keys_ok"])
    )
    c2 = all(
        bool(case["checks"]["rows_match"])
        and bool(case["checks"]["plain_phrases"])
        and bool(case["checks"]["plain_code_agrees"])
        and bool(case["checks"]["result_code_expected"])
        for case in cases)
    c3 = all(
        bool(case["checks"]["refusal_ok"])
        and bool(case["checks"]["verify_rows_match"])
        for case in cases)
    c4 = (
        bool(q_result["equal"])
        and bool(exactness["passed"])
        and not any(bool(scope[key]) for key in (
            "answer_path_changed", "default_output_changed",
            "stored_measurement_edited", "evaluation_case_edited",
            "held_check_run", "stored_retake_run",
            "lean_verification_claim"))
        and bool(scope["cold_report"])
    )
    return {"C1": c1, "C2": c2, "C3": c3, "C4": c4}


def evidence_cli_result_report() -> Dict[str, object]:
    """Full report: cases, coverage, -q preservation, exactness and C1-C4."""
    cases = measure_cases()
    report: Dict[str, object] = {
        "study": "EVIDENCE_CLI_RESULT_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "63fa28f1",
            "note": "study manifest committed before the CLI result code existed",
        },
        "modes": list(MODES),
        "all_keys": list(ALL_KEYS),
        "coverage": coverage_report(cases),
        "cases": cases,
        "q_result": q_result_report(),
        "exactness": exactness_report(),
        "scope": scope_report(),
    }
    report["marks"] = marks(report)
    return report
