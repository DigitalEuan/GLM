"""``glm_universal.reasoning.program_register`` -- where a name is written.

*Created 11 December 2026 (the roadmap's P6; ``PROGRAM_REGISTER_STUDY``).*

The question
------------
The roadmap's P6 says the program-text experiment shows locality, not
understanding: a syntax-count vector does not encode the file a declaration is
written in, so a unanimous cell can be unanimously wrong.  Its cure is a
**register of structured facts** -- module, definition name, imports,
signature, source span -- and a measurement of three addressings against the
lexical baseline, on a held-out set, with zero confident wrong file claims and
a refusal when the register and the source disagree.

What this module holds
----------------------
``index``
    One entry per definition the package's own Python declares: the module,
    the qualified name, the kind, the signature, the first line of the
    docstring, the module's absolute imports, and the source span (file,
    first line, last line).  The files are the authority: each one's digest is
    kept beside its entries.
``locate``
    A file claim for a name, with the evidence it used.  One file for the
    name: answer it.  Several files and a module named: answer the file that
    module imports.  Several files and no module: refuse, naming the files.
    Register and source disagree on an entry: refuse, naming the entry.
``lexical``
    The baseline: every file whose text holds the name as a whole word.
``measure``
    The declared queries and the six marks of ``PROGRAM_REGISTER_STUDY``.

Exactness
---------
Integers, strings and the ``ast`` module only: no float is built anywhere
(D7), and two builds over one tree give the same digests.

*Last altered 12 December 2026 (Phase 221: the per-file digest came from
``import hashlib``, a banned import in a module of the core and one of the
sites that made the blueprint's §1 claim read false. It is
:func:`glm_universal.integrity.sha256_hex` now -- the same bytes give the same
digest, and the digest is D3's integrity address rather than a second copy of
SHA-256).*
"""
from __future__ import annotations

import ast
import re
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from ..integrity import sha256_hex

__all__ = [
    "PACKAGE", "SKIP", "FIELDS", "MARKS", "SAMPLE", "UNIQUE", "SHARED", "MUTATIONS",
    "sources", "module_name", "scan", "index", "agree", "lexical", "locate",
    "queries", "mutations", "measure", "render", "QUERY_RULE",
]

#: The package root: ``src/glm_universal``.
PACKAGE = Path(__file__).resolve().parents[1]

#: Folders of the package that are not source for this register.
SKIP: Tuple[str, ...] = ("tests", "_data", "wheels", "__pycache__", "lean")

#: Every field an entry carries.  R1 fails if one is missing.
FIELDS: Tuple[str, ...] = ("id", "module", "qualname", "name", "kind",
                           "signature", "summary", "imports", "span")

#: The marks of ``PROGRAM_REGISTER_STUDY``, declared before this module existed.
MARKS: Tuple[str, ...] = ("R1", "R2", "R3", "R4", "R5", "R6")

#: How many queries of each kind, how large the re-read sample is, and how many
#: entries are altered for R4 -- all declared in the study before measuring.
UNIQUE, SHARED, SAMPLE, MUTATIONS = 30, 30, 120, 20

#: The rule that fixes the query sets, quoted by the study and by the report.
QUERY_RULE = ("unique names: the sorted names written in exactly one file, "
              "every k-th; shared names: the modules in sorted order, each "
              "taking its first name it imports from one of the files that "
              "write it")


# ---------------------------------------------------------------------------
# The source, and the facts read from it
# ---------------------------------------------------------------------------

def sources(root: Optional[Path] = None) -> List[Path]:
    """Every ``.py`` below the package root outside the declared skip folders."""
    base = Path(root or PACKAGE)
    out = []
    for path in sorted(base.rglob("*.py")):
        if any(part in SKIP for part in path.relative_to(base).parts):
            continue
        out.append(path)
    return out


def module_name(relative: str) -> str:
    """``reasoning/intervals.py`` -> ``glm_universal.reasoning.intervals``."""
    stem = relative[:-3].replace("/", ".")
    if stem.endswith(".__init__"):
        stem = stem[: -len(".__init__")]
    return "glm_universal." + stem


def _absolute_imports(tree: ast.Module, module: str) -> List[str]:
    """The file's imports, each written as an absolute dotted name.

    ``from ..reasoning import intervals`` in ``glm_universal.runtime.toolbox``
    is kept as ``glm_universal.reasoning.intervals`` and
    ``glm_universal.reasoning.intervals.Interval``, so the import graph is
    comparable with a module name and never with a relative spelling.
    """
    package = module.rsplit(".", 1)[0]
    out: List[str] = []
    for node in tree.body:
        if isinstance(node, ast.Import):
            out += [a.name for a in node.names]
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                parts = package.split(".")
                up = node.level - 1
                base = ".".join(parts[: len(parts) - up] if up else parts)
                base = base + ("." + node.module if node.module else "")
            else:
                base = node.module or ""
            if not base:
                continue
            out.append(base)
            out += [f"{base}.{a.name}" for a in node.names if a.name != "*"]
    return out


