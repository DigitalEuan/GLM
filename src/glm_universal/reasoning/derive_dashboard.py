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

*Last altered 14 December 2026 (Phase 274: reach is printed twice -- the
grammar alone from the cached blockers run, and the question path through the
router, run live -- because a user's question does not take the grammar alone).*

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
from typing import Dict, List, Optional

from .blockers import DATA_PATH, faculty_ledger
from .exact_forms import decimal

__all__ = [
    "TARGETS", "declare_ledger", "share", "census", "probe", "task_figure",
    "reach_on_the_question_path", "figures", "report", "main",
]

#: The aim's gates, as `AIM.md` states them.  They are targets, not figures.
TARGETS: Dict[str, str] = {
    "derived_count": "rises toward the live census below",
    "language_probe_correct": ">= 10 / 20 canonical (from 2 / 20)",
    "language_probe_wrong": "<= 1 / 20",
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
    from ..runtime.session import GeometricSession
    from .blockers import run_probe

    class _Routed:
        """The router behind the one method ``run_probe`` asks of a session."""

        def __init__(self, inner) -> None:
            self.inner = inner

        def ask(self, text: str):
            return ask_routed(self.inner, text)

    inner = GeometricSession() if session is None else session
    return dict(run_probe(_Routed(inner)))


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


def _safe_coverage() -> Optional[Dict[str, object]]:
    """Safe coverage from a full evaluation run (``--eval``); slow, and exact."""
    from ..evaluation import harness  # type: ignore
    summarise = getattr(harness, "summarise", None)
    summary = summarise() if callable(summarise) else None
    if not isinstance(summary, dict):
        return None
    correct = int(summary.get("correct", 0))
    wrong = int(summary.get("confidently_wrong", 0))
    refused = int(summary.get("expected_refusals", 0)) or int(
        summary.get("refused", 0))
    denom = correct + refused + wrong
    return {"correct": correct, "expected_refusals": refused,
            "confidently_wrong": wrong,
            "safe_coverage": (decimal(Fraction(correct, denom) * 100,
                                      SHARE_PLACES) if denom else "0.00")}


def report(do_eval: bool = False, do_deep: bool = False) -> str:
    """The dashboard, as text: the ledger, the census, reach, and coverage."""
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
    reach = got["probe"]
    if reach is None:
        out.append("  (no cached blockers.json; run glm_universal.reasoning."
                   "blockers to populate it)")
    else:
        out.append(_line("probe correct", f"{reach['correct']} / 20",
                         TARGETS["language_probe_correct"]))
        out.append(_line("probe wrong", f"{reach['wrong']} / 20",
                         TARGETS["language_probe_wrong"]))
        out.append(_line("probe refused", f"{reach['refused']} / 20"))
        same = reach["paraphrase_same"]
        out.append(_line("paraphrase kept the verdict", f"{same} / 20",
                         "the answer that moved is 20 minus this"))

    #  The same twenty questions on the path a question actually takes: the
    #  router, whose last surface is the typed planner.  Run live, never
    #  cached -- a stale reach figure is worse than an absent one.
    live = reach_on_the_question_path()
    out.append("  -- the question path (the router, run live now)")
    out.append(_line("probe correct", f"{live['canonical']['correct']} / 20",
                     TARGETS["language_probe_correct"]))
    out.append(_line("probe wrong", f"{live['canonical']['wrong']} / 20",
                     TARGETS["language_probe_wrong"]))
    out.append(_line("probe refused", f"{live['canonical']['refused']} / 20"))
    out.append(_line("the same, paraphrased",
                     f"{live['paraphrased']['correct']} correct, "
                     f"{live['paraphrased']['wrong']} wrong, "
                     f"{live['paraphrased']['refused']} refused"))
    out.append(_line("paraphrase kept the verdict", f"{live['stable']} / 20",
                     "all twenty is the target"))

    out.extend(("", "4. Safe coverage"
                + (" (--eval)" if do_eval else "  [run with --eval]")))
    if do_eval:
        coverage = _safe_coverage()
        if coverage is None:
            out.append("  (the evaluation harness has no summarise() to call)")
        else:
            out.append(_line("correct", coverage["correct"]))
            out.append(_line("expected refusals", coverage["expected_refusals"]))
            out.append(_line("CONFIDENT-WRONG", coverage["confidently_wrong"],
                             TARGETS["confident_wrong"]))
            out.append(_line("safe coverage",
                             f"{coverage['safe_coverage']}%"))
    else:
        out.append("  deferred -- run with --eval for the full evaluation.")

    out.extend(("",
                "Read: the ledger's DERIVED is the only class that works the",
                "answer out, and the census beside it is not an increase -- a",
                "derive counts only when a fresh interpreter re-derives it.",
                "A round that moves neither derive nor reach is a cleanup round,",
                "and its record says so (D15, D24)."))
    return "\n".join(out)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--eval", action="store_true",
                        help="also run the full evaluation (slow)")
    parser.add_argument("--deep", action="store_true",
                        help="also name the canonical chain to run")
    parser.add_argument("--json", action="store_true",
                        help="print the figures as JSON instead of the report")
    args = parser.parse_args(argv)
    if args.json:
        print(json.dumps(figures(), indent=1, sort_keys=True))
    else:
        print(report(do_eval=args.eval, do_deep=args.deep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
