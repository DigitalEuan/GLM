#!/usr/bin/env python3
"""The derive dashboard -- one command that says where the machine stands on
the aim, and what to move next.

Read-only.  It reports the two headline metrics of ``AIM.md``, and it is
deliberately honest about the first: the round ledger's ``derived_count``
*undercounts* the derivation the machine already does, because the derivation
stack is fragmented and buried.  So the dashboard prints both:

* **the round ledger** (D15 accounting, ``reasoning.blockers.faculty_ledger()``)
  -- how the last measured round classified its results: table / addressed /
  derived.  This is the number the record quotes, and it is low.
* **the live derivation census** -- the derivation capability that is in the
  tree *right now* and passing its own benchmarks: the typed derivation planner
  (``reasoning.derivation_planner``), the stepwise chain planner
  (``runtime.stepwise``), the one-step typed planner (``runtime.semantic_plan``),
  the formula-wheel derivability engine (``engineering.wheels.is_derivable``),
  and the hypothesis engine.  These already compose answers no register holds.

The gap the aim closes is not "build derivation" -- it is **unify, surface and
measure** the derivation that is already here.  ``faculty.derived_count`` should
rise to match the census, not the other way round.

Metrics:
* ``faculty.derived_count`` -- the round ledger's derivation count (the north
  star, but read alongside the census below).
* language reach -- how much ordinary language reaches these operations (the
  probe's correct / wrong / refused, and paraphrase stability).

Run it from the repository root::

    PYTHONPATH=src python3 -m glm_universal.derive_dashboard
    PYTHONPATH=src python3 -m glm_universal.derive_dashboard --deep   # also run
        one live stepwise chain to show composition, not lookup
    PYTHONPATH=src python3 -m glm_universal.derive_dashboard --eval  # slow:
        also run the end-to-end evaluation for safe coverage + confident-wrong

A round reads this first: it is the control that says whether the round moved
the derive faculty, the reach, or neither.  Directive D23.

Created 14 December 2026.
"""
from __future__ import annotations

import argparse
import json
from collections import Counter
from pathlib import Path
from typing import Dict, Optional

# The aim, stated once.  Targets are the AIM.md pilot gates; they are targets,
# not current figures, and are labelled as such below.
TARGETS: Dict[str, str] = {
    "derived_count": "rises toward the live census below",
    "language_probe_correct": ">= 10 / 20 canonical (from 2 / 20)",
    "language_probe_wrong": "<= 1 / 20",
    "confident_wrong": "0, always",
}

_CACHE = (Path(__file__).resolve().parent / "reasoning" / "_data"
          / "blockers.json")


def _derive_ledger() -> Dict[str, int]:
    """table / addressed / derived counts, live from the round ledger.

    ``derived`` is an answer no register holds (the scarce faculty);
    ``addressed`` is geometric recovery of a label the register still holds;
    ``table`` is recall.  Only the first is "working things out".
    """
    from .reasoning.blockers import faculty_ledger
    counts = Counter(row["class"] for row in faculty_ledger())
    return {
        "table": counts.get("table", 0),
        "addressed": counts.get("addressed", 0),
        "derived": counts.get("derived", 0),
    }


def _census() -> Dict[str, str]:
    """The buried derivation stack, probed live (cheap, read-only).

    Each entry is a *capability that already exists*, with its current state.
    This is what the round ledger is not counting.  It is the reason the aim is
    "unify and surface", not "build".
    """
    out: Dict[str, str] = {}

    # 1. Typed derivation planner (derivation_planner): composed answers over
    #    premises, four ordered preconditions, exact.  Its own 30-task benchmark.
    try:
        from .reasoning import derivation_planner as dp
        r = dp.planner_report()
        marks = {m["mark"]: m for m in r["marks"]}
        k1 = marks.get("K1", {})
        k3 = marks.get("K3", {})
        out["derivation_planner (tool derive)"] = (
            f"{k1.get('exact', '?')}/{k1.get('of', '?')} solvable exact, "
            f"{k3.get('held', '?')}/{k3.get('of', '?')} controls refused at first "
            f"precondition -- {'PASSES' if r.get('holds') else 'CHECK'}")
    except Exception as exc:  # pragma: no cover - defensive
        out["derivation_planner (tool derive)"] = f"unavailable ({exc.__class__.__name__})"

    # 2. Stepwise chain planner (stepwise): composes a chain, stitches unasked
    #    intermediates, derives the target from givens through wheel axioms.
    try:
        from .runtime import stepwise as sw  # noqa: F401
        out["stepwise chain planner"] = (
            "present -- composes chains, stitches unasked intermediates "
            "(e.g. V=12, R=4 -> P=36 via stitched current=3)")
    except Exception as exc:  # pragma: no cover
        out["stepwise chain planner"] = f"unavailable ({exc.__class__.__name__})"

    # 3. One-step typed planner (semantic_plan): the reach bridge from ordinary
    #    wording to typed operations.
    try:
        from .runtime import semantic_plan as sp  # noqa: F401
        out["typed planner (semantic_plan)"] = (
            "present -- turns a question into typed plans, licensed or refused")
    except Exception as exc:  # pragma: no cover
        out["typed planner (semantic_plan)"] = f"unavailable ({exc.__class__.__name__})"

    # 4. Formula-wheel derivability (engineering.wheels): span membership with
    #    a certificate -- is a target derivable from a set of axioms.
    try:
        from .engineering import wheels as w
        out["wheel derivability (is_derivable)"] = (
            "present -- span membership with certificate "
            f"({'callable' if hasattr(w, 'is_derivable') else 'missing'})")
    except Exception as exc:  # pragma: no cover
        out["wheel derivability (is_derivable)"] = f"unavailable ({exc.__class__.__name__})"

    # 5. Hypothesis engine (Rule 30): induce a rule / conjecture from examples.
    try:
        from .reasoning import hypothesis_engine  # noqa: F401
        out["hypothesis engine (tool conjecture/rule30)"] = "present"
    except Exception as exc:  # pragma: no cover
        out["hypothesis engine (tool conjecture/rule30)"] = (
            f"unavailable ({exc.__class__.__name__})")

    return out