def _signature(node: ast.AST) -> str:
    if isinstance(node, ast.ClassDef):
        bases = [ast.unparse(b) for b in node.bases]
        return "(" + ", ".join(bases) + ")"
    return "(" + ast.unparse(node.args) + ")"


def scan(path: Path, root: Optional[Path] = None) -> Dict[str, Any]:
    """One file's entries, its absolute imports and its digest."""
    base = Path(root or PACKAGE)
    text = path.read_text(encoding="utf-8")
    tree = ast.parse(text)
    relative = path.relative_to(base).as_posix()
    module = module_name(relative)
    imports = _absolute_imports(tree, module)
    entries: List[Dict[str, Any]] = []

    def walk(body: Sequence[ast.stmt], prefix: str) -> None:
        for node in body:
            if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
                continue
            qualname = prefix + node.name
            kind = ("class" if isinstance(node, ast.ClassDef)
                    else "async function" if isinstance(node, ast.AsyncFunctionDef)
                    else "function")
            entries.append({
                "id": f"{module}:{qualname}",
                "module": module,
                "qualname": qualname,
                "name": node.name,
                "kind": kind,
                "signature": _signature(node),
                "summary": (ast.get_docstring(node) or "").strip().splitlines()[0]
                           if (ast.get_docstring(node) or "").strip() else "",
                "imports": imports,
                "span": [relative, node.lineno, node.end_lineno],
            })
            if isinstance(node, ast.ClassDef):
                walk(node.body, qualname + ".")

    walk(tree.body, "")
    return {"file": relative, "module": module, "imports": imports,
            "digest": sha256_hex(text.encode("utf-8")),
            "entries": entries}


def index(root: Optional[Path] = None) -> Dict[str, Any]:
    """The whole register: entries, the digest of each file, the modules."""
    base = Path(root or PACKAGE)
    entries: List[Dict[str, Any]] = []
    digests: Dict[str, str] = {}
    modules: Dict[str, Dict[str, Any]] = {}
    for path in sources(base):
        found = scan(path, base)
        digests[found["file"]] = found["digest"]
        modules[found["module"]] = {"file": found["file"], "imports": found["imports"]}
        entries += found["entries"]
    entries.sort(key=lambda e: (e["module"], e["qualname"]))
    return {"entries": entries, "files": digests, "modules": modules}


# ---------------------------------------------------------------------------
# Checking a claim against the source
# ---------------------------------------------------------------------------

def agree(entry: Mapping[str, Any], root: Optional[Path] = None) -> bool:
    """Does the file still hold this definition at the line the entry claims?"""
    base = Path(root or PACKAGE)
    path = base / entry["span"][0]
    if not path.is_file():
        return False
    tree = ast.parse(path.read_text(encoding="utf-8"))
    for node in ast.walk(tree):
        if (isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef))
                and node.lineno == entry["span"][1]):
            return node.name == entry["name"] and node.end_lineno == entry["span"][2]
    return False


def _texts(register: Mapping[str, Any], root: Optional[Path] = None) -> Dict[str, str]:
    base = Path(root or PACKAGE)
    return {rel: (base / rel).read_text(encoding="utf-8") for rel in register["files"]}


def lexical(register: Mapping[str, Any], name: str,
            texts: Optional[Mapping[str, str]] = None,
            root: Optional[Path] = None) -> List[str]:
    """The baseline: every file whose text holds ``name`` as a whole word."""
    bodies = texts if texts is not None else _texts(register, root)
    word = re.compile(r"\b" + re.escape(name) + r"\b")
    return sorted(rel for rel, text in bodies.items() if word.search(text))


