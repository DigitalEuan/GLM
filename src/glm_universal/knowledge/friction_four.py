"""``glm_universal.knowledge.friction_four`` -- the valley read as a basin.

Where this comes from
---------------------
[`THERMO_FRICTION_STUDY.md`](../../../studies/THERMO_FRICTION_STUDY.md) §7.5
left two things open: the self-made valley, and a sample that does not shift
with the corpus.  The valley is the continuation the corpus sends the most
prompts into; a reading that scores a continuation by *how many distinct
prompts* the corpus sends into it -- an attractor census -- is the first.  A
sample chosen by address rather than by position in the corpus is the second.

What it measures
----------------
``address_sample``
    The held-out sample of `friction`, thinned to 64 sentences by address: the
    sentences whose own text has the 64 smallest SHA-256 digests.
``census``
    For every sentence in the sample, the first token the corpus predicts from
    its three-token prompt, and the count of distinct prompts that take each
    token.  The *basin* is the token with the most distinct prompts.
``discounted reading``
    The same choice, with each candidate's count weighted by
    ``(N - basin)``, where ``N`` is the number of prompts in the sample and
    ``basin`` is the number of prompts that take that candidate first.  A token
    everyone takes is worth nothing.  Exact integers throughout (D7).

The corpus the reading lands on
-------------------------------
The corpus model is the whole corpus, and the studies are part of it, so a
reading taken while a study is being written moves under the writer's hand.
This module pins the reading to the corpus it was taken on: a take stores the
corpus digest beside the figures, and :func:`state` reports whether the corpus
still matches.  A corpus that moved is named -- ``stale`` -- instead of
silently changing the numbers in a document that quotes them.

*Created 12 December 2026 (the work register's fourth friction line, marks of
`studies/FRICTION_FOUR_STUDY.md` §3 written before this module existed).*
*Last altered 12 December 2026 (Phase 224: the take is pinned to the corpus
digest, the F4 and F5 marks are measured by :func:`read` and no longer set in
:func:`compute`, and the empty ``report`` alias is gone).*
"""

from __future__ import annotations

import json
import pathlib
from collections import Counter
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from . import friction as fr
from . import model as mdl

__all__ = [
    "SAMPLE", "PROMPT", "BAR_PERCENT", "MARKS", "DATA_PATH",
    "address_sample", "census", "discounted_choice", "compute", "read",
    "measure", "take", "measurements", "state",
]

_HERE = pathlib.Path(__file__).resolve().parent
DATA_PATH = _HERE / "_data" / "friction_four.json"

#: The address sample: this many held-out sentences, chosen by digest.
SAMPLE = 64
#: The prompt: the sentence's first this-many tokens (``friction.PROMPT``).
PROMPT = fr.PROMPT
#: The bar of mark F2: the basin takes at least this share of the prompts.
BAR_PERCENT = 10
#: The five declared marks.
MARKS: Tuple[str, ...] = ("F1", "F2", "F3", "F4", "F5")
#: Corpus documents left out of the pin: the stored takes themselves, so that
#: writing a take does not move the corpus the take is pinned to.
SKIP: Tuple[str, ...] = ("knowledge/_data/", "_knowledge_cache/")


# ---------------------------------------------------------------------------
# 1.  The sample, frozen by address
# ---------------------------------------------------------------------------

def _address(sentence: Any) -> str:
    """A sentence's address: the digest of its own words, and nothing else."""
    return integrity.sha256_hex(" ".join(sentence.tokens).encode("utf-8"))


def address_sample(knowledge: Any = None, size: int = SAMPLE) -> List[Any]:
    """The first ``size`` held-out sentences by address (digest of the words).

    The order is the address order, so two builds over the same corpus give
    the same list, sentence for sentence, and a corpus that grows elsewhere
    does not change which sentences are in the sample.
    """
    held = fr.sample(knowledge)
    return sorted(held, key=_address)[:size]


# ---------------------------------------------------------------------------
# 2.  The attractor census
# ---------------------------------------------------------------------------

