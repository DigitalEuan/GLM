"""``glm_universal.knowledge.confidence_curve`` -- the measurement of Phase 168.

``studies/CONFIDENCE_CURVE_STUDY.md``: three operating modes of the counted
predictor declared before they are measured, and definitions that describe
their own quality.

* **The folds** (§1, :func:`fold_of`): a document's fold is the SHA-256 of its
  path modulo 5 (taken through ``glm_universal.integrity``).  Fold 4 is held
  out, fold 3 calibrates; folds 0-2 train the calibration model, folds 0-3
  the held-out model.  Positions are every token, and the end marker, of the
  novel sentences of the test fold.
* **The guards** (§2): ``(c, s)`` answers a position when the deciding context
  is the two-token one, its maximum is unique, it was seen at least ``c``
  times and the winner holds more than the share ``s`` of what followed --
  the 143 guards of :data:`COUNTS` x :data:`SHARES`.
* **The modes**, chosen on the calibration fold only (``u`` its unguarded
  accuracy): **sure**, the guard of greatest calibration coverage with
  precision at least ``3u``; **balanced**, at least ``3u/2``; ties to the
  higher precision, the smaller ``c``, the smaller ``s``.  **candidate**: the
  :data:`TOP` most frequent continuations (count, then spelling) of the
  two- or one-token context, a hit when the truth is among them.  The chosen
  guards are applied unchanged to the held-out fold, and to the order control
  (the held-out model's documents with every sentence's tokens sorted).
* **The definitions' quality** (§3, :func:`quality`): every context-ranked
  ``define`` answer carries its witness and address, the pattern and its
  strength (0 strongest), the source and the context support; it is
  **strong** when the strength is at most 2 and the support at least 2,
  otherwise **weak**; graded on the held-out glossary of Phase 155.

Marks C1-C6, D1, D2 (§4).  :func:`compute` takes the measurement (a few
minutes).  Nothing here writes: the stored measurement
(``_data/confidence_curve.json``) is written only by ``tools
confidence-curve --write``.

*Created 31 October 2026 (repository check).*

*Reconstructed 31 October 2026 (repository check): the original was lost in
the October 2026 reorganisation (the 29 October placeholder returned the
report's shape only); rebuilt from studies/CONFIDENCE_CURVE_STUDY.md §§1-4
and 7, MASTER_PLAN.md Phase 168, the report shape read by tools.py
``_confidence_curve`` and the Phase 154/155 machinery (knowledge/study.py,
knowledge/answer.py, knowledge/glossary.py).*
"""
from __future__ import annotations

import json
from collections import Counter
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, Iterable, List, Mapping, Optional, Sequence, Tuple

from .. import integrity
from . import model as mdl
from . import reader as rd

__all__ = [
    "DATA_PATH", "BASELINE_PATH", "_SOURCES", "compute", "measure", "write_measurements",
    "measurements", "state", "current", "module_digest", "confidence_curve_report",
    "TOP", "COUNTS", "SHARES", "GUARDS", "fold_of", "position_table",
    "guard_score", "choose", "quality", "MODES", "MODE_GUARDS", "mode_guard",
    "guard_text", "guard_holds", "path_readout", "frozen_path",
]

_HERE = Path(__file__).resolve().parent
DATA_PATH = _HERE / "_data" / "confidence_curve.json"

#: The frozen path's baseline (§8.2, mark P2): the eleven recorded corpus
#: questions and the answers they gave before the modes were wired.
BASELINE_PATH = _HERE / "_data" / "confidence_curve_path_baseline.json"

TOP: int = 3  # the candidate top-K

#: The guard grid (§2).
COUNTS: Tuple[int, ...] = (1, 2, 3, 4, 5, 6, 8, 10, 12, 16, 20, 25, 32)
SHARES: Tuple[Fraction, ...] = (
    Fraction(0), Fraction(1, 5), Fraction(1, 4), Fraction(1, 3), Fraction(2, 5),
    Fraction(1, 2), Fraction(3, 5), Fraction(2, 3), Fraction(3, 4), Fraction(4, 5),
    Fraction(9, 10))
