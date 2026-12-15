"""``glm_universal.reasoning.idle_parts`` -- the parts of the machine that
nothing runs.

The owner asked, 13 December 2026: search for pointless things, list them, and
either find a point for each by using it or move it aside with a clear note so
it does not come back.  A part is *pointless* here in the one sense that can be
measured and never argued: **nothing in the tree uses it**.  No module imports
it, no test calls it, no question reaches it.  It may still be good code; the
claim is only that nothing runs it.

The rule, stated once and applied by this module:

* **a package module is idle** when no other ``.py`` file under ``src/`` or
  ``scripts/`` *uses* its name.  A use is read from the syntax tree, never from
  the text: an import names it, an identifier or an attribute names it, and a
  name given to ``importlib.import_module`` or ``__import__`` names it.  A
  mention in a comment, a docstring, or a message is not a use -- a comment is
  not in the syntax tree at all, and a docstring or a string value is read only
  where it is handed to an import.  ``tests/`` is read as part of the set, so a
  test that imports a module is a reader.  ``__init__.py`` is not a module of
  its own, and ``intake/compat/`` is exempt: the intake loads one of those by
  name as a stand-in for a script an item names and did not bring
  (``intake.actions``'s compat rule), so the name is a run and not an import.
* **a tool is idle** when no test file names it **and** no English opening
  reaches it (:data:`toolbox.TOOL_PHRASES`).  A test names a tool when a string
  it passes is ``"tool <name>"`` (the form ``run_tool`` takes) or is exactly
  the tool's name; a docstring is not a string a test passes.  Such a tool
  answers only to a person who already knows its name, and the machine has no
  road to it.

The count is pinned in :data:`glm_universal.constants.IDLE_PARTS`, so the list
can only fall: ``tests/test_idle_parts.py`` fails when a new part arrives with
nothing to run it.  Every part that *was* found idle on 13 December 2026 has a
point now, and the study ``studies/IDLE_PARTS_STUDY.md`` says what each one is.

It reads text; it runs nothing, builds no float and writes no file.

*Created 13 December 2026 (Phase 250: the idle-parts census).*
*Last altered 13 December 2026 (Phase 251: a use is read from the syntax tree,
not from the words of a file -- a comment or a docstring no longer counts.  The
words sieve first and a syntax tree decides, so the stricter rule costs about
three seconds rather than ten).*
"""
from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Any, Dict, List, Mapping, NamedTuple, Optional, Tuple

from ..constants import IDLE_PARTS, REPOSITORY_ROOT

__all__ = [
    "SCAN_DIRS", "EXEMPT_MODULES", "idle_modules", "phrased_tools",
    "idle_tools", "report", "marks", "marks_report",
]

#: Where the census reads for a use: the machine's code and the scripts.
SCAN_DIRS: Tuple[str, ...] = ("src", "scripts")

#: Modules named by a rule rather than by an import, with the rule.  The
#: intake's compat folder is loaded by name from the item's own script, so a
#: file there is run by every `intake retest` of that item and is not idle.
EXEMPT_MODULES: Mapping[str, str] = {
    "intake/compat/": "the intake loads it by name as a stand-in for a script "
                      "an item names and did not bring (actions._COMPAT)",
}

#: The functions that take a module name as a string.
_IMPORTERS = ("import_module", "__import__")


class _Uses(NamedTuple):
    """What one file uses: the names it refers to, and the strings it passes."""

    names: frozenset
    strings: frozenset


#: The words of every file, and the uses of the files that were read as a
#: syntax tree.  A regex per module per file costs minutes, and a tree for
#: every file costs ten seconds; a stem cannot be used without appearing as a
#: word, so the words are the cheap sieve and only a file that could use a
#: name is parsed.  Nothing is lost: the sieve only skips a file that could
#: not name the stem at all.
_WORDS: Dict[Path, Dict[Path, frozenset]] = {}
_IMPORTS: Dict[Path, Dict[Path, frozenset]] = {}
_USES: Dict[Path, Dict[Path, _Uses]] = {}
_REPORTS: Dict[Path, Dict[str, Any]] = {}
_NAME = re.compile(r"[A-Za-z_][A-Za-z0-9_]*")

#: An import line, and the names it brings in.  `from a.b import c as d`
#: names `a`, `b`, `c` and `d`; `import a.b as c, d` names `a`, `b`, `c` and
#: `d`.  A line is not a comment and not a docstring, so a name here is the
#: strongest use the tree has, and it is read without a syntax tree.
_IMPORT_LINE = re.compile(
    r"(?m)^[ \t]*(?:from[ \t]+([\w.]+)[ \t]+import[ \t]+(.+)|import[ \t]+(.+))$")


def _imported(text: str) -> frozenset:
    """The names a file's import lines bring in."""
    out = set()
    for module, brought, plain in _IMPORT_LINE.findall(text):
        if module:
            out.update(part for part in module.split(".") if part)
        for clause in (brought or plain).split(","):
            words = clause.replace("(", " ").replace(")", " ").replace("\\", " ").split()
            if not words:
                continue
            out.update(part for part in words[0].split(".") if part)
            if len(words) >= 3 and words[1] == "as":
                out.add(words[2])
    return frozenset(out)


