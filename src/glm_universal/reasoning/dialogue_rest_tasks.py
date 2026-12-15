"""Declared dialogues and marks for ``DIALOGUE_REST_STUDY.md`` (Phase 301).

*Created 15 December 2026 (Phase 301; declared before the code of this round).*

The declarations in this module were written before the code and measurement
of the round: the `dialogue-rest` row of ``WORK.yaml`` takes the three open
lines of To-Do item 8 of ``STATUS.md`` §2.1 —

* measure the open-question window instead of the declared constant;
* name an older open question beyond a turn number (order or topic);
* treat a true reply that is no option as evidence.

Strings and tuples only; exactness stays with the conversation.
"""

from __future__ import annotations

from typing import Tuple

__all__ = [
    "TIES", "GAPS", "REQUIRED_GAPS", "UNRELATED", "QUERY_CONTROLS",
    "NAMED_DIALOGUES", "NAMED_REFUSALS", "EVIDENCE_DIALOGUES",
    "MARKS",
]

#: The three ``locate`` ties of the window measurement: id, text, truth.
TIES: Tuple[Tuple[str, str, str], ...] = (
    ("D1", "locate physics:albedo", "physics:albedo"),
    ("D2", "locate physics:acoustic_absorption", "physics:acoustic_absorption"),
    ("D3", "locate mathematics:filled_4x6", "mathematics:filled_4x6"),
)

#: The gaps of unrelated turns between the question and its first reply.
GAPS: Tuple[int, ...] = (0, 1, 2, 3, 4, 5, 6, 7, 8)

#: The gaps the window must still read; 6..8 are past the window.
REQUIRED_GAPS: Tuple[int, ...] = (0, 1, 2, 3, 4, 5)

#: The unrelated turns, cycled: a single-carrier nearest, a describe and a
#: refusal (Phase 172's three interjections).
UNRELATED: Tuple[str, ...] = (
    "nearest to C moved 8 by 1/2",
    "describe carbon",
    "describe no_such_carrier_here",
)

#: Declared whole queries that must never be read as replies or evidence.
QUERY_CONTROLS: Tuple[str, ...] = (
    "describe carbon",
    "nearest 3 to oxygen",
    "field atomic_weight_u of carbon",
)

#: Named dialogues: id, turns, text, expected turn, expected token, note.
NAMED_DIALOGUES: Tuple[Tuple[str, Tuple[str, ...], str, int, str, str], ...] = (
    ("N1", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the first question: no", 0, "no",
     "the oldest open question by order"),
    ("N2", ("locate physics:albedo", "locate physics:acoustic_absorption",
            "locate physics:albedo"),
     "the first question: no", 0, "no",
     "the oldest open question by order with three open"),
    ("N3", ("locate physics:albedo", "locate physics:acoustic_absorption",
            "locate physics:albedo"),
     "the second question: dB", 1, "dB",
     "the second oldest open question with three open"),
    ("N4", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the older question: no", 0, "no",
     "the oldest open question by the word older"),
    ("N5", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the newest question: dB", 1, "dB",
     "the newest open question"),
    ("N6", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the last question: dB", 1, "dB",
     "the last open question is the newest"),
    ("N7", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the absorbed question: no", 0, "no",
     "topic from the question text"),
    ("N8", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the unit question: dB", 1, "dB",
     "topic from the question text"),
    ("N9", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the acoustic absorption question: dB", 1, "dB",
     "topic from the turn text, spaces for underscores"),
    ("N10", ("locate physics:acoustic_absorption", "locate physics:albedo"),
     "the question about unit: dB", 0, "dB",
     "the question-about topic form"),
    ("N11", ("locate physics:albedo", "locate physics:albedo"),
     "turn 0: no", 0, "no",
     "the Phase 173 turn-number control"),
    ("N12", ("locate physics:albedo", "locate physics:acoustic_absorption",
             "locate physics:albedo"),
     "the newest question: no", 2, "no",
     "the newest open question with three open"),
)

#: Named texts that must refuse: id, turns, text, expected reason, note.
NAMED_REFUSALS: Tuple[Tuple[str, Tuple[str, ...], str, str], ...] = (
    ("R1", ("locate physics:albedo", "locate physics:acoustic_absorption",
            "locate physics:albedo"),
     "the absorbed question: no", "ambiguous-antecedent",
     "two open questions mention absorbed"),
    ("R2", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the pressure question: no", "no-antecedent",
     "no open question has that topic"),
    ("R3", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "the third question: no", "no-antecedent",
     "ordinal beyond the open count"),
)

#: Evidence dialogues: id, turns, text, expected kind (reply/outside/None),
#: expected turn for a binding/evidence or None, note.
EVIDENCE_DIALOGUES: Tuple[
        Tuple[str, Tuple[str, ...], str, str, object, str], ...] = (
    ("E1", ("locate physics:acoustic_absorption",), "Pa", "outside", 0,
     "a true unit of carriers outside the head"),
    ("E2", ("locate physics:acoustic_absorption",), "m/s", "outside", 0,
     "another true unit outside the head"),
    ("E3", ("locate physics:acoustic_absorption",), "the unit question: Pa",
     "outside", 0, "named open question and an outside reply"),
    ("E4", ("locate physics:albedo", "locate physics:acoustic_absorption"),
     "Pa", "outside", 1, "the newest open question's outside reply"),
    ("E5", ("locate physics:acoustic_absorption",), "dB", "reply", 0,
     "an option of the unit question still binds"),
    ("E6", ("locate physics:acoustic_absorption",), "1", "reply", 0,
     "the other option of the unit question still binds"),
    ("E7", ("locate physics:albedo",), "yes or no", "none", None,
     "a near-option text is not evidence"),
    ("E8", ("locate physics:albedo",), "maybe", "none", None,
     "a malformed text is not evidence"),
    ("E9", ("locate physics:acoustic_absorption",),
     "field atomic_weight_u of carbon", "none", None,
     "a whole query is not evidence"),
)

#: The eight marks declared before the first run.
MARKS: Tuple[str, ...] = ("W1", "W2", "N1", "N2", "E1", "E2", "E3", "P")
