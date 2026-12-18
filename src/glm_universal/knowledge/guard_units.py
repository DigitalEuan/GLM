"""A guard read in the units of its decision (Phase 356).

``GUARD_UNITS_STUDY.md`` declares marks G1-G5.  The ``source-tiers`` item of
``SOURCE_TIERS_STUDY.md`` §7.5 asks whether a down-weighting of the supplied
tier can keep precision when the K3' guard is read in the units of its
decision, rather than in weighted or in whole-corpus units.

The declared readings, the weighted row (written x2, supplied x1), the small
exact control corpus and the marks are in
:mod:`glm_universal.knowledge.guard_units_tasks`.  The measurement is
read-only: it trains the three slice models on the training split, reads the
eight readings on the written test, and writes no stored measurement.  Exact
and float-free (D7).

*Created 18 December 2026 (Phase 356).*
"""
from __future__ import annotations

from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Optional, Sequence, Tuple

from ..reasoning import exactness
from . import guard_units_tasks as tw
from . import model as mdl
from . import reader as rd
from . import source_tiers as stt
from . import study as cks
from . import tier_readers as tr

__all__ = [
    "MARKS", "row_answer", "guarded_scores_units", "guard_units_report",
    "marks", "marks_report",
]

#: Declared marks G1-G5.
MARKS = tw.MARKS

_SOURCES = ("knowledge/guard_units.py", "knowledge/guard_units_tasks.py")


# ---------------------------------------------------------------------------
#  The control corpus
# ---------------------------------------------------------------------------

def _control_documents() -> Tuple[Tuple[rd.Document, ...], Tuple[rd.Document, ...]]:
    """The control documents: written (``core``) then supplied."""
    written: List[rd.Document] = []
    for i, sentence in enumerate(tw.WRITTEN_SENTENCES):
        doc = rd.read_bytes(f"notes/w{i:02d}.md", sentence.encode("utf-8"))
        assert doc is not None
        written.append(doc)
    supplied: List[rd.Document] = []
    for i, sentence in enumerate(tw.SUPPLIED_SENTENCES):
        doc = rd.read_bytes(f"source_material/todo/s{i:02d}.md",
                            sentence.encode("utf-8"))
        assert doc is not None
        supplied.append(doc)
    return tuple(written), tuple(supplied)


def _control_report() -> Dict[str, Any]:
    written_docs, supplied_docs = _control_documents()
    written_m = mdl.train(written_docs, with_window=False)
    supplied_m = mdl.train(supplied_docs, with_window=False)
    whole_m = mdl.train(written_docs + supplied_docs, with_window=False)
    rows: Dict[str, Dict[str, Any]] = {}
    ok_counts = True
    ok_answers = True
    for i, ctx in enumerate(tw.CONTEXTS):
        r_row = written_m.ctx2.get(ctx)
        s_row = supplied_m.ctx2.get(ctx)
        w_row = whole_m.ctx2.get(ctx)
        dec_r, dec_s = tw.COUNTS[ctx]
        ok_counts = (ok_counts and dict(r_row or {}) == dec_r
                     and dict(s_row or {}) == dec_s)
        answers = {p: row_answer(p, w_row, r_row, s_row) for p in tw.READINGS}
        for p in tw.READINGS:
            if answers[p] != tw.CONTROL[p][i]:
                ok_answers = False
        rows[" ".join(ctx)] = answers
    different: Dict[str, List[str]] = {}
    for new in tw.NEW:
        different[new] = [
            ref for ref in tw.REFERENCE
            if any(rows[" ".join(ctx)][new] != rows[" ".join(ctx)][ref]
                   for ctx in tw.CONTEXTS)
        ]
    ok_differs = all(len(different[n]) == len(tw.REFERENCE) for n in tw.NEW)
    ok_slices = (
        len(written_docs) == len(tw.WRITTEN_SENTENCES)
        and len(supplied_docs) == len(tw.SUPPLIED_SENTENCES)
        and all(stt.tier_of(d.path) != "supplied" for d in written_docs)
        and all(stt.tier_of(d.path) == "supplied" for d in supplied_docs)
    )
    return {
        "documents": {"written": len(written_docs),
                      "supplied": len(supplied_docs)},
        "rows": rows,
        "different_from": different,
        "checks": {
            "slices_ok": ok_slices,
            "counts_ok": ok_counts,
            "answers_ok": ok_answers,
            "differs_ok": ok_differs,
        },
    }


