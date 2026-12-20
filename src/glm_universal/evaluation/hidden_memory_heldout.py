"""``glm_universal.evaluation.hidden_memory_heldout`` -- the hidden-memory set.

*Last altered 20 December 2026 (Phase 415: the longer-walk refusal note points
at ``tool hidden memory longer``; the question and its refusal expectation are
unchanged).*

Why this exists
---------------
The `hidden_memory` item is absorbed and tested, and nothing outside its own
test reaches it: ``intake check`` says so, and the intake record carries no
``glm_gain`` and no ``glm_use``.  The engineering study's §19 declares the round
that puts it to work, and this module is that round's questions -- written and
committed **alone**, before the frame that answers them exists.

Every label is a declared fact of the benchmark, not a figure read off the
frame:

* the family is every rule, ``3 * 8 * 8 * 4 = 768``, enumerated and not sampled
  (``reasoning/hidden_memory.py``, ``VISIBLE_BITS`` and ``HIDDEN_BITS``);
* the hidden family separates two configurations with one visible state, and
  the Markov control separates none of them -- the note's own first
  requirement, and ``verification()``'s two booleans;
* a predictor given the hidden state is exact, so the task is solvable at all;
* ``MIN_GAIN = 1/100`` is the floor the study declared on 9 December 2026, and
  the seven-bit register's gain, ``235/49152``, is **under** it -- so the
  study's own reading is *H1 unsupported on this benchmark*, and the frame must
  say that and not the opposite.

Two questions have a refusal as their right outcome in this older frame: the
longer-walk question points at ``tool hidden memory longer``, which holds the
follow-up measurement, and the hidden state is hidden by construction.  A
frame that invented a figure for either would be making one up.

The scoring rule is :func:`glm_universal.evaluation.engineering_heldout
.score_engineering`: ``expect`` is a tuple of groups, and a right answer holds
at least one alternative of every group.

Exact and float-free: the module holds strings only.

*Created 13 December 2026 (the development task declared in
``studies/ENGINEERING_LANGUAGE_STUDY.md`` §19, before the tool and the frame
exist).*
"""

from __future__ import annotations

from typing import Optional, Tuple

__all__ = ["Question", "QUESTIONS", "SET_NAME"]


class Question:
    """One declared question and what a right answer holds."""

    __slots__ = ("key", "question", "expect", "faculty", "note")

    def __init__(self, key: str, question: str,
                 expect: Optional[Tuple[Tuple[str, ...], ...]],
                 faculty: str = "derive", note: str = "") -> None:
        self.key = key
        self.question = question
        self.expect = expect
        self.faculty = faculty
        self.note = note

    def __repr__(self) -> str:
        return f"Question({self.key!r})"


#: The name the report and the tool print for this set.
SET_NAME = "hidden-memory"

#: The declared questions: six answerable, two whose right outcome is a refusal.
QUESTIONS: Tuple[Question, ...] = (
    Question("h-rules", "how many rules does the hidden memory benchmark "
                        "enumerate", (("768",),),
             note="3 x 8 x 8 x 4, enumerated and not sampled"),
    Question("h-family", "does the hidden family separate two configurations "
                         "with the same visible state", (("separat", "witness"),),
             note="the note's first requirement, and verification()'s first "
                  "boolean"),
    Question("h-markov", "does the markov control separate them",
             (("no", "none", "0"),),
             note="a separation here would be a false detection"),
    Question("h-solvable", "is the hidden memory task solvable at all",
             (("oracle", "yes", "solvable"),),
             note="a predictor given the hidden state is exact"),
    Question("h-floor", "what is the smallest gain the hidden memory study "
                        "will call real", (("1/100", "0.01", "one percentage"),
                                           ),
             note="MIN_GAIN, declared 9 December 2026 with its reason"),
    Question("h-seven", "did the seven-bit register clear the floor",
             (("no", "not"), "under"),
             note="235/49152 = 0.0048 is under 1/100, so H1 is unsupported"),
    Question("h-ref-walk", "what will the hidden memory benchmark show on a "
                           "longer walk", None,
             note="this older frame refuses and points at tool hidden memory "
                  "longer, which holds the follow-up measurement"),
    Question("h-ref-state", "which hidden state does the machine have after "
                            "ten steps", None,
             note="the hidden state is hidden by construction: nothing to "
                  "answer with"),
)