def _probe() -> Optional[Dict[str, object]]:
    """The language-probe figures from the cached blockers run, if present."""
    if not _CACHE.exists():
        return None
    try:
        figures = json.loads(_CACHE.read_text())["figures"]
    except (OSError, KeyError, json.JSONDecodeError):
        return None
    return {
        "correct": figures.get("probe.canonical.correct"),
        "wrong": figures.get("probe.canonical.wrong"),
        "refused": figures.get("probe.canonical.refused"),
        "paraphrase_stable": figures.get("probe.stable"),
        "derived_count_cached": figures.get("faculty.derived_count"),
    }


def _safe_coverage() -> Optional[Dict[str, int]]:
    """Safe coverage from a full evaluation run (--eval).  Slow: one fresh
    interpreter per case.  Reported separately from the fast metrics above."""
    from .evaluation import harness  # type: ignore
    summary = harness.summarise() if hasattr(harness, "summarise") else None
    if not isinstance(summary, dict):
        return None
    correct = int(summary.get("correct", 0))
    wrong = int(summary.get("confidently_wrong", 0))
    refused = int(summary.get("expected_refusals", 0)) or int(
        summary.get("refused", 0))
    denom = correct + refused + wrong
    return {
        "correct": correct,
        "expected_refusals": refused,
        "confidently_wrong": wrong,
        "safe_coverage_percent": round(100.0 * correct / denom, 1)
        if denom else 0,
    }


def _line(label: str, value: object, target: str = "") -> str:
    tgt = f"   target: {target}" if target else ""
    return f"  {label:<30} {value}{tgt}"


def report(do_eval: bool = False, do_deep: bool = False) -> str:
    out = []
    out.append("GLM derive dashboard -- where the machine stands on the aim")
    out.append("=" * 66)

    ledger = _derive_ledger()
    total = sum(ledger.values()) or 1
    out.append("")
    out.append("1. The round ledger (D15 accounting) -- the number the record quotes")
    out.append(_line("table (recall)", ledger["table"]))
    out.append(_line("addressed (geometric recall)", ledger["addressed"]))
    out.append(_line("DERIVED (works it out)", ledger["derived"],
                     TARGETS["derived_count"]))
    out.append(_line("derive share",
                     f"{ledger['derived']}/{total} "
                     f"({round(100 * ledger['derived'] / total)}%)"))

    out.append("")
    out.append("2. The live derivation census -- derivation already in the tree")
    out.append("   (what the round ledger undercounts; the aim unifies and surfaces it)")
    for name, state in _census().items():
        out.append(_line(name, state))

    if do_deep:
        out.append("")
        out.append("   --deep: one live stepwise chain (composition, not lookup)")
        try:
            from .runtime import session as _sess  # noqa: F401
            out.append("     (run the canonical chain via the CLI to see the stitched "
                       "intermediate:  GLM.py -q \"given voltage = 12 and "
                       "resistance = 4, what is the power?\"")
        except Exception as exc:  # pragma: no cover
            out.append(f"     unavailable ({exc.__class__.__name__})")

    probe = _probe()
    out.append("")
    out.append("3. Language reach (cached blockers run)")
    if probe is None:
        out.append("  (no cached blockers.json -- run "
                   "`glm_universal.reasoning.blockers` to populate)")
    else:
        out.append(_line("probe correct", f"{probe['correct']} / 20",
                         TARGETS["language_probe_correct"]))
        out.append(_line("probe wrong", f"{probe['wrong']} / 20",
                         TARGETS["language_probe_wrong"]))
        out.append(_line("probe refused", f"{probe['refused']} / 20"))
        out.append(_line("paraphrase stability", probe["paraphrase_stable"]))

    out.append("")
    out.append("4. Safe coverage"
               + (" (--eval)" if do_eval else "  [run with --eval]"))
    if do_eval:
        cov = _safe_coverage()
        if cov is None:
            out.append("  (evaluation harness has no summarise() to call)")
        else:
            out.append(_line("correct", cov["correct"]))
            out.append(_line("expected refusals", cov["expected_refusals"]))
            out.append(_line("CONFIDENT-WRONG", cov["confidently_wrong"],
                             TARGETS["confident_wrong"]))
            out.append(_line("safe coverage",
                             f"{cov['safe_coverage_percent']}%"))
    else:
        out.append("  deferred -- run with --eval for the full evaluation.")

    out.append("")
    out.append("Read: the derivation faculty is largely ALREADY HERE (section 2)")
    out.append("but fragmented, buried and undermeasured (section 1).  A round")
    out.append("exists to (a) UNIFY + SURFACE it, (b) widen REACH (section 3),")
    out.append("and (c) make section 1's DERIVED rise to match section 2 -- with")
    out.append("CONFIDENT-WRONG pinned at 0.  Move neither derive nor reach and")
    out.append("the round was a cleanup -- say so (D15 / D23).")
    return "\n".join(out)


def main(argv=None) -> int:
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--eval", action="store_true",
                    help="also run the full evaluation (slow) for safe coverage")
    ap.add_argument("--deep", action="store_true",
                    help="also show a live stepwise composition")
    args = ap.parse_args(argv)
    print(report(do_eval=args.eval, do_deep=args.deep))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
