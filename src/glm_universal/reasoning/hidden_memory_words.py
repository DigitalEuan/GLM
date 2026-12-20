"""``glm_universal.reasoning.hidden_memory_words`` -- the benchmark in words.

*Last altered 20 December 2026 (Phase 415: the longer-walk refusal points at
``tool hidden memory longer`` instead of saying no longer-walk measurement is
held; the frame's questions, scoring and checks are unchanged).*

Why this exists
---------------
The `hidden_memory` item is absorbed and tested, and nothing reached it: the
intake check says so, and the record carried no ``glm_use`` and no
``glm_gain``.  The engineering study's §19 declares the round that puts it to
work, and this module is the frame: it reads the eight questions committed
alone in :mod:`glm_universal.evaluation.hidden_memory_heldout` and answers
them from the module's own figures, or refuses with the reason.

What it answers, and from where
-------------------------------
Six answers are read from live figures -- :func:`hidden_memory.verification`,
which costs a quarter of a second, and the module's constant
:data:`hidden_memory.MIN_GAIN`.  The seventh reads a **recorded** figure: the
seven-bit register's gain, ``235/49152``, measured on 9 December 2026 by
``hidden_memory.measurement('triple')``.  That measurement takes about 50 s and
is not recomputed for a question; the tool line recomputes it on request
(``tools hidden-memory --measure``), and the module's own test pins the figure,
so a drift shows up there and not here.

The gain is compared with the floor here, live, and that comparison is the
point: it is **under** the floor, so the study's reading is *H1 unsupported on
this benchmark*, and the frame says that.  A frame that printed the gain as
passing would fail the study's mark H4.

Two refusals
------------
This 9 December frame does not answer a longer walk, and the hidden state is
hidden by construction: the agent sees ``X`` and never ``Y``.  The longer-walk
refusal now points to the follow-up tool ``tool hidden memory longer``, which
holds the measured figures (``HIDDEN_MEMORY_NOT_MEASURED`` names the older
frame's refusal; ``HIDDEN_STATE_NOT_VISIBLE`` is the hidden-state refusal).

*Created 13 December 2026 (the development task declared in
``studies/ENGINEERING_LANGUAGE_STUDY.md`` §19; marks H1, H2 and H4).*
*Last altered 13 December 2026 (the review of the same day): the alternate
spelling *seven bit* and the phrase *hidden family* are gone, because no
declared question writes them; the two refusal names are built from
:data:`REFUSALS` (one definition, D21) where the literals were written twice;
the Markov answer and the floor's working lose a sentence that carried no
figure; ``RECORDED`` loses the unread ``command`` key; and the rule check no
longer re-tests set membership, which the module's own test holds.*
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field
from fractions import Fraction
from typing import Dict, List, Mapping, Optional, Tuple

from ..evaluation import hidden_memory_heldout as held
from ..evaluation.engineering_heldout import score_engineering
from . import hidden_memory as hm

__all__ = ["Answer", "Refusal", "REFUSALS", "RECORDED", "answer", "surface",
           "checks", "checks_report"]


class Refusal(ValueError):
    """A question the frame read and declined, with its reason named first."""


#: The named reasons the frame refuses.  Two, and neither is a guess.
REFUSALS: Tuple[str, ...] = (
    "HIDDEN_MEMORY_NOT_MEASURED",   # no figure is held for the thing asked
    "HIDDEN_STATE_NOT_VISIBLE",     # the hidden state is hidden by construction
)


@dataclass(frozen=True)
class Answer:
    """What the frame gave: the words, the working and the figures."""

    frame: str
    text: str
    faculty: str = "derive"
    working: Tuple[str, ...] = ()
    values: Mapping[str, str] = field(default_factory=dict)


#: The one figure the frame reads rather than computes, with where it came from.
RECORDED: Dict[str, object] = {
    "register": "triple",
    "memory_bits": 7,
    "gain": Fraction(235, 49152),
    "measured": "measurement('triple'), 9 December 2026",
}


def _clean(text: str) -> str:
    return re.sub(r"\s+", " ", text.strip().lower().rstrip("?.! "))


# ---------------------------------------------------------------------------
# the answers
# ---------------------------------------------------------------------------

def _rules() -> Answer:
    """*how many rules does the benchmark enumerate* -- the whole family."""
    counted = len(hm.rules())
    product = 3 * (1 << hm.VISIBLE_BITS) ** 2 * hm.HIDDEN
    text = (f"the benchmark enumerates {counted} rules: 3 permutations x "
            f"{1 << hm.VISIBLE_BITS} x {1 << hm.VISIBLE_BITS} linear maps x "
            f"{hm.HIDDEN} carries, enumerated and not sampled")
    return Answer("hidden-memory", text, "derive",
                  (f"VISIBLE_BITS = {hm.VISIBLE_BITS}, HIDDEN_BITS = "
                   f"{hm.HIDDEN_BITS}", f"3 * 8 * 8 * 4 = {product}",
                   f"len(rules()) = {counted}"),
                  {"rules": f"{counted}"})


def _family(v: Mapping[str, object]) -> Answer:
    """*does the hidden family separate them* -- the note's first requirement."""
    cases = v["hidden_separating"]
    w = v["witness"]
    note = ""
    if isinstance(w, dict):
        note = (f"; first witness: rule {w['rule']}, X = {w['x']}, action "
                f"{w['action']}, Y = {w['y1']} gives X' = {w['next_x1']} and "
                f"Y = {w['y2']} gives X' = {w['next_x2']}")
    return Answer("hidden-memory",
                  f"it separates: {cases} cases hold one visible state X with "
                  f"two hidden states Y and two different next states{note}",
                  "derive",
                  ("a separating case needs X equal, Y different and the next "
                   "X different", f"hidden_separating = {cases}", note.lstrip("; ")),
                  {"separating": f"{cases}", "verified": str(v["verified"])})


