"""``glm_universal.runtime.router`` -- one question path to every surface.

*Last altered 2 January 2027 (Phase 616, DIMENSION_DERIVATION_STUDY: the natural-language composition reader is skipped only when the text has a dimension shape and the typed planner answers it with a licensed `dimension-derive` plan; every other composition question and both no-plan refusal controls keep the composition reader and their current answers).*

*Last altered 2 January 2027 (Phase 615, TYPED_PLANNER_ORDINARY_STUDY: an answered derivation-law reading goes to the typed planner before the frames surface, so the seven derivation-law operations carry a typed `law-derivation` plan and `derive` faculty; a refused law reading stays on the frames surface unchanged).*

*Last altered 31 December 2026 (Phase 537: the phrased-tool path also consults
`toolbox.rule_demo_request`, so a question that carries arithmetic worked
demonstrations and a `?` request reaches `tool rule demos` with no phrase
opening; kept only if the tool answers, so no earlier answer moves).*

*Last altered 28 December 2026 (T9 Stage 2/3: the four declared follow-up
shapes -- `describe them all`, `field X of each of them`, `which of them has
the largest/smallest X`, `add the two answers` -- go to the session's typed
state first when the state holds their antecedent, and every routed verdict
is recorded as the next typed turn).*

*Last altered 15 December 2026 (Phase 302: the planner path first asks
``reasoning.nl_composition`` for the definition and composition shapes it
owns; every other text falls through to the typed planner and grammar
unchanged, and a named refusal from the meaning reader is returned as the
verdict).*

*Last altered 15 December 2026 (a question a school form reads, or half reads,
goes to the typed planner before the symbolic frames, so quadratic roots use
the `school` frame instead of the symbolic surface).*

*Last altered 14 December 2026 (Phase 277, `BUILD_ORDER.md` #4: a question that
names a squared distance and brackets two points is answered by the typed
planner's geometry law -- *what is the squared distance from (0, 3) to (4, 0)*
-- consulted after the planner, the grammar, the stepwise planner and the
phrased tools refused, and kept only if the law answers).*

*Last altered 12 December 2026 (a ``tool source`` question asked in English
keeps the register's refusal, so an ambiguous name shows the files that write
it).*

*Last altered 31 October 2026 (repository check: text the lookup kinds
``corpus``, ``study`` and ``sequence`` claim is sent to the planner before
the frames are consulted).*

The rule
--------
The surfaces of :data:`glm_universal.runtime.toolbox.SURFACES` are tried in
order.  Each either **reads** the text -- and then its answer or its refusal
is the verdict -- or does not read it, and the next is tried.  The last, the
typed planner followed by the grammar, reads everything, so every text gets
exactly one verdict from exactly one surface, and the verdict names it.

``RequestProject/GLM/ConnectedMachine.lean`` proves what makes this safe:
a surface placed in front of the planner changes the verdict only for text
it reads (``route_cons_none``), and adding a surface at the end never changes
a verdict an earlier surface gave (``route_append_of_some``).  So the claim
"the router leaves the planner's answers alone" is a count of which declared
questions each early surface reads, and :func:`connected_report` takes it.

The readers
-----------
``toolbox``      text that starts with ``tool`` or is ``tools``;
``reverse``      text that starts with a reverse Three Column Thinking
                 operation (``say:``, ``entails:``, ``solve for x:``, ...);
                 every prefix carries a colon, so no dialect program and no
                 planner question begins with one; ``relay:`` hands the
                 answer's column 2 to the planner and reads its answer back
                 (:mod:`glm_universal.runtime.reverse_relay`);
``python``       text that parses as Python **and** loads only bound names --
                 names it assigns, dialect builtins, or names the dialect
                 refuses by name.  *what is 2 + 2* parses (a comparison of
                 ``what`` with ``2 + 2``) and is not read: ``what`` is unbound;
                 Since Phase 88 it also reads a question about a Python
                 expression in a declared frame -- *what does `E` return*,
                 *is `E` true* (:func:`glm_universal.runtime.planner_bridge.
                 frame_of`) -- and hands the dialect the runtime's bridge,
                 so ``derive``, ``ask`` and ``solve`` answer;
``frames``       a question one of the declared question frames of
                 :mod:`glm_universal.runtime.question_frames` reads (Phase
                 89: the outside question sets' kinds -- the agree channel
                 at a floor, declared error weights, Routh cubics, entropies
                 of rational distributions, ...); every reading's column-3
                 script is run under ``python3 -I`` before it is output;
``engineering``  a question one of its frames reads;
``planner``      text one of the lookup kinds ``corpus``, ``study`` or
                 ``sequence`` claims (:mod:`glm_universal.runtime.
                 lookup_kinds`), before any frame is consulted -- *what does
                 FOLD_MACHINE_STUDY depend on* is a question about a study,
                 not about a Lean declaration (added 31 October 2026); and
                 everything else.  When the planner and the grammar both
                 refuse, the stepwise planner
                 (:mod:`glm_universal.runtime.stepwise`) reads the text as a
                 chain of planner steps -- composition, goals over the
                 formula wheels, narratives -- and its verdict stands; it is
                 never consulted on text the planner answered.  A question
                 that names a squared distance and brackets two points of
                 exact coordinates is handed to :func:`reasoning.
                 derivation_planner.ask_geometry`, whose law answers it
                 exactly (:func:`_geometry`).

Exact, deterministic, float-free; no surface is given text another surface
read.
"""

