"""``glm_universal.quoted_measurements`` -- which stored measurements a
computation read, so a cache that records answers can be guarded by them.

*Created 20 October 2026 (Phase 174: ``studies/QUOTED_MEASUREMENTS_STUDY.md``).*

Why this module exists
----------------------
A measurement cache is guarded by the digest of its *sources*: the modules it
lists in ``_SOURCES``.  A census that records the system's *answers* -- the
evidence census of Phase 169 records every evaluation answer -- also depends on
every stored measurement those answers quote: ``report anonymous`` reads
``reasoning/_data/anonymous_register_study.json``, and so on.  Re-take one of
those, and the census still holds the old answer while its digest still says
*current* (``ITERATE.md`` §0.1, hazard 4; ``STATUS.md`` To-Do item 7).

This module records, while a computation runs, every file it opens under a
``_data`` directory of the package -- the stored measurements -- so that the
cache can store that list beside its result and add those files to its digest.
Re-take a quoted measurement and the census turns *stale*, as it should.

Nothing here interprets a file; it only notes which were opened.  The
recording wraps :func:`open` (and :func:`io.open`, through which
:meth:`pathlib.Path.read_text` and :meth:`pathlib.Path.read_bytes` read) for
the duration of a ``with`` block and restores them afterwards.  A file read
before the block began is seen when the process was armed by :func:`arm`
(``glm_universal/__init__.py`` arms it before the subpackages, so the stored
measurement the package opens at import is recorded) and the block asks for
the prior reading with ``include_prior=True``.  A plain block keeps its
contract and names only the reads made inside it.

The pattern guard below adds every per-study store to a record's digest
without a recording, for a measurement whose answers are too slow or run
elsewhere to record safely.

*Last altered 1 January 2027 (Phase 573 review: :func:`arm` and
:func:`recording` share one open-wrapper helper; :func:`arm` wraps the reader
at package import and :func:`recording` can include reads made before the
block starts; marks R1-R4 of ``studies/QUOTED_RECORDER_STUDY.md`` unchanged).*

*Last altered 31 December 2026 (Phase 553: the pattern store guard for the
remaining stored measurements).*
"""

from __future__ import annotations

import builtins
import contextlib
import io
import os
from pathlib import Path
from typing import Dict, Iterable, Iterator, List, Optional, Set, Tuple

__all__ = ["PACKAGE_ROOT", "DATA_DIR", "STORE_PATTERN", "ANSWER_RECORDS",
           "arm", "armed", "disarm", "recording", "quoted_paths",
           "existing", "store_digest"]

#: The package whose stored measurements are recorded.
PACKAGE_ROOT: Path = Path(__file__).resolve().parent

#: The directory name a stored measurement lives under.
DATA_DIR = "_data"


def _note(seen: Set[str], target) -> None:
    if isinstance(target, int):
        return
    try:
        text = os.fspath(target)
    except TypeError:
        return
    needle = DATA_DIR.encode("ascii") if isinstance(text, bytes) else DATA_DIR
    if needle not in text:
        return
    try:
        path = Path(text).resolve()
    except (TypeError, ValueError, OSError):
        return
    try:
        rel = path.relative_to(PACKAGE_ROOT)
    except ValueError:
        return
    if DATA_DIR in rel.parts[:-1] and path.is_file():
        seen.add(rel.as_posix())


#: Stored measurements read since :func:`arm` started the process-wide
#: recorder (package-relative POSIX names).
_ARMED_SEEN: Set[str] = set()

#: The ``(builtins.open, io.open)`` saved by :func:`arm`, or ``None`` while
#: the process-wide recorder is not installed.
_ARMED_SAVED: Optional[Tuple[object, object]] = None


def _reader(seen: Set[str], inner):
    """An open function that notes read-mode stored measurements in ``seen``."""
    def read_open(file, mode="r", *args, **kwargs):
        if "r" in mode and not any(c in mode for c in "wax+"):
            _note(seen, file)
        return inner(file, mode, *args, **kwargs)
    return read_open


def arm() -> Set[str]:
    """Start the process-wide recorder once and return its shared set.

    From this call onward every stored measurement opened for reading in this
    process is added to the returned set.  A second call returns the same
    set without wrapping the open functions again.
    """
    global _ARMED_SAVED
    if _ARMED_SAVED is None:
        old_builtin, old_io = builtins.open, io.open
        armed_open = _reader(_ARMED_SEEN, old_io)
        builtins.open = armed_open
        io.open = armed_open
        _ARMED_SAVED = (old_builtin, old_io)
    return _ARMED_SEEN