GUARDS: Tuple[Tuple[int, Fraction], ...] = tuple((c, s) for c in COUNTS for s in SHARES)

FOLDS = 5
HELD_FOLD = 4
CALIBRATION_FOLD = 3

#: The modes the answering path reads (§8).  ``plain`` is the reading as it
#: was before Phase 207; the other two apply a guard of :data:`GUARDS`.
MODES: Tuple[str, ...] = ("plain", "balanced", "sure")

#: The declared operating points (§2): the guards the two mode rules chose on
#: the calibration fold.  One definition, read by ``answer.predict`` and
#: ``answer.continue_text``, and checked against the stored measurement.
MODE_GUARDS: Dict[str, Tuple[int, Fraction]] = {
    "balanced": (1, Fraction(1, 5)),
    "sure": (2, Fraction(2, 3)),
}

#: The path reading (§8.1): one step per 25th sampled position, and the first
#: 200 two-word prefixes handed to ``continue_text``.
SAMPLE_STRIDE = 25
CONTINUE_PREFIXES = 200
CONTINUE_TOKENS = 5

_SOURCES: Tuple[str, ...] = (
    "knowledge/confidence_curve.py",
    "knowledge/answer.py",
    "knowledge/ask.py",
    "knowledge/glossary.py",
    "knowledge/model.py",
    "knowledge/reader.py",
    "knowledge/study.py",
)

_cache: Optional[Dict[str, object]] = None


def fold_of(path: str) -> int:
    """``sha256(path) mod 5``."""
    return int(integrity.sha256_hex(path.encode("utf-8")), 16) % FOLDS


def _ratio(a: int, b: int) -> Fraction:
    return Fraction(a, b) if b else Fraction(0)


# ---------------------------------------------------------------------------
#  Positions, guards and modes
# ---------------------------------------------------------------------------

def position_table(model: mdl.Model, sentences: Iterable[Tuple[str, ...]]
                   ) -> Dict[str, Any]:
    """One pass over the positions of ``sentences`` under ``model``.

    ``guarded``: a Counter of ``(total, top, right)`` over the positions whose
    deciding context is the two-token one with a unique maximum (every guard
    is a filter on it); ``positions``; ``unguarded_right`` (the backed-off
    model, a tie at the top broken by spelling, the most frequent token where
    no context was seen); ``candidate_covered`` and ``candidate_hits``.
    """
    from . import study as cks
    rows = cks._Rows(model)
    top3: Dict[Tuple[str, ...], Tuple[str, ...]] = {}

    def best3(key: Tuple[str, ...], row: Mapping[str, int]) -> Tuple[str, ...]:
        got = top3.get(key)
        if got is None:
            got = tuple(sorted(row, key=lambda c: (-row[c], c))[:TOP])
            top3[key] = got
        return got

    guarded: Counter = Counter()
    positions = right = covered = hits = 0
    for toks in sentences:
        padded = (mdl.BOS, mdl.BOS) + tuple(toks) + (mdl.EOS,)
        for i in range(2, len(padded)):
            truth = padded[i]
            positions += 1
            a, b = padded[i - 2], padded[i - 1]
            two = rows.two(a, b)
            if two is not None:
                total, top, ties, winner = two
                right += truth == winner
                if ties == 1:
                    guarded[(total, top, truth == winner)] += 1
                covered += 1
                hits += truth in best3((a, b), model.ctx2[(a, b)])
                continue
            one = rows.one(b)
            if one is not None:
                right += truth == one[3]
                covered += 1
                hits += truth in best3((b,), model.ctx1[b])
            else:
                right += truth == rows.most_frequent
    return {"positions": positions, "unguarded_right": right,
            "unguarded": _ratio(right, positions), "guarded": guarded,
            "candidate_covered": covered, "candidate_hits": hits}