def locate(register: Mapping[str, Any], name: str, module: Optional[str] = None,
           root: Optional[Path] = None) -> Dict[str, Any]:
    """The file ``name`` is written in, with the evidence, or a refusal by name."""
    base = Path(root or PACKAGE)
    result: Dict[str, Any] = {"name": name, "module": module, "answer": None,
                              "files": [], "span": None, "lines": "", "reason": None,
                              "evidence": ""}
    candidates = [e for e in register["entries"] if e["name"] == name]
    result["files"] = sorted({e["span"][0] for e in candidates})
    if not candidates:
        result["reason"] = f"the register holds no definition named {name!r}"
        return result
    disagree = [e for e in candidates if not agree(e, base)]
    if disagree:
        result["reason"] = ("the register and the source disagree: "
                            + ", ".join(f"{e['id']} claims {e['span'][0]}:"
                                        f"{e['span'][1]}" for e in disagree))
        return result
    if module is not None:
        imports = (register["modules"].get(module) or {}).get("imports") or []
        if not imports:
            result["reason"] = f"the register holds no module {module!r} to read an import from"
            return result
        licensed = [e for e in candidates
                    if e["module"] in imports or f"{e['module']}.{name}" in imports]
        if not licensed:
            result["reason"] = (f"{module} imports nothing that writes {name!r}; "
                                "the files that do are " + ", ".join(result["files"]))
            return result
        result["evidence"] = f"{module} imports {licensed[0]['module']}"
        candidates = licensed
    where = sorted({e["span"][0] for e in candidates})
    if len(where) == 1:
        entry = candidates[0]
        result["answer"] = where[0]
        result["span"] = list(entry["span"])
        result["lines"] = f"{entry['span'][1]}-{entry['span'][2]}"
        if not result["evidence"]:
            result["evidence"] = "the name is written in one file"
        return result
    result["reason"] = (f"{name!r} is ambiguous: it is written in "
                        + ", ".join(where))
    return result


def render(result: Mapping[str, Any]) -> str:
    """One line a reader can check."""
    if result["answer"] is None:
        return "source: refused -- " + str(result["reason"])
    head = f"source: {result['name']} is written in {result['answer']}"
    if result["lines"]:
        head += f" (lines {result['lines']})"
    return head + f"; {result['evidence']}."


# ---------------------------------------------------------------------------
# The declared queries
# ---------------------------------------------------------------------------

