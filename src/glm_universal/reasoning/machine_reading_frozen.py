"""``glm_universal.reasoning.machine_reading_frozen`` -- the frozen path of the
machine-reading round's first step, taken before any code changed.

The step is the membership file: ``@<set>.<row>=member;``, a line kind the
machine can read so the typed planner can be told which rows belong to a
declared set (``FOLD_MACHINE_STUDY.md`` §7.4, ``TOOL_MACHINE_STUDY.md`` §7.4).
A new line kind in the machine's register grammar can move any answer that
goes through the machine, and the planner's own reading of a set's rows, so the
round records what those paths answer **now** and asks the same questions
again afterwards (D4, D13: the baseline is declared in
``studies/MACHINE_READING_STUDY.md`` §4 before it is taken).

What is frozen
--------------
* **evaluation** -- every case of the end-to-end evaluation asked through
  ``GLM.py``, its status (answered or refused) and its whole answer text: 243
  cases on 6 December 2026.
* **plans** -- :func:`glm_universal.reasoning.typed_plans.plans_report` over
  its six sets, kept as the JSON-able summary it returns: what the bare
  grammar and the planner answer, and what the planner gains, by faculty.
* **sets** -- the exact question lists of the six sets, so that a set's rows
  cannot change without this file saying so.

Recording
---------
``python3 -m glm_universal.reasoning.machine_reading_frozen --write
--parts sets,plans`` writes those parts; ``--parts evaluation`` writes the
evaluation part (a few minutes, run on this machine's own job count).  A part
that is not named is kept from the file already stored, so the two commands
build one baseline.  :func:`state` follows the other frozen modules: the
record is ``current`` while the digest of its sources is the one it was taken
under and the stores it read still hold the bytes they held.

Exactness
---------
Strings, booleans and ints only; the answers are the CLI's own text.

*Last altered 9 December 2026 (the settling round: the two evidence censuses
are records of the same answers, made after this one, and are excluded from
the store digest by name -- counting them made a cycle in which neither side
could be current, observed in both directions on 8 December 2026).*

*Last altered 7 December 2026 (the review: the store digest is taken from
``integrity.file_digest``, so the module no longer opens a second `hashlib`
entry point for itself, D21).

*Created 6 December 2026 (the machine-reading round, item 2 of `WORK.yaml`,
before any code of the membership file was written).*
"""

from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Dict, Iterable, List, Optional, Sequence, Tuple

from .. import integrity

#: The command that re-takes this baseline.  It is a module CLI rather than a
#: ``tools`` sub-command because it takes one part at a time (``--parts``) and
#: the evaluation part is minutes on this machine's own job count; the cache
#: census reads this name, so a stale baseline is still found by one command
#: (``corpus --check``) instead of by whatever reads it first.
RETAKE = ("PYTHONPATH=src python3 -m glm_universal.reasoning."
          "machine_reading_frozen --write --parts sets,plans")

__all__ = [
    "BASELINE_PATH", "PARTS", "DECLARED_CAUSES", "RETAKE", "measure",
    "write_baseline", "store_digest",
    "baseline", "compare", "module_digest", "state", "current",
]

_HERE = Path(__file__).resolve().parent
BASELINE_PATH: Path = _HERE / "_data" / "machine_reading_baseline.json"

#: The parts a baseline is made of, in the order they are reported.
PARTS: Tuple[str, ...] = ("sets", "plans", "evaluation")

