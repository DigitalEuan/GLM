"""``glm_universal.reasoning.derive_dashboard`` -- one command that says where the
machine stands on the aim, and what to move next.

*Created 14 December 2026 (Phase 270, from `source_material/ToDo/glm_patch`: the
aim and its instrument, directive D24).*

The aim is one sentence, in `AIM.md`: **grow `derive`, widen `reach`, never
`confident-wrong`.**  This module is its instrument, and it only reads.

It prints two things that are easy to confuse:

* **the round ledger** (:func:`reasoning.blockers.faculty_ledger`) -- how the
  measured results are classed: ``table`` (recall), ``addressed`` (geometric
  recall of a label the register still holds), ``derived`` (no register holds
  the answer).  Only the last is "working it out".
* **the live derivation census** -- the derivation engines that are in the tree
  now and pass their own benchmarks.  The ledger is low because those engines
  are fragmented and sit behind fallbacks, so the census is printed beside it
  rather than claimed as an increase.

The share is exact (D7): a ``Fraction`` of the ledger, written as its fraction
and as a decimal by :func:`reasoning.exact_forms.decimal`.  There is no float on
this path.

What it is not: not a measure of whether the aim is reached, and not a way to
raise the ledger.  A ``derive`` counts when a fresh interpreter re-derives it
(`AIM.md`, guardrail 3), never because a census names an engine.

*Last altered 17 December 2026 (Phase 327: the reader inside the planner surface is named for the meaning composition reader added in Phase 302, whose payload carries `harvested` and no typed plan, so its answers are no longer counted as the grammar's).*

*Last altered 15 December 2026 (Phase 286: the probe is twenty-six questions, so
the report prints the question count from the probe itself instead of a typed
20, the reach targets are read from the declared pass mark, and the reader that
names a question-frame answer is named as `frames` instead of `grammar`).*

*Last altered 14 December 2026 (Phase 276: ``--eval`` reads the stored report
of the three scored sets and launches no fresh interpreter; when the file is
absent it names the one command that takes it).*

*Last altered 14 December 2026 (Phase 275: ``--json`` prints the same two
reach figures the report prints, taken by the same live run; a caller may pass
its reach reading in, so the tests pay for one run and no figure changes; and
``--eval`` prints the three scored sets with their five rates and their
derive-vs-recall split, from `evaluation.scored_sets`, in place of the
summariser that was never there).*

*Last altered 14 December 2026 (Phase 274: reach is printed twice -- the
grammar alone from the cached blockers run, and the question path through the
router, run live -- because a user's question does not take the grammar alone;
and the question path names the reader and the plan that gave each verdict,
because the router's last surface is the typed planner, the grammar and stepwise
together; and the plan's own class is counted, so the reach figure is split into
the answers looked up and the answers worked out).*

*Last altered 14 December 2026 (Phase 272: the planner's thirty tasks are
re-derived one record apiece by `reasoning.derive_tasks`, and the count is
printed beside the census -- six as values, the twenty-four controls held as
refusals).*
"""

from __future__ import annotations

import argparse
import json
from collections import Counter
from fractions import Fraction
from typing import Dict, List, Mapping, Optional

from .blockers import DATA_PATH, PASS_MARK, PROBE, faculty_ledger
from .exact_forms import decimal

__all__ = [
    "TARGETS", "declare_ledger", "share", "census", "probe", "task_figure",
    "reach_on_the_question_path", "figures", "report", "main",
]

#: The aim's gates, as `AIM.md` states them.  They are targets, not figures.
#: The reach targets are read from the declared pass mark and probe size, so a
#: widened probe changes them in exactly one place (:data:`blockers.PASS_MARK`).
TARGETS: Dict[str, str] = {
    "derived_count": "rises toward the live census below",
    "language_probe_correct": (
        f">= {PASS_MARK['correct_at_least']} / {len(PROBE)} canonical "
        f"(from 2 / {len(PROBE)})"),
    "language_probe_wrong": f"<= {PASS_MARK['wrong_at_most']} / {len(PROBE)}",
    "confident_wrong": "0, always",
}