from __future__ import annotations

import ast
import re
from dataclasses import dataclass, field
from typing import Dict, List, Mapping, Optional, Sequence, Set, Tuple

from . import toolbox as tb

__all__ = ["Routed", "python_reads", "reader_of", "route", "ask_routed",
           "connected_report", "ORDER"]

#: Phase 88 (``studies/PLANNER_LOOP_STUDY.md``): the python surface hands
#: the dialect the runtime's bridge, so ``derive``, ``ask`` and ``solve``
#: answer.  Switched off only by the round's own control.
BRIDGE = True

#: Phase 88, candidate I2: a question about a Python expression in a declared
#: frame (*what does `E` return*) is read by the python surface.
FRAMES = True

#: Phase 89 (``studies/QUESTION_SET_B_STUDY.md``): the declared question
#: frames of :mod:`glm_universal.runtime.question_frames` read the outside
#: question sets' kinds of question, each answer gated by its column-3 script.
QUESTION_FRAMES = True

#: The surfaces in the order they are tried.
ORDER: Tuple[str, ...] = tuple(s.name for s in tb.SURFACES)


# ===========================================================================
# 1.  THE PYTHON READER
# ===========================================================================

def _bound_names(tree: ast.AST) -> Set[str]:
    out: Set[str] = set()
    for node in ast.walk(tree):
        if isinstance(node, ast.Name) and isinstance(node.ctx,
                                                     (ast.Store, ast.Del)):
            out.add(node.id)
        elif isinstance(node, ast.arg):
            out.add(node.arg)
        elif isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef,
                               ast.ClassDef)):
            out.add(node.name)
        elif isinstance(node, ast.alias):
            out.add((node.asname or node.name).split(".")[0])
        elif isinstance(node, ast.ExceptHandler) and node.name:
            out.add(node.name)
        elif isinstance(node, (ast.MatchAs, ast.MatchStar)) and node.name:
            out.add(node.name)
        elif isinstance(node, ast.MatchMapping) and node.rest:
            out.add(node.rest)
    return out


def python_reads(text: str) -> bool:
    """Whether the Python dialect reads ``text``: it parses, it is not a
    bare name, and every name it loads is bound."""
    from ..reasoning import python_speech as sp
    try:
        tree = ast.parse(text)
    except (SyntaxError, ValueError):
        return False
    if not tree.body:
        return False
    only = tree.body[0] if len(tree.body) == 1 else None
    if (isinstance(only, ast.Expr)
            and isinstance(only.value, (ast.Name, ast.Attribute))):
        return False
    known = (set(sp.BUILTINS) | set(sp.FLOAT_NAMES)
             | set(sp.NONDETERMINISTIC_NAMES)
             | set(sp.NONDETERMINISTIC_MODULES) | {"True", "False", "None"})
    bound = _bound_names(tree) | known
    loaded = {n.id for n in ast.walk(tree)
              if isinstance(n, ast.Name) and isinstance(n.ctx, ast.Load)}
    return loaded <= bound


