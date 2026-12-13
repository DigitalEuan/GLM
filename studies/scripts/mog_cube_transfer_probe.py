"""``studies/scripts/mog_cube_transfer_probe.py`` -- does the MOG-cube item's
teaching-set method change what the GLM does where it refuses today?

*Created 13 December 2026 (the `lean_to_add` reading, Phase 234).*

The item's ``Learning.lean`` fits a law table by version-space elimination and
chooses **which** observations to ask for: a greedy teaching set of twelve
worlds, proved irredundant, with a counting lower bound.  This script asks
whether that method reaches a refusal the GLM makes now, at the two places it
asks for one more observation:

* the frame battery (``reasoning/frame_operators.py``), whose ``ask_loop`` takes
  the **first** pool input that separates the fitting families -- the item's
  method instead takes the input that leaves the fewest families standing, so a
  gain would show as fewer asks;
* the stored ARC tasks (``reasoning/colour_induction.py``), whose gate refuses
  when the hypotheses that fit the demonstrations disagree -- the item's method
  needs at least two survivors to choose between.

It reads the tree and writes nothing.  Exact integers and fractions only (D7).

    PYTHONPATH=src python3 studies/scripts/mog_cube_transfer_probe.py
"""

from __future__ import annotations

from typing import Dict, List, Sequence, Tuple

from glm_universal.reasoning import colour_induction as ci
from glm_universal.reasoning import frame_operators as fo
from glm_universal.reasoning import frame_operator_study as fos

MAX_ASKS = 2


# ── 1. the frame battery: first separating input against the best one ─────

def _first(demos, query, reading, truth):
    """The shipped rule: the first pool input on which the families disagree."""
    return fo.separating_input(demos, query, reading["fitted"])


def _best(demos, query, reading, truth):
    """The item's rule: the pool input that leaves the fewest families fitting.

    Ties go to the input that answers the query, then to the pool's own order,
    so the choice is total and repeatable.  The truth function is the oracle
    the ask loop is handed: the caller is showing the machine the observation.
    """
    seen = {x for x, _ in demos} | {query}
    best, best_key = None, None
    for position, x in enumerate(fo.POOL):
        if x in seen:
            continue
        after = fo.solve(list(demos) + [(x, truth(x))], query)
        key = (len(after["fitted"]), after["status"] != "answered", position)
        if best_key is None or key < best_key:
            best, best_key = x, key
    return best


def _loop(pairs, query, truth, chooser):
    demos = list(pairs)
    asked: List[fo.State] = []
    reading = fo.solve(demos, query)
    while reading["status"] in ("ambiguous", "untested") and len(asked) < MAX_ASKS:
        x = chooser(demos, query, reading, truth)
        if x is None:
            break
        demos.append((x, truth(x)))
        asked.append(x)
        reading = fo.solve(demos, query)
    return reading, asked


def frame_battery() -> Dict[str, object]:
    """Every in-vocabulary query the shipped gate refuses, under both rules."""
    out: Dict[str, object] = {"queries": 0, "refusals": 0}
    rows = {tag: {"asks": 0, "answered": 0, "right": 0, "wrong": 0,
                  "by_one": 0, "by_two": 0}
            for tag in ("first", "best")}
    for name in fos.IN_VOCAB:
        for kind in fos.KINDS:
            for n in fos.DEMOS:
                for qi in range(fos.QUERIES):
                    truth, _params, demos, query = fos.sample(name, kind, n, qi)
                    out["queries"] += 1
                    if fo.solve(demos, query)["status"] == "answered":
                        continue
                    out["refusals"] += 1
                    want = truth(query)
                    for tag, chooser in (("first", _first), ("best", _best)):
                        reading, asked = _loop(demos, query, truth, chooser)
                        row = rows[tag]
                        row["asks"] += len(asked)
                        got = (reading.get("answer")
                               if reading["status"] == "answered" else None)
                        if got is not None:
                            row["answered"] += 1
                            row["right"] += got == want
                            row["wrong"] += got != want
                            row["by_one"] += len(asked) <= 1
                            row["by_two"] += len(asked) <= 2
    out["first"] = rows["first"]
    out["best"] = rows["best"]
    return out


# ── 2. the stored ARC tasks: is there a version space to choose in? ──────

def arc_census() -> Dict[str, object]:
    """Every stored test input: the gate's status, and how many survivors."""
    status: Dict[str, int] = {}
    survivors: Dict[str, int] = {}
    tasks: Dict[str, List[str]] = {}
    for name in ci.arc_names():
        task = ci.arc_task(name)
        pairs = [(ci._g(p["input"]), ci._g(p["output"])) for p in task["train"]]
        for t in task["test"]:
            reading = ci.solve(pairs, ci._g(t["input"]))
            got = reading["status"]
            status[got] = status.get(got, 0) + 1
            survivors[got] = max(survivors.get(got, 0),
                                 len(reading.get("survivors") or []))
            if got in ("ambiguous", "untested"):
                tasks.setdefault(got, []).append(name)
    return {"tasks": len(ci.arc_names()), "status": status,
            "worst_survivors": survivors,
            "by_status": {k: sorted(v) for k, v in tasks.items()}}


def main() -> int:
    frames = frame_battery()
    arcs = arc_census()
    print("frame battery (in-vocabulary queries only)")
    print(f"  queries {frames['queries']}, refused by the shipped gate "
          f"{frames['refusals']}")
    for tag in ("first", "best"):
        row = frames[tag]
        print(f"  {tag:5s}: asks {row['asks']}, answered {row['answered']}, "
              f"right {row['right']}, wrong {row['wrong']}, by one ask "
              f"{row['by_one']}")
    print("stored ARC tasks")
    print(f"  tasks {arcs['tasks']}, test inputs "
          f"{sum(arcs['status'].values())}, statuses {arcs['status']}")
    print(f"  most survivors at a refusal per status {arcs['worst_survivors']}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
