"""``glm_universal.evaluation.reach_cues`` -- three reach cue classes.

Created 22 December 2026 (Phase 466, ``studies/REACH_CUES_STUDY.md``).

Three question classes with four differently worded questions:

* ``compound-feet-action-wordings`` -- turn, put and verb-less feet-and-inches
  wordings such as "turn 2 metres into feet and inches" through the existing
  exact 1959 yard-and-pound rule (``derive``);
* ``factorise-wordings`` -- factor, break and product wordings such as
  "factor 24" through the existing exact factorisation engine (``derive``);
* ``mean-median-value-wordings`` -- median, mean and average value wordings
  such as "what is the median value of 1, 2, 3" through the existing exact
  rational rules (``derive``).

Every question runs in a fresh interpreter through
:func:`glm_universal.evaluation.scored_sets.ask_once`; no float is built here.
"""

from __future__ import annotations

import argparse
import json
from concurrent.futures import ThreadPoolExecutor
from dataclasses import dataclass
from datetime import date
from fractions import Fraction
from pathlib import Path
from typing import Dict, List, Mapping, Optional, Sequence, Tuple

from ..reasoning.exact_forms import decimal
from .heldout import HeldOut, score_answer
from .scored_sets import CAUSE_WORDS, ask_once

__all__ = [
    "ReachCuesQuestion", "QUESTIONS", "CLASS_ORDER", "PASS_MARK",
    "SHARE_PLACES", "ask_question", "reach_cues_report", "tally",
    "render", "store_path", "save", "load", "main",
]

SHARE_PLACES = 2


@dataclass(frozen=True)
class ReachCuesQuestion:
    key: str
    cls: str
    question: str
    expect: Optional[Tuple[str, ...]]
    cause: str = ""
    group: str = ""


def _q(key: str, cls: str, question: str, *expect: str
       ) -> ReachCuesQuestion:
    return ReachCuesQuestion(key, cls, question,
                             tuple(e.lower() for e in expect), "", cls)


def _refuse(key: str, cls: str, question: str, cause: str
            ) -> ReachCuesQuestion:
    return ReachCuesQuestion(key, cls, question, None, cause, "")


#: The three classes, in the order the study declares them.
CLASS_ORDER: Tuple[str, ...] = (
    "compound-feet-action-wordings",
    "factorise-wordings",
    "mean-median-value-wordings",
)

#: The 12 questions declared in REACH_CUES_STUDY §2.2.
QUESTIONS: Tuple[ReachCuesQuestion, ...] = (
    _q("c-1", "compound-feet-action-wordings",
       "turn 2 metres into feet and inches",
       "2 metres = 6 feet 6.74 inches"),
    _q("c-2", "compound-feet-action-wordings",
       "put 180 cm into feet and inches",
       "180 centimetres = 5 feet 10.87 inches"),
    _q("c-3", "compound-feet-action-wordings",
       "how many feet and inches in 2 metres",
       "2 metres = 6 feet 6.74 inches"),
    _q("c-4", "compound-feet-action-wordings",
       "how many feet and inches in 150 cm",
       "150 centimetres = 4 feet 11.06 inches"),
    _q("f-1", "factorise-wordings", "factor 24",
       "24 = 2^3 * 3"),
    _q("f-2", "factorise-wordings", "factorise 36 into primes",
       "36 = 2^2 * 3^2"),
    _q("f-3", "factorise-wordings",
       "what is 60 as a product of prime factors",
       "60 = 2^2 * 3 * 5"),
    _q("f-4", "factorise-wordings", "break 45 into prime factors",
       "45 = 3^2 * 5"),
    _q("m-1", "mean-median-value-wordings",
       "what is the median value of 1, 2, 3",
       "median of 1, 2, 3 = 2"),
    _q("m-2", "mean-median-value-wordings",
       "median value of 2, 4, 6, 8",
       "median of 2, 4, 6, 8 = 5"),
    _q("m-3", "mean-median-value-wordings",
       "what is the mean value of 2, 4, 6",
       "mean of 2, 4, 6 = 4"),
    _q("m-4", "mean-median-value-wordings",
       "what is the average value of 3, 5, 7",
       "mean of 3, 5, 7 = 5"),
)

#: The pass mark declared before measurement.
PASS_MARK: Dict[str, int] = {
    "correct_at_least": 12,
    "wrong_at_most": 0,
    "refused_at_most": 0,
    "groups_stable_of": 3,
    "of": 12,
}


def _record(item: ReachCuesQuestion, record: Mapping[str, object]
            ) -> Dict[str, object]:
    text = str(record.get("text") or "")
    item_for_score = HeldOut(item.key, item.question, item.expect)
    verdict = score_answer(item_for_score, bool(record.get("answered")), text)
    return {
        "key": item.key, "class": item.cls, "group": item.group,
        "question": item.question,
        "expect": list(item.expect) if item.expect is not None else None,
        "cause": item.cause, "verdict": verdict,
        "answered": bool(record.get("answered")), "text": text[:400],
        "surface": str(record.get("surface") or ""),
        "reader": str(record.get("reader") or ""),
        "plan": str(record.get("plan") or ""),
        "faculty": str(record.get("class") or ""),
        "error": str(record.get("error") or ""),
    }


