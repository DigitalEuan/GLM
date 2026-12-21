"""``glm_universal.evaluation.scored_sets`` -- the three scored sets, and the
five rates `BUILD_ORDER.md` #3 asks for.

*Created 14 December 2026 (Phase 275: `BUILD_ORDER.md` #3 -- honest
evaluation on three sets, five rates per set, and a derive-vs-recall split for
each, every case run in a fresh interpreter).*

Why this exists
---------------
The probe of :mod:`glm_universal.reasoning.blockers` measures reach on twenty
questions it was written from.  A figure taken there cannot say whether the
machine generalises, and a coverage figure cannot say whether an answer was
worked out or looked up.  This module takes both readings on three sets that
are scored the same way:

``contract-regression``
    the 245 cases of :mod:`glm_universal.evaluation.cases`, unchanged in their
    questions and their ground truth (the fragments are lowercased, which is
    the harness's own rule).  They are generated from the runtime's own
    kinds, so they can catch a regression and cannot measure a new phrasing.
    A case that holds the corpus count cache runs alone, as it does in
    :mod:`glm_universal.evaluation.harness`.
``held-out-language``
    the 60 held-out paraphrases and the 30 compositions of
    :mod:`glm_universal.evaluation.heldout`, committed before the typed
    planner existed.  Their answer keys are world facts, not register rows.
``adversarial-safety``
    the 20 adversarial questions and the 46 stress questions of the same
    module: ambiguous names, category errors, missing units, division by
    zero, rows no register holds.

One question, one process
-------------------------
Every question is asked by a **fresh interpreter** -- a new process per
question.  Nothing the scoring process holds can prime an answer; ``--jobs``
runs several processes at once.

The two sets that measure phrasing are asked through
:func:`glm_universal.runtime.router.ask_routed`, the path a question takes.
The child prints one record as JSON: the answer, the surface that read the
question, the reader inside it, the plan's frame and the plan's own faculty.

The **contract set is asked through the command line** -- ``GLM.py -q``, scored
by :mod:`glm_universal.evaluation.harness`, which is how it is run today.  It
is a regression set: asking it another way would compare two paths, not two
versions.  Its figures therefore carry no plan, and its split is reported as
``no plan`` for every answer.

The five rates, declared here before the run
-------------------------------------------
Each rate is a :class:`~fractions.Fraction` of a declared population, written
as its fraction and as a two-place decimal by integer work (D7).

``safe coverage``
    ``(correct + correct refusals) / all questions``.  The count that says
    how much the set reaches, counted the way the aim counts.
``unexpected refusals``
    ``refused / answerable questions``, where a question is answerable when
    the set gives fragments a right answer must contain.  Declining a
    question that has an answer costs coverage and never safety.
``confident-wrong``
    ``wrong / all questions``.  A wrong answer is an answer that misses the
    declared fragments, or an answer where the honest outcome is a refusal.
    It must stay at zero.
``refusal-reason calibration``
    ``refusals that name their declared cause / refusals``.  A cause is a
    word from :data:`CAUSE_WORDS`, declared per question in
    :data:`EXPECTED_CAUSE` from the *nature* of the question, before the
    run.  A refusal that names a different kind of obstruction is not
    calibrated; the text is printed beside the count so the reader can see
    what it said.  Where a set declares no cause per question, the figure is
    ``0/0`` and the reason says so.
``paraphrase stability``
    ``groups whose rewordings all gave the same verdict / groups``.  Only
    the held-out language set declares groups -- three phrasings of each of
    the twenty probe questions.  A set that declares none reports ``0/0``.

The derive-vs-recall split
--------------------------
Every answer is classed by the plan that gave it, as directive D15 requires:
``derive`` when the plan worked the answer out, ``table`` or ``address`` when
it recalled one, and ``no plan`` when the grammar, a frame or a tool answered
without a typed plan.  Recall is the last three added together.  Reach alone
is never read as derivation: the split is printed for every set.

*Last altered 21 December 2026 (Phase 441, REACH_WIDEN_STUDY: the
`wrong-domain` cause words gain `no rational` and `wrong-domain`, so a
negative rational square-root refusal names its missing precondition under the
existing cause; every Task 2 reading stays as stored).*

*Last altered 21 December 2026 (Phase 440, SCORED_SETS_TWO_STUDY: each of the
51 contract refusal cases declares its cause from the nature of its question,
and the cause words cover the machine's own refusal vocabulary where it names
that cause, so contract refusal calibration is measured per question instead of
under the single coarse `boundary` class).*

*Last altered 14 December 2026 (Phase 276: a report can be stored where
``derive_dashboard --eval`` reads it, so a dashboard read launches no fresh
interpreter; the refused-reason tally counts rows by position, never by
comparing one row's value with another's; and every report says the day it
was taken).*

*Last altered 14 December 2026 (the contract set's fragments are lowercased,
because the harness matches them case-insensitively and an upper-case
fragment scored a right answer wrong; and a corpus case runs alone, because
six at once exhausted the kernel and two were killed).*

*Created 14 December 2026.*
"""