def guard_score(table: Mapping[str, Any], guard: Tuple[int, Fraction]) -> Dict[str, Any]:
    """Precision and coverage of one guard on a position table."""
    c, s = guard
    answered = right = 0
    for (total, top, ok), n in table["guarded"].items():
        if total >= c and top * s.denominator > s.numerator * total:
            answered += n
            right += n * ok
    return {"answered": answered, "right": right,
            "precision": _ratio(right, answered),
            "coverage": _ratio(answered, table["positions"])}


def choose(table: Mapping[str, Any], bar: Fraction) -> Optional[Tuple[int, Fraction]]:
    """The guard of greatest coverage whose precision is at least ``bar``;
    ties to the higher precision, then the smaller ``c``, then the smaller
    ``s``.  ``None`` when no guard of the grid meets the bar."""
    best = None
    best_key = None
    for g in GUARDS:
        sc = guard_score(table, g)
        if sc["answered"] == 0 or sc["precision"] < bar:
            continue
        key = (-sc["coverage"], -sc["precision"], g[0], g[1])
        if best_key is None or key < best_key:
            best, best_key = g, key
    return best


# ---------------------------------------------------------------------------
#  The declared modes on the answering path (§8)
# ---------------------------------------------------------------------------

def mode_guard(mode: str) -> Optional[Tuple[int, Fraction]]:
    """The guard ``mode`` applies: ``None`` for ``plain``, the declared guard
    for a declared mode, and ``ValueError`` for a name the curve lacks."""
    if mode == "plain":
        return None
    try:
        return MODE_GUARDS[mode]
    except KeyError:
        raise ValueError(f"there is no mode {mode!r}; the modes are "
                         f"{', '.join(MODES)}") from None


def guard_text(guard: Tuple[int, Fraction]) -> str:
    """The guard as the label prints it: ``(1, 1/5)``."""
    c, s = guard
    return f"({c}, {s.numerator}/{s.denominator})"


def guard_holds(guard: Tuple[int, Fraction], total: int, top: int) -> bool:
    """The guard of §2: the context seen at least ``c`` times, the winner
    more than the share ``s`` of what followed it."""
    c, s = guard
    return total >= c and top * s.denominator > s.numerator * total


def _light(train: Sequence[rd.Document], model: mdl.Model, sentences: Sequence
           ) -> mdl.Knowledge:
    """A knowledge over the training documents alone, so the path's witnesses
    come from what the model counted.  No positional or context sets: the two
    readings of §8.1 use the counts and the sentences only."""
    held = tuple(sentences)
    return mdl.Knowledge(digest="", documents=tuple(train), model=model,
                         contexts={}, positions={}, postings=mdl._postings(held),
                         sentences=held)


