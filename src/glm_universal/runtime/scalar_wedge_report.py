"""Report and comparison for the scalar plus sparse cyclic wedge wheel.

This module measures exactly what ``studies/SCALAR_WEDGE_STUDY.md`` declares
before the wheel existed: checks A1-A7, the controls, and the 35 analogy items
for nearest, scalar-only, wheel and chance.  It is cold: no answering path
calls it and it is not imported by the reasoning package.

*Created 31 December 2026 (Phase 555: implementation of SCALAR_WEDGE_STUDY).*
"""

from __future__ import annotations

from fractions import Fraction
from functools import lru_cache
from pathlib import Path
from typing import Dict, Iterator, List, Optional, Sequence, Tuple

from ..benchmarks import suites as _suites
from ..data_objects import physics as _do_physics
from ..reasoning import analogy as _an
from ..reasoning import exactness as _exactness
from ..reasoning import metric as _metric
from ..sandbox import aggregation_bench as _bench
from ..wheels import scalar_wedge as _sw
from .session import DEFAULT_SUBSPACE, GeometricSession

__all__ = [
    "DOMAINS", "SELECTORS", "DECLARED_GAIN_BAR", "DECLARED_TIE_BAR",
    "FULL_PAIR_COUNT", "checks_report", "comparison_report",
    "controls_report", "wheel_shape_report", "marks", "scalar_wedge_report",
]

DOMAINS: Tuple[Tuple[str, Tuple[Tuple[str, str, str, str], ...], str], ...] = (
    ("chemistry", _suites.CHEMISTRY_ANALOGIES, "name"),
    ("lexicon", _suites.SEMANTIC_ANALOGIES, "name"),
    ("physics", _suites.PHYSICS_ANALOGIES, "dimension"),
)

SELECTORS: Tuple[str, ...] = ("nearest", "scalar_only", "wheel", "chance")

#: The declared comparison bars.
DECLARED_GAIN_BAR = 27
DECLARED_TIE_BAR = 26

#: The full number of unordered coordinate pairs, for the sparse comparison.
FULL_PAIR_COUNT: int = _sw.DIM * (_sw.DIM - 1) // 2

Vector = Tuple[Fraction, ...]


def _is_exact(value: object) -> bool:
    return isinstance(value, (int, Fraction)) and not isinstance(value, bool)


def _standard_basis() -> Tuple[Vector, ...]:
    out: List[Vector] = []
    for i in range(_sw.DIM):
        vec = [Fraction(0)] * _sw.DIM
        vec[i] = Fraction(1)
        out.append(tuple(vec))
    return tuple(out)


def _combination(terms: Sequence[Tuple[int, Fraction]]) -> Vector:
    vec = [Fraction(0)] * _sw.DIM
    for index, coefficient in terms:
        vec[index] += coefficient
    return tuple(vec)


def _declared_combinations() -> Tuple[Vector, ...]:
    """Four declared rational linear combinations of standard basis vectors."""
    return (
        _combination(((0, Fraction(1)), (1, Fraction(2)),
                      (7, Fraction(-1)), (23, Fraction(1, 2)))),
        _combination(((2, Fraction(2)), (8, Fraction(-1)),
                      (13, Fraction(3, 2)))),
        _combination(((3, Fraction(1, 3)), (5, Fraction(1)),
                      (19, Fraction(-2)))),
        _combination(((4, Fraction(1)), (9, Fraction(5, 2)),
                      (17, Fraction(-1)))),
    )


def _rotate(vector: Sequence[Fraction], shift: int) -> Vector:
    r = shift % _sw.DIM
    return tuple(vector[(i - r) % _sw.DIM] for i in range(_sw.DIM))


def _add(u: Sequence[Fraction], v: Sequence[Fraction]) -> Vector:
    return tuple(a + b for a, b in zip(u, v))


def _scale(alpha: Fraction, u: Sequence[Fraction]) -> Vector:
    return tuple(alpha * a for a in u)


@lru_cache(maxsize=1)
def _physics_exps() -> Dict[str, Tuple[Fraction, ...]]:
    return {q.name: q.exps_ext10 for q in _do_physics.load_physics_register()}


