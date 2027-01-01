"""``glm_universal.runtime.rule_demo_question`` -- hold a rule-demo ask open.

This module measures exactly what ``studies/RULE_DEMO_CONVERSATION_STUDY.md``
declares: an ambiguous ``tool rule demos`` turn leaves a question open naming
the separating input and each tied rule's exact answer; a reply gives a
rational answer or a worked demonstration for that input; the reply is read as
a new demonstration and the question text gains it before ``?``.  The reader
``reasoning.rule_induction_demos`` does all rule reading; this layer carries
the ask and reads the reply.

*Created 1 January 2027 (Phase 575: implementation of RULE_DEMO_CONVERSATION_STUDY,
declared before this module existed; committed as 45eebedb).*
"""

from __future__ import annotations

from pathlib import Path
from typing import Any, Dict, List, Optional, Tuple

from ..reasoning import exactness as _exactness
from ..reasoning import rule_induction_demos as rid
from ..reasoning import timed_question as tq

__all__ = [
    "KIND", "KEY", "TOOL_PREFIX", "EXACT_FILES", "is_rule_demo_question",
    "question_from_text", "parse_reply", "append_demo",
    "exactness_report", "rule_demo_question_report",
]

#: The question record's kind and key.
KIND = "rule_demo"
KEY = "rule_demo_ask"

#: The text prefix of the tool whose refusal can hold a rule-demo question.
TOOL_PREFIX = "tool rule demos "

#: The modules the exactness check reads.
EXACT_FILES: Tuple[str, ...] = (
    "reasoning/rule_induction_demos.py",
    "runtime/conversation.py",
    "runtime/rule_demo_question.py",
)

#: The declared ambiguous turns and their replies (cases A-F).
BINARY_TURN = "tool rule demos 0, 0 -> 0 ? 2, 2"
UNARY_TURN = "tool rule demos 0 -> 0 ? 5"


def is_rule_demo_question(record: Optional[object]) -> bool:
    """Whether ``record`` is a rule-demo question record."""
    return isinstance(record, dict) and record.get("kind") == KIND


def _split_task(arg: str) -> Optional[Tuple[List[str], str]]:
    """The demonstrations and the new pair of a ``tool rule demos`` text."""
    text = str(arg).strip()
    if "!" in text:
        text = text.split("!", 1)[0].strip()
    if "?" not in text:
        return None
    left, right = text.rsplit("?", 1)
    demonstrations = [part.strip() for part in left.split(";")
                      if part.strip()]
    pair = right.strip()
    if not demonstrations or not pair:
        return None
    return demonstrations, pair


def question_from_text(text: str) -> Optional[Dict[str, object]]:
    """The rule-demo question a refused ``tool rule demos`` turn leaves open.

    Returns the record only when ``reasoning.rule_induction_demos.work_out``
    reads the text as an ``ambiguity`` refusal with a non-empty ``ask_for``.
    """
    stripped = str(text).strip()
    if not stripped.startswith(TOOL_PREFIX):
        return None
    split = _split_task(stripped[len(TOOL_PREFIX):])
    if split is None:
        return None
    demonstrations, pair = split
    got = rid.work_out(demonstrations, pair)
    if str(got.get("precondition")) != "ambiguity":
        return None
    ask = got.get("ask_for") or {}
    asked_input = str(ask.get("input", ""))
    answers = {str(name): str(value)
               for name, value in (ask.get("answers") or {}).items()}
    if not asked_input or not answers:
        return None
    return {"kind": KIND, "key": KEY, "input": asked_input,
            "answers": answers,
            "tied": [str(name) for name in got.get("tied") or []],
            "demonstrations": list(demonstrations), "pair": pair,
            "text": str(got.get("text", "")), "options": [], "others": []}


def _same_input(text: str, asked_input: str) -> bool:
    """Whether ``text`` names the same input as the asked input."""
    if "," in asked_input:
        return rid.parse_inputs(text) == rid.parse_inputs(asked_input)
    return rid.parse_unary_input(text) == rid.parse_unary_input(asked_input)