def _markov(v: Mapping[str, object]) -> Answer:
    """*does the Markov control separate them* -- it must not."""
    cases = v["markov_separating"]
    return Answer("hidden-memory",
                  f"the Markov control separates nothing: {cases} cases",
                  "derive",
                  ("the control advances X by the action alone",
                   f"markov_separating = {cases} (must be 0)"),
                  {"markov_separating": f"{cases}"})


def _solvable(v: Mapping[str, object]) -> Answer:
    """*is the task solvable at all* -- the oracle given the hidden state."""
    return Answer("hidden-memory",
                  f"solvable: a predictor given the hidden state is exact on "
                  f"the hidden family ({v['oracle_hits_hidden']}/"
                  f"{v['oracle_total_hidden']}) and on the control "
                  f"({v['oracle_hits_markov']}/{v['oracle_total_markov']}), so "
                  f"the future is a function of (X, Y, a)",
                  "derive",
                  (f"oracle_exact_hidden = {v['oracle_exact_hidden']}",
                   f"oracle_exact_markov = {v['oracle_exact_markov']}"),
                  {"oracle": f"{v['oracle_hits_hidden']}/"
                             f"{v['oracle_total_hidden']}"})


def _floor() -> Answer:
    """*the smallest gain the study will call real* -- the declared floor."""
    return Answer("hidden-memory",
                  f"the floor is {hm.MIN_GAIN}, one percentage point, declared "
                  f"on 9 December 2026 with its reason: one standard error of "
                  f"the difference is about 0.006 on 6,144 predictions, so a "
                  f"gain under about 0.012 cannot be told from scatter",
                  "derive",
                  ("MIN_GAIN = 1/100, declared before the figures were re-read",),
                  {"min_gain": f"{hm.MIN_GAIN}"})


def _seven() -> Answer:
    """*did the seven-bit register clear the floor* -- the recorded figure."""
    gain = RECORDED["gain"]
    under = gain < hm.MIN_GAIN
    word = "under" if under else "above"
    return Answer("hidden-memory",
                  f"no: the register of {RECORDED['memory_bits']} bits gains "
                  f"{gain} against the table with no memory, and that is "
                  f"{word} the floor {hm.MIN_GAIN}, so the study's reading is "
                  f"H1 unsupported on this benchmark",
                  "derive",
                  (f"gain = {gain}, recorded by {RECORDED['measured']}",
                   f"floor = {hm.MIN_GAIN}; {gain} < {hm.MIN_GAIN} is {under}"),
                  {"gain": f"{gain}", "min_gain": f"{hm.MIN_GAIN}"})


def _refuse_walk() -> Answer:
    raise Refusal(
        f"{REFUSALS[0]}: this 9 December frame does not answer a longer walk "
        "-- the follow-up measured it, so ask tool hidden memory longer "
        "(WALK = 6 clears the floor 1/100; the 14-bit second-order register "
        "at WALK = 4 does not)")


