"""``glm_universal.corpus.gate`` -- the documents check, asked only when it can
have changed its mind.

The documents gate renders every generated block of every document and
compares it with what is written there.  It costs about three quarters of a
minute, and a session runs it on picking the round up, after each prose edit,
and again at the close.  On the first of those the answer is almost always the
one the last run gave, because nothing has moved at all.

This module is the record that lets it say so.  It takes one digest over
everything the check can read -- the documents, the code that renders them,
the frozen data that code reads, and the Lean sources the blocks quote -- and
stores it beside the verdict the check reached.  The next run recomputes the
digest, and if it is the same digest and the stored verdict was *passing*, the
tree cannot have changed its answer and the check is skipped.

Three properties keep that honest.

* **The digest is over the closure, not over a list.**  It is the sign-off
  ledger's own closure of the corpus command
  (:func:`glm_universal.signoff.rules.unit_closure`), which follows imports and
  adds the data, documents and Lean sources those modules name.  Nothing the
  check reads is outside it, and over-hashing is the safe direction: a file
  that moves without mattering costs one full check, while a file that matters
  can never move unnoticed.
* **Only a pass is ever stored.**  A failing check is never skipped: a session
  that has just been told what is stale must be able to run the gate again,
  see the same failure, and fix it.
* **It can be refused.**  ``--check --all`` ignores the record and runs the
  whole pass, which is also what the release does; the record is an
  optimisation, and nothing depends on it being there.

*Last altered 12 December 2026 (the hold widened: the owner halted every
standing check on 12 December 2026 -- the documents check, ``--refresh``,
``--write``, ``--remeasure``, the cache census, the pinned takes and the
sign-off gate -- because they cost the round and decided nothing about the work
the round was doing.  One hold covers all of them, one command releases it, and
a round that wants a check asks the owner first (:func:`refuse`, AGENTS.md §0).*

*Last altered 10 December 2026 (the owner's lock on the documents check: when
a session is working through ``source_material/ToDo/``, the full pass buys
nothing and costs the round -- the tree is being read, not finished -- so the
owner locked it, and ``--lock``/``--unlock`` hold and release it.  A locked
check says it is deferred; it never says the tree is current.  See
:data:`LOCK_PATH`.*)

*Last altered 31 October 2026 (repository check): the command's path is taken
from the package root, which moved to ``src/`` in the reorganisation; the
study manifests and their schema are part of the closure.*
"""

from __future__ import annotations

import json
import time
from pathlib import Path
from typing import Dict, Iterable, Optional

from .. import integrity
from ..signoff import rules

__all__ = ["GATE_PATH", "SCHEMA", "inputs_digest", "stored", "record",
           "unchanged_since_pass", "forget", "LOCK_PATH", "LOCK_SCHEMA",
           "locked", "lock", "unlock", "HELD", "refuse"]

#: Where the record lives: beside the sign-off ledger, in the overlay root.
GATE_PATH = rules.PROJECT_ROOT / ".glm_corpus_gate.json"

#: Bumped when what the digest covers changes; an older record is ignored
#: rather than trusted, because a digest means nothing without its rule.
SCHEMA = 1

#: Where the owner's hold on the standing checks lives: the same overlay root
#: as the record.  A hold is a decision, not a verdict -- it says the checks are
#: deferred, and nothing it prints says the tree is current.  Sec 0 of
#: ``AGENTS.md`` carries the decision that put it there (12 December 2026,
#: widened from the documents check of 10 December 2026).
LOCK_PATH = rules.PROJECT_ROOT / ".glm_corpus_gate_lock.json"

#: Bumped when the lock file's fields change.
LOCK_SCHEMA = 1

#: The standing checks the hold covers, named as a session types them.  The
#: corpus commands read this through :func:`refuse`; ``signoff`` asks the same
#: question before it runs a unit, and AGENTS.md §0 states the rule for every
#: other check (the cache census, the pinned takes, the evaluation).
HELD = (
    "corpus --check",
    "corpus --refresh",
    "corpus --write",
    "corpus --remeasure",
    "signoff --close",
    "signoff --release",
    "signoff --run-everything",
    "signoff --run-all",
    "signoff --run",
    "signoff --run-checks",
    "signoff --run-checks-all",
)

#: The documents check itself (fixed 31 October 2026: the package moved to
#: ``src/glm_universal`` in the reorganisation, so it is found from the
#: package root, not from the repository root).
_COMMAND = rules.PACKAGE_ROOT / "corpus" / "__main__.py"


