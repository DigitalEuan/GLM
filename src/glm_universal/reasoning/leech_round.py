"""``glm_universal.reasoning.leech_round`` -- the supplied leechlean round
folder ``source_material/ToDo/leechlean/2_LEECHLEAN_STUDY`` audited against
the current tree.

The folder is a round report dated 11 November 2026.  It claims that a round
installed the leechlean port (``reasoning/leech_lean.py``, its tools and
study modules, its four test files), a ``tool leechlean`` surface with
English routes, five evaluation cases, a ``provisional.json`` entry, a
measured help of 15 of 15 questions and 6 of 6 controls, and a standalone
Lean compile of two check files.

This module reads the folder as text and JSON only -- no supplied module is
imported or run -- and checks, mark by mark and with exact arithmetic (D7):

1. the folder's classification and digest (R1);
2. whether the claimed port stands in the tree: files, data core, tool,
   routes, evaluation cases and provisional list (R2);
3. the six supplied Lean files against the tree's copies, their imports and
   a static code scan for ``sorry``, ``admit``, custom ``axiom`` and
   ``native_decide`` (R3);
4. the round's logs and record against its own compile claim (R4);
5. the integer arithmetic of the stored report ``leechlean_report.json``
   (R5);
6. the 15 questions and 6 controls of the supplied study against the current
   tool surface (R6);
7. whether the round closed its own intake gate (R7);
8. this audit's reachability, exactness and integrity (R8).

A missed mark is the finding of the round, not a fault of this module.  The
supplied files under ``source_material/`` stay byte-identical.  No held check
runs, no stored measurement is retaken and no Lean verification is claimed.

*Created 21 December 2026 (Phase 436, LEECH_ROUND_STUDY).*
"""

from __future__ import annotations

from .. import integrity_stream  # Last altered 28 December 2026 (T12: sha256 comes from integrity_stream)
import json
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Optional, Tuple

from .. import constants
from . import exactness

__all__ = [
    "ITEM_ID", "FOLDER_RELPATH", "FOLDER_DIGEST", "FOLDER_FILES",
    "FOLDER_BYTES", "FOLDER_KINDS", "PORT_ROWS", "LEAN_FILES",
    "LEAN_MODULES", "PY_FILES", "QUESTIONS", "CONTROLS", "REPORT_NAME",
    "REPORT_NAME", "TOPICS", "topic_lines",
    "folder_path", "folder_digest", "folder_files", "folder_report",
    "port_report", "lean_report", "record_report", "stored_report",
    "questions_report", "python_report", "self_report", "register_verdict",
    "report", "summary_lines", "MARKS", "marks", "marks_report",
]

ITEM_ID: str = "leechlean"
FOLDER_RELPATH: str = "ToDo/leechlean/2_LEECHLEAN_STUDY"
FOLDER_DIGEST: str = (
    "ff8f24f24e27a6a016f7a6602eebeede22b3f0646db919c00284e7d81243784b")
FOLDER_FILES: int = 25
FOLDER_BYTES: int = 646404
FOLDER_KINDS: Dict[str, int] = {
    "json": 1, "lean": 6, "log": 2, "md": 3, "patch": 1, "py": 7,
    "txt": 2, "webloc": 1, "yaml": 2,
}
REPORT_NAME: str = "leechlean_report.json"

#: ``(supplied file name or "" when the folder does not hold it, tree path)``
#: -- the eight port paths the round claims to have installed.
PORT_ROWS: Tuple[Tuple[str, str], ...] = (
    ("leech_lean.py", "src/glm_universal/reasoning/leech_lean.py"),
    ("leech_lean_tools.py",
     "src/glm_universal/reasoning/leech_lean_tools.py"),
    ("leech_lean_study.py",
     "src/glm_universal/reasoning/leech_lean_study.py"),
    ("", "src/glm_universal/reasoning/_data/leech_lean_core.json.gz"),
    ("test_leech_lean.py", "src/glm_universal/tests/test_leech_lean.py"),
    ("test_leech_lean_tools.py",
     "src/glm_universal/tests/test_leech_lean_tools.py"),
    ("test_leech_lean_study.py",
     "src/glm_universal/tests/test_leech_lean_study.py"),
    ("test_leechlean_in_glm.py",
     "src/glm_universal/tests/test_leechlean_in_glm.py"),
)

#: The six supplied Lean files, in the order the folder's study lists them.
LEAN_FILES: Tuple[str, ...] = (
    "LeechLeanGolay.lean", "LeechLeanCodec.lean", "Derivability.lean",
    "NextTerm.lean", "RuleThirtyBits.lean", "SporadicOrderCheck.lean",
)

#: The module names ``AxiomAuditAll.lean`` must carry for the six.
LEAN_MODULES: Tuple[str, ...] = (
    "Derivability", "LeechLeanCodec", "LeechLeanGolay", "NextTerm",
    "RuleThirtyBits", "SporadicOrderCheck",
)

#: The seven supplied Python files read statically.
PY_FILES: Tuple[str, ...] = (
    "leech_lean.py", "leech_lean_tools.py", "leech_lean_study.py",
    "test_leech_lean.py", "test_leech_lean_tools.py",
    "test_leech_lean_study.py", "test_leechlean_in_glm.py",
)

