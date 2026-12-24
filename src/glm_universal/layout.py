"""``glm_universal.layout`` -- the repository's faces, and where a file belongs.

The directive says the repository is the machine's structure, not a diary of
how the machine was built (``PROJECT_DIRECTIVES.md``, *The directive*).  This
module is that statement as data: five faces, one rule that puts a path in one
of them, and a report that names every top-level entry with no face at all.

The five faces:

===============  =====================================================
face             what it holds
===============  =====================================================
``machine``      the code and the Lean development: ``src/``
``knowledge``    what the machine knows: ``studies/``
``supply``       what came in through the intake: ``source_material/``
``record``       records: ``archive/`` and the frozen baselines
``state``        the documents that describe the machine now
===============  =====================================================

``_frozen/`` is the fourth face by the same rule: it holds the frozen paths'
baselines -- what the machine answered before a change -- which
``knowledge.reader`` already treats as a record and never walks.

A path's face is decided by the path and nothing else: the first part below
the repository root names a folder's face, or the whole path names a file of
one.  There is no list of documents to keep in step and no judgement to make,
so a file added anywhere answers the same question the same way.  A top-level
entry that :data:`DECLARED` does not name is *unplaced*, and that is the one
thing this module fails on: a new file has one face before it has a name.

**The moves still to land.**  Two documents at the root are records of rounds
rather than state, and the map names where each goes.  :data:`PLANNED_MOVES`
holds them and :func:`report` says which have landed, so the reorganisation is
a thing the machine measures rather than a paragraph a reader trusts.  Landing
one needs the address book regenerated -- ``corpus --write`` rewrites it from
the tree -- and the owner holds that command (``AGENTS.md`` §0), so the moves
wait on the owner's word and the report says so.

Nothing here constructs a float, writes a file, or reads a document other than
the map it is checked against.

*Created 13 December 2026 (Phase 233: the repository, reorganised to the
directive).  Last altered 24 December 2026 (repository tidy-up: AIM.md,
BUILD_ORDER.md and CAPABILITY_MAP.md placed in the state face).*
"""
from __future__ import annotations

import os
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Tuple

from .constants import REPOSITORY_MAP_DOCUMENT, REPOSITORY_ROOT

__all__ = [
    "FACES",
    "DECLARED",
    "SKIP",
    "PLANNED_MOVES",
    "face_of",
    "unplaced",
    "moves",
    "report",
    "render",
]

#: The five faces, and what each one holds, in one line.
FACES: Mapping[str, str] = {
    "machine": "the code and the Lean development (`src/`, `scripts/`, the build files)",
    "knowledge": "what the machine knows: `studies/`, one study per question",
    "supply": "what came in through the intake: `source_material/`",
    "record": "records: `archive/`, `_frozen/`, the phase log and the whiteboard",
    "state": "the documents that describe the machine now, at the root",
}

#: Directories the walk never enters: caches, the virtual environment and the
#: Lean build tree.  None of them is a face; they are rebuilt, not written.
SKIP = frozenset({
    ".git", ".lake", ".venv", "__pycache__", ".pytest_cache",
    "node_modules", "_knowledge_cache", "lake-packages",
})

#: Every top-level entry and its face.  The first part of a path decides; a
#: root document is named whole.  A name missing here is unplaced.
DECLARED: Mapping[str, str] = {
    # the machine
    "src": "machine",
    "scripts": "machine",
    "conftest.py": "machine",
    "lakefile.toml": "machine",
    "lean-toolchain": "machine",
    "lake-manifest.json": "machine",
    ".gitignore": "machine",
    # the knowledge
    "studies": "knowledge",
    # the supply
    "source_material": "supply",
    # the record
    "archive": "record",
    "_frozen": "record",
    "MASTER_PLAN.md": "record",
    "WHITEBOARD.md": "record",
    # the state
    "README.md": "state",
    "ENTRY.md": "state",
    "AGENTS.md": "state",
    "ITERATE.md": "state",
    "PROJECT_DIRECTIVES.md": "state",
    "SYSTEM.md": "state",
    "STATUS.md": "state",
    "WORK.yaml": "state",
    "GLM_REPOSITORY_MAP.md": "state",
    "AIM.md": "state",
    "BUILD_ORDER.md": "state",
    "CAPABILITY_MAP.md": "state",
    "CAPABILITY_ASSESSMENT.md": "state",
    "REASONING_CAPABILITY.md": "state",
    "DIGEST.md": "state",
    "FIGURES.md": "state",
    "LICENSE": "state",
    ".glm_corpus_gate.json": "state",
    ".glm_corpus_gate_lock.json": "state",
    ".glm_signoff.json": "state",
    ".glm_suite_totals.json": "state",
}

#: The moves the map declares, in the order they land: ``(from, to, why)``.
#: Each one takes a record out of the state face and puts it under ``archive/``,
#: which is the directory the corpus's own rule calls a record
#: (``corpus.inventory.is_archive_path``).
PLANNED_MOVES: Tuple[Tuple[str, str, str], ...] = (
    ("MASTER_PLAN.md", "archive/MASTER_PLAN.md",
     "232 phase records are the past tense of the machine, not its state; the "
     "forward plan stays in STATUS.md §2, PROJECT_DIRECTIVES.md and WORK.yaml"),
    ("WHITEBOARD.md", "archive/WHITEBOARD.md",
     "the round in flight is a record of that round; the next round opens its "
     "own section at the head of the archive file"),
)


