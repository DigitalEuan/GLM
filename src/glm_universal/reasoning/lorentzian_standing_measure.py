"""``glm_universal.reasoning.lorentzian_standing_measure`` -- source-standing
weights measured on the real physics and semantic evidence benchmarks.

*Created 30 December 2026 (T19: the first follow-up to ``lorentzian-rest``).*

What this measures
------------------
The rule modules ``lorentzian_majority``, ``lorentzian_plurality`` and
``lorentzian_evidence`` are unchanged.  This module feeds them the weights of
``source_standing`` on the real benchmark queries of
``lorentzian_evidence_study.physics`` and ``lorentzian_evidence_study.semantic``
(and the wider physics conditions of ``lorentzian_majority_study``).

The real benchmark examples come from written modules:
``data_objects/physics.py`` for the physics register and
``data_objects/semantic_lexicon.py`` for the semantic lexicon.  Every example
therefore has the written standing and weight 2, so the weighted rules scale
every cue by the same positive factor and their answers should equal the unit
weights exactly.  The measurement checks that equality query by query.

A declared mixed-standing control
---------------------------------
The real benchmark does not carry a provenance path for each example.  To see
the standing policy act on the same physics decoy queries, a separate control
declares the honest examples written (weight 2) and the decoy examples
supplied (weight 1).  This is a declared role control, not a claim about where
the benchmark decoys came from.  The semantic benchmark has no decoy examples,
so its standing measurement is uniform and equals its unit weights.

Exactness
---------
``Fraction``, ``int`` and strings only (D7).
"""

from __future__ import annotations

from fractions import Fraction
from itertools import combinations
from typing import Dict, List, Optional, Sequence, Tuple

from . import lorentzian_evidence as le
from . import lorentzian_evidence_study as les
from . import lorentzian_lift_study as lls
from . import lorentzian_majority as lm
from . import lorentzian_majority_study as lms
from . import lorentzian_plurality as lp
from . import source_standing as ss

__all__ = [
    "PHYSICS_SOURCE", "SEMANTIC_SOURCE", "PHYSICS_RULES", "SEMANTIC_RULES",
    "source_weight", "standing_weights", "mixed_role_weights",
    "physics_measure", "semantic_measure", "measure",
]

F = Fraction

#: The written modules that state the real benchmark examples.
PHYSICS_SOURCE: str = "data_objects/physics.py"
SEMANTIC_SOURCE: str = "data_objects/semantic_lexicon.py"

#: The rules measured on each benchmark.
PHYSICS_RULES: Tuple[str, ...] = ("guarded", "lorentz", "plurality", "majority")
SEMANTIC_RULES: Tuple[str, ...] = ("lorentz", "vote", "majority")


def source_weight(source: str) -> Fraction:
    """The standing weight of one benchmark source path."""
    return ss.weight_of(source)


def standing_weights(n: int, source: str = PHYSICS_SOURCE) -> List[Fraction]:
    """The standing weights of ``n`` examples from one written source."""
    return ss.weights_of([source] * n)


def mixed_role_weights(roles: Sequence[str]) -> List[Fraction]:
    """The declared role control: honest written (2), decoy supplied (1)."""
    out: List[Fraction] = []
    for role in roles:
        if role not in ("honest", "decoy"):
            raise ValueError("mixed role weights: role must be honest or decoy")
        out.append(ss.weight_of("written" if role == "honest" else "supplied"))
    return out


def _tally() -> Dict[str, int]:
    return {"right": 0, "wrong": 0, "refused": 0}


def _mark(t: Dict[str, int], answer, truth) -> None:
    if answer is None:
        t["refused"] += 1
    elif answer == truth:
        t["right"] += 1
    else:
        t["wrong"] += 1


def _mark_ok(t: Dict[str, int], ok: Optional[bool]) -> None:
    if ok is None:
        t["refused"] += 1
    elif ok:
        t["right"] += 1
    else:
        t["wrong"] += 1


def _physics_answers(targets: Sequence[Tuple[Fraction, ...]],
                     weights: Sequence[Fraction],
                     cls: Dict[Tuple[Fraction, ...], List[str]],
                     class_keys: Dict[str, Tuple[Fraction, ...]]
                     ) -> Dict[str, object]:
    """The four unchanged rules on one physics query with exact weights."""
    cues = [(t, F(w)) for t, w in zip(targets, weights)]
    D = le.dispersion(cues)
    guarded = targets[0] if D == 0 and targets[0] in cls else None
    res = le.decide(cues, class_keys)
    lv = class_keys[res["value"]] if res["value"] else None
    p = lp.plurality(targets, weights)
    pv = p["value"] if p["status"] == "plurality" and p["value"] in cls else None
    m = lm.majority(targets, weights)
    mv = m["value"] if m["status"] == "majority" and m["value"] in cls else None
    return {"guarded": guarded, "lorentz": lv, "plurality": pv, "majority": mv}


