"""What a signature *means*: the closure, the digest, and how a unit is run.

This module is the rule. :mod:`glm_universal.signoff.ledger` is the record —
the plan, the runner, the stored book of signatures and the suite totals — and
that split is not cosmetic. Every unit's closure contains the files that
*define* what a dependency is, because if the rule changes no old signature is
trustworthy; so whatever lives here invalidates the whole suite when it is
edited. Reporting, planning and command-line prose change far more often than
the rule does, and before the split they sat in the same file and cost a full
re-run every time. Keeping them out of this module is what makes a round that
improves the *reporting* cost nothing.

What belongs here, and nowhere else:

* the digest of a file and of a set of files, and the interpreter tag;
* the dependency closure — imports, frozen data, the documents and Lean
  sources a module names, and the scaffolding;
* the signature of a unit computed from that closure;
* how a unit is actually run, since a test run under a different command or a
  different environment is a different observation.

Everything here is pure except :func:`run_one`. Nothing imports the modules it
hashes — the closure is computed from the source with :mod:`ast`, so hashing a
module cannot execute it.

*Last altered 29 December 2026 (T12 batch 17: ``code_store`` leaves the
sign-off record and rule out of a derivation's inputs even when the
module's function-local import of ``code_store`` reaches them, so a rule
edit no longer stales a stored report whose code did not move; T12 batch
16: ``tree_digest`` can take
already-resolved paths, the render-reader test looks up only paths with a
reader's file name, and the closure walk resolves each module path once and
keeps the already-resolved data, document and Lean paths, so signing a unit
no longer resolves every closure path several times; T12 batch 14: the
data-file and document
name tokens of each module are filtered and memoised once per file version,
and exact Lean path lookups are memoised, so the unit plan no longer scans
every string token of the closure for each unit; T12 batch 13: a data-file
glob pattern in
``_data_files_for`` now applies only to the ``_data`` directory beside the
module that names the pattern, so a reasoning module's ``"*.json"`` no longer
pulls every JSON book of every other package into its closure; T12 batch 10:
``document_index`` leaves out ``source_material/``, matching
``written_documents`` and the corpus inventory; ``test_signoff`` expected one
``STATUS.md`` and the supplied copy made two).*

*Last altered 31 October 2026 (repository check): a unit's environment puts
``src/`` on ``PYTHONPATH`` (the package moved there in the reorganisation);
the Lean root comment names ``src/lean``.*
"""

from __future__ import annotations

import ast
import re as _re
import json
import os
import subprocess
import sys
import threading
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from fractions import Fraction
from pathlib import Path
from typing import Dict, Iterable, List, Mapping, Optional, Sequence, Set, Tuple

from ..integrity import sha256_hex

#: The package root, ``.../glm_universal``.
PACKAGE_ROOT = Path(__file__).resolve().parent.parent

#: The directory holding the package, ``.../overlay``.
PROJECT_ROOT = PACKAGE_ROOT.parent.parent

#: Where the ledger lives.  Beside the package, not inside it, because it is a
#: record of runs rather than part of the library.
LEDGER_PATH = PROJECT_ROOT / ".glm_signoff.json"

#: The suite totals, alone, in their own file.  The ledger changes whenever
#: anything is signed, so a document check that depended on the ledger would
#: be stale after every run and never reach a fixed point.  This sidecar holds
#: only the three counts, so it moves when the counts move and at no other
#: time, which is what lets ``figures`` depend on it.
TOTALS_PATH = PROJECT_ROOT / ".glm_suite_totals.json"

#: Bumped whenever the meaning of a digest changes.  A ledger written under an
#: older schema signs nothing.
SCHEMA = 6

TESTS_DIR = PACKAGE_ROOT / "tests"

#: The environment variable that turns the exhaustive cases on.  A unit run
#: without it is signed in ``"fast"`` mode and does not satisfy a release
#: check; see :mod:`glm_universal.signoff` and ``conftest.py``.
EXHAUSTIVE_ENV = "GLM_EXHAUSTIVE"

#: How many test files to run at once by default.  The suite is independent
#: per file, so this is close to free; capped so a large machine does not
#: start fifty interpreters that then contend for memory.
try:  # pragma: no cover - platform dependent
    DEFAULT_JOBS = max(1, min(8, len(os.sched_getaffinity(0))))
except AttributeError:  # pragma: no cover - not Linux
    DEFAULT_JOBS = max(1, min(8, os.cpu_count() or 1))


# ===========================================================================
#  Digests
# ===========================================================================

def _hasher():
    """An incremental SHA-256, borrowed from :mod:`glm_universal.integrity`.

    The digest itself is defined in one place; this is the streaming form of
    it, used where a digest is accumulated over many files.
    """
    import hashlib as _hashlib  # local: the core may not import hashlib at all

    return _hashlib.sha256()


#: Digests already computed in this process, keyed by path, modification time
#: and size.  A closure is walked once per unit and the units share most of
#: their files, so without this the plan hashes the same megabyte forty times.
#: The key includes the stamp, so an edit during a run is still seen.
_file_digest_cache: Dict[Tuple[str, int, int], str] = {}


def file_digest(path: Path) -> str:
    """SHA-256 of one file's bytes."""
    resolved = Path(path)
    try:
        stat = resolved.stat()
        key = (str(resolved), stat.st_mtime_ns, stat.st_size)
    except OSError:  # pragma: no cover - defensive
        return sha256_hex(resolved.read_bytes())
    cached = _file_digest_cache.get(key)
    if cached is None:
        cached = sha256_hex(resolved.read_bytes())
        _file_digest_cache[key] = cached
    return cached


def tree_digest(paths: Iterable[Path], root: Optional[Path] = None,
                masked: bool = False, mode: Optional[str] = None,
                resolved: bool = False) -> str:
    """A canonical digest of a set of files.

    Sorted by path relative to ``root`` so the result does not depend on the
    order they were discovered in, and each path is hashed alongside its
    content so that a rename is a change.

    ``masked=True`` hashes every Markdown document by
    :func:`document_digest` -- its *written* content, with the generated
    regions emptied -- instead of its raw bytes.  See that function for why.

    ``mode`` names the reading outright and overrides ``masked``: one of
    :data:`DIGEST_MODES` -- ``"written"`` (the same as ``masked=True``),
    ``"rendered"`` (raw bytes with only the run-measured figures emptied,
    :func:`rendered_text`) or ``"raw"`` (the same as ``masked=False``).

    ``resolved=True`` says the caller already gives resolved paths -- the
    closure of a unit is one such set -- and skips resolving every entry
    again, which is most of the cost of signing a unit.
    """
    if mode is None:
        mode = "written" if masked else "raw"
    if mode not in DIGEST_MODES:
        raise ValueError(f"unknown digest mode {mode!r}")
    base = root or PROJECT_ROOT
    entries = sorted({Path(p) if resolved else Path(p).resolve()
                      for p in paths})
    h = _hasher()
    for path in entries:
        try:
            relative = path.relative_to(base)
        except ValueError:
            relative = path
        h.update(str(relative).encode("utf-8"))
        h.update(b"\0")
        if path.suffix == ".md" and mode == "written":
            digest = document_digest(path)
        elif path.suffix == ".md" and mode == "rendered":
            digest = rendered_digest(path)
        else:
            digest = file_digest(path)
        h.update(digest.encode("ascii"))
        h.update(b"\0")
    return h.hexdigest()


