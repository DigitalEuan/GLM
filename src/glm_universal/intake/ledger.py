"""``glm_universal.intake.ledger`` -- the intake ledger and the folders it describes.

*Created 31 October 2026 (repository check; directive D22).*
*Last altered 5 December 2026 (the adopt round): the header says an item
already filed in ``ToDo/`` with no record is adopted -- a record at
``received``, nothing moved -- by ``intake adopt``, so the ledger is never
reconciled with the folders by hand.
*Last altered 13 December 2026 (the `hidden_memory` round): the field guide says how ``glm_gain`` is written -- ``intake gain <id> --gives ... --reaches ... --shows ...``.*
*Last altered 5 December 2026 (Phase 194): the field ``glm_use`` -- the command that reaches an absorbed item through the GLM, the day it was run and what the run showed, required of a promotion to ``absorbed``; and the field ``lean_deferred`` -- the owner's decision that an item's named Lean files are checked at the end of the line, before the result is trusted out in the world, so a toolchain the session does not have cannot stop the machine being developed.*
*Last altered 5 December 2026 (the intake round): the field ``lean_not_owed`` -- an item that owes no Lean file at all, recorded against the closed study whose Lean obligations section says none, so the two Lean stages are not unpassable for it.*

*Last altered 31 October 2026: the stage ``lean_written`` (the static check)
split from ``lean_verified`` (a passing build record), the field
``lean_build``, and the part status ``staged``; the fields ``acceptance``
and ``legacy_absorption``, and the header's account of test fingerprints and
of the test runner where pytest is absent; then the part status
``provisional`` and the register of provisional wheel families
(:attr:`Layout.provisional`, :func:`load_provisional`,
:func:`save_provisional`), for the owner's decision of the same day to keep
the new wheels installed, marked provisional, until the Lean build confirms
them.*
*Last altered 1 November 2026 (Phase 186): absorption ahead of the build -- the
field ``ahead_of_build`` (:data:`AHEAD_FIELD`) and the register state
:data:`AHEAD_STATE` -- for the owner's decision of that day: "Absorb the ones
that measurably help now, based on your measurements and standalone Lean
check; record that my own rebuild_lean.sh run still has to confirm them".*
*Last altered 16 November 2026 (Phase 191): the field ``lean_owed``
(:data:`LEAN_OWED_FIELD`) -- the owner's decision to carry an item past
``lean_verified`` on its written and statically checked Lean files when the
build cannot be run for a while, so that the stages after it are not blocked
by a toolchain the session does not have; ``confirm-build`` ends it.**

Everything the owner supplies arrives in ``source_material/``.  An item -- a
folder or a loose file -- is filed under ``source_material/ToDo/`` while its
intake is open and under ``source_material/done/`` once it is finished:
absorbed into the GLM through every gate, or closed with a recorded reason.
The ledger ``source_material/INTAKE.yaml`` holds one record per item.  This
module reads and writes it, and names the folders (every path comes from
:mod:`glm_universal.constants`, directive D21; a :class:`Layout` can be
re-rooted so the tests run on a scratch tree).

**The stages.**  An item moves along one line, and a stage is only reached
with its evidence (checked by :mod:`glm_universal.intake.gates`):

=================  ==========================================================
``received``       the item is in ``ToDo/`` and has a record
``triaged``        its kind and what it claims or offers are written down,
                   and what it would give the GLM -- ``glm_gain``: the
                   capability, where the machine would reach it, and what
                   would show it (added 10 December 2026)
``study_drafted``  a study pair ``studies/<ID>_STUDY.md`` + ``.yaml`` exists
``tested``         named tests exist, and their dated results are recorded
``lean_written``   named Lean files are in the build tree, imported by the
                   axiom audit, and the static check passes (no build yet)
``lean_verified``  a passing build record (``scripts/rebuild_lean.sh``) in
                   which each named Lean file and every file it imports is
                   byte for byte the current file
``measured``       a study records a deciding figure for the help it gives
``absorbed``       the modules it became exist, are tested, are reached by
                   the GLM, and ``glm_use`` records what the machine gained;
                   ``done/``
``closed``         finished without absorption, with a reason and evidence;
                   ``done/``
=================  ==========================================================

A record's ``stage`` is the stage of the item's *open* work.  Parts of an item
that were taken earlier are listed under ``parts`` (status ``absorbed`` or
``closed``) with where they went, so an item whose first parts are absorbed
but whose others are untouched stays in ``ToDo/`` at the stage of the rest.
A part may also be ``staged`` (its code waits in the item's ``staged/``
folder for the build record) or ``provisional`` (its code is installed in the
package ahead of the build record by an owner's decision, recorded in the
register :attr:`Layout.provisional`); both are open work and keep the item in
``ToDo/``.

**Absorbed ahead of the build.**  By an owner's decision an item that has
passed every gate but the build record -- tests current, Lean written and
statically checked, a closed study and an acceptance decision -- may be
absorbed now, on its measurements and a standalone Lean check: the record
keeps ``ahead_of_build`` (the decision, its date, the Lean files checked on
their own, how they were checked) in place of ``lean_build``, the item is
filed in ``done/``, and its entry in the register :attr:`Layout.provisional`
takes the state :data:`AHEAD_STATE`, so the answers that rest on it still say
that the owner's build has to confirm it.  ``confirm-build`` ends the state
when the build record verifies the item's Lean files.

**Lean carried as owed.**  Where the owner cannot run the build for a while
(the Lean toolchain and Mathlib are not in every session), an item whose Lean
files are written, in the build tree and imported by the axiom audit may be
carried past ``lean_verified`` on the owner's decision alone: the record keeps
``lean_owed`` (:data:`LEAN_OWED_FIELD`) -- the decision, its date and why the
build is owed -- in place of ``lean_build``.  The static check is then all the
evidence there is, so the item is marked wherever the intake is read and every
answer resting on its Lean says the build is owed; ``confirm-build`` replaces
``lean_owed`` with ``lean_build`` when ``scripts/rebuild_lean.sh`` passes.
This is a flag on the record, not a different stage: the item stands at
exactly the stage its other evidence reaches.

**The GLM-use gate (5 December 2026).**  An item is absorbed for what it lets
the machine do, so the record must say so in ``glm_use``: the command that
reaches the item through the GLM, the day it was run, what the run showed, and
that it ended in a pass.  ``intake use <id> --command ... --shows ...`` *runs*
the command against the repository and records its result, so the entry is an
outcome and not a claim.  A promotion to ``absorbed`` requires it; a record
absorbed before the gate existed is named by ``check`` as a note, not an
error, because its absorption cannot be re-measured after the fact.

**Lean as the final check (5 December 2026).**  The Lean build is the last
check before a result is trusted out in the world, not a toll gate on the way
there, and a toolchain that is not in the session must not stop the machine
being developed.  ``lean_deferred`` records the owner's decision that an
item's named Lean files are checked at the end of the line -- the decision,
the day and why -- and the two Lean stages are then passed over while every
reading of the intake says the check is still outstanding.  ``lean_not_owed``
remains the record for an item whose work states no finite claim to prove.

Nothing here constructs a float or imports a digest.
"""
from __future__ import annotations