def ask_question(item: ReachCuesQuestion, timeout: int = 120
                 ) -> Dict[str, object]:
    """Ask one question in a fresh interpreter and score it."""
    return _record(item, ask_once(item.question, timeout=timeout))


def _rate(part: int, whole: int) -> Dict[str, object]:
    if whole == 0:
        return {"fraction": "0/0", "percent": "0.00", "of": 0}
    return {"fraction": f"{part}/{whole}",
            "percent": decimal(Fraction(part, whole) * 100, SHARE_PLACES),
            "of": whole}


def tally(rows: Sequence[Mapping[str, object]]) -> Dict[str, object]:
    """The rates, the split and the per-class report."""
    verdicts = {v: sum(1 for r in rows if r["verdict"] == v)
                for v in ("correct", "wrong", "refused", "correct-refusal")}
    total = len(rows)
    answerable = sum(1 for r in rows if r["expect"] is not None)
    refusals = [i for i, r in enumerate(rows)
                if r["verdict"] == "correct-refusal"]
    nominal = [i for i in refusals if rows[i]["cause"]]
    calibrated = [i for i in nominal
                  if any(word in str(rows[i]["text"]).lower()
                         for word in CAUSE_WORDS.get(
                             str(rows[i]["cause"]), ()))]
    groups: Dict[str, List[str]] = {}
    for row in rows:
        if row["group"]:
            groups.setdefault(str(row["group"]), []).append(
                str(row["verdict"]))
    stable = sum(1 for values in groups.values() if len(set(values)) == 1)
    answered = [r for r in rows if r["verdict"] in ("correct", "wrong")]
    split = {c: sum(1 for r in answered if r["faculty"] == c)
             for c in ("derive", "table", "address")}
    split["no plan"] = len(answered) - sum(split.values())
    split["recall"] = split["table"] + split["address"] + split["no plan"]
    split = {"answers": len(answered), **split}

    classes: Dict[str, object] = {}
    for cls in CLASS_ORDER:
        mine = [r for r in rows if r["class"] == cls]
        m_verdicts = {v: sum(1 for r in mine if r["verdict"] == v)
                      for v in ("correct", "wrong", "refused",
                                "correct-refusal")}
        m_answered = [r for r in mine
                      if r["verdict"] in ("correct", "wrong")]
        m_faculty = {c: sum(1 for r in m_answered if r["faculty"] == c)
                     for c in ("derive", "table", "address")}
        m_faculty["no plan"] = len(m_answered) - sum(m_faculty.values())
        m_answered_n = len(m_answered)
        m_recall = (m_faculty["table"] + m_faculty["address"]
                    + m_faculty["no plan"])
        group = [r for r in mine if r["group"]]
        class_stable = bool(group) and (
            len({r["verdict"] for r in group}) == 1)
        classes[cls] = {
            "questions": len(mine),
            "answerable": sum(1 for r in mine if r["expect"] is not None),
            "verdicts": m_verdicts,
            "faculty": m_faculty,
            "answers": m_answered_n,
            "derive": sum(1 for r in m_answered if r["faculty"] == "derive"),
            "recall": m_recall,
            "paraphrase_stable": class_stable,
            "rows": [{"key": r["key"], "question": r["question"],
                      "verdict": r["verdict"], "surface": r["surface"],
                      "reader": r["reader"], "plan": r["plan"],
                      "faculty": r["faculty"], "text": str(r["text"])[:220]}
                     for r in mine],
        }

    passed = (verdicts["correct"] >= PASS_MARK["correct_at_least"]
              and verdicts["wrong"] <= PASS_MARK["wrong_at_most"]
              and verdicts["refused"] <= PASS_MARK["refused_at_most"]
              and stable == PASS_MARK["groups_stable_of"]
              and verdicts["correct-refusal"] == total - answerable)
    return {
        "questions": total, "answerable": answerable,
        "expect_refusal": total - answerable,
        "verdicts": verdicts,
        "rates": {
            "safe-coverage": _rate(verdicts["correct"]
                                   + verdicts["correct-refusal"], total),
            "unexpected-refusals": _rate(verdicts["refused"], answerable),
            "confident-wrong": _rate(verdicts["wrong"], total),
            "refusal-reason-calibration": _rate(len(calibrated),
                                                len(nominal)),
            "paraphrase-stability": _rate(stable, len(groups)),
        },
        "groups": len(groups), "stable_groups": stable,
        "split": split,
        "classes": classes,
        "mismatches": [{"key": r["key"], "class": r["class"],
                        "verdict": r["verdict"], "question": r["question"],
                        "text": r["text"], "error": r["error"]}
                       for r in rows
                       if r["verdict"] in ("wrong", "refused") or r["error"]],
        "uncalibrated": [{"key": rows[i]["key"], "cause": rows[i]["cause"],
                          "text": rows[i]["text"]} for i in nominal
                         if i not in calibrated],
        "pass_mark": dict(PASS_MARK), "passed": passed,
    }


