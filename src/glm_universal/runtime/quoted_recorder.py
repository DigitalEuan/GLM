"""Report for the quoted recorder armed at package import (QUOTED_RECORDER_STUDY).

This module measures exactly what ``studies/QUOTED_RECORDER_STUDY.md``
declares: in one fresh process the package import arms the recorder and an
empty block with ``include_prior=True`` names the one stored measurement the
package opened at import (``data_objects/_data/physics_660.json``), while a
plain block still names only reads inside it; both answer censuses request the
prior reading at their call sites; ``disarm()`` restores the saved open
functions.  It is cold: no answering path calls it.

*Created 1 January 2027 (Phase 572: implementation of QUOTED_RECORDER_STUDY,
declared before this module existed; committed as 7f1b9021).*
"""

from __future__ import annotations

import ast
import importlib
import inspect
import json
import os
import subprocess
import sys
import textwrap
from pathlib import Path
from typing import Any, Dict, List, Tuple

from .. import quoted_measurements as qm
from ..reasoning import exactness as _exactness

__all__ = [
    "MARKS", "PRIOR_MEASUREMENT", "READ_TARGET", "CALL_SITES", "EXACT_FILES",
    "FRESH_SCRIPT", "fresh_probe", "call_sites", "stored_quoted",
    "exactness_report", "marks", "quoted_recorder_report",
]

#: The stored measurement the package opens during its own import.
PRIOR_MEASUREMENT = "data_objects/_data/physics_660.json"

#: The stored measurement the fresh probe reads inside its blocks.
READ_TARGET = "reasoning/_data/stacked_dialogue_study.json"

#: The answer censuses whose call sites must request the prior reading.
CALL_SITES: Tuple[Tuple[str, str], ...] = (
    ("glm_universal.reasoning.evidence_model_study", "compute"),
    ("glm_universal.reasoning.evidence_in_use_study", "result_row"),
)

#: The modules the exactness check reads.
EXACT_FILES: Tuple[str, ...] = (
    "quoted_measurements.py",
    "__init__.py",
    "reasoning/evidence_model_study.py",
    "reasoning/evidence_in_use_study.py",
    "runtime/quoted_recorder.py",
)

#: Declared marks R1-R4.
MARKS: Tuple[Tuple[str, str], ...] = (
    ("R1", "in a fresh process package import leaves the recorder armed, and "
           "the empty prior block names exactly the stored measurement the "
           "package opened at import"),
    ("R2", "the plain block keeps its contract and a prior block names the "
           "prior read plus its own read; a non-_data read and a write-mode "
           "open add nothing"),
    ("R3", "both answer censuses request the prior reading at their call "
           "sites; the stored quoted lists are recorded and left unchanged"),
    ("R4", "after a block the recorder is still armed; disarm() restores the "
           "saved open functions; the changed and read modules have 0 float "
           "sites"),
)

#: The fresh-process probe, run in one new interpreter.  It reads no answer
#: and changes no stored file.
FRESH_SCRIPT = """
import builtins, io, json, tempfile
from pathlib import Path

plain_builtin, plain_io = builtins.open, io.open
import glm_universal
from glm_universal import quoted_measurements as qm

root = qm.PACKAGE_ROOT
armed_at_import = (bool(qm.armed())
                   and builtins.open is not plain_builtin
                   and io.open is not plain_io)
with qm.recording(include_prior=True) as seen:
    pass
prior_empty = sorted(seen)
with qm.recording() as seen:
    pass
plain_empty = sorted(seen)
with qm.recording() as seen:
    (root / %r).read_text(encoding="utf-8")
plain_read = sorted(seen)
with qm.recording(include_prior=True) as seen:
    (root / %r).read_text(encoding="utf-8")
prior_read = sorted(seen)
prior_excluded = sorted(qm.arm())
with tempfile.TemporaryDirectory() as tmp:
    with qm.recording(include_prior=True) as seen:
        (root / "integrity.py").read_text(encoding="utf-8")
        (Path(tmp) / "x.json").write_text("{}", encoding="utf-8")
excluded = sorted(seen)
excluded_added = sorted(seen - set(prior_excluded))
armed_after = (bool(qm.armed())
               and builtins.open is not plain_builtin
               and io.open is not plain_io)
qm.disarm()
restored = ((not qm.armed())
            and builtins.open is plain_builtin
            and io.open is plain_io)
print(json.dumps({
    "armed_at_import": armed_at_import,
    "prior_empty": prior_empty,
    "plain_empty": plain_empty,
    "plain_read": plain_read,
    "prior_read": prior_read,
    "prior_excluded": prior_excluded,
    "excluded": excluded,
    "excluded_added": excluded_added,
    "armed_after": armed_after,
    "restored": restored,
}, sort_keys=True))
""" % (READ_TARGET, READ_TARGET)