import datetime
import json
from dataclasses import dataclass, replace
from pathlib import Path
from typing import Any, Dict, List, Mapping, Optional, Sequence, Tuple

from .. import constants as C

__all__ = [
    "SCHEMA", "STAGES", "STAGE_NAMES", "TERMINAL", "KINDS", "PART_STATUSES",
    "FIELD_ORDER", "Layout", "today", "stage_key", "stage_index",
    "load", "save", "record_by_id", "item_location", "folder_items",
    "LedgerError", "UNFINISHED_PART_STATUSES", "PROVISIONAL_SCHEMA", "load_provisional",
    "save_provisional", "AHEAD_FIELD", "AHEAD_STATE", "LEAN_OWED_FIELD",
    "GLM_USE_FIELD", "LEAN_DEFERRED_FIELD", "GLM_GAIN_FIELD",
    "DISPOSITION_FIELD", "DISPOSITIONS",
]

#: The record that the absorbed work was put to the machine, not only to its
#: tests: ``{command, date, shows, status, output}``, written by ``intake use``
#: after it has run the command.  ``absorbed`` requires it.
#: (Added 5 December 2026, Phase 194.)
GLM_USE_FIELD = "glm_use"

#: The owner's decision that an item's named Lean files are checked at the end
#: of the line -- ``{decision, date, why}`` -- so the two Lean stages are passed
#: over while the check is outstanding.  (Added 5 December 2026, Phase 194.)
LEAN_DEFERRED_FIELD = "lean_deferred"