def queries(register: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """The 30 unique-name and 30 shared-name queries, by the declared rule."""
    by_name: Dict[str, List[Dict[str, Any]]] = {}
    for entry in register["entries"]:
        by_name.setdefault(entry["name"], []).append(entry)
    unique = sorted(name for name, holds in by_name.items()
                    if len({e["span"][0] for e in holds}) == 1)
    step = max(1, len(unique) // UNIQUE)
    out = [{"kind": "unique", "name": name, "module": None,
            "expected": by_name[name][0]["span"][0]}
           for name in unique[::step][:UNIQUE]]
    shared: List[Dict[str, Any]] = []
    for module in sorted(register["modules"]):
        imports = register["modules"][module]["imports"]
        for name in sorted(by_name):
            holds = by_name[name]
            if len({e["span"][0] for e in holds}) < 2:
                continue
            licensed = [e for e in holds
                        if e["module"] in imports or f"{e['module']}.{name}" in imports]
            if len({e["span"][0] for e in licensed}) != 1:
                continue
            if licensed[0]["module"] == module:
                continue
            shared.append({"kind": "shared", "name": name, "module": module,
                           "expected": licensed[0]["span"][0]})
            break
        if len(shared) == SHARED:
            break
    return out + shared[:SHARED]


def mutations(register: Mapping[str, Any]) -> List[Dict[str, Any]]:
    """The declared alterations: 20 entries, their first line moved by one."""
    entries = sorted(register["entries"], key=lambda e: e["id"])
    step = max(1, len(entries) // MUTATIONS)
    out = []
    for entry in entries[::step][:MUTATIONS]:
        altered = {k: (list(v) if isinstance(v, list) else v) for k, v in entry.items()}
        altered["span"] = [entry["span"][0], entry["span"][1] + 1, entry["span"][2]]
        out.append(altered)
    return out


# ---------------------------------------------------------------------------
# The measurement
# ---------------------------------------------------------------------------

def _declared_in(tree: ast.Module) -> int:
    """The definitions at module level or in a class body, counted from the
    tree's parent links: a second traversal, independent of :func:`scan`."""
    parents: Dict[ast.AST, ast.AST] = {}
    for parent in ast.walk(tree):
        for child in ast.iter_child_nodes(parent):
            parents[child] = parent
    total = 0
    for node in ast.walk(tree):
        if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            continue
        above, ok = parents.get(node), True
        while above is not None and not isinstance(above, ast.Module):
            if not isinstance(above, ast.ClassDef):
                ok = False
                break
            above = parents.get(above)
        total += 1 if ok else 0
    return total


def _has_float(value: Any) -> bool:
    if isinstance(value, float):
        return True
    if isinstance(value, Mapping):
        return any(_has_float(v) for v in value.values())
    if isinstance(value, (list, tuple)):
        return any(_has_float(v) for v in value)
    return False


def measure(root: Optional[Path] = None) -> Dict[str, Any]:
    """Read the register, answer the 60 declared queries, and check the marks."""
    base = Path(root or PACKAGE)
    register = index(base)
    texts = _texts(register, base)

    #  R1: one entry per definition the files declare, every field present, and
    #  the declared sample re-read from its file.  The count is taken by a
    #  second traversal over the files, not by the register's own walk.
    declared = sum(_declared_in(ast.parse(path.read_text(encoding="utf-8")))
                   for path in sources(base))
    required = tuple(f for f in FIELDS if f != "summary")
    missing = [e["id"] for e in register["entries"]
               if any(e.get(field) in (None, "", []) for field in required)
               or "summary" not in e]
    entries = sorted(register["entries"], key=lambda e: e["id"])
    step = max(1, len(entries) // SAMPLE)
    sample = entries[::step][:SAMPLE]
    reread = sum(1 for e in sample if agree(e, base))

    rows = []
    for query in queries(register):
        found = locate(register, query["name"], query["module"], base)
        answer = lexical(register, query["name"], texts)
        rows.append({**query, "answer": found["answer"], "span": found["span"],
                     "reason": found["reason"], "evidence": found["evidence"],
                     "lexical": answer,
                     "correct": found["answer"] == query["expected"],
                     "lexical_correct": answer == [query["expected"]]})
    unique_rows = [r for r in rows if r["kind"] == "unique"]
    shared_rows = [r for r in rows if r["kind"] == "shared"]
    wrong = [r for r in rows if r["answer"] is not None and not r["correct"]]

    #  R4: an altered span is a disagreement, and it is refused.
    tampered = list(register["entries"])
    altered = mutations(register)
    by_id = {e["id"]: i for i, e in enumerate(tampered)}
    for entry in altered:
        tampered[by_id[entry["id"]]] = entry
    bad = {"entries": tampered, "files": register["files"],
           "modules": register["modules"]}
    refused = 0
    for entry in altered:
        found = locate(bad, entry["name"], None, base)
        if found["answer"] is None and str(found["reason"]).startswith(
                "the register and the source disagree"):
            refused += 1

    again = index(base)
    marks = {
        "R1": declared == len(register["entries"]) and not missing and reread == len(sample),
        "R2": (len(unique_rows) == UNIQUE
               and all(r["correct"] for r in unique_rows)),
        "R3": (len(shared_rows) == SHARED
               and sum(1 for r in shared_rows if r["correct"]) >= 25
               and not any(r["lexical_correct"] for r in shared_rows)),
        "R4": refused == len(altered),
        "R5": (not _has_float(register)) and again["files"] == register["files"],
        "R6": False,  #  read from the toolbox below, once the tool exists
    }
    from ..runtime import toolbox
    tool_ok = (
        toolbox.run_tool("tool source " + unique_rows[0]["name"]).ok
        and toolbox.run_tool("tool source " + shared_rows[0]["module"] + " "
                             + shared_rows[0]["name"]).ok
        and not toolbox.run_tool("tool source span").ok)
    marks["R6"] = tool_ok

    return {
        "entries": len(register["entries"]),
        "files": len(register["files"]),
        "declared": declared,
        "missing_fields": len(missing),
        "sample": [len(sample), reread],
        "names": len({e["name"] for e in register["entries"]}),
        "shared_names": len({e["name"] for e in register["entries"]
                             if len({x["span"][0] for x in register["entries"]
                                     if x["name"] == e["name"]}) > 1}),
        "queries": rows,
        "unique": {"of": len(unique_rows),
                   "correct": sum(1 for r in unique_rows if r["correct"]),
                   "refused": sum(1 for r in unique_rows if r["answer"] is None),
                   "wrong": sum(1 for r in unique_rows
                                if r["answer"] is not None and not r["correct"])},
        "shared": {"of": len(shared_rows),
                   "correct": sum(1 for r in shared_rows if r["correct"]),
                   "refused": sum(1 for r in shared_rows if r["answer"] is None),
                   "wrong": sum(1 for r in shared_rows
                                if r["answer"] is not None and not r["correct"]),
                   "lexical_single": sum(1 for r in shared_rows if r["lexical_correct"])},
        "mutations": {"of": len(altered), "refused": refused},
        "wrong": len(wrong),
        "query_rule": QUERY_RULE,
        "marks": marks,
        "met": [m for m in MARKS if marks[m]],
        "failed": [m for m in MARKS if not marks[m]],
    }