def _closure() -> Iterable[Path]:
    """Every file the documents check can read.

    The ledger's closure of the command, plus every written document: the
    check walks the whole corpus, so it reads a document by its being there
    rather than by a module naming it (:func:`rules.written_documents`).
    """
    from ..constants import STUDIES_DIR, STUDY_SCHEMA_FILE
    # The study manifests and their schema are read by the manifest gate
    # (added 31 October 2026), so a hand edit to one re-opens the check.
    manifests = set(STUDIES_DIR.glob("*.yaml")) | {STUDY_SCHEMA_FILE}
    return tuple(sorted(set(rules.unit_closure(_COMMAND))
                        | set(rules.written_documents())
                        | manifests))


def inputs_digest() -> str:
    """SHA-256 over the closure of the documents check, path by path.

    The same canonical form the ledger uses for a unit: sorted paths relative
    to the repository, each followed by the digest of its bytes.
    """
    root = rules.REPOSITORY_ROOT
    present = [path for path in sorted(_closure()) if path.is_file()]
    return integrity.tree_digest(present, root=root)


def stored() -> Optional[Dict[str, object]]:
    """The recorded verdict, or ``None`` if there is none this schema."""
    if not GATE_PATH.exists():
        return None
    try:
        data = json.loads(GATE_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):                 # pragma: no cover - defensive
        return None
    if not isinstance(data, dict) or data.get("schema") != SCHEMA:
        return None
    return data


def unchanged_since_pass() -> Optional[Dict[str, object]]:
    """The stored record when it is a pass and nothing it read has moved.

    ``None`` means the check has to be run: there is no record, the record is
    of a failure, or something in the closure has changed.
    """
    data = stored()
    if data is None or data.get("verdict") != "current":
        return None
    if data.get("digest") != inputs_digest():
        return None
    return data


def record(holds: bool, digest: Optional[str] = None) -> Dict[str, object]:
    """Store the verdict of a check that has just been run."""
    data = {
        "schema": SCHEMA,
        "digest": digest if digest is not None else inputs_digest(),
        "verdict": "current" if holds else "stale",
        "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    GATE_PATH.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n",
                         encoding="utf-8")
    return data


def forget() -> None:
    """Drop the record, so the next check runs in full."""
    if GATE_PATH.exists():
        GATE_PATH.unlink()


def locked() -> Optional[Dict[str, object]]:
    """The owner's hold on the standing checks, or ``None`` when there is none.

    A lock file that cannot be read is still a lock: the safe direction is to
    defer the check and say why, never to run the pass as if the owner had
    said nothing.
    """
    if not LOCK_PATH.exists():
        return None
    try:
        data = json.loads(LOCK_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):          # pragma: no cover - a damaged lock
        return {"schema": None, "why": "the lock file cannot be read",
                "by": "unknown", "at": ""}
    if not isinstance(data, dict) or data.get("schema") != LOCK_SCHEMA:
        return {"schema": None,
                "why": "the lock file was written under another schema",
                "by": "unknown", "at": ""}
    return data


def refuse(what: str) -> Optional[int]:
    """Stop a held check: ``3`` and the reason, or ``None`` when there is no hold.

    Exit 3 is the tree's word for *deferred, and named* -- the same code
    ``corpus --check --develop`` returns for a deferral.  Nothing printed here
    says the tree is current, because a held check has compared nothing.
    """
    held = locked()
    if held is None:
        return None
    print(f"held: {held.get('why')}")
    print(f"  {what} is held by {held.get('by')} at {held.get('at')}: every "
          f"standing check is deferred, not passed")
    print("  the owner releases them; ask first, and run --unlock only on "
          "their words (AGENTS.md §0)")
    print("deferred")
    return 3


def lock(why: str, by: str = "the owner") -> Dict[str, object]:
    """Hold the standing checks: record why, by whose decision, and when."""
    data = {
        "schema": LOCK_SCHEMA,
        "why": str(why),
        "by": str(by),
        "at": time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime()),
    }
    LOCK_PATH.write_text(json.dumps(data, indent=1, sort_keys=True) + "\n",
                         encoding="utf-8")
    return data


def unlock() -> bool:
    """Release the lock; ``True`` when there was one to release."""
    if LOCK_PATH.exists():
        LOCK_PATH.unlink()
        return True
    return False
