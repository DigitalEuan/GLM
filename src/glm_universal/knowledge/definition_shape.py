"""``glm_universal.knowledge.definition_shape`` -- two gloss-blind definition
shapes beyond ``define``'s sentence-opening patterns (Phase 612,
``DEFINITION_SHAPE_STUDY.md``).

The wider 37-entry glossary, hold-out and Phase 611 hygiene filter are used
unchanged.  Two extra candidate shapes are extracted from the held corpus:

* **S -- extended colon gloss** (``gloss:ext-colon``): the term opens the
  sentence by ``define``'s own opening rule and a colon stands after a short
  subject phrase, with at most ``MAX_SUBJECT_TOKENS`` tokens between the term
  and the colon and a short gloss of at most ``MAX_GLOSS_TOKENS`` tokens after
  it (as in ``rank of map G -> F2^len : number of distinct images``);
* **A -- colon-introduced "X as Y" gloss** (``gloss:as``): a colon stands
  before the term, the term opens the clause after it, and the next token is
  ``as`` followed by a short gloss (as in ``analogy: heat as concentration or
  disagreement``).

Each shape candidate has strength 4 and its source rank from
``answer.source_of``; its support is counted against the term's sentence-scale
context words.  The combined candidates keep the context order and pass the
Phase 611 hygiene filter (data file, detached colon, heading/title) unchanged.
The first survivor is graded by the Phase 155 rule (2 shared content words),
with the context and hygiene baselines recomputed on the same rows.  Nothing is
written; no stored measurement is edited; no held check or Lean build runs.

Exact and float-free (D7).

*Created 2 January 2027 (Phase 612).*
"""
from __future__ import annotations

import re
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import answer as ans
from . import definition_hygiene as dh
from . import glossary as gl
from . import model as mdl
from . import wide_glossary as wg

__all__ = [
    "BASELINE_ANSWERED", "BASELINE_CONTEXT_AGREE", "BASELINE_CONTEXT_TOTAL",
    "BASELINE_HYGIENE_AGREE", "BASELINE_HYGIENE_TOTAL", "ADDED_TERMS",
    "SHAPES", "PATTERN_EXT", "PATTERN_AS", "SHAPE_STRENGTH",
    "MAX_SUBJECT_TOKENS", "MAX_GLOSS_TOKENS", "OWN_SOURCES",
    "is_own_source", "extended_colon_gloss", "colon_as_gloss",
    "shape_candidates", "combine", "measure", "marks",
    "definition_shape_report",
]

#: Baselines recorded by Phase 609 (context) and Phase 611 (hygiene).
BASELINE_ANSWERED = 25
BASELINE_CONTEXT_AGREE = 10
BASELINE_CONTEXT_TOTAL = 32
BASELINE_HYGIENE_AGREE = 11
BASELINE_HYGIENE_TOTAL = 35

#: The three added terms that answered under the wider hold-out.
ADDED_TERMS: Tuple[str, ...] = ("Heat", "Rank", "Observer")

#: The two declared shapes, in the order they are reported.
SHAPES: Tuple[str, ...] = ("extended_colon", "colon_as")

#: Declared pattern names and strength of the two shapes.
PATTERN_EXT = "gloss:ext-colon"
PATTERN_AS = "gloss:as"
SHAPE_STRENGTH = 4

#: Bounds declared in the study before measurement.
MAX_SUBJECT_TOKENS = 12
MAX_GLOSS_TOKENS = 12

#: The files this study creates quote the inspection shapes, so they are not
#: independent evidence and their sentences are excluded before any baseline.
OWN_SOURCES: Tuple[str, ...] = (
    "studies/DEFINITION_SHAPE_STUDY.md",
    "src/glm_universal/knowledge/definition_shape.py",
    "src/glm_universal/tests/test_definition_shape.py",
)

_LEAD = ans._EMPHASIS + " \t\r\n"
_END = ".!?"

_cache: Optional[Dict[str, Any]] = None


def is_own_source(address: str) -> bool:
    """True when the candidate's document is a file this study created."""
    return str(address).split("#", 1)[0] in OWN_SOURCES


# ---------------------------------------------------------------------------
#  The two gloss-blind shapes
# ---------------------------------------------------------------------------

def _first_colon(text: str) -> int:
    """The index of the first colon in ``text`` before any ``.``, ``!`` or
    ``?``, or ``-1``."""
    for i, ch in enumerate(text):
        if ch == ":":
            return i
        if ch in _END:
            return -1
    return -1