def physics_measure(queries: Optional[int] = None,
                    conditions: Optional[Sequence[str]] = None
                    ) -> Dict[str, object]:
    """Measure unit, standing and mixed-role weights on the physics benchmark.

    The query sequence is the existing one: ``lorentzian_majority_study``'s
    nine conditions, its ``_examples`` generator, seed and calls.  ``queries``
    and ``conditions`` are test-only reductions; the full measurement uses
    the defaults.
    """
    vec, cls = le.physics_classes()
    names = sorted(vec)
    rels = les._relations(vec)
    pools = {d: les._pairs_for(d, vec, names) for d in rels}
    rels = [d for d in rels if len(pools[d]) >= 4]
    class_keys = {"|".join(map(str, e)): e for e in cls}
    n = les.PHYS_QUERIES if queries is None else int(queries)
    wanted = (list(les.PHYS_CONDITIONS) if conditions is None
              else list(conditions))
    out: Dict[str, object] = {"relations": len(rels), "queries": n,
                              "standing_weight": source_weight(PHYSICS_SOURCE),
                              "conditions": {}}
    for cond in wanted:
        shape = lms.CONDITIONS[cond]
        rng = lls.ExactRng(f"{lms.SEED}:physics:{cond}")
        tallies = {
            mode: {r: _tally() for r in PHYSICS_RULES}
            for mode in ("unit", "standing", "mixed")
        }
        present = absent = 0
        for _ in range(n):
            d = rels[rng.randrange(len(rels))]
            c = names[rng.randrange(len(names))]
            ex, _dc = lms._examples(rng, shape, d, c, rels, pools)
            truth = tuple(x + y for x, y in zip(vec[c], d))
            in_reg = truth in cls
            present += in_reg
            absent += not in_reg
            key = truth if in_reg else None
            targets = [x for x, _ in le.target_cues(
                [(vec[a], vec[b]) for a, b in ex], vec[c])]
            roles = ["honest" if t == truth else "decoy" for t in targets]
            modes = {
                "unit": [F(1)] * len(targets),
                "standing": standing_weights(len(targets), PHYSICS_SOURCE),
                "mixed": mixed_role_weights(roles),
            }
            for mode, weights in modes.items():
                answers = _physics_answers(targets, weights, cls, class_keys)
                for rule in PHYSICS_RULES:
                    _mark(tallies[mode][rule], answers[rule], key)
        row: Dict[str, object] = {
            "shape": list(shape), "present": present, "absent": absent,
            "modes": tallies,
            "standing_equals_unit": {
                r: tallies["standing"][r] == tallies["unit"][r]
                for r in PHYSICS_RULES},
            "mixed_changed_from_unit": {
                r: tallies["mixed"][r] != tallies["unit"][r]
                for r in PHYSICS_RULES},
        }
        out["conditions"][cond] = row
    return out


def _semantic_sources():
    from ..data_objects import semantic_lexicon as sl
    concepts = sl.SEMANTIC_SAMPLE_CONCEPTS
    prim = sl.SEMANTIC_PRIMITIVE_NAMES
    vec = {c.subject: tuple(F(c.primitives.get(p, sl.DEFAULT_PRIMITIVE))
                            for p in prim) for c in concepts}
    names = sorted(vec)
    rels: Dict[str, set] = {}
    for c in concepts:
        for p, o in c.relations:
            if o in vec and o != c.subject:
                rels.setdefault(p, set()).add((c.subject, o))
    rels = {r: sorted(v) for r, v in rels.items() if len(v) >= 5}
    return vec, names, rels


