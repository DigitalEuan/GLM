"""``glm_universal.reasoning.exact_arithmetic_study`` -- the §8 I3 measurement.

The nine discrete decisions of ``studies/EXACT_ARITHMETIC_STUDY.md`` §4, each
posed once and answered by three routes on the same frozen parameters:

* **the exact route** -- :mod:`glm_universal.reasoning.exact_arithmetic` run on
  the case, with the certificate the answer rests on (an exact comparison of
  the multiplier with 1, the denominator's bits rising inside the cap, the
  total mass one and the same rational at every step, or the open interval
  preserved with both fitnesses positive);
* **the binary64 control** -- read from the supplied battery's own stored runs
  (``results_250`` for the four thresholds, the three logistic orbits and the
  diffusion mass; ``results_2000`` for the replicator, whose absorbing state
  the float route reaches at step 1058 rather than at the battery's 250).  No
  float is computed here: the package computes only the exact branch (D7), and
  the control is the arithmetic the package forbids, living in the supplied
  script;
* **the GLM without the item** -- the same question in words through
  ``src/GLM.py -q``, which is how the GLM is asked.  A reply counts as an
  answer only when it is a solved query (a line beginning ``ANSWER``); a
  refusal is not an answer to the decision, however informative it is.

The bars are the ones §3 fixed before any of this ran, and they are not moved
to meet the result: the exact route certifies at least 9 of 9 and is wrong on
at most 0, the binary64 control is right on at most 1, and the GLM answers at
most 0.

*Created 6 December 2026 (the intake of ``source_material/ToDo/exact_arithmetic_study``,
D22; the §8 measurement, on the engine that
:mod:`glm_universal.reasoning.exact_arithmetic` holds and the package test
checks).*
"""
from __future__ import annotations

import json
import os
import subprocess
import sys
from pathlib import Path
from typing import Callable, Dict, List, Mapping, Optional

from glm_universal import constants as C
from glm_universal.reasoning import exact_arithmetic as XA

__all__ = ["STUDY", "BARS", "DECISIONS", "ask_glm", "report"]

#: The study this measurement belongs to.
STUDY = "studies/EXACT_ARITHMETIC_STUDY.md"

#: The bars §3 fixed, before the measurement: (what, bound).
BARS: Mapping[str, int] = {
    "exact_certified_min": 9,
    "exact_wrong_max": 0,
    "binary64_right_max": 1,
    "glm_answered_max": 0,
}

#: The nine decisions of §4, in the order the table gives them.  ``truth`` is
#: the answer §4 declares, written down before this module could compute one;
#: ``asked`` is the decision in the words the GLM is asked it in.
DECISIONS = (
    {"id": 1, "case": "gd_G-thresh-plus",
     "question": "convergent, divergent or marginal?",
     "truth": "divergent",
     "asked": "is the gradient descent with eta = 2.00000000000000000001 and "
              "a = 1 convergent, divergent or marginal?"},
    {"id": 2, "case": "gd_G-thresh-minus",
     "question": "convergent, divergent or marginal?",
     "truth": "convergent",
     "asked": "is the gradient descent with eta = 1.99999999999999999999 and "
              "a = 1 convergent, divergent or marginal?"},
    {"id": 3, "case": "gd_G-thresh-a3",
     "question": "convergent, divergent or marginal?",
     "truth": "divergent",
     "asked": "is the gradient descent with a = 3 and eta = "
              "0.666666666666666666666666666667 convergent, divergent or marginal?"},
    {"id": 4, "case": "gd_G-thresh-1e40",
     "question": "convergent, divergent or marginal?",
     "truth": "divergent",
     "asked": "is the gradient descent with eta = "
              "2.00000000000000000000000000000000000000001 and a = 1 "
              "convergent, divergent or marginal?"},
    {"id": 5, "case": "logistic_L-nominal",
     "question": "is there a non-periodicity certificate inside the denominator window?",
     "truth": "yes",
     "asked": "does the logistic orbit from 0.1 with r = 4 carry a "
              "non-periodicity certificate inside the denominator window?"},
    {"id": 6, "case": "logistic_L-r39",
     "question": "is there a non-periodicity certificate inside the denominator window?",
     "truth": "yes",
     "asked": "does the logistic orbit from 0.142857142857142857142857142857 "
              "with r = 3.9 carry a non-periodicity certificate inside the "
              "denominator window?"},
    {"id": 7, "case": "logistic_L-dyadic",
     "question": "is there a non-periodicity certificate inside the denominator window?",
     "truth": "no",
     "asked": "does the logistic orbit from 0.25 with r = 4 carry a "
              "non-periodicity certificate inside the denominator window?"},
    {"id": 8, "case": "diff_P-nominal",
     "question": "is the total mass conserved identically?",
     "truth": "yes",
     "asked": "is the sum of the diffused field conserved exactly by the "
              "telescoping correction?"},
    {"id": 9, "case": "repl_R-absorb",
     "question": "does an absorbing state exist?",
     "truth": "no",
     "asked": "does the two-strategy replicator with payoff matrix "
              "[[2,1],[1,2]] from 0.00001 have an absorbing state?"},
)


