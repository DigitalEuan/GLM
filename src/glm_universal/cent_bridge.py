"""The cent transfer compiler, as the GLM's source of proposals.

*Last altered 20 December 2026 (Phase 417: adds ``capability_registry`` and
``refutation_ledger`` for the supplied ``tools/export_capabilities.py`` and
``review/refuter_demo.py`` scripts, both read through subprocesses with
bytecode writing disabled).*

*Last altered 20 December 2026 (Phase 416: adds ``transfer_validate`` for the
compiler's own single-operation transfer validation and disables bytecode in
its subprocesses).*

*Created 14 November 2026 (platform round, cent compiler round 1).*

The compiler is a supplied system filed at ``source_material/ToDo/cent_compiler_v12``
(intake item ``cent_compiler_v12``).  It answers two questions the GLM does not
answer itself: given a problem statement, which declared physical or
information methods could compute it (``discover``); and given an operation,
what are the reviewable proposals for realising it, with a test handoff
(``propose``).

This module is the one way the GLM asks.  It is a subprocess bridge, not an
import: the compiler is a separate system with its own gate, grammar and
review ledger, and the GLM must be able to run without the supply folder at
all.  Nothing here writes, nothing here measures, and no value is invented --
what comes back is the compiler's own JSON, parsed, with its schema carried
through so a caller can see which of the compiler's schemas it is holding.

Usage::

    PYTHONPATH=src python3 -m glm_universal.cent_bridge "compute an irrational value"
    PYTHONPATH=src python3 -m glm_universal.cent_bridge --propose sqrt --target glm-reference
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence

from .constants import source_material_item

#: The intake item that holds the compiler.  One folder, one system.
CENT_ITEM = "cent_compiler_v12"
#: The launcher inside that folder (``python3 cent <command>``).
CENT_LAUNCHER = "cent"


class CentUnavailable(RuntimeError):
    """The compiler is not in this checkout, so it cannot be asked."""


class CentError(RuntimeError):
    """The compiler ran but did not answer: a non-zero exit or no JSON."""


def cent_directory() -> Path:
    """The folder the compiler is filed in (whether or not it exists)."""
    return source_material_item(CENT_ITEM)


def available() -> bool:
    """Is the compiler present and launchable in this checkout?"""
    folder = cent_directory()
    return (folder / CENT_LAUNCHER).is_file() and (folder / "cent_compiler").is_dir()


def _require() -> Path:
    folder = cent_directory()
    if not available():  # pragma: no cover - message path, tested via monkeypatch
        raise CentUnavailable(
            f"the cent compiler is not in this checkout: looked for "
            f"{folder / CENT_LAUNCHER}; the intake item is {CENT_ITEM}"
        )
    return folder


def _run(command: Sequence[str], *, timeout: int) -> Dict[str, Any]:
    """Run one ``cent`` command and return its parsed JSON payload."""
    folder = _require()
    argv: List[str] = [sys.executable, str(folder / CENT_LAUNCHER), *command, "--json"]
    try:
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        completed = subprocess.run(
            argv,
            cwd=str(folder),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            env=env,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CentError(f"cent {' '.join(command)} could not be run: {exc}") from exc
    if completed.returncode != 0:
        detail = (completed.stderr or "").strip().splitlines()
        #  The compiler's *first* line is its reason ("parse: invalid
        #  syntax ..."); the last is the usage example.
        raise CentError(
            f"cent {' '.join(command)} failed with exit {completed.returncode}: "
            f"{detail[0] if detail else 'no stderr'}"
        )
    try:
        payload = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        #  The compiler answers a malformed input in prose even under
        #  `--json`; its first line is the reason, and it is passed on.
        lines = (completed.stdout or completed.stderr or "").strip().splitlines()
        reason = lines[0] if lines else "no output"
        raise CentError(
            f"cent {' '.join(command)} did not return JSON: {reason}") from exc
    if not isinstance(payload, dict):
        raise CentError(f"cent {' '.join(command)} returned {type(payload).__name__}, not an object")
    return payload


def discover(problem: str, *, domain: Optional[str] = None,
             limit: int = 20, timeout: int = 120) -> Dict[str, Any]:
    """Find the declared methods that could compute ``problem``.

    Returns the compiler's ``cent-discovery/1`` payload: the parsed problem
    (behaviour, object, goals), whether anything matched, and the candidate
    methods with their declared evidence.  An unmatched problem is an answer,
    not an error: ``payload["matched"]`` is ``False`` and the payload still
    says what it read.
    """
    command = ["discover", problem, "--limit", str(int(limit))]
    if domain:
        command += ["--domain", domain]
    return _run(command, timeout=timeout)


def propose(operation: str, *, target: str = "glm-reference", top: int = 3,
            trial: bool = False, timeout: int = 180) -> Dict[str, Any]:
    """Build reviewable proposals for ``operation`` on ``target``.

    Returns the compiler's proposal bundle: each proposal carries its
    mechanism, its adapter, the handoff command and the fixed test vectors it
    would be executed over.  ``trial=True`` also runs the ready proposals over
    those vectors (the compiler's own ``--trial``).
    """
    command = ["propose", operation, "--target", target, "--top", str(int(top))]
    if trial:
        command.append("--trial")
    return _run(command, timeout=timeout)


def compile_formula(formula: str, *, top: int = 6,
                    timeout: int = 180) -> Dict[str, Any]:
    """Compile one formula through the whole pipeline (``cent compile``).

    Returns the compiler's ``cent-compile/1`` payload: the GBP DAG of atomic
    steps, the DC enumeration of physical implementations, the cost ranking,
    the five-layer fidelity trace, the netlist and the output certificate.
    Every ranked implementation is a *declared proposal*; the payload says so
    in its own boundary block, and :mod:`glm_universal.reasoning.
    physical_compiler` passes that on rather than dropping it.
    """
    payload = _run(["compile", formula, "--top", str(int(top))], timeout=timeout)
    if payload.get("schema") != "cent-compile/1":
        raise CentError(
            f"cent compile returned schema {payload.get('schema')!r}, not cent-compile/1")
    if not payload.get("ok"):
        raise CentError(f"cent compile refused {formula!r}: "
                        f"{payload.get('error') or payload.get('notes') or 'no reason given'}")
    return payload


def transfer_validate(operation: str, *, target: str = "glm-reference",
                      mechanism: Optional[str] = None,
                      timeout: int = 180) -> Dict[str, Any]:
    """Run the compiler's own single-operation transfer validation.

    Returns its ``cent-transfer-validation/1`` payload: the fixed vectors,
    checks, metrics and ``cent-transfer-certificate/1`` block.  A refused
    operation raises :class:`CentError` with the compiler's own reason.
    """
    command = ["transfer", operation, "--target", target]
    if mechanism:
        command += ["--mechanism", mechanism]
    command.append("--validate")
    return _run(command, timeout=timeout)


def _run_script(relative: Sequence[str], args: Sequence[str] = (),
                *, timeout: int = 180) -> Dict[str, Any]:
    """Run one supplied Python script through a subprocess and parse its JSON.

    The script is never imported: this is the same read-only subprocess
    boundary as :func:`_run`.  Bytecode writing is disabled so a probe leaves
    no file in the supplied item.
    """
    folder = _require()
    script = folder.joinpath(*relative)
    if not script.is_file():
        raise CentUnavailable(f"the supplied script is not in this checkout: {script}")
    argv = [sys.executable, str(script), *args]
    try:
        env = dict(os.environ)
        env["PYTHONDONTWRITEBYTECODE"] = "1"
        completed = subprocess.run(
            argv,
            cwd=str(folder),
            capture_output=True,
            text=True,
            timeout=timeout,
            check=False,
            env=env,
        )
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise CentError(f"{' '.join(relative)} could not be run: {exc}") from exc
    if completed.returncode != 0:
        detail = (completed.stderr or completed.stdout or "").strip().splitlines()
        raise CentError(
            f"{' '.join(relative)} failed with exit {completed.returncode}: "
            f"{detail[0] if detail else 'no output'}"
        )
    try:
        payload = json.loads(completed.stdout)
    except json.JSONDecodeError as exc:
        lines = (completed.stdout or completed.stderr or "").strip().splitlines()
        reason = lines[0] if lines else "no output"
        raise CentError(f"{' '.join(relative)} did not return JSON: {reason}") from exc
    if not isinstance(payload, dict):
        raise CentError(
            f"{' '.join(relative)} returned {type(payload).__name__}, not an object")
    return payload


def capability_registry(*, timeout: int = 180) -> Dict[str, Any]:
    """Render the supplied compiler's capability registry as ``cent-capabilities/1``."""
    return _run_script(("tools", "export_capabilities.py"), timeout=timeout)


def refutation_ledger(*, timeout: int = 180) -> Dict[str, Any]:
    """Render the supplied compiler's Tier-D refutation ledger as JSON."""
    return _run_script(("review", "refuter_demo.py"), ("--json",), timeout=timeout)


def originate(*, search: str = "analogies", timeout: int = 180) -> Dict[str, Any]:
    """Run the compiler's own origination search and return its ledger.

    ``search="analogies"`` is the D8 search over the seven declared TIER-3
    analogies; ``search="scale"`` is the D9 search over the declared wheel
    corpus.  The ledger lists every declared analogy with its verdict --
    accepted with the reason, or refused with the reason -- and the transfers
    it originated, each carrying its oracle vectors.  This is the compiler
    originating rather than retrieving: the answer is not in any corpus entry
    the GLM could have read.
    """
    if search not in {"analogies", "scale"}:
        raise ValueError(f"search must be 'analogies' or 'scale', not {search!r}")
    return _run(["originate", "--search", search], timeout=timeout)


def main(argv: Optional[Sequence[str]] = None) -> int:
    """``python3 -m glm_universal.cent_bridge [--propose OP] [--originate SEARCH] QUESTION``."""
    args = list(sys.argv[1:] if argv is None else argv)
    if not available():
        print(f"cent compiler unavailable: {cent_directory()}")
        return 2
    if any(a in {"-h", "--help"} for a in args):
        print(__doc__)
        return 0
    propose_operation: Optional[str] = None
    originate_search: Optional[str] = None
    target = "glm-reference"
    words: List[str] = []
    index = 0
    while index < len(args):
        token = args[index]
        if token == "--propose" and index + 1 < len(args):
            propose_operation = args[index + 1]
            index += 2
            continue
        if token == "--originate":
            search = "analogies"
            if index + 1 < len(args) and args[index + 1] in {"analogies", "scale"}:
                search = args[index + 1]
                index += 1
            originate_search = search
            index += 1
            continue
        if token == "--target" and index + 1 < len(args):
            target = args[index + 1]
            index += 2
            continue
        words.append(token)
        index += 1
    try:
        if originate_search is not None:
            payload = originate(search=originate_search)
            print(f"ORIGINATE  {originate_search}")
        elif propose_operation is not None:
            payload = propose(propose_operation, target=target)
            print(f"PROPOSALS  {propose_operation} on {target}")
        else:
            question = " ".join(words).strip()
            if not question:
                print("give a problem statement, or --propose OPERATION")
                return 2
            payload = discover(question)
            print(f"DISCOVER   {question}")
            matched = payload.get("matched")
            print(f"matched    {'yes' if matched else 'no'}")
            problem = payload.get("problem") or {}
            if problem.get("goals"):
                print("goals      " + ", ".join(problem["goals"]))
    except (CentUnavailable, CentError) as exc:
        print(f"cent: {exc}")
        return 1
    print(json.dumps(payload, indent=2))
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