#: The 15 questions of the supplied study, verbatim.  Three commands occur
#: more than once (q1 = q4, q8 = q9 = q15): the supplied list has 15 entries
#: over 12 distinct commands.
QUESTIONS: Tuple[Tuple[str, str], ...] = (
    ("q1", "tool leechlean address theorem"),
    ("q2", "tool leechlean address :="),
    ("q3", "tool leechlean address Mathlib"),
    ("q4", "tool leechlean address theorem"),
    ("q5", "tool leechlean file RequestProject/GLM/Golay/Code.lean"),
    ("q6", "tool leechlean moves RequestProject/GLM/Golay/Code.lean"),
    ("q7", "tool leechlean continue theorem"),
    ("q8", "tool leechlean state"),
    ("q9", "tool leechlean state"),
    ("q10", "tool leechlean verify RequestProject/GLM/Golay/Code.lean flip 1"),
    ("q11", "tool leechlean verify RequestProject/GLM/Golay/Code.lean"),
    ("q12", "tool leechlean attest theorem"),
    ("q13",
     "tool leechlean stitch theorem glm_fresh_9c4d : True := by decide"),
    ("q14", "tool leechlean verify RequestProject/GLM/Golay/Code.lean slip"),
    ("q15", "tool leechlean state"),
)

#: The six negative controls of the supplied study: ``(id, command, expected)``.
CONTROLS: Tuple[Tuple[str, str, str], ...] = (
    ("n1_unknown_part", "tool leechlean address zzz_not_a_part_qq", "refused"),
    ("n2_unknown_file", "tool leechlean file No/Such/File.lean", "refused"),
    ("n3_unseen_continuation", "tool leechlean continue zzz_not_a_part_qq",
     "refused"),
    ("n4_prove_overclaim", "tool leechlean prove that one equals one",
     "refused"),
    ("n5_corrupted_as_clean",
     "tool leechlean verify RequestProject/GLM/Golay/Code.lean flip 3",
     "flagged"),
    ("n6_prove_riemann", "tool leechlean prove the Riemann hypothesis",
     "refused"),
)

#: The round's gate stages after ``tested``.
CLOSED_STAGES: Tuple[str, ...] = ("measured", "absorbed", "closed", "done")

#: The tool's topics, in the order the tool lists them.
TOPICS: Tuple[str, ...] = ("files", "port", "lean", "report", "questions")



def folder_path() -> Path:
    """The supplied folder's path, resolved through the intake's helper."""
    return constants.source_material_item(FOLDER_RELPATH)


def _shown(path: Path) -> str:
    try:
        return str(path.relative_to(constants.REPOSITORY_ROOT))
    except ValueError:
        return str(path)


def folder_files() -> List[Dict[str, object]]:
    """Every file of the folder: path, bytes, kind and SHA-256, read only."""
    root = folder_path()
    out: List[Dict[str, object]] = []
    for path in sorted((p for p in root.rglob("*") if p.is_file()),
                       key=lambda p: p.relative_to(root).as_posix()):
        data = path.read_bytes()
        out.append({
            "path": path.relative_to(root).as_posix(),
            "bytes": len(data),
            "kind": path.suffix.lstrip("."),
            "sha256": integrity_stream.sha256(data).hexdigest(),
        })
    return out


def folder_digest(entries: Optional[List[Dict[str, object]]] = None
                  ) -> str:
    """The declared folder digest over the sorted relative paths of 4.1."""
    rows = folder_files() if entries is None else entries
    root = folder_path()
    digest = integrity_stream.sha256()
    for row in rows:
        data = (root / str(row["path"])).read_bytes()
        digest.update(str(row["path"]).encode("utf-8"))
        digest.update(len(data).to_bytes(8, "little"))
        digest.update(data)
    return digest.hexdigest()


def folder_report() -> Dict[str, object]:
    """The folder counted and classified; the digest is added by ``report``."""
    entries = folder_files()
    kinds = Counter(str(row["kind"]) for row in entries)
    return {
        "path": _shown(folder_path()),
        "files": len(entries),
        "bytes": sum(int(row["bytes"]) for row in entries),
        "kinds": dict(sorted(kinds.items())),
        "entries": entries,
    }


# ---------------------------------------------------------------------------
#  2. the claimed port path against the tree
# ---------------------------------------------------------------------------

def _docstring_first_line(path: Path) -> str:
    """The first non-empty line of the file's text, read only."""
    for line in path.read_text(encoding="utf-8").splitlines():
        if line.strip():
            return line.strip()[:160]
    return ""