def extended_colon_gloss(sentence: Any, term_tokens: Sequence[str]
                         ) -> Optional[str]:
    """Rule S: the short gloss after a colon that follows a short subject
    phrase after a sentence-opening term, or ``None``."""
    text = sentence.text or ""
    tokens = sentence.tokens
    at = ans.find_run(tokens, term_tokens)
    if at < 0 or ans._opening(tokens, at) is None:
        return None
    if gl.is_heading(sentence) or ans._table_row(text):
        return None
    m = ans._term_regex(term_tokens).search(text)
    if m is None:
        return None
    rest = text[m.end():]
    colon = _first_colon(rest)
    if colon < 0:
        return None
    subject = ans.tokens_of(rest[:colon])
    if not subject or len(subject) > MAX_SUBJECT_TOKENS:
        return None
    gloss = rest[colon + 1:].strip()
    gloss_tokens = ans.tokens_of(gloss)
    if not gloss_tokens or len(gloss_tokens) > MAX_GLOSS_TOKENS:
        return None
    if ans._is_label(gloss.lstrip(_LEAD)):
        return None
    return gloss


def colon_as_gloss(sentence: Any, term_tokens: Sequence[str]
                   ) -> Optional[str]:
    """Rule A: the short gloss after ``X as ...`` where ``X`` opens the clause
    after a colon, or ``None``."""
    text = sentence.text or ""
    if gl.is_heading(sentence) or ans._table_row(text):
        return None
    pos = -1
    while True:
        pos = text.find(":", pos + 1)
        if pos < 0:
            return None
        tail = text[pos + 1:]
        lead = tail.lstrip(_LEAD)
        if len(lead) == len(tail) or lead == "":
            continue
        gap = tail[:len(tail) - len(lead)]
        if any(ch in _END for ch in gap):
            continue
        m = ans._term_regex(term_tokens).match(lead)
        if m is None or m.start() != 0:
            continue
        after = lead[m.end():].lstrip(_LEAD)
        after_tokens = ans.tokens_of(after)
        if not after_tokens or after_tokens[0] != "as":
            continue
        # the gloss is the text after the token ``as``
        m_as = re.match(r"^as\b", after, re.IGNORECASE)
        if m_as is None:
            return None
        gloss = after[m_as.end():].strip()
        gloss_tokens = ans.tokens_of(gloss)
        if not gloss_tokens or len(gloss_tokens) > MAX_GLOSS_TOKENS:
            return None
        return gloss


_SHAPE_RULES = {
    "extended_colon": (PATTERN_EXT, extended_colon_gloss),
    "colon_as": (PATTERN_AS, colon_as_gloss),
}


def shape_candidates(term: str, held: mdl.Knowledge
                     ) -> List[Dict[str, Any]]:
    """Every sentence of ``held`` that fits either declared shape for
    ``term``, in corpus order, with its pattern and shape name."""
    run = ans.tokens_of(term)
    if not run:
        return []
    found: List[Dict[str, Any]] = []
    seen = set()
    for sid in ans.mention_ids(run, held):
        sentence = held.sentences[sid]
        for shape in SHAPES:
            pattern, rule = _SHAPE_RULES[shape]
            if rule(sentence, run) is None:
                continue
            if is_own_source(sentence.address):
                continue
            key = sentence.tokens
            if key in seen:
                continue
            seen.add(key)
            rank, label = ans.source_of(sentence)
            found.append({
                "sid": sid, "address": sentence.address,
                "text": ans.one_line(sentence.text or ""),
                "rank": rank, "source": label, "pattern": pattern,
                "strength": SHAPE_STRENGTH, "shape": shape,
                "order": (rank, SHAPE_STRENGTH, sid),
            })
    return found


# ---------------------------------------------------------------------------
#  Combining the candidates and the measurement
# ---------------------------------------------------------------------------

def combine(term: str, held: mdl.Knowledge,
            answers: Sequence[Dict[str, Any]],
            words: Sequence[str]) -> Tuple[List[Dict[str, Any]], List[Dict[str, Any]]]:
    """The ``define`` candidates and the shape candidates ranked together by
    context support, then ``define``'s order.  Returns the ranked rows and the
    shape rows actually added (a shape candidate with the same token sequence
    as a ``define`` candidate is dropped)."""
    run = ans.tokens_of(term)
    pool: Dict[Tuple[str, ...], Dict[str, Any]] = {}
    for row in answers:
        item = dict(row)
        item["order"] = (item["rank"], item["strength"], item["sid"])
        item.setdefault("shape", "")
        pool[held.sentences[item["sid"]].tokens] = item
    added: List[Dict[str, Any]] = []
    for row in shape_candidates(term, held):
        tokens = held.sentences[row["sid"]].tokens
        if tokens in pool:
            continue
        item = dict(row)
        item["support"] = ans.support(tokens, words, run)
        item["grade"] = ans.grade_of(item["strength"], item["support"])
        pool[tokens] = item
        added.append(item)
    ranked = sorted(pool.values(), key=lambda r: (-r["support"], r["order"]))
    return ranked, added


