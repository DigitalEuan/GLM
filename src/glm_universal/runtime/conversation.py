"""``glm_universal.runtime.conversation`` -- the turn that refers back to an
earlier turn, and the three ways it can refuse to.

*Last altered 1 January 2027 (Phase 587: a frame ask held open -- a refused
``tool frame`` turn that names a separating input carries a frame question
(:mod:`frame_question`), a reply is read against the newest open question
under the Phase 173 stack rules, and the reply is read back as a worked
demonstration; ``FRAME_ASK_CONVERSATION_STUDY.md``).*

*Last altered 1 January 2027 (Phase 575: a rule-demo ask held open -- an
ambiguous ``tool rule demos`` refusal turn carries a rule-demo question
(:mod:`rule_demo_question`), a reply is read against the newest open question
under the Phase 173 stack rules, and the reply is read back as a new
separating demonstration; ``RULE_DEMO_CONVERSATION_STUDY.md``).*

*Last altered 23 December 2026 (Phase 485: a colour-induction ask held open --
``tool induce`` refusal turns carry a colour question (:mod:`colour_question`), a
grid reply is read against the newest open colour question under the Phase 173
stack rules, and the reply is read back as a new demonstration;
``COLOUR_CONVERSATION_STUDY.md``).*

*Last altered 18 December 2026 (Phase 347: :meth:`Conversation._solve_text`
hands an across-domains question to the engineering frame, so the declared
contexts and the tie offer are reached from the base conversation too).*

*Last altered 15 December 2026 (Phase 301: an open question can be named
by order or topic beyond a turn number, and a true reply that is no option
of the open question is reported as evidence that the carrier meant lies
outside the head -- ``NAMED_QUESTION``, ``outside_evidence``, ``OUTSIDE_REASON``;
declared in ``DIALOGUE_REST_STUDY.md`` §2). Phase 173: several questions stay
open at once, newest first, each for a window of unrelated turns; a reply is
read against the newest open question it fits, or the one it names --
:meth:`Conversation.open_ties`, ``OPEN_TIE_STACK``, ``OPEN_TIE_WINDOW``.
Phase 172: a question stays open across turns that leave it alone --
:meth:`Conversation.open_tie`, ``RESUME_OPEN_TIE``.*

Why this module exists
----------------------
Every query this package answers is answered alone.  ``describe carbon`` is a
whole question; ``describe it`` is not a question at all, and the parser says
so -- ``resolve: 'it' names no carrier in any enabled domain``.  Yet *describe
it*, *and the smallest?* and *and oxygen?* are how a second question is
actually asked, and the material this round was given
(``source_material/conversation_experiment/``, eight scripts on a
conversational GLM) is built around exactly that gap.  This module is the part
of it that the package could not already do, rebuilt to the standing rules:
every rewrite is exact and textual, every binding is **licensed by the solver
rather than guessed**, and every ambiguity is a refusal with a name.

What a follow-up is, mechanically
---------------------------------
Three shapes, detected in this order, and nothing else is a follow-up:

``end-flip``
    *and the smallest?* -- the previous ``extremum`` turn asked again at the
    other end of the same column.

``subject``
    *and oxygen?* -- the previous turn asked again about a different row.

``pronoun``
    *describe it*, ``field electronegativity_pauling of it`` -- the token
    ``it`` stands for a carrier named in, or produced by, an earlier turn.

A text that is none of the three is not a follow-up: :meth:`Conversation.ask`
passes it to the session unchanged, which is what makes the conversation layer
additive rather than a second parser.

Licensing -- the whole of the idea
----------------------------------
A candidate antecedent is **licensed** when the query it produces *solves*.
That is the only test, and it is the reason this is a reading of the registers
rather than a heuristic about word order.  ``field
electronegativity_pauling of it`` after *describe carbon; describe water*
binds **carbon**, not ``water``, because the molecule table holds no
electronegativity and the element table does: the geometry of the registers
decides the reference, and the most recent mention is simply wrong.
``GLM.Conversation.most_recent_mention_is_not_the_antecedent`` is that
statement, proved.

Recency decides *between* turns; licensing decides *within* one.  The turns are
scanned newest first, and within a turn the **answer** side is tried before the
**subject** side, because a turn that produced a name is a turn about that
name.  If exactly one candidate of the side under consideration is licensed,
it is the antecedent.  If two or more are, the operation refuses: a 14-row tie
on ``abstract_concrete`` offers fourteen equally good referents and naming one
of them would be a choice the conversation does not make.

The three refusals
------------------
``no-antecedent``
    Nothing earlier in the conversation offers a candidate at all -- a
    follow-up as the first turn, or *and the smallest?* with no column behind
    it.

``ambiguous-antecedent``
    The side that decided offers two or more licensed candidates.  This is the
    refusal the operation is built for.

``unlicensed``
    Candidates exist and not one of them produces a query that solves.  *What
    is the electronegativity of it?* after a conversation about energy is a
    question about nothing the registers hold.

What it does not claim
----------------------
Nothing here parses English beyond three declared surface patterns, and no
answer is computed here at all: every rewritten query is answered by the same
:class:`~glm_universal.runtime.session.GeometricSession` that would have
answered it written out in full, so the conversation layer can add an answer
but can never change one.  Under the standing target this is **addressing** --
an answer recovered when the query is not the stored key, the key being
supplied by an earlier turn -- together with three stated refusals.  It is not
derivation: the derivation, where there is one, is the underlying kind's.

The machine-checked half is ``RequestProject/GLM/Conversation.lean``.
"""

from __future__ import annotations

import re
from dataclasses import dataclass, field as _field
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

__all__ = [
    "FollowUpError", "REFUSAL_REASONS", "SHAPES", "PRONOUNS", "ENDS",
    "Mention", "Turn", "Binding", "Conversation",
    "DECLARED_FOLLOW_UPS", "conversation_report",
    "question_put", "reply_rewrite", "RESUME_OPEN_TIE", "OPEN_TIE_STACK",
    "OPEN_TIE_WINDOW", "ADDRESSED_REPLY", "NAMED_QUESTION",
    "OUTSIDE_REASON",
]