#: Why a frozen answer may move once the membership file is in, declared
#: before the change: one entry per case the round expects to touch, added
#: when the change is made and named here rather than left undeclared.
DECLARED_CAUSES: Dict[str, str] = {
    # The round announced `report dynamics` (REPORT_SUBJECTS 67 -> 68) on
    # 6 December 2026.  Every report answer that enumerates the subjects moved
    # with it, and `report-language` was re-pinned to "7 of 31 answerable query
    # kinds" in the same edit.
    "report-anonymous":
        "the round added the `dynamics` report subject (67 -> 68 subjects)",
    "report-denotations":
        "the round added the `dynamics` report subject (67 -> 68 subjects)",
    "report-language":
        "the `dynamics` subject was added and the answer re-pinned to 7 of 31 "
        "answerable query kinds",
    "report-measure":
        "the round added the `dynamics` report subject (67 -> 68 subjects)",
    "report-query-escalation":
        "the round added the `dynamics` report subject (67 -> 68 subjects)",
    "report-relay":
        "the round added the `dynamics` report subject (67 -> 68 subjects)",
    # The corpus cache cannot be refreshed on this host: `corpus --write` runs
    # past the command cap, and `test_corpus` records the address book as
    # `stale` for the same reason.  These three read that cache.
    "corpus-address":
        "the corpus cache was last written before this round and cannot be "
        "refreshed here (`corpus --write` exceeds the run cap)",
    "corpus-continue":
        "the corpus cache was last written before this round and cannot be "
        "refreshed here (`corpus --write` exceeds the run cap)",
    "corpus-unmentioned":
        "the corpus cache was last written before this round and cannot be "
        "refreshed here (`corpus --write` exceeds the run cap)",
}

#: The sources the record is taken under.  The baseline file itself is not
#: one of them: a digest that covers the record it is stored in cannot be
#: reproduced, since storing it changes it.
_SOURCES: Tuple[str, ...] = (
    "reasoning/machine_reading_frozen.py",
    "reasoning/typed_plans.py",
    "reasoning/batch_machine.py",
    "reasoning/tool_machine.py",
    "runtime/semantic_plan.py",
    "runtime/session.py",
    "runtime/parser.py",
    "evaluation/cases.py",
    "evaluation/heldout.py",
)


# -- the three parts ------------------------------------------------------

def _sets() -> Dict[str, List[str]]:
    """The six sets' questions, verbatim."""
    from . import typed_plans as tp
    return {name: [item.question for item in items]
            for name, items in tp.sets().items()}


def _plans() -> Dict[str, object]:
    """The planner's report over its six sets, as the JSON it returns."""
    from . import typed_plans as tp
    return json.loads(json.dumps(tp.plans_report(), default=str))


def _evaluation(cases=None) -> List[Dict[str, object]]:
    """Evaluation cases asked through the CLI: id, kind, status and answer.

    ``cases`` selects a slice of the set; the whole set takes about five
    minutes on this machine's job count, so the record is taken in slices and
    merged by id (:func:`write_baseline`) rather than in one command.
    """
    from ..evaluation.cases import CASES
    from ..evaluation.harness import default_jobs, run_all
    selected = list(CASES) if cases is None else list(cases)
    results = run_all(selected, jobs=default_jobs(), timeout=300)
    return [{"id": r.id, "kind": r.kind, "outcome": r.outcome,
             "answer": r.answer} for r in results]


_BUILDERS = {"sets": _sets, "plans": _plans, "evaluation": _evaluation}


# -- recording ------------------------------------------------------------

#: Every per-study store, by pattern, not by a hand-kept list (D21).  The
#: narrower scope was tried and refused, and the reason is a property of this
#: harness: each of the 245 cases is asked by starting ``GLM.py`` in a **fresh
#: interpreter** (``evaluation/harness.py``), so the recording process never
#: sees the reads and a recorded set would be empty -- the record would come out
#: ``current`` with no stores in it, which is the silent failure this pin exists
#: to stop.  The wider scope's cost is a false ``stale``: re-taking a store no
#: frozen answer reads stops a pass that would have run on an unchanged tree.
#: That failure is loud, names the store, and costs one re-take; the narrow
#: scope's failure is a pass reported as parity over a store that moved (D16:
#: refuse where the doubt is, and make the refusal visible).  What a store read
#: for the first time later does is change the answers' text, which the same
#: digest and the 245 rows then show.  The baseline itself is excluded: a
#: digest that covered the record it is stored in could never be reproduced.
_STORE_PATTERN: str = "*/_data/*.json"