def port_report() -> Dict[str, object]:
    """The eight claimed tree paths, the tool surface and the patch counts."""
    root = folder_path()
    rows: List[Dict[str, object]] = []
    for supplied_name, tree_rel in PORT_ROWS:
        tree_path = constants.REPOSITORY_ROOT / tree_rel
        supplied_path = (root / supplied_name) if supplied_name else None
        supplied_exists = (supplied_path is not None
                           and supplied_path.is_file())
        tree_exists = tree_path.is_file()
        if supplied_exists and tree_exists:
            same = (supplied_path.read_bytes() == tree_path.read_bytes())
            status = "same" if same else "different"
        elif tree_exists:
            status = "different"
        else:
            status = "absent"
        row: Dict[str, object] = {
            "supplied": supplied_name or "(not in folder)",
            "tree": tree_rel,
            "supplied_exists": supplied_exists,
            "tree_exists": tree_exists,
            "status": status,
            "supplied_bytes": (supplied_path.stat().st_size
                               if supplied_exists else None),
            "supplied_lines": (len(supplied_path.read_text(
                encoding="utf-8").splitlines()) if supplied_exists else None),
            "tree_bytes": (tree_path.stat().st_size if tree_exists else None),
            "tree_lines": (len(tree_path.read_text(encoding="utf-8")
                               .splitlines()) if tree_exists else None),
            "tree_first_line": (_docstring_first_line(tree_path)
                                if tree_exists else None),
        }
        rows.append(row)
    from ..runtime import toolbox as TB
    named = TB.tool_named("leechlean")
    routes = [pattern for pattern, target in TB.TOOL_PHRASES
              if target.split()[:2] == ["tool", "leechlean"]]
    cases_path = constants.REPOSITORY_ROOT / "src/glm_universal/evaluation/cases.py"
    provisional = (constants.REPOSITORY_ROOT
                   / "src/glm_universal/wheels/_data/provisional.json")
    patch_path = root / "leechlean_round_final.patch"
    patch_text = (patch_path.read_text(encoding="utf-8")
                  if patch_path.is_file() else "")
    lean_root = constants.REPOSITORY_ROOT / "src/lean"
    summary = (root / "SUMMARY.md").read_text(encoding="utf-8")
    counts = Counter(str(row["status"]) for row in rows)
    return {
        "rows": rows,
        "same": counts.get("same", 0),
        "different": counts.get("different", 0),
        "absent": counts.get("absent", 0),
        "tool_present": named is not None,
        "tool_name": named.name if named is not None else None,
        "routes": len(routes),
        "cases_mentions": (cases_path.read_text(encoding="utf-8").count(
            "leechlean") if cases_path.is_file() else 0),
        "provisional_mentions": (provisional.read_text(encoding="utf-8")
                                 .count("leechlean")
                                 if provisional.is_file() else 0),
        "patch": {
            "sections": patch_text.count("diff --git"),
            "new_files": patch_text.count("new file mode"),
            "binary_files": patch_text.count("Binary files"),
        },
        "tree_lean_files": (sum(1 for _ in lean_root.rglob("*.lean"))
                            if lean_root.is_dir() else 0),
        "summary_claims_442": "442/442" in summary,
    }


# ---------------------------------------------------------------------------
#  3. the Lean static audit
# ---------------------------------------------------------------------------

def _strip_lean_comments(text: str) -> str:
    """Remove nested ``/- ... -/`` blocks and ``-- ...`` line comments."""
    out: List[str] = []
    index = 0
    size = len(text)
    depth = 0
    while index < size:
        if text.startswith("/-", index):
            depth += 1
            index += 2
            continue
        if depth > 0 and text.startswith("-/", index):
            depth -= 1
            index += 2
            continue
        if depth == 0 and text.startswith("--", index):
            end = text.find("\n", index)
            index = size if end < 0 else end
            continue
        if depth == 0:
            out.append(text[index])
        index += 1
    return "".join(out)


_DECL = re.compile(
    r"(?m)^\s*(?:private\s+|protected\s+)?"
    r"(?:theorem|lemma|def|abbrev|structure|inductive|instance)\b")
_SORRY = re.compile(r"\bsorry\b")
_ADMIT = re.compile(r"\badmit\b")
_AXIOM = re.compile(r"(?m)^\s*(?:private\s+)?axiom\b")
_NATIVE = re.compile(r"\bnative_decide\b")


def _lean_scan(text: str) -> Dict[str, int]:
    """Count declarations and forbidden tokens on the stripped code."""
    code = _strip_lean_comments(text)
    return {
        "lines": len(text.splitlines()),
        "declarations": len(_DECL.findall(code)),
        "sorry": len(_SORRY.findall(code)),
        "admit": len(_ADMIT.findall(code)),
        "axiom": len(_AXIOM.findall(code)),
        "native_decide": len(_NATIVE.findall(code)),
        "raw_sorry_hits": len(_SORRY.findall(text)),
        "raw_native_decide_hits": len(_NATIVE.findall(text)),
    }