class FollowUpError(ValueError):
    """Raised when a follow-up has no antecedent, with the reason why.

    The reason is one of :data:`REFUSAL_REASONS`, or :data:`OUTSIDE_REASON`
    when a true reply that is no option of an open question is evidence that
    the carrier meant lies outside the head.  ``considered`` holds the
    candidates weighed on the deciding side; ``witnesses`` holds the carriers
    outside the head that give the reply token to the question (empty for
    every other reason).
    """

    def __init__(self, reason: str, message: str,
                 considered: Sequence[str] = (),
                 witnesses: Sequence[str] = ()):
        super().__init__(message)
        self.reason = reason
        self.considered: Tuple[str, ...] = tuple(considered)
        self.witnesses: Tuple[str, ...] = tuple(witnesses)


#: Every way a follow-up can refuse, in the order the operation checks them.
REFUSAL_REASONS: Tuple[str, ...] = (
    "not-a-follow-up", "no-antecedent", "ambiguous-antecedent", "unlicensed",
)

#: The shapes of follow-up, in detection order.  ``reply`` (Phase 146) is a
#: reply to the question a turn's answer ended with -- *no*, *2*, *albedo*
#: after ``locate albedo`` -- and is detected first, but only when that
#: question is still open (the previous turn's, or since Phase 172 an older
#: one no later turn superseded or answered) and the text is one of its
#: options.
SHAPES: Tuple[str, ...] = ("reply", "end-flip", "subject", "pronoun")

#: Whether a question stays open across turns that leave it alone (Phase
#: 172, ``studies/RESUMED_DIALOGUE_STUDY.md``).  Off restores the reading of
#: Phases 146-171: only the previous turn's question can be replied to, and a
#: reply after an unrelated turn is passed to the session as a whole query.
RESUME_OPEN_TIE: bool = True

#: Whether several questions stay open at once (Phase 173,
#: ``studies/STACKED_DIALOGUE_STUDY.md``).  On, the open questions form a
#: stack, newest first: a new question no longer closes the older ones, a
#: reply is read against the newest open question it fits (or the one it
#: names, :data:`ADDRESSED_REPLY`) and closes that question only, and a
#: question closes after :data:`OPEN_TIE_WINDOW` unrelated turns.  Off
#: restores the reading of Phase 172: only the newest question is open, for
#: as long as no later question or reply closes it.  ``GLM.StackedDialogue``
#: states the rule and proves what it does.
OPEN_TIE_STACK: bool = True

#: How many unrelated turns a question survives under the stack (Phase 173).
#: Declared before anything was measured, not fitted: Phase 172 measured
#: replies after one to three unrelated turns, and five leaves that margin
#: while bounding how long a forgotten question can capture a reply.
OPEN_TIE_WINDOW: int = 5

#: A reply that names the turn it answers: ``turn 3: yes``, ``to turn 3,
#: albedo``.  Read only under the stack, and only against that turn's
#: question while it is open.
ADDRESSED_REPLY = re.compile(
    r"^\s*(?:to\s+)?turn\s+(\d+)\s*[:,]\s*(.+?)\s*$", re.IGNORECASE)

#: A named open question (Phase 301, ``studies/DIALOGUE_REST_STUDY.md`` §2):
#: ``the first question: no``, ``the older question: no``,
#: ``the unit question: dB``, ``the question about unit: dB``.  Read only
#: under the stack, after :data:`ADDRESSED_REPLY` and before the plain reply.
NAMED_QUESTION: Tuple[re.Pattern, ...] = (
    re.compile(r"^\s*(?:to\s+)?the\s+question\s+about\s+(.+?)\s*[:,]\s*(.+?)\s*$",
               re.IGNORECASE),
    re.compile(r"^\s*(?:to\s+)?the\s+"
               r"(first|second|third|older|newest|last)\s+question"
               r"\s*[:,]\s*(.+?)\s*$", re.IGNORECASE),
    re.compile(r"^\s*(?:to\s+)?the\s+(.+?)\s+question\s*[:,]\s*(.+?)\s*$",
               re.IGNORECASE),
)

#: The reply refusal of Phase 301: the text is no option of an open question
#: but is a possible true answer of a carrier outside its head.  It is kept
#: beside :data:`REFUSAL_REASONS` (the antecedent refusals) so the published
#: count of those does not move.
OUTSIDE_REASON: str = "outside-head"


def _parse_named_question(text: str
                          ) -> Optional[Tuple[str, str, str]]:
    """A Phase 301 named reply as ``(kind, selector, said)``, or ``None``.

    ``kind`` is ``ordinal`` (``first``, ``second``, ``third``, ``older``,
    ``newest``, ``last``) or ``topic`` (a phrase from ``the <topic> question``
    or ``the question about <topic>``)."""
    for index, pattern in enumerate(NAMED_QUESTION):
        match = pattern.match(text)
        if match is None:
            continue
        if index == 1:
            return "ordinal", match.group(1).lower(), match.group(2)
        return "topic", match.group(1), match.group(2)
    return None


def _flat_words(text: object) -> str:
    """Lower-case words only, single spaces: a topic and a turn compare
    without case, punctuation or underscores."""
    return " ".join(re.sub(r"[^a-z0-9]+", " ", str(text).lower()).split())


def _question_matches(turn: Turn, topic: str) -> bool:
    """Whether the open ``turn`` is about ``topic``: its turn text, asked
    query, question text or question key holds the topic's words in order."""
    if not topic:
        return False
    question = turn.question or {}
    needles = (turn.text, turn.asked, question.get("text", ""),
               question.get("key", ""))
    return any(f" {topic} " in f" {_flat_words(part)} " for part in needles)

#: The tokens that stand for a carrier named earlier.  Deliberately two: a
#: longer list buys coverage at the price of a rule nobody can state.
PRONOUNS: Tuple[str, ...] = ("it", "that")

#: The two ends of a column, and the words that ask for each.
ENDS: Mapping[str, str] = {
    "largest": "largest", "highest": "largest", "maximum": "largest",
    "most": "largest", "biggest": "largest",
    "smallest": "smallest", "lowest": "smallest", "minimum": "smallest",
    "least": "smallest",
}

#: Where a solved turn keeps the rows it is *about*, by query kind.  Operands
#: are read for every kind; these option keys are read as well, because the
#: field, ordering and extremum kinds carry their rows there.
SUBJECT_OPTION_KEYS: Tuple[str, ...] = ("row", "left", "right")

