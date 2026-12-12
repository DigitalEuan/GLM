"""``glm_universal.knowledge.contact_basin`` -- contact weighted by the basin.

Where this comes from
---------------------
[`FRICTION_FOUR_STUDY.md`](../../../studies/FRICTION_FOUR_STUDY.md) §8 declares
the next reading of the fourth friction line, before this module existed (D13):
the contact score of ``friction.contact_predict`` weighted by the basin of
``friction_four.census``, and the anchor of ``thermo_friction`` read for
steadiness on the same frozen sample.

What it measures
----------------
``weighted_choice``
    The contact choice of ``friction.contact_predict`` -- over the deciding
    row's 32 tallest, the unique maximum of ``R(c)·(1 + A(c))`` -- with the
    score multiplied by ``N - basin(c)``, where ``N`` is the number of prompts
    in the sample and ``basin(c)`` the number of distinct prompts that take
    ``c`` first.  A token every prompt takes scores zero.  With ``weighted``
    false the multiplier is one, which is the plain contact reading, so the
    weight is the only difference between the two readings.
``steadiness``
    The anchor reader and the fixed quarter margin of ``friction`` read over
    the same 64 sentences of the address sample, counting how often each
    changes its reading (``friction.reading_stats``).

The four marks
--------------
G1  the weighted reading answers wherever the plain one does -- no new
    refusals among the 64 prompts;
G2  the weight moves at least one first choice and the first token is right at
    least as often as the plain contact reading's;
G3  the anchor changes its reading no more often than the fixed quarter margin
    does on the 64 prompts;
G4  two builds of the sample agree, two readings agree, and the take carries
    the corpus digest -- measured by :func:`read`, which is the only place a
    run is compared with another run.

The corpus the reading lands on
-------------------------------
Pinned the way the fourth friction line is pinned (its §5): a take stores the
digest of the corpus it read beside the sample's own digest, :func:`state`
names the corpus ``current`` or ``stale``, and :func:`measure` returns the
stored take while the corpus matches it.

Exact throughout (D7): every count is an ``int`` and no score is a float.

*Created 12 December 2026 (Phase 225: the reading of `FRICTION_FOUR_STUDY.md`
§8 taken, marks written before this module existed).*
"""

from __future__ import annotations

import json
import pathlib
from typing import Any, Dict, List, Optional, Sequence, Tuple

from . import friction as fr
from . import friction_four as f4
from . import model as mdl
from . import thermo_friction as tf

__all__ = [
    "MARKS", "DATA_PATH", "weighted_choice", "steadiness", "compute", "read",
    "measure", "take", "measurements", "state",
]

_HERE = pathlib.Path(__file__).resolve().parent
DATA_PATH = _HERE / "_data" / "contact_basin.json"

#: The four declared marks of §8.
MARKS: Tuple[str, ...] = ("G1", "G2", "G3", "G4")


# ---------------------------------------------------------------------------
# 1.  The contact choice, weighted by the basin
# ---------------------------------------------------------------------------

def weighted_choice(model: Any, history: Sequence[str], basin: Dict[str, int],
                    total: int, weighted: bool = True) -> Optional[str]:
    """The contact choice, each candidate's score times ``total - basin(c)``.

    A candidate nobody takes first keeps its whole score; a candidate every
    prompt takes scores zero.  A tie is a refusal, as the plain contact
    predictor's is.  ``weighted=False`` sets the weight to one, which is the
    plain contact reading exactly.
    """
    candidates = fr.tallest(model, history)
    if not candidates:
        return None
    words = fr.content_words(history)
    scored: List[Tuple[int, str]] = []
    for token, count in candidates:
        score = fr.contact_score(count, len(fr.touches(model, token, words)))
        if weighted:
            score *= total - basin.get(token, 0)
        scored.append((score, token))
    return fr._unique_max(scored)


# ---------------------------------------------------------------------------
# 2.  The anchor's steadiness on the same sample
# ---------------------------------------------------------------------------

def steadiness(knowledge: Any = None) -> Dict[str, int]:
    """The anchor reader and the fixed quarter margin over the address sample.

    ``changes`` is the number of times a reader's reading changed across a
    sentence's steps, summed over the sentences that have a step at all.
    """
    knowledge = mdl.load() if knowledge is None else knowledge
    evidence = fr.FolderEvidence(knowledge, "directory")
    held = f4.address_sample(knowledge)
    changes = {"anchor": 0, "quarter": 0}
    read = hot = 0
    for sentence in held:
        got = tf.anchor_readers(evidence, sentence)
        if not got["steps"]:
            continue
        read += 1
        hot += 1 if got["hot_steps"] else 0
        changes["anchor"] += fr.reading_stats(got["readings"]["anchor"],
                                              got["truth"])["switches"]
        changes["quarter"] += fr.reading_stats(got["readings"]["stick 1/4"],
                                               got["truth"])["switches"]
    return {"read": read, "hot": hot, "anchor": changes["anchor"],
            "quarter": changes["quarter"]}


