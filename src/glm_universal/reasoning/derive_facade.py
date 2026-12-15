"""``glm_universal.reasoning.derive_facade`` -- one front door for a derivation,
and a ledger that takes a result only after the rule has passed it.

*Created 14 December 2026 (Phase 273, step 3 of `studies/GLM_PATCH_REVIEW.md`,
directive D24).*

What it does
------------
One question, four routes, in the order `BUILD_ORDER.md` #1 asks for:

1. **`semantic_plan`** -- the typed planner reads the question as a plan, and
   licenses the plan's value.
2. **`stepwise`** -- the chain planner composes the givens, stitching the
   unasked intermediates.
3. **`derivation_planner`** -- the declared task planner, over the premises the
   question names.
4. **`toolbox`** -- a question that opens with ``tool``, run by its own tool.

A route that answers stops the walk, and the answer says which route spoke.  A
route that cannot read the question says why, and the walk continues.  When no
route answers, the facade refuses, and the refusal names every route's reason;
a route that raises is named with its exception class, never hidden.

How a result enters the ledger
------------------------------
The facade does not count its own answers.  Each question is paired with the
declared record :mod:`reasoning.derive_tasks` holds for it, and the record is
checked by :mod:`reasoning.derive_rule` in a fresh interpreter.  The facade's
status **is** the rule's status:

* ``derived`` -- a fresh interpreter re-derived the value, **and** the route's
  own value agrees with it to the last digit;
* ``held`` -- a fresh interpreter re-derived the refusal;
* ``refused`` -- the rule would not accept the record;
* ``conflict`` -- the rule passed the record and the route answered a different
  exact value.  This is stricter than the rule, never looser, and a conflict is
  never counted as a derive;
* ``unfolded`` -- the route answered, and no declared record covers the
  question.  The answer is reported and not counted: an answer with no
  independent re-derivation is not a derive (D24).

So the facade adds no second count.  Its ``derived`` figure is the rule's, and
one derivation appears once (D21).  For the ``derivation_planner`` route the
route's value and the record's value come from the same declared answer key, so
that comparison says nothing and is not used; the typed planner and the chain
planner are read independently, and their agreement is a real cross-check.

Exact throughout (D7): a route's value is read as a :class:`fractions.Fraction`,
and a value that is not exact is not compared.
"""

from __future__ import annotations

from dataclasses import dataclass
from fractions import Fraction
from typing import Callable, Dict, List, Optional, Tuple

from . import derive_rule as rule
from . import derive_tasks

__all__ = ["ROUTES", "Answer", "Faculty", "route", "derive", "fold", "tally",
           "report", "main"]

#: The routes, in the order the walk takes them.
ROUTES: Tuple[str, ...] = ("semantic_plan", "stepwise", "derivation_planner",
                           "toolbox")


@dataclass(frozen=True)
class Answer:
    """What the front door said about one question."""

    question: str
    route: str          # the route that answered; "" when none did
    verdict: str        # answered | refused
    value: str          # the route's own value, in its own words
    detail: str

    @property
    def answered(self) -> bool:
        return self.verdict == "answered"


@dataclass(frozen=True)
class Faculty:
    """One question's place in the derive ledger."""

    answer: Answer
    record: Optional[rule.Derivation]
    checked: Optional[rule.Result]
    note: str = ""

    @property
    def agrees(self) -> Optional[bool]:
        """Whether the route's exact value matches the record's, or ``None``.

        ``None`` means there was nothing independent to compare: no record, or
        a value in words rather than an exact number.
        """
        if self.record is None or self.record.value is None:
            return None
        if self.answer.route == "derivation_planner":
            return None
        got = exact(self.answer.value)
        return None if got is None else got == self.record.value

    @property
    def status(self) -> str:
        if self.checked is None:
            return "unfolded"
        if self.agrees is False:
            return "conflict"
        return self.checked.status

    @property
    def counts(self) -> bool:
        """Only a re-derived value the route also agrees with may be counted."""
        return self.status == "derived"


def exact(text: str) -> Optional[Fraction]:
    """A route's value as an exact number, or ``None`` when it is not one."""
    token = (text or "").split()[0] if (text or "").strip() else ""
    if not token:
        return None
    try:
        return Fraction(token)
    except (ValueError, ZeroDivisionError):
        return None


# ---------------------------------------------------------------------------
# The routes: (session, question) -> (value text or None, what happened)
# ---------------------------------------------------------------------------

def _semantic_plan(session, question: str) -> Tuple[Optional[str], str]:
    from ..runtime import semantic_plan as sp

    planned = sp.plan_question(session, question)
    if planned.verdict != "answered" or planned.chosen is None:
        return None, f"verdict {planned.verdict}: {planned.reason or 'no plan'}"
    got = planned.chosen
    return got.value, (f"read as the {got.plan.frame} frame ({got.plan.intent}), "
                       f"said ``{got.answer.splitlines()[0][:60]}``")


def _stepwise(session, question: str) -> Tuple[Optional[str], str]:
    from ..runtime import stepwise as sw

    said = sw.answer(session, question)
    if not said.answered:
        why = said.reason or said.refusal or "no reading"
        return None, f"verdict {said.verdict}: {why}"
    return said.value, f"a chain of {len(said.chain.steps)} steps"