#: The decimal places of the two displayed shares, declared once.
SHARE_PLACES = 2


def declare_ledger() -> Dict[str, int]:
    """The three classes, live from the round ledger."""
    counts = Counter(row["class"] for row in faculty_ledger())
    return {"table": counts.get("table", 0),
            "addressed": counts.get("addressed", 0),
            "derived": counts.get("derived", 0)}


def share(counts: Dict[str, int]) -> Dict[str, str]:
    """The derive share, exact: the fraction, and its decimal by integer work."""
    total = sum(counts.values())
    if total == 0:
        return {"fraction": "0/0", "percent": "0.00"}
    part = Fraction(counts["derived"], total) * 100
    return {"fraction": f"{counts['derived']}/{total}",
            "percent": decimal(part, SHARE_PLACES)}


def census() -> Dict[str, str]:
    """The derivation engines in the tree, each probed live and cheaply.

    This is the capability the ledger is not counting.  A missing engine is
    reported as missing, with its class, never assumed present.
    """
    out: Dict[str, str] = {}
    try:
        from . import derivation_planner as planner
        marks = {row["mark"]: row for row in planner.planner_report()["marks"]}
        exact = marks.get("K1", {})
        refused = marks.get("K3", {})
        out["derivation_planner (tool derivation)"] = (
            f"{exact.get('exact', '?')}/{exact.get('of', '?')} solvable exact, "
            f"{refused.get('held', '?')}/{refused.get('of', '?')} controls "
            f"refused at the first precondition -- "
            f"{'PASSES' if planner.planner_report().get('holds') else 'CHECK'}")
    except Exception as exc:  # pragma: no cover - a missing engine is reported
        out["derivation_planner (tool derivation)"] = (
            f"unavailable ({exc.__class__.__name__})")
    try:
        from ..runtime import stepwise  # noqa: F401
        out["stepwise chain planner"] = (
            "present -- composes chains and stitches unasked intermediates")
    except Exception as exc:  # pragma: no cover
        out["stepwise chain planner"] = f"unavailable ({exc.__class__.__name__})"
    try:
        from ..runtime import semantic_plan  # noqa: F401
        out["typed planner (semantic_plan)"] = (
            "present -- turns a question into typed plans, licensed or refused")
    except Exception as exc:  # pragma: no cover
        out["typed planner (semantic_plan)"] = (
            f"unavailable ({exc.__class__.__name__})")
    try:
        from ..engineering import wheels
        out["wheel derivability (is_derivable)"] = (
            "present -- span membership with a certificate "
            f"({'callable' if hasattr(wheels, 'is_derivable') else 'missing'})")
    except Exception as exc:  # pragma: no cover
        out["wheel derivability (is_derivable)"] = (
            f"unavailable ({exc.__class__.__name__})")
    try:
        from . import hypothesis_engine  # noqa: F401
        out["hypothesis engine (tool conjecture/rule30)"] = "present"
    except Exception as exc:  # pragma: no cover
        out["hypothesis engine (tool conjecture/rule30)"] = (
            f"unavailable ({exc.__class__.__name__})")
    return out


def probe() -> Optional[Dict[str, object]]:
    """The language-probe figures from the cached blockers run, if there is one."""
    if not DATA_PATH.exists():
        return None
    try:
        figures = json.loads(DATA_PATH.read_text(encoding="utf-8"))["figures"]
    except (OSError, KeyError, json.JSONDecodeError):
        return None
    return {"correct": figures.get("probe.canonical.correct"),
            "wrong": figures.get("probe.canonical.wrong"),
            "refused": figures.get("probe.canonical.refused"),
            #  ``probe.stable`` counts the questions whose paraphrase kept the
            #  canonical verdict; the ones that moved are 20 minus this.
            "paraphrase_same": figures.get("probe.stable"),
            "derived_count_cached": figures.get("faculty.derived_count")}