# ---------------------------------------------------------------------------
#  The written part of a document
# ---------------------------------------------------------------------------
#
#  Two kinds of region inside a document are *generated*: an inline figure,
#  ``<!--figure:NAME-->value<!--/figure-->``, and a generated block,
#  ``<!-- generated: NAME -->`` ... ``<!-- end generated -->``.  Both are
#  written by ``corpus --refresh`` from the code, and ``corpus --check``
#  fails whenever one disagrees with the code that renders it.
#
#  Hashing them as part of the document is what made the round's close
#  circular: a code edit moved a figure, the refresh rewrote the figure in a
#  dozen documents, and every unit whose closure named one of those documents
#  went stale -- although nothing a person wrote had changed, and the one
#  thing that could disagree with the new value (the rendered region) is
#  owned by the documents gate, not by the unit.  So a unit is signed against
#  the written part of each document only.  The units that *read* rendered
#  regions -- whose closure holds the renderer or the figure registry, see
#  :data:`RENDER_READERS` -- are still signed against the raw bytes.


_FIGURE_REGION = _re.compile(r"(<!--figure:[^>]*-->).*?(<!--/figure-->)",
                             _re.DOTALL)
_GENERATED_REGION = _re.compile(
    r"(<!-- generated:[^>]*-->).*?(<!-- end generated -->)", _re.DOTALL)

_document_digest_cache: Dict[Tuple[str, int, int], str] = {}


def written_text(text: str) -> str:
    """``text`` with every generated region emptied, markers kept."""
    text = _GENERATED_REGION.sub(r"\1\2", text)
    return _FIGURE_REGION.sub(r"\1\2", text)


def document_digest(path: Path) -> str:
    """SHA-256 of a document's written part: generated regions emptied.

    The markers themselves are kept, so adding, removing or renaming a
    figure or a block is still a change; only the value a refresh writes
    between them is not.
    """
    resolved = Path(path)
    try:
        stat = resolved.stat()
        key = (str(resolved), stat.st_mtime_ns, stat.st_size)
    except OSError:  # pragma: no cover - defensive
        key = None
    if key is not None and key in _document_digest_cache:
        return _document_digest_cache[key]
    try:
        text = resolved.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):  # pragma: no cover - defensive
        return file_digest(resolved)
    digest = sha256_hex(written_text(text).encode("utf-8"))
    if key is not None:
        _document_digest_cache[key] = digest
    return digest


#: Modules that read the rendered regions of documents: the renderer, the
#: document checks and the figure registry.  A unit whose closure holds one of
#: them is signed against raw document bytes, because what it checks is
#: exactly the part :func:`document_digest` leaves out.
RENDER_READERS: Tuple[str, ...] = ("corpus/render.py", "corpus/checks.py",
                                   "figures.py")


def reads_rendered_regions(closure: Iterable[Path]) -> bool:
    """Whether a closure holds a module that reads generated regions."""
    readers = {(PACKAGE_ROOT / name).resolve() for name in RENDER_READERS}
    names = {reader.name for reader in readers}
    for p in closure:
        path = Path(p)
        #  Only a path with a reader's file name can resolve to a reader, so
        #  the other thousand files of a closure need no filesystem lookup.
        if path.name in names and path.resolve() in readers:
            return True
    return False


# ---------------------------------------------------------------------------
#  The run-measured figures, and the three readings of a document
# ---------------------------------------------------------------------------
#
#  Most figures are a property of the *sources* -- how many test files, how
#  many Lean files -- and ``corpus --refresh`` writes them before a close
#  starts.  One is a property of a *run*: the suite totals (*N tests across M
#  of the T test files, K subtests*), which the close itself records and only
#  a refresh *after* the close can write into the documents.  Signing every
#  render reader against that region was what made a close take three passes:
#  the close recorded new totals, the refresh wrote them into a dozen
#  documents, and all 51 render readers -- 49 of which never look at the
#  totals -- went stale and ran again (Phase 109, ITERATION_COST_STUDY §5h).
#
#  So there are three readings of a document, and a unit is signed against
#  exactly one of them (:func:`digest_mode`):
#
#  * ``"written"`` -- every generated region emptied: a unit that reads no
#    rendered region at all;
#  * ``"rendered"`` -- raw bytes with only the *run-measured* regions emptied:
#    a unit that reaches the renderer but is not a document check;
#  * ``"raw"`` -- every byte: the document checks themselves
#    (:data:`DOCUMENT_CHECKS`), whose subject is whether each region is
#    current, and the ``figures`` instrument.

#: The digest modes, from loosest to strictest.
DIGEST_MODES: Tuple[str, ...] = ("written", "rendered", "raw")

#: Inline figures whose value is recorded by a run rather than read off the
#: sources.  ``tests/test_signoff.py`` holds this equal to the figures that
#: :mod:`glm_universal.figures` marks as measured by a run.
RUN_FIGURES: Tuple[str, ...] = ("suite",)

#: The section of ``FIGURES.md`` that holds the recorded totals, and the row
#: of its sentence table that quotes them.  Both are written by
#: :mod:`glm_universal.figures`; the test above pins the title to it.
RUN_SECTION_TITLE = "What a complete run counted"

_RUN_FIGURE_REGION = _re.compile(
    r"(<!--figure:(?:" + "|".join(_re.escape(n) for n in RUN_FIGURES)
    + r")-->).*?(<!--/figure-->)", _re.DOTALL)
_RUN_SENTENCE_ROW = _re.compile(
    r"^\| `(?:" + "|".join(_re.escape(n) for n in RUN_FIGURES)
    + r")` \|.*$", _re.MULTILINE)
_RUN_SECTION = _re.compile(
    r"^## " + _re.escape(RUN_SECTION_TITLE) + r"\n.*?(?=^## |\Z)",
    _re.MULTILINE | _re.DOTALL)