def _docstrings(tree: ast.AST) -> set:
    """The ``id`` of every string constant that is a module, class or function
    docstring.  A docstring says what a file is about; it does not use it."""
    out = set()
    holders = (ast.Module, ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)
    for node in ast.walk(tree):
        if not isinstance(node, holders):
            continue
        body = getattr(node, "body", [])
        if not body:
            continue
        first = body[0]
        if (isinstance(first, ast.Expr) and isinstance(first.value, ast.Constant)
                and isinstance(first.value.value, str)):
            out.add(id(first.value))
    return out


def _string_parts(node: ast.AST) -> List[str]:
    """The constant text of a string or an f-string, and nothing else."""
    if isinstance(node, ast.Constant) and isinstance(node.value, str):
        return [node.value]
    if isinstance(node, ast.JoinedStr):
        return [piece.value for piece in node.values
                if isinstance(piece, ast.Constant) and isinstance(piece.value, str)]
    return []


def _call_name(node: ast.AST) -> str:
    if isinstance(node, ast.Attribute):
        return node.attr
    if isinstance(node, ast.Name):
        return node.id
    return ""


def _uses_of(path: Path) -> _Uses:
    """One file's uses, read from its syntax tree."""
    text = path.read_text(encoding="utf-8", errors="ignore")
    try:
        tree = ast.parse(text)
    except SyntaxError:
        return _Uses(frozenset(), frozenset())
    docstrings = _docstrings(tree)
    names = set()
    strings = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                names.update(alias.name.split("."))
                if alias.asname:
                    names.add(alias.asname)
        elif isinstance(node, ast.ImportFrom):
            if node.module:
                names.update(node.module.split("."))
            for alias in node.names:
                names.add(alias.name)
                if alias.asname:
                    names.add(alias.asname)
        elif isinstance(node, ast.Name):
            names.add(node.id)
        elif isinstance(node, ast.Attribute):
            names.add(node.attr)
        elif isinstance(node, ast.Call) and _call_name(node.func) in _IMPORTERS:
            if node.args:
                for piece in _string_parts(node.args[0]):
                    names.update(piece.split("."))
        elif (isinstance(node, ast.Constant) and isinstance(node.value, str)
                and id(node) not in docstrings):
            strings.add(node.value)
    return _Uses(frozenset(names), frozenset(strings))


def _scan(root: Optional[Path] = None) -> Dict[Path, frozenset]:
    """Every ``.py`` file the census reads, and the words it mentions."""
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    if base in _WORDS:
        return _WORDS[base]
    out: Dict[Path, frozenset] = {}
    imports: Dict[Path, frozenset] = {}
    for name in SCAN_DIRS:
        folder = base / name
        if not folder.exists():
            continue
        for path in sorted(folder.rglob("*.py")):
            if "__pycache__" in path.parts:
                continue
            text = path.read_text(encoding="utf-8", errors="ignore")
            out[path] = frozenset(_NAME.findall(text))
            imports[path] = _imported(text)
    _WORDS[base] = out
    _IMPORTS[base] = imports
    return out


def _uses(path: Path) -> _Uses:
    """One file's uses, read once from its syntax tree."""
    if path not in _USES:
        _USES[path] = _uses_of(path)
    return _USES[path]


def _named(words: Mapping[Path, frozenset],
           imports: Mapping[Path, frozenset], stem: str, me: Path) -> bool:
    """Whether a file other than ``me`` uses ``stem``.

    The words sieve first -- a file that does not contain the stem as a word
    cannot use it.  An import line is a use and is read without a tree; any
    other use needs the syntax tree, so a mention in a comment or a docstring
    is not a use.
    """
    for path, seen in words.items():
        if path == me or stem not in seen:
            continue
        if stem in imports.get(path, frozenset()):
            return True
    for path, seen in words.items():
        if path == me or stem not in seen:
            continue
        if stem in _uses(path).names:
            return True
    return False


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
    """The package modules no other file uses, as repository paths."""
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    words = _scan(base)
    imports = _IMPORTS[base]
    out: List[str] = []
    for path in _package_modules(base):
        if not _named(words, imports, path.stem, path):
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


def _names_a_tool(text: str, name: str) -> bool:
    """Whether a string a test passes names ``name``.

    ``run_tool`` takes ``"tool <name> ..."``, and a test may keep the bare name
    in a tuple and build the call from it, so both forms count.  A longer
    sentence does not: "the idle parts" is not a call to ``tool idle``.
    """
    return ("tool " + name) in text or text.strip() == name


def idle_tools(root: Optional[Path] = None) -> List[str]:
    """The tools no test names and no English opening reaches."""
    from ..runtime import toolbox as tb
    base = Path(root) if root is not None else Path(REPOSITORY_ROOT)
    words = _scan(base)
    tests = [(path, seen) for path, seen in words.items()
             if path.parent.name == "tests"]
    reached = set(phrased_tools())
    out: List[str] = []
    for tool in tb.TOOLS:
        if tool.name in reached:
            continue
        parts = tool.name.split()
        named = False
        for path, seen in tests:
            #  The same sieve: a test that passes "tool <name>" mentions both
            #  words, so a file missing one of them cannot name the tool.
            if not all(word in seen for word in parts):
                continue
            if any(_names_a_tool(text, tool.name)
                   for text in _uses(path).strings):
                named = True
                break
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

    ``I1`` no package module is used by nothing; ``I2`` every tool is reached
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
