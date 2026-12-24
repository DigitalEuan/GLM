"""``glm_universal.runtime.colour_question`` -- the colour-induction ask held
open on a conversation turn, and the grid reply read back as a demonstration
(Phase 485, ``studies/COLOUR_CONVERSATION_STUDY.md``).

Created 23 December 2026 (Phase 485).

*Last altered 24 December 2026 (Phase 505: ``question_record`` also accepts
``untested`` beside ``ambiguous`` and ``unread``, so the shipped readable
fitted probe of ``COLOUR_INDUCTION_STUDY.md`` §28 holds a question open on an
``untested`` turn with ``separates`` false and the ``to read it, ...``
sentence).*

A ``tool induce`` turn whose colour solver refuses with status ``ambiguous``
or ``unread`` already names a further input ``X`` in words (*to settle it,
give the output for X ...* or *to read it, give the output for X ...*).  This
module turns that refusal into a question record the conversation holds open
on the turn, reads a later grid reply against it, and writes the reply back
into the task as the demonstration ``X -> Y``:

* :func:`question_record` builds the record from the Phase 482-484 ask choice
  (the same candidate pool and fallback; no candidate is added);
* :func:`question_from_text` builds it from the text the session answered,
  ``tool induce <demonstrations> ? <query>``, when the task is a colour task
  and the refusal is ambiguous or unread; it returns ``None`` otherwise;
* :func:`parse_reply` accepts one grid reply: rows of the digits ``0``-``9``
  of equal positive width, separated by ``/`` (surrounding whitespace, quotes
  and trailing ``?.!`` stripped);
* :func:`append_demo` inserts ``; X -> Y`` before the query, so the session
  solves the same task with one more demonstration exactly as it would solve
  it typed.

Exactness: strings, integers and tuples only (D7).  No float and no RNG.
"""

from __future__ import annotations

import re
from typing import Dict, Optional, Tuple

__all__ = ["KIND", "KEY", "GRID_REPLY", "question_record", "question_from_text",
           "parse_reply", "append_demo", "is_colour_question"]

#: The question record's ``kind``: a free grid reply, not a list of options.
KIND: str = "colour_grid"

#: The question record's ``key`` (the same key on every colour ask).
KEY: str = "colour_ask"

#: One grid reply: rows of digits ``0``-``9`` separated by ``/``.
GRID_REPLY = re.compile(r"^[0-9]+(?:/[0-9]+)*$")

#: The text prefix of the tool whose refusal can hold a colour question.
TOOL_PREFIX: str = "tool induce "


def is_colour_question(record: Optional[object]) -> bool:
    """Whether ``record`` is a colour-grid question record."""
    return isinstance(record, dict) and record.get("kind") == KIND


def question_record(pairs, query) -> Optional[Dict[str, object]]:
    """The colour question of a refused colour task, or ``None`` when the
    task is not ambiguous or unread or the declared pool names no input.

    Builds the record from the Phase 483 reading and the Phase 482-484 ask
    choice with the fallback pool, the same choice ``tool induce`` reports."""
    from ..reasoning import colour_induction as ci
    reading = ci.read_task(pairs, query)
    verdict = ci.verdict(reading)
    if verdict["status"] not in ("ambiguous", "unread", "untested"):
        return None
    sentence, choice = ci.ask_text(pairs, query, reading)
    if choice is None:
        return None
    return {"kind": KIND, "key": KEY,
            "input": ci.grid_text(choice["input"]),
            "separates": bool(choice["separates"]),
            "text": sentence, "options": [], "others": []}


def question_from_text(text: str) -> Optional[Dict[str, object]]:
    """The colour question a refused ``tool induce`` turn holds open, or
    ``None`` when the text is no such turn or holds no ask."""
    from ..reasoning import colour_induction as ci
    stripped = str(text).strip()
    if not stripped.startswith(TOOL_PREFIX):
        return None
    arg = stripped[len(TOOL_PREFIX):].strip()
    pairs, query, why = ci.parse_task(arg)
    if why or pairs is None or query is None:
        return None
    if not ci.is_colour_task(pairs, query):
        return None
    return question_record(pairs, query)


def parse_reply(text: str) -> Optional[str]:
    """One grid reply as its canonical text, or ``None`` when ``text`` is no
    grid: rows of digits ``0``-``9`` of equal positive width, separated by
    ``/``.  Whitespace, one pair of surrounding quotes and trailing ``?.!``
    are stripped first (``timed_question.bare_reply``)."""
    from ..reasoning import timed_question as tq
    said = tq.bare_reply(text)
    if not GRID_REPLY.match(said):
        return None
    rows = said.split("/")
    if len({len(row) for row in rows}) != 1:
        return None
    return said


def append_demo(asked: str, input_text: str, reply_text: str) -> str:
    """``asked`` -- the ``tool induce`` text -- with the demonstration
    ``input_text -> reply_text`` inserted before the query: every text before
    the last ``?`` is kept, then `` ; input -> reply ? `` and the query."""
    text = str(asked)
    head, sep, tail = text.rpartition("?")
    if not sep:
        raise ValueError("the task text holds no '?' to insert the "
                         "demonstration before")
    return f"{head.rstrip()} ; {input_text} -> {reply_text} ?{tail}"