def rendered_text(text: str) -> str:
    """``text`` with only the run-measured regions emptied.

    The inline run figures lose their value (markers kept), and in
    ``FIGURES.md`` the recorded-totals section and the sentence row quoting
    them are dropped.  Every other byte, including every other figure and
    generated block, is kept.
    """
    text = _RUN_FIGURE_REGION.sub(r"\1\2", text)
    text = _RUN_SECTION.sub("", text)
    return _RUN_SENTENCE_ROW.sub("", text)


_rendered_digest_cache: Dict[Tuple[str, int, int], str] = {}


def rendered_digest(path: Path) -> str:
    """SHA-256 of :func:`rendered_text` of one document."""
    resolved = Path(path)
    try:
        stat = resolved.stat()
        key = (str(resolved), stat.st_mtime_ns, stat.st_size)
    except OSError:  # pragma: no cover - defensive
        key = None
    if key is not None and key in _rendered_digest_cache:
        return _rendered_digest_cache[key]
    try:
        text = resolved.read_text(encoding="utf-8")
    except (OSError, UnicodeDecodeError):  # pragma: no cover - defensive
        return file_digest(resolved)
    digest = sha256_hex(rendered_text(text).encode("utf-8"))
    if key is not None:
        _rendered_digest_cache[key] = digest
    return digest


def digest_mode(test_path: Path, closure: Iterable[Path]) -> str:
    """Which reading of the documents a unit is signed against."""
    if Path(test_path).name in DOCUMENT_CHECKS:
        return "raw"
    if reads_rendered_regions(closure):
        return "rendered"
    return "written"


#: Working notes rewritten *between* rounds, outside any round's control:
#: the session summary is replaced every time a session ends, so a unit
#: signed against it was stale at the start of every round -- 51 units, an
#: hour and a quarter of serial running, re-paid for a file no test reads.
#: Since Phase 111 it is in no closure at all and outside
#: the corpus (``corpus/inventory.py`` leaves it out of the documents), so the
#: document checks, the address book and ``DIGEST.md`` no longer go stale when
#: it is rewritten either: a round that closed is still closed at the next
#: pick-up.
SESSION_NOTES: Tuple[str, ...] = ("ARISTOTLE_SUMMARY.md",)


def interpreter_tag() -> str:
    """The interpreter a signature is valid for."""
    return f"python{sys.version_info.major}.{sys.version_info.minor}." \
           f"{sys.version_info.micro}"


# ===========================================================================
#  Dependency closure
# ===========================================================================

_module_path_cache: Dict[str, Optional[Path]] = {}


def _module_path(dotted: str) -> Optional[Path]:
    """The file implementing ``glm_universal.a.b``, without importing it.

    Memoised for the life of the process: the same few hundred names are
    resolved once per unit, and each resolution is two ``stat`` calls.
    """
    if dotted in _module_path_cache:
        return _module_path_cache[dotted]
    found = _module_path_uncached(dotted)
    if found is not None:
        found = found.resolve()
    _module_path_cache[dotted] = found
    return found


def _module_path_uncached(dotted: str) -> Optional[Path]:
    if dotted == "glm_universal":
        return PACKAGE_ROOT / "__init__.py"
    if not dotted.startswith("glm_universal."):
        return None
    parts = dotted.split(".")[1:]
    candidate = PACKAGE_ROOT.joinpath(*parts).with_suffix(".py")
    if candidate.is_file():
        return candidate
    package = PACKAGE_ROOT.joinpath(*parts) / "__init__.py"
    if package.is_file():
        return package
    return None


_imports_cache: Dict[Tuple[str, int], Set[str]] = {}


def _imports_of(path: Path) -> Set[str]:
    """The ``glm_universal`` modules one file imports, relative ones resolved."""
    try:
        key = (str(path), path.stat().st_mtime_ns)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0)
    cached = _imports_cache.get(key)
    if cached is not None:
        return set(cached)
    source = path.read_text(encoding="utf-8")
    tree = ast.parse(source, filename=str(path))
    # the dotted name of the module this file implements
    relative = path.resolve().relative_to(PACKAGE_ROOT)
    parts = list(relative.parts)
    if parts[-1] == "__init__.py":
        own = ["glm_universal"] + parts[:-1]
    else:
        own = ["glm_universal"] + parts[:-1] + [parts[-1][:-3]]
    found: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Import):
            for alias in node.names:
                if alias.name.startswith("glm_universal"):
                    found.add(alias.name)
        elif isinstance(node, ast.ImportFrom):
            if node.level:
                # a relative import: climb ``level - 1`` packages from the
                # package containing this module
                base = own[:-1]
                climb = node.level - 1
                if climb:
                    base = base[:-climb] if climb <= len(base) else []
                prefix = ".".join(base + ([node.module] if node.module else []))
            else:
                prefix = node.module or ""
            if not prefix.startswith("glm_universal"):
                continue
            found.add(prefix)
            for alias in node.names:
                found.add(f"{prefix}.{alias.name}")
    _imports_cache[key] = set(found)
    return found


_scaffolding_cache: Optional[Tuple[Path, ...]] = None


def scaffolding_paths() -> Tuple[Path, ...]:
    """Files that belong in every closure: the harness itself.

    A change to the test package's ``__init__`` or to any ``conftest.py``
    changes how every test runs, so it must invalidate every signature.  The
    modules that *define the rule* are included too -- ``signoff/__init__.py``
    and this file: if what counts as a dependency changes, no old signature is
    trustworthy.

    The modules that *define the rule* are included too -- ``__init__.py`` of
    this package and ``rules.py``, this file: if what counts as a dependency,
    what a digest covers, or how a unit is run changes, no old signature is
    trustworthy.

    Three files of this package are deliberately **not** here. ``ledger.py``
    is the record -- the plan, the runner's bookkeeping, the stored
    signatures and the suite totals -- ``__main__.py`` is a command line, and
    ``checks.py`` describes the non-pytest instruments; none of them can
    change what a test file observes, and including them would have meant
    that improving a *report* invalidated all 96 test units for nothing.
    ``checks.py`` is of course in every *instrument's* closure, and a test
    file that imports any of them picks it up as an ordinary import.
    """
    global _scaffolding_cache
    if _scaffolding_cache is not None:
        return _scaffolding_cache
    out: List[Path] = []
    init = TESTS_DIR / "__init__.py"
    if init.is_file():
        out.append(init)
    out.extend(sorted(PROJECT_ROOT.rglob("conftest.py")))
    for name in ("__init__.py", "rules.py"):
        rule = PACKAGE_ROOT / "signoff" / name
        if rule.is_file():
            out.append(rule)
    _scaffolding_cache = tuple(out)
    return _scaffolding_cache