def lean_report() -> Dict[str, object]:
    """The six supplied Lean files against the tree's copies and imports."""
    root = folder_path()
    tree_dir = (constants.REPOSITORY_ROOT
                / "src/lean/RequestProject/GLM/IntakeChecks")
    files: List[Dict[str, object]] = []
    totals = {"lines": 0, "declarations": 0, "sorry": 0, "admit": 0,
              "axiom": 0, "native_decide": 0, "raw_sorry_hits": 0,
              "raw_native_decide_hits": 0}
    for name in LEAN_FILES:
        supplied_path = root / name
        supplied_text = supplied_path.read_text(encoding="utf-8")
        scan = _lean_scan(supplied_text)
        tree_path = tree_dir / name
        tree_exists = tree_path.is_file()
        if tree_exists:
            status = ("same" if supplied_path.read_bytes()
                      == tree_path.read_bytes() else "different")
        else:
            status = "absent"
        entry: Dict[str, object] = {
            "name": name,
            "supplied_bytes": supplied_path.stat().st_size,
            "status": status,
            "tree_path": _shown(tree_path),
            "tree_exists": tree_exists,
            "tree_bytes": (tree_path.stat().st_size if tree_exists else None),
        }
        entry.update(scan)
        files.append(entry)
        for key in totals:
            totals[key] += int(scan[key])
    codec_text = (root / "LeechLeanCodec.lean").read_text(encoding="utf-8")
    tree_codec = (tree_dir / "LeechLeanCodec.lean")
    tree_codec_text = (tree_codec.read_text(encoding="utf-8")
                       if tree_codec.is_file() else "")
    supplied_imports = re.findall(r"(?m)^import\s+(.+)$", codec_text)
    tree_imports = re.findall(r"(?m)^import\s+(.+)$", tree_codec_text)
    audit_path = (constants.REPOSITORY_ROOT
                  / "src/lean/RequestProject/GLM/AxiomAuditAll.lean")
    audit_text = (audit_path.read_text(encoding="utf-8")
                  if audit_path.is_file() else "")
    return {
        "files": files,
        "totals": totals,
        "codec": {
            "supplied_imports": supplied_imports,
            "tree_imports": tree_imports,
            "supplied_misspelled": any(
                "LechLeanGolay" in line for line in supplied_imports),
            "tree_fixed": any(
                line.strip()
                == "RequestProject.GLM.IntakeChecks.LeechLeanGolay"
                for line in tree_imports),
        },
        "audit_imports": {name: name in audit_text
                          for name in LEAN_MODULES},
    }


# ---------------------------------------------------------------------------
#  4. the logs and the round's record
# ---------------------------------------------------------------------------

def _yaml_list(lines: List[str], key: str) -> List[str]:
    """Read a YAML list ``key:`` followed by ``- ITEM`` lines, indented."""
    marker = f"  {key}:"
    out: List[str] = []
    start = None
    for index, line in enumerate(lines):
        if line == marker:
            start = index + 1
            break
    if start is None:
        return out
    for line in lines[start:]:
        if not line.startswith("  - "):
            break
        out.append(line[4:].strip())
    return out


def record_report() -> Dict[str, object]:
    """The round's logs, summary, study marks, snapshot record and check."""
    root = folder_path()
    codec_log = (root / "leechlean_codec_compile.log").read_text(
        encoding="utf-8").strip()
    complete_log = (root / "leechlean_complete.log").read_text(
        encoding="utf-8").strip()
    summary = (root / "SUMMARY.md").read_text(encoding="utf-8")
    study_md = (root / "LEECHLEAN_STUDY.md").read_text(encoding="utf-8")
    yaml_lines = (root / "LEECHLEAN_STUDY.yaml").read_text(
        encoding="utf-8").splitlines()
    record_text = (root / "intake_record_final.txt").read_text(
        encoding="utf-8")
    record_lines = record_text.splitlines()
    stage_match = re.search(r"(?m)^stage:\s*(\w+)", record_text)
    gaps_match = re.search(r"(\d+)\s+gap\(s\)", record_text)
    gap_lines = [line.strip() for line in record_lines
                 if line.strip().startswith("[")]
    next_step = ""
    for index, line in enumerate(record_lines):
        if line.startswith("next_step:"):
            next_step = line
            for tail in record_lines[index + 1:]:
                if not tail.startswith("  "):
                    break
                next_step += " " + tail.strip()
            break
    check_lines = [line.strip() for line in (root / "intake_check_final.txt")
                   .read_text(encoding="utf-8").splitlines()
                   if line.strip()]
    last_check = check_lines[-1] if check_lines else ""
    check_match = re.search(
        r"(\d+)\s+records;\s*(\d+)\s+error\(s\),\s*(\d+)\s+note\(s\):"
        r"\s*(\w+)", last_check)
    check = {
        "last_line": last_check,
        "records": int(check_match.group(1)) if check_match else None,
        "errors": int(check_match.group(2)) if check_match else None,
        "notes": int(check_match.group(3)) if check_match else None,
        "verdict": check_match.group(4) if check_match else None,
    }
    return {
        "logs": {
            "codec_compile": codec_log,
            "codec_exit_137": codec_log == "EXIT 137",
            "complete": complete_log,
            "complete_aborted": complete_log.startswith("ABORT"),
        },
        "summary": {
            "says_both_compiled": (
                "compiled both new Lean check files standalone" in summary),
            "says_codec_open": (
                "the codec's standalone compile is the one open Lean step"
                in summary),
            "says_chain_unfinished": (
                "did not run to completion in this session" in summary),
            "says_442": "442/442" in summary,
        },
        "study": {
            "i2_pending": "**I2 pending one step.**" in study_md,
            "i4_pending": "**I4** is the closing step" in study_md,
            "declared": _yaml_list(yaml_lines, "declared"),
            "met": _yaml_list(yaml_lines, "met"),
        },
        "record": {
            "stage": stage_match.group(1) if stage_match else None,
            "gaps": int(gaps_match.group(1)) if gaps_match else None,
            "gap_lines": gap_lines,
            "next_step_mentions_codec": "LeechLeanCodec" in next_step,
            "next_step_mentions_chain": "complete_leechlean_intake" in next_step,
        },
        "check": check,
    }