def path_readout(model: mdl.Model, train: Sequence[rd.Document],
                 sentences: Sequence[Tuple[str, ...]],
                 stride: int = SAMPLE_STRIDE,
                 prefixes: int = CONTINUE_PREFIXES) -> Dict[str, Any]:
    """The declared modes read through the answering path (§8.1).

    Every ``stride``-th interior position of ``sentences`` whose two-token
    context is two real words is handed to ``answer.predict``, one step per
    position, and the first ``prefixes`` of them to ``answer.continue_text``.
    Returns per mode the outcomes, the answers, the precision and the coverage
    of the path, and the position table of the same positions so that the two
    routes can be compared (mark P6).
    """
    from . import answer as ans
    guard_knowledge = _light(train, model, tuple(s for d in train for s in d.sentences))
    sample: List[Tuple[str, str, str]] = []
    table: Dict[str, Any] = {"positions": 0, "guarded": Counter()}
    seen = 0
    for toks in sentences:
        padded = (mdl.BOS, mdl.BOS) + tuple(toks) + (mdl.EOS,)
        for i in range(2, len(padded)):
            a, b, truth = padded[i - 2], padded[i - 1], padded[i]
            if a in (mdl.BOS, mdl.EOS) or b in (mdl.BOS, mdl.EOS) or truth == mdl.EOS:
                continue
            if seen % stride == 0:
                sample.append((a, b, truth))
                table["positions"] += 1
                row = model.ctx2.get((a, b))
                if row:
                    top = max(row.values())
                    winners = [c for c, n in row.items() if n == top]
                    if len(winners) == 1:
                        table["guarded"][(sum(row.values()), top,
                                          truth == winners[0])] += 1
            seen += 1

    out: Dict[str, Any] = {"stride": stride, "positions": len(sample),
                           "modes": {}, "continue": {}}
    for mode in MODES:
        answered = right = labelled = refusals = 0
        for a, b, truth in sample:
            got = ans.predict(f"{a} {b}", guard_knowledge, mode=mode)
            if got.get("label"):
                labelled += 1
            if got.get("ok"):
                answered += 1
                right += got["word"] == truth
            else:
                refusals += 1
        counted = {"outcomes": 0, "labelled": 0, "answered": 0}
        for a, b in [(x, y) for x, y, _ in sample][:prefixes]:
            got = ans.continue_text(f"{a} {b}", guard_knowledge,
                                     max_tokens=CONTINUE_TOKENS, mode=mode)
            counted["outcomes"] += 1
            if got.get("label"):
                counted["labelled"] += 1
            if got.get("ok"):
                counted["answered"] += 1
        out["continue"][mode] = counted
        out["modes"][mode] = {
            "outcomes": len(sample), "answered": answered, "right": right,
            "precision": _ratio(right, answered),
            "coverage": _ratio(answered, len(sample)),
            "refusals": refusals,
            "labelled": labelled,
            "labelled_of": len(sample),
        }
    out["table"] = {name: guard_score(table, MODE_GUARDS[name])
                    for name in ("balanced", "sure")}
    out["table"]["plain"] = guard_score(table, (1, Fraction(0)))
    return out


def frozen_path() -> Dict[str, Any]:
    """Mark P2: the recorded corpus questions, re-asked under ``plain``, beside
    the baseline taken before the modes were wired.

    The questions are the baseline's own keys, so the frozen path is whatever
    was recorded and not a list this module could drift from.
    """
    from . import ask as kask
    if not BASELINE_PATH.exists():
        return {"present": False, "questions": 0, "same_status": 0,
                "same_text": 0, "moved": []}
    try:
        base = json.loads(BASELINE_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):  # pragma: no cover - a broken record
        return {"present": False, "questions": 0, "same_status": 0,
                "same_text": 0, "moved": []}
    same_status = same_text = 0
    moved: List[Dict[str, str]] = []
    for question in sorted(base):
        got = kask.ask(question)
        status = "answer" if got.get("ok") else "refusal"
        text = got.get("answer") or got.get("refusal") or ""
        if status == base[question]["status"]:
            same_status += 1
        if text == base[question]["text"]:
            same_text += 1
        else:
            moved.append({"question": question,
                          "was": base[question]["status"], "now": status,
                          "text_was": base[question]["text"][:160],
                          "text_now": text[:160]})
    out: Dict[str, Any] = {"present": True, "questions": len(base),
                           "same_status": same_status, "same_text": same_text,
                           "moved": moved}
    if moved:
        out["traced"] = _traced(base)
    return out