@lru_cache(maxsize=1)
def _suite_items() -> Tuple[Dict[str, object], ...]:
    session = GeometricSession()
    out: List[Dict[str, object]] = []
    for domain, cases, scoring in DOMAINS:
        objs = {o.name: o for o in session.register(domain)}
        layout = tuple(next(iter(objs.values())).layout)
        subspace = DEFAULT_SUBSPACE[domain]
        if subspace is None:
            raise ValueError(f"scalar_wedge_report: no default subspace for {domain}")
        names = _an.SUBSPACES[subspace]
        idx = _an.subspace_indices(layout, names)
        pool = tuple(
            (name, _an.project_subspace(
                tuple(Fraction(c) for c in obj.carrier), idx))
            for name, obj in objs.items())
        by_name = dict(pool)
        for a, b, c, target in cases:
            dstar = _an.analogy_target(objs[a].carrier, objs[b].carrier,
                                       objs[c].carrier)
            query = _an.project_subspace(dstar, idx)
            candidates = tuple((name, vec) for name, vec in pool
                               if name not in (a, b, c))
            if target not in by_name:
                raise KeyError(f"scalar_wedge_report: missing target {target!r}")
            out.append({
                "domain": domain,
                "task": f"{a} : {b} :: {c} : ?",
                "expected": target,
                "scoring": scoring,
                "query": query,
                "candidates": candidates,
                "expected_vector": by_name[target],
            })
    return tuple(out)


def wheel_shape_report() -> Dict[str, object]:
    """The shape and sparse path of the wheel, checked on a concrete pair."""
    basis = _standard_basis()
    s, components, norm2 = _sw.scalar_wedge(basis[0], basis[1])
    declared_shifts = tuple(_sw.SHIFTS)
    shape_ok = (isinstance(s, Fraction)
                and len(components) == _sw.COMPONENT_COUNT
                and _sw.COMPONENT_COUNT == _sw.DIM * len(declared_shifts)
                and isinstance(norm2, Fraction)
                and all(_is_exact(x) for x in components))
    only_declared = (declared_shifts == (1, 2, 4, 8)
                     and _sw.COMPONENT_COUNT == 96
                     and len(declared_shifts) * _sw.DIM == len(components))
    return {
        "dimension": _sw.DIM,
        "shifts": list(declared_shifts),
        "component_count": _sw.COMPONENT_COUNT,
        "full_unordered_pair_count": FULL_PAIR_COUNT,
        "primary_path_uses_only_S0": only_declared,
        "sparse_is_smaller_than_full": _sw.COMPONENT_COUNT < FULL_PAIR_COUNT,
        "returns_scalar_components_norm": shape_ok,
    }


def _declared_pair_count(items: Sequence[Dict[str, object]],
                         algebra_vectors: Sequence[Vector]) -> int:
    return (len(algebra_vectors) * len(algebra_vectors)
            + sum(len(item["candidates"]) for item in items))


def _declared_pairs(items: Sequence[Dict[str, object]],
                    algebra_vectors: Sequence[Vector]) -> Iterator[
                        Tuple[Vector, Vector]]:
    for u in algebra_vectors:
        for v in algebra_vectors:
            yield u, v
    for item in items:
        q = item["query"]
        for _, vec in item["candidates"]:
            yield q, vec


def _declared_vectors(items: Sequence[Dict[str, object]],
                      algebra_vectors: Sequence[Vector]) -> Tuple[Vector, ...]:
    seen = set()
    out: List[Vector] = []
    for vec in algebra_vectors:
        if vec not in seen:
            seen.add(vec)
            out.append(vec)
    for item in items:
        q = item["query"]
        if q not in seen:
            seen.add(q)
            out.append(q)
        for _, vec in item["candidates"]:
            if vec not in seen:
                seen.add(vec)
                out.append(vec)
    return tuple(out)