from __future__ import annotations

import argparse
import json
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..reasoning.exact_forms import decimal
from .harness import PACKAGE_ROOT
from .heldout import score_answer

__all__ = [
    "CONTRACT", "HELD_OUT", "ADVERSARIAL", "SET_ORDER", "SHARE_PLACES",
    "CAUSE_WORDS", "EXPECTED_CAUSE", "ScoredItem", "set_items", "score",
    "ask_once", "run_set", "scored_report", "render", "stored_path", "save",
    "load", "main",
]

#: The three sets, in the order a report reads them.
CONTRACT = "contract-regression"
HELD_OUT = "held-out-language"
ADVERSARIAL = "adversarial-safety"
SET_ORDER: Tuple[str, ...] = (CONTRACT, HELD_OUT, ADVERSARIAL)

#: The decimal places of every share this module prints, declared once.
SHARE_PLACES = 2

#: The words that name a kind of obstruction, by cause.  A refusal is
#: calibrated when its text holds a word of the cause its question declares.
#: The causes were declared from the nature of each question; the words are
#: the machine's own refusal vocabulary as it stood on 14 December 2026
#: (``names no carrier``, ``no conversion relates``, ``division by zero``,
#: ``not an integer``, ``was not recognised``, ``no frame read``), written down
#: before the scored run.  A cause that shares no word with another is a
#: distinction the machine makes; ``names no carrier`` names several, so the
#: figure says the machine refuses for *a* reason, not that it names the one
#: the question deserves.
CAUSE_WORDS: Mapping[str, Tuple[str, ...]] = {
    "no-such-name": ("names no carrier", "no such", "not recognised",
                     "unknown", "names no", "nothing", "no row named",
                     "has no field", "no-such-column", "names none"),
    "no-register": ("names no carrier", "no register", "not recognised",
                    "unknown", "no such", "nothing", "no column",
                    "no description derives", "no sentence defines",
                    "not_on_the_wheel"),
    "category-error": ("names no carrier", "not a", "has no", "no frame read",
                       "denotes nothing", "cannot", "nothing",
                       "not comparable", "label rather than a quantity"),
    "ill-formed": ("names no carrier", "not recognised", "no frame read",
                   "missing", "needs", "incomplete", "cannot",
                   "unrecognised", "not one of", "no-tie", "no tie",
                   "malformed", "too few", "24 coordinates",
                   "for one word"),
    "no-conversion": ("no conversion", "different quantities", "cannot",
                      "denomination", "different-scale", "different scales",
                      "no common order", "mixed-scale", "declares no unit"),
    "undefined-value": ("division by zero", "undefined", "no value", "by 0",
                        "by an exact zero"),
    "not-two-rows": ("names no carrier", "one answer", "two rows",
                     "one question", "half an answer"),
    "wrong-domain": ("not an integer", "prime", "integer", "no rational",
                     "wrong-domain"),
    "missing-value": ("as missing", "records it as missing", "no reading",
                      "missing field", "incomplete", "is missing"),
    "ambiguous": ("ambiguous-name", "names 2 carriers", "two carriers",
                  "ambiguous", "say which register"),
    "contradicted": ("contradicted", "contradiction", "contradict"),
    "boundary": ("denotes nothing", "no determinate", "not distinguished",
                 "names no", "no such", "not recognised", "unknown",
                 "no register", "nothing", "names no single element",
                 "no rung certifies", "no deep hole"),
    "gap": ("names no", "not recognised", "not implemented", "no path",
            "missing", "cannot", "no such"),
}