# ---------------------------------------------------------------------------
#  The guard readings
# ---------------------------------------------------------------------------

def _weighted(r_row: Optional[Counter],
              s_row: Optional[Counter]) -> Counter:
    """The weighted row ``WRITTEN_WEIGHT * r + SUPPLIED_WEIGHT * s``."""
    out: Counter = Counter()
    if r_row:
        for c, n in r_row.items():
            out[c] += tw.WRITTEN_WEIGHT * n
    if s_row:
        for c, n in s_row.items():
            out[c] += tw.SUPPLIED_WEIGHT * n
    return out


def _unique_max(row: Optional[Counter]) -> Optional[str]:
    if not row:
        return None
    top = max(row.values())
    winners = [c for c, n in row.items() if n == top]
    return winners[0] if len(winners) == 1 else None


def row_answer(reading: str, w_row: Optional[Counter],
               r_row: Optional[Counter],
               s_row: Optional[Counter],
               d: Optional[Counter] = None) -> Optional[str]:
    """One reading's answer on a two-token context row, or None."""
    if reading == "whole":
        return stt._majority(w_row)
    if reading == "excluded":
        return stt._majority(r_row)
    if d is None:
        d = _weighted(r_row, s_row)
    if reading == "downweighted":
        return stt._majority(d)
    if reading == "downweighted_unweighted":
        return stt._majority(d, support=sum(w_row.values()) if w_row else 0)
    if reading == "confirmed":
        winner = stt._majority(w_row)
        if winner is None:
            return None
        return winner if r_row and r_row.get(winner, 0) > 0 else None
    if reading == "units_observe":
        if stt._majority(w_row) is None:
            return None
        return _unique_max(d)
    if reading == "units_winner":
        winner = stt._majority(d)
        if winner is None:
            return None
        observed = w_row.get(winner, 0) if w_row else 0
        return winner if observed >= tw.SUPPORT else None
    if reading == "units_scaled":
        winner = stt._majority(d)
        if winner is None or sum(d.values()) < tw.SCALED_SUPPORT:
            return None
        return winner
    raise ValueError(f"unknown reading {reading!r}")


def guarded_scores_units(models: Dict[str, mdl.Model],
                         sentences: Sequence[Tuple[str, ...]],
                         ) -> Dict[str, Dict[str, int]]:
    """The eight readings scored on ``sentences``.

    ``models`` holds ``whole``, ``written`` and ``supplied``, trained on the
    same documents -- the construction of
    :func:`glm_universal.knowledge.source_tiers.guarded_scores`.
    """
    whole = models["whole"]
    written = models["written"]
    supplied = models["supplied"]
    #  Every position of the same context row and the same truth adds the
    #  same answered and right counts, so the positions are grouped first and
    #  each context row is read once per reading.  Exact and order-free.
    positions: Counter = Counter()
    for toks in sentences:
        padded = (mdl.BOS, mdl.BOS) + tuple(toks) + (mdl.EOS,)
        for i in range(2, len(padded)):
            positions[((padded[i - 2], padded[i - 1]), padded[i])] += 1
    by_key: Dict[Any, List[Tuple[str, int]]] = {}
    for (key, truth), n in positions.items():
        by_key.setdefault(key, []).append((truth, n))
    out = {p: {"answered": 0, "right": 0} for p in tw.READINGS}
    for key, truths in by_key.items():
        w_row = whole.ctx2.get(key)
        r_row = written.ctx2.get(key)
        s_row = supplied.ctx2.get(key)
        d = _weighted(r_row, s_row)
        for p in tw.READINGS:
            guess = row_answer(p, w_row, r_row, s_row, d)
            if guess is not None:
                for truth, n in truths:
                    out[p]["answered"] += n
                    if guess == truth:
                        out[p]["right"] += n
    return out