def checks_report() -> Dict[str, object]:
    """Checks A1-A7, declared before the wheel code existed."""
    items = _suite_items()
    basis = _standard_basis()
    combinations = _declared_combinations()
    algebra_vectors = basis + combinations
    declared_vectors = _declared_vectors(items, algebra_vectors)

    sym_ok = True
    antisym_ok = True
    exact_outputs = True
    pair_count = 0
    for u, v in _declared_pairs(items, algebra_vectors):
        pair_count += 1
        s1, c1, n1 = _sw.scalar_wedge(u, v)
        s2, c2, n2 = _sw.scalar_wedge(v, u)
        if s1 != s2:
            sym_ok = False
        if any(a != -b for a, b in zip(c1, c2)):
            antisym_ok = False
        if not all(_is_exact(x) for x in (s1, n1, s2, n2)):
            exact_outputs = False
        if not all(_is_exact(x) for x in c1) or not all(_is_exact(x) for x in c2):
            exact_outputs = False

    alternating_ok = True
    for vec in declared_vectors:
        components = _sw.wedge_components(vec, vec)
        if any(w != 0 for w in components):
            alternating_ok = False
        if not all(_is_exact(x) for x in components):
            exact_outputs = False

    bilinear_vectors = (
        basis[0], basis[1], basis[2], basis[7], basis[8], basis[23],
        combinations[0], combinations[1], combinations[2], combinations[3],
    )
    alphas = (Fraction(3, 2), Fraction(-2, 3), Fraction(5), Fraction(0))
    bilinear_ok = True
    for u in bilinear_vectors:
        for u2 in bilinear_vectors:
            for v in bilinear_vectors:
                left = _sw.wedge_components(_add(u, u2), v)
                right = tuple(a + b for a, b in zip(
                    _sw.wedge_components(u, v),
                    _sw.wedge_components(u2, v)))
                if left != right:
                    bilinear_ok = False
                left2 = _sw.wedge_components(u, _add(u2, v))
                right2 = tuple(a + b for a, b in zip(
                    _sw.wedge_components(u, u2),
                    _sw.wedge_components(u, v)))
                if left2 != right2:
                    bilinear_ok = False
        for v in bilinear_vectors:
            for alpha in alphas:
                if (_sw.wedge_components(_scale(alpha, u), v)
                        != _scale(alpha, _sw.wedge_components(u, v))):
                    bilinear_ok = False
                if (_sw.wedge_components(u, _scale(alpha, v))
                        != _scale(alpha, _sw.wedge_components(u, v))):
                    bilinear_ok = False

    parallel_ok = True
    for vec in declared_vectors:
        doubled = _scale(Fraction(2), vec)
        _, components, _ = _sw.scalar_wedge(vec, doubled)
        if any(w != 0 for w in components):
            parallel_ok = False
        if any(x != 0 for x in vec) and _metric.griess_inner(vec, vec) == 0:
            parallel_ok = False

    s01, c01, _ = _sw.scalar_wedge(basis[0], basis[1])
    orthogonal_ok = (s01 == 0 and c01[0] == 1
                     and all(w == 0 for w in c01[1:_sw.DIM]))
    g11 = _metric.griess_inner(basis[1], basis[1])
    orthogonal_ok = orthogonal_ok and g11 != 0

    rotation_pairs: List[Tuple[Vector, Vector]] = []
    for item in items:
        rotation_pairs.append((item["query"], item["expected_vector"]))
    for u in combinations:
        for v in combinations:
            rotation_pairs.append((u, v))
    for i in range(_sw.DIM):
        rotation_pairs.append((basis[i], basis[(i + 1) % _sw.DIM]))
    rotation_ok = True
    for u, v in rotation_pairs:
        s0, _, n0 = _sw.scalar_wedge(u, v)
        for r in range(_sw.DIM):
            s, _, n = _sw.scalar_wedge(_rotate(u, r), _rotate(v, r))
            if s != s0 or n != n0:
                rotation_ok = False
    rotation_ok = rotation_ok and all(
        _is_exact(x) for x in (s0, n0))

    wheel_path = Path(_sw.__file__).resolve()
    report_path = Path(__file__).resolve()
    float_sites = {
        "wheels/scalar_wedge.py": _exactness.module_float_sites(wheel_path),
        "runtime/scalar_wedge_report.py": _exactness.module_float_sites(report_path),
    }
    certain_divisions = {
        "wheels/scalar_wedge.py":
            _exactness.module_certain_float_divisions(wheel_path),
        "runtime/scalar_wedge_report.py":
            _exactness.module_certain_float_divisions(report_path),
    }
    exactness_ok = (exact_outputs
                    and all(not sites for sites in float_sites.values())
                    and all(not divs for divs in certain_divisions.values()))

    a5_ok = parallel_ok and orthogonal_ok
    checks: Dict[str, object] = {
        "A1": {"passed": sym_ok, "pairs": pair_count},
        "A2": {"passed": antisym_ok, "pairs": pair_count,
               "components": _sw.COMPONENT_COUNT},
        "A3": {"passed": alternating_ok, "vectors": len(declared_vectors)},
        "A4": {"passed": bilinear_ok,
               "vectors": len(bilinear_vectors),
               "alphas": [str(a) for a in alphas]},
        "A5": {"passed": a5_ok,
               "parallel_zero": parallel_ok,
               "e0_e1_scalar_zero": s01 == 0,
               "e0_e1_k1_component_one": c01[0] == 1,
               "e0_e1_k1_others_zero":
                   all(w == 0 for w in c01[1:_sw.DIM])},
        "A6": {"passed": rotation_ok, "pairs": len(rotation_pairs),
               "rotations": _sw.DIM},
        "A7": {"passed": exactness_ok,
               "all_outputs_exact": exact_outputs,
               "float_sites": float_sites,
               "certain_float_divisions": {
                   key: list(value) for key, value in certain_divisions.items()}},
    }
    checks["all_passed"] = all(
        bool(checks[key]["passed"]) for key in
        ("A1", "A2", "A3", "A4", "A5", "A6", "A7"))
    return checks