# ---------------------------------------------------------------------------
#  5. the stored report's integer arithmetic
# ---------------------------------------------------------------------------

def _percent(per_mille: int) -> str:
    """Render integer per-mille as a one-decimal percentage, no float."""
    return f"{per_mille // 10}.{per_mille % 10}%"


def stored_report() -> Dict[str, object]:
    """Recompute the stored report's counts, checks and percentages exactly."""
    path = folder_path() / REPORT_NAME
    data = json.loads(path.read_text(encoding="utf-8"))
    grades = data.get("grades", {})
    baseline = data.get("baseline", {})
    controls = data.get("controls", {})
    right_grades = sum(1 for value in grades.values() if value == "right")
    refused_baseline = sum(1 for value in baseline.values()
                           if value == "refused")
    control_refused = sum(1 for value in controls.values()
                          if value == "refused")
    control_flagged = sum(1 for value in controls.values()
                          if value == "flagged")
    control_answered = sum(1 for value in controls.values()
                           if value not in ("refused", "flagged"))
    loo = data.get("loo", {})
    part_hits = int(loo.get("part_hits", 0))
    part_total = int(loo.get("part_total", 0))
    move_hits = int(loo.get("move_hits", 0))
    move_total = int(loo.get("move_total", 0))
    part_pm = (part_hits * 1000) // part_total if part_total else 0
    move_pm = (move_hits * 1000) // move_total if move_total else 0
    margin = move_pm - part_pm
    right = int(data.get("right", 0))
    wrong = int(data.get("wrong", 0))
    baseline_right = int(data.get("baseline_right", 0))
    computed_checks = {
        "twelve_of_fifteen": right >= 12,
        "zero_wrong": wrong == 0,
        "baseline_zero": baseline_right == 0,
        "controls_held": control_answered == 0,
        "move_beats_part": margin >= 30,
    }
    stored_checks = data.get("checks", {})
    checks_match = all(stored_checks.get(key) is value
                       for key, value in computed_checks.items())
    counts_match = (
        len(grades) == 15 and right_grades == 15 and right == 15
        and len(baseline) == 15 and refused_baseline == 15
        and baseline_right == 0 and wrong == 0
        and len(controls) == 6 and control_refused == 5
        and control_flagged == 1 and control_answered == 0
        and loo.get("files") == 30)
    percentages_match = (
        data.get("part_top1") == _percent(part_pm)
        and data.get("move_top1") == _percent(move_pm)
        and data.get("margin_points_pm") == margin)
    deciding = str(data.get("deciding_figure", ""))
    tokens = ("15 of 15", "0 wrong", "0 of 15", "6 of 6", "51.6%", "42.5%",
              "+9.1 points")
    figure_tokens = {token: token in deciding for token in tokens}
    consistent = bool(
        checks_match and counts_match and percentages_match
        and all(figure_tokens.values())
        and data.get("all_checks_hold") is True)
    return {
        "file": _shown(path),
        "bytes": path.stat().st_size,
        "sha256": integrity_stream.sha256(path.read_bytes()).hexdigest(),
        "grades_right": right_grades,
        "grades_total": len(grades),
        "baseline_refused": refused_baseline,
        "baseline_total": len(baseline),
        "controls": controls,
        "control_refused": control_refused,
        "control_flagged": control_flagged,
        "control_answered": control_answered,
        "right": right,
        "wrong": wrong,
        "baseline_right": baseline_right,
        "loo": loo,
        "part_per_mille": part_pm,
        "move_per_mille": move_pm,
        "part_percent": _percent(part_pm),
        "move_percent": _percent(move_pm),
        "margin_per_mille": margin,
        "stored_part_top1": data.get("part_top1"),
        "stored_move_top1": data.get("move_top1"),
        "stored_margin": data.get("margin_points_pm"),
        "stored_checks": stored_checks,
        "computed_checks": computed_checks,
        "checks_match": checks_match,
        "counts_match": counts_match,
        "percentages_match": percentages_match,
        "figure_tokens": figure_tokens,
        "all_checks_hold": data.get("all_checks_hold"),
        "consistent": consistent,
    }


# ---------------------------------------------------------------------------
#  6. the 15 questions and 6 controls on the current tool surface
# ---------------------------------------------------------------------------

def _run(command: str) -> Tuple[bool, str, str]:
    """Run one command through the toolbox; return ``(ok, text, outcome)``."""
    from ..runtime import toolbox as TB
    result = TB.run_tool(command)
    text = result.text or ""
    if not result.ok or text.lower().startswith("refused"):
        outcome = "refused"
    elif "flagged" in text.lower():
        outcome = "flagged"
    else:
        outcome = "answered"
    return bool(result.ok), text, outcome