def reader_of(text: str) -> str:
    """The surface that reads ``text``: the first in :data:`ORDER`."""
    from ..engineering import speak as es
    from ..reasoning import reverse_tct as rv
    if tb.reads_tool(text):
        return "toolbox"
    if rv.reads(text):
        return "reverse"
    if python_reads(text):
        return "python"
    # 31 October 2026 (repository check): a text a lookup kind claims goes
    # to the planner, whose rule 0 reads it, before a frame can take it.
    from .lookup_kinds import claimed_kind
    if claimed_kind(text) in ("corpus", "study", "sequence"):
        return "planner"
    #  A school form (or a half-read one) belongs to the typed planner's
    #  `school` frame, before a symbolic frame can claim the same wording.
    from ..reasoning import school_forms as sf
    if sf.read(text) is not None or sf.read_half(text) is not None:
        return "planner"
    if FRAMES:
        from .planner_bridge import frame_of
        if frame_of(text) is not None:
            return "python"
    #  Phase 615: an answered derivation-law reading belongs to the typed
    #  planner's `law-derivation` frame (same reading, same gate, with a
    #  plan); a refused law reading stays on the frames surface unchanged.
    from . import semantic_plan as sp
    if sp.law_question_answered(text):
        return "planner"
    if QUESTION_FRAMES:
        from . import question_frames as qf
        if qf.reads(text):
            return "frames"
    if es.answer(text)[0] != "unread":
        return "engineering"
    return "planner"


# ===========================================================================
# 2.  THE ROUTE
# ===========================================================================

@dataclass
class Routed:
    """One verdict, and the surface that gave it."""

    surface: str
    answered: bool
    text: str
    solution: object = None
    payload: object = None
    faculty: str = ""

    def as_dict(self) -> Dict[str, object]:
        return {"surface": self.surface, "answered": self.answered,
                "text": self.text, "faculty": self.faculty}


#: The declared follow-up shapes the typed state answers first.
_TYPED_END = {
    "largest": "largest", "highest": "largest", "maximum": "largest",
    "greatest": "largest", "biggest": "largest",
    "smallest": "smallest", "lowest": "smallest", "minimum": "smallest",
    "least": "smallest"}
_TYPED_MANY = re.compile(
    r"^(?:describe|show)\s+(?:them\s+all|all\s+of\s+them|each\s+of\s+them|"
    r"every\s+one\s+of\s+them)$", re.I)
_TYPED_FIELD = re.compile(
    r"^field\s+([A-Za-z][A-Za-z0-9_]*)\s+(?:of|for)\s+"
    r"(?:each\s+of\s+them|all\s+of\s+them|them\s+all|"
    r"each\s+one\s+of\s+them|every\s+one\s+of\s+them)$", re.I)
_TYPED_EXTREMUM = re.compile(
    r"^which(?:\s+one)?\s+of\s+them\s+(?:has|have)\s+the\s+"
    r"(largest|smallest|highest|lowest|maximum|minimum|greatest|least|"
    r"biggest)\s+([A-Za-z][A-Za-z0-9_]*)$", re.I)
_TYPED_SUM = ("add the two answers", "add both answers",
              "the sum of the two answers", "the sum of both answers")


def _typed_shape(text: str):
    """The declared typed follow-up ``text`` asks, or ``None``."""
    s = re.sub(r"\s+", " ", text.strip()).rstrip("?.!").strip().lower()
    if _TYPED_MANY.match(s):
        return "many", None
    found = _TYPED_FIELD.match(s)
    if found:
        return "field", found.group(1)
    found = _TYPED_EXTREMUM.match(s)
    if found:
        return "extremum", (_TYPED_END[found.group(1)], found.group(2))
    if s in _TYPED_SUM:
        return "sum", None
    return None


def _typed_follow_up(session, text: str) -> Optional[Routed]:
    """Answer a declared follow-up from the session's typed turns.

    Consulted first, and kept only when the typed state holds the antecedent
    the shape needs, so every older route stays unchanged.
    """
    if session is None:
        return None
    follow_up = getattr(session, "typed_follow_up", None)
    if follow_up is None:
        return None
    shape = _typed_shape(text)
    if shape is None:
        return None
    result = follow_up(shape[0], text, shape[1])
    if result is None:
        return None
    ok = bool(result.get("ok"))
    return Routed("planner", ok, str(result.get("detail", "")),
                  payload=result, faculty="derive" if ok else "refusal")


def route(session, text: str) -> Routed:
    """Give ``text`` to the first surface that reads it."""
    typed = _typed_follow_up(session, text)
    if typed is not None:
        return typed
    before = (getattr(session, "typed_state", None)
              if session is not None else None)
    routed = _route_surface(session, text)
    after = (getattr(session, "typed_state", None)
             if session is not None else None)
    if before is not None and after is before:
        recorder = getattr(session, "record_routed_turn", None)
        if recorder is not None:
            recorder(text, routed)
    return routed