def _traced(base: Mapping[str, Any]) -> Dict[str, Any]:
    """The moved texts re-read with this round's own record left out of the
    corpus: a move whose text then matches is traced to the file the round
    added, not to the reading."""
    from . import ask as kask
    knowledge = mdl.load()
    names = (BASELINE_PATH.name, DATA_PATH.name)
    others = [d for d in knowledge.documents
              if not any(d.path.endswith(name) for name in names)]
    without = mdl.build(others, digest=f"the corpus without {' and '.join(names)}")
    same_status = same_text = 0
    still: List[str] = []
    for question in sorted(base):
        got = kask.ask(question, without)
        status = "answer" if got.get("ok") else "refusal"
        text = got.get("answer") or got.get("refusal") or ""
        if status == base[question]["status"]:
            same_status += 1
        if text == base[question]["text"]:
            same_text += 1
        else:
            still.append(question)
    return {"without": " and ".join(names), "documents": len(others),
            "same_status": same_status, "same_text": same_text,
            "questions": len(base), "still": still}


# ---------------------------------------------------------------------------
#  The definitions' quality
# ---------------------------------------------------------------------------

def quality(answer: Mapping[str, Any]) -> Dict[str, Any]:
    """The quality description of a ``define`` answer (§3): witness and
    address, pattern and strength, source, context support, and the grade."""
    from . import answer as ans
    if not answer.get("ok"):
        return {"described": False}
    strength = int(answer["answers"][0]["strength"])
    support = int(answer["support"])
    return {"described": True, "witness": answer.get("text", ""),
            "address": answer["address"], "pattern": answer["pattern"],
            "strength": strength, "source": answer["source"],
            "support": support, "grade": ans.grade_of(strength, support)}


def _definitions(knowledge: mdl.Knowledge) -> Dict[str, Any]:
    from . import answer as ans
    from . import glossary as gl
    held = gl.hold_out(knowledge)
    out = {"terms": len(gl.GLOSSARY), "answered": 0, "described": 0,
           "strong": 0, "strong_agree": 0, "weak": 0, "weak_agree": 0, "rows": []}
    fields = ("address", "pattern", "strength", "source", "support", "grade")
    for term, gloss in gl.GLOSSARY:
        got = ans.define(term, held, ranking="context")
        if not got.get("ok"):
            out["rows"].append({"term": term, "refusal": got.get("refusal", "")})
            continue
        out["answered"] += 1
        q = quality(got)
        if q.get("described") and all(f in q for f in fields):
            out["described"] += 1
        run = ans.tokens_of(term)
        first = held.sentences[got["answers"][0]["sid"]].tokens
        agree = gl.agrees(first, ans.tokens_of(gloss), run)
        out[q["grade"]] += 1
        out[q["grade"] + "_agree"] += agree
        out["rows"].append({"term": term, "grade": q["grade"], "agrees": agree,
                            "address": q["address"], "pattern": q["pattern"],
                            "strength": q["strength"], "support": q["support"]})
    return out


# ---------------------------------------------------------------------------
#  The measurement
# ---------------------------------------------------------------------------