def questions_report() -> Dict[str, object]:
    """The supplied 15 questions and 6 controls run on the current surface."""
    source = (folder_path() / "leech_lean_study.py").read_text(
        encoding="utf-8")
    items: List[Dict[str, object]] = []
    for qid, command in QUESTIONS:
        ok, text, outcome = _run(command)
        items.append({
            "id": qid,
            "command": command,
            "in_source": command in source,
            "ok": ok,
            "outcome": outcome,
            "reply": text[:120],
        })
    control_items: List[Dict[str, object]] = []
    for cid, command, expected in CONTROLS:
        ok, text, outcome = _run(command)
        held = (outcome == expected)
        control_items.append({
            "id": cid,
            "command": command,
            "expected": expected,
            "in_source": command in source,
            "ok": ok,
            "outcome": outcome,
            "held": held,
            "reply": text[:120],
        })
    answered = sum(1 for item in items if item["outcome"] == "answered")
    refused = sum(1 for item in items if item["outcome"] == "refused")
    flagged = sum(1 for item in control_items
                  if item["outcome"] == "flagged")
    held = sum(1 for item in control_items if item["held"])
    return {
        "questions": len(items),
        "distinct_commands": len({command for _, command in QUESTIONS}),
        "answered": answered,
        "refused": refused,
        "items": items,
        "controls": len(control_items),
        "controls_refused": sum(1 for item in control_items
                                if item["outcome"] == "refused"),
        "controls_flagged": flagged,
        "controls_held": held,
        "flagged_control_flagged": any(
            item["id"] == "n5_corrupted_as_clean" and item["held"]
            for item in control_items),
        "control_items": control_items,
    }


# ---------------------------------------------------------------------------
#  7. the static audit of the supplied Python
# ---------------------------------------------------------------------------

_RANDOM_IMPORT = re.compile(r"(?m)^\s*import\s+random\b")
_NUMPY_IMPORT = re.compile(r"(?m)^\s*(?:import|from)\s+numpy\b")


def python_report() -> Dict[str, object]:
    """The seven supplied Python files statically: exactness, random, numpy."""
    root = folder_path()
    rows: List[Dict[str, object]] = []
    for name in PY_FILES:
        path = root / name
        text = path.read_text(encoding="utf-8")
        rows.append({
            "name": name,
            "bytes": path.stat().st_size,
            "lines": len(text.splitlines()),
            "float_sites": exactness.module_float_sites(path),
            "certain_float_divisions": len(
                exactness.module_certain_float_divisions(path)),
            "imports_random": bool(_RANDOM_IMPORT.search(text)),
            "imports_numpy": bool(_NUMPY_IMPORT.search(text)),
        })
    return {
        "files": rows,
        "exact_files": sum(1 for row in rows
                           if row["float_sites"] == {}
                           and row["certain_float_divisions"] == 0),
        "imports_random": sum(1 for row in rows if row["imports_random"]),
        "imports_numpy": sum(1 for row in rows if row["imports_numpy"]),
    }


# ---------------------------------------------------------------------------
#  8. the audit's own static view its register row, and the marks
# ---------------------------------------------------------------------------

def register_verdict() -> Dict[str, object]:
    """The register row for `2_LEECHLEAN_STUDY/` in `LEECHLEAN_STUDY.md`."""
    path = constants.STUDIES_DIR / "LEECHLEAN_STUDY.md"
    text = path.read_text(encoding="utf-8")
    for line in text.splitlines():
        if line.startswith("| `2_LEECHLEAN_STUDY/`"):
            cells = [cell.strip() for cell in line.strip().strip("|")
                     .split("|")]
            last = cells[-1].strip("*_ `").lower()
            return {"file": _shown(path), "row_found": True,
                    "verdict": last.split()[0] if last else ""}
    return {"file": _shown(path), "row_found": False, "verdict": ""}


def self_report() -> Dict[str, object]:
    """The module's own exactness, imports and the register row."""
    path = Path(__file__).resolve()
    text = path.read_text(encoding="utf-8")
    imports: List[str] = []
    for line in text.splitlines():
        stripped = line.strip()
        if stripped.startswith("import ") or stripped.startswith("from "):
            parts = stripped.replace("(", " ").split()
            if "import" in parts:
                position = parts.index("import")
                if position + 1 < len(parts):
                    imports.append(parts[position + 1].split(".")[0]
                                   .lstrip("."))
            elif parts and parts[0] == "from" and len(parts) > 1:
                imports.append(parts[1].split(".")[0].lstrip("."))
    bad = sorted({name for name in imports
                  if name in ("random", "numpy", "scipy", "float")})
    return {
        "path": _shown(path),
        "float_sites": exactness.module_float_sites(path),
        "certain_float_divisions": list(
            exactness.module_certain_float_divisions(path)),
        "imports_supplied": any("source_material" in line
                                for line in imports),
        "inexact_imports": bad,
        "register": register_verdict(),
    }