def _route_surface(session, text: str) -> Routed:
    """Give ``text`` to the first surface that reads it."""
    surface = reader_of(text)
    if surface == "toolbox":
        got = tb.run_tool(text)
        return Routed("toolbox", got.ok, got.text, payload=got,
                      faculty="address" if got.ok else "refusal")
    if surface == "reverse":
        from .reverse_relay import answer_any
        a = answer_any(text, session)
        body = (f"{a.verdict}: {a.sentence}" if a.answered
                else f"refused: {a.refusal}: {a.reason}")
        if not a.answered:
            handed = _handover(text, f"reverse refused {a.refusal}")
            if handed is not None:
                return handed
        return Routed("reverse", a.answered, body, payload=a,
                      faculty="derive" if a.answered else "refusal")
    if surface == "python":
        from .planner_bridge import bridge_for, speak_text
        p, answered, body = speak_text(
            text, bridge_for(session) if BRIDGE else None)
        return Routed("python", answered, body, payload=p,
                      faculty="derive" if answered else "refusal")
    if surface == "frames":
        from . import question_frames as qf
        rd = qf.read(text)
        return Routed("frames", rd.answered, rd.body(), payload=rd,
                      faculty="derive" if rd.answered else "refusal")
    if surface == "engineering":
        sol = session.ask_engineering(text)
        return Routed("engineering", bool(sol.ok), sol.answer, solution=sol,
                      faculty=str((sol.payload or {}).get("faculty", ""))
                      if sol.ok else "refusal")
    # Phase 302: the wider natural-language definition composition reads the
    # harvested meanings first, only for the shapes it owns (a definition,
    # relation, unit, dimension, contextual measure or named refusal).  Every
    # other text falls through to the planner and grammar unchanged.
    # Phase 616: a dimension question that the typed planner answers with a
    # licensed `dimension-derive` plan goes to the planner; every other
    # composition question keeps the natural-language reader as before.
    from . import semantic_plan as sp
    if (not sp.dimension_derivation_answered(session, text)
            and " than " not in f" {text.strip().lower()} "):
        from ..reasoning import nl_composition as nl
        definition_solution = nl.ask(session, text)
        if definition_solution is not None:
            return Routed("planner", bool(definition_solution.ok),
                          definition_solution.answer,
                          solution=definition_solution,
                          payload=definition_solution.payload,
                          faculty="derive" if definition_solution.ok else "refusal")
    from .parser import QueryError
    try:
        sol = session.ask_planned(text)
        refused = None if sol.ok else sol
    except QueryError as exc:
        sol, refused = None, exc
    if sol is not None and not sol.ok and (sol.payload or {}).get(
            "named_refusal"):
        return Routed("planner", False, sol.answer, solution=sol,
                      payload=sol.payload, faculty="refusal")
    if refused is not None or sol is None:
        stepped = _stepwise(session, text)
        if stepped is not None and stepped.answered:
            return stepped
        phrased = _phrased_tool(text)
        if phrased is not None:
            return phrased
        geometry = _geometry(text)
        if geometry is not None:
            return geometry
        proposed = _cent_methods(text)
        if proposed is not None:
            return proposed
        if stepped is not None:
            return stepped
    if sol is None:
        return Routed("planner", False, f"refused: {refused}",
                      faculty="refusal")
    return Routed("planner", bool(sol.ok), sol.answer, solution=sol)


def _handover(text: str, why: str) -> Optional[Routed]:
    """A refusal handed to the frame that can read the same words
    (sharpening pass): ``solve for x: x^3 + p*x = q`` is the reverse
    surface's prefix, but its body is algebra the dialect does not hold.
    Consulted only after a refusal, and kept only if it answers, so it
    never changes an answer a surface gave."""
    from . import question_frames as qf
    from .symbolic_frames import canonical
    if canonical(text) is None:
        return None
    rd = qf.read(text)
    if rd is None or not rd.answered:
        return None
    rd.column2 = f"handed over ({why}); " + rd.column2
    return Routed("frames", True, rd.body(), payload=rd, faculty="derive")


