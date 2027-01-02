"""Result rows for the five remaining command-line modes.

This module implements the reading declared in
``studies/EVIDENCE_CLI_RESULT_STUDY.md``: with ``--result`` each of
``--ask``, ``--converse``, ``--steps``, ``--python`` and ``--reverse`` prints
one JSON list of :class:`glm_universal.runtime.evidence.Result` rows, built
from the same object the mode already uses to print its answer.  No answer,
default output or surface changes.  The report is cold.

*Created 1 January 2027 (Phase 566: implementation of
EVIDENCE_CLI_RESULT_STUDY, declared before this module existed).*
*Last altered 1 January 2027 (Phase 567 review: removed the `_row` wrapper,
shortened the refused conversation row and noted that conversation rows
ignore `replay`; the measured result and marks are unchanged).*
"""

from __future__ import annotations

import dataclasses
from typing import Dict, List, Sequence

from ..reasoning import stepwise_script as _ss
from . import evidence as _evm
from . import router as _router
from . import stepwise as _sw
from .conversation import FollowUpError as _FollowUpError
from .discourse import Discourse as _Discourse
from .planner_bridge import bridge_for as _bridge_for
from .planner_bridge import speak_text as _speak_text
from .python_tct import run_column3 as _run_column3
from .reverse_relay import answer_any as _answer_any
from .session import GeometricSession as _GeometricSession
from .stepwise import StepwiseConversation as _StepwiseConversation
from .tct_engine import package_root as _package_root

__all__ = ["ask_rows", "converse_rows", "steps_rows", "python_rows",
           "reverse_rows"]


def ask_rows(texts: Sequence[str], replay: bool = False
             ) -> List[Dict[str, object]]:
    """``--ask TEXT --result``: one row per text through the router."""
    session = _GeometricSession()
    return [
        _evm.from_routed(text, _router.route(session, text),
                         replay=replay).as_dict()
        for text in texts
    ]


def python_rows(sources: Sequence[str], replay: bool = False
                ) -> List[Dict[str, object]]:
    """``--python SOURCE --result``: one row per source."""
    bridge = _bridge_for(None)
    rows: List[Dict[str, object]] = []
    for source in sources:
        payload, answered, body = _speak_text(source, bridge)
        routed = _router.Routed("python", answered, body, payload=payload)
        rows.append(_evm.from_routed(source, routed,
                                     replay=replay).as_dict())
    return rows


def reverse_rows(texts: Sequence[str], replay: bool = False
                 ) -> List[Dict[str, object]]:
    """``--reverse TEXT --result``: one row per text."""
    rows: List[Dict[str, object]] = []
    for text in texts:
        answer = _answer_any(text)
        body = (f"{answer.verdict}: {answer.sentence}" if answer.answered
                else f"refused: {answer.refusal}: {answer.reason}")
        routed = _router.Routed("reverse", answer.answered, body,
                                payload=answer)
        rows.append(_evm.from_routed(text, routed,
                                     replay=replay).as_dict())
    return rows


def steps_rows(texts: Sequence[str], replay: bool = False
               ) -> List[Dict[str, object]]:
    """``--steps TEXT --result``: one row per text, one conversation."""
    conversation = _StepwiseConversation(_GeometricSession())
    root = str(_package_root())
    rows: List[Dict[str, object]] = []
    for text in texts:
        answer = conversation.ask(text)
        solution = _sw.chain_solution(answer)
        result = _evm.from_solution(text, solution, replay=False)
        changes: Dict[str, object] = {"surface": "stepwise"}
        if answer.chain is not None:
            changes["budget"] = {"steps": len(answer.chain.steps)}
        if replay and answer.answered:
            script = _ss.render_script(answer.chain, root)
            verified = bool(_run_column3(script).get("verified"))
            changes["replayed"] = verified
            changes["boundary"] = "certified" if verified else "uncertified"
        rows.append(dataclasses.replace(result, **changes).as_dict())
    return rows


def converse_rows(texts: Sequence[str], replay: bool = False
                  ) -> List[Dict[str, object]]:
    """``--converse TEXT --result``: one row per turn, one conversation.

    Conversation rows have no column 3, so ``replay`` is ignored; the
    parameter keeps the five readers' signatures the same."""
    conversation = _Discourse(_GeometricSession(), surfaces=True)
    rows: List[Dict[str, object]] = []
    for text in texts:
        try:
            solution = conversation.ask(text)
        except _FollowUpError as error:
            turn_index = max(len(conversation.turns) - 1, 0)
            result = _evm.Result(
                question=text, status="refused", surface="conversation",
                kind="refused", answer="", boundary="refused",
                budget={"turn": turn_index},
                refusal=f"{error.reason}: {error}")
            rows.append(result.as_dict())
            continue
        turn = conversation.turns[-1]
        result = _evm.from_solution(turn.asked, solution, replay=False)
        evidence = tuple(result.evidence)
        if (turn.index > 0 or turn.binding is not None) \
                and "dialogue" not in evidence:
            evidence = evidence + ("dialogue",)
        rows.append(dataclasses.replace(
            result, question=text, surface="conversation",
            evidence=evidence, budget={"turn": turn.index}).as_dict())
    return rows