def _ratio(a: int, b: int) -> Fraction:
    return Fraction(a, b) if b else Fraction(0)


def _written_test(knowledge: mdl.Knowledge
                  ) -> Tuple[Dict[str, mdl.Model], List[Tuple[str, ...]]]:
    """The slice models and the novel held-out written sentences."""
    docs = list(knowledge.documents)
    train, held = cks.heldout_split(docs)
    known = {s.tokens for d in train for s in d.sentences}
    sentences = [t for t in cks.distinct_sentences(
                    d for d in held if stt.in_slice(d.path, "written"))
                 if t not in known]
    models = {name: mdl.train([d for d in train
                               if stt.in_slice(d.path, name)], with_window=False)
              for name in stt.SLICES}
    return models, sentences


# ---------------------------------------------------------------------------
#  The report
# ---------------------------------------------------------------------------

def guard_units_report(knowledge: Optional[mdl.Knowledge] = None
                       ) -> Dict[str, Any]:
    """The control check and the live written-test reading of the readings."""
    before = tr._stored_snapshot()
    control = _control_report()
    if knowledge is None:
        knowledge = mdl.load()
    models, sentences = _written_test(knowledge)
    scores = guarded_scores_units(models, sentences)
    positions = sum(len(t) + 1 for t in sentences)
    readings: Dict[str, Dict[str, Any]] = {}
    for p in tw.READINGS:
        answered = scores[p]["answered"]
        right = scores[p]["right"]
        readings[p] = {
            "answered": answered, "right": right,
            "precision": _ratio(right, answered),
            "coverage": _ratio(answered, positions),
        }
    whole_prec = readings["whole"]["precision"]
    whole_cov = readings["whole"]["coverage"]
    keep = [p for p in tw.NEW
            if whole_cov > 0
            and readings[p]["answered"] > 0
            and readings[p]["precision"] >= whole_prec
            and readings[p]["coverage"] >= whole_cov / 2]
    after = tr._stored_snapshot()
    stored_unchanged = before == after
    root = Path(__file__).resolve().parent.parent
    sites: Dict[str, int] = {}
    certain: Tuple[str, ...] = ()
    for name in _SOURCES:
        path = root / name
        sites.update(exactness.module_float_sites(path))
        certain += tuple(exactness.module_certain_float_divisions(path))
    exact = sites == {} and certain == ()
    r1 = all(control["checks"].values())
    r2 = positions > 0 and all(
        0 <= row["right"] <= row["answered"] <= positions
        and row["precision"] == _ratio(row["right"], row["answered"])
        and row["coverage"] == _ratio(row["answered"], positions)
        for row in readings.values())
    r3 = len(keep) > 0
    report: Dict[str, Any] = {
        "control": control,
        "reading": {
            "positions": positions,
            "sentences": len(sentences),
            "readings": readings,
            "keep_precision": keep,
        },
        "checks": {
            "control_ok": r1,
            "live_read_ok": r2,
            "keep_precision_ok": r3,
            "exact_path_ok": exact,
            "stored_measurements_unchanged": stored_unchanged,
            "model_float_sites": sites,
            "certain_float_divisions": certain,
        },
    }
    report["marks"] = marks_report(report)
    return report


def marks(report: Dict[str, Any]) -> Tuple[Tuple[str, str, bool], ...]:
    c = report["checks"]
    held = {
        "G1": bool(c["control_ok"]),
        "G2": bool(c["live_read_ok"]),
        "G3": bool(c["keep_precision_ok"]),
        "G4": bool(c["exact_path_ok"]),
        "G5": bool(c["stored_measurements_unchanged"]),
    }
    return tuple((name, statement, held[name])
                 for name, statement in MARKS)


def marks_report(report: Dict[str, Any]) -> Dict[str, Any]:
    got = marks(report)
    met = [name for name, _, ok in got if ok]
    missed = [name for name, _, ok in got if not ok]
    return {"marks": len(got), "met": len(met), "met_names": met,
            "missed": missed}