#: Stores that are records of the same answers, made *after* this baseline and
#: not read by any answer: the two evidence censuses record every evaluation
#: answer as this record does.  Counting them made a cycle, observed in both
#: directions on 8 December 2026: re-taking either census made this record
#: stale, and re-taking this record made both censuses stale, so neither side
#: could ever be current and `corpus --check` could never pass.  They are
#: excluded by name, not by narrowing the pattern above; the censuses still
#: digest this baseline, which is the direction the dependence runs.
_ANSWER_RECORDS: Tuple[str, ...] = (
    "reasoning/_data/evidence_model_study.json",
    "reasoning/_data/evidence_in_use_study.json",
)


def store_digest(root: Optional[Path] = None) -> Dict[str, str]:
    """Every per-study store the tree holds now, its digest, by path."""
    base = (Path(root) if root is not None
            else Path(__file__).resolve().parent.parent)
    mine = Path(BASELINE_PATH).resolve()
    out: Dict[str, str] = {}
    for path in sorted(base.glob(_STORE_PATTERN)):
        try:
            if not path.is_file() or path.resolve() == mine:
                continue
            rel = path.relative_to(base).as_posix()
        except OSError:
            continue
        if rel in _ANSWER_RECORDS:
            continue
        out[rel] = integrity.file_digest(path)
    return out


def module_digest() -> str:
    root = Path(__file__).resolve().parent.parent
    paths = [root / name for name in sorted(set(_SOURCES))]
    return integrity.tree_digest([*[p for p in paths if p.exists()],
                                  *(root / name for name in store_digest())],
                                 root)


def measure(parts: Iterable[str] = PARTS) -> Dict[str, object]:
    """Take the named parts, without the digest (see :func:`write_baseline`)."""
    out: Dict[str, object] = {}
    for part in parts:
        if part not in _BUILDERS:
            raise ValueError(f"{part!r} is not a part; the three are "
                             f"{', '.join(PARTS)}")
        out[part] = _BUILDERS[part]()
    return out


def _stored() -> Dict[str, object]:
    if not BASELINE_PATH.exists():
        return {}
    return json.loads(BASELINE_PATH.read_text(encoding="utf-8"))


def write_baseline(parts: Sequence[str] = PARTS, cases=None) -> Path:
    """Write the named parts, keeping every other part already stored.

    The file is written once before the digest is taken and once after, so the
    digest covers the baseline as stored and a later re-take under unchanged
    sources reproduces it rather than reporting the record stale on arrival.
    """
    merge = dict(_stored())
    merge.pop("source_digest", None)
    merge.pop("parts", None)
    named = [p for p in parts if p != "evaluation"]
    merge.update(measure(named))
    if "evaluation" in parts:
        old = {str(row["id"]): row for row in merge.get("evaluation") or []}
        for row in _evaluation(cases):
            old[str(row["id"])] = row
        merge["evaluation"] = [old[key] for key in sorted(old)]
    merge["parts"] = sorted(k for k in merge if k in PARTS)
    merge["source_digest"] = module_digest()
    BASELINE_PATH.parent.mkdir(parents=True, exist_ok=True)
    BASELINE_PATH.write_text(
        json.dumps(merge, indent=1, sort_keys=True, ensure_ascii=False) + "\n",
        encoding="utf-8")
    global _baseline
    _baseline = None
    return BASELINE_PATH


_baseline: Optional[Dict[str, object]] = None