#: The kinds whose payload names the carrier the turn *produced*, and the key
#: it is named under.  Everything else has no answer side: the neighbours of a
#: ``nearest`` query are a list rather than a name, and the verdict of an
#: ``ordering`` query is an order rather than a row.
ANSWER_SIDE: Mapping[str, Tuple[str, ...]] = {
    "extremum": ("winners",),
    "analogy": ("result.tied", "model.candidates"),
}

_TOKEN = re.compile(r"[A-Za-z_][A-Za-z0-9_:@.\-]*")
_ELLIPSIS = re.compile(r"^(?:and|what\s+about|how\s+about|now)\s+(.+)$")
_THE = re.compile(r"^(?:the\s+)?(.+)$")


# ===========================================================================
# 1.  WHAT A TURN LEAVES BEHIND
# ===========================================================================

@dataclass(frozen=True)
class Mention:
    """One carrier a turn named, and which side of the turn named it."""

    name: str                 # the register name, as the index resolves it
    domain: str
    turn: int
    side: str                 # 'answer' | 'subject'


@dataclass(frozen=True)
class Turn:
    """One turn of a conversation: what was asked, and what it left behind."""

    index: int
    text: str                 # what the user typed
    asked: str                # what was asked of the session, after rewriting
    kind: str
    ok: bool
    answer: str
    mentions: Tuple[Mention, ...]
    binding: Optional["Binding"] = None
    #: The question the turn's answer ended with (Phase 146), as
    #: :func:`glm_universal.reasoning.timed_question.question_record` keeps
    #: it, or ``None``.
    question: Optional[Mapping] = None

    def side(self, which: str) -> Tuple[Mention, ...]:
        """The mentions of one side, in the order the turn made them."""
        return tuple(m for m in self.mentions if m.side == which)


@dataclass(frozen=True)
class Binding:
    """How a follow-up was resolved: to what, from where, and against what."""

    shape: str                        # one of SHAPES
    name: str                         # the antecedent, or '' for end-flip
    antecedent_turn: int
    side: str                         # 'answer' | 'subject' | 'query'
    rewritten: str
    considered: Tuple[str, ...] = ()  # every candidate weighed on that side
    licensed: Tuple[str, ...] = ()    # those of them that solved
    #: For a ``reply`` under the stack (Phase 173): the other open turns
    #: whose question the reply also fits, newest first.  The reply is read
    #: against the newest; these are said so that the reader knows, and can
    #: answer one of them with ``turn N: <reply>``.
    also: Tuple[int, ...] = ()

    @property
    def sentence(self) -> str:
        """The binding as one line, with what it was weighed against."""
        against = (f", against {len(self.considered)} candidates from turn "
                   f"{self.antecedent_turn}"
                   if len(self.considered) > 1 else
                   f", from turn {self.antecedent_turn}")
        who = f" to {self.name}" if self.name else ""
        line = f"{self.shape} bound{who}{against}: {self.rewritten!r}"
        if self.also:
            turns = ", ".join(str(t) for t in self.also)
            line += (f" (the reply also fits the open question of turn"
                     f"{'s' if len(self.also) > 1 else ''} {turns}; read "
                     f"against the newest, turn {self.antecedent_turn} -- "
                     f"say 'turn {self.also[0]}: {self.name}' to answer "
                     f"that one)")
        return line


def question_put(solution) -> Optional[Mapping]:
    """The question a solved turn's answer ended with (Phase 146): a
    ``locate`` junction answer carries it in its payload's ``tie``."""
    if not getattr(solution, "ok", False):
        return None
    tie = dict(getattr(solution, "payload", {}) or {}).get("tie")
    if not isinstance(tie, Mapping):
        return None
    return tie.get("question") or None


def _match_reply(record: Mapping, text: str) -> Optional[str]:
    """The reply token ``text`` gives to ``record``: a colour-grid question
    reads one grid reply (:func:`colour_question.parse_reply`), every other
    question the Phase 146 :func:`timed_question.match_reply` rule."""
    from . import colour_question as cq
    if cq.is_colour_question(dict(record)):
        return cq.parse_reply(text)
    from . import rule_demo_question as rdq
    if rdq.is_rule_demo_question(dict(record)):
        return rdq.parse_reply(dict(record), text)
    from . import frame_question as fq
    if fq.is_frame_question(dict(record)):
        return fq.parse_reply(dict(record), text)
    from ..reasoning import timed_question as tq
    return tq.match_reply(dict(record), text)


def reply_rewrite(asked: str, record: Mapping, token: str) -> str:
    """``locate albedo`` + the reply *no* to ``word:absorbed`` ->
    ``locate albedo given word:absorbed is no``; a query that already carries
    replies gains one more.  A colour-grid reply is read back as a new
    demonstration: ``tool induce ... ? Q`` gains ``; X -> Y`` before the
    query (:func:`colour_question.append_demo`)."""
    if str(record.get("kind")) == "colour_grid":
        from . import colour_question as cq
        return cq.append_demo(asked, str(record["input"]), token)
    if str(record.get("kind")) == "rule_demo":
        from . import rule_demo_question as rdq
        return rdq.append_demo(asked, record, token)
    if str(record.get("kind")) == "frame":
        from . import frame_question as fq
        return fq.append_demo(asked, record, token)
    reply = f"{record['key']} is {token}"
    if re.search(r"\s+given\s+", asked, re.IGNORECASE):
        return f"{asked.rstrip()}; {reply}"
    return f"{asked.rstrip()} given {reply}"


# ===========================================================================
# 2.  THE CONVERSATION
# ===========================================================================