def compute(knowledge: Any = None, frozen: bool = True) -> Dict[str, object]:
    """Take the Phase 168 measurement from the corpus as it now is.

    ``frozen`` asks for the frozen-path comparison of §8.2 (mark P2) as well;
    a synthetic corpus passes ``False``, because the comparison re-asks the
    recorded questions of the real one.
    """
    from . import study as cks
    knowledge = mdl.load() if knowledge is None else knowledge
    docs = sorted(knowledge.documents, key=lambda d: d.path)
    folds = {d.path: fold_of(d.path) for d in docs}
    sizes = [sum(1 for d in docs if folds[d.path] == f) for f in range(FOLDS)]
    cal_train = [d for d in docs if folds[d.path] < CALIBRATION_FOLD]
    held_train = [d for d in docs if folds[d.path] < HELD_FOLD]

    def novel(fold: int, train: Sequence[rd.Document]) -> List[Tuple[str, ...]]:
        known = {s.tokens for d in train for s in d.sentences}
        return [t for t in cks.distinct_sentences(d for d in docs if folds[d.path] == fold)
                if t not in known]

    cal_sents = novel(CALIBRATION_FOLD, cal_train)
    held_sents = novel(HELD_FOLD, held_train)
    cal_model = mdl.train(cal_train, with_window=False)
    held_model = mdl.train(held_train, with_window=False)
    sorted_model = mdl.train(held_train, transform=mdl.sorted_tokens, with_window=False)
    cal = position_table(cal_model, cal_sents)
    held = position_table(held_model, held_sents)
    ctrl = position_table(sorted_model, held_sents)
    u = cal["unguarded"]
    modes: Dict[str, Any] = {}
    for name, factor in (("sure", Fraction(3)), ("balanced", Fraction(3, 2))):
        g = choose(cal, factor * u)
        if g is None:
            modes[name] = {"chosen": False, "bar": factor * u}
            continue
        modes[name] = {"chosen": True, "guard": (g[0], g[1]), "bar": factor * u,
                       "calibration": guard_score(cal, g),
                       "held": guard_score(held, g),
                       "control": guard_score(ctrl, g)}
    candidate = {
        "calibration": {"hit_rate": _ratio(cal["candidate_hits"], cal["candidate_covered"]),
                        "coverage": _ratio(cal["candidate_covered"], cal["positions"])},
        "held": {"hit_rate": _ratio(held["candidate_hits"], held["candidate_covered"]),
                 "coverage": _ratio(held["candidate_covered"], held["positions"])},
    }
    definitions = _definitions(knowledge)
    path = path_readout(held_model, held_train, held_sents)
    trace = frozen_path() if frozen else {"present": False, "questions": 0,
                                          "same_status": 0, "same_text": 0,
                                          "moved": []}
    hu = held["unguarded"]
    sure, bal = modes["sure"], modes["balanced"]
    five = Fraction(5, 100)

    def transfers(m: Mapping[str, Any]) -> bool:
        if not m.get("chosen"):
            return False
        c, h = m["calibration"], m["held"]
        return (abs(h["precision"] - c["precision"]) <= five
                and abs(h["coverage"] - c["coverage"]) <= five)

    both = sure.get("chosen") and bal.get("chosen")
    marks = {
        "C1": transfers(sure) and transfers(bal),
        "C2": bool(bal.get("chosen")) and bal["held"]["precision"] >= Fraction(3, 2) * hu
              and bal["held"]["coverage"] >= Fraction(1, 5),
        "C3": bool(sure.get("chosen")) and sure["held"]["precision"] >= 3 * hu,
        "C4": candidate["held"]["hit_rate"] >= hu + Fraction(1, 10)
              and candidate["held"]["coverage"] >= Fraction(4, 5),
        "C5": bool(both) and sure["held"]["precision"] > bal["held"]["precision"] > hu
              and sure["held"]["coverage"] < bal["held"]["coverage"]
              < candidate["held"]["coverage"],
        "C6": bool(bal.get("chosen"))
              and bal["control"]["precision"] <= bal["held"]["precision"] - Fraction(1, 10),
        "D1": definitions["described"] == definitions["answered"] > 0,
        "D2": definitions["strong"] >= 3 and definitions["weak"] >= 3
              and _ratio(definitions["strong_agree"], definitions["strong"])
              > _ratio(definitions["weak_agree"], definitions["weak"]),
    }
    bald, sured, plaind = path["modes"]["balanced"], path["modes"]["sure"], path["modes"]["plain"]
    path_marks = {
        "P1": (plaind["labelled"] == 0
               and bald["labelled"] == bald["labelled_of"] > 0
               and sured["labelled"] == sured["labelled_of"] > 0
               and path["continue"]["balanced"]["labelled"]
               == path["continue"]["balanced"]["outcomes"] > 0
               and path["continue"]["sure"]["labelled"]
               == path["continue"]["sure"]["outcomes"] > 0),
        "P2": bool(trace["present"]) and trace["same_status"] == trace["questions"]
              and (trace["same_text"] == trace["questions"]
                   or (trace.get("traced") or {}).get("same_text") == trace["questions"]),
        "P3": bald["precision"] > plaind["precision"]
              and sured["precision"] > bald["precision"]
              and sured["coverage"] < bald["coverage"],
        "P4": bald["precision"] >= Fraction(3, 10) and bald["coverage"] >= Fraction(1, 5),
        "P5": sured["precision"] >= Fraction(11, 20),
        "P6": all(abs(path["modes"][n]["precision"] - path["table"][n]["precision"]) <= five
                  and abs(path["modes"][n]["coverage"] - path["table"][n]["coverage"]) <= five
                  for n in ("balanced", "sure")),
    }
    return {
        "path": dict(path, frozen=trace),
        "path_marks": path_marks,
        "path_met": sum(1 for v in path_marks.values() if v),
        "path_taken": len(path_marks),
        "folds": {"sizes": sizes, "documents": len(docs)},
        "calibration": {"positions": cal["positions"], "unguarded": cal["unguarded"],
                        "unguarded_right": cal["unguarded_right"]},
        "held": {"positions": held["positions"], "unguarded": held["unguarded"],
                 "unguarded_right": held["unguarded_right"]},
        "control": {"positions": ctrl["positions"], "unguarded": ctrl["unguarded"]},
        "phase154_guards": {"(2, 0)": guard_score(held, (2, Fraction(0))),
                            "(3, 1/2)": guard_score(held, (3, Fraction(1, 2)))},
        "modes": modes,
        "candidate": candidate,
        "definitions": definitions,
        "marks": marks,
        "met": sum(1 for v in marks.values() if v),
        "taken": len(marks),
    }