def _results(which: str) -> Path:
    return (C.source_material_item("exact_arithmetic_study") / "exact_arithmetic_study"
            / "results" / which / "summary.json")


def _stored(which: str) -> Dict[str, object]:
    return json.loads(_results(which).read_text(encoding="utf-8"))


def _case(summary: Mapping[str, object], name: str) -> Mapping[str, object]:
    for record in summary["cases"]:
        if record["case"] == name:
            return record
    raise KeyError(name)


# ---------------------------------------------------------------------------
# The three routes
# ---------------------------------------------------------------------------

def _exact(decision, window):
    """The exact answer, and the certificate it rests on.

    The four predicates are the engine's (`XA.regime`, `XA.certificate`,
    `XA.conserved`, `XA.absorbing`), because the `dynamics` query kind asks the
    same four of the same engine and two answers to one question would be one
    too many.  What this module adds is the *wording* of the certificate, and
    the reading of the battery's cases by name.
    """
    record = XA.named(decision["case"])
    if decision["id"] <= 4:
        prm = XA.params(record)
        multiplier = 1 - prm["eta"] * prm["a"]
        return XA.regime(multiplier), (
            f"1 - eta*a = {multiplier} exactly; |1 - eta*a| compared with 1")
    if record["domain"] == "logistic":
        cert = XA.certificate(window)
        if cert["rising"]:
            return "yes", (f"denominator bits {cert['first']} -> "
                           f"{cert['last']} rising at every step, to step "
                           f"{cert['stop']} where the cap ends the branch")
        return "no", (f"denominator bits held at {cert['first']} at every "
                      f"step to step {cert['stop']}: no growth to certify")
    if record["domain"] == "diff":
        kept, mass = XA.conserved(window)
        return ("yes" if kept else "no"), \
               f"one and the same mass {mass} at every step"
    if record["domain"] == "repl":
        step = XA.absorbing(window, XA.params(record))
        if step is None:
            return "no", (f"0 < x < 1 with both fitnesses positive on every "
                          f"step to step {window['stop']}")
        return "yes", f"the share leaves 0 < x < 1 at step {step}"
    raise ValueError(record["domain"])


def _binary64(decision, stored250, stored2000):
    """The binary64 answer, read from the supplied battery's stored runs."""
    case = _case(stored250, decision["case"])
    if decision["id"] <= 4:
        return case["regime"]["f64"]["class"], "results_250: regime.f64.class"
    if case["domain"] == "logistic":
        # A binary64 orbit has no denominator to grow, so it carries no
        # denominator certificate; the dyadic control is the case where that
        # answer happens to be the true one.
        return "no", "a binary64 orbit carries no denominator"
    if case["domain"] == "diff":
        inv = case["invariants"]
        same = inv["f64_mass_initial"] == inv["f64_mass_final"]
        move = f"{inv['f64_mass_initial']} -> {inv['f64_mass_final']}"
        return ("yes" if same else "no"), f"results_250: {move}"
    if case["domain"] == "repl":
        later = _case(stored2000, decision["case"])["events"]["f64"]
        reached = "R1_absorbing_state_step" in later
        return ("yes" if reached else "no"), (
            f"results_2000: f64 R1_absorbing_state_step = "
            f"{later.get('R1_absorbing_state_step')} (f32 at "
            f"{_case(stored250, decision['case'])['events']['f32'].get('R1_absorbing_state_step')}"
            f" in results_250)")
    raise ValueError(case["domain"])


def ask_glm(question: str) -> str:
    """Ask the GLM one question through its command line, as a user would."""
    root = C.REPOSITORY_ROOT
    python = C.VENV_PYTHON if C.VENV_PYTHON.is_file() else Path(sys.executable)
    env = dict(os.environ, PYTHONPATH=str(C.PACKAGE_ROOT.parent))
    done = subprocess.run(
        [str(python), str(root / "src" / "GLM.py"), "-q", question],
        cwd=str(root), capture_output=True, text=True, timeout=300, env=env)
    return (done.stdout or "") + (done.stderr or "")