def reader_of(solution: object) -> str:
    """The reader inside the router's surface that gave this verdict.

    The surface's name is not enough.  The router's last surface, ``planner``,
    is the meaning composition reader, the typed planner, then the grammar,
    then -- on a refusal -- stepwise, so a figure quoted for ``planner`` is not
    the typed planner's own.  A plan in the solution's payload is the typed
    planner's reading, a chain is stepwise's, a harvested-meaning payload is
    the meaning composition reader's, and anything else is the grammar.
    """
    payload = getattr(solution, "payload", None)
    if isinstance(payload, dict):
        if payload.get("plan") is not None:
            return "typed planner"
        if payload.get("chain") is not None:
            return "stepwise"
        if payload.get("harvested"):
            return "nl composition"
        if payload.get("surface") == "frames":
            return "frames"
    return "grammar"


def chosen_plan(solution: object) -> Dict[str, str]:
    """The plan that answered, as its frame and its faculty, or ``{}``.

    The typed planner puts the chosen plan in the solution's payload.  Its frame
    is the smallest true name of the plan, and its faculty says whether the
    answer was looked up (``table``) or worked out (``derive``) -- the split
    `BUILD_ORDER.md` #3 asks for as a first-class figure.
    """
    payload = getattr(solution, "payload", None)
    if not isinstance(payload, dict):
        return {}
    plan = payload.get("plan")
    if isinstance(plan, tuple) and plan and isinstance(plan[0], dict):
        plan = plan[0]
    if not isinstance(plan, dict):
        return {}
    return {"frame": str(plan.get("frame") or ""),
            "faculty": str(plan.get("faculty") or "")}


def plan_of(solution: object) -> str:
    """The frame of the plan that answered, or ``""`` when none did."""
    return chosen_plan(solution).get("frame", "")


def faculty_of(solution: object) -> str:
    """``table`` or ``derive``, as the answering plan classes itself."""
    return chosen_plan(solution).get("faculty", "")


def reach_on_the_question_path(session=None) -> Dict[str, object]:
    """The probe again, through the router: the path a question takes.

    :func:`reasoning.blockers.run_probe` asks ``GeometricSession.ask``, which
    is the grammar alone, so its 2 correct of 20 is the grammar's figure.  A
    user's question is read by :func:`glm_universal.runtime.router.ask_routed`,
    whose surfaces end with the typed planner.  This runs the same twenty
    questions and their paraphrases through that path and scores them with the
    same declared rule (:func:`reasoning.blockers.run_probe` itself -- one
    definition), so the two figures can be read side by side.

    It is run live and cached nowhere: it is the aim's reach line, and a stale
    reach figure is worse than an absent one.  It is not in :func:`figures`,
    which ``tools brief`` prints, so its cost is paid only here.
    """
    from ..runtime.router import ask_routed
    from ..runtime.router import reader_of as surface_of
    from ..runtime.session import GeometricSession
    from .blockers import run_probe

    seen: Dict[str, Dict[str, str]] = {}

    class _Routed:
        """The router behind the one method ``run_probe`` asks of a session.

        It also writes down, for every text it is asked, the surface that read
        it and the reader inside that surface that gave the verdict.
        """

        def __init__(self, inner) -> None:
            self.inner = inner

        def ask(self, text: str):
            solution = ask_routed(self.inner, text)
            seen[text] = {"surface": surface_of(text),
                          "reader": reader_of(solution),
                          "plan": plan_of(solution),
                          "faculty": faculty_of(solution)}
            return solution

    inner = GeometricSession() if session is None else session
    report = dict(run_probe(_Routed(inner)))

    #  Per question, and counted per surface and per reader, so a figure for
    #  the question path can be read as whose reading it was.
    answers: Dict[str, Dict[str, Dict[str, str]]] = {}
    by_surface = {"canonical": {}, "paraphrased": {}}
    by_reader = {"canonical": {}, "paraphrased": {}}
    by_frame = {"canonical": {}, "paraphrased": {}}
    by_faculty = {"canonical": {}, "paraphrased": {}}
    for row in report["rows"]:
        found: Dict[str, Dict[str, str]] = {}
        for which, text in (("canonical", "question"),
                            ("paraphrased", "paraphrase")):
            got = dict(seen.get(str(row[text]),
                                {"surface": "none", "reader": "none",
                                 "plan": ""}))
            found[which] = got
            if got["plan"]:
                frames = by_frame[which]                    # type: ignore[index]
                frames[got["plan"]] = frames.get(got["plan"], 0) + 1
            if got["faculty"]:
                classes = by_faculty[which]                 # type: ignore[index]
                classes[got["faculty"]] = classes.get(got["faculty"], 0) + 1
            verdict = str(row[which]["verdict"])     # type: ignore[index]
            for counts, name in ((by_surface, got["surface"]),
                                 (by_reader, got["reader"])):
                bucket = counts[which].setdefault(              # type: ignore[index]
                    name, {"correct": 0, "wrong": 0, "refused": 0})
                bucket[verdict] = bucket.get(verdict, 0) + 1
        answers[str(row["key"])] = found
    report["answers"] = answers
    report["by_surface"] = by_surface
    report["by_reader"] = by_reader
    report["by_frame"] = by_frame
    report["by_faculty"] = by_faculty
    report["plans_named"] = {
        which: sum(1 for found in answers.values() if found[which]["plan"])
        for which in ("canonical", "paraphrased")}
    return report