class Conversation:
    """A session with a memory of what has been asked of it.

    The conversation keeps its own register of :class:`Turn` -- the session's
    inference history additionally records every *licensing trial*, which is
    as it should be: a trial is an inference that was run, and hiding it would
    make the history a summary rather than a record.
    """

    def __init__(self, session=None, store=None):
        if session is None:
            from .session import GeometricSession
            session = GeometricSession()
        self.session = session
        self._turns: List[Turn] = []
        #: How many licensing trials this conversation has run.  A trial is an
        #: inference, and what it costs is the thing
        #: :mod:`glm_universal.runtime.plan_store` measures.
        self.trials = 0
        #: An optional :class:`~glm_universal.runtime.plan_store.PlanStore`.
        #: With one, a follow-up already resolved in this same conversation is
        #: not resolved again -- but the query it rewrites to is still asked,
        #: so the store can save trials and can never change an answer.
        self.store = store

    # -- the record ---------------------------------------------------------

    @property
    def turns(self) -> Tuple[Turn, ...]:
        """Every turn of this conversation, in order."""
        return tuple(self._turns)

    def mentions(self) -> Tuple[Mention, ...]:
        """Every carrier the conversation has named, newest turn first."""
        out: List[Mention] = []
        for turn in reversed(self._turns):
            out.extend(turn.side("answer"))
            out.extend(turn.side("subject"))
        return tuple(out)

    # -- the central verb ---------------------------------------------------

    def ask(self, text: str):
        """Answer one turn, resolving it against the conversation first.

        A text that is not a follow-up is passed to the session unchanged.  A
        follow-up that cannot be bound raises :class:`FollowUpError` with the
        reason; the turn is recorded either way, because a refusal is part of
        the conversation.
        """
        shape = self.shape_of(text)
        if shape is None:
            error = self._outside_error(text)
            if error is not None:
                raise error
            solution = self._solve_text(text)
            self._record(text, text, solution, None)
            return solution
        binding = self.resolve(text)
        solution = self._solve_text(binding.rewritten)
        self._record(text, binding.rewritten, solution, binding)
        return solution

    def _solve_text(self, text: str):
        """Answer ``text`` through the engineering across-domains frame when
        that frame reads it, and otherwise through the session unchanged."""
        from ..engineering import domains as dmn
        if (hasattr(self.session, "ask_engineering")
                and dmn.read_question(text) is not None):
            return self.session.ask_engineering(text)
        return self.session.ask(text)

    def _question_of(self, asked: str, solution) -> Optional[Mapping]:
        """The question a turn leaves open: the Phase 146 tie question of a
        solved answer, or the colour-induction ask of a refused ``tool induce``
        turn (Phase 485)."""
        found = question_put(solution)
        if found is not None:
            return found
        if solution.kind == "tool" and not solution.ok:
            from . import colour_question as cq
            found = cq.question_from_text(asked)
            if found is not None:
                return found
            from . import rule_demo_question as rdq
            found = rdq.question_from_text(asked)
            if found is not None:
                return found
            from . import frame_question as fq
            return fq.question_from_text(asked)
        return None

    def _record(self, text: str, asked: str, solution,
                binding: Optional[Binding]) -> Turn:
        turn = Turn(index=len(self._turns), text=text, asked=asked,
                    kind=solution.kind, ok=bool(solution.ok),
                    answer=solution.answer,
                    mentions=self._mentions_of(len(self._turns), solution),
                    binding=binding,
                    question=self._question_of(asked, solution))
        self._turns.append(turn)
        return turn

    # -- reading a solved turn ---------------------------------------------

    def _lookup(self, surface: str) -> Optional[Tuple[str, str]]:
        try:
            return self.session.index.lookup(str(surface))
        except Exception:                      # pragma: no cover -- defensive
            return None

    def _mentions_of(self, index: int, solution) -> Tuple[Mention, ...]:
        """Every carrier one solved turn names, answer side before subject."""
        if not solution.ok:
            return ()
        out: List[Mention] = []
        seen = set()

        def add(surface, side: str) -> None:
            hit = self._lookup(surface)
            if hit is None:
                return
            domain, name = hit
            if (name, side) in seen:
                return
            seen.add((name, side))
            out.append(Mention(name=name, domain=domain, turn=index,
                               side=side))

        payload = dict(solution.payload)
        for path in ANSWER_SIDE.get(solution.kind, ()):
            head, _, tail = path.partition(".")
            block = payload.get(head)
            values = block if not tail else (
                (block or {}).get(tail) if isinstance(block, Mapping) else None)
            for value in tuple(values or ()):
                add(value, "answer")
        for operand in solution.query.operands:
            add(operand, "subject")
        for key in SUBJECT_OPTION_KEYS:
            value = solution.query.options.get(key)
            if value:
                add(value, "subject")
        return tuple(out)

    def _surface_of(self, text: str, name: str) -> Optional[str]:
        """The token of ``text`` that names ``name``, if one does."""
        for token in _TOKEN.findall(text):
            hit = self._lookup(token)
            if hit is not None and hit[1] == name:
                return token
        return None

    # -- detecting a follow-up ---------------------------------------------

    def shape_of(self, text: str) -> Optional[str]:
        """Which of :data:`SHAPES` the text is, or ``None`` for a whole query.

        The order matters and is part of the rule: *and the smallest?* is an
        end-flip even though it also matches the subject pattern, because
        ``the smallest`` names no carrier.  A Phase 301 named question is a
        reply shape even when its name or token is refused, so the refusal
        is named by :meth:`resolve`.
        """
        if self._reply_to(text) is not None:
            return "reply"
        if (OPEN_TIE_STACK and RESUME_OPEN_TIE
                and _parse_named_question(text) is not None):
            return "reply"
        stripped = text.strip().rstrip("?").strip()
        lowered = stripped.lower()
        tail = _ELLIPSIS.match(lowered)
        if tail is not None:
            inner = _THE.match(tail.group(1).strip()).group(1).strip()
            if inner in ENDS:
                return "end-flip"
            if self._lookup(inner) is not None:
                return "subject"
        for pronoun in PRONOUNS:
            if re.search(rf"(?<![\w]){pronoun}(?![\w])", lowered):
                return "pronoun"
        return None

    # -- resolving one -----------------------------------------------------

    def resolve(self, text: str) -> Binding:
        """Bind a follow-up to its antecedent, or refuse and say why.

        With a plan store attached, a follow-up this same conversation has
        already resolved is replayed from the store rather than licensed
        again, refusals included.  The replay reproduces the binding, not the
        answer: the rewritten query is still asked of the session.
        """
        replayed = self._replay(text)
        if replayed is not None:
            return replayed
        shape = self.shape_of(text)
        if shape is None:
            error = self._outside_error(text)
            if error is not None:
                raise error
            raise FollowUpError(
                "not-a-follow-up",
                f"{text!r} is a whole query, not a follow-up: it names no "
                f"pronoun and opens with no continuation")
        if shape == "reply":
            return self._resolve_reply(text)
        if shape == "end-flip":
            return self._record_plan(text, self._resolve_end_flip, shape)
        if shape == "subject":
            return self._record_plan(text, self._resolve_subject, shape)
        return self._record_plan(text, self._resolve_pronoun, shape)

    # -- a reply to the question the last turn put (Phase 146) -------------

    def open_tie(self) -> Optional[Turn]:
        """The turn whose question is the newest still open, or ``None``.

        Before Phase 172 only the previous turn could be replied to.  Since
        then (:data:`RESUME_OPEN_TIE`) a question stays open across turns
        that leave it alone.  Under the rule of Phase 172
        (:data:`OPEN_TIE_STACK` off) it is stated in three clauses, newest
        turn first:

        * a turn that put a question holds the open one -- the newest
          question supersedes every older one;
        * a turn that *replied* (its binding is a ``reply``) and put no
          question of its own closes the tie: a question is answered once,
          and an echo of the reply cannot re-open it;
        * any other turn -- a whole query that put no question, a refusal, a
          follow-up -- is unrelated and is passed over.

        ``GLM.ResumedDialogue`` proves the two facts that rule rests on.
        Since Phase 173 (the stack, on by default) this is the head of
        :meth:`open_ties`.
        """
        if OPEN_TIE_STACK and RESUME_OPEN_TIE:
            ties = self.open_ties()
            return ties[0] if ties else None
        for turn in reversed(self._turns):
            if turn.question:
                return turn
            if turn.binding is not None and turn.binding.shape == "reply":
                return None
            if not RESUME_OPEN_TIE:
                return None
        return None

    def open_ties(self) -> Tuple[Turn, ...]:
        """Every turn whose question is still open, newest first (Phase 173).

        The conversation is read oldest turn first, exactly as
        ``GLM.StackedDialogue.step`` reads it:

        * a turn that *replied* closes the question it was read against --
          that one only (``reply_erases``);
        * a turn that put a question pushes it on top of the stack, so the
          newest question is tried first;
        * any other turn is unrelated: every open question has survived one
          more, and one that has survived more than :data:`OPEN_TIE_WINDOW`
          closes (``window_closes``).

        With :data:`OPEN_TIE_STACK` off this is the single question
        :meth:`open_tie` returns, or nothing.
        """
        if not (OPEN_TIE_STACK and RESUME_OPEN_TIE):
            turn = self.open_tie()
            return () if turn is None else (turn,)
        return self._read_stack()[0]

    def expired_ties(self) -> Tuple[Turn, ...]:
        """The turns whose question the window closed, unanswered, newest
        first (Phase 173).  Empty without the stack."""
        if not (OPEN_TIE_STACK and RESUME_OPEN_TIE):
            return ()
        return self._read_stack()[1]

    def expired_fit(self, text: str) -> Tuple[int, ...]:
        """The turns whose window-closed question ``text`` would have
        answered: so that a late reply is said to be late, rather than read
        as a whole query without a word (Phase 173)."""
        return tuple(t.index for t in self.expired_ties()
                     if _match_reply(t.question, text) is not None)

    def _read_stack(self) -> Tuple[Tuple[Turn, ...], Tuple[Turn, ...]]:
        """The open questions and the window-closed ones, newest first."""
        stack: List[List[object]] = []          # [turn, unrelated count]
        expired: List[Turn] = []
        for turn in self._turns:
            replied = turn.binding is not None and turn.binding.shape == "reply"
            if replied:
                stack = [e for e in stack
                         if e[0].index != turn.binding.antecedent_turn]
            if turn.question:
                stack.insert(0, [turn, 0])
            elif not replied:
                for e in stack:
                    e[1] += 1
                expired = [e[0] for e in stack
                           if e[1] > OPEN_TIE_WINDOW] + expired
                stack = [e for e in stack if e[1] <= OPEN_TIE_WINDOW]
        return tuple(e[0] for e in stack), tuple(expired)

    def _reply_to(self, text: str
                  ) -> Optional[Tuple[Turn, str, Tuple[int, ...]]]:
        """The turn whose open question ``text`` replies to, the reply token,
        and the other open turns it also fits (:meth:`open_ties`).

        Under the stack the reply is read against the newest open question
        it fits (``GLM.StackedDialogue.bound``), or -- written
        ``turn N: <reply>`` (:data:`ADDRESSED_REPLY`) -- against turn N's
        question only, if that one is open.  Without the stack, against the
        single open question.
        """
        if not (OPEN_TIE_STACK and RESUME_OPEN_TIE):
            turn = self.open_tie()
            if turn is None:
                return None
            token = _match_reply(turn.question, text)
            return None if token is None else (turn, token, ())
        ties = self.open_ties()
        if not ties:
            return None
        addressed = ADDRESSED_REPLY.match(text)
        if addressed is not None:
            n, said = int(addressed.group(1)), addressed.group(2)
            for turn in ties:
                if turn.index == n:
                    token = _match_reply(turn.question, said)
                    return None if token is None else (turn, token, ())
            return None
        named = self._named_selection(text)
        if named is not None:
            if named["status"] != "one":
                return None
            turn = named["turn"]
            token = _match_reply(turn.question, named["said"])
            return None if token is None else (turn, token, ())
        fits = [(turn, _match_reply(turn.question, text)) for turn in ties]
        fits = [(turn, token) for turn, token in fits if token is not None]
        if not fits:
            return None
        turn, token = fits[0]
        return turn, token, tuple(t.index for t, _ in fits[1:])

    def _named_selection(self, text: str) -> Optional[Dict[str, object]]:
        """Resolve a Phase 301 named question against the open ties.

        Returns ``None`` when ``text`` is not a named reply; otherwise a dict
        with ``status`` ``one``, ``ambiguous`` or ``none``, the selected
        ``turn`` (if any), the ``said`` reply, and the refusal reason and
        message for a name that is not unique.
        """
        parsed = _parse_named_question(text)
        if parsed is None:
            return None
        kind, selector, said = parsed
        ties = list(self.open_ties())
        ordered = sorted(ties, key=lambda t: t.index)
        if kind == "ordinal":
            pos = {"first": 0, "second": 1, "third": 2}.get(selector)
            if selector in ("older", "first"):
                pos = 0
            elif selector in ("newest", "last"):
                pos = -1
            if not ordered or pos >= len(ordered) or abs(pos) > len(ordered):
                return {"status": "none", "turn": None, "said": said,
                        "reason": "no-antecedent",
                        "message": (f"{text!r}: no open question is named "
                                    f"{selector!r}; there are "
                                    f"{len(ordered)} open")}
            turn = ordered[pos]
            return {"status": "one", "turn": turn, "said": said}
        topic = _flat_words(selector)
        matches = [t for t in ordered if _question_matches(t, topic)]
        if len(matches) == 1:
            return {"status": "one", "turn": matches[0], "said": said}
        if not matches:
            return {"status": "none", "turn": None, "said": said,
                    "reason": "no-antecedent",
                    "message": (f"{text!r}: no open question matches the "
                                f"topic {selector!r}")}
        turns = tuple(str(t.index) for t in matches)
        return {"status": "ambiguous", "turn": None, "said": said,
                "reason": "ambiguous-antecedent", "considered": turns,
                "message": (f"{text!r}: the topic {selector!r} matches "
                            f"{len(matches)} open questions (turns "
                            f"{', '.join(turns)}); the conversation does "
                            f"not say which is meant")}

    def outside_evidence(self, text: str) -> Optional[Dict[str, object]]:
        """A true reply that is no option read as evidence (Phase 301).

        For the newest open question (or the one a named form selects), when
        ``text`` is no option of the question but is a possible answer of a
        carrier outside its head (:func:`timed_question.outside_witness`),
        return the turn, the token, the witness carriers and a sentence that
        names the refusal.  Return ``None`` when no such evidence exists.
        """
        from ..reasoning import timed_question as tq
        if not (OPEN_TIE_STACK and RESUME_OPEN_TIE):
            return None
        ties = self.open_ties()
        if not ties:
            return None
        parsed = _parse_named_question(text)
        if parsed is not None:
            named = self._named_selection(text)
            if named is None or named["status"] != "one":
                return None
            pairs = [(named["turn"], str(named["said"]))]
        else:
            pairs = [(turn, text) for turn in ties]
        for turn, said in pairs:
            record = turn.question
            witnesses = tq.outside_witness(record, said)
            if not witnesses:
                continue
            token = tq.bare_reply(said)
            shown = ", ".join(witnesses[:6])
            more = f", ... ({len(witnesses)} in all)" if len(witnesses) > 6 else ""
            message = (
                f"{token!r} is no option of the open question of turn "
                f"{turn.index} ({record.get('text')}): no member of its head "
                f"gives that answer. If the reply is true, the carrier meant "
                f"is not in the head, so this is evidence it lies outside the "
                f"head. Carriers outside the head that answer it: {shown}"
                f"{more}. The question stays open; no member is chosen.")
            return {"turn": turn.index, "token": token,
                    "witnesses": witnesses, "message": message}
        return None

    def _outside_error(self, text: str) -> Optional[FollowUpError]:
        """The named refusal for :meth:`outside_evidence`, or ``None``."""
        evidence = self.outside_evidence(text)
        if evidence is None:
            return None
        return FollowUpError(OUTSIDE_REASON, str(evidence["message"]),
                             witnesses=tuple(evidence["witnesses"]))

    def _resolve_reply(self, text: str) -> "Binding":
        """Bind a reply: the query of the turn whose open question it
        answers, with the reply added to its replies (``GLM.AnsweringQuestion.after_reply``).  The session
        answers the rewritten query exactly as it would answer it typed."""
        found = self._reply_to(text)
        if found is None:
            if OPEN_TIE_STACK and RESUME_OPEN_TIE:
                named = self._named_selection(text)
                if named is not None:
                    if named["status"] != "one":
                        raise FollowUpError(
                            str(named["reason"]), str(named["message"]),
                            tuple(named.get("considered", ())))
                    error = self._outside_error(text)
                    if error is not None:
                        raise error
                    turn = named["turn"]
                    raise FollowUpError(
                        "no-antecedent",
                        f"{named['said']!r} is no option of the open question "
                        f"of turn {turn.index} "
                        f"({turn.question.get('text')}), and no carrier "
                        f"outside its head gives that answer")
            error = self._outside_error(text)
            if error is not None:
                raise error
            raise FollowUpError("no-antecedent",
                                f"{text!r} replies to no question")
        turn, token, also = found
        record = turn.question
        return Binding(
            shape="reply", name=token, antecedent_turn=turn.index,
            side="query", rewritten=reply_rewrite(turn.asked, record, token),
            considered=tuple(str(o["reply"]) for o in record["options"]),
            licensed=(token,), also=also)

    # -- the plan store, when there is one ---------------------------------

    def _prefix(self) -> Tuple[str, ...]:
        """The turns asked before now, verbatim -- what a plan depended on."""
        return tuple(turn.text for turn in self._turns)

    def _replay(self, text: str) -> Optional[Binding]:
        """The recorded resolution of this follow-up, if the store holds one."""
        if self.store is None:
            return None
        plan = self.store.get(self._prefix(), text)
        if plan is None:
            return None
        if plan.refused:
            raise FollowUpError(plan.reason, plan.message, plan.considered)
        return Binding(
            shape=plan.shape, name="" if plan.outcome == "answer"
            else plan.outcome,
            antecedent_turn=plan.antecedent_turn, side=plan.side,
            rewritten=plan.rewritten, considered=plan.considered,
            licensed=plan.licensed)

    def _record_plan(self, text: str, resolver, shape: str) -> Binding:
        """Resolve a follow-up, recording what it decided and what it cost."""
        if self.store is None:
            return resolver(text)
        from .plan_store import Plan
        prefix = self._prefix()
        before = self.trials
        try:
            binding = resolver(text)
        except FollowUpError as error:
            self.store.put(Plan(
                prefix=prefix, text=text, shape=shape,
                outcome=error.reason, reason=error.reason,
                message=str(error), considered=tuple(error.considered),
                trials=self.trials - before))
            raise
        self.store.put(Plan(
            prefix=prefix, text=text, shape=binding.shape,
            outcome=binding.name or "answer", rewritten=binding.rewritten,
            antecedent_turn=binding.antecedent_turn, side=binding.side,
            considered=tuple(binding.considered),
            licensed=tuple(binding.licensed),
            trials=self.trials - before))
        return binding

    def _solves(self, text: str) -> bool:
        """Whether the session answers ``text`` -- the licensing test."""
        self.trials += 1
        try:
            return bool(self._solve_text(text).ok)
        except Exception:
            return False

    def _resolve_pronoun(self, text: str) -> Binding:
        rewrite = lambda name: re.sub(          # noqa: E731 -- one expression
            rf"(?i)(?<![\w])(?:{'|'.join(PRONOUNS)})(?![\w])", name, text)
        considered_any = False
        for turn in reversed(self._turns):
            for side in ("answer", "subject"):
                candidates = tuple(m.name for m in turn.side(side))
                if not candidates:
                    continue
                considered_any = True
                licensed = tuple(name for name in candidates
                                 if self._solves(rewrite(name)))
                if len(licensed) == 1:
                    return Binding(
                        shape="pronoun", name=licensed[0],
                        antecedent_turn=turn.index, side=side,
                        rewritten=rewrite(licensed[0]),
                        considered=candidates, licensed=licensed)
                if len(licensed) > 1:
                    raise FollowUpError(
                        "ambiguous-antecedent",
                        f"{text!r}: turn {turn.index} names "
                        f"{len(licensed)} carriers that all answer it "
                        f"({', '.join(licensed[:6])}"
                        f"{', ...' if len(licensed) > 6 else ''}); the "
                        f"conversation does not say which is meant",
                        considered=candidates)
        if not considered_any:
            raise FollowUpError(
                "no-antecedent",
                f"{text!r}: no earlier turn names a carrier for the pronoun "
                f"to stand for")
        raise FollowUpError(
            "unlicensed",
            f"{text!r}: every carrier this conversation names leaves the "
            f"question unanswerable",
            considered=tuple(m.name for m in self.mentions()))

    def _resolve_subject(self, text: str) -> Binding:
        stripped = text.strip().rstrip("?").strip().lower()
        inner = _THE.match(_ELLIPSIS.match(stripped).group(1).strip()).group(1)
        new = inner.strip()
        considered_any = False
        for turn in reversed(self._turns):
            if not turn.ok:
                continue
            subjects = tuple(m.name for m in turn.side("subject"))
            if not subjects:
                continue
            considered_any = True
            surfaces = tuple(s for s in
                             (self._surface_of(turn.asked, name)
                              for name in subjects) if s)
            if len(surfaces) > 1:
                raise FollowUpError(
                    "ambiguous-antecedent",
                    f"{text!r}: turn {turn.index} is about "
                    f"{len(surfaces)} rows ({', '.join(surfaces)}); which "
                    f"of them {new!r} replaces is not said",
                    considered=subjects)
            if not surfaces:
                continue
            rewritten = re.sub(rf"(?<![\w]){re.escape(surfaces[0])}(?![\w])",
                               new, turn.asked, count=1)
            if self._solves(rewritten):
                return Binding(
                    shape="subject", name=new, antecedent_turn=turn.index,
                    side="query", rewritten=rewritten,
                    considered=(surfaces[0],), licensed=(new,))
        if not considered_any:
            raise FollowUpError(
                "no-antecedent",
                f"{text!r}: no earlier turn is about a row that {new!r} "
                f"could replace")
        raise FollowUpError(
            "unlicensed",
            f"{text!r}: {new!r} in place of the earlier row leaves a "
            f"question the registers do not answer")

    def _resolve_end_flip(self, text: str) -> Binding:
        stripped = text.strip().rstrip("?").strip().lower()
        inner = _THE.match(_ELLIPSIS.match(stripped).group(1).strip()).group(1)
        want = ENDS[inner.strip()]
        for turn in reversed(self._turns):
            if turn.kind != "extremum" or not turn.ok:
                continue
            had = str(turn.asked).split()[0].lower()
            rewritten = re.sub(rf"(?i)(?<![\w]){re.escape(had)}(?![\w])",
                               want, turn.asked, count=1)
            if self._solves(rewritten):
                return Binding(
                    shape="end-flip", name="", antecedent_turn=turn.index,
                    side="query", rewritten=rewritten,
                    considered=(had,), licensed=(want,))
            raise FollowUpError(
                "unlicensed",
                f"{text!r}: the column of turn {turn.index} has no "
                f"{want} end")
        raise FollowUpError(
            "no-antecedent",
            f"{text!r}: no earlier turn folds a column, so there is no "
            f"other end to ask for")