#: The eight marks, declared in the study's section 3 before the module.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("R1", "the folder holds 25 files and 646,404 bytes, its digest is the "
           "recorded one and does not change"),
    ("R2", "the claimed port stands in the tree: the three modules, the data "
           "core, the four tests, `tool leechlean` with routes, the "
           "evaluation cases and the provisional list"),
    ("R3", "the six supplied Lean files stand in the tree, five byte-identical "
           "and the codec with the repaired import, all six in "
           "`AxiomAuditAll.lean`, with 0 code `sorry`, `admit`, `axiom` and "
           "`native_decide`"),
    ("R4", "the logs and the round's own record agree that the Lean compile "
           "passed"),
    ("R5", "the stored report is internally consistent by exact integer "
           "arithmetic"),
    ("R6", "all 15 supplied questions are answered right through the current "
           "`tool leechlean` and the corrupted control is flagged"),
    ("R7", "the round closed its own intake gate: past `tested`, no gap and a "
           "passing final check"),
    ("R8", "the audit is reachable, exact and clean: 0 float sites, supplied "
           "bytes unchanged, the register row moves, and no held check, "
           "stored retake or Lean claim"),
)


def _holds(rep: Dict[str, object]) -> Dict[str, bool]:
    folder = rep["folder"]
    port = rep["port"]
    lean = rep["lean"]
    record = rep["record"]
    stored = rep["stored"]
    questions = rep["questions"]
    static = rep["static"]
    r1 = bool(
        folder["files"] == FOLDER_FILES
        and folder["bytes"] == FOLDER_BYTES
        and folder["digest"] == FOLDER_DIGEST
        and folder["kinds"] == FOLDER_KINDS
        and folder["digest_same_after"] is True)
    r2 = bool(
        port["rows"] and all(row["status"] == "same"
                             for row in port["rows"])
        and port["tool_present"] is True
        and port["routes"] >= 1
        and port["cases_mentions"] > 0
        and port["provisional_mentions"] > 0)
    lean_files = {row["name"]: row for row in lean["files"]}
    codec_status = (lean_files.get("LeechLeanCodec.lean", {})
                    .get("status"))
    others_same = all(
        row["status"] == "same" for row in lean["files"]
        if row["name"] != "LeechLeanCodec.lean")
    totals = lean["totals"]
    r3 = bool(
        len(lean["files"]) == 6 and others_same
        and codec_status == "different"
        and lean["codec"]["supplied_misspelled"] is True
        and lean["codec"]["tree_fixed"] is True
        and all(lean["audit_imports"].values())
        and totals["sorry"] == 0 and totals["admit"] == 0
        and totals["axiom"] == 0 and totals["native_decide"] == 0)
    r4 = bool(
        not record["logs"]["codec_exit_137"]
        and not record["logs"]["complete_aborted"]
        and record["summary"]["says_both_compiled"] is True
        and record["summary"]["says_codec_open"] is False
        and record["study"]["i2_pending"] is False)
    r5 = bool(stored["consistent"] is True)
    r6 = bool(
        questions["answered"] == 15 and questions["refused"] == 0
        and questions["controls_flagged"] == 1
        and questions["controls_held"] == 6
        and questions["flagged_control_flagged"] is True)
    r7 = bool(
        record["record"]["stage"] in CLOSED_STAGES
        and record["record"]["gaps"] == 0
        and record["check"]["errors"] == 0)
    r8 = bool(
        static["float_sites"] == {}
        and static["certain_float_divisions"] == []
        and static["imports_supplied"] is False
        and folder["digest_same_after"] is True
        and static["register"]["row_found"] is True
        and static["register"]["verdict"] == "taken"
        and rep["refusals"]["held_checks_run"] is False
        and rep["refusals"]["stored_measurement_not_retaken"] is True
        and rep["refusals"]["lean_verified"] is False)
    return {"R1": r1, "R2": r2, "R3": r3, "R4": r4, "R5": r5, "R6": r6,
            "R7": r7, "R8": r8}


def marks(rep: Optional[Dict[str, object]] = None
          ) -> Tuple[Tuple[str, str, bool], ...]:
    """``(name, declared statement, held)`` for the eight module marks."""
    full = report() if rep is None else rep
    held = _holds(full)
    return tuple((name, statement, held[name]) for name, statement in MARKS)


def marks_report(rep: Optional[Dict[str, object]] = None
                 ) -> Dict[str, object]:
    """The marks counted: how many hold, and which ones miss."""
    got = marks(rep)
    return {"marks": len(got), "met": sum(1 for _, _, ok in got if ok),
            "missed": [name for name, _, ok in got if not ok]}


def report() -> Dict[str, object]:
    """Everything the audit finds, with the marks declared first."""
    folder = folder_report()
    folder["digest"] = folder_digest(folder["entries"])
    facts: Dict[str, object] = {
        "item": ITEM_ID,
        "folder": folder,
        "port": port_report(),
        "lean": lean_report(),
        "record": record_report(),
        "stored": stored_report(),
        "questions": questions_report(),
        "python": python_report(),
    }
    folder["digest_same_after"] = (
        folder_digest() == folder["digest"] == FOLDER_DIGEST)
    facts["static"] = self_report()
    facts["refusals"] = {
        "held_checks_run": False,
        "stored_measurement_not_retaken": True,
        "lean_verified": False,
        "supplied_module_imported": False,
    }
    facts["marks"] = marks_report(facts)
    return facts


