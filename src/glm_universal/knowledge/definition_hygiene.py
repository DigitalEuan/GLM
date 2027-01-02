"""``glm_universal.knowledge.definition_hygiene`` -- gloss-blind extraction
hygiene for ``define`` on the wider glossary (Phase 611,
``DEFINITION_HYGIENE_STUDY.md``).

The wider 37-entry glossary and hold-out of Phase 609 are used unchanged.
For each term, ``define``'s defining candidates are filtered by three
gloss-blind rules before the context ranking is read:

* **D -- data-file source**: the candidate's document path is not prose,
  Lean or Python, so on extension it is a data file (for example a stored
  JSON report under ``source_material/``);
* **C -- detached colon**: a ``gloss::`` candidate whose colon stands after
  whitespace rather than attached to the term (as in ``heat : temperature ::``);
* **T -- heading or title**: a Markdown heading, or a short gloss-separator
  line with no sentence-ending punctuation (a title).

The first surviving candidate is graded by the Phase 155 rule (2 shared
content words), with the Phase 609 baseline recomputed on the same rows.
Nothing is written; no stored measurement is edited; no held check or Lean
build runs.

Exact and float-free (D7).

*Created 2 January 2027 (Phase 611).*
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import answer as ans
from . import glossary as gl
from . import model as mdl
from . import wide_glossary as wg

__all__ = [
    "BASELINE_ANSWERED", "BASELINE_AGREE", "BASELINE_TOTAL", "ADDED_ANSWERED",
    "RULES", "MAX_TITLE_TOKENS", "DATA_SUFFIXES",
    "is_data_path", "is_detached_colon", "is_title", "classify",
    "filter_candidates", "measure", "marks", "definition_hygiene_report",
]

#: The Phase 609 context baseline recorded in WIDE_GLOSSARY_STUDY.
BASELINE_ANSWERED = 25
BASELINE_AGREE = 10
BASELINE_TOTAL = 32

#: The three added terms that answered under the wider hold-out in Phase 609.
ADDED_ANSWERED: Tuple[str, ...] = ("Heat", "Rank", "Observer")

#: The three declared hygiene rules, in the order they are reported.
RULES: Tuple[str, ...] = ("data_file", "detached_colon", "heading_title")

#: A title line holds at most this many tokens.
MAX_TITLE_TOKENS = 12

#: Extensions that are not prose, Lean or Python: a data file on extension.
#: The prose tuple is answer._PROSE, one definition kept by reading it.
DATA_SUFFIXES: Tuple[str, ...] = tuple(ans._PROSE) + (".lean", ".py")

_SEPARATORS = ("gloss::", "gloss:—", "gloss:–", "gloss:-")
_TRAILING = ans._EMPHASIS + "'\"-"

_cache: Optional[Dict[str, Any]] = None


# ---------------------------------------------------------------------------
#  The three gloss-blind rules
# ---------------------------------------------------------------------------

def is_data_path(address: str) -> bool:
    """True when the candidate's document is not prose, Lean or Python, so on
    extension it is a data file (a stored measurement, JSON, CSV and so on)."""
    path = str(address).split("#", 1)[0].lower()
    return not path.endswith(DATA_SUFFIXES)


def is_detached_colon(term: str, candidate: Dict[str, Any], text: str) -> bool:
    """True when a ``gloss::`` candidate's colon is separated from the term
    by whitespace (an analogy or relation expression, not ``Term: gloss``)."""
    if str(candidate.get("pattern", "")) != "gloss::":
        return False
    term_tokens = ans.tokens_of(term)
    m = ans._term_regex(term_tokens).search(text or "")
    if m is None:
        return False
    rest = (text or "")[m.end():]
    lead = rest.lstrip(ans._EMPHASIS)
    if lead.startswith(":"):
        return False
    stripped = lead.lstrip(" \t" + ans._EMPHASIS)
    return stripped.startswith(":")


def _terminal_punctuation(text: str) -> bool:
    trimmed = text.rstrip().rstrip(_TRAILING).rstrip()
    return bool(trimmed) and trimmed[-1] in ".!?"


def is_title(candidate: Dict[str, Any], sentence: Any) -> bool:
    """True when the candidate is a Markdown heading, or a separator line with
    at most ``MAX_TITLE_TOKENS`` tokens and no sentence-ending punctuation."""
    if gl.is_heading(sentence):
        return True
    pattern = str(candidate.get("pattern", ""))
    if pattern not in _SEPARATORS:
        return False
    text = str(candidate.get("text", ""))
    if len(ans.tokens_of(text)) > MAX_TITLE_TOKENS:
        return False
    return not _terminal_punctuation(text)


def classify(term: str, candidate: Dict[str, Any], sentence: Any) -> Tuple[str, ...]:
    """Every declared hygiene rule that fires on one candidate, by rule name.

    The rule reads only the term, the candidate's text, pattern and address,
    and the sentence; it never reads the gloss."""
    fired: List[str] = []
    if is_data_path(str(candidate.get("address", ""))):
        fired.append("data_file")
    if is_detached_colon(term, candidate, sentence.text or ""):
        fired.append("detached_colon")
    if is_title(candidate, sentence):
        fired.append("heading_title")
    return tuple(fired)


def filter_candidates(term: str, candidates: Sequence[Dict[str, Any]],
                      sentences: Sequence[Any]
                      ) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]],
                                 Dict[str, int]]:
    """Split candidates into kept and removed rows, and count each rule's
    fires.  The kept rows keep the candidates' existing order (the context
    order).  Each candidate dict needs its ``sid`` index for the sentence."""
    kept: List[Dict[str, Any]] = []
    removed: List[Dict[str, Any]] = []
    counts: Dict[str, int] = {rule: 0 for rule in RULES}
    for candidate in candidates:
        sentence = sentences[int(candidate["sid"])]
        fired = classify(term, candidate, sentence)
        for rule in fired:
            counts[rule] += 1
        if fired:
            removed.append({"address": candidate.get("address", ""),
                            "rules": list(fired),
                            "pattern": candidate.get("pattern", "")})
        else:
            kept.append(candidate)
    return kept, removed, counts


# ---------------------------------------------------------------------------
#  The measurement
# ---------------------------------------------------------------------------

def _row_complete(row: Dict[str, Any]) -> bool:
    if not row.get("answered"):
        return bool(row.get("refusal")) and isinstance(row.get("mentions"), int)
    return (bool(row.get("address"))
            and isinstance(row.get("grade"), int)
            and isinstance(row.get("agrees"), bool)
            and isinstance(row.get("quality"), dict)
            and isinstance(row.get("removed"), dict)
            and all(rule in row["removed"] for rule in RULES))


def _marks(report: Dict[str, Any]) -> Dict[str, bool]:
    rows = report.get("rows", [])
    answered_terms = {r["term"] for r in rows if r.get("answered")}
    baseline_terms = set(report.get("baseline_answered_terms", ()))
    removed = report.get("rule_counts", {})
    return {
        "H1": (report.get("terms") == wg.WIDER_COUNT
               and len(rows) == wg.WIDER_COUNT
               and report.get("leaks") == 0
               and report.get("held_out", 0) > 0
               and report.get("described") == report.get("answered")
               and all(_row_complete(r) for r in rows)),
        "H2": (all(removed.get(rule, 0) >= 1 for rule in RULES)
               and report.get("kept_artefacts") == 0),
        "H3": (report.get("answered") == BASELINE_ANSWERED
               and report.get("baseline_answered") == BASELINE_ANSWERED
               and answered_terms == baseline_terms),
        "H4": (report.get("agree", 0) >= BASELINE_AGREE + 1
               and report.get("total_grade", 0) > BASELINE_TOTAL
               and report.get("total_grade", 0)
               >= 2 * report.get("mismatched_total", 0)),
        "H5": any(r.get("answered") and r.get("agrees")
                  and r.get("term") in ADDED_ANSWERED for r in rows),
    }


def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Run the declared hygiene filter on the wider held-out glossary."""
    knowledge = mdl.load() if knowledge is None else knowledge
    entries = wg.wider_glossary()
    removed_ids = gl.held_out_ids(knowledge, entries)
    held = gl.hold_out(knowledge, entries)
    rows: List[Dict[str, Any]] = []
    texts: List[Tuple[str, ...]] = []
    described = 0
    answered = baseline_answered = agree = baseline_agree = 0
    total = baseline_total = mismatched_total = control_total = 0
    wins = losses = top_agree = 0
    moved_count = 0
    removed_total = 0
    kept_artefacts = 0
    rule_counts: Dict[str, int] = {rule: 0 for rule in RULES}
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
        row: Dict[str, Any] = {"term": term,
                               "control": control["address"] if control else "",
                               "control_grade": c_grade}
        if got.get("ok"):
            candidates = list(got["answers"])
            baseline_answered += 1
            baseline_answered_terms.append(term)
            base_first = candidates[0]
            base_tokens = held.sentences[base_first["sid"]].tokens
            base_g = gl.grade(base_tokens, gloss_toks, run)
            baseline_agree += int(base_g >= gl.AGREE)
            baseline_total += base_g
            kept, removed, counts = filter_candidates(term, candidates,
                                                      held.sentences)
            for rule in RULES:
                rule_counts[rule] += counts.get(rule, 0)
            removed_total += len(removed)
            if kept:
                first = kept[0]
                first_tokens = held.sentences[first["sid"]].tokens
                g = gl.grade(first_tokens, gloss_toks, run)
                mg = gl.grade(first_tokens, other_toks, run)
                top_rows = kept[:gl.TOP]
                top_agrees = any(
                    gl.agrees(held.sentences[r["sid"]].tokens, gloss_toks, run)
                    for r in top_rows)
                texts.extend(held.sentences[r["sid"]].tokens for r in top_rows)
                moved = first["address"] != base_first["address"]
                answered += 1
                described += 1
                agree += int(g >= gl.AGREE)
                total += g
                mismatched_total += mg
                wins += int(g > c_grade)
                losses += int(g < c_grade)
                top_agree += int(top_agrees)
                moved_count += int(moved)
                if classify(term, first, held.sentences[first["sid"]]):
                    kept_artefacts += 1
                row.update({
                    "answered": True, "address": first["address"],
                    "grade": g, "agrees": g >= gl.AGREE,
                    "mismatched_grade": mg, "top_agrees": top_agrees,
                    "baseline_grade": base_g,
                    "baseline_agree": base_g >= gl.AGREE,
                    "baseline_address": base_first["address"],
                    "moved": moved, "removed": counts,
                    "removed_candidates": removed,
                    "baseline_candidates": len(candidates),
                    "kept_candidates": len(kept),
                    "quality": {"pattern": first["pattern"],
                                "strength": first["strength"],
                                "source": first["source"],
                                "support": first["support"],
                                "grade": first["grade"]},
                })
            else:
                answered += 0
                row.update({
                    "answered": False,
                    "refusal": ("filtered: no definition candidate survived "
                                "the hygiene rules"),
                    "mentions": got.get("mentions", 0),
                    "grade": 0, "agrees": False, "mismatched_grade": 0,
                    "top_agrees": False, "baseline_grade": base_g,
                    "baseline_agree": base_g >= gl.AGREE,
                    "baseline_address": base_first["address"],
                    "moved": False, "removed": counts,
                    "removed_candidates": removed,
                    "baseline_candidates": len(candidates),
                    "kept_candidates": 0,
                })
        else:
            row.update({
                "answered": False, "grade": 0, "agrees": False,
                "baseline_grade": 0, "baseline_agree": False,
                "mismatched_grade": 0, "top_agrees": False, "moved": False,
                "removed": {rule: 0 for rule in RULES},
                "baseline_candidates": 0, "kept_candidates": 0,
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
        "rule_counts": rule_counts,
        "removed_total": removed_total,
        "kept_artefacts": kept_artefacts,
        "refused": [r["term"] for r in rows if not r.get("answered")],
        "held_out": len(removed_ids),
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


def definition_hygiene_report(refresh: bool = False) -> Dict[str, Any]:
    """The live hygiene report, cached until ``refresh`` is true."""
    global _cache
    if _cache is None or refresh:
        _cache = measure()
    return dict(_cache)