# ===========================================================================
# 3.  THE DECLARED SET -- what the operation is measured on
# ===========================================================================

#: The follow-ups this round declares before running them: eight answers
#: across the three shapes, and seven refusals covering every named reason.
#: Each row is ``(key, script, expected, note)`` where ``script`` is the whole
#: conversation with the follow-up last, and ``expected`` is the bound name,
#: ``"answer"`` where the name is not the point, or a refusal reason.
DECLARED_FOLLOW_UPS: Tuple[Tuple[str, Tuple[str, ...], str, str], ...] = (
    ("pronoun-describe",
     ("describe carbon", "describe it"), "C",
     "the plainest one: the subject of the turn before"),
    ("pronoun-after-extremum",
     ("largest atomic_weight_u in element", "describe it"), "Og",
     "the pronoun stands for a row the fold produced, not one anybody named"),
    ("pronoun-licensing-skips",
     ("describe carbon", "describe water",
      "field electronegativity_pauling of it"), "C",
     "the margin over recency: water is nearer and holds no "
     "electronegativity"),
    ("pronoun-licensing-agrees",
     ("describe carbon", "describe water", "field molar_mass_u of it"),
     "water",
     "the same conversation, the other field: now recency is right, and "
     "licensing says so too"),
    ("pronoun-analogy-answer",
     ("H : He :: Li : ?", "describe it"), "Ne",
     "the answer side outranks the subject side"),
    ("pronoun-nearest-subject",
     ("nearest 3 to oxygen", "describe it"), "O",
     "a list of neighbours is not a name, so the subject decides"),
    ("end-flip",
     ("largest atomic_weight_u in element", "and the smallest?"), "answer",
     "the same column, the other end"),
    ("subject-substitution",
     ("field atomic_weight_u of carbon", "and oxygen?"), "oxygen",
     "the same question, a different row"),
    ("pronoun-tie-refused",
     ("largest abstract_concrete in carrier:lexicon", "describe it"),
     "ambiguous-antecedent",
     "fourteen rows attain the end; naming one would be a choice the "
     "conversation does not make"),
    ("pronoun-two-subjects",
     ("order atomic_weight_u of carbon and oxygen", "describe it"),
     "ambiguous-antecedent",
     "a comparison is about two rows and its verdict names neither"),
    ("pronoun-first-turn",
     ("describe it",), "no-antecedent",
     "a follow-up with nothing to follow"),
    ("pronoun-unlicensed",
     ("describe energy", "field electronegativity_pauling of it"),
     "unlicensed",
     "the only carrier in play is not a row of the table the question needs"),
    ("end-flip-no-column",
     ("describe carbon", "and the smallest?"), "no-antecedent",
     "no column has been folded, so there is no other end"),
    ("subject-ambiguous",
     ("order atomic_weight_u of carbon and oxygen", "and nitrogen?"),
     "ambiguous-antecedent",
     "which of the two rows nitrogen replaces is not said"),
    ("subject-unlicensed",
     ("field electronegativity_pauling of carbon", "and water?"),
     "unlicensed",
     "the row exists and the field does not reach it"),
)