def baseline(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _baseline
    if _baseline is not None and not refresh:
        return _baseline
    stored = _stored()
    _baseline = stored or None
    return _baseline


def state() -> Dict[str, object]:
    stored = baseline()
    live = module_digest()
    if not stored:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    fresh = stored.get("source_digest") == live
    return {"present": True, "fresh": fresh,
            "verdict": "current" if fresh else "stale",
            "live_digest": live, "stored_digest": stored.get("source_digest"),
            "parts": list(stored.get("parts") or []),
            "stores": len(store_digest())}


def current() -> Optional[Dict[str, object]]:
    return baseline() if state()["fresh"] else None


# -- the comparison -------------------------------------------------------

def compare(parts: Sequence[str] = PARTS) -> Dict[str, object]:
    """Ask the frozen questions again and say what moved, and why.

    Only the evaluation part moves answer by answer: the sets are question
    lists (a changed list is a changed set, reported as such) and the planner's
    report moves as a whole.  A moved text with no entry in
    :data:`DECLARED_CAUSES` is ``undeclared``, which is the failure this
    baseline exists to make visible.
    """
    stored = _stored()
    if not stored:
        return {"present": False, "cases": 0, "same_text": 0,
                "moved": [], "undeclared": [], "status_changed": [],
                "state": state()}
    #  The precondition, checked rather than assumed (D4): a parity statement
    #  holds only for a tree that still matches the digest the answers were
    #  frozen under.  A pass that runs while the tree or the measurement store
    #  is being rewritten says `stale` here, and its movement counts are not a
    #  parity statement -- two such passes disagreed once, and this is what
    #  makes that visible instead of mysterious.
    out: Dict[str, object] = {"present": True, "state": state()}
    if "sets" in parts:
        before = stored.get("sets") or {}
        now = _sets()
        out["sets"] = {"same": sum(1 for name in before
                                   if before[name] == now.get(name)),
                       "changed": [name for name in before
                                   if before[name] != now.get(name)],
                       "count": len(before)}
    if "plans" in parts:
        before = stored.get("plans") or {}
        now = _plans()
        out["plans"] = {"same": before == now,
                        "keys_moved": sorted(k for k in set(before) | set(now)
                                             if before.get(k) != now.get(k))}
    if "evaluation" in parts:
        before = {str(row["id"]): row for row in stored.get("evaluation") or []}
        now = {str(row["id"]): row for row in _evaluation()}
        rows, moved = [], []
        for cid, old in before.items():
            new = now.get(cid)
            if new is None:
                rows.append({"id": cid, "present": False})
                continue
            same = new["answer"] == old["answer"]
            if not same:
                moved.append({"id": cid,
                              "cause": DECLARED_CAUSES.get(cid, "undeclared")})
            rows.append({"id": cid, "present": True, "same_text": same,
                         "same_status": new["outcome"] == old["outcome"]})
        out.update({
            "cases": len(rows),
            "same_text": sum(1 for r in rows
                             if r["present"] and r["same_text"]),
            "moved": moved,
            "undeclared": [m["id"] for m in moved
                           if m["cause"] == "undeclared"],
            "status_changed": [r["id"] for r in rows
                               if r["present"] and not r["same_status"]],
            "new_cases": sorted(set(now) - set(before)),
        })
    return out


def main(argv: Optional[Sequence[str]] = None) -> int:
    parser = argparse.ArgumentParser(
        description="the frozen path of the machine-reading round's first step")
    parser.add_argument("--write", action="store_true",
                        help="take the named parts and store them")
    parser.add_argument("--parts", default=",".join(PARTS),
                        help=f"comma-separated parts of {', '.join(PARTS)}")
    parser.add_argument("--compare", action="store_true",
                        help="ask the frozen questions again and report")
    parser.add_argument("--slice", default="",
                        help="a:b -- take only cases a to b of the evaluation "
                             "(the whole set does not fit one command)")
    parser.add_argument("--only", default="",
                        help="comma-separated case ids to re-take on their own")
    args = parser.parse_args(argv)
    parts = tuple(p.strip() for p in args.parts.split(",") if p.strip())
    cases = None
    if args.slice or args.only:
        from ..evaluation.cases import CASES
        cases = list(CASES)
        if args.slice:
            start, _, stop = args.slice.partition(":")
            cases = cases[int(start or 0):int(stop or len(cases))]
        if args.only:
            wanted = {name.strip() for name in args.only.split(",") if name.strip()}
            cases = [c for c in cases if c.id in wanted]
    if args.write:
        path = write_baseline(parts, cases)
        taken = baseline(refresh=True) or {}
        counts = {name: len(taken.get(name) or []) for name in parts}
        print(f"wrote {path}")
        print("taken:", ", ".join(f"{k} {v}" for k, v in counts.items()))
        print("state:", state()["verdict"])
        return 0
    if args.compare:
        report = compare(parts)
        print("compared:", json.dumps(report, indent=1, sort_keys=True))
        return 0
    print("state:", json.dumps(state(), indent=1, sort_keys=True))
    return 0


if __name__ == "__main__":                             # pragma: no cover - CLI
    raise SystemExit(main())