#: What the item would give the GLM, in three parts -- ``{gives, reaches,
#: shows}`` -- written at triage: the capability itself (*gives*), where the
#: machine would reach it (*reaches*: a tool, a query kind, a report, a check,
#: a table, a refusal reason), and the evidence that would show it (*shows*:
#: the measurement or the marks a study of it would carry).  Without it a
#: record says what the item is about and nothing about what the machine
#: would gain, so a passing test reads as progress when it is not.
#: (Added 10 December 2026, the intake-triage round; a promotion to *triaged*
#: or beyond requires it, and ``check`` names the records triaged before it.)
GLM_GAIN_FIELD = "glm_gain"

#: What the session decided about the item, after reading it -- ``{decision,
#: basis, date}``.  The owner's instruction of 10 December 2026: an item is
#: development material, so it is read and worked, and then it either helps --
#: and is absorbed -- or it is already covered or not helpful, and that is
#: noted.  ``helps`` (the capability is real and the item goes on to
#: absorption), ``covered`` (the tree already holds it), ``declined`` (it does
#: not help) and ``elsewhere`` (it is an active project of its own, worked
#: outside this intake).  ``basis`` says which study, module, measurement or
#: instruction the decision rests on; ``helps`` also needs ``glm_gain``.
DISPOSITION_FIELD = "disposition"

#: The decisions a disposition may record.
DISPOSITIONS: Tuple[str, ...] = ("helps", "covered", "declined", "elsewhere")

#: The ledger's schema tag.
SCHEMA = "glm-intake-ledger/v1"

#: The stages, in order.  ``closed`` is the other way out.
STAGES: Tuple[str, ...] = (
    "received", "triaged", "study_drafted", "tested", "lean_written",
    "lean_verified", "measured", "absorbed",
)
TERMINAL: Tuple[str, ...] = ("absorbed", "closed")

#: How each stage is written in prose and in the status table.
STAGE_NAMES: Dict[str, str] = {
    "received": "received",
    "triaged": "triaged",
    "study_drafted": "study drafted",
    "tested": "tested",
    "lean_written": "Lean written",
    "lean_verified": "Lean verified",
    "measured": "measured",
    "absorbed": "absorbed",
    "closed": "closed",
}

#: What an item can be.
KINDS: Tuple[str, ...] = ("full study", "code", "concept note", "data", "Lean", "plan")

#: The fate of a part of an item.  ``staged``: the part's code waits in the
#: item's ``staged/`` folder for the build record; absorption installs it and
#: the part becomes ``absorbed``.  ``provisional``: the part's code is already
#: installed in the package, ahead of the build record, by an owner's decision
#: recorded in the register of provisional families (:attr:`Layout.provisional`);
#: answers that rest on it say so, and absorption on a verifying build record
#: makes it ``absorbed`` and removes the register entry.
PART_STATUSES: Tuple[str, ...] = ("absorbed", "closed", "open", "provisional", "staged")

#: The part statuses that are still open work (none may stand in ``done/``).
UNFINISHED_PART_STATUSES: Tuple[str, ...] = ("open", "provisional", "staged")

#: The schema of the register of provisional families.
PROVISIONAL_SCHEMA = "glm-provisional-wheels/v1"

#: The record field of an item absorbed ahead of the build by an owner's
#: decision: ``{decision, date, standalone, check, confirm}`` (see the module
#: docstring).  It stands in for ``lean_build`` until ``confirm-build``.
AHEAD_FIELD = "ahead_of_build"

#: The ``state`` of a register entry whose item is absorbed ahead of the build
#: (an entry without ``state`` is ``provisional``).
AHEAD_STATE = "absorbed ahead of the build"

#: The record field of an item whose Lean files are written, in the build tree
#: and imported by the axiom audit, but not built: ``{decision, date, why}``,
#: the owner's decision and why the build is owed.  It stands in for
#: ``lean_build`` -- so the stages above ``lean_verified`` are reachable where
#: no toolchain is available -- and says in every check that the build is
#: still to come; ``confirm-build`` replaces it with ``lean_build``.
LEAN_OWED_FIELD = "lean_owed"

#: The record field of an item that owes no Lean file at all:
#: ``{study, why, date}``.  A supplied note that states no finite claim to
#: prove has nothing for the build to check, and without this the two Lean
#: stages of the ladder could never be passed -- so the record says so
#: explicitly, naming the closed study whose ``Lean obligations`` section says
#: none is owed.  It is refused wherever the item names Lean files, and the
#: Lean stages then pass as owed nothing.  (Added 5 December 2026, the intake
#: round: the dimension-ladder note, which is pure measurement.)
LEAN_NONE_FIELD = "lean_not_owed"

