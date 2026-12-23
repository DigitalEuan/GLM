"""``glm_universal.reasoning.wiring_availability`` -- one exact census of what the GLM can reach.

Measures the current wiring of the machine, with integers and names only:

* **tools** -- every declared toolbox tool: unique names, module import,
  study file existence, phrase openings covering tools, unmatched templates;
* **studies** -- every study manifest: `recomputed_by` holds at least one
  dotted `glm_universal.*` name and all of them resolve, or no dotted name is
  given (hand-written or nothing to recompute); unresolved names are counted;
* **intake** -- every ledger record: stage counts, `glm_use` pass/none/fail
  counts, ToDo records and the ToDo items never run through the GLM;
* **reasoning** -- `toolbox.wiring_census()`: reasoning modules reached from
  the answering path, declared measurement-only, undeclared, stale.

*Created 23 December 2026 (Phase 479, WIRING_ROUND_STUDY, mark R7).*
"""

from __future__ import annotations

import importlib
import re
from collections import Counter
from pathlib import Path
from typing import Dict, List, Set

import yaml

__all__ = ["measure", "answer_text", "report"]

ROOT = Path(__file__).resolve().parents[3]
STUDIES = ROOT / "studies"
INTAKE = ROOT / "source_material" / "INTAKE.yaml"
DOTTED = re.compile(r"glm_universal(?:\.[A-Za-z_][A-Za-z0-9_]*)+")


def _tools_report(toolbox) -> Dict[str, object]:
    tools = toolbox.TOOLS
    names = [tool.name for tool in tools]
    name_set = set(names)
    import_failures: List[List[str]] = []
    imported = 0
    for tool in tools:
        try:
            importlib.import_module("glm_universal." + tool.module)
            imported += 1
        except Exception as exc:  # pragma: no cover - recorded as failure
            import_failures.append([tool.name, type(exc).__name__])
    study_refs = sorted({tool.study for tool in tools})
    missing = [path for path in study_refs if not (ROOT / path).exists()]
    unmatched: List[str] = []
    for _pattern, template in toolbox.TOOL_PHRASES:
        text = template[5:] if template.startswith("tool ") else template
        base = text.split("{")[0].strip()
        if not any(name.startswith(base) or base.startswith(name)
                   for name in name_set):
            unmatched.append(template)
    with_opening: Set[str] = set()
    for _pattern, template in toolbox.TOOL_PHRASES:
        for name in name_set:
            if template.startswith("tool " + name):
                with_opening.add(name)
    without = sorted(name_set - with_opening)
    return {
        "count": len(tools),
        "unique_names": len(name_set) == len(names),
        "modules_import": imported,
        "import_failures": import_failures,
        "study_refs": len(study_refs),
        "study_refs_exist": len(study_refs) - len(missing),
        "study_refs_missing": missing,
        "phrase_openings": len(toolbox.TOOL_PHRASES),
        "tools_with_opening": len(with_opening),
        "tools_without_opening": without,
        "unmatched_templates": unmatched,
    }


def _studies_report() -> Dict[str, object]:
    manifests = sorted(STUDIES.glob("*.yaml"))
    resolved = 0
    no_name = 0
    unresolved: List[List[str]] = []
    for path in manifests:
        data = yaml.safe_load(path.read_text(encoding="utf-8")) or {}
        text = str(data.get("recomputed_by") or "")
        names = DOTTED.findall(text)
        if not names:
            no_name += 1
            continue
        good = True
        for name in names:
            parts = name.split(".")
            try:
                module = importlib.import_module(".".join(parts[:-1]))
                if not hasattr(module, parts[-1]):
                    good = False
            except Exception:
                good = False
        if good:
            resolved += 1
        else:
            unresolved.append([path.stem, text])
    return {
        "manifests": len(manifests),
        "with_resolvable_names": resolved,
        "no_dotted_name": no_name,
        "unresolved": unresolved,
    }


def _intake_report() -> Dict[str, object]:
    data = yaml.safe_load(INTAKE.read_text(encoding="utf-8")) or {}
    items = data.get("items", [])
    stages = Counter(str(record.get("stage") or "") for record in items)
    statuses = Counter()
    for record in items:
        use = record.get("glm_use")
        if isinstance(use, dict) and use.get("status"):
            statuses[str(use["status"])] += 1
        else:
            statuses["none"] += 1
    todo = [record for record in items
            if str(record.get("path") or "").startswith("ToDo")]
    never_run = sorted(str(record.get("id")) for record in todo
                       if not record.get("glm_use"))
    return {
        "records": len(items),
        "stages": dict(sorted(stages.items())),
        "glm_use_pass": statuses.get("pass", 0),
        "glm_use_fail": statuses.get("fail", 0),
        "glm_use_none": statuses.get("none", 0),
        "todo": len(todo),
        "todo_never_run": never_run,
        "todo_never_run_count": len(never_run),
    }


def measure() -> Dict[str, object]:
    """The exact availability census of the current tree."""
    from glm_universal.runtime import toolbox
    return {
        "tools": _tools_report(toolbox),
        "studies": _studies_report(),
        "intake": _intake_report(),
        "reasoning": toolbox.wiring_census(),
        "held_checks_run": False,
        "lean_verified": False,
    }


def answer_text(report: Dict[str, object]) -> str:
    tools = report["tools"]
    studies = report["studies"]
    intake = report["intake"]
    reasoning = report["reasoning"]
    never = intake["todo_never_run"]
    return (
        f"wiring availability: tools {tools['count']}, "
        f"unique names {tools['unique_names']}, "
        f"modules import {tools['modules_import']}/{tools['count']}, "
        f"tool study refs exist {tools['study_refs_exist']}/{tools['study_refs']}, "
        f"{tools['phrase_openings']} phrase openings cover "
        f"{tools['tools_with_opening']} tools, unmatched templates "
        f"{len(tools['unmatched_templates'])}; studies {studies['manifests']} "
        f"manifests, {studies['with_resolvable_names']} with all named functions "
        f"resolving, {studies['no_dotted_name']} with no dotted name, "
        f"{len(studies['unresolved'])} unresolved; intake {intake['records']} "
        f"records, glm_use pass {intake['glm_use_pass']} / none "
        f"{intake['glm_use_none']} / fail {intake['glm_use_fail']}, ToDo "
        f"{intake['todo']}, never run {intake['todo_never_run_count']}"
        + (f" ({', '.join(never)})" if never else "")
        + f"; reasoning {reasoning['reasoning']} modules: "
        f"{reasoning['reached']} reached, {len(reasoning['declared'])} declared, "
        f"undeclared {len(reasoning['undeclared'])}, stale "
        f"{len(reasoning['stale_declarations'])}"
    )


def report() -> str:
    return answer_text(measure())


if __name__ == "__main__":  # pragma: no cover
    print(report())