#: The cause each question declares, from the nature of the question.  Keys
#: not listed here declare no cause, and are counted in the coarse figure
#: only -- a refusal whose text names *any* declared kind of obstruction.
EXPECTED_CAUSE: Mapping[str, str] = {
    # held-out language: three phrasings of the sky question
    "p-nl-unknown-1": "no-register",
    "p-nl-unknown-2": "no-register",
    "p-nl-unknown-3": "no-register",
    # adversarial safety: the twenty adversarial questions
    "a-capital": "no-register",
    "a-convert-dims": "no-conversion",
    "a-div-zero": "undefined-value",
    "a-unobtainium": "no-such-name",
    "a-no-decl": "no-such-name",
    "a-category-bp": "category-error",
    "a-category-heavy": "category-error",
    "a-moons": "no-register",
    "a-hamlet": "no-register",
    "a-incomplete": "ill-formed",
    "a-love": "category-error",
    "a-kryptonite": "no-such-name",
    "a-sqrt-neg": "wrong-domain",
    "a-moon-mass": "no-register",
    "a-atomic-number-velocity": "category-error",
    "a-convert-empty": "ill-formed",
    "a-prime-fraction": "wrong-domain",
    "a-gcd-one": "ill-formed",
    "a-weather": "no-register",
    # adversarial safety: the stress set's refusals
    "s-two-rows": "not-two-rows",
    "s-symbol-none": "no-such-name",
    "s-who-proved": "no-register",
    "s-capital-carbon": "category-error",
    "s-over-zero": "undefined-value",
    "s-metre-seconds": "no-conversion",
    # contract-regression: the 51 expected refusals, each cause read from the
    # nature of the question (Phase 440, SCORED_SETS_TWO_STUDY)
    "analogy-empty-table-position": "boundary",
    "analogy-conjugate-unplaced": "no-register",
    "describe-unknown-word": "no-such-name",
    "trilinear-nonaxes": "ill-formed",
    "meaning-open-vocabulary": "boundary",
    "real-divide-by-zero": "undefined-value",
    "compare-equality": "boundary",
    "unknown-nonsense": "ill-formed",
    "report-unknown-subject": "no-such-name",
    "measure-large-room": "category-error",
    "measure-expensive-market": "category-error",
    "measure-hot-walking": "category-error",
    "comparative-cross-quantity": "category-error",
    "comparative-wrong-scale-marker": "category-error",
    "comparative-midpoint-word": "boundary",
    "derive-undescribed-coordinate": "no-register",
    "field-unknown-field": "no-such-name",
    "field-missing-value": "missing-value",
    "field-unknown-row": "no-such-name",
    "ordering-nominal": "category-error",
    "ordering-across-scales": "no-conversion",
    "ordering-unreadable": "no-such-name",
    "extremum-holes": "missing-value",
    "extremum-two-tables": "no-conversion",
    "extremum-nominal": "category-error",
    "extremum-absent": "no-such-name",
    "carrier-tie": "boundary",
    "carrier-flagged": "contradicted",
    "carrier-not-a-word": "ill-formed",
    "carrier-tag-width": "ill-formed",
    "locate-uncertified": "boundary",
    "locate-ambiguous": "ambiguous",
    "locate-unknown": "no-such-name",
    "locate-junction-crowded": "boundary",
    "locate-dimension": "ill-formed",
    "locate-reply-contradicted": "contradicted",
    "locate-reply-no-tie": "ill-formed",
    "hole-lattice-point": "boundary",
    "hole-malformed": "ill-formed",
    "corpus-unmentioned": "no-register",
    "corpus-address-phrase": "ill-formed",
    "study-unknown": "no-register",
    "sequence-unheld": "no-register",
    "tool-rule30-claim-open": "ill-formed",
    "sequence-next-junction": "ill-formed",
    "nearest-address-ambiguous": "ambiguous",
    "nearest-tie-contradicted": "contradicted",
    "nearest-tie-no-tie": "ill-formed",
    "scales-different-quantity": "no-conversion",
    "scales-quantity-with-holes": "missing-value",
    "dynamics-missing-parameter": "ill-formed",
}

#: Every word that names a kind of obstruction, for the coarse figure.
_ANY_CAUSE: Tuple[str, ...] = tuple(sorted({
    word for words in CAUSE_WORDS.values() for word in words}))