#: The fields of a record, in the order they are written.
FIELD_ORDER: Tuple[str, ...] = (
    "id", "path", "local_only", "kind", "offers", "glm_gain", "disposition",
    "stage", "studies", "tests", "libs",
    "test_results", "lean", "lean_check", "lean_build", "lean_owed",
    "lean_not_owed", "lean_deferred", "ahead_of_build",
    "lean_obligations",
    "measured", "glm_use",
    "acceptance", "legacy_absorption", "absorbed_into", "installed", "parts", "wheels", "closed_reason", "evidence",
    "last_action", "next_step",
)


class LedgerError(Exception):
    """The ledger cannot be read or an action on it is refused."""


@dataclass(frozen=True)
class Layout:
    """Where the intake pipeline looks.  :meth:`default` is the repository;
    :meth:`under` builds the same shape below another root (for tests)."""

    root: Path
    material: Path
    todo: Path
    done: Path
    ledger: Path
    studies: Path
    package: Path
    lean_source: Path
    lean_library: str
    lean_holding: Path
    lean_audit: Path
    lean_needed: Path
    lean_evidence: Path

    @classmethod
    def default(cls) -> "Layout":
        return cls(
            root=C.REPOSITORY_ROOT, material=C.SOURCE_MATERIAL_DIR,
            todo=C.SOURCE_TODO_DIR, done=C.SOURCE_DONE_DIR,
            ledger=C.INTAKE_LEDGER, studies=C.STUDIES_DIR,
            package=C.PACKAGE_ROOT, lean_source=C.LEAN_SOURCE_DIR,
            lean_library=C.LEAN_LIBRARY, lean_holding=C.LEAN_HOLDING_DIR,
            lean_audit=C.LEAN_AUDIT_FILE, lean_needed=C.LEAN_FILES_NEEDED,
            lean_evidence=C.LEAN_BUILD_EVIDENCE,
        )

    @classmethod
    def under(cls, root: Path) -> "Layout":
        """The repository's shape, re-rooted at ``root``: every path keeps its
        position relative to the repository root."""
        d = cls.default()
        r = Path(root)

        def move(p: Path) -> Path:
            return r / p.relative_to(d.root)

        return replace(
            d, root=r, material=move(d.material), todo=move(d.todo),
            done=move(d.done), ledger=move(d.ledger), studies=move(d.studies),
            package=move(d.package), lean_source=move(d.lean_source),
            lean_holding=move(d.lean_holding), lean_audit=move(d.lean_audit),
            lean_needed=move(d.lean_needed), lean_evidence=move(d.lean_evidence),
        )

    @property
    def lean_glm(self) -> Path:
        """``src/lean/RequestProject/GLM`` (or its re-rooted twin)."""
        return self.lean_source / self.lean_library / "GLM"

    @property
    def provisional(self) -> Path:
        """The register of wheel families installed provisionally,
        ``src/glm_universal/wheels/_data/provisional.json`` (or its re-rooted
        twin); :data:`glm_universal.wheels.PROVISIONAL_REGISTER` reads it."""
        return self.package / "wheels" / "_data" / "provisional.json"


def today(day: Optional[datetime.date] = None) -> str:
    """A date in the repository's form, ``31 October 2026`` (directive D17)."""
    d = day or datetime.date.today()
    return f"{d.day} {d.strftime('%B')} {d.year}"


def stage_key(text: str) -> str:
    """The canonical key of a stage written any reasonable way
    (``"Lean verified"``, ``"lean-verified"``, ``"LEAN_VERIFIED"``)."""
    key = text.strip().lower().replace("-", "_").replace(" ", "_")
    if key not in STAGES and key != "closed":
        raise LedgerError(f"unknown stage {text!r}; the stages are "
                          + ", ".join(STAGE_NAMES[s] for s in STAGES) + ", closed")
    return key


def stage_index(stage: str) -> int:
    """Position on the line (``closed`` is past every stage)."""
    return len(STAGES) if stage == "closed" else STAGES.index(stage)