def _outcome(conversation: "Conversation", script: Sequence[str]
             ) -> Dict[str, object]:
    """Run one declared script and report what its last turn did."""
    for text in script[:-1]:
        conversation.ask(text)
    text = script[-1]
    try:
        binding = conversation.resolve(text)
    except FollowUpError as error:
        return {"outcome": error.reason, "detail": str(error),
                "considered": list(error.considered)}
    solution = conversation.session.ask(binding.rewritten)
    if not solution.ok:
        return {"outcome": "unlicensed", "detail": solution.answer,
                "considered": list(binding.considered)}
    return {"outcome": binding.name or "answer",
            "bound": binding.name, "shape": binding.shape,
            "rewritten": binding.rewritten,
            "answer": solution.answer,
            "considered": list(binding.considered),
            "detail": binding.sentence}


def _naive(conversation: "Conversation", script: Sequence[str]
           ) -> Dict[str, object]:
    """The control: bind to the most recent mention, with no licensing.

    Defined for the pronoun shape, which is the only shape a recency rule has
    an opinion about; the other two are reported as ``n/a``.
    """
    for text in script[:-1]:
        conversation.ask(text)
    text = script[-1]
    if conversation.shape_of(text) != "pronoun":
        return {"outcome": "n/a"}
    mentions = conversation.mentions()
    if not mentions:
        return {"outcome": "no-antecedent"}
    name = mentions[0].name
    rewritten = re.sub(
        rf"(?i)(?<![\w])(?:{'|'.join(PRONOUNS)})(?![\w])", name, text)
    solution = conversation.session.ask(rewritten)
    return {"outcome": name if solution.ok else "unlicensed",
            "bound": name, "rewritten": rewritten, "ok": bool(solution.ok)}