# ---------------------------------------------------------------------------
# 3.  The reading, and the three marks one run decides
# ---------------------------------------------------------------------------

def compute(knowledge: Any = None, size: int = f4.SAMPLE) -> Dict[str, Any]:
    """The two readings on the same 64 prompts, and G1, G2 and G3.

    G4 (two builds agree, two readings agree, the take carries the corpus
    digest) is not read here: one run cannot compare itself with another, so
    it is measured by :func:`read` and by nothing else.
    """
    knowledge = mdl.load() if knowledge is None else knowledge
    model, rows = f4._prompt_rows(knowledge, size)
    basin = dict(f4.census(rows)["counts"])
    total = len(rows)
    plain = [fr.contact_predict(model, row["prompt"]) for row in rows]
    weighted = [weighted_choice(model, row["prompt"], basin, total)
                for row in rows]
    moved = sum(1 for a, b in zip(plain, weighted) if a != b)
    degraded = sum(1 for a, b in zip(plain, weighted)
                   if a is not None and b is None)
    plain_right = sum(1 for i, row in enumerate(rows)
                      if plain[i] == row["truth"])
    weighted_right = sum(1 for i, row in enumerate(rows)
                         if weighted[i] == row["truth"])
    steady = steadiness(knowledge)
    marks = {
        "G1": degraded == 0,
        "G2": moved > 0 and weighted_right >= plain_right,
        "G3": (steady["read"] > 0 and
               steady["anchor"] <= steady["quarter"]),
    }
    return {"rows": rows, "moved": moved, "new_refusals": degraded,
            "plain_right": plain_right, "weighted_right": weighted_right,
            "plain_answered": sum(1 for c in plain if c is not None),
            "weighted_answered": sum(1 for c in weighted if c is not None),
            "steady": steady, "marks": marks, "prompts": total,
            "sample": [row["text"] for row in rows],
            "choices": [(row["text"], plain[i], weighted[i])
                        for i, row in enumerate(rows)]}


def read(knowledge: Any = None, size: int = f4.SAMPLE) -> Dict[str, Any]:
    """The whole reading, taken twice, so G4 is measured."""
    knowledge = mdl.load() if knowledge is None else knowledge
    first = compute(knowledge, size)
    again = compute(knowledge, size)
    marks = dict(first["marks"])
    marks["G4"] = (first["sample"] == again["sample"] and
                   first["choices"] == again["choices"] and
                   first["moved"] == again["moved"] and
                   first["prompts"] == len(first["sample"]) and
                   len(f4._sample_digest(first["sample"])) == 64)
    return {"prompts": first["prompts"], "moved": first["moved"],
            "new_refusals": first["new_refusals"],
            "plain_right": first["plain_right"],
            "weighted_right": first["weighted_right"],
            "plain_answered": first["plain_answered"],
            "weighted_answered": first["weighted_answered"],
            "steady": first["steady"], "marks": marks,
            "holds": all(marks.values()),
            "sample_digest": f4._sample_digest(first["sample"]),
            "corpus_digest": f4.corpus_digest(knowledge)}


# ---------------------------------------------------------------------------
# 4.  The take of record, pinned to the corpus it was taken on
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
    live = f4.corpus_digest(knowledge)
    if stored is None:
        return {"present": False, "fresh": False, "verdict": "absent",
                "live_corpus": live, "stored_corpus": None}
    stored_corpus = stored.get("corpus_digest")
    return {"present": True, "fresh": stored_corpus == live,
            "verdict": "current" if stored_corpus == live else "stale",
            "live_corpus": live, "stored_corpus": stored_corpus}


def measure(knowledge: Any = None) -> Dict[str, Any]:
    """The reading of record: the stored take while the corpus matches it."""
    condition = state(knowledge)
    if condition["fresh"]:
        out = dict(measurements() or {})
        out["source"] = "stored"
    else:
        out = read(knowledge)
        out["source"] = "live"
    out["corpus"] = condition["verdict"]
    return out