def handed_surface(text: str, surface: str) -> str:
    """The surface whose verdict is shown for ``text``: ``surface`` itself,
    unless it is the reverse surface, it refuses, and :func:`_handover`
    answers (the command line asks this so that it prints what
    :func:`route` returns)."""
    if surface != "reverse":
        return surface
    from .symbolic_frames import canonical
    if canonical(text) is None:
        return surface
    from .reverse_relay import answer_any
    if answer_any(text, None).answered:
        return surface
    return "frames" if _handover(text, "reverse refused") is not None \
        else surface


def _geometry(text: str) -> Optional[Routed]:
    """An ordinary question about a squared distance, answered by the law
    (Phase 277): consulted only after the planner, the grammar, the stepwise
    planner and the phrased tools refused, so it never changes an answer a
    surface gave.

    The reading is the typed planner's: the premises are written from the
    two bracketed points, and the declared law checks the dimension, the
    data, the units and the unknowns in their declared order before it
    computes (:func:`glm_universal.reasoning.derivation_planner.ask_geometry`).

    **The one exception to the no-second-refusal rule, declared (Phase 278).**
    When the reading takes the text and the law refuses it -- two points of
    different lengths, say -- the law's refusal is the verdict, because it
    names the fault (*the squared distance needs the same coordinates for each
    of two points*), where the planner's *names no carrier* hides it.  A text
    the reading does not take keeps the refusal it already had.
    """
    from ..reasoning.derivation_planner import ask_geometry
    got = ask_geometry(text)
    if got is None:
        return None
    if got["ok"]:
        return Routed("planner", True, str(got["answer"]), faculty="derive")
    return Routed("planner", False, str(got["text"]), faculty="refusal")


def _phrased_tool(text: str) -> Optional[Routed]:
    """An English opening a tool answers (Phase 136): consulted only after
    the planner, the grammar and the stepwise planner refused, and kept only
    if the tool answers, so it never changes an answer and never replaces a
    refusal with another refusal (:data:`toolbox.TOOL_PHRASES`).

    ``tool source`` is the one exception, and it is narrowed to that tool: a
    question that asks which file writes a name is answered by the refusal
    that names the files, so the refusal is kept for it and for nothing else.
    """
    asked = tb.phrase_tool(text)
    if asked is None:
        # Phase 537: a question that carries arithmetic worked demonstrations
        # and a `?` request reaches the rule reader with no phrase opening.
        asked = tb.rule_demo_request(text)
    if asked is None:
        # Phase 137: a question that is one number a tool computes ("the
        # fifth term of the continued fraction of e") is read by the tool
        # values, under the same rule: kept only if the tool answers.
        from . import tool_values as tv
        read = tv.answer_text(text)
        if read is None:
            return None
        said, value, got = read
        return Routed("toolbox", True, f"{said} [read as `{value.tool_text}`"
                      f" with selector {', '.join(map(str, value.selector))}]",
                      payload=got, faculty="derive")
    got = tb.run_tool(asked)
    if not got.ok:
        #  12 December 2026: "which file defines Interval" is answered by the
        #  refusal that names the files, so a source refusal is kept and every
        #  other opening keeps the older rule.
        if asked.startswith("tool source "):
            return Routed("toolbox", False, f"{got.text} [read as `{asked}`]",
                          payload=got, faculty="refusal")
        return None
    return Routed("toolbox", True, f"{got.text} [read as `{asked}`]",
                  payload=got, faculty="derive")


#:  A question asks for a method when one of these words is in it ...
_CENT_ASKS = ("method", "methods", "proposal", "proposals", "implement",
               "implements", "implemented", "implementing", "realise",
               "realises", "realized", "realize", "substrate", "substrates")
#:  ... and one of these says the answer is meant to be a mechanism at all.
_CENT_CONTEXT = ("physical", "physically", "analog", "analogue", "circuit",
                 "circuits", "device", "devices", "hardware", "compute",
                 "computes", "computing", "calculate", "realise", "realize")