def parse_reply(record: Optional[object], text: str) -> Optional[str]:
    """One reply as the canonical demonstration for the asked input, or ``None``.

    Accepted: a rational answer for the asked input, or a worked demonstration
    ``<input> -> <answer>`` whose input is the asked input.
    """
    if not is_rule_demo_question(record):
        return None
    asked_input = str(dict(record)["input"])
    said = tq.bare_reply(str(text))
    if "->" in said:
        left, right = said.split("->", 1)
        if not _same_input(left.strip(), asked_input):
            return None
        rendered = rid.parse_answer(right)
    else:
        rendered = rid.parse_answer(said)
    if rendered is None:
        return None
    return f"{asked_input} -> {rendered}"


def append_demo(asked: str, record: Optional[object], reply: str) -> str:
    """``asked`` with the demonstration ``reply`` inserted before the last ``?``."""
    if not is_rule_demo_question(record):
        raise ValueError("the record is not a rule-demo question")
    text = str(asked)
    head, sep, tail = text.rpartition("?")
    if not sep:
        raise ValueError("the task text holds no '?' to insert the "
                         "demonstration before")
    return f"{head.rstrip()} ; {reply} ?{tail}"


def _turn(conv, text: str) -> Dict[str, object]:
    """Ask one turn and read its solution and open question."""
    solution = conv.ask(text)
    turn = conv.turns[-1]
    return {
        "ok": bool(solution.ok),
        "answer": str(solution.answer),
        "asked": turn.asked,
        "question": dict(turn.question) if turn.question else None,
        "solution": solution,
    }


def _asked_cases(session) -> Dict[str, Any]:
    """Run the declared cases A-F through conversations."""
    from .conversation import Conversation

    # Case A: the ambiguous binary turn leaves its question open.
    conv = Conversation(session=session)
    a = _turn(conv, BINARY_TURN)
    qa = a["question"]
    record = qa if is_rule_demo_question(qa) else None
    case_a = {
        "refused": not a["ok"],
        "kind": bool(record),
        "input": record["input"] if record else "",
        "answers": record["answers"] if record else {},
        "tied": record["tied"] if record else [],
    }

    # Case B: a worked-demonstration reply settles the ask.
    conv = Conversation(session=session)
    _turn(conv, BINARY_TURN)
    b = _turn(conv, "1, 1 -> 2")
    bare = parse_reply(record, "2") if record else None
    full = parse_reply(record, "1, 1 -> 2") if record else None
    case_b = {
        "answered": b["ok"],
        "answer": b["answer"],
        "rewritten": b["asked"],
        "rule": "add" if "add" in b["answer"] else "",
        "value": "4" if "= 4" in b["answer"] else "",
        "bare_canonical": bare == full == "1, 1 -> 2",
    }

    # Case C: a reply that still ties asks again, then a second reply settles.
    conv = Conversation(session=session)
    _turn(conv, BINARY_TURN)
    c1 = _turn(conv, "1, 1 -> 1")
    q1 = c1["question"] if is_rule_demo_question(c1["question"]) else None
    c2 = _turn(conv, "1, 2 -> 2")
    case_c = {
        "still_refused": not c1["ok"],
        "next_input": q1["input"] if q1 else "",
        "answered": c2["ok"],
        "answer": c2["answer"],
        "rule": "multiply" if "multiply" in c2["answer"] else "",
        "value": "4" if "= 4" in c2["answer"] else "",
    }

    # Case D: a reply that fits no tied rule keeps the reader's law refusal.
    conv = Conversation(session=session)
    _turn(conv, BINARY_TURN)
    d = _turn(conv, "1, 1 -> 7")
    case_d = {
        "refused": not d["ok"],
        "law": "no declared operation fits" in d["answer"],
        "no_answer": "= 4" not in d["answer"] and "= 2" not in d["answer"],
    }

    # Case E: an off-input or malformed reply is refused by the question
    # layer and the ask stays open for the next valid reply.
    conv = Conversation(session=session)
    _turn(conv, BINARY_TURN)
    off = parse_reply(record, "2, 2 -> 4") if record else None
    bad = parse_reply(record, "blue") if record else None
    _turn(conv, "blue")
    e = _turn(conv, "1, 1 -> 2")
    case_e = {
        "off_input_refused": off is None,
        "malformed_refused": bad is None,
        "open_after": e["ok"] and "= 4" in e["answer"],
    }

    # Case F: the unary read asks and the reply settles it.
    conv = Conversation(session=session)
    f0 = _turn(conv, UNARY_TURN)
    qf = f0["question"] if is_rule_demo_question(f0["question"]) else None
    f1 = _turn(conv, "1 -> 2")
    case_f = {
        "refused": not f0["ok"],
        "input": qf["input"] if qf else "",
        "answers": qf["answers"] if qf else {},
        "answered": f1["ok"],
        "answer": f1["answer"],
        "rule": "double" if "double" in f1["answer"] else "",
        "value": "10" if "= 10" in f1["answer"] else "",
    }
    return {"A": case_a, "B": case_b, "C": case_c, "D": case_d,
            "E": case_e, "F": case_f}