def _row_complete(row: Dict[str, Any]) -> bool:
    if not row.get("answered"):
        return bool(row.get("refusal")) and isinstance(row.get("mentions"), int)
    return (bool(row.get("address"))
            and isinstance(row.get("grade"), int)
            and isinstance(row.get("agrees"), bool)
            and isinstance(row.get("candidate_agrees"), bool)
            and isinstance(row.get("quality"), dict)
            and isinstance(row.get("removed"), dict)
            and all(rule in row["removed"] for rule in dh.RULES)
            and isinstance(row.get("shapes"), dict)
            and all(shape in row["shapes"] for shape in SHAPES))


def _marks(report: Dict[str, Any]) -> Dict[str, bool]:
    rows = report.get("rows", [])
    answered_terms = {r["term"] for r in rows if r.get("answered")}
    baseline_terms = set(report.get("baseline_answered_terms", ()))
    shapes = report.get("shape_counts", {})
    added = report.get("added_candidate_agree", {})
    return {
        "S1": (report.get("terms") == wg.WIDER_COUNT
               and len(rows) == wg.WIDER_COUNT
               and report.get("leaks") == 0
               and report.get("held_out", 0) > 0
               and report.get("described") == report.get("answered")
               and all(_row_complete(r) for r in rows)),
        "S2": (all(shapes.get(shape, 0) >= 1 for shape in SHAPES)
               and report.get("kept_artefacts") == 0),
        "S3": (report.get("answered") == BASELINE_ANSWERED
               and report.get("baseline_answered") == BASELINE_ANSWERED
               and answered_terms == baseline_terms),
        "S4": any(bool(added.get(term)) for term in ADDED_TERMS),
        "S5": (report.get("agree", 0) >= BASELINE_HYGIENE_AGREE
               and report.get("total_grade", 0) >= BASELINE_HYGIENE_TOTAL
               and report.get("total_grade", 0)
               >= 2 * report.get("mismatched_total", 0)),
    }


