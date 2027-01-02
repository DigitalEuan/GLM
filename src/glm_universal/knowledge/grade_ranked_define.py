"""``glm_universal.knowledge.grade_ranked_define`` -- grade-ranked definition
answers on the wider glossary (Phase 610, ``GRADE_RANKED_DEFINE_STUDY.md``).

The wider 37-entry glossary and hold-out of Phase 609 are used unchanged.
For each term, ``define``'s defining candidates are ordered by the Phase 608
0-4 score (higher first, ties in context order), and the first answer is
graded against its gloss by the Phase 155 rule (2 shared content words).
The marks R1-R5 compare that ranked answer with the Phase 609 context baseline
of 25 answered, 10 agree and total grade 32.  Nothing is written; no stored
measurement is edited; no held check or Lean build runs.

Exact and float-free (D7).

*Created 2 January 2027 (Phase 610).*
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import answer as ans
from . import definition_grade_two as dg2
from . import glossary as gl
from . import model as mdl
from . import wide_glossary as wg

__all__ = [
    "BASELINE_ANSWERED", "BASELINE_AGREE", "BASELINE_TOTAL", "ADDED_ANSWERED",
    "rank_candidates", "measure", "marks", "grade_ranked_define_report",
]

#: The Phase 609 context baseline recorded in WIDE_GLOSSARY_STUDY.
BASELINE_ANSWERED = 25
BASELINE_AGREE = 10
BASELINE_TOTAL = 32

#: The three added terms that answered under the wider hold-out in Phase 609.
ADDED_ANSWERED: Tuple[str, ...] = ("Heat", "Rank", "Observer")

_cache: Optional[Dict[str, Any]] = None


def rank_candidates(candidates: Sequence[Dict[str, Any]]) -> List[Dict[str, Any]]:
    """Order candidate rows by the Phase 608 score high to low; ties keep
    the original (context) order."""
    indexed = list(enumerate(candidates))
    indexed.sort(key=lambda pair: (-dg2.score_of(pair[1]), pair[0]))
    return [row for _, row in indexed]


def _groups(entries: Sequence[Tuple[str, str]]) -> Dict[str, str]:
    out: Dict[str, str] = {}
    for i, (term, _) in enumerate(entries):
        if i < wg.APPENDIX_COUNT:
            out[term] = "appendix"
        elif i < wg.APPENDIX_COUNT + 5:
            out[term] = "friction"
        else:
            out[term] = "dimension"
    return out


def _row_complete(row: Dict[str, Any]) -> bool:
    if not row.get("answered"):
        return bool(row.get("refusal")) and isinstance(row.get("mentions"), int)
    return (bool(row.get("address"))
            and isinstance(row.get("ranked_grade"), int)
            and isinstance(row.get("ranked_agree"), bool)
            and isinstance(row.get("quality"), dict))


def _marks(report: Dict[str, Any]) -> Dict[str, bool]:
    rows = report.get("rows", [])
    answered_terms = {r["term"] for r in rows if r.get("answered")}
    baseline_terms = set(report.get("baseline_answered_terms", ()))
    return {
        "R1": (report.get("terms") == wg.WIDER_COUNT
               and len(rows) == wg.WIDER_COUNT
               and report.get("leaks") == 0
               and report.get("held_out", 0) > 0
               and report.get("described") == report.get("answered")
               and all(_row_complete(r) for r in rows)),
        "R2": (report.get("answered") == BASELINE_ANSWERED
               and report.get("baseline_answered") == BASELINE_ANSWERED
               and answered_terms == baseline_terms),
        "R3": report.get("agree", 0) >= BASELINE_AGREE + 1,
        "R4": any(r.get("answered") and r.get("ranked_agree")
                  and r.get("term") in ADDED_ANSWERED for r in rows),
        "R5": (report.get("total_grade", 0) > BASELINE_TOTAL
               and report.get("total_grade", 0)
               >= 2 * report.get("mismatched_total", 0)),
    }


def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Run the declared score-ranked answer on the wider held-out glossary."""
    knowledge = mdl.load() if knowledge is None else knowledge
    entries = wg.wider_glossary()
    groups = _groups(entries)
    removed = gl.held_out_ids(knowledge, entries)
    held = gl.hold_out(knowledge, entries)
    rows: List[Dict[str, Any]] = []
    texts: List[Tuple[str, ...]] = []
    described = 0
    answered = baseline_answered = agree = baseline_agree = 0
    total = baseline_total = mismatched_total = control_total = 0
    wins = losses = top_agree = 0
    moved_count = 0
    baseline_answered_terms: List[str] = []
    for term, gloss in entries:
        run = ans.tokens_of(term)
        gloss_toks = ans.tokens_of(gloss)
        _, other_gloss = gl.mismatched_gloss(term, entries)
        other_toks = ans.tokens_of(other_gloss)
        control = gl.first_mention(term, held)
        c_grade = gl.grade(control["tokens"], gloss_toks, run) if control else 0
        if control:
            texts.append(tuple(control["tokens"]))
        got = ans.define(term, held, ranking="context")
        row: Dict[str, Any] = {"term": term, "group": groups.get(term, ""),
                               "control": control["address"] if control else "",
                               "control_grade": c_grade}
        if got.get("ok"):
            candidates = list(got["answers"])
            context_first = candidates[0]
            base_tokens = held.sentences[context_first["sid"]].tokens
            base_g = gl.grade(base_tokens, gloss_toks, run)
            base_ok = base_g >= gl.AGREE
            ranked = rank_candidates(candidates)
            first = ranked[0]
            first_tokens = held.sentences[first["sid"]].tokens
            g = gl.grade(first_tokens, gloss_toks, run)
            mg = gl.grade(first_tokens, other_toks, run)
            top_agrees = any(
                gl.agrees(held.sentences[r["sid"]].tokens, gloss_toks, run)
                for r in ranked[:gl.TOP])
            texts.extend(held.sentences[r["sid"]].tokens for r in ranked[:gl.TOP])
            moved = first["address"] != context_first["address"]
            answered += 1
            baseline_answered += 1
            baseline_answered_terms.append(term)
            described += 1
            agree += int(g >= gl.AGREE)
            baseline_agree += int(base_ok)
            total += g
            baseline_total += base_g
            mismatched_total += mg
            wins += int(g > c_grade)
            losses += int(g < c_grade)
            top_agree += int(top_agrees)
            moved_count += int(moved)
            row.update({
                "answered": True, "address": first["address"],
                "ranked_grade": g, "ranked_agree": g >= gl.AGREE,
                "mismatched_grade": mg, "top_agrees": top_agrees,
                "baseline_grade": base_g, "baseline_agree": base_ok,
                "baseline_address": context_first["address"],
                "moved": moved,
                "score": dg2.score_of(first),
                "parts": dg2.parts_of(first),
                "quality": {"pattern": first["pattern"],
                            "strength": first["strength"],
                            "source": first["source"],
                            "support": first["support"],
                            "grade": first["grade"]},
            })
        else:
            answered += 0
            row.update({
                "answered": False, "ranked_grade": 0, "ranked_agree": False,
                "baseline_grade": 0, "baseline_agree": False,
                "mismatched_grade": 0, "top_agrees": False, "moved": False,
                "score": None, "parts": {},
                "refusal": got.get("refusal", ""),
                "mentions": got.get("mentions", 0),
            })
        control_total += c_grade
        rows.append(row)
    report: Dict[str, Any] = {
        "available": True,
        "fresh": True,
        "terms": len(entries),
        "answered": answered,
        "described": described,
        "baseline_answered": baseline_answered,
        "baseline_answered_terms": baseline_answered_terms,
        "agree": agree,
        "baseline_agree": baseline_agree,
        "total_grade": total,
        "baseline_total_grade": baseline_total,
        "mismatched_total": mismatched_total,
        "control_total": control_total,
        "wins": wins,
        "losses": losses,
        "top_agree": top_agree,
        "moved_count": moved_count,
        "refused": [r["term"] for r in rows if not r.get("answered")],
        "held_out": len(removed),
        "leaks": gl.leaks(texts, entries),
        "corpus": {"documents": len(knowledge.documents),
                   "sentences": len(knowledge.sentences),
                   "held_sentences": len(held.sentences),
                   "digest": knowledge.digest},
        "rows": rows,
    }
    report["marks"] = _marks(report)
    report["met"] = sum(1 for v in report["marks"].values() if v)
    report["taken"] = len(report["marks"])
    return report


def marks(report: Dict[str, Any]) -> Dict[str, bool]:
    return dict(report.get("marks", {}))


def grade_ranked_define_report(refresh: bool = False) -> Dict[str, Any]:
    """The live grade-ranked report, cached until ``refresh`` is true."""
    global _cache
    if _cache is None or refresh:
        _cache = measure()
    return dict(_cache)