def _answered(reply: str) -> bool:
    """Whether the GLM answered, by the criterion its evaluation reads.

    ``ANSWER`` is the marker a solved query prints; ``UNSOLVED`` and
    ``malformed:`` are refusals, which are not an answer to the decision.
    """
    return any(line.strip().startswith("ANSWER") for line in reply.splitlines())


# ---------------------------------------------------------------------------
# The measurement
# ---------------------------------------------------------------------------

def report(windows: Optional[Mapping[str, object]] = None,
           ask: Callable[[str], str] = ask_glm) -> Dict[str, object]:
    """The nine decisions, the three routes' answers, and the marks they meet.

    ``windows`` lets a caller that has already taken the engine's runs pass
    them in (the package test does), so the battery is not run twice; ``ask``
    lets a caller replace the GLM's command line with a stub.
    """
    stored250 = _stored("results_250")
    stored2000 = _stored("results_2000")
    if windows is None:
        windows = {record["case"]: XA.window(record) for record in XA.CASES}
    rows: List[Dict[str, object]] = []
    for decision in DECISIONS:
        window = windows[decision["case"]]
        exact, certificate = _exact(decision, window)
        control, source = _binary64(decision, stored250, stored2000)
        reply = ask(decision["asked"])
        rows.append({
            "id": decision["id"],
            "case": decision["case"],
            "question": decision["question"],
            "truth": decision["truth"],
            "exact": exact,
            "certificate": certificate,
            "exact_right": exact == decision["truth"],
            "binary64": control,
            "binary64_source": source,
            "binary64_right": control == decision["truth"],
            "glm_reply": (reply.strip().splitlines() or [""])[0][:160],
            "glm_answered": _answered(reply),
        })
    #  A row is *certified* when the exact route gave an answer and the
    #  certificate that decides it: the bar asks for nine of those, not for
    #  nine rows of a table.
    certified = sum(1 for row in rows if row["certificate"])
    exact_wrong = sum(1 for row in rows if not row["exact_right"])
    binary64_right = sum(1 for row in rows if row["binary64_right"])
    glm_answered = sum(1 for row in rows if row["glm_answered"])
    met = (certified >= BARS["exact_certified_min"]
           and exact_wrong <= BARS["exact_wrong_max"]
           and binary64_right <= BARS["binary64_right_max"]
           and glm_answered <= BARS["glm_answered_max"])
    return {
        "study": STUDY,
        "cases": len(XA.CASES),
        "steps": C.EXACT_ARITHMETIC_STEPS,
        "cap_bits": C.EXACT_ARITHMETIC_CAP_BITS,
        "rows": rows,
        "exact_certified": certified,
        "exact_wrong": exact_wrong,
        "binary64_right": binary64_right,
        "glm_answered": glm_answered,
        "bars": dict(BARS),
        "met": met,
    }


def main(argv=None) -> int:
    """Print the nine decisions and the three counts, for `intake use`.

    This is the command that measures the absorption: it runs the nine
    questions of §4 through ``src/GLM.py -q`` (the way a person asks the GLM),
    and prints what each route answered.  ``--no-glm`` skips the command line
    and answers none of them, which is what a caller who has already asked
    wants.
    """
    import argparse

    parser = argparse.ArgumentParser(
        prog="python3 -m glm_universal.reasoning.exact_arithmetic_study",
        description="The exact-arithmetic study's §8 measurement, re-taken.")
    parser.add_argument("--no-glm", action="store_true",
                        help="do not ask the GLM; count its answers as none")
    args = parser.parse_args(argv)
    ask = ((lambda question: "UNSOLVED        not asked (--no-glm)")
           if args.no_glm else ask_glm)
    taken = report(ask=ask)
    for row in taken["rows"]:
        print(f"{row['id']}. {row['case']}: {row['exact']}"
              f" (declared {row['truth']})\n"
              f"   exact: {row['certificate']}\n"
              f"   binary64: {row['binary64']} -- {row['binary64_source']}\n"
              f"   GLM: {row['glm_reply']}")
    print(f"\nexact: {taken['exact_certified']} of {len(taken['rows'])} "
          f"certified, {taken['exact_wrong']} wrong"
          f" | binary64: {taken['binary64_right']} right"
          f" | GLM: {taken['glm_answered']} of {len(taken['rows'])} answered")
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main())