def _cent_methods(text: str) -> Optional[Routed]:
    """A request for a computational method, answered by the cent compiler.

    Added 14 November 2026.  Consulted only after the planner, the grammar,
    the stepwise planner and the phrased tools have refused, and kept only if
    the compiler answers, so it never changes an answer a surface gave and
    never replaces one refusal with another (the same non-interference rule as
    :func:`_phrased_tool`).

    The compiler is asked for the declared methods the problem admits; when
    the problem names exactly one primitive (``primitive:sqrt``), it is also
    asked for its ranked proposals for that primitive, and the ranked list is
    printed with each proposal's handoff readiness.  Nothing here writes, and
    the compiler's own gaps are printed with the answer.
    """
    from .. import cent_bridge as cb

    low = text.lower()
    if not any(word in low for word in _CENT_ASKS):
        return None
    if not any(word in low for word in _CENT_CONTEXT):
        return None
    if not cb.available():
        return None
    try:
        payload = cb.discover(text)
    except (cb.CentUnavailable, cb.CentError):
        return None
    methods = payload.get("methods") or ()
    if not payload.get("matched") or not methods:
        return None

    lines = [f"the cent compiler declares {len(methods)} method(s) for this:"]
    for method in methods[:8]:
        lines.append(f"  {method.get('primitive')}: {method.get('name')}")
    if len(methods) > 8:
        lines.append(f"  ... and {len(methods) - 8} more")

    goals = (payload.get("problem") or {}).get("goals") or ()
    primitives = [goal.split(":", 1)[1] for goal in goals
                  if str(goal).startswith("primitive:")]
    proposals = None
    if len(primitives) == 1:
        try:
            proposals = cb.propose(primitives[0], target="glm-reference", top=3)
        except (cb.CentUnavailable, cb.CentError):
            proposals = None
    if proposals is not None:
        ranked = proposals.get("proposals") or ()
        lines.append(f"ranked proposals for {primitives[0]} on glm-reference:")
        if not ranked:
            lines.append("  none: the compiler declined to propose")
        for proposal in ranked:
            handoff = proposal.get("handoff") or {}
            mechanism = (proposal.get("mechanism") or {}).get("id")
            lines.append(f"  rank {proposal.get('rank')}: {mechanism}"
                         f"  [{handoff.get('readiness')}]")
        for gap in (proposals.get("gaps") or ())[:3]:
            lines.append(f"  gap: {gap}")
    for gap in (payload.get("gaps") or ())[:2]:
        lines.append(f"  gap: {gap}")

    return Routed("cent", True, "\n".join(lines),
                  payload={"discovery": payload, "proposals": proposals},
                  faculty="propose")


def _stepwise(session, text: str) -> Optional[Routed]:
    """The planner as the executive of a chain (Phase 72): consulted only
    after the planner and the grammar refused, so it never changes an
    answer they gave (``GLM.StepwisePlanner.fallback_conservative``)."""
    from . import stepwise as sw
    a = sw.answer(session, text)
    if a.verdict == "unread":
        return None
    return Routed("planner", a.answered,
                  a.value if a.answered else a.summary(),
                  solution=sw.chain_solution(a), payload=a,
                  faculty="derive" if a.answered else "refusal")


def ask_routed(session, text: str):
    """:func:`route`, returned as a :class:`~glm_universal.runtime.solution.
    Solution` so the command line renders every surface one way."""
    from .parser import Query
    from .solution import Solution, Step
    r = route(session, text)
    if r.solution is not None:
        return r.solution
    query = Query(raw=text, normalised=text.strip(), kind="unknown",
                  rule=f"router:{r.surface}",
                  trace=(f"router: read by {r.surface}",))
    if r.surface == "python":
        p = r.payload
        steps = tuple(Step("python", a, b) for a, b in
                      zip(p.column1, p.column2)) or (
            Step("python", r.text, r.text),)
    elif r.surface == "frames":
        rd = r.payload
        steps = (Step("column 1", rd.column1, rd.column1),
                 Step("column 2", rd.column2, rd.column2),
                 Step("column 3", rd.script, rd.gate[1] if rd.gate else ""))
    elif r.surface == "reverse":
        a = r.payload
        col2 = list(a.column2) + [""] * len(a.column1)
        steps = tuple(Step("reverse", s, m) for s, m in
                      zip(a.column1, col2)) or (
            Step("reverse", r.text, r.text),)
    else:
        steps = tuple(Step("tool", line, line)
                      for line in r.text.splitlines()[:40])
    return Solution(query=query, kind=f"routed-{r.surface}", answer=r.text,
                    steps=steps, ok=r.answered,
                    error=None if r.answered else r.text,
                    payload={"surface": r.surface, "faculty": r.faculty})


# ===========================================================================
# 3.  THE MEASUREMENT OF THE STUDY'S §2.2 (C1-C4)
# ===========================================================================