def _yaml():
    try:
        import yaml  # PyYAML, as corpus/study_ledger.py uses it
    except ImportError as exc:  # pragma: no cover - environment
        raise LedgerError("PyYAML is needed to read the intake ledger") from exc
    return yaml


def load(layout: Optional[Layout] = None) -> Dict[str, Any]:
    """The ledger as a mapping (``schema``, ``created``, ``last_altered``,
    ``items``).  A missing ledger is an empty one."""
    lay = layout or Layout.default()
    if not lay.ledger.is_file():
        return {"schema": SCHEMA, "created": today(), "last_altered": today(), "items": []}
    data = _yaml().safe_load(lay.ledger.read_text(encoding="utf-8")) or {}
    if not isinstance(data, dict):
        raise LedgerError(f"{lay.ledger} is not a mapping")
    data.setdefault("items", [])
    if not isinstance(data["items"], list):
        raise LedgerError(f"{lay.ledger}: 'items' is not a list")
    return data


_HEADER = """\
# source_material/INTAKE.yaml -- the intake ledger (directive D22)
#
# Created 31 October 2026 (repository check).  One record per supplied item
# (a folder or a loose file directly under source_material/ToDo/ or
# source_material/done/).  Read and written by `python3 -m glm_universal.intake`;
# `python3 -m glm_universal.intake check` fails when this file and the folders
# disagree, or when a record claims a stage without its evidence.  An item that
# reached ToDo/ with no record here is given one at received by
# `python3 -m glm_universal.intake adopt` (nothing is moved or copied); the
# check's "filed but has no intake record" is fixed by that command, never by
# writing a record here by hand.
#
# Stages, in order: received -> triaged -> study_drafted -> tested ->
# lean_written -> lean_verified -> measured -> absorbed (filed in done/), or
# closed with a reason (filed in done/).  lean_written: the Lean files are in
# the build tree and the audit and the static check passes; lean_verified:
# the owner's build record scripts/logs/lean_build_evidence.json (written by
# scripts/rebuild_lean.sh after a passing build) matches those files and
# everything they import, and lean_build records which build that was.  `stage` is the stage of the item's open work;
# parts taken earlier are listed under `parts` with where they went.  A part's
# status is absorbed, closed, open, staged (its code waits in the item's
# staged/ folder for the build record) or provisional (its code is installed
# in the package ahead of the build record by the owner's decision, recorded
# in src/glm_universal/wheels/_data/provisional.json; answers resting on it say
# so; absorption on a verifying build record makes it absorbed and removes the
# register entry).  staged, provisional and open parts keep an item in ToDo/.
# glm_gain (added 13 December 2026) is {gives, reaches, shows} -- the
# capability, where the machine reaches it and what shows it -- written by
# `python3 -m glm_universal.intake gain <id> --gives ... --reaches ... --shows ...`;
# ahead_of_build (added 1 November 2026) marks an item absorbed ahead of the
# build by the owner's decision, on its measurements and a standalone Lean
# check -- {decision, date, standalone (the Lean files checked on their own),
# check (how), confirm} -- in place of lean_build; its register entry has the
# state "absorbed ahead of the build", and `python3 -m glm_universal.intake
# confirm-build <id>` replaces the field by lean_build once the build record
# of scripts/rebuild_lean.sh verifies the item's Lean files.
# lean_not_owed (added 5 December 2026) is {study, why, date}: an item that
# states no finite claim to prove owns no Lean file, and the two Lean stages of
# the ladder would otherwise be unpassable for it.  The study named must be a
# closed one whose Lean obligations section says none is owed; the field is
# refused where the item names Lean files.  Written by `python3 -m
# glm_universal.intake lean-none <id> --study ... --why ...`; the two Lean
# stages then pass as owed nothing.
#
# Field guide: tests are package-relative (`tests/test_x.py`, run with pytest,
# or where it is not installed with `python3 -m
# glm_universal.intake.fallback_tests`, which never passes a file in which no
# test ran), `item:<path> [args]` (a script inside the item, run
# with python3 in a scratch copy of the item; `item:` alone runs a single-file
# item), `call:<module>.<function>` (a study's recompute function, called in
# a fresh interpreter) or `staged:<path>` (a test run against the item's
# staged/ code in a scratch overlay of the package); test_results holds
# {test, result, detail, date, fingerprint} entries, newest last (a detail is
# written by the intake -- the exit code, what it means and, for a package
# test, the counts -- and never copies what the test printed): `tested`
# needs the last result of every named test to be `pass`, and a promotion
# accepts only a pass whose fingerprint is that of the code as it now stands
# (the package, the item and its staged files), running any other again;
# lean names are relative to src/lean/RequestProject/GLM; absorbed_into names
# modules relative to src/glm_universal (`reasoning/pcgs`); measured starts
# with the id of the closed, finished study whose deciding figure records the
# measurement; acceptance is the decision against that study's declared
# criterion -- {study, criterion, result (both quoted from the study), marks
# (met marks that carry the help), decision: accept, date} -- written by
# `python3 -m glm_universal.intake accept` and required by every promotion to
# measured or beyond; legacy_absorption marks a record absorbed by an earlier
# round, before acceptance decisions were recorded (done/ and absorbed only;
# no promotion accepts it); local_only marks a file kept on the owner's
#  machine and out of version control (*.zip, *.pdf).
#
#  9 December 2026 (the wobble round): an item studied on another machine is
#  usually runnable here once its absolute paths are made portable.  An
#  `item:` reference therefore resolves to the longest prefix of its words that
#  the item holds (a script in a folder with a space can be named), and a
#  scratch copy has every quoted absolute path in its `.py` files pointed at the
#  copy, the run folder or a module of `intake/compat/`.  `libs` names the
#  third-party packages a test needs (`numpy`): they are installed below
#  /tmp/glm-intake-libs, copied into the run folder and never into the
#  repository, so the package stays stdlib and PyYAML.
"""


