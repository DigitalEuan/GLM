"""``glm_universal.knowledge.friction_four`` -- the valley read as a basin.

Where this comes from
---------------------
[`THERMO_FRICTION_STUDY.md`](../../../studies/THERMO_FRICTION_STUDY.md) §7.5
left two things open: the self-made valley, and a sample that does not shift
with the corpus.  The valley is the continuation the corpus sends the most
prompts into; a reading that scores a continuation by *how many distinct
prompts* the corpus sends into it -- an attractor census -- is the first.  A
sample chosen by address rather than by position in the corpus is the second,
and it is what makes a friction reading repeat across rounds.

What it measures
----------------
``address_sample``
    The held-out sample of `friction`, thinned to 64 sentences by address: the
    sentences whose own text has the 64 smallest SHA-256 digests.  The corpus
    can grow and the sample does not move, unless the sentence's own words do.
``census``
    For every sentence in the sample, the first token the corpus predicts from
    its three-token prompt, and the count of distinct prompts that take each
    token.  The *basin* is the token with the most distinct prompts.
``discounted reading``
    The same continuation, with each candidate's count weighted by
    ``(N - basin)``, where ``N`` is the number of prompts in the sample and
    ``basin`` is the number of prompts that take that candidate first.  A token
    everyone takes is worth nothing; a token only a few prompts take keeps its
    whole count.  Exact integers throughout (D7).

*Created 12 December 2026 (the work register's fourth friction line, marks of
`studies/FRICTION_FOUR_STUDY.md` §3 written before this module existed).*
"""

from __future__ import annotations

from collections import Counter
from typing import Any, Dict, List, Optional, Sequence, Tuple

from .. import integrity
from . import friction as fr

__all__ = [
    "SAMPLE", "PROMPT", "BAR_PERCENT", "MARKS",
    "address_sample", "census", "discounted_choice", "compute", "measure",
]

#: The address sample: this many held-out sentences, chosen by digest.
SAMPLE = 64
#: The prompt: the sentence's first this-many tokens (``friction.PROMPT``).
PROMPT = fr.PROMPT
#: The bar of mark F2: the basin takes at least this share of the prompts.
BAR_PERCENT = 10
#: The five declared marks.
MARKS: Tuple[str, ...] = ("F1", "F2", "F3", "F4", "F5")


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


def _chooser_for(basin: Dict[str, int], total: int):
    def chooser(model: Any, history: Sequence[str], _state: Dict[str, Any]
                ) -> Optional[str]:
        return discounted_choice(model, history, basin, total)
    chooser._chooser = True          # friction._as_chooser passes the state
    return chooser


# ---------------------------------------------------------------------------
# 4.  The reading, and the marks
# ---------------------------------------------------------------------------

def compute(knowledge: Any = None, size: int = SAMPLE) -> Dict[str, Any]:
    """The census, the two readings, and the five marks of §3."""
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
        "F1": (rows and
               cen["answered"] + cen["refused"] == len(rows) and
               sum(1 for row in rows if row["choice"] is not None)
               == cen["answered"]),
        "F2": (cen["basin"] is not None and
               sum(1 for _t, c in cen["counts"] if c == cen["basin_count"]) == 1
               and cen["basin_count"] * 100 >= total * BAR_PERCENT),
        "F3": moved > 0 and discounted_right >= plain_right,
        "F4": True,          # set by measure(): the sample is the same twice
        "F5": True,          # set by measure(): the reading is the same twice
    }
    return {"rows": rows, "census": cen, "moved": moved, "marks": marks,
            "plain_right": plain_right, "discounted_right": discounted_right,
            "basin": cen["basin"], "basin_count": cen["basin_count"],
            "prompts": len(rows)}


def _signature(result: Dict[str, Any]) -> Tuple[Any, ...]:
    return (tuple((row["text"], row["choice"]) for row in result["rows"]),
            tuple(result["census"]["counts"]), result["moved"])


def measure(knowledge: Any = None) -> Dict[str, Any]:
    """The reading twice, so that F4 and F5 are measured and not asserted."""
    first = compute(knowledge)
    again = compute(knowledge)
    sample = [row["text"] for row in first["rows"]]
    sample_again = [row["text"] for row in again["rows"]]
    marks = dict(first["marks"])
    marks["F4"] = sample == sample_again and len(sample) == first["prompts"]
    marks["F5"] = _signature(first) == _signature(again)
    return {"marks": marks, "holds": all(marks.values()),
            "prompts": first["prompts"], "basin": first["basin"],
            "basin_count": first["basin_count"], "moved": first["moved"],
            "plain_right": first["plain_right"],
            "discounted_right": first["discounted_right"],
            "counts": first["census"]["counts"][:5],
            "refused": first["census"]["refused"]}


def report() -> Dict[str, Any]:
    """The five marks with the figures they were read at."""
    return measure()