#: A file pattern a module might glob a data directory with: ``*.json``,
#: ``table_*.csv``.  Only the suffix is used.  A regular expression such as
#: ``\\s*`` is not a file pattern and is not matched.
_DATA_GLOB = _re.compile(r"^[\w.\-]*\*[\w\-]*\.(\w+)$")

_data_names_cache: Dict[Tuple[str, int], Tuple[frozenset, frozenset]] = {}


def _data_names_of(path: Path) -> Tuple[frozenset, frozenset]:
    """The data file names and patterns one module names, memoised.

    Computed once per file version: the unit plan scans the whole closure on
    every unit, and the same reasoning modules name hundreds of thousands of
    tokens (mostly prose docstrings), which must not be read again for each
    unit.
    """
    try:
        key = (str(path), path.stat().st_mtime_ns)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0)
    cached = _data_names_cache.get(key)
    if cached is not None:
        return cached
    names: Set[str] = set()
    patterns: Set[str] = set()
    for cleaned in _name_tokens(path, docstrings=True):
        name = cleaned.rsplit("/", 1)[-1]
        glob = _DATA_GLOB.match(name)
        if glob is not None:
            patterns.add(glob.group(1))
        elif name:
            names.add(name)
    result = (frozenset(names), frozenset(patterns))
    _data_names_cache[key] = result
    return result


def _data_files_for(paths: Iterable[Path]) -> Tuple[Path, ...]:
    """Frozen data files reachable from a set of modules.

    A module reads a data file by naming it -- ``"_data" / "blockers.json"``
    -- so a file in a ``_data`` directory is in the closure when some module
    of the closure names it in a string constant (docstrings included: the
    safe direction).  A module that names a *pattern* instead -- a constant
    holding a file pattern, ``"*.json"`` -- could read any file of that kind
    in its **own** ``_data`` directory, so every file with that suffix in the
    directory beside that module is taken (29 December 2026, T12 batch 13: a
    pattern used to apply to every ``_data`` directory of the closure, so one
    reasoning module's ``"*.json"`` pulled the corpus document address book
    into every session unit).

    Before this rule every ``_data`` directory beside a module in the closure
    was hashed whole.  ``reasoning/_data`` holds eighteen files, most of them
    measurement caches rewritten by a refresh, so re-taking *one* cache made
    every unit that reaches *any* reasoning module stale -- 117 of 123 units
    for a file most of them never open.
    """
    modules = [Path(p) for p in paths]
    directories = set()
    own_by_path: Dict[Path, Path] = {}
    for path in modules:
        own = path.resolve().parent / "_data"
        own_by_path[path] = own
        if own.is_dir():
            directories.add(own)
    if not directories:
        return ()
    names: Set[str] = set()
    patterns: Dict[Path, Set[str]] = {}
    for path in modules:
        if path.suffix != ".py":
            continue
        own = own_by_path[path]
        module_names, module_patterns = _data_names_of(path)
        names.update(module_names)
        if module_patterns and own.is_dir():
            patterns.setdefault(own, set()).update(module_patterns)
    out: List[Path] = []
    for directory in sorted(directories):
        suffixes = patterns.get(directory, set())
        for p in sorted(directory.rglob("*")):
            if not p.is_file():
                continue
            suffix = p.suffix.lstrip(".")
            if p.name in names or suffix in suffixes:
                out.append(p)
    return tuple(out)


# ---------------------------------------------------------------------------
#  Documents and Lean sources
# ---------------------------------------------------------------------------
#
#  A test file's result can depend on a file that is not Python at all.
#  ``tests/test_figures.py`` reads ``STATUS.md`` and ``MASTER_PLAN.md`` and
#  fails when a count in them goes stale; ``reasoning/pipeline.py`` reads the
#  study documents and the Lean sources to decide which stage each study has
#  reached; ``reasoning/lean_address.py`` reads every ``.lean`` file in the
#  development.  None of that is an import, so none of it was in the closure,
#  and a signature that ignores it is wrong in the one direction that matters:
#  it would keep a document check signed off after the document changed.
#
#  The dependency is *computed*, as everything here is.  Each module in the
#  closure is parsed and its string constants are read; a constant naming a
#  document (``"MASTER_PLAN.md"``) pulls that document in, and a constant
#  naming a Lean file pulls that file in -- in both copies, since the two are
#  meant to be identical.  Over-hashing is still the safe direction (directive
#  D4): resolving by name pulls in every file of that name, a ``*.lean`` glob
#  or a name the development does not hold pulls in the whole development, and
#  the Lean instruments hash it whole regardless.
#
#  Naming *one* file used to pull in *all* of them, and that single line was
#  what stopped the ledger being incremental in practice: a docstring in
#  ``reasoning/wobble.py`` mentioning ``Sturmian.lean`` put all 235 Lean files
#  into the closure of every unit that reaches it, so editing any Lean file
#  re-ran almost the whole suite.  A named file is now hashed as itself.

#: The repository root -- the directory holding ````.
REPOSITORY_ROOT = PROJECT_ROOT

#: Non-source files that can be a dependency, by suffix.
DOCUMENT_SUFFIXES = (".md", ".txt")

#: Where the Lean development lives.  There is one copy, ``src/lean`` (it was
#: ``glm_lean`` before the October 2026 reorganisation); the repository's
#: ``lakefile.toml`` builds it in place (``srcDir``).
LEAN_ROOTS = (PROJECT_ROOT / "src" / "lean",)

#: Build files that decide what ``lake build`` does.
LEAN_MANIFEST_NAMES = ("lakefile.toml", "lean-toolchain", "lake-manifest.json")

_SKIP_DIRECTORIES = frozenset({".git", ".lake", "__pycache__", ".pytest_cache",
                               "node_modules", ".ipynb_checkpoints"})

#: Nothing this large is a document; the repository also holds archives.
_MAX_DOCUMENT_BYTES = 4 * 1024 * 1024


def _walk(root: Path, suffixes: Sequence[str]) -> List[Path]:
    """Files under ``root`` with one of ``suffixes``, skipping caches."""
    out: List[Path] = []
    if not root.is_dir():
        return out
    stack = [root]
    while stack:
        current = stack.pop()
        try:
            entries = sorted(current.iterdir())
        except OSError:  # pragma: no cover - defensive
            continue
        for entry in entries:
            if entry.is_dir():
                if entry.name not in _SKIP_DIRECTORIES:
                    stack.append(entry)
            elif entry.suffix in suffixes:
                out.append(entry)
    return sorted(out)