def _ordered(rec: Mapping[str, Any]) -> Dict[str, Any]:
    out: Dict[str, Any] = {}
    for k in FIELD_ORDER:
        if k in rec and rec[k] not in (None, [], ""):
            out[k] = rec[k]
    for k in rec:  # unknown fields are kept, after the known ones
        if k not in out and k not in FIELD_ORDER:
            out[k] = rec[k]
    return out


def anchor_problems(text: str) -> Tuple[int, int]:
    """How many YAML aliases and anchors a text carries, read from its events.

    A YAML anchor makes two fields one object: PyYAML writes one when the same
    list or dict sits in two places, and on the next load a write to one field
    edits the other.  The ledger was in that state on 9 December 2026 (42
    markers), so :func:`save` now refuses to write such a file.
    """
    yaml = _yaml()
    aliases = anchors = 0
    for event in yaml.parse(text):
        if isinstance(event, yaml.events.AliasEvent):
            aliases += 1
        elif getattr(event, "anchor", None):
            anchors += 1
    return aliases, anchors


def save(data: Mapping[str, Any], layout: Optional[Layout] = None,
         day: Optional[datetime.date] = None) -> Path:
    """Write the ledger (header, then the mapping with each record's fields in
    :data:`FIELD_ORDER`), stamping ``last_altered``.

    Refused, with nothing written, when the text would carry a YAML anchor or
    alias: that means two fields share one object, and the next write to either
    would silently edit the other.  Callers rebuild the shared list first.
    """
    lay = layout or Layout.default()
    body = {
        "schema": SCHEMA,
        "created": data.get("created") or today(day),
        "last_altered": today(day),
        "items": [_ordered(r) for r in data.get("items", [])],
    }
    text = _HEADER + "\n" + _yaml().safe_dump(
        body, sort_keys=False, allow_unicode=True, width=96, default_flow_style=False)
    aliases, anchors = anchor_problems(text)
    if aliases or anchors:
        raise LedgerError(
            f"the ledger would carry {aliases} alias(es) and {anchors} anchor(s): two fields share "
            "one object, so a write to one would edit the other. Rebuild the shared list or dict "
            "as a fresh object before saving (a deep copy does not break the sharing; a rebuild "
            "does). Nothing was written.")
    lay.ledger.parent.mkdir(parents=True, exist_ok=True)
    lay.ledger.write_text(text, encoding="utf-8")
    return lay.ledger