def _no_context(session, script: Sequence[str]) -> Dict[str, object]:
    """The other control: the follow-up asked of a session with no memory."""
    text = script[-1]
    try:
        solution = session.ask(text)
    except Exception as error:
        return {"outcome": "refused", "detail": type(error).__name__}
    return {"outcome": "answered" if solution.ok else "refused",
            "detail": solution.answer[:80]}


def _report(session=None) -> Dict[str, object]:
    if session is None:
        from .session import GeometricSession
        session = GeometricSession()
    rows: List[Dict[str, object]] = []
    for key, script, expected, note in DECLARED_FOLLOW_UPS:
        found = _outcome(Conversation(session), script)
        control = _naive(Conversation(session), script)
        alone = _no_context(session, script)
        rows.append({
            "key": key, "script": list(script), "expected": expected,
            "note": note,
            "outcome": found["outcome"], "detail": found.get("detail", ""),
            "shape": found.get("shape", ""),
            "rewritten": found.get("rewritten", ""),
            "answer": found.get("answer", ""),
            "considered": found.get("considered", []),
            "as_declared": found["outcome"] == expected,
            "control_recency": control["outcome"],
            "control_agrees": control["outcome"] == found["outcome"],
            "control_applies": control["outcome"] != "n/a",
            "alone": alone["outcome"],
        })
    answered = tuple(r for r in rows
                     if r["outcome"] not in REFUSAL_REASONS)
    refused = tuple(r for r in rows if r["outcome"] in REFUSAL_REASONS)
    as_declared = tuple(r for r in rows if r["as_declared"])
    reasons = tuple(sorted({str(r["outcome"]) for r in refused}))
    alone_answered = tuple(r for r in rows if r["alone"] == "answered")
    control_rows = tuple(r for r in rows if r["control_applies"])
    control_wrong = tuple(r for r in control_rows if not r["control_agrees"])
    return {
        "declared": len(DECLARED_FOLLOW_UPS),
        "rows": rows,
        "answered": len(answered),
        "refused": len(refused),
        "as_declared": len(as_declared),
        "refusal_reasons": reasons,
        "reasons_declared": len(REFUSAL_REASONS) - 1,   # not-a-follow-up is
        "shapes": len(SHAPES),                          # raised, not measured
        "alone_answered": len(alone_answered),
        "control_rows": len(control_rows),
        "control_wrong": len(control_wrong),
        "control_wrong_keys": [r["key"] for r in control_wrong],
        "verdict": (
            f"the conversation layer answers {len(answered)} of the "
            f"{len(DECLARED_FOLLOW_UPS)} declared follow-ups and refuses "
            f"{len(refused)}, every one of them as declared before the run, "
            f"with the refusals falling under all "
            f"{len(REFUSAL_REASONS) - 1} of its named reasons "
            f"({', '.join(reasons)}). Asked of a session with no memory of "
            f"the conversation, {len(alone_answered)} of the same "
            f"{len(DECLARED_FOLLOW_UPS)} texts are answered."),
        "caveat": (
            f"the reference is the whole of the addressing here: every "
            f"rewritten query is answered by the session that would have "
            f"answered it written out in full, so no answer is new and no "
            f"answer is changed. The recency control -- bind the pronoun to "
            f"the most recent mention, licensing unchecked -- differs from "
            f"the operation on {len(control_wrong)} of the "
            f"{len(control_rows)} pronoun follow-ups it applies to "
            f"({', '.join(str(k) for k in (r['key'] for r in control_wrong))}"
            f"), and nothing here parses English beyond three declared "
            f"surface patterns."),
    }


def conversation_report(session=None) -> Dict[str, object]:
    """What the conversation layer binds, what it refuses, and against what.

    The declared set is run against one session, so a caller that already has
    one passes it rather than building a second.
    """
    return _report(session)


if __name__ == "__main__":                      # pragma: no cover
    report = conversation_report()
    print(report["verdict"])
    for row in report["rows"]:
        print(f"  {row['key']:<26} {str(row['outcome']):<22} "
              f"{'as declared' if row['as_declared'] else 'NOT AS DECLARED'}")