def _unchanged_case(session) -> Dict[str, Any]:
    """Run case G: standalone tool text and the colour and timed replies."""
    from . import colour_question as cq
    from .conversation import _match_reply, reply_rewrite

    standalone = session.ask(BINARY_TURN)
    reader_text = rid.work_out(["0, 0 -> 0"], "2, 2")["text"]
    colour_record = {"kind": "colour_grid", "input": "100/000"}
    timed_record = {"kind": "yes_no", "key": "word", "text": "is it?",
                    "options": [{"reply": "yes", "text": "yes"},
                                {"reply": "no", "text": "no"}], "others": []}
    asked = "tool induce 0/0 -> 1/1 ? 0/0"
    return {
        "standalone_refused": not bool(standalone.ok),
        "standalone_text": str(standalone.answer).endswith(reader_text),
        "colour_reply": (_match_reply(colour_record, "100001/000000")
                         == "100001/000000"
                         == cq.parse_reply("100001/000000")),
        "colour_rewrite": (_match_reply(colour_record, "100001/000000")
                           is not None
                           and reply_rewrite(asked, colour_record,
                                             "100001/000000")
                           == cq.append_demo(asked, "100/000",
                                             "100001/000000")),
        "timed_reply": _match_reply(timed_record, "no") == "no",
    }


def exactness_report() -> Dict[str, Any]:
    """Float-site scan for the changed and read modules."""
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


def _marks(cases: Dict[str, Any], unchanged: Dict[str, bool],
           exactness: Dict[str, Any]) -> Dict[str, bool]:
    """Compute marks R1-R5 from the measured report."""
    a, b, c, d = (cases["A"], cases["B"], cases["C"], cases["D"])
    e, f = cases["E"], cases["F"]
    r1 = (a["refused"] and a["kind"]
          and a["input"] == "1, 1"
          and a["answers"] == {"add": "2", "subtract": "0",
                               "reverse subtract": "0", "multiply": "1",
                               "average": "1"}
          and a["tied"] == ["add", "subtract", "reverse subtract",
                            "multiply", "average"]
          and f["refused"] and f["input"] == "1"
          and f["answers"] == {"double": "2", "halve": "1/2", "square": "1",
                               "cube": "1", "negate": "-1"})
    r2 = (b["answered"] and b["rule"] == "add" and b["value"] == "4"
          and b["bare_canonical"]
          and b["rewritten"] == "tool rule demos 0, 0 -> 0 ; 1, 1 -> 2 ? 2, 2"
          and c["still_refused"] and c["next_input"] == "1, 2"
          and c["answered"] and c["rule"] == "multiply" and c["value"] == "4"
          and f["answered"] and f["rule"] == "double" and f["value"] == "10")
    r3 = (d["refused"] and d["law"] and d["no_answer"]
          and e["off_input_refused"] and e["malformed_refused"]
          and e["open_after"])
    r4 = (all(bool(v) for v in unchanged.values())
          and bool(exactness["passed"]))
    return {"R1": bool(r1), "R2": bool(r2), "R3": bool(r3), "R4": bool(r4),
            "R5": bool(r1 and r2 and r3 and r4)}


def rule_demo_question_report() -> Dict[str, Any]:
    """Full report: declared cases A-G, exactness and marks R1-R5."""
    from .session import GeometricSession
    session = GeometricSession()
    cases = _asked_cases(session)
    unchanged = _unchanged_case(session)
    exactness = exactness_report()
    report: Dict[str, Any] = {
        "study": "RULE_DEMO_CONVERSATION_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "45eebedb",
            "note": "study manifest committed before the question layer existed",
        },
        "binary_turn": BINARY_TURN,
        "unary_turn": UNARY_TURN,
        "cases": cases,
        "unchanged": unchanged,
        "exactness": exactness,
    }
    report["marks"] = _marks(cases, unchanged, exactness)
    return report
