"""``glm_universal.reasoning.idle_parts`` -- the parts of the machine that
nothing runs.

The owner asked, 13 December 2026: search for pointless things, list them, and
either find a point for each by using it or move it aside with a clear note so
it does not come back.  A part is *pointless* here in the one sense that can be
measured and never argued: **nothing in the tree names it**.  No module imports
it, no test asks it, no question reaches it.  It may still be good code; the
claim is only that nothing runs it.

The rule, stated once and applied by this module:

* **a package module is idle** when no other ``.py`` file under ``src/`` or
  ``scripts/`` names its stem.  ``tests/`` is read as part of that set, so a
  test is a reader.  ``__init__.py`` is not a module of its own, and
  ``intake/compat/`` is exempt: the intake loads one of those by name as a
  stand-in for a script an item names and did not bring
  (``intake.actions``'s compat rule), so the name is a run and not an import.
* **a tool is idle** when no test file names it **and** no English opening
  reaches it (:data:`toolbox.TOOL_PHRASES`).  Such a tool answers only to a
  person who already knows its name, and the machine has no road to it.

The count is pinned in :data:`glm_universal.constants.IDLE_PARTS`, so the list
can only fall: ``tests/test_idle_parts.py`` fails when a new part arrives with
nothing to run it.  Every part that *was* found idle on 13 December 2026 has a
point now, and the study ``studies/IDLE_PARTS_STUDY.md`` says what each one is.

It reads text; it runs nothing, builds no float and writes no file.

*Created 13 December 2026 (Phase 250: the idle-parts census).*
"""
from __future__ import annotations

import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Tuple

from ..constants import IDLE_PARTS, REPOSITORY_ROOT

__all__ = [
    "SCAN_DIRS", "EXEMPT_MODULES", "idle_modules", "phrased_tools",
    "idle_tools", "report", "marks", "marks_report",
]

#: Where the census reads for a name: the machine's code and the scripts.
SCAN_DIRS: Tuple[str, ...] = ("src", "scripts")

#: Modules named by a rule rather than by an import, with the rule.  The
#: intake's compat folder is loaded by name from the item's own script, so a
#: file there is run by every `intake retest` of that item and is not idle.
EXEMPT_MODULES: Mapping[str, str] = {
    "intake/compat/": "the intake loads it by name as a stand-in for a script "
                      "an item names and did not bring (actions._COMPAT)",
}


#: The names one file mentions.  The census reads each file once and keeps
#: the words, because a regex per module per file costs minutes.
_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")
_CACHE: Dict[Path, Dict[Path, frozenset]] = {}
_REPORTS: Dict[Path, Dict[str, Any]] = {}


def _scan(root: Optional[Path] = None) -> Dict[Path, frozenset]:
    """Every ``.py`` file the census reads, and the words it mentions."""
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    if base in _CACHE:
        return _CACHE[base]
    out: Dict[Path, frozenset] = {}
    for name in SCAN_DIRS:
        for path in sorted((base / name).rglob("*.py")):
            if "__pycache__" in path.parts:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            out[path] = frozenset(_NAME.findall(text))
    _CACHE[base] = out
    return out


def _named(names: Mapping[Path, frozenset], stem: str, me: Path) -> List[Path]:
    """The files, other than ``me``, that name ``stem`` as a word."""
    return [path for path, words in names.items()
            if path != me and stem in words]


def _package_modules(root: Optional[Path] = None) -> List[Path]:
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    package = base / "src" / "glm_universal"
    out: List[Path] = []
    for path in sorted(package.rglob("*.py")):
        if "__pycache__" in path.parts or path.name == "__init__.py":
            continue
        if "tests" in path.relative_to(package).parts:
            continue
        relative = path.relative_to(base).as_posix()
        if any(key in relative for key in EXEMPT_MODULES):
            continue
        out.append(path)
    return out


def idle_modules(root: Optional[Path] = None) -> List[str]:
    """The package modules no other file names, as repository paths."""
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    names = _scan(base)
    out: List[str] = []
    for path in _package_modules(base):
        if not _named(names, path.stem, path):
            out.append(path.relative_to(base).as_posix())
    return sorted(out)


def phrased_tools() -> List[str]:
    """The tools an English opening reaches (:data:`toolbox.TOOL_PHRASES`)."""
    from ..runtime import toolbox as tb
    names = sorted((tool.name for tool in tb.TOOLS), key=len, reverse=True)
    out: List[str] = []
    for _pattern, template in tb.TOOL_PHRASES:
        asked = template[len("tool "):].strip() if template.startswith("tool ") else ""
        for name in names:
            if asked == name or asked.startswith(name + " "):
                out.append(name)
                break
    return sorted(set(out))


def idle_tools(root: Optional[Path] = None) -> List[str]:
    """The tools no test names and no English opening reaches."""
    from ..runtime import toolbox as tb
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    names = _scan(base)
    tests = [words for path, words in names.items()
             if path.parent.name == "tests"]
    reached = set(phrased_tools())
    out: List[str] = []
    for tool in tb.TOOLS:
        if tool.name in reached:
            continue
        #  A test names a tool as a phrase, so every word of its name must be
        #  there: `salvage second` is named by the words, not by one word.
        parts = tool.name.split()
        named = any(all(word in words for word in parts) for words in tests)
        if not named:
            out.append(tool.name)
    return sorted(out)


def report(root: Optional[Path] = None) -> Dict[str, Any]:
    """The census: what each rule found, and the count that is pinned."""
    from ..runtime import toolbox as tb
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    if base in _REPORTS:
        return dict(_REPORTS[base])
    modules = _package_modules(base)
    examples = [path for path in modules if path.parent.name == "examples"]
    idle_mods = idle_modules(base)
    idle_tools_ = idle_tools(base)
    idle = list(idle_mods) + ["tool " + name for name in idle_tools_]
    out = {
        "modules": len(modules),
        "examples": len(examples),
        "tools": len(tb.TOOLS),
        "phrased": len(phrased_tools()),
        "idle_modules": idle_mods,
        "idle_tools": idle_tools_,
        "idle": idle,
        "idle_count": len(idle),
        "pinned": IDLE_PARTS,
        "holds": len(idle) == IDLE_PARTS,
    }
    _REPORTS[base] = dict(out)
    return out


def marks(data: Optional[Mapping[str, Any]] = None) -> Dict[str, bool]:
    """The three marks, declared before the figures are read (D13).

    ``I1`` no package module is named by nothing; ``I2`` every tool is reached
    by a question or named by a test; ``I3`` the count is the pinned one, so a
    new idle part fails rather than joining a list nobody reads.
    """
    got = dict(data or report())
    return {
        "I1": not got["idle_modules"],
        "I2": not got["idle_tools"],
        "I3": got["holds"],
    }


def marks_report(data: Optional[Mapping[str, Any]] = None) -> Dict[str, Any]:
    """The marks with the ones that missed, named."""
    got = dict(data or report())
    state = marks(got)
    missed = [name for name, met in state.items() if not met]
    return {"marks": list(state), "met": len(state) - len(missed),
            "missed": missed, "state": state}