_document_index_cache: Optional[Dict[str, Tuple[Path, ...]]] = None


def document_index() -> Dict[str, Tuple[Path, ...]]:
    """Every document in the repository, indexed by file name.

    A module names a document the way a reader does -- ``"STATUS.md"`` -- so
    the index is by base name, and a name that occurs more than once (several
    ``README.md``) maps to all of them.
    """
    global _document_index_cache
    if _document_index_cache is not None:
        return _document_index_cache
    material = (REPOSITORY_ROOT / "source_material").resolve()
    index: Dict[str, List[Path]] = {}
    for path in _walk(REPOSITORY_ROOT, DOCUMENT_SUFFIXES):
        try:
            if path.stat().st_size > _MAX_DOCUMENT_BYTES:
                continue
            resolved = path.resolve()
        except OSError:  # pragma: no cover - defensive
            continue
        if material in resolved.parents:
            continue
        index.setdefault(path.name, []).append(resolved)
    _document_index_cache = {name: tuple(sorted(paths))
                             for name, paths in index.items()}
    return _document_index_cache


def written_documents() -> Tuple[Path, ...]:
    """Every document the corpus walk reads: the ``.md`` files of the
    repository outside ``source_material/``, without the session notes.

    The same set :func:`glm_universal.corpus.inventory.document_paths`
    enumerates, taken from :func:`document_index` so that nothing is walked
    twice.  It is the closure of what *reads the whole corpus* -- the two
    document checks and the documents gate -- which depend on a document by
    its being there, not by being named.  Until Phase 111 they held only the
    documents some module happened to mention, which a docstring reader in
    the closure made most of them; a document nothing mentions could move
    without re-running the check whose subject it is.
    """
    out: List[Path] = []
    material = (REPOSITORY_ROOT / "source_material").resolve()
    for paths in document_index().values():
        for path in paths:
            if path.suffix != ".md" or path.name in SESSION_NOTES \
                    and path.parent == REPOSITORY_ROOT.resolve():
                continue
            if material in path.parents:
                continue
            out.append(path)
    return tuple(sorted(out))


_lean_sources_cache: Optional[Tuple[Path, ...]] = None


def lean_sources() -> Tuple[Path, ...]:
    """The Lean development: every ``.lean`` file, and the build files.

    Both copies -- the repository's ``RequestProject/`` and the overlay's
    ``glm_lean/`` -- are included, because the tests that read Lean read one or
    the other and the two are meant to stay identical.
    """
    global _lean_sources_cache
    if _lean_sources_cache is not None:
        return _lean_sources_cache
    out: List[Path] = []
    for root in LEAN_ROOTS:
        out.extend(_walk(root, (".lean",)))
    for name in LEAN_MANIFEST_NAMES:
        candidate = REPOSITORY_ROOT / name
        if candidate.is_file():
            out.append(candidate)
    _lean_sources_cache = tuple(sorted(p.resolve() for p in out))
    return _lean_sources_cache


_lean_index_cache: Optional[Dict[str, Tuple[Path, ...]]] = None

_constants_cache: Dict[Tuple[str, int, bool], Tuple[str, ...]] = {}

_docstring_reader_cache: Dict[Tuple[str, int], bool] = {}


def _string_constants(path: Path, docstrings: bool = True) -> Tuple[str, ...]:
    """Every string literal in a source file, without importing it.

    ``docstrings=False`` leaves out every string that stands alone as a
    statement -- a module, class or function docstring, or a bare string used
    as a comment.  Such a string has no effect when the module runs (short of
    something reading ``__doc__``, see :func:`_reads_docstrings`), so a
    document or Lean file it *mentions* is prose, not a dependency.
    """
    try:
        key = (str(path), path.stat().st_mtime_ns, docstrings)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0, docstrings)
    cached = _constants_cache.get(key)
    if cached is not None:
        return cached
    try:
        tree = ast.parse(path.read_text(encoding="utf-8"), filename=str(path))
    except (SyntaxError, UnicodeDecodeError, OSError):  # pragma: no cover
        _constants_cache[key] = ()
        return ()
    skipped: Set[int] = set()
    if not docstrings:
        for node in ast.walk(tree):
            if (isinstance(node, ast.Expr)
                    and isinstance(node.value, ast.Constant)
                    and isinstance(node.value.value, str)):
                skipped.add(id(node.value))
    found = {node.value for node in ast.walk(tree)
             if isinstance(node, ast.Constant) and isinstance(node.value, str)
             and id(node) not in skipped}
    out = tuple(sorted(found))
    _constants_cache[key] = out
    return out


_token_cache: Dict[Tuple[str, int, bool], Tuple[str, ...]] = {}


def _name_tokens(path: Path, docstrings: bool) -> Tuple[str, ...]:
    """The file-name-like tokens of a module's string constants, memoised.

    Each constant is split on whitespace, stripped of quoting punctuation and
    cut to its last path component -- the unit a document, Lean file or data
    file is named by.  Computed once per file version rather than once per
    unit that reaches the file.
    """
    try:
        key = (str(path), path.stat().st_mtime_ns, docstrings)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0, docstrings)
    cached = _token_cache.get(key)
    if cached is not None:
        return cached
    out: Set[str] = set()
    for constant in _string_constants(path, docstrings=docstrings):
        for token in constant.replace("\\", "/").split():
            cleaned = token.strip("'\"()[],;:`")
            if cleaned:
                out.add(cleaned)
    result = tuple(sorted(out))
    _token_cache[key] = result
    return result


def _reads_docstrings(path: Path) -> bool:
    """Whether a module reads docstrings (``__doc__``, ``get_docstring``).

    A closure holding such a module keeps the documents its docstrings
    mention, since for it a docstring is data.

    Decided on the syntax tree, not on the text: the module must *use* the
    name -- ``x.__doc__``, a bare ``__doc__``, or a reference to
    ``get_docstring`` -- rather than merely spell it in a string or a comment.
    Until Phase 111 this was a substring test, and this very module, which
    spells both names in its own prose and in the test below, read as a
    docstring reader; since nearly every derivation imports it through
    :func:`code_store`, a mention of ``STATUS.md`` or ``MASTER_PLAN.md`` in any
    docstring put that document in about sixty closures, and every round's
    close re-ran them for an edit to the status document or the plan.
    """
    try:
        key = (str(path), path.stat().st_mtime_ns)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0)
    cached = _docstring_reader_cache.get(key)
    if cached is None:
        try:
            source = path.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError):  # pragma: no cover
            source = ""
        cached = _uses_docstrings(source)
        _docstring_reader_cache[key] = cached
    return cached