def armed() -> bool:
    """True while the process-wide recorder installed by :func:`arm` is on."""
    return _ARMED_SAVED is not None


def disarm() -> None:
    """Restore the saved ``open`` functions and empty the process-wide set."""
    global _ARMED_SAVED
    if _ARMED_SAVED is None:
        return
    old_builtin, old_io = _ARMED_SAVED
    builtins.open = old_builtin
    io.open = old_io
    _ARMED_SAVED = None
    _ARMED_SEEN.clear()


@contextlib.contextmanager
def recording(include_prior: bool = False) -> Iterator[Set[str]]:
    """Record every stored measurement opened for reading inside the block.

    Yields the set the names are added to (package-relative, POSIX), which
    holds its contents after the block ends.  Nested blocks each see the
    reads made inside them.  With ``include_prior=True`` the set starts with
    a copy of the process-wide set at block entry, so a stored measurement
    read before the block started (after :func:`arm`) is named too.
    """
    seen: Set[str] = set(_ARMED_SEEN) if include_prior else set()
    old_builtin, old_io = builtins.open, io.open
    recorded_open = _reader(seen, old_io)
    builtins.open = recorded_open
    io.open = recorded_open
    try:
        yield seen
    finally:
        builtins.open = old_builtin
        io.open = old_io


def quoted_paths(names: Iterable[str],
                 exclude: Iterable[Path] = ()) -> List[str]:
    """The recorded names, sorted, without those in ``exclude`` (a cache's
    own file and the caches downstream of it, which would make a cycle)."""
    skip = set()
    for p in exclude:
        try:
            skip.add(Path(p).resolve().relative_to(PACKAGE_ROOT).as_posix())
        except ValueError:
            continue
    return sorted(set(names) - skip)


def existing(names: Optional[Iterable[str]]) -> List[Path]:
    """The recorded names as paths under the package, those that exist."""
    out = []
    for n in names or ():
        p = PACKAGE_ROOT / n
        if p.is_file():
            out.append(p)
    return out


#: Every per-study store, by pattern rather than by a hand-kept list (D21).
#: The same pattern and reason as
#: :func:`glm_universal.reasoning.machine_reading_frozen.store_digest`: a
#: recorded set can miss a read the recorder never saw and report a stale
#: answer as current; the wider pattern can only report a false ``stale``,
#: which is loud and names the store.
STORE_PATTERN: str = "*/_data/*.json"

#: The stored measurements that record the evaluation's answers, in the order
#: they were taken, oldest first.  A guard includes the earlier records (the
#: answers it reads) and excludes its own file and every later record, so two
#: answer records can never make each other stale in a cycle.  The evidence
#: censuses and the machine-reading baseline are later than these four and
#: digest them, so every one of the four excludes those three.
ANSWER_RECORDS: tuple = (
    "reasoning/_data/query_escalation.json",
    "reasoning/_data/lattice_frozen_path.json",
    "reasoning/_data/budget_guard_frozen.json",
    "reasoning/_data/ties_ladder_frozen.json",
    "reasoning/_data/evidence_model_study.json",
    "reasoning/_data/evidence_in_use_study.json",
    "reasoning/_data/machine_reading_baseline.json",
)


def store_digest(own: Path, root: Optional[Path] = None) -> Dict[str, str]:
    """Every per-study store this record quotes, its digest, by path.

    Covers every ``*/_data/*.json`` by pattern, except the record's own file
    and the answer records taken after it (which may digest this record; see
    :data:`ANSWER_RECORDS`).
    """
    from . import integrity
    base = Path(root) if root is not None else PACKAGE_ROOT
    try:
        own_rel = Path(own).resolve().relative_to(base.resolve()).as_posix()
    except (OSError, ValueError):
        own_rel = ""
    if own_rel in ANSWER_RECORDS:
        skip = set(ANSWER_RECORDS[ANSWER_RECORDS.index(own_rel):])
    else:
        skip = set(ANSWER_RECORDS)
    skip.add(own_rel)
    out: Dict[str, str] = {}
    for path in sorted(base.glob(STORE_PATTERN)):
        try:
            if not path.is_file():
                continue
            rel = path.relative_to(base).as_posix()
        except (OSError, ValueError):
            continue
        if rel in skip:
            continue
        out[rel] = integrity.file_digest(path)
    return out