def _observe(selector: str, query: Sequence[Fraction],
             candidates: Sequence[Tuple[str, Sequence[Fraction]]],
             item_index: int) -> str:
    if selector == "nearest":
        return _metric.nearest(query, candidates)[0]
    if selector == "scalar_only":
        return _sw.rank_by_scalar(query, candidates)[0][0]
    if selector == "wheel":
        return _sw.rank_by_wheel(query, candidates)[0][0]
    if selector == "chance":
        ordered = sorted(name for name, _ in candidates)
        return ordered[item_index % len(ordered)]
    raise ValueError(f"scalar_wedge_report: unknown selector {selector!r}")


def _item_passed(item: Dict[str, object], observed: Optional[str]) -> bool:
    if observed is None:
        return False
    if item["scoring"] == "name":
        return observed == item["expected"]
    return _physics_exps().get(observed) == _physics_exps().get(
        str(item["expected"]))


def comparison_report() -> Dict[str, object]:
    """The same 35 analogy items under nearest, scalar-only, wheel and chance."""
    items = _suite_items()
    per_domain: Dict[str, Dict[str, Dict[str, int]]] = {
        domain: {selector: {"correct": 0, "refused": 0, "wrong": 0, "total": 0}
                 for selector in SELECTORS}
        for domain, _, _ in DOMAINS
    }
    records: List[Dict[str, object]] = []
    for item_index, item in enumerate(items):
        item_rec: Dict[str, object] = {
            "domain": item["domain"],
            "task": item["task"],
            "expected": item["expected"],
            "scoring": item["scoring"],
            "selectors": {},
        }
        for selector in SELECTORS:
            counts = per_domain[item["domain"]][selector]
            counts["total"] += 1
            try:
                observed = _observe(selector, item["query"],
                                    item["candidates"], item_index)
                refusal = None
            except (ValueError, TypeError) as exc:
                observed = None
                refusal = str(exc)
            if observed is None:
                counts["refused"] += 1
                item_rec["selectors"][selector] = {
                    "observed": None, "passed": False, "refusal": refusal}
                continue
            passed = _item_passed(item, observed)
            if passed:
                counts["correct"] += 1
            else:
                counts["wrong"] += 1
            item_rec["selectors"][selector] = {
                "observed": observed, "passed": passed}
        records.append(item_rec)

    totals: Dict[str, Dict[str, int]] = {
        selector: {"correct": 0, "refused": 0, "wrong": 0, "total": 0}
        for selector in SELECTORS
    }
    for domain, _, _ in DOMAINS:
        for selector in SELECTORS:
            for key in ("correct", "refused", "wrong", "total"):
                totals[selector][key] += per_domain[domain][selector][key]

    wheel_correct = totals["wheel"]["correct"]
    nearest_correct = totals["nearest"]["correct"]
    scalar_correct = totals["scalar_only"]["correct"]
    gain_condition = (wheel_correct >= DECLARED_GAIN_BAR
                      and wheel_correct > nearest_correct
                      and wheel_correct > scalar_correct)
    if gain_condition:
        verdict = "gain"
    elif wheel_correct == DECLARED_TIE_BAR:
        verdict = "tie"
    else:
        verdict = "miss"
    return {
        "items_total": len(items),
        "per_domain": per_domain,
        "totals": totals,
        "chance_expected": Fraction(1, len(items)),
        "declared_gain_bar": DECLARED_GAIN_BAR,
        "declared_tie_bar": DECLARED_TIE_BAR,
        "gain_condition_met": gain_condition,
        "verdict": verdict,
        "items": records,
    }