def _uses_docstrings(source: str) -> bool:
    """Does this source *use* ``__doc__`` or ``get_docstring`` as a name?"""
    if "__doc__" not in source and "get_docstring" not in source:
        return False
    try:
        tree = ast.parse(source)
    except (SyntaxError, ValueError):  # pragma: no cover - defensive
        return True                     # unreadable: over-hash (D4)
    wanted = {"__doc__", "get_docstring"}
    for node in ast.walk(tree):
        #  Assigning a docstring (``f.__doc__ = "..."``) writes it; it is
        #  not a read (31 October 2026, repository check: the absorbed
        #  wheels set their provisions' docstrings, and reading that as a
        #  docstring reader put every document any docstring mentions into
        #  the closure of every session).
        if isinstance(getattr(node, "ctx", None), (ast.Store, ast.Del)):
            continue
        if isinstance(node, ast.Attribute) and node.attr in wanted:
            return True
        if isinstance(node, ast.Name) and node.id in wanted:
            return True
        if isinstance(node, ast.alias) and node.name in wanted:
            return True
    return False


_path_cache: Dict[str, Optional[Path]] = {}


def _path_in_repository(token: str) -> Optional[Path]:
    """Memoised :func:`_path_in_repository_uncached`."""
    if token not in _path_cache:
        _path_cache[token] = _path_in_repository_uncached(token)
    return _path_cache[token]


def _path_in_repository_uncached(token: str) -> Optional[Path]:
    """``token`` read as a path from the repository root, if it is one.

    Only a token with a directory in it is tried: a bare ``"README.md"`` is a
    name, not a path, and resolving it against the root would silently mean
    the root's own copy.
    """
    if "/" not in token or token.startswith("/") or ".." in token:
        return None
    for root in (REPOSITORY_ROOT, PROJECT_ROOT):
        candidate = root / token
        try:
            if candidate.is_file():
                return candidate.resolve()
        except OSError:  # pragma: no cover - defensive
            continue
    return None


def lean_index() -> Dict[str, Tuple[Path, ...]]:
    """The Lean development indexed by file name, both copies under each name.

    A module names a Lean file the way a reader does -- ``"Sturmian.lean"``,
    or ``"Semantics/Meaning.lean"`` -- so the index is by base name and each
    name maps to the repository's copy and the overlay's mirror of it.
    """
    global _lean_index_cache
    if _lean_index_cache is not None:
        return _lean_index_cache
    index: Dict[str, List[Path]] = {}
    for path in lean_sources():
        if path.suffix == ".lean":
            index.setdefault(path.name, []).append(path)
    _lean_index_cache = {name: tuple(sorted(paths))
                         for name, paths in index.items()}
    return _lean_index_cache


_lean_exact_cache: Dict[str, Optional[Path]] = {}


def _lean_path_exact(token: str) -> Optional[Path]:
    """The one Lean source a path token names, or ``None``.

    The token is tried below each of :data:`LEAN_ROOTS` as written, from its
    ``RequestProject/`` component on, and relative to ``RequestProject/GLM``
    (the form :func:`glm_universal.constants.lean_file` accepts).

    Memoised by token, against the cached Lean source list (a new Lean file
    is not seen until the process restarts, as with :func:`lean_index`).
    """
    if token in _lean_exact_cache:
        return _lean_exact_cache[token]
    found = _lean_path_exact_uncached(token)
    _lean_exact_cache[token] = found
    return found


def _lean_path_exact_uncached(token: str) -> Optional[Path]:
    """The uncached lookup behind :func:`_lean_path_exact`."""
    sources = set(lean_sources())
    token = token.lstrip("./")
    tails = [token]
    if "RequestProject/" in token:
        tails.append(token[token.index("RequestProject/"):])
    for root in LEAN_ROOTS:
        for tail in tails:
            for base in (root, root / "RequestProject" / "GLM"):
                candidate = (base / tail).resolve()
                if candidate in sources:
                    return candidate
    return None


_document_tokens_cache: Dict[Tuple[str, int, bool],
                                Tuple[Tuple[str, ...], Tuple[str, ...]]] = {}


def _document_tokens_of(path: Path, docstrings: bool
                        ) -> Tuple[Tuple[str, ...], Tuple[str, ...]]:
    """The Lean and written-document tokens one module names, memoised.

    Only a token whose last part ends in ``.lean`` or in a document suffix
    can name a file of either index, so the large set of other string tokens
    (prose, field names) is filtered out once per file version instead of on
    every unit of the plan.
    """
    try:
        key = (str(path), path.stat().st_mtime_ns, docstrings)
    except OSError:  # pragma: no cover - defensive
        key = (str(path), 0, docstrings)
    cached = _document_tokens_cache.get(key)
    if cached is not None:
        return cached
    lean: List[str] = []
    written: List[str] = []
    for cleaned in _name_tokens(path, docstrings=docstrings):
        name = cleaned.rsplit("/", 1)[-1]
        if name.endswith(".lean"):
            lean.append(cleaned)
        elif name.endswith(DOCUMENT_SUFFIXES):
            written.append(cleaned)
    result = (tuple(lean), tuple(written))
    _document_tokens_cache[key] = result
    return result