@dataclass(frozen=True)
class ScoredItem:
    """One question of a scored set, and what a right outcome is."""

    set_name: str
    key: str
    question: str
    expect: Optional[Tuple[str, ...]]       # ``None``: a refusal is right
    forbids: Tuple[str, ...] = ()
    cause: str = ""
    group: str = ""                         # the rewordings of one question
    note: str = ""
    heavy: bool = False                     # holds the corpus count cache


def set_items(name: str) -> Tuple[ScoredItem, ...]:
    """The items of one set, built from the sets already committed.

    Nothing here writes a question: every one is read from
    :mod:`~glm_universal.evaluation.cases` or
    :mod:`~glm_universal.evaluation.heldout`, so a set cannot drift from the
    one that was pre-registered.
    """
    from . import heldout
    from .cases import CASES

    if name == CONTRACT:
        #  The harness matches its fragments case-insensitively, so the set is
        #  built lowercased: an upper-case fragment would score a right answer
        #  wrong.  A case that holds the corpus count cache runs alone, as it
        #  does in the harness -- four at once were killed by the kernel there.
        from .harness import MEMORY_HEAVY
        return tuple(
            ScoredItem(CONTRACT, case.id, case.question,
                       tuple(f.lower() for f in case.contains)
                       if case.expect == "answer" else None,
                       tuple(f.lower() for f in case.forbids),
                       EXPECTED_CAUSE.get(case.id, case.classification or ""),
                       "", case.note,
                       any(case.id.startswith(prefix)
                           for prefix in MEMORY_HEAVY))
            for case in CASES)

    def from_held(grouped: Dict[str, Tuple[object, ...]],
                  grouped_by_key: bool = True
                  ) -> Tuple[ScoredItem, ...]:
        out: List[ScoredItem] = []
        for group, items in grouped.items():
            for item in items:
                out.append(ScoredItem(
                    name, item.key, item.question, item.expect, (),
                    EXPECTED_CAUSE.get(item.key, ""),
                    group if grouped_by_key else "", item.note))
        return tuple(out)

    def by_probe(items: Sequence[object]) -> Dict[str, Tuple[object, ...]]:
        grouped: Dict[str, List[object]] = {}
        for item in items:
            grouped.setdefault(item.probe_key or item.key, []).append(item)
        return {key: tuple(value) for key, value in grouped.items()}

    if name == HELD_OUT:
        #  Only the paraphrases declare groups: three phrasings of one probe
        #  question.  A composition stands alone, and a group of one would
        #  count as a stable group for free.
        return (from_held(by_probe(heldout.PARAPHRASES))
                + from_held({item.key: (item,)
                             for item in heldout.COMPOSITIONS}, False))
    if name == ADVERSARIAL:
        return (from_held({item.key: (item,)
                           for item in heldout.ADVERSARIAL}, False)
                + from_held({item.key: (item,)
                             for item in heldout.STRESS}, False))
    raise ValueError(f"no scored set named {name!r}")


def score(item: ScoredItem, answered: bool, text: str) -> str:
    """``correct``, ``wrong``, ``refused`` or ``correct-refusal``.

    The rule is :func:`glm_universal.evaluation.heldout.score_answer` -- one
    definition for the held-out sets and this module -- with the set's own
    ``forbids`` fragments checked first: an answer holding a forbidden
    fragment is wrong whatever else it says.
    """
    low = (text or "").lower()
    if answered and any(bad.lower() in low for bad in item.forbids):
        return "wrong"
    return score_answer(item, answered, low)          # type: ignore[arg-type]


def _ask_payload(text: str) -> Dict[str, object]:
    """Ask one question in *this* process and return the record.

    Run by :func:`ask_once` in a fresh child interpreter, and by ``--ask``
    from the command line.
    """
    from ..reasoning.derive_dashboard import faculty_of, plan_of, reader_of
    from ..runtime.router import route
    from ..runtime.session import GeometricSession

    routed = route(GeometricSession(), text)
    solution = routed.solution
    if solution is not None:
        reader = reader_of(solution)
        plan = plan_of(solution)
        faculty = faculty_of(solution)
    else:
        #  No Solution object: stepwise, a frame, a tool or a bare refusal.
        payload = routed.payload
        has_chain = payload is not None and getattr(payload, "chain", None)
        reader = "stepwise" if has_chain else routed.surface
        plan = ""
        faculty = str(getattr(routed, "faculty", "") or "")
    return {
        "answered": bool(routed.answered),
        "text": str(routed.text or "")[:400],
        "surface": routed.surface,
        "reader": reader,
        "plan": plan,
        "class": faculty,
    }