def measure(knowledge: Optional[mdl.Knowledge] = None) -> Dict[str, Any]:
    """Run the two declared shapes with the Phase 611 hygiene filter."""
    knowledge = mdl.load() if knowledge is None else knowledge
    entries = wg.wider_glossary()
    removed_ids = gl.held_out_ids(knowledge, entries)
    held = gl.hold_out(knowledge, entries)
    rows: List[Dict[str, Any]] = []
    texts: List[Tuple[str, ...]] = []
    described = 0
    answered = baseline_answered = 0
    agree = baseline_agree = total = baseline_total = 0
    context_agree = context_total = 0
    hygiene_agree = hygiene_total = 0
    mismatched_total = control_total = 0
    wins = losses = top_agree = 0
    moved_count = moved_context = 0
    removed_total = kept_artefacts = 0
    rule_counts: Dict[str, int] = {rule: 0 for rule in dh.RULES}
    shape_counts: Dict[str, int] = {shape: 0 for shape in SHAPES}
    kept_shape_counts: Dict[str, int] = {shape: 0 for shape in SHAPES}
    baseline_answered_terms: List[str] = []
    added_candidate_agree: Dict[str, bool] = {}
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
            answers = [a for a in got["answers"]
                       if not is_own_source(a["address"])]
            if not answers:
                if term in ADDED_TERMS:
                    added_candidate_agree[term] = False
                row.update({
                    "answered": False,
                    "refusal": "no definition candidate outside the study's own files",
                    "mentions": got.get("mentions", 0),
                    "grade": 0, "agrees": False, "candidate_agrees": False,
                    "context_grade": 0, "context_agree": False,
                    "hygiene_grade": 0, "hygiene_agree": False,
                    "mismatched_grade": 0, "top_agrees": False,
                    "moved": False, "moved_context": False,
                    "removed": {rule: 0 for rule in dh.RULES},
                    "shapes": {shape: 0 for shape in SHAPES},
                    "kept_candidates": 0,
                })
                control_total += c_grade
                rows.append(row)
                continue
            baseline_answered += 1
            baseline_answered_terms.append(term)
            base_first = answers[0]
            base_tokens = held.sentences[base_first["sid"]].tokens
            base_g = gl.grade(base_tokens, gloss_toks, run)
            context_agree += int(base_g >= gl.AGREE)
            context_total += base_g
            # the Phase 611 hygiene baseline on the same candidates
            h_kept, _, h_counts = dh.filter_candidates(term, answers,
                                                       held.sentences)
            for rule in dh.RULES:
                rule_counts[rule] += h_counts.get(rule, 0)
            removed_total += len([c for c in answers
                                  if dh.classify(term, c,
                                                 held.sentences[c["sid"]])])
            if h_kept:
                h_first = h_kept[0]
                h_tokens = held.sentences[h_first["sid"]].tokens
                h_g = gl.grade(h_tokens, gloss_toks, run)
                hygiene_agree += int(h_g >= gl.AGREE)
                hygiene_total += h_g
                h_addr = h_first["address"]
            else:
                h_g = 0
                h_addr = ""
            ctx = ans.context(term, held, "sentence")
            words = list(ctx.get("words", ())) if ctx.get("ok") else []
            ranked, added = combine(term, held, answers, words)
            shapes_here = {shape: 0 for shape in SHAPES}
            for item in added:
                shapes_here[item["shape"]] += 1
                shape_counts[item["shape"]] += 1
            kept, removed, counts = dh.filter_candidates(term, ranked,
                                                         held.sentences)
            for shape in SHAPES:
                kept_shape_counts[shape] += sum(
                    1 for c in kept if c.get("shape") == shape)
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
                candidate_agrees = any(
                    gl.agrees(held.sentences[r["sid"]].tokens, gloss_toks, run)
                    for r in kept)
                moved = first["address"] != h_addr
                moved_ctx = first["address"] != base_first["address"]
                answered += 1
                described += 1
                agree += int(g >= gl.AGREE)
                total += g
                mismatched_total += mg
                wins += int(g > c_grade)
                losses += int(g < c_grade)
                top_agree += int(top_agrees)
                moved_count += int(moved)
                moved_context += int(moved_ctx)
                if dh.classify(term, first, held.sentences[first["sid"]]):
                    kept_artefacts += 1
                if term in ADDED_TERMS:
                    added_candidate_agree[term] = candidate_agrees
                row.update({
                    "answered": True, "address": first["address"],
                    "grade": g, "agrees": g >= gl.AGREE,
                    "candidate_agrees": candidate_agrees,
                    "mismatched_grade": mg, "top_agrees": top_agrees,
                    "context_grade": base_g,
                    "context_agree": base_g >= gl.AGREE,
                    "context_address": base_first["address"],
                    "hygiene_grade": h_g,
                    "hygiene_agree": h_g >= gl.AGREE,
                    "hygiene_address": h_addr,
                    "moved": moved, "moved_context": moved_ctx,
                    "removed": counts,
                    "removed_candidates": removed,
                    "shapes": shapes_here,
                    "shape_candidates": [
                        {"address": c["address"], "pattern": c["pattern"],
                         "shape": c["shape"], "support": c["support"]}
                        for c in ranked if c.get("shape")],
                    "kept_candidates": len(kept),
                    "quality": {"pattern": first["pattern"],
                                "strength": first["strength"],
                                "source": first["source"],
                                "support": first["support"],
                                "grade": first["grade"]},
                })
            else:
                if term in ADDED_TERMS:
                    added_candidate_agree[term] = False
                row.update({
                    "answered": False,
                    "refusal": ("filtered: no definition candidate survived "
                                "the hygiene rules"),
                    "mentions": got.get("mentions", 0),
                    "grade": 0, "agrees": False, "candidate_agrees": False,
                    "mismatched_grade": 0, "top_agrees": False,
                    "context_grade": base_g,
                    "context_agree": base_g >= gl.AGREE,
                    "context_address": base_first["address"],
                    "hygiene_grade": h_g,
                    "hygiene_agree": h_g >= gl.AGREE,
                    "hygiene_address": h_addr,
                    "moved": False, "moved_context": False,
                    "removed": counts, "removed_candidates": removed,
                    "shapes": shapes_here, "shape_candidates": [],
                    "kept_candidates": 0,
                })
        else:
            if term in ADDED_TERMS:
                added_candidate_agree[term] = False
            row.update({
                "answered": False, "grade": 0, "agrees": False,
                "candidate_agrees": False,
                "context_grade": 0, "context_agree": False,
                "hygiene_grade": 0, "hygiene_agree": False,
                "mismatched_grade": 0, "top_agrees": False,
                "moved": False, "moved_context": False,
                "removed": {rule: 0 for rule in dh.RULES},
                "shapes": {shape: 0 for shape in SHAPES},
                "kept_candidates": 0,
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
        "total_grade": total,
        "mismatched_total": mismatched_total,
        "control_total": control_total,
        "wins": wins,
        "losses": losses,
        "top_agree": top_agree,
        "moved_count": moved_count,
        "moved_context": moved_context,
        "context_agree": context_agree,
        "context_total_grade": context_total,
        "hygiene_agree": hygiene_agree,
        "hygiene_total_grade": hygiene_total,
        "rule_counts": rule_counts,
        "removed_total": removed_total,
        "kept_artefacts": kept_artefacts,
        "shape_counts": shape_counts,
        "kept_shape_counts": kept_shape_counts,
        "added_candidate_agree": added_candidate_agree,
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


def definition_shape_report(refresh: bool = False) -> Dict[str, Any]:
    """The live shape report, cached until ``refresh`` is true."""
    global _cache
    if _cache is None or refresh:
        _cache = measure()
    return dict(_cache)