def referenced_documents(paths: Iterable[Path]) -> Tuple[Path, ...]:
    """Documents and Lean sources named by the string constants of ``paths``.

    A docstring that merely *mentions* a document is prose, not a
    dependency, and is left out -- unless some module of the closure reads
    docstrings (:func:`_reads_docstrings`), in which case every mention
    counts.  Code that opens a document has to name it outside a docstring.

    A Lean file is resolved to itself.  A pattern -- ``*.lean``, or the bare
    suffix ``.lean`` that a module walking the development tests names
    against -- pulls in the whole development, because it cannot be resolved
    to a particular file.  A concrete name the development does not hold is
    left out: no module can read a file that does not exist, and the day the
    file is added the name resolves and the closure takes it.
    """
    index = document_index()
    lean = lean_index()
    out: Set[Path] = set()
    wants_lean = False
    sources = [Path(p) for p in paths if Path(p).suffix == ".py"]
    docstrings = any(_reads_docstrings(p) for p in sources)
    for source in sources:
        lean_tokens, written_tokens = _document_tokens_of(source, docstrings)
        for cleaned in lean_tokens:
            name = cleaned.rsplit("/", 1)[-1]
            #  A path token names one file when it resolves to one
            #  (``"RequestProject/GLM/Shortcut/Golay.lean"``); a bare
            #  name, or a path that does not resolve, takes every file
            #  of that name -- five names repeat in different folders
            #  since the October 2026 reorganisation (``Golay.lean``,
            #  ``Leech.lean``, ``Niemeier.lean``, ``Permutation.lean``,
            #  ``Wobble.lean``), so resolving by name alone would pull
            #  in both copies for a token that names one.
            exact = _lean_path_exact(cleaned) if "/" in cleaned else None
            if exact is not None:
                out.add(exact)
            elif name in lean:
                out.update(lean[name])
            elif "*" in name or name == ".lean":
                wants_lean = True
        for cleaned in written_tokens:
            name = cleaned.rsplit("/", 1)[-1]
            if name not in index:
                continue
            #  A document token written as a path --
            #  ``"studies/RECIPE_STUDY.md"``,
            #  ``"glm_universal/tests/README.md"`` -- names one file,
            #  and resolving it as a path is exact where resolving it
            #  by base name would pull in every file of that name.
            #  Fifteen READMEs share a name, so that distinction is
            #  most of what a document edit costs.
            exact = _path_in_repository(cleaned)
            if exact is not None:
                out.add(exact)
            else:
                out.update(index[name])
    if wants_lean:
        out.update(lean_sources())
    return tuple(sorted(out))


def unit_closure(test_path: Path, include_documents: bool = True,
                 include_scaffolding: bool = True) -> Tuple[Path, ...]:
    """Every file a test file's result depends on, sorted.

    Computed by walking imports from the test file through the package, then
    adding the data files, the documents and Lean sources those modules name,
    and the scaffolding.

    ``include_documents=False`` drops the documents and the Lean sources from
    the closure, leaving the code and the frozen data.  A *test* is never
    closed that way -- a test that reads a document depends on it -- but a
    **derivation** that reads no document is keyed more tightly without it,
    which is what :func:`code_store` asks for: editing
    a study should not invalidate a cache the study cannot reach.
    """
    test_path = Path(test_path).resolve()
    seen: Set[Path] = {test_path}
    frontier: List[Path] = [test_path]
    while frontier:
        current = frontier.pop()
        try:
            imports = _imports_of(current)
        except (SyntaxError, UnicodeDecodeError):  # pragma: no cover - defensive
            continue
        for dotted in imports:
            resolved = _module_path(dotted)   # already resolved, once
            if resolved is None:
                # ``from x import name`` where ``name`` is not a module
                continue
            if resolved not in seen:
                seen.add(resolved)
                frontier.append(resolved)
    #  The data files, documents and Lean sources come back resolved from
    #  their own lookups, so they need no second filesystem walk here.
    seen.update(_data_files_for(seen))
    if include_documents:
        seen.update(p for p in referenced_documents(tuple(seen))
                    if p.name not in SESSION_NOTES)
        if test_path.name in DOCUMENT_CHECKS:
            #  A document check reads every written document through the
            #  corpus walk, not by name, so naming is not how it depends on
            #  them: it holds them all (:func:`written_documents`).
            seen.update(written_documents())
    if include_scaffolding:
        seen.update(scaffolding_paths())
    return tuple(sorted(seen))


def code_store(name: str, module_file: str, schema: int = 1,
               root: Optional[Path] = None):
    """A derived store keyed on the **import closure of one module**, code only.

    The inputs are computed rather than listed: every module of this package
    that ``module_file`` reaches, transitively, plus the frozen data those
    modules read, taken from :func:`unit_closure` with the documents left out.
    So a derivation stored this way is reused exactly when none of the code or
    data it could have read has changed, and recomputed on the first byte that
    moves -- the sign-off discipline, applied to a report instead of to a test.

    This factory lives here rather than in :mod:`glm_universal.derived`
    because it is the *ledger's* notion of a closure; keeping it here also
    keeps the document closure of a unit that imports ``derived`` free of the
    documents this module's prose names.
    """
    from ..derived import DerivedStore

    def inputs() -> Iterable[Path]:
        #  No scaffolding: the test harness and the sign-off rule cannot
        #  change what a derivation computes, and keeping them in its key
        #  meant that every edit to the rule re-derived the planner's reading
        #  of the whole evaluation set -- a quarter of an hour for nothing.
        #  A module that calls ``code_store`` imports ``signoff.ledger``
        #  inside its function, so the import closure still holds the record
        #  and the rule beside this one; they are store infrastructure, not
        #  inputs of the derivation, and are left out too.
        excluded = {p.resolve() for p in scaffolding_paths()} | {
            (PACKAGE_ROOT / "signoff" / name).resolve()
            for name in ("ledger.py", "rules.py")
        }
        return tuple(p for p in unit_closure(Path(module_file),
                                            include_documents=False,
                                            include_scaffolding=False)
                     if p not in excluded)

    return DerivedStore(name, inputs, schema=schema, root=root)


def unit_digest(test_path: Path) -> str:
    """The signature of a test file: its closure, the schema, the interpreter."""
    closure = unit_closure(test_path)
    mode = digest_mode(test_path, closure)
    h = _hasher()
    h.update(f"schema={SCHEMA}\0".encode("ascii"))
    h.update(f"python={interpreter_tag()}\0".encode("ascii"))
    h.update(f"mode={mode}\0".encode("ascii"))
    h.update(tree_digest(closure, mode=mode, resolved=True).encode("ascii"))
    return h.hexdigest()


def test_units() -> Tuple[Path, ...]:
    """Every test file of the suite, in a stable order."""
    if not TESTS_DIR.is_dir():
        return ()
    return tuple(sorted(TESTS_DIR.glob("test_*.py")))


#: The test files whose subject is the documentation, excluded from the
#: recorded suite totals.  See :func:`counted_units` for why.
DOCUMENT_CHECKS: Tuple[str, ...] = ("test_corpus.py", "test_figures.py")


def counted_units() -> Tuple[Path, ...]:
    """The units the recorded totals are measured over: the suite, minus
    the file that checks the documents.

    Every unit is *run* -- nothing here excuses a test -- but
    ``tests/test_figures.py`` is not *counted*, and that one subtraction is
    what makes the totals reachable in a single pass.

    The reason is a loop.  The totals below are quoted in the documents;
    ``test_figures.py`` checks the documents; so its own number of checks
    depends on what the documents say, and what the documents say depends on
    the totals.  Rewriting a digit inside a sentence that already exists left
    the number of checks alone and converged in one run, but *adding* a
    documented sentence -- a new document, a phrase appearing, a skipped test
    now running -- moved this file's subtest count, which moved the totals,
    which were themselves quoted, and that needed a second complete run to
    certify what the first one learned.

    Excluding the document check removes the loop by construction rather than
    by care: nothing the documentation says can move a number the
    documentation quotes, because the file that reads the documentation is not
    in the count.  What the totals now state is the suite's coverage of the
    *package*, which is the figure a reader wanted from them anyway, and the
    generated sentence says which file was left out.
    """
    excluded = set(DOCUMENT_CHECKS)
    return tuple(p for p in test_units() if p.name not in excluded)