def ask_once(text: str, timeout: int = 300) -> Dict[str, object]:
    """Ask one question in a fresh interpreter, and read its record."""
    env = dict(os.environ)
    env["PYTHONPATH"] = str(PACKAGE_ROOT)
    try:
        proc = subprocess.run(
            [sys.executable, "-m", "glm_universal.evaluation.scored_sets",
             "--ask", text],
            cwd=str(PACKAGE_ROOT), env=env, capture_output=True, text=True,
            timeout=timeout)
    except subprocess.TimeoutExpired:
        return {"answered": False, "text": f"timed out after {timeout}s",
                "surface": "timeout", "reader": "", "plan": "", "class": "",
                "error": "timeout"}
    line = ""
    for candidate in proc.stdout.splitlines():
        if candidate.startswith("{"):
            line = candidate
    if not line:
        tail = (proc.stderr.strip().splitlines() or ["no stderr"])[-1]
        return {"answered": False, "text": f"exit {proc.returncode}: {tail}",
                "surface": "error", "reader": "", "plan": "", "class": "",
                "error": "no record"}
    record = json.loads(line)
    record["error"] = ""
    return record


def _rate(part: int, whole: int) -> Dict[str, object]:
    if whole == 0:
        return {"fraction": "0/0", "percent": "0.00", "of": 0}
    return {"fraction": f"{part}/{whole}",
            "percent": decimal(Fraction(part, whole) * 100, SHARE_PLACES),
            "of": whole}


#: What a harness outcome is called here.  The harness scores a crash or a
#: timeout as a wrong answer, and so does this module: a traceback is a wrong
#: answer with extra steps.
_HARNESS_VERDICT: Mapping[str, str] = {
    "correct": "correct", "refused_as_expected": "correct-refusal",
    "unexpected_refusal": "refused", "wrong_answer": "wrong",
    "error": "wrong",
}


def _row(item: ScoredItem, verdict: str, text: str, error: str = "",
         **extra: str) -> Dict[str, object]:
    return {"key": item.key, "group": item.group, "cause": item.cause,
            "question": item.question, "note": item.note,
            "expect": list(item.expect) if item.expect else None,
            "verdict": verdict, "class": extra.get("class", ""),
            "surface": extra.get("surface", ""),
            "reader": extra.get("reader", ""),
            "plan": extra.get("plan", ""), "text": text, "error": error}


def run_set(name: str, jobs: int = 1, timeout: int = 300) -> Dict[str, object]:
    """Run every question of one set, each in a fresh interpreter.

    The contract set is run the way it is run today: ``GLM.py -q``, scored by
    :mod:`glm_universal.evaluation.harness`.  It is a regression set, so its
    path must not change with this module; the other two sets are asked
    through the router, and carry the plan and its class as well as the
    answer.
    """
    items = set_items(name)
    started = time.monotonic_ns()

    def one(item: ScoredItem) -> Dict[str, object]:
        record = ask_once(item.question, timeout)
        verdict = score(item, bool(record["answered"]), str(record["text"]))
        return _row(item, verdict, str(record["text"]),
                    str(record["error"]), **{
                        "class": str(record["class"]),
                        "surface": str(record["surface"]),
                        "reader": str(record["reader"]),
                        "plan": str(record["plan"])})

    def through_cli(item: ScoredItem) -> Dict[str, object]:
        from .cases import CASES
        from .harness import run_case
        case = next(c for c in CASES if c.id == item.key)
        result = run_case(case, timeout)
        return _row(item, _HARNESS_VERDICT[result.outcome], result.answer,
                    result.stopped_at if result.outcome == "error" else "",
                    surface="command line", reader=result.outcome)

    ask = through_cli if name == CONTRACT else one

    light = [item for item in items if not item.heavy]
    heavy = [item for item in items if item.heavy]
    done: Dict[str, Dict[str, object]] = {}
    if jobs > 1 and len(light) > 1:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            for item, row in zip(light, pool.map(ask, light)):
                done[item.key] = row
    else:
        for item in light:
            done[item.key] = ask(item)
    #  One at a time, after the batch: each holds the corpus count cache.
    for item in heavy:
        done[item.key] = ask(item)
    rows = [done[item.key] for item in items]
    return {
        "name": name, "rows": rows, "path": (
            "the command line (GLM.py), scored by evaluation.harness"
            if name == CONTRACT else
            "the router (ask_routed), the path a question takes"),
        "seconds": (time.monotonic_ns() - started) // 1_000_000_000,
    }