_PROVISIONAL_ABOUT = (
    "Wheel families installed in src/glm_universal/wheels/ ahead of their Lean build, by "
    "the owner's decision of 31 October 2026 ('keep them in the wheels folder now, clearly "
    "marked provisional until my Lean build log confirms them'). Each entry is an intake "
    "item of source_material/INTAKE.yaml whose parts are recorded 'provisional'. Answers "
    "that rest on these wheels say so (glm_universal.wheels.provisional_status). Written "
    "by the intake: `python3 -m glm_universal.intake advance <item> absorbed` (or "
    "`absorb-staged <item>`) removes an item's entry once the build record of "
    "scripts/rebuild_lean.sh verifies its Lean files; `python3 -m glm_universal.intake "
    "check` requires this file and the ledger to agree. Created 31 October 2026 "
    "(repository check). Since 1 November 2026 an entry may also have the state 'absorbed "
    "ahead of the build': the owner's decision of that day ('Absorb the ones that measurably "
    "help now, based on your measurements and standalone Lean check; record that my own "
    "rebuild_lean.sh run still has to confirm them') absorbed the item on its measurements "
    "and a standalone Lean check; answers resting on it say that the owner's build still has "
    "to confirm it, and `python3 -m glm_universal.intake confirm-build <item>` removes the "
    "entry once the build record verifies the item's Lean files.")


def load_provisional(layout: Optional[Layout] = None) -> Dict[str, Dict[str, Any]]:
    """The register of provisional families, by intake item id (empty when
    the register is absent).  Raises :class:`LedgerError` when it is not
    readable JSON of the right shape."""
    lay = layout or Layout.default()
    if not lay.provisional.is_file():
        return {}
    try:
        data = json.loads(lay.provisional.read_text(encoding="utf-8"))
    except ValueError as exc:
        raise LedgerError(f"{lay.provisional} is not JSON: {exc}") from exc
    items = data.get("items") if isinstance(data, dict) else None
    if not isinstance(items, dict) or not all(isinstance(v, dict) for v in items.values()):
        raise LedgerError(f"{lay.provisional}: 'items' is not a mapping of records")
    return {str(k): dict(v) for k, v in items.items()}


def save_provisional(items: Mapping[str, Mapping[str, Any]],
                     layout: Optional[Layout] = None) -> Path:
    """Write the register of provisional families (sorted keys, one space
    indent, as every stored JSON of the package)."""
    lay = layout or Layout.default()
    body = {"about": _PROVISIONAL_ABOUT, "schema": PROVISIONAL_SCHEMA,
            "items": {k: dict(v) for k, v in items.items()}}
    lay.provisional.parent.mkdir(parents=True, exist_ok=True)
    lay.provisional.write_text(json.dumps(body, indent=1, sort_keys=True, ensure_ascii=False)
                               + "\n", encoding="utf-8")
    return lay.provisional


def record_by_id(data: Mapping[str, Any], item_id: str) -> Dict[str, Any]:
    for rec in data.get("items", []):
        if rec.get("id") == item_id:
            return rec
    raise LedgerError(f"no intake record has id {item_id!r}")


def item_location(path: str, layout: Optional[Layout] = None) -> Path:
    """The file-system path of a record's ``path`` (``ToDo/x`` or ``done/x``)."""
    lay = layout or Layout.default()
    return lay.material / path


#: Files of the two folders that are not items.
NOT_ITEMS = frozenset({"README.md", "__pycache__", ".DS_Store"})


def folder_items(layout: Optional[Layout] = None) -> Dict[str, Path]:
    """Every item filed in ``ToDo/`` and ``done/``: ``{"ToDo/x": path, ...}``."""
    lay = layout or Layout.default()
    out: Dict[str, Path] = {}
    for folder, name in ((lay.todo, "ToDo"), (lay.done, "done")):
        if not folder.is_dir():
            continue
        for p in sorted(folder.iterdir()):
            if p.name in NOT_ITEMS or p.name.startswith("."):
                continue
            out[f"{name}/{p.name}"] = p
    return out


def loose_items(layout: Optional[Layout] = None) -> List[Path]:
    """Anything directly under ``source_material/`` that is neither a filing
    folder, the ledger nor the README: material not yet registered."""
    lay = layout or Layout.default()
    allowed = {lay.todo.name, lay.done.name, lay.ledger.name, "README.md", "__pycache__"}
    if not lay.material.is_dir():
        return []
    return [p for p in sorted(lay.material.iterdir())
            if p.name not in allowed and not p.name.startswith(".")]


def as_list(value: Any) -> List[Any]:
    """A record field read as a list (a lone string becomes one element)."""
    if value is None or value == "":
        return []
    if isinstance(value, (list, tuple)):
        return list(value)
    return [value]


def iter_records(data: Mapping[str, Any]) -> Sequence[Dict[str, Any]]:
    return list(data.get("items", []))