def _root(root: Optional[Path] = None) -> Path:
    return Path(root) if root is not None else Path(REPOSITORY_ROOT)


def face_of(relative: str, root: Optional[Path] = None) -> Optional[str]:
    """The face of a repository-relative path, or ``None`` when it has none.

    The rule, and the whole of it: a first part :data:`DECLARED` names gives
    its face to everything below it; a whole path it names gives its own.  A
    path outside the repository, or one whose first part is not declared, has
    no face.
    """
    text = str(relative).replace("\\", "/")
    while text.startswith("./"):
        text = text[2:]
    text = text.strip("/")
    if not text:
        return None
    head, _, _rest = text.partition("/")
    if head in DECLARED:
        return DECLARED[head]
    return DECLARED.get(text)


def unplaced(root: Optional[Path] = None) -> Tuple[str, ...]:
    """Top-level entries of the repository that belong to no face."""
    base = _root(root)
    out: List[str] = []
    try:
        entries = sorted(base.iterdir())
    except OSError:  # pragma: no cover - defensive
        return ()
    for entry in entries:
        name = entry.name
        if name in SKIP:
            continue
        if name in DECLARED:
            continue
        out.append(name + ("/" if entry.is_dir() else ""))
    return tuple(out)


def _count(base: Path) -> int:
    """How many files a top-level entry holds, caches excluded."""
    if base.is_file():
        return 1
    total = 0
    for _here, dirs, files in os.walk(base):
        dirs[:] = [d for d in dirs if d not in SKIP]
        total += len(files)
    return total


def moves(root: Optional[Path] = None) -> Tuple[Dict[str, object], ...]:
    """The declared moves, each with whether it has landed.

    A move has landed when its target is there and its source is not.  A move
    that is in neither place, or in both, has not landed and is reported as it
    is found.
    """
    base = _root(root)
    out: List[Dict[str, object]] = []
    for source, target, why in PLANNED_MOVES:
        here, there = base / source, base / target
        out.append({
            "from": source,
            "to": target,
            "why": why,
            "landed": there.exists() and not here.exists(),
            "source": here.exists(),
            "target": there.exists(),
        })
    return tuple(out)


def _map_problems(base: Path) -> Tuple[str, ...]:
    """What the map document fails to say about the rule.

    The map and this module state the same five faces; a face this module
    knows and the map does not name is a map that has stopped describing the
    tree, and it is reported here rather than discovered by a reader.
    """
    path = base / REPOSITORY_MAP_DOCUMENT.name
    if not path.is_file():
        return (f"{REPOSITORY_MAP_DOCUMENT.name} is not there",)
    try:
        text = path.read_text(encoding="utf-8", errors="replace")
    except OSError:  # pragma: no cover - defensive
        return (f"{REPOSITORY_MAP_DOCUMENT.name} cannot be read",)
    problems = [f"the map does not name the {face} face"
                for face in sorted(FACES) if f"`{face}`" not in text]
    if "tools layout" not in text:
        problems.append("the map does not say where the rule is reported")
    return tuple(problems)


def report(root: Optional[Path] = None) -> Dict[str, object]:
    """The repository's organisation, measured: faces, misfits and moves."""
    base = _root(root)
    counts: Dict[str, int] = {face: 0 for face in FACES}
    for name, face in DECLARED.items():
        if face not in counts:  # pragma: no cover - a typo in DECLARED
            continue
        path = base / name
        if path.exists():
            counts[face] += _count(path)
    stray = unplaced(base)
    declared_moves = moves(base)
    problems = _map_problems(base)
    return {
        "root": str(base),
        "faces": counts,
        "files": sum(counts.values()),
        "declared_entries": len(DECLARED),
        "unplaced": list(stray),
        "moves": list(declared_moves),
        "moves_landed": sum(1 for m in declared_moves if m["landed"]),
        "moves_declared": len(declared_moves),
        "map_problems": list(problems),
        "ok": not stray and not problems,
    }


def render(data: Mapping[str, object]) -> str:
    """The report as a reader reads it: one block, no figures typed by hand."""
    lines: List[str] = []
    counts = data["faces"]
    width = max(len(face) for face in FACES)
    lines.append(f"{'face'.ljust(width)}  {'files':>7}  what it holds")
    for face in FACES:
        lines.append(f"{face.ljust(width)}  {counts[face]:>7}  {FACES[face]}")
    lines.append(f"{'total'.ljust(width)}  {data['files']:>7}  files in a "
                 f"declared face")
    stray = data["unplaced"]
    if stray:
        lines.append("")
        lines.append(f"unplaced ({len(stray)}): " + ", ".join(stray))
    else:
        lines.append("")
        lines.append("every top-level entry has one face")
    lines.append("")
    lines.append(f"moves: {data['moves_landed']} of {data['moves_declared']} "
                 "landed")
    for move in data["moves"]:
        state = "landed" if move["landed"] else "waits "
        lines.append(f"  {state} {move['from']} -> {move['to']}")
        lines.append(f"          {move['why']}")
        if not move["landed"] and not move["source"] and not move["target"]:
            lines.append("          neither the source nor the target is there")
    for problem in data["map_problems"]:
        lines.append(f"map: {problem}")
    return "\n".join(lines)