def _permuted_reverse(rows: Sequence[Tuple[str, Sequence[Fraction]]]
                      ) -> Tuple[Tuple[str, Sequence[Fraction]], ...]:
    return tuple(reversed(rows))


def _permuted_odd_even(rows: Sequence[Tuple[str, Sequence[Fraction]]]
                       ) -> Tuple[Tuple[str, Sequence[Fraction]], ...]:
    ordered = sorted(rows, key=lambda nv: nv[0])
    return tuple(ordered[1::2] + ordered[0::2])


def _winner_or_refusal(selector: str, query: Sequence[Fraction],
                       rows: Sequence[Tuple[str, Sequence[Fraction]]],
                       item_index: int) -> Optional[str]:
    try:
        return _observe(selector, query, rows, item_index)
    except (ValueError, TypeError):
        return None


def controls_report(comparison: Dict[str, object],
                    checks: Dict[str, object]) -> Dict[str, object]:
    """All declared controls, including the giant-decoy probe."""
    items = _suite_items()
    basis = _standard_basis()
    combinations = _declared_combinations()

    rows, _, giant_names = _bench._planted_register()
    giants = set(giant_names)
    top1_semantic = 0
    top1_giant = 0
    giant_refusals = 0
    giant_details: List[Dict[str, object]] = []
    for d in range(8):
        query = _bench._planted_query(d)
        truth = {f"sem{d}_r{r}" for r in _bench._PLANTED_RADII}
        try:
            top1 = _sw.rank_by_wheel(query, rows)[0][0]
        except (ValueError, TypeError) as exc:
            giant_refusals += 1
            giant_details.append({"direction": d, "refusal": str(exc)})
            continue
        semantic_hit = top1 in truth
        giant_hit = top1 in giants
        top1_semantic += int(semantic_hit)
        top1_giant += int(giant_hit)
        giant_details.append({
            "direction": d, "top1": top1,
            "semantic": semantic_hit, "giant": giant_hit})

    zero = tuple(Fraction(0) for _ in range(_sw.DIM))
    zero_refused = False
    try:
        _sw.wheel_readout(zero, basis[0])
    except ValueError:
        zero_refused = True

    scaling_pairs: List[Tuple[Vector, Vector]] = []
    for item in items:
        scaling_pairs.append((item["query"], item["expected_vector"]))
    for i in range(len(combinations)):
        for j in range(len(combinations)):
            scaling_pairs.append((combinations[i], combinations[j]))
    alpha = Fraction(5, 3)
    scaling_ok = True
    try:
        for u, v in scaling_pairs:
            q0 = _sw.wheel_readout(u, v)
            q1 = _sw.wheel_readout(_scale(alpha, u), v)
            q2 = _sw.wheel_readout(u, _scale(alpha, v))
            if q0 != q1 or q0 != q2:
                scaling_ok = False
    except ValueError:
        scaling_ok = False

    order_results: Dict[str, Dict[str, int]] = {}
    reverse_results: Dict[str, Dict[str, int]] = {}
    for selector in ("nearest", "scalar_only", "wheel"):
        changed_reverse = 0
        changed_order = 0
        checked = 0
        for item_index, item in enumerate(items):
            base = _winner_or_refusal(selector, item["query"],
                                      item["candidates"], item_index)
            rev = _winner_or_refusal(
                selector, item["query"],
                _permuted_reverse(item["candidates"]), item_index)
            shuffled = _winner_or_refusal(
                selector, item["query"],
                _permuted_odd_even(item["candidates"]), item_index)
            checked += 1
            if base != rev:
                changed_reverse += 1
            if base != shuffled:
                changed_order += 1
        reverse_results[selector] = {"checked": checked,
                                     "changed": changed_reverse}
        order_results[selector] = {"checked": checked,
                                   "changed": changed_order}

    reverse_ok = all(v["changed"] == 0 for v in reverse_results.values())
    order_ok = all(v["changed"] == 0 for v in order_results.values())
    giant_ok = top1_semantic >= 7 and top1_giant <= 1
    baselines_ok = all(
        comparison["totals"][selector]["total"] == 35
        for selector in SELECTORS)
    return {
        "baselines_same_35_items": baselines_ok,
        "baseline_totals": comparison["totals"],
        "chance_expected": comparison["chance_expected"],
        "giant_decoy": {
            "queries": 8,
            "rows": len(rows),
            "giants": len(giants),
            "top1_semantic": top1_semantic,
            "top1_giant_capture": top1_giant,
            "refusals": giant_refusals,
            "details": giant_details,
            "passed": giant_ok,
        },
        "parallel_orthogonal_zero": {
            "passed": bool(checks["A5"]["passed"]) and zero_refused,
            "parallel_wedge_zero": bool(checks["A5"]["parallel_zero"]),
            "orthogonal_scalar_zero": bool(checks["A5"]["e0_e1_scalar_zero"]),
            "orthogonal_k1_component_one":
                bool(checks["A5"]["e0_e1_k1_component_one"]),
            "zero_readout_refused": zero_refused,
        },
        "scaling": {
            "passed": scaling_ok,
            "pairs": len(scaling_pairs),
            "alpha": str(alpha),
        },
        "rotation": {
            "passed": bool(checks["A6"]["passed"]),
            "pairs": checks["A6"]["pairs"],
            "rotations": checks["A6"]["rotations"],
        },
        "candidate_permutation": {
            "passed": reverse_ok,
            "by_selector": reverse_results,
        },
        "candidate_order": {
            "passed": order_ok,
            "by_selector": order_results,
        },
    }