def task_figure() -> Dict[str, object]:
    """The planner's thirty tasks, each re-derived by a fresh interpreter.

    A failure is reported with its class, never hidden and never counted: a
    task left unchecked is not a task that passed.
    """
    try:
        from . import derive_tasks
        return dict(derive_tasks.tally())
    except Exception as exc:  # pragma: no cover - a broken rule is named
        return {"error": f"{exc.__class__.__name__}: {exc}"}


def figures() -> Dict[str, object]:
    """Every figure the report prints, as exact values and exact strings."""
    from . import derive_rule

    ledger = declare_ledger()
    return {
        "ledger": ledger,
        "share": share(ledger),
        "census": census(),
        "probe": probe(),
        #  The only count that may enter the ledger: results a fresh
        #  interpreter re-derives (directive D24's rule).
        "rule": derive_rule.count(),
        #  The planner's own thirty tasks under the same rule: six values,
        #  twenty-four refusals held, none refused.
        "tasks": task_figure(),
        "targets": dict(TARGETS),
    }


def _line(label: str, value: object, target: str = "") -> str:
    suffix = f"   target: {target}" if target else ""
    return f"  {label:<32} {value}{suffix}"


def report(do_eval: bool = False, do_deep: bool = False,
           reach: Optional[Dict[str, object]] = None,
           jobs: int = 1,
           scored: Optional[Mapping[str, object]] = None) -> str:
    """The dashboard, as text: the ledger, the census, reach, and the sets.

    ``reach`` takes an already-taken question-path reading, so a caller that
    has run it once prints the same figures without paying for a second run.
    Its absence means "run it now", which is what the command does.

    ``scored`` takes an already-loaded report of the three scored sets.  Its
    absence means "read the stored report", which launches no fresh
    interpreter: a dashboard read must cost seconds, not the forty minutes a
    fresh run of 402 cases costs.
    """
    got = figures()
    ledger = got["ledger"]
    ratio = got["share"]
    out: List[str] = ["GLM derive dashboard -- where the machine stands on the aim",
                      "=" * 66, "",
                      "1. The round ledger -- the number a record quotes"]
    out.append(_line("table (recall)", ledger["table"]))
    out.append(_line("addressed (geometric recall)", ledger["addressed"]))
    out.append(_line("DERIVED (works it out)", ledger["derived"],
                     TARGETS["derived_count"]))
    out.append(_line("derive share",
                     f"{ratio['fraction']} ({ratio['percent']}%)"))

    out.extend(("", "2. The live derivation census -- what the ledger omits"))
    for name, state in got["census"].items():
        out.append(_line(name, state))
    rule = got["rule"]
    out.append(_line("re-derived by a fresh interpreter",
                     f"{rule['derived']} of {rule['of']}",
                     "the only class that may enter the ledger"))
    tasks = got["tasks"]
    if tasks.get("error"):
        out.append(_line("planner tasks re-derived",
                         f"could not run: {tasks['error']}"))
    else:
        out.append(_line("planner tasks re-derived",
                         f"{tasks['derived']} of {tasks['of']} as values; "
                         f"{tasks['held']} refusals held; "
                         f"{tasks['refused']} refused"))

    if do_deep:
        out.extend(("", "   --deep: the canonical chain, run from the command line",
                    "     GLM.py -q \"given voltage = 12 and resistance = 4, "
                    "what is the power?\""))

    out.extend(("", "3. Language reach"))
    out.append("  -- the grammar alone (the cached blockers run)")
    grammar = got["probe"]
    total = len(PROBE)
    if grammar is None:
        out.append("  (no cached blockers.json; run glm_universal.reasoning."
                   "blockers to populate it)")
    else:
        out.append(_line("probe correct", f"{grammar['correct']} / {total}",
                         TARGETS["language_probe_correct"]))
        out.append(_line("probe wrong", f"{grammar['wrong']} / {total}",
                         TARGETS["language_probe_wrong"]))
        out.append(_line("probe refused", f"{grammar['refused']} / {total}"))
        same = grammar["paraphrase_same"]
        out.append(_line("paraphrase kept the verdict", f"{same} / {total}",
                         f"the answer that moved is {total} minus this"))

    #  The same declared questions on the path a question actually takes: the
    #  router, whose last surface is the typed planner.  Run live, never
    #  cached -- a stale reach figure is worse than an absent one -- unless
    #  the caller has just taken it and passes it in.
    live = reach if reach is not None else reach_on_the_question_path()
    live_total = live["questions"]
    out.append("  -- the question path (the router, run live now)")
    out.append(_line("probe correct",
                     f"{live['canonical']['correct']} / {live_total}",
                     TARGETS["language_probe_correct"]))
    out.append(_line("probe wrong",
                     f"{live['canonical']['wrong']} / {live_total}",
                     TARGETS["language_probe_wrong"]))
    out.append(_line("probe refused",
                     f"{live['canonical']['refused']} / {live_total}"))
    out.append(_line("the same, paraphrased",
                     f"{live['paraphrased']['correct']} correct, "
                     f"{live['paraphrased']['wrong']} wrong, "
                     f"{live['paraphrased']['refused']} refused"))
    out.append(_line("paraphrase kept the verdict",
                     f"{live['stable']} / {live_total}",
                     f"all {live_total} is the target"))

    #  Whose reading each figure is.  The router's last surface is the typed
    #  planner, the grammar and stepwise together, so the surface's name alone
    #  would let 19 / 26 be read as the typed planner's own.
    for which in ("canonical", "paraphrased"):
        said = "; ".join(
            f"{name} {b['correct']} correct, {b['wrong']} wrong, "
            f"{b['refused']} refused"
            for name, b in sorted(live["by_reader"][which].items()))
        out.append(_line(f"by reader ({which})", said))
    said = "; ".join(
        f"{name} {sum(b.values())} of {live_total}"
        for name, b in sorted(live["by_surface"]["canonical"].items()))
    out.append(_line("by surface (canonical)", said))
    said = "; ".join(f"{name} {count}" for name, count
                     in sorted(live["by_frame"]["canonical"].items()))
    out.append(_line("the plan that answered (canonical)", said))
    out.append(_line("answers carrying a plan",
                     f"{live['plans_named']['canonical']} of {live_total} "
                     f"canonical, {live['plans_named']['paraphrased']} of "
                     f"{live_total} paraphrased"))
    for which in ("canonical", "paraphrased"):
        classes = live["by_faculty"][which]
        said = "; ".join(f"{name} {count}"
                         for name, count in sorted(classes.items()))
        unplanned = live_total - sum(classes.values())
        out.append(_line(f"derive or recall ({which})",
                         f"{said}; {unplanned} with no plan",
                         "recall is not a derive (AIM.md)"))
    out.append("  the surface, the reader and the plan that gave each verdict, "
               "canonical | paraphrased:")
    for key, found in live["answers"].items():
        first, second = found["canonical"], found["paraphrased"]
        out.append(f"    {key:<16} {first['surface']:<9} "
                   f"{first['reader']:<14} {first['plan'] or '-':<8} | "
                   f"{second['surface']:<9} {second['reader']:<14} "
                   f"{second['plan'] or '-'}")

    out.extend(("", "4. The three scored sets"
                + (" (--eval, the stored report)" if do_eval
                   else "  [read with --eval]")))
    if do_eval:
        #  `BUILD_ORDER.md` #3: the three sets, the five rates, and the
        #  derive-vs-recall split of each.  The reading is stored, so this
        #  prints it and launches no fresh interpreter; a stale figure says
        #  the day it was taken, and the command that retakes it is named.
        from ..evaluation import scored_sets
        got = scored_sets.load() if scored is None else scored
        if got is None:
            out.append(
                f"  no stored report at {scored_sets.stored_path()}")
            out.append("  take one with: PYTHONPATH=src python -m "
                       "glm_universal.evaluation.scored_sets --store")
        else:
            out.extend(scored_sets.render(got).splitlines())
    else:
        out.append("  deferred -- --eval reads the stored report of the "
                   "three scored sets: five rates each, and the "
                   "derive-vs-recall split.  Take it with "
                   "`evaluation.scored_sets --store`.")

    out.extend(("",
                "Read: the ledger's DERIVED is the only class that works the",
                "answer out, and the census beside it is not an increase -- a",
                "derive counts only when a fresh interpreter re-derives it.",
                "A round that moves neither derive nor reach is a cleanup round,",
                "and its record says so (D15, D24)."))
    return "\n".join(out)