def _prompt_rows(knowledge: Any = None, size: int = SAMPLE
                 ) -> Tuple[Any, List[Dict[str, Any]]]:
    """The model with the address sample held out, and one row per sentence."""
    held = address_sample(knowledge, size)
    model = fr.hold_out_model(knowledge, held)
    rows: List[Dict[str, Any]] = []
    for sentence in held:
        prompt = list(sentence.tokens[:PROMPT])
        truth = list(sentence.tokens[PROMPT:])
        if not prompt or not truth:
            continue
        top = fr.tallest(model, prompt, 1)
        rows.append({"prompt": prompt, "text": " ".join(prompt),
                     "choice": top[0][0] if top else None,
                     "truth": truth[0]})
    return model, rows


def census(rows: Sequence[Dict[str, Any]]) -> Dict[str, Any]:
    """The distinct prompts that take each first token, most first."""
    counts = Counter(row["choice"] for row in rows if row["choice"] is not None)
    ordered = sorted(counts.items(), key=lambda pair: (-pair[1], pair[0]))
    return {"counts": ordered,
            "basin": ordered[0][0] if ordered else None,
            "basin_count": ordered[0][1] if ordered else 0,
            "answered": sum(counts.values()),
            "refused": len(rows) - sum(counts.values())}


# ---------------------------------------------------------------------------
# 3.  The discounted reading
# ---------------------------------------------------------------------------

def discounted_choice(model: Any, history: Sequence[str],
                      basin: Dict[str, int], total: int) -> Optional[str]:
    """The tallest continuation, with each candidate discounted by its basin.

    A candidate's score is ``count * (total - basin_count)``; a token every
    prompt takes scores zero.  A tie is a refusal, as the patch predictor's is.
    """
    top = fr.tallest(model, history, fr.TOUCH)
    if not top:
        return None
    scored = [(count * (total - basin.get(token, 0)), token)
              for token, count in top]
    best = max(score for score, _token in scored)
    leaders = [token for score, token in scored if score == best]
    return leaders[0] if len(leaders) == 1 else None


# ---------------------------------------------------------------------------
# 4.  The reading, and the marks it measures
# ---------------------------------------------------------------------------

def compute(knowledge: Any = None, size: int = SAMPLE) -> Dict[str, Any]:
    """The census, the two readings, and the three marks one run decides.

    F1, F2 and F3 are read here.  F4 (two builds of the sample agree) and F5
    (two reads agree) are not: one run cannot compare itself with another, so
    they are measured by :func:`read` and by nothing else.
    """
    model, rows = _prompt_rows(knowledge, size)
    cen = census(rows)
    basin, total = dict(cen["counts"]), len(rows)
    first = [row["choice"] for row in rows]
    second = [discounted_choice(model, row["prompt"], basin, total)
              for row in rows]
    moved = sum(1 for a, b in zip(first, second) if a != b)
    plain_right = sum(1 for row in rows if row["choice"] == row["truth"])
    discounted_right = sum(1 for i, row in enumerate(rows)
                           if second[i] == row["truth"])
    marks = {
        "F1": (bool(rows) and
               cen["answered"] + cen["refused"] == len(rows) and
               sum(1 for row in rows if row["choice"] is not None)
               == cen["answered"]),
        "F2": (cen["basin"] is not None and
               sum(1 for _t, c in cen["counts"] if c == cen["basin_count"]) == 1
               and cen["basin_count"] * 100 >= total * BAR_PERCENT),
        "F3": moved > 0 and discounted_right >= plain_right,
    }
    return {"rows": rows, "census": cen, "moved": moved, "marks": marks,
            "plain_right": plain_right, "discounted_right": discounted_right,
            "basin": cen["basin"], "basin_count": cen["basin_count"],
            "prompts": len(rows)}