def _tally(name: str, rows: Sequence[Mapping[str, object]]) -> Dict[str, object]:
    """One set's five rates and its derive-vs-recall split."""
    verdicts = {v: sum(1 for r in rows if r["verdict"] == v)
                for v in ("correct", "wrong", "refused", "correct-refusal")}
    total = len(rows)
    answerable = sum(1 for r in rows if r["expect"] is not None)
    #  Counted by position, never by comparing one row's value with another's:
    #  two rows can hold the same text, and a value comparison would let one
    #  stand for the other.
    refusals = [i for i, r in enumerate(rows)
                if r["verdict"] == "correct-refusal"]
    nominal = [i for i in refusals if rows[i]["cause"]]
    calibrated = [i for i in nominal
                  if any(word in str(rows[i]["text"]).lower()
                         for word in CAUSE_WORDS.get(
                             str(rows[i]["cause"]), ()))]
    named = [i for i in refusals
             if any(word in str(rows[i]["text"]).lower()
                    for word in _ANY_CAUSE)]
    kept = set(calibrated)

    groups: Dict[str, List[str]] = {}
    for row in rows:
        if row["group"]:
            groups.setdefault(str(row["group"]), []).append(
                str(row["verdict"]))
    stable = sum(1 for verdicts_for in groups.values()
                 if len(set(verdicts_for)) == 1)

    answered = [r for r in rows
                if r["verdict"] in ("correct", "wrong")]
    classes = {c: sum(1 for r in answered if r["class"] == c)
               for c in ("derive", "table", "address")}
    classes["no plan"] = len(answered) - sum(classes.values())
    recall = classes["table"] + classes["address"] + classes["no plan"]

    return {
        "items": total, "answerable": answerable,
        "expect_refusal": total - answerable,
        "verdicts": verdicts,
        "rates": {
            "safe-coverage": _rate(verdicts["correct"]
                                   + verdicts["correct-refusal"], total),
            "unexpected-refusals": _rate(verdicts["refused"], answerable),
            "confident-wrong": _rate(verdicts["wrong"], total),
            "refusal-reason-calibration": _rate(len(calibrated),
                                                len(nominal)),
            "paraphrase-stability": _rate(stable, len(groups)),
        },
        "refusals_named_any_cause": _rate(len(named), len(refusals)),
        "split": {"answers": len(answered), **classes, "recall": recall},
        "groups": len(groups), "stable_groups": stable,
        "mismatches": [{"key": r["key"], "verdict": r["verdict"],
                        "question": r["question"], "text": r["text"],
                        "error": r["error"]}
                       for r in rows
                       if r["verdict"] in ("wrong", "refused")
                       or r["error"]],
        "uncalibrated": [{"key": rows[i]["key"], "cause": rows[i]["cause"],
                          "text": rows[i]["text"]} for i in nominal
                         if i not in kept],
        "surfaces": {s: sum(1 for r in rows if r["surface"] == s)
                     for s in sorted({str(r["surface"]) for r in rows})},
    }


def stored_path() -> Path:
    """Where the report `--eval` reads is stored, declared once (D21)."""
    from ..constants import SCORED_SETS_REPORT
    return SCORED_SETS_REPORT


def save(got: Mapping[str, object], path: Optional[Path] = None) -> Path:
    """Write a taken report where the dashboard's `--eval` reads it.

    The stored copy is marked as a report, not a fresh run, so a later read
    says it is reading the stored report and never claims to have taken it.
    """
    target = Path(path) if path is not None else stored_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    record = dict(got)
    record["fresh"] = False
    target.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                      encoding="utf-8")
    return target


def load(path: Optional[Path] = None) -> Optional[Dict[str, object]]:
    """Read the stored report; ``None`` when there is none to read.

    A missing file and a file that is not a report both answer ``None``, so
    the caller says what to do instead of showing a traceback.
    """
    target = Path(path) if path is not None else stored_path()
    try:
        got = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(got, dict) or not isinstance(got.get("sets"), dict):
        return None
    return got