def main(argv: Optional[List[str]] = None,
         reach: Optional[Dict[str, object]] = None,
         scored: Optional[Mapping[str, object]] = None) -> int:
    """The command.  ``reach`` and ``scored`` are seams for a test."""
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--eval", action="store_true",
                        help="read the stored report of the three scored sets "
                             "(five rates each; no fresh interpreter)")
    parser.add_argument("--deep", action="store_true",
                        help="also name the canonical chain to run")
    parser.add_argument("--json", action="store_true",
                        help="print the figures as JSON instead of the report"
                             " -- the two reach figures included")
    parser.add_argument("--jobs", type=int, default=1,
                        help="fresh interpreters at once, for --eval")
    args = parser.parse_args(argv)
    live = reach if reach is not None else reach_on_the_question_path()
    if args.json:
        payload = dict(figures())
        #  The reach figures the report prints, in the machine-readable form:
        #  the grammar alone (cached) and the question path (just taken).
        payload["reach"] = {"grammar_alone": probe(),
                            "question_path": live,
                            "targets": {key: TARGETS[key] for key in
                                        ("language_probe_correct",
                                         "language_probe_wrong")}}
        print(json.dumps(payload, indent=1, sort_keys=True, default=str))
    else:
        print(report(do_eval=args.eval, do_deep=args.deep, reach=live,
                     jobs=args.jobs, scored=scored))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
