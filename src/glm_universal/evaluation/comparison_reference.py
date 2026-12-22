"""``glm_universal.evaluation.comparison_reference`` -- the comparison
reference set.

Created 22 December 2026 (Phase 471, ``studies/COMPARISON_REFERENCE_STUDY.md``).

Three classes with four differently worded questions:

* ``row-comparison-clause`` -- row comparisons must state both sides, the
  quantity, the scale and the unit through the ordering sentence;
* ``measure-comparison-clause`` -- measure comparisons must state both
  sides, the quantity and the unit through the declared unit table or the
  comparison-class register;
* ``missing-reference-refusal`` -- a side with no reading, a number with no
  unit, or two sides on different quantities must refuse by name.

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
from .scored_sets import ask_once

__all__ = [
    "ComparisonReferenceQuestion", "QUESTIONS", "CLASS_ORDER", "PASS_MARK",
    "BASELINE", "SHARE_PLACES", "ask_question", "comparison_reference_report",
    "tally", "render", "store_path", "save", "load", "main",
]

SHARE_PLACES = 2


@dataclass(frozen=True)
class ComparisonReferenceQuestion:
    key: str
    cls: str
    question: str
    words: Tuple[str, ...]
    outcome: str            # "answered" or "refused"


def _a(key: str, cls: str, question: str, *words: str
       ) -> ComparisonReferenceQuestion:
    return ComparisonReferenceQuestion(
        key, cls, question, tuple(w.lower() for w in words), "answered")


def _r(key: str, cls: str, question: str, *words: str
       ) -> ComparisonReferenceQuestion:
    return ComparisonReferenceQuestion(
        key, cls, question, tuple(w.lower() for w in words), "refused")


#: The three classes, in the order the study declares them.
CLASS_ORDER: Tuple[str, ...] = (
    "row-comparison-clause",
    "measure-comparison-clause",
    "missing-reference-refusal",
)

#: The 12 questions declared in COMPARISON_REFERENCE_STUDY §2.3.
QUESTIONS: Tuple[ComparisonReferenceQuestion, ...] = (
    _a("c-1", "row-comparison-clause", "is gold heavier than carbon",
       "gold", "carbon", "mass scale", "u", "element:atomic_weight_u"),
    _a("c-2", "row-comparison-clause", "is water heavier than carbon",
       "water", "carbon", "mass scale", "u", "molecule:molar_mass_u",
       "element:atomic_weight_u"),
    _a("c-3", "row-comparison-clause",
       "order atomic_radius_pm of carbon and covalent_radius_pm of carbon",
       "carbon", "length scale", "pm", "atomic_radius_pm",
       "covalent_radius_pm"),
    _a("c-4", "row-comparison-clause",
       "order ionization_energy_eV of H and homonuclear_bde_kJ_per_mol of H",
       "h", "molar energy scale", "kJ/mol", "ionization_energy_eV",
       "homonuclear_bde_kJ_per_mol"),
    _a("c-5", "measure-comparison-clause",
       "which is heavier: 1 kg or 900 g",
       "1 kg", "900 g", "mass scale", "kilogram", "gram"),
    _a("c-6", "measure-comparison-clause",
       "which is longer: 2 km or 1500 m",
       "2 km", "1500 m", "length scale", "metre"),
    _a("c-7", "measure-comparison-clause",
       "is cold in stellar_surface hotter than hot in tea",
       "cold in stellar_surface", "hot in tea", "temperature scale", "k"),
    _a("c-8", "measure-comparison-clause",
       "is hot in tea as hot as hot in tea",
       "hot in tea", "temperature scale", "k"),
    _r("c-9", "missing-reference-refusal",
       "which is heavier, gold or this box", "box", "mass"),
    _r("c-10", "missing-reference-refusal",
       "is this box heavier than gold", "box", "mass"),
    _r("c-11", "missing-reference-refusal",
       "is 1 kg heavier than 900", "900", "unit"),
    _r("c-12", "missing-reference-refusal",
       "is 2 hours longer than 90 minutes", "length", "time"),
)

#: The pass mark declared before measurement.
PASS_MARK: Dict[str, int] = {
    "answered_with_clause_at_least": 8,
    "named_refusals_at_least": 4,
    "wrong_at_most": 0,
    "of": 12,
}

#: The baseline measured on the tree before any Phase 471 change.
BASELINE: Dict[str, object] = {
    "taken": "2026-12-22",
    "answered": 8,
    "answered_with_clause": 0,
    "refusals": 4,
    "refusals_named": 1,
}


def _record(item: ComparisonReferenceQuestion, record: Mapping[str, object]
            ) -> Dict[str, object]:
    text = str(record.get("text") or "")
    answered = bool(record.get("answered"))
    low = text.lower()
    words_ok = all(word in low for word in item.words)
    if item.outcome == "answered":
        if answered and words_ok:
            verdict = "correct"
        elif answered:
            verdict = "wrong"
        else:
            verdict = "refused"
    else:
        verdict = "correct" if (not answered and words_ok) else "wrong"
    return {
        "key": item.key, "class": item.cls, "question": item.question,
        "outcome": item.outcome, "words": list(item.words),
        "words_found": words_ok, "verdict": verdict,
        "answered": answered, "text": text[:400],
        "surface": str(record.get("surface") or ""),
        "reader": str(record.get("reader") or ""),
        "plan": str(record.get("plan") or ""),
        "faculty": str(record.get("class") or ""),
        "error": str(record.get("error") or ""),
    }


def ask_question(item: ComparisonReferenceQuestion, timeout: int = 120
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
    """The rates, the answered/refused split and the per-class report."""
    verdicts = {v: sum(1 for r in rows if r["verdict"] == v)
                for v in ("correct", "wrong", "refused")}
    total = len(rows)
    answerable = sum(1 for r in rows if r["outcome"] == "answered")
    refusable = total - answerable
    answered_ok = sum(1 for r in rows if r["outcome"] == "answered"
                      and r["verdict"] == "correct")
    refused_ok = sum(1 for r in rows if r["outcome"] == "refused"
                     and r["verdict"] == "correct")
    classes: Dict[str, object] = {}
    for cls in CLASS_ORDER:
        mine = [r for r in rows if r["class"] == cls]
        classes[cls] = {
            "questions": len(mine),
            "outcome": str(mine[0]["outcome"]) if mine else "",
            "correct": sum(1 for r in mine if r["verdict"] == "correct"),
            "wrong": sum(1 for r in mine if r["verdict"] == "wrong"),
            "refused": sum(1 for r in mine if r["verdict"] == "refused"),
            "rows": [{"key": r["key"], "question": r["question"],
                      "verdict": r["verdict"], "answered": r["answered"],
                      "surface": r["surface"], "reader": r["reader"],
                      "plan": r["plan"],
                      "text": str(r["text"])[:260]} for r in mine],
        }
    passed = (answered_ok >= PASS_MARK["answered_with_clause_at_least"]
              and refused_ok >= PASS_MARK["named_refusals_at_least"]
              and verdicts["wrong"] <= PASS_MARK["wrong_at_most"])
    return {
        "questions": total, "answered_expected": answerable,
        "refused_expected": refusable,
        "answered_with_clause": answered_ok,
        "named_refusals": refused_ok,
        "verdicts": verdicts,
        "rates": {
            "answered-with-clause": _rate(answered_ok, answerable),
            "named-refusals": _rate(refused_ok, refusable),
            "confident-wrong": _rate(verdicts["wrong"], total),
        },
        "classes": classes,
        "mismatches": [{"key": r["key"], "class": r["class"],
                        "verdict": r["verdict"], "question": r["question"],
                        "text": r["text"], "error": r["error"]}
                       for r in rows
                       if r["verdict"] != "correct" or r["error"]],
        "baseline": dict(BASELINE),
        "pass_mark": dict(PASS_MARK), "passed": passed,
    }


def comparison_reference_report(jobs: int = 6, timeout: int = 120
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
    """The stored comparison-reference report, under _derived."""
    return Path(__file__).resolve().parents[1] / "_derived" / \
        "comparison_reference_report.json"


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
        "the comparison-reference set, three classes with declared outcomes",
        f"{how}{', ' + taken if taken else ''} -- every question ran in a "
        "fresh interpreter",
        f"{got['questions']} questions ({got['answered_expected']} answerable "
        f"with the clause, {got['refused_expected']} refused by name)",
    ]
    base = got.get("baseline") or BASELINE
    lines.append(
        f"  answered with clause   baseline {base['answered_with_clause']}/"
        f"{base['answered']} -> now {got['answered_with_clause']}/"
        f"{got['answered_expected']}")
    lines.append(
        f"  named refusals         baseline {base['refusals_named']}/"
        f"{base['refusals']} -> now {got['named_refusals']}/"
        f"{got['refused_expected']}")
    rates = got["rates"]
    lines.append(f"  {'confident-wrong':<22} "
                 f"{rates['confident-wrong']['fraction']} "
                 f"({rates['confident-wrong']['percent']}%)")
    lines.append("")
    lines.append("by class:")
    for cls in CLASS_ORDER:
        block = got["classes"][cls]                  # type: ignore[index]
        lines.append(
            f"  {cls:<30} correct {block['correct']}/{block['questions']}, "
            f"wrong {block['wrong']}, refused {block['refused']}")
    if got["mismatches"]:
        lines.append("")
        lines.append(f"not right: {len(got['mismatches'])}")
        for row in got["mismatches"]:
            lines.append(f"  {row['key']:<10} [{row['verdict']}] "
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
    got = comparison_reference_report(jobs=args.jobs, timeout=args.timeout)
    print(render(got))
    if args.json:
        print(f"\nwritten: {save(got, Path(args.json))}")
    if args.store:
        print(f"\nstored: {save(got)}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