def _declared_sets() -> Dict[str, List[str]]:
    from ..evaluation import cognition_heldout as ch
    from ..evaluation import engineering_heldout as eh
    from ..evaluation import python_speech_cases as pc
    from ..evaluation.cases import CASES
    return {
        "contract": [c.question for c in CASES],
        "engineering": [q.question for s in eh.ALL_SETS.values() for q in s],
        "cognition": [q.question for s in (ch.INTERVAL_QUESTIONS,
                                           ch.FRACTION_QUESTIONS,
                                           ch.DIMENSION_QUESTIONS)
                      for q in s],
        #  Every Phase 64 program is a Python program whatever its verdict,
        #  so the census reads the original 26 refusal sources, including the
        #  two Phase 94 answers (``pc.SUPERSEDED_BY_PHASE94``).
        "python": ([s for _, s in pc.VALUE_CASES]
                   + [s for _, s, _ in pc.PHASE64_REFUSAL_CASES]),
    }


def reads_census() -> Dict[str, Dict[str, int]]:
    """Which surface reads each declared question -- the whole of C1 and the
    routing half of C2, by the non-interference rule."""
    out: Dict[str, Dict[str, int]] = {}
    for name, texts in _declared_sets().items():
        counts = {s: 0 for s in ORDER}
        for t in texts:
            counts[reader_of(t)] += 1
        out[name] = counts
    return out


def python_through_router() -> Dict[str, int]:
    """C2, Python half: the routed verdicts against the declared corpus."""
    from ..evaluation import python_speech_cases as pc
    from ..reasoning import python_speech as sp
    value_ok = refusal_ok = 0
    for _, src in pc.VALUE_CASES:
        r = route(None, src)
        if r.surface != "python" or not r.answered:
            continue
        ns, ref = sp._cpython_reference(src)
        value_ok += bool(ns["same"](eval(r.payload.value_literal, ns), ref))
    for _, src, name in pc.REFUSAL_CASES:
        r = route(None, src)
        refusal_ok += (r.surface == "python" and not r.answered
                       and r.payload.refusal == name)
    return {"values": len(pc.VALUE_CASES), "values_ok": value_ok,
            "refusals": len(pc.REFUSAL_CASES), "refusals_ok": refusal_ok}


def engineering_through_router(session) -> Dict[str, int]:
    """C2, engineering half: the routed verdicts scored as the engineering
    study scores them."""
    from ..evaluation import engineering_heldout as eh
    counts = {"correct": 0, "wrong": 0, "refused": 0, "correct-refusal": 0}
    for q in (q for s in eh.ALL_SETS.values() for q in s):
        r = route(session, q.question)
        counts[eh.score_engineering(q, r.answered, r.text)] += 1
    return counts


def tools_census(clock=None) -> Dict[str, object]:
    """C4: every declared tool question, answered, with the fragment.

    The runtime never reads a clock (a trace must be byte-identical between
    runs), so the 60-second budget is checked only when the caller passes
    ``clock``, a function returning nanoseconds; ``tools connected`` passes
    ``time.monotonic_ns``."""
    from ..evaluation.connected_cases import TOOL_QUESTIONS
    rows = []
    for question, fragment in TOOL_QUESTIONS:
        start = clock() if clock is not None else 0
        r = route(None, question)
        elapsed_ns = (clock() - start) if clock is not None else 0
        rows.append({"question": question, "answered": r.answered,
                     "contains": fragment in r.text,
                     "within_budget": elapsed_ns < 60 * 10 ** 9})
    return {"rows": rows, "passed": sum(1 for x in rows if x["answered"]
                                        and x["contains"]
                                        and x["within_budget"]),
            "total": len(rows), "timed": clock is not None}


def connected_report(run_engineering: bool = False) -> Dict[str, object]:
    """The router's measurement, at the size a report can afford: the reads
    census and the Python half of C2; ``run_engineering`` adds the
    engineering half, which needs a session."""
    report: Dict[str, object] = {
        "order": list(ORDER),
        "reads": reads_census(),
        "python": python_through_router(),
        "surfaces": len(tb.SURFACES), "tools": len(tb.TOOLS),
        "study": "studies/CONNECTED_MACHINE_STUDY.md",
        "lean_file": "RequestProject/GLM/ConnectedMachine.lean",
    }
    if run_engineering:
        from .session import GeometricSession
        report["engineering"] = engineering_through_router(GeometricSession())
    return report
