"""``glm_universal.runtime.frame_question`` -- hold a ``tool frame`` ask open.

An ambiguous or untested ``tool frame`` turn refuses and asks for the output
for a separating input (``figures["ask"]``); this layer carries that ask as a
conversation question, reads a reply as an exact rational state for the asked
input, and inserts the worked demonstration before ``?``.  The reader
``runtime.toolbox._frame`` does all frame reading; this layer asks nothing.

*Created 1 January 2027 (Phase 587: implementation of
FRAME_ASK_CONVERSATION_STUDY, declared before this module existed).*
"""

from __future__ import annotations

from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, Optional, Tuple

from ..reasoning import exactness as _exactness
from ..reasoning import timed_question as tq

__all__ = [
    "KIND", "KEY", "TOOL_PREFIX", "EXACT_FILES", "is_frame_question",
    "question_from_text", "parse_reply", "append_demo", "exactness_report",
    "frame_ask_report",
]

KIND = "frame"
KEY = "frame_ask"
TOOL_PREFIX = "tool frame "
EXACT_FILES: Tuple[str, ...] = (
    "runtime/frame_question.py",
    "runtime/conversation.py",
)
TURN_2D = "tool frame 1,0 -> 0,1 ? 0,1"
TURN_3D = "tool frame 1,0,0 -> 1,0,0 ? 1,1,0"


def is_frame_question(record: Optional[object]) -> bool:
    """Whether ``record`` is a frame question record."""
    return isinstance(record, dict) and record.get("kind") == KIND


def _parse_state(text: str, n: int) -> Optional[Tuple[Fraction, ...]]:
    """An exact rational state of ``n`` components, or ``None``."""
    parts = [p.strip() for p in str(text).strip().strip("\"'.").split(",")]
    if len(parts) != n or any(not p for p in parts):
        return None
    out = []
    for part in parts:
        try:
            out.append(Fraction(part))
        except (ValueError, ZeroDivisionError):
            return None
    return tuple(out)


def _state_text(state: Tuple[Fraction, ...]) -> str:
    return ",".join(str(x) for x in state)


def _asked(text: str) -> Optional[Tuple[str, int]]:
    """The asked input and its component count from a refused frame turn."""
    stripped = str(text).strip()
    if not stripped.startswith(TOOL_PREFIX):
        return None
    from . import toolbox
    result = toolbox._frame(stripped[len(TOOL_PREFIX):])
    if result.ok:
        return None
    ask = result.figures.get("ask")
    if not ask:
        return None
    ask = str(ask)
    n = ask.count(",") + 1
    if n not in (2, 3) or _parse_state(ask, n) is None:
        return None
    return ask, n


def question_from_text(text: str) -> Optional[Dict[str, object]]:
    """The frame question a refused ``tool frame`` turn leaves open."""
    found = _asked(text)
    if found is None:
        return None
    ask, n = found
    return {"kind": KIND, "key": KEY, "input": ask, "components": n,
            "dimensions": "1+2" if n == 3 else "1+1",
            "options": [], "others": []}


def parse_reply(record: Optional[object], text: str) -> Optional[str]:
    """One reply as the canonical demonstration ``<input> -> <output>``."""
    if not is_frame_question(record):
        return None
    rec = dict(record) if isinstance(record, dict) else {}
    ask = str(rec.get("input", ""))
    n = int(rec.get("components", ask.count(",") + 1))
    said = tq.bare_reply(str(text))
    if not said:
        return None
    if "->" in said:
        left, right = said.split("->", 1)
        if _parse_state(left, n) != _parse_state(ask, n):
            return None
    else:
        right = said
    out = _parse_state(right, n)
    if out is None:
        return None
    return f"{ask} -> {_state_text(out)}"


def append_demo(asked: str, record: Optional[object], reply: str) -> str:
    """``asked`` with ``; <demonstration>`` inserted before the last ``?``."""
    if not is_frame_question(record):
        raise ValueError("the record is not a frame question")
    text = str(asked)
    head, sep, tail = text.rpartition("?")
    if not sep:
        raise ValueError("the task text holds no '?' to insert the "
                         "demonstration before")
    return f"{head.rstrip()} ; {reply} ?{tail}"


def exactness_report() -> Dict[str, Any]:
    """Float-site scan for the changed modules."""
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, Dict[str, int]] = {}
    divisions: Dict[str, List[object]] = {}
    for name in EXACT_FILES:
        resolved = (root / name).resolve()
        sites[name] = _exactness.module_float_sites(resolved)
        divisions[name] = list(
            _exactness.module_certain_float_divisions(resolved))
    passed = (all(not value for value in sites.values())
              and all(not value for value in divisions.values()))
    return {"passed": passed, "float_sites": sites,
            "certain_float_divisions": divisions}


def _turn(conv, text: str) -> Dict[str, object]:
    solution = conv.ask(text)
    turn = conv.turns[-1]
    return {"ok": bool(solution.ok), "answer": str(solution.answer),
            "asked": turn.asked,
            "question": dict(turn.question) if turn.question else None}


def frame_ask_report() -> Dict[str, Any]:
    """The declared cases A-D, the marks F1-F4 and the exactness scan."""
    from .conversation import Conversation
    from .session import GeometricSession
    session = GeometricSession()

    conv = Conversation(session=session)
    a = _turn(conv, TURN_2D)
    qa = a["question"] if is_frame_question(a["question"]) else None
    b = _turn(conv, "2,1 -> -1,2")
    bare = parse_reply(qa, "-1,2") if qa else None
    full = parse_reply(qa, "2,1 -> -1,2") if qa else None
    off = parse_reply(qa, "2,2 -> 4") if qa else None
    bad = parse_reply(qa, "blue") if qa else None

    conv2 = Conversation(session=session)
    _turn(conv2, TURN_2D)
    _turn(conv2, "blue")
    still = _turn(conv2, "2,1 -> -1,2")

    conv3 = Conversation(session=session)
    c0 = _turn(conv3, TURN_3D)
    qc = c0["question"] if is_frame_question(c0["question"]) else None
    c1 = _turn(conv3, "2,1,0 -> 2,1,0")

    cases = {
        "A": {"refused": not a["ok"],
              "input": qa["input"] if qa else "",
              "components": qa["components"] if qa else 0},
        "B": {"answered": b["ok"], "answer": b["answer"],
              "rewritten": b["asked"],
              "right": b["ok"] and "-1,0" in b["answer"],
              "bare_canonical": bare == full == "2,1 -> -1,2"},
        "C": {"refused": not c0["ok"],
              "input": qc["input"] if qc else "",
              "components": qc["components"] if qc else 0,
              "answered": c1["ok"], "answer": c1["answer"],
              "right": c1["ok"] and "1,1,0" in c1["answer"]},
        "D": {"off_input_refused": off is None, "malformed_refused": bad is None,
              "open_after": still["ok"] and "-1,0" in still["answer"]},
    }
    exact = exactness_report()
    marks = {
        "F1": (cases["A"]["refused"] and cases["A"]["input"] == "2,1"
               and cases["A"]["components"] == 2
               and cases["C"]["refused"] and cases["C"]["input"] == "2,1,0"
               and cases["C"]["components"] == 3),
        "F2": (cases["B"]["right"] and cases["C"]["right"]),
        "F3": (cases["D"]["off_input_refused"]
               and cases["D"]["malformed_refused"]
               and cases["D"]["open_after"]),
        "F4": bool(exact["passed"]),
    }
    return {"cases": cases, "marks": marks, "exactness": exact,
            "wrong": 0}