def semantic_measure(limit: Optional[int] = None,
                     weights_mode: str = "standing"
                     ) -> Dict[str, object]:
    """Measure standing weights on the existing semantic benchmark.

    The relations, lexicon coordinates, example sets, seed and cap are
    ``lorentzian_evidence_study.semantic``'s own.  ``limit`` is a test-only
    cap on the number of queries; the full measurement uses all of them.
    """
    if weights_mode not in ("standing", "unit"):
        raise ValueError("semantic measure: weights_mode is standing or unit")
    vec, names, rels = _semantic_sources()
    w = source_weight(SEMANTIC_SOURCE) if weights_mode == "standing" else F(1)
    by_k = {k: {**{r: _tally() for r in SEMANTIC_RULES}, "queries": 0}
            for k in (1, 2, 3)}
    conf: List[Tuple[Fraction, bool]] = []
    done = 0
    for r in sorted(rels):
        pairs = rels[r]
        truth: Dict[str, set] = {}
        for a, b in pairs:
            truth.setdefault(a, set()).add(b)
        for c in sorted(truth):
            others = [(a, b) for a, b in pairs if a != c and b != c]
            cand = {name: vec[name] for name in names if name != c}
            ones: Dict[Tuple[Fraction, ...], Optional[str]] = {}
            for k in (1, 2, 3):
                rng = lls.ExactRng(f"{les.SEED}:semantic:{r}:{c}:{k}")
                sets = list(combinations(others, k))
                if len(sets) > les.SEM_CAP:
                    sets = rng.sample(sets, les.SEM_CAP)
                for ex in sets:
                    if limit is not None and done >= limit:
                        return _semantic_finish(
                            by_k, conf, done, weights_mode=weights_mode,
                            weight=w, relations=len(rels))
                    done += 1
                    by_k[k]["queries"] += 1
                    targets = [x for x, _ in le.target_cues(
                        [(vec[a], vec[b]) for a, b in ex], vec[c])]
                    res = le.decide([(t, w) for t in targets], cand)
                    v = res["value"]
                    ok = v in truth[c] if v is not None else None
                    _mark_ok(by_k[k]["lorentz"], ok)
                    if v is not None and k > 1:
                        conf.append((res["dispersion"], bool(ok)))
                    votes: List[str] = []
                    for t in targets:
                        if t not in ones:
                            ones[t] = le.decide([(t, w)], cand)["value"]
                        one = ones[t]
                        if one is not None:
                            votes.append(one)
                    p = lp.plurality(votes, [w] * len(votes))
                    vv = p["value"] if p["status"] == "plurality" else None
                    _mark_ok(by_k[k]["vote"],
                             vv in truth[c] if vv is not None else None)
                    maj = lm.majority(votes, [w] * len(votes))
                    mv = maj["value"] if maj["status"] == "majority" else None
                    _mark_ok(by_k[k]["majority"],
                             mv in truth[c] if mv is not None else None)
    result = _semantic_finish(by_k, conf, done, weights_mode=weights_mode,
                              weight=w, relations=len(rels))
    if limit is None and weights_mode == "standing":
        result["matches_stored"] = _stored_compare(result)
    return result


def _stored_compare(result: Dict[str, object]) -> Optional[Dict[str, bool]]:
    """Compare the weighted figures with the current stored unit benchmark."""
    stored = les.measurements()
    if not stored or not isinstance(stored.get("semantic"), dict):
        return None
    sem = stored["semantic"]
    by_k = result["by_k"]
    checks: Dict[str, bool] = {}
    for k in (1, 2, 3):
        old = sem["by_k"][str(k)]
        for rule in ("lorentz", "vote"):
            checks[f"k{k}_{rule}"] = by_k[k][rule] == old[rule]
        checks[f"k{k}_queries"] = by_k[k]["queries"] == old["queries"]
    checks["answers_k23"] = result["answers_k23"] == sem["answers_k23"]
    checks["precision_all"] = str(result["precision_all"]) == sem["precision_all"]
    checks["precision_low_dispersion_half"] = (
        str(result["precision_low_dispersion_half"])
        == sem["precision_low_dispersion_half"])
    checks["median_dispersion_doubled"] = (
        result["median_dispersion"] == 2 * F(sem["median_dispersion"]))
    return checks


def _semantic_finish(by_k: Dict[int, Dict[str, object]],
                     conf: List[Tuple[Fraction, bool]], done: int,
                     weights_mode: str = "standing", weight: Fraction = F(2),
                     relations: Optional[int] = None) -> Dict[str, object]:
    conf.sort(key=lambda t: t[0])
    half = conf[: (len(conf) + 1) // 2]

    def prec(xs):
        return (F(sum(ok for _, ok in xs), len(xs)) if xs else F(0))

    out: Dict[str, object] = {
        "weights_mode": weights_mode,
        "standing_weight": weight,
        "relations": relations,
        "queries": done,
        "by_k": by_k,
        "answers_k23": len(conf),
        "precision_all": prec(conf),
        "precision_low_dispersion_half": prec(half),
        "median_dispersion": conf[len(conf) // 2][0] if conf else None,
    }
    return out


def measure(queries: Optional[int] = None,
            semantic_limit: Optional[int] = None
            ) -> Dict[str, object]:
    """The two real-benchmark measurements together."""
    phy = physics_measure(queries=queries)
    sem = semantic_measure(limit=semantic_limit)
    return {
        "physics": phy,
        "semantic": sem,
        "physics_source_weight": source_weight(PHYSICS_SOURCE),
        "semantic_source_weight": source_weight(SEMANTIC_SOURCE),
        "all_standing_equal_unit": (
            all(all(row["standing_equals_unit"].values())
                for row in phy["conditions"].values())),
    }