def read(knowledge: Any = None, size: int = SAMPLE) -> Dict[str, Any]:
    """The whole reading, taken twice, so F4 and F5 are measured.

    F4 compares two builds of the sample; F5 compares two whole readings.
    """
    first = compute(knowledge, size)
    again = compute(knowledge, size)
    sample = [row["text"] for row in first["rows"]]
    sample_again = [row["text"] for row in again["rows"]]
    choices = [(row["text"], row["choice"]) for row in first["rows"]]
    choices_again = [(row["text"], row["choice"]) for row in again["rows"]]
    counts = tuple(first["census"]["counts"])
    marks = dict(first["marks"])
    marks["F4"] = sample == sample_again and len(sample) == first["prompts"]
    marks["F5"] = (choices == choices_again and
                   counts == tuple(again["census"]["counts"]) and
                   first["moved"] == again["moved"])
    knowledge = mdl.load() if knowledge is None else knowledge
    return {"prompts": first["prompts"], "basin": first["basin"],
            "basin_count": first["basin_count"], "moved": first["moved"],
            "plain_right": first["plain_right"],
            "discounted_right": first["discounted_right"],
            "refused": first["census"]["refused"],
            "marks": marks, "holds": all(marks.values()),
            "counts": first["census"]["counts"][:5],
            "sample_digest": _sample_digest(sample),
            "corpus_digest": corpus_digest(knowledge)}


def _sample_digest(sample: Sequence[str]) -> str:
    """One digest over the sample's own words, in address order."""
    return integrity.sha256_hex("\n".join(sample).encode("utf-8"))


def corpus_digest(knowledge: Any) -> str:
    """The corpus the reading lands on: every document, by path and digest.

    The stored takes are left out, so a take does not pin itself to a corpus
    that its own bytes move.
    """
    pairs = sorted((doc.path, doc.digest) for doc in knowledge.documents
                   if not any(skip in doc.path for skip in SKIP))
    text = "\n".join(f"{path}\0{digest}" for path, digest in pairs)
    return integrity.sha256_hex(text.encode("utf-8"))


# ---------------------------------------------------------------------------
# 5.  The take of record, pinned to the corpus it was taken on
# ---------------------------------------------------------------------------

def _plain(value: Any) -> Any:
    if isinstance(value, dict):
        return {str(k): _plain(v) for k, v in value.items()}
    if isinstance(value, (list, tuple)):
        return [_plain(v) for v in value]
    return value


def take(path: Optional[pathlib.Path] = None) -> pathlib.Path:
    """Read the census and store it with the digest of the corpus it read."""
    out = path if path is not None else DATA_PATH
    out.parent.mkdir(parents=True, exist_ok=True)
    reading = read()
    text = json.dumps(_plain(reading), indent=1, sort_keys=True,
                      ensure_ascii=False) + "\n"
    out.write_text(text, encoding="utf-8")
    return out


def measurements() -> Optional[Dict[str, Any]]:
    """The stored take, or ``None`` when nothing is stored."""
    if not DATA_PATH.exists():
        return None
    try:
        return json.loads(DATA_PATH.read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def state(knowledge: Any = None) -> Dict[str, Any]:
    """Whether the corpus still matches the corpus the take was read on."""
    knowledge = mdl.load() if knowledge is None else knowledge
    stored = measurements()
    live = corpus_digest(knowledge)
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_corpus": live, "stored_corpus": None}
    stored_corpus = stored.get("corpus_digest")
    return {"present": True, "fresh": stored_corpus == live,
            "verdict": "current" if stored_corpus == live else "stale",
            "live_corpus": live, "stored_corpus": stored_corpus}


def measure(knowledge: Any = None) -> Dict[str, Any]:
    """The reading of record.

    The stored take while the corpus still matches it -- the figures a study
    quotes, and the digest they were taken on -- and a live reading otherwise,
    with ``source`` and ``corpus`` saying which was returned.
    """
    condition = state(knowledge)
    if condition["fresh"]:
        out = dict(measurements() or {})
        out["source"] = "stored"
    else:
        out = read(knowledge)
        out["source"] = "live"
    out["corpus"] = condition["verdict"]
    return out