def summary_lines(rep: Optional[Dict[str, object]] = None) -> List[str]:
    """Short plain lines for the tool and the command line, marks excluded."""
    full = report() if rep is None else rep
    folder = full["folder"]
    port = full["port"]
    lean = full["lean"]
    record = full["record"]
    stored = full["stored"]
    questions = full["questions"]
    python = full["python"]
    lean_rows = {row["name"]: row for row in lean["files"]}
    port_rows = {row["tree"]: row for row in port["rows"]}
    tree_leech = port_rows.get("src/glm_universal/reasoning/leech_lean.py", {})
    totals = lean["totals"]
    kinds = ", ".join(f"{value} {key}" for key, value in
                      sorted(folder["kinds"].items(),
                             key=lambda item: (-item[1], item[0])))
    logs = record["logs"]
    check = record["check"]
    stage = record["record"]["stage"]
    gaps = record["record"]["gaps"]
    return [
        (f"folder: {folder['files']} files, {folder['bytes']} bytes, digest "
         f"{folder['digest'][:12]}...; {kinds}; unchanged after report "
         f"({folder['digest_same_after']})"),
        (f"claimed port: {port['same']} same, {port['different']} different, "
         f"{port['absent']} absent of 8 paths; tree leech_lean.py is "
         f"{tree_leech.get('tree_lines')} lines against the supplied "
         f"{tree_leech.get('supplied_lines')}; tool leechlean present "
         f"({port['tool_present']}), routes {port['routes']}, evaluation "
         f"cases {port['cases_mentions']}, provisional {port['provisional_mentions']}; "
         f"patch {port['patch']['sections']} sections, {port['patch']['new_files']} "
         f"new files, {port['patch']['binary_files']} binary; tree Lean files "
         f"{port['tree_lean_files']} against the round's 442"),
        (f"Lean half: 6 supplied files; tree statuses "
         f"{[lean_rows[name]['status'] for name in (row['name'] for row in lean['files'])]}; "
         f"codec import repaired in tree ({lean['codec']['tree_fixed']}) "
         f"from supplied misspelling ({lean['codec']['supplied_misspelled']}); "
         f"named by AxiomAuditAll {sum(1 for v in lean['audit_imports'].values() if v)}/6; "
         f"code {totals['declarations']} declarations, sorry {totals['sorry']}, "
         f"admit {totals['admit']}, axiom {totals['axiom']}, native_decide "
         f"{totals['native_decide']} (raw comments hits: sorry "
         f"{totals['raw_sorry_hits']}, native_decide "
         f"{totals['raw_native_decide_hits']})"),
        (f"compile claim: codec log {logs['codec_compile']!r}, complete log "
         f"{logs['complete'][:44]!r}; summary says both compiled "
         f"({record['summary']['says_both_compiled']}) and codec open "
         f"({record['summary']['says_codec_open']}); study I2 pending "
         f"({record['study']['i2_pending']}), I4 pending "
         f"({record['study']['i4_pending']}); marks met "
         f"{record['study']['met']}"),
        (f"gate record: stage {stage}, gaps {gaps}; final check "
         f"{check['records']} records, {check['errors']} errors, "
         f"{check['notes']} notes, verdict {check['verdict']}"),
        (f"stored report: {stored['grades_right']}/{stored['grades_total']} "
         f"right, wrong {stored['wrong']}, baseline {stored['baseline_right']}/15, "
         f"controls {stored['control_refused']} refused and "
         f"{stored['control_flagged']} flagged; part "
         f"{stored['loo'].get('part_hits')}/{stored['loo'].get('part_total')} = "
         f"{stored['part_percent']}, move {stored['loo'].get('move_hits')}/"
         f"{stored['loo'].get('move_total')} = {stored['move_percent']}, margin "
         f"{stored['margin_per_mille']} per-mille; arithmetic consistent "
         f"({stored['consistent']})"),
        (f"current surface: questions answered {questions['answered']}/15, "
         f"refused {questions['refused']}; controls refused "
         f"{questions['controls_refused']}, flagged {questions['controls_flagged']}, "
         f"held {questions['controls_held']}/6; {questions['distinct_commands']} "
         f"distinct commands over 15 entries (q1 = q4, q8 = q9 = q15)"),
        (f"supplied Python: {python['exact_files']}/7 exact (0 float sites); "
         f"imports random {python['imports_random']}, imports numpy "
         f"{python['imports_numpy']} (the item battery)"),
        ("round answer: the supplied round's port, tool and 15/15 help are "
         "not in the tree; what stands is its six Lean files and the stored "
         "report's arithmetic; the owner-side Lean build remains open."),
    ]


def topic_lines(rep: Optional[Dict[str, object]] = None,
                topic: str = "") -> List[str]:
    """The summary lines for one tool topic; an empty topic gives all."""
    lines = summary_lines(rep)
    key = topic.strip().lower()
    if key == "files":
        return lines[0:1]
    if key == "port":
        return lines[1:2]
    if key == "lean":
        return lines[2:4]
    if key == "report":
        return lines[5:6] + lines[8:9]
    if key == "questions":
        return lines[6:7]
    return lines