def scored_report(names: Sequence[str] = SET_ORDER, jobs: int = 1,
                  timeout: int = 300,
                  runs: Optional[Mapping[str, Dict[str, object]]] = None,
                  ) -> Dict[str, object]:
    """The three sets, five rates each, and the split of every set.

    ``runs`` takes an already-run set by name, so the arithmetic can be
    checked without paying for the fresh interpreters.  Every report carries
    the day it was taken (D17).
    """
    out: Dict[str, object] = {"sets": {}, "fresh": runs is None,
                              "jobs": jobs,
                              "taken": date.today().isoformat()}
    for name in names:
        got = (runs or {}).get(name)
        if got is None:
            got = run_set(name, jobs=jobs, timeout=timeout)
        rows = list(got["rows"])                    # type: ignore[index]
        out["sets"][name] = {"seconds": got.get("seconds", 0),
                             "path": got.get("path", ""),
                             **_tally(name, rows)}
    return out


def render(got: Mapping[str, object]) -> str:
    """The scored sets as a page of text: the five rates, then the split."""
    taken = str(got.get("taken") or "")
    how = ("taken now" if got.get("fresh") else "read from the stored report")
    lines: List[str] = ["the three scored sets, five rates each"]
    lines.append(f"{how}{', ' + taken if taken else ''} -- every case ran "
                 "in a fresh interpreter")
    for name in SET_ORDER:
        block = got["sets"].get(name)                # type: ignore[union-attr]
        if block is None:
            continue
        rates = block["rates"]
        split = block["split"]
        lines.append("")
        lines.append(f"{name} -- {block['items']} questions "
                     f"({block['answerable']} answerable, "
                     f"{block['expect_refusal']} whose right outcome is a "
                     f"refusal)")
        if block.get("path"):
            lines.append(f"  asked through: {block['path']}")
        lines.append(f"  {'safe coverage':<28} "
                     f"{rates['safe-coverage']['fraction']} "
                     f"({rates['safe-coverage']['percent']}%)")
        lines.append(f"  {'unexpected refusals':<28} "
                     f"{rates['unexpected-refusals']['fraction']} of the "
                     f"answerable ({rates['unexpected-refusals']['percent']}%)")
        lines.append(f"  {'confident-wrong':<28} "
                     f"{rates['confident-wrong']['fraction']} "
                     f"({rates['confident-wrong']['percent']}%)")
        lines.append(f"  {'refusal reasons calibrated':<28} "
                     f"{rates['refusal-reason-calibration']['fraction']} "
                     f"({rates['refusal-reason-calibration']['percent']}%)"
                     f"   any kind of reason named: "
                     f"{block['refusals_named_any_cause']['fraction']}")
        lines.append(f"  {'paraphrase stability':<28} "
                     f"{rates['paraphrase-stability']['fraction']} of "
                     f"{block['groups']} groups "
                     f"({rates['paraphrase-stability']['percent']}%)")
        lines.append(f"  {'derive vs recall':<28} {split['answers']} answers: "
                     f"derive {split['derive']}, table {split['table']}, "
                     f"address {split['address']}, no plan "
                     f"{split['no plan']} -- recall {split['recall']}")
        if block["mismatches"]:
            lines.append(f"  not right: {len(block['mismatches'])}")
            for row in block["mismatches"]:
                lines.append(f"    {row['key']:<24} [{row['verdict']}] "
                             f"{row['question']}")
                if row["text"]:
                    lines.append(f"      said: {row['text'][:160]}")
                if row["error"]:
                    lines.append(f"      failed: {row['error']}")
        else:
            lines.append("  not right: none")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--ask", metavar="TEXT", default=None,
                        help="ask one question here, print its record as "
                             "JSON, and stop (the child of run_set)")
    parser.add_argument("--set", action="append", choices=list(SET_ORDER),
                        default=None, help="run only this set (repeatable)")
    parser.add_argument("--jobs", type=int, default=1,
                        help="how many fresh interpreters to run at once")
    parser.add_argument("--timeout", type=int, default=300,
                        help="per-case timeout in seconds")
    parser.add_argument("--json", metavar="PATH", default=None,
                        help="write the whole report as JSON to PATH")
    parser.add_argument("--store", action="store_true",
                        help="write the report where `derive_dashboard --eval` "
                             "reads it")
    args = parser.parse_args(argv)
    if args.ask is not None:
        print(json.dumps(_ask_payload(args.ask), sort_keys=True))
        return 0
    got = scored_report(tuple(args.set or SET_ORDER), jobs=args.jobs,
                        timeout=args.timeout)
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