def reach_cues_report(jobs: int = 6, timeout: int = 120
                      ) -> Dict[str, object]:
    """Ask all 12 questions, each in a fresh interpreter."""
    if jobs > 1:
        with ThreadPoolExecutor(max_workers=jobs) as pool:
            rows = list(pool.map(lambda item: ask_question(item, timeout),
                                 QUESTIONS))
    else:
        rows = [ask_question(item, timeout) for item in QUESTIONS]
    return {"taken": date.today().isoformat(), "fresh": True, "jobs": jobs,
            **tally(rows)}


def store_path() -> Path:
    """The stored reach-cues report, under the package's derived folder."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "reach_cues_report.json"


def save(got: Mapping[str, object], path: Optional[Path] = None) -> Path:
    """Write the report, marked as stored rather than fresh."""
    target = Path(path) if path is not None else store_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    record = dict(got)
    record["fresh"] = False
    target.write_text(json.dumps(record, indent=1, sort_keys=True) + "\n",
                      encoding="utf-8")
    return target


def load(path: Optional[Path] = None) -> Optional[Dict[str, object]]:
    target = Path(path) if path is not None else store_path()
    try:
        got = json.loads(target.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    if not isinstance(got, dict) or "classes" not in got:
        return None
    return got


def render(got: Mapping[str, object]) -> str:
    taken = str(got.get("taken") or "")
    how = "taken now" if got.get("fresh") else "read from the stored report"
    lines: List[str] = [
        "the reach-cues set, three cue classes with paraphrases",
        f"{how}{', ' + taken if taken else ''} -- every question ran in a "
        "fresh interpreter",
        f"{got['questions']} questions ({got['answerable']} answerable, "
        f"{got['expect_refusal']} whose right outcome is a refusal)",
    ]
    rates = got["rates"]
    lines.append(f"  {'safe coverage':<28} "
                 f"{rates['safe-coverage']['fraction']} "
                 f"({rates['safe-coverage']['percent']}%)")
    lines.append(f"  {'unexpected refusals':<28} "
                 f"{rates['unexpected-refusals']['fraction']} of the "
                 f"answerable ({rates['unexpected-refusals']['percent']}%)")
    lines.append(f"  {'confident-wrong':<28} "
                 f"{rates['confident-wrong']['fraction']} "
                 f"({rates['confident-wrong']['percent']}%)")
    lines.append(f"  {'paraphrase stability':<28} "
                 f"{rates['paraphrase-stability']['fraction']} of "
                 f"{got['groups']} groups "
                 f"({rates['paraphrase-stability']['percent']}%)")
    split = got["split"]
    lines.append(f"  {'derive vs recall':<28} {split['answers']} answers: "
                 f"derive {split['derive']}, table {split['table']}, "
                 f"address {split['address']}, no plan {split['no plan']} "
                 f"-- recall {split['recall']}")
    lines.append("")
    lines.append("derived vs recalled by class:")
    for cls in CLASS_ORDER:
        block = got["classes"][cls]                  # type: ignore[index]
        verdicts = block["verdicts"]
        lines.append(
            f"  {cls:<26} correct {verdicts['correct']}/"
            f"{block['answerable']}, wrong {verdicts['wrong']}, "
            f"derive {block['derive']}, recall {block['recall']}, "
            f"paraphrase stable {'yes' if block['paraphrase_stable'] else 'no'}")
    if got["mismatches"]:
        lines.append("")
        lines.append(f"not right: {len(got['mismatches'])}")
        for row in got["mismatches"]:
            lines.append(f"  {row['key']:<20} [{row['verdict']}] "
                         f"{row['question']}")
            if row["text"]:
                lines.append(f"    said: {row['text'][:180]}")
    else:
        lines.append("not right: none")
    lines.append(f"pass mark met: {'yes' if got['passed'] else 'no'}")
    return "\n".join(lines)


def main(argv: Optional[List[str]] = None) -> int:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--jobs", type=int, default=6,
                        help="how many fresh interpreters to run at once")
    parser.add_argument("--timeout", type=int, default=120,
                        help="per-question timeout in seconds")
    parser.add_argument("--json", metavar="PATH", default=None,
                        help="write the whole report as JSON to PATH")
    parser.add_argument("--store", action="store_true",
                        help="write the report under _derived")
    args = parser.parse_args(argv)
    got = reach_cues_report(jobs=args.jobs, timeout=args.timeout)
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