def _refuse_state() -> Answer:
    raise Refusal(
        f"{REFUSALS[1]}: the agent sees X and never Y, so no hidden "
        "state is there to be read -- the benchmark's question is whether Y "
        "can be inferred, not what it is")


def _read(t: str) -> Optional[Answer]:
    """The answer to one cleaned question, or ``None`` for an unread one.

    The order matters: *seven-bit* and *smallest gain* both mention the floor,
    so each comes before it, and the two refusals come before *markov*,
    *solvable* and *separate*, which their phrasings would otherwise match.
    The verification is taken once, and only after a phrasing has matched, so
    its 0.25 s is paid by the questions that need it and by no others.
    """
    if "how many rules" in t:
        return _rules()
    if "seven-bit" in t:
        return _seven()
    if "smallest gain" in t:
        return _floor()
    if "longer walk" in t:
        return _refuse_walk()
    if "hidden state" in t:
        return _refuse_state()
    if "markov" in t:
        return _markov(hm.verification())
    if "solvable" in t:
        return _solvable(hm.verification())
    if "separate" in t:
        return _family(hm.verification())
    return None


def answer(text: str) -> Tuple[str, Optional[Answer], str]:
    """``(verdict, answer, reason)``: ``answered``, ``refused`` or ``unread``.

    The shape is the engineering surface's (:func:`glm_universal.engineering
    .speak.answer`), so the same scoring rule reads both.
    """
    try:
        got = _read(_clean(text))
    except Refusal as exc:
        return "refused", None, str(exc)
    if got is None:
        return "unread", None, ""
    return "answered", got, ""


# ---------------------------------------------------------------------------
# the declared set, and the frame's own checks
# ---------------------------------------------------------------------------

def surface() -> Dict[str, object]:
    """The eight declared questions asked through the frame, and scored.

    The rule is :func:`glm_universal.evaluation.engineering_heldout
    .score_engineering`: a right answer holds one alternative of every group,
    and a question whose right outcome is a refusal must refuse.
    """
    counts = {"correct": 0, "wrong": 0, "refused": 0, "correct-refusal": 0}
    wrong: List[str] = []
    for q in held.QUESTIONS:
        verdict, got, _reason = answer(q.question)
        ok = verdict == "answered"
        hay = ""
        if ok and got is not None:
            hay = (got.text + " " +
                   " ".join(f"{k}={v}" for k, v in got.values.items()))
        v = score_engineering(q, ok, hay)
        counts[v] += 1
        if v == "wrong":
            wrong.append(q.key)
    return {"set": held.SET_NAME, "questions": len(held.QUESTIONS),
            "counts": counts, "wrong": wrong}


def checks() -> List[Tuple[str, bool]]:
    """The figures the answers rest on, held to their declarations."""
    v = hm.verification()
    product = 3 * (1 << hm.VISIBLE_BITS) ** 2 * hm.HIDDEN
    out: List[Tuple[str, bool]] = [
        ("the family is every rule: 3 x 8 x 8 x 4 = 768",
         len(hm.rules()) == product == 768),
        ("the hidden family separates one visible state into two futures",
         v["hidden_separating"] > 0),
        ("the Markov control separates none", v["markov_separating"] == 0),
        ("a predictor given the hidden state is exact on both families",
         bool(v["oracle_exact_hidden"]) and bool(v["oracle_exact_markov"])),
        ("the recorded seven-bit gain is under the declared floor",
         RECORDED["gain"] < hm.MIN_GAIN),
        ("the floor is one percentage point", hm.MIN_GAIN == Fraction(1, 100)),
    ]
    for name, call, want in (
            ("a longer walk refuses here and points at tool hidden memory "
             "longer", lambda: answer(
                "what will the hidden memory benchmark show on a longer walk"),
             "HIDDEN_MEMORY_NOT_MEASURED"),
            ("the hidden state refuses by name", lambda: answer(
                "which hidden state does the machine have after ten steps"),
             "HIDDEN_STATE_NOT_VISIBLE")):
        verdict, _got, reason = call()
        ok = verdict == "refused" and reason.startswith(want)
        if name.startswith("a longer walk"):
            ok = ok and "tool hidden memory longer" in reason
        out.append((name, ok))
    return out


def checks_report() -> Dict[str, object]:
    """The frame's checks, counted."""
    got = checks()
    return {"checks": len(got), "passed": sum(1 for _, ok in got if ok),
            "failed": [name for name, ok in got if not ok]}