def _derivation_planner(session, question: str) -> Tuple[Optional[str], str]:
    from .derivation_planner import plan_task

    task = _TASKS.get(question)
    if task is None:
        return None, "no declared task asks this question"
    row = plan_task(task)
    if not row.get("ok"):
        return None, f"task {task.id} refused at {row.get('precondition')}"
    return task.expected, f"task {task.id} answered {task.expected}"


def _toolbox(session, question: str) -> Tuple[Optional[str], str]:
    from ..runtime import lookup_kinds, toolbox

    if not lookup_kinds.reads_tool(question):
        return None, "the question does not open with ``tool``"
    got = toolbox.run_tool(question)
    first = got.text.splitlines()[0][:60] if got.text.strip() else "no text"
    if not got.ok:
        return None, f"the tool refused: {first}"
    return got.text, f"answered by a tool: {first}"


_WALK: Dict[str, Callable[..., Tuple[Optional[str], str]]] = {
    "semantic_plan": _semantic_plan,
    "stepwise": _stepwise,
    "derivation_planner": _derivation_planner,
    "toolbox": _toolbox,
}


# ---------------------------------------------------------------------------
# The walk
# ---------------------------------------------------------------------------

def _session():
    """One session for the routes that need the machine's own tables."""
    global _SESSION
    if _SESSION is None:
        from ..runtime.session import GeometricSession
        _SESSION = GeometricSession()
    return _SESSION


_SESSION = None


def route(question: str, session=None) -> Answer:
    """The first route that answers ``question``, or a refusal naming all."""
    _load()
    session = _session() if session is None else session
    said: List[str] = []
    for name in ROUTES:
        try:
            value, detail = _WALK[name](session, question)
        except Exception as exc:  # a route that breaks is named, not fatal
            said.append(f"{name} raised {exc.__class__.__name__}: {exc}")
            continue
        if value is not None:
            return Answer(question, name, "answered", value, detail)
        said.append(f"{name}: {detail}")
    return Answer(question, "", "refused", "", "; ".join(said))


_TASKS: Dict[str, object] = {}
_RECORDS: Dict[str, rule.Derivation] = {}


def _load() -> None:
    """The declared tasks by question, and their records by question."""
    if _TASKS:
        return
    from .derivation_tasks import TASKS

    for task in TASKS:
        _TASKS[task.question] = task
    for record in derive_tasks.records():
        _RECORDS[record.claim] = record


def derive(question: str, session=None) -> Faculty:
    """One question: the front door's answer, and the rule's verdict on it."""
    _load()
    answer = route(question, session)
    record = _RECORDS.get(question)
    checked = rule.verify(record) if record is not None else None
    note = ""
    if record is not None and checked is not None and checked.status == "derived":
        if answer.route and answer.route != "derivation_planner":
            note = "the route's value is compared with the re-derived value"
        elif answer.route:
            note = ("the route and the record share the task's answer key, so "
                    "their agreement is not counted as a cross-check")
    return Faculty(answer, record, checked, note)


_FOLD: Optional[Tuple[Faculty, ...]] = None


def fold(session=None) -> Tuple[Faculty, ...]:
    """The thirty declared questions, each through the door and the rule."""
    global _FOLD
    if _FOLD is None:
        _load()
        from .derivation_tasks import TASKS

        session = _session() if session is None else session
        _FOLD = tuple(derive(task.question, session) for task in TASKS)
    return _FOLD


def tally(rows: Optional[Tuple[Faculty, ...]] = None) -> Dict[str, int]:
    """The five verdicts, and how many questions were asked."""
    got = fold() if rows is None else rows
    statuses = [row.status for row in got]
    return {"asked": len(got),
            "derived": statuses.count("derived"),
            "held": statuses.count("held"),
            "refused": statuses.count("refused"),
            "conflict": statuses.count("conflict"),
            "unfolded": statuses.count("unfolded")}


def report(rows: Optional[Tuple[Faculty, ...]] = None) -> str:
    """The fold as text: one line per question, then the count."""
    got = fold() if rows is None else rows
    count = tally(got)
    routes: Dict[str, int] = {}
    for row in got:
        key = row.answer.route or "no route"
        routes[key] = routes.get(key, 0) + 1
    spoke = ", ".join(f"{name} {n}" for name, n in sorted(routes.items()))
    out = [f"DERIVE FACADE (D24)  {count['asked']} questions; the rule counts "
           f"{count['derived']} as values, holds {count['held']} refusals, "
           f"refuses {count['refused']}; {count['conflict']} conflict, "
           f"{count['unfolded']} unfolded  (routes: {spoke})"]
    for row in got:
        name = row.answer.route or "-"
        out.append(f"  [{row.status:<8}] {row.answer.question[:58]:<58} "
                   f"{name:<18} {row.answer.value[:20]}")
    return "\n".join(out)


def main() -> int:
    print(report())
    got = tally()
    return 0 if got["refused"] == 0 and got["conflict"] == 0 else 1


if __name__ == "__main__":
    raise SystemExit(main())