# ===========================================================================
#  Running
# ===========================================================================

def _parse_pytest_summary(text: str) -> Dict[str, int]:
    """Counts out of pytest's last line: passed, failed, errors, subtests."""
    out = {"passed": 0, "failed": 0, "errors": 0, "subtests": 0}
    for line in reversed(text.strip().splitlines()):
        if " passed" in line or " failed" in line or " error" in line:
            words = line.replace("=", " ").split()
            for index, word in enumerate(words):
                if not word.isdigit():
                    continue
                count = int(word)
                label = words[index + 1] if index + 1 < len(words) else ""
                if label.startswith("subtest"):
                    # ``24 passed, 33 subtests passed in 1.52s``
                    out["subtests"] += count
                elif label.startswith("passed"):
                    if index + 2 < len(words) and words[index + 2].startswith(
                            "subtest"):
                        out["subtests"] += count
                    else:
                        out["passed"] += count
                elif label.startswith("failed"):
                    out["failed"] += count
                elif label.startswith("error"):
                    out["errors"] += count
            break
    return out


def run_environment(exhaustive: bool) -> Dict[str, str]:
    """The environment a unit runs in: this one, plus the exhaustive switch."""
    env = dict(os.environ)
    # The package lives under ``src/`` since the October 2026 reorganisation;
    # a unit run from the repository root must still import it (added 31
    # October 2026).
    src = str(PACKAGE_ROOT.parent)
    paths = [p for p in env.get("PYTHONPATH", "").split(os.pathsep) if p]
    if src not in paths:
        env["PYTHONPATH"] = os.pathsep.join([src] + paths)
    if exhaustive:
        env[EXHAUSTIVE_ENV] = "1"
    else:
        env.pop(EXHAUSTIVE_ENV, None)
    return env


def _run_one(path: Path, quiet: bool = True,
             exhaustive: bool = False) -> Dict[str, object]:
    """Run one test file under pytest and report what happened."""
    started = time.monotonic_ns()
    completed = subprocess.run(
        [sys.executable, "-m", "pytest", str(path), "-q", "--no-header"],
        cwd=str(PROJECT_ROOT), capture_output=True, text=True,
        env=run_environment(exhaustive))
    elapsed_ms = (time.monotonic_ns() - started) // 1_000_000
    summary = _parse_pytest_summary(completed.stdout + completed.stderr)
    if not quiet:
        print(completed.stdout[-2000:])
    return {
        "status": "passed" if completed.returncode == 0 else "failed",
        "returncode": completed.returncode,
        "milliseconds": elapsed_ms,
        "tests": summary["passed"],
        "failures": summary["failed"] + summary["errors"],
        "subtests": summary["subtests"],
        "mode": "full" if exhaustive else "fast",
        "output_tail": (completed.stdout + completed.stderr)[-800:],
    }


# ===========================================================================
#  Why a unit is stale, and what an edit would cost
# ===========================================================================
#
#  A digest answers "has anything moved?" and nothing else.  That is the right
#  question for correctness and the wrong one for a session: told that 75 of
#  96 units are stale, the only thing left to do is run them.  Two cheaper
#  questions are answerable from the same closure.
#
#  The first is asked *afterwards*: which **kind** of file moved.  The closure
#  splits into five disjoint groups, a digest is kept per group, and the plan
#  reports the groups that no longer match.  "documents" means a prose edit
#  and the unit will pass; "code" means it might not.
#
#  The second is asked *before* the edit: :func:`units_touching` inverts the
#  closure relation and says which units an edit to one file would invalidate,
#  so the cost of touching ``PROJECT_DIRECTIVES.md`` is known without touching
#  it.  Both are directive D15 applied to the gate itself: report the cost
#  rather than pay it silently.

#: The kinds of file a closure holds, in the order a member is classified.
#: The order is a priority: the scaffolding is scaffolding even when it is
#: also imported, and the group a file lands in never depends on which unit
#: is being reported.
CLOSURE_GROUPS: Tuple[str, ...] = ("scaffolding", "data", "documents", "lean",
                                   "code")


def closure_groups(test_path: Path, include_documents: bool = True
                   ) -> Dict[str, Tuple[Path, ...]]:
    """The closure of one unit, split into the five kinds of file it holds.

    The groups are disjoint and their union is exactly
    :func:`unit_closure` of the same unit, which is what makes a per-group
    digest a decomposition of the unit's signature rather than a second
    opinion about it.
    """
    members = set(unit_closure(test_path, include_documents=include_documents))
    scaffolding = {p.resolve() for p in scaffolding_paths()} & members
    remaining = members - scaffolding
    data = {p for p in remaining if "_data" in p.parts}
    remaining -= data
    lean = {p for p in remaining if p.suffix == ".lean"}
    remaining -= lean
    documents = {p for p in remaining if p.suffix != ".py"}
    code = remaining - documents
    groups = {"scaffolding": scaffolding, "data": data,
              "documents": documents, "lean": lean, "code": code}
    return {name: tuple(sorted(groups[name])) for name in CLOSURE_GROUPS}


def group_digests(test_path: Path) -> Dict[str, str]:
    """A digest per closure group, recorded beside a signature.

    Cheap — five hex strings per unit — and it is the whole of the "why": a
    stale unit is reported against the groups whose digest moved.
    """
    groups = closure_groups(test_path)
    mode = digest_mode(test_path,
                       [p for paths in groups.values() for p in paths])
    return {name: tree_digest(paths, mode=mode, resolved=True)
            for name, paths in groups.items()}


def units_touching(target: Path,
                   units: Optional[Sequence[Path]] = None) -> Tuple[str, ...]:
    """The test units an edit to ``target`` would make stale.

    Exact rather than estimated: it is the same closure the signature is taken
    over, inverted.  A file no unit reaches returns the empty tuple, which is
    the honest answer that an edit to it costs nothing to re-verify.
    """
    resolved = Path(target).resolve()
    out: List[str] = []
    for unit in (units if units is not None else test_units()):
        if resolved in set(unit_closure(unit)):
            out.append(Path(unit).name)
    return tuple(out)