# ---------------------------------------------------------------------------
#  The stored measurement (written only by ``tools confidence-curve --write``)
# ---------------------------------------------------------------------------

def _plain(x: Any) -> Any:
    if isinstance(x, Fraction):
        return str(x)
    if isinstance(x, dict):
        return {k: _plain(v) for k, v in x.items()}
    if isinstance(x, (list, tuple)):
        return [_plain(v) for v in x]
    return x


def module_digest() -> str:
    root = _HERE.parent  # glm_universal/
    paths = [root / n for n in sorted(set(_SOURCES))]
    return integrity.tree_digest(paths, root)


def measure() -> Dict[str, object]:
    r = compute()
    r["source_digest"] = module_digest()
    return r


def write_measurements(path: Optional[Path] = None) -> Path:
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(_plain(measure()), indent=1, sort_keys=True,
                      ensure_ascii=False) + "\n"
    out.write_text(text, encoding="utf-8")
    global _cache
    _cache = None
    return out


def measurements(refresh: bool = False) -> Optional[Dict[str, object]]:
    global _cache
    if _cache is not None and not refresh:
        return _cache
    if not DATA_PATH.exists():
        return None
    try:
        _cache = json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        _cache = None
    return _cache


def state() -> Dict[str, object]:
    stored = measurements()
    live = module_digest()
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_digest": live, "stored_digest": None}
    stored_digest = stored.get("source_digest")
    return {"present": True, "fresh": stored_digest == live,
            "verdict": "current" if stored_digest == live else "stale",
            "live_digest": live, "stored_digest": stored_digest}


def current() -> Optional[Dict[str, object]]:
    if state()["fresh"]:
        return measurements()
    return None


def confidence_curve_report() -> Dict[str, object]:
    """If fresh: the stored measurement with ``available=True``.  Else: why
    not (absent or stale) and the command that re-takes it."""
    stored = current()
    if stored is not None:
        out = dict(stored)
        out["available"] = True
        return out
    verdict = state()["verdict"]
    return {
        "available": False,
        "verdict": verdict,
        "reason": (f"the stored measurement is {verdict}; re-take it with "
                   f"python3 -m glm_universal.tools confidence-curve --write"),
    }