def marks(report: Dict[str, object]) -> Dict[str, bool]:
    """Compute marks W1-W8 from the measured report."""
    checks = report["checks"]
    controls = report["controls"]
    comparison = report["comparison"]
    wheel = report["wheel"]
    baselines_ok = bool(controls["baselines_same_35_items"])
    giant_ok = bool(controls["giant_decoy"]["passed"])
    invariances_ok = (
        bool(controls["parallel_orthogonal_zero"]["passed"])
        and bool(controls["scaling"]["passed"])
        and bool(controls["rotation"]["passed"])
        and bool(controls["candidate_permutation"]["passed"])
        and bool(controls["candidate_order"]["passed"])
    )
    w1 = bool(report["preregistration"]["declared_before_code"]) and baselines_ok
    w2 = (bool(wheel["primary_path_uses_only_S0"])
          and bool(wheel["returns_scalar_components_norm"])
          and bool(checks["A7"]["passed"]))
    w3 = all(bool(checks[key]["passed"]) for key in ("A1", "A2", "A3", "A4"))
    w4 = (all(bool(checks[key]["passed"]) for key in ("A5", "A6", "A7"))
          and invariances_ok)
    w5 = (bool(wheel["primary_path_uses_only_S0"])
          and bool(wheel["sparse_is_smaller_than_full"])
          and wheel["component_count"] == 96)
    w6 = baselines_ok and giant_ok
    w7 = bool(comparison["gain_condition_met"])
    all_counts = all(
        comparison["totals"][selector]["total"] == 35
        for selector in SELECTORS)
    scope = report["scope"]
    w8 = (all_counts and bool(comparison["verdict"]) and
          not any(bool(scope[key]) for key in (
              "reach_or_derive_claim", "held_check_run",
              "stored_retake_run", "lean_verification_claim")))
    return {"W1": w1, "W2": w2, "W3": w3, "W4": w4,
            "W5": w5, "W6": w6, "W7": w7, "W8": w8}


def scalar_wedge_report() -> Dict[str, object]:
    """Full report: wheel shape, A1-A7, controls, comparison and W1-W8."""
    wheel = wheel_shape_report()
    checks = checks_report()
    comparison = comparison_report()
    controls = controls_report(comparison, checks)
    report: Dict[str, object] = {
        "study": "SCALAR_WEDGE_STUDY",
        "preregistration": {
            "declared_before_code": True,
            "preregistration_commit": "e2fb4b21",
            "note": "study manifest committed before wheels/scalar_wedge.py existed",
        },
        "wheel": wheel,
        "checks": checks,
        "controls": controls,
        "comparison": comparison,
        "scope": {
            "cold_wheel": True,
            "answer_path_changed": False,
            "reach_or_derive_claim": False,
            "held_check_run": False,
            "stored_retake_run": False,
            "lean_verification_claim": False,
        },
    }
    report["marks"] = marks(report)
    return report