def fresh_probe() -> Dict[str, Any]:
    """Run the declared fresh-process probe and read its JSON answer."""
    src = str(Path(__file__).resolve().parents[2])
    env = dict(os.environ)
    old = env.get("PYTHONPATH")
    env["PYTHONPATH"] = src + ((os.pathsep + old) if old else "")
    env["PYTHONDONTWRITEBYTECODE"] = "1"
    done = subprocess.run([sys.executable, "-c", FRESH_SCRIPT],
                          capture_output=True, text=True, env=env,
                          timeout=120)
    if done.returncode != 0:
        return {"error": done.stderr[-2000:] or f"exit {done.returncode}"}
    return json.loads(done.stdout.strip().splitlines()[-1])


def _site_requests_prior(module_name: str, function_name: str
                         ) -> Dict[str, Any]:
    """Whether one call site passes ``recording(include_prior=True)``."""
    module = importlib.import_module(module_name)
    function = getattr(module, function_name)
    tree = ast.parse(textwrap.dedent(inspect.getsource(function)))
    requested = False
    for node in ast.walk(tree):
        if (isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "recording"):
            for keyword in node.keywords:
                if (keyword.arg == "include_prior"
                        and isinstance(keyword.value, ast.Constant)
                        and keyword.value.value is True):
                    requested = True
    return {"module": module_name, "function": function_name,
            "include_prior": requested}


def call_sites() -> List[Dict[str, Any]]:
    """The two answer-census call sites, read from their function sources."""
    return [_site_requests_prior(module, function)
            for module, function in CALL_SITES]


def stored_quoted() -> Dict[str, int]:
    """The stored ``quoted`` list length of each answer census, unchanged."""
    out: Dict[str, int] = {}
    for module_name, _ in CALL_SITES:
        module = importlib.import_module(module_name)
        data = module.measurements() or {}
        out[module_name.rsplit(".", 1)[-1]] = len(data.get("quoted", ()))
    return out


def exactness_report() -> Dict[str, Any]:
    """Float-site scan for the changed and read modules."""
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, Dict[str, int]] = {}
    divisions: Dict[str, List[object]] = {}
    for name in EXACT_FILES:
        path = (Path(__file__).resolve() if name == "runtime/quoted_recorder.py"
                else root / name)
        resolved = path.resolve()
        sites[name] = _exactness.module_float_sites(resolved)
        divisions[name] = list(
            _exactness.module_certain_float_divisions(resolved))
    passed = (all(not value for value in sites.values())
              and all(not value for value in divisions.values()))
    return {
        "passed": passed,
        "float_sites": sites,
        "certain_float_divisions": divisions,
    }


def marks(report: Dict[str, Any]) -> Dict[str, bool]:
    """Compute marks R1-R4 from the measured report."""
    fresh = report["fresh"]
    prior = [PRIOR_MEASUREMENT]
    both = sorted([PRIOR_MEASUREMENT, READ_TARGET])
    r1 = (fresh.get("armed_at_import") is True
          and fresh.get("prior_empty") == prior)
    r2 = (fresh.get("plain_empty") == []
          and fresh.get("plain_read") == [READ_TARGET]
          and fresh.get("prior_read") == both
          and fresh.get("excluded") == fresh.get("prior_excluded")
          and fresh.get("excluded_added") == [])
    r3 = (all(site["include_prior"] is True
              for site in report["call_sites"])
          and all(count > 0 for count in report["stored"].values()))
    r4 = (fresh.get("armed_after") is True
          and fresh.get("restored") is True
          and bool(report["exactness"]["passed"]))
    return {"R1": r1, "R2": r2, "R3": r3, "R4": r4}


def quoted_recorder_report() -> Dict[str, Any]:
    """Full report: fresh-process probe, call sites, stored lists and R1-R4."""
    report: Dict[str, Any] = {
        "study": "QUOTED_RECORDER_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "7f1b9021",
            "note": "study manifest committed before the process-wide "
                    "recorder existed",
        },
        "prior_measurement": PRIOR_MEASUREMENT,
        "read_target": READ_TARGET,
        "fresh": fresh_probe(),
        "call_sites": call_sites(),
        "stored": stored_quoted(),
        "exactness": exactness_report(),
    }
    report["marks"] = marks(report)
    return report
