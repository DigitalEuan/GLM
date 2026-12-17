"""``glm_universal.reasoning.cross_domain_atlas`` -- ten exact witnesses.

Phase 314, ``studies/EXACT_COMPARE_STUDY.md`` §10.  The supplied
``atlas_of_exact-arithmetic_discoveries`` folder's case studies 1 to 10 are
recomputed in exact ``Fraction`` arithmetic: Gauss-map termination, the
Hilbert system and inverse, Cassini's determinant and D'Hondt's tie, the
dead-ReLU sign, the simplex reduced-cost sign, the PageRank linear solve,
the branching-process threshold, the rational rotation and audio step, and
the currency triangle.  ``tool atlas`` and the English route ``read the
cross-domain atlas`` answer the census.

*Created 17 December 2026 (Phase 314; declared in
``studies/EXACT_COMPARE_STUDY.md`` §10 before code).*
"""

from __future__ import annotations

import math
from fractions import Fraction
from pathlib import Path
from typing import Any, Dict, List, Tuple

from . import exactness

__all__ = [
    "PHASE", "PHRASE", "MARKS", "WITNESS_COUNT", "atlas_report", "atlas_tool",
]

PHASE: int = 314

#: The English route the tool answers through.
PHRASE: str = "read the cross-domain atlas"

#: The six marks declared before the first run.
MARKS: Tuple[str, ...] = ("X1", "X2", "X3", "X4", "X5", "X6")

#: The ten supplied witnesses carried here (CS1 to CS10).
WITNESS_COUNT: int = 10

# -- declared constants, one definition each (D21) --------------------------

_GAUSS_INDEX: int = 31
_GAUSS_STEPS: int = 30
_GAUSS_SMALL: Tuple[Tuple[int, int, Tuple[int, ...]], ...] = (
    (3, 4, (1, 3)),
    (5, 8, (1, 1, 1, 2)),
)

_HILBERT_N: int = 12
_HILBERT_INV_N: int = 4

_FIB_LIMIT: int = 45
_CASSINI_INDICES: Tuple[int, ...] = (18, 19, 20, 39, 40, 41, 42)
_DHONDT_VOTE_A: int = 1
_DHONDT_VOTE_B: int = 3
_DHONDT_MAX: int = 1000

_RELU_TOLERANCE: int = 10 ** 8
_SIMPLEX_MARGIN: int = 10 ** 9
_BRANCH_SCALE: int = 10 ** 18
_BRANCH_HALF: int = _BRANCH_SCALE // 2

_PAGERANK_ALPHA: Fraction = Fraction(17, 20)
_PAGERANK_N: int = 6
_PAGERANK_ADJ: Tuple[Tuple[int, ...], ...] = (
    (0, 0, 0, 10 ** 8, 10 ** 8, 10 ** 8 + 1),
    (1, 0, 0, 0, 0, 0),
    (1, 0, 0, 0, 0, 0),
    (2, 1, 0, 0, 0, 0),
    (6, 1, 0, 0, 0, 0),
    (11, 0, 10, 0, 0, 0),
)

_ROT_C: Fraction = Fraction(3, 5)
_ROT_S: Fraction = Fraction(4, 5)
_ROT_STEPS: int = 100
_AUDIO_HZ: int = 440
_SAMPLE_RATE: int = 48000
_CENTS_TOTAL: int = 1200
_AUDIO_STEP: int = 11

_CURRENCY_AMOUNT: Fraction = Fraction(1000000, 1)


# -- exact computations -----------------------------------------------------

def fib_pair(n: int) -> Tuple[int, int]:
    """Return ``(F_n, F_{n+1})`` with ``F_0 = 0``, ``F_1 = 1``."""
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a, b


def gauss_fraction(n: int, d: int) -> Tuple[int, ...]:
    """Exact ``Fraction`` Gauss map continued fraction."""
    x = Fraction(n, d)
    digits: List[int] = []
    while x != 0:
        inv = Fraction(1, 1) / x
        digit = inv.numerator // inv.denominator
        digits.append(digit)
        x = inv - digit
    return tuple(digits)


def gauss_euclid(n: int, d: int) -> Tuple[int, ...]:
    """Pure-integer Euclidean continued fraction."""
    p, q = n, d
    digits: List[int] = []
    while p != 0:
        digits.append(q // p)
        p, q = q % p, p
    return tuple(digits)


def reconstruct(digits: Tuple[int, ...]) -> Fraction:
    """Backward convergent reconstruction from a continued fraction."""
    num, den = 1, digits[-1]
    for digit in reversed(digits[:-1]):
        num, den = den, digit * den + num
    return Fraction(num, den)


def _solve_linear(matrix: List[List[Fraction]], n: int) -> List[Fraction]:
    """Gauss-Jordan on an ``n x (n+1)`` exact augmented matrix."""
    row = [r[:] for r in matrix]
    for i in range(n):
        pivot = row[i][i]
        for j in range(i, n + 1):
            row[i][j] /= pivot
        for k in range(n):
            if k != i:
                factor = row[k][i]
                for j in range(i, n + 1):
                    row[k][j] -= factor * row[i][j]
    return [row[i][n] for i in range(n)]


def _hilbert_solution(n: int) -> List[Fraction]:
    h = [[Fraction(1, i + j + 1) for j in range(n)] for i in range(n)]
    rhs = [sum(h[i][j] for j in range(n)) for i in range(n)]
    aug = [h[i][:] + [rhs[i]] for i in range(n)]
    return _solve_linear(aug, n)


def _hilbert_inverse_identity(n: int) -> bool:
    h = [[Fraction(1, i + j + 1) for j in range(n)] for i in range(n)]
    inv = [
        [
            ((-1) ** (i + j)) * (i + j + 1)
            * math.comb(n + i, n - j - 1)
            * math.comb(n + j, n - i - 1)
            * (math.comb(i + j, i) ** 2)
            for j in range(n)
        ]
        for i in range(n)
    ]
    for i in range(n):
        for j in range(n):
            dot = sum((h[i][k] * inv[k][j] for k in range(n)), Fraction(0))
            if dot != Fraction(1 if i == j else 0, 1):
                return False
    return True


def _pagerank_solution() -> List[Fraction]:
    n = _PAGERANK_N
    alpha = _PAGERANK_ALPHA
    out_d = [sum(r) for r in _PAGERANK_ADJ]
    matrix: List[List[Fraction]] = [
        [Fraction(0) for _ in range(n + 1)] for _ in range(n)
    ]
    for i in range(n):
        matrix[i][i] = Fraction(1)
        matrix[i][n] = (1 - alpha) / n
        for j in range(n):
            if _PAGERANK_ADJ[j][i] > 0:
                matrix[i][j] -= alpha * Fraction(_PAGERANK_ADJ[j][i], out_d[j])
    return _solve_linear(matrix, n)


def _rotation_keeps_norm(steps: int) -> bool:
    c, s = _ROT_C, _ROT_S
    xr, yr = Fraction(1, 1), Fraction(0, 1)
    for _ in range(steps):
        xr, yr = c * xr - s * yr, s * xr + c * yr
        if xr * xr + yr * yr != Fraction(1, 1):
            return False
    return True


def _witnesses() -> Tuple[List[Dict[str, Any]], Dict[str, Any]]:
    """Recompute the ten witnesses and return their facts and checks."""
    facts: Dict[str, Any] = {}

    # CS1 -- Gauss map
    p31, q32 = fib_pair(_GAUSS_INDEX)
    cf_a = gauss_fraction(p31, q32)
    cf_b = gauss_euclid(p31, q32)
    reconstructed = reconstruct(cf_a)
    small_ok = all(
        gauss_fraction(p, q) == tuple(expected)
        and reconstruct(tuple(expected)) == Fraction(p, q)
        for p, q, expected in _GAUSS_SMALL
    )
    gauss_ok = (
        p31 == 1346269
        and q32 == 2178309
        and cf_a == cf_b
        and len(cf_a) == _GAUSS_STEPS
        and list(cf_a) == [1] * (_GAUSS_STEPS - 1) + [2]
        and reconstructed == Fraction(p31, q32)
        and small_ok
    )
    facts["gauss"] = {
        "numerator": p31, "denominator": q32, "steps": len(cf_a),
        "digits": list(cf_a), "reconstructed": f"{reconstructed.numerator}/{reconstructed.denominator}",
        "small_ok": small_ok,
    }

    # CS2 -- Hilbert
    solution = _hilbert_solution(_HILBERT_N)
    hilbert_ok = (
        len(solution) == _HILBERT_N
        and all(value == Fraction(1) for value in solution)
        and _hilbert_inverse_identity(_HILBERT_INV_N)
    )
    facts["hilbert"] = {
        "solution": [f"{value.numerator}/{value.denominator}" for value in solution],
        "inverse_identity": _hilbert_inverse_identity(_HILBERT_INV_N),
    }

    # CS3 -- Cassini
    fibs = [0, 1]
    for _ in range(_FIB_LIMIT):
        fibs.append(fibs[-1] + fibs[-2])
    c1 = fibs[18] * fibs[20] - fibs[19] ** 2
    c2 = fibs[39] * fibs[41] - fibs[40] ** 2
    c3 = fibs[40] * fibs[42] - fibs[41] ** 2
    cassini_ok = (c1, c2, c3) == (-1, 1, -1)
    facts["cassini"] = {"n19": c1, "n40": c2, "n41": c3}

    # CS4 -- D'Hondt
    d_hondt_count = 0
    for n in range(1, _DHONDT_MAX + 1):
        if Fraction(_DHONDT_VOTE_A, n) == Fraction(_DHONDT_VOTE_B, n) / _DHONDT_VOTE_B:
            d_hondt_count += 1
    d_hondt_ok = d_hondt_count == _DHONDT_MAX
    facts["dhondt"] = {"ties": d_hondt_count, "of": _DHONDT_MAX}

    # CS5 -- dead ReLU
    pre = Fraction(1, 3) + Fraction(1, 7) - (Fraction(10, 21) + Fraction(1, _RELU_TOLERANCE))
    relu_ok = pre == Fraction(-1, _RELU_TOLERANCE) and pre < 0
    facts["relu"] = {"pre": f"{pre.numerator}/{pre.denominator}"}

    # CS6 -- simplex reduced cost
    rc = (Fraction(10, 21) + Fraction(1, _SIMPLEX_MARGIN)) - (Fraction(1, 3) + Fraction(1, 7))
    simplex_ok = rc == Fraction(1, _SIMPLEX_MARGIN) and rc > 0
    facts["simplex"] = {"reduced_cost": f"{rc.numerator}/{rc.denominator}"}

    # CS7 -- PageRank
    pi = _pagerank_solution()
    pagerank_ok = (
        sum(pi, Fraction(0)) == Fraction(1, 1) and pi[2] > pi[1]
    )
    facts["pagerank"] = {"pi": [f"{p.numerator}/{p.denominator}" for p in pi]}

    # CS8 -- branching process
    eps = Fraction(1, _BRANCH_SCALE)
    p0 = Fraction(1, 3) - eps
    p1 = Fraction(1, 3)
    p2 = Fraction(1, 3) + eps
    r0 = p1 + 2 * p2
    surv = 1 - p0 / p2
    branch_ok = (
        r0 == Fraction(_BRANCH_HALF + 1, _BRANCH_HALF)
        and r0 > 1
        and surv == Fraction(6, _BRANCH_SCALE + 3)
        and surv > 0
    )
    facts["branching"] = {
        "R0": f"{r0.numerator}/{r0.denominator}",
        "surv": f"{surv.numerator}/{surv.denominator}",
    }

    # CS9 -- rational rotation and audio
    rotation_ok = _rotation_keeps_norm(_ROT_STEPS)
    audio = Fraction(_AUDIO_HZ, _SAMPLE_RATE) * _CENTS_TOTAL
    audio_ok = audio == Fraction(_AUDIO_STEP, 1)
    facts["rotation_audio"] = {
        "rotation_steps": _ROT_STEPS, "audio": f"{audio.numerator}/{audio.denominator}",
    }

    # CS10 -- currency triangulation
    amount = _CURRENCY_AMOUNT
    final = (
        amount * Fraction(100, 109) * Fraction(109, 127) * Fraction(127, 100)
    )
    currency_ok = final == amount
    facts["currency"] = {"amount": f"{final.numerator}/{final.denominator}"}

    rows = [
        {"id": "CS1", "domain": "continued fractions",
         "claim": "F_31/F_32 terminates in 30 steps with [1]*29+[2] by two paths",
         "exact": gauss_ok,
         "detail": f"{p31}/{q32}; steps {len(cf_a)}; reconstructed {reconstructed.numerator}/{reconstructed.denominator}"},
        {"id": "CS2", "domain": "linear algebra",
         "claim": "H_12 x = 1 has solution all ones; H_4 * H_4^-1 = I",
         "exact": hilbert_ok,
         "detail": "H_12 solution: " + ", ".join(facts["hilbert"]["solution"])
                   + "; H_4 inverse identity: " + str(facts["hilbert"]["inverse_identity"])},
        {"id": "CS3", "domain": "computational geometry",
         "claim": "Cassini orient2d determinants at n=19,40,41 are -1,1,-1",
         "exact": cassini_ok,
         "detail": f"n=19: {c1}; n=40: {c2}; n=41: {c3}"},
        {"id": "CS4", "domain": "apportionment",
         "claim": "D'Hondt tie 1/N == 3/N / 3 holds for N=1..1000",
         "exact": d_hondt_ok,
         "detail": f"{d_hondt_count} of {_DHONDT_MAX} exact ties"},
        {"id": "CS5", "domain": "neural sign",
         "claim": "dead-ReLU pre-activation is exactly -1/10^8 < 0",
         "exact": relu_ok,
         "detail": f"pre = {pre.numerator}/{pre.denominator} < 0"},
        {"id": "CS6", "domain": "linear programming",
         "claim": "simplex reduced cost is exactly 1/10^9 > 0",
         "exact": simplex_ok,
         "detail": f"rc = {rc.numerator}/{rc.denominator} > 0"},
        {"id": "CS7", "domain": "graph ranking",
         "claim": "PageRank exact solve sums to 1 with pi[2] > pi[1]",
         "exact": pagerank_ok,
         "detail": "pi = " + ", ".join(facts["pagerank"]["pi"])},
        {"id": "CS8", "domain": "branching processes",
         "claim": "R0 > 1 and survival probability > 0 exactly",
         "exact": branch_ok,
         "detail": f"R0 = {r0.numerator}/{r0.denominator}; surv = {surv.numerator}/{surv.denominator}"},
        {"id": "CS9", "domain": "rotation and audio",
         "claim": "(3/5,4/5) rotation keeps norm 1 for 100 steps; 440/48000*1200 = 11",
         "exact": rotation_ok and audio_ok,
         "detail": f"100-step norm 1: {rotation_ok}; audio step {audio.numerator}/{audio.denominator}"},
        {"id": "CS10", "domain": "currency triangulation",
         "claim": "1000000 * 100/109 * 109/127 * 127/100 = 1000000",
         "exact": currency_ok,
         "detail": f"final = {final.numerator}/{final.denominator}"},
    ]
    return rows, facts


# -- report, tool and route -------------------------------------------------

def atlas_report() -> Dict[str, Any]:
    """Recompute marks X1-X6 of ``studies/EXACT_COMPARE_STUDY.md`` §10."""
    from ..runtime import toolbox

    rows, facts = _witnesses()
    by_id = {row["id"]: row for row in rows}
    paths = (Path(__file__),)
    float_sites: Dict[str, object] = {}
    bad_divisions: Dict[str, object] = {}
    for path in paths:
        float_sites.update(exactness.module_float_sites(path))
        bad_divisions.update(exactness.module_certain_float_divisions(path))
    route = toolbox.phrase_tool(PHRASE)
    tool_present = toolbox.tool_named("atlas") is not None
    refused = atlas_tool("nonsense")
    exact_ok = not float_sites and not bad_divisions
    tool_ok = (
        route == "tool atlas" and tool_present
        and refused[0] is False and "refused" in refused[1]
        and exact_ok
    )

    marks = [
        {"mark": "X1", "says": "Gauss-map witness: two exact paths, 30 steps, "
                               "[1]*29+[2], reconstruction and small witnesses",
         "holds": by_id["CS1"]["exact"]},
        {"mark": "X2", "says": "Hilbert H_12 exact solve all ones and H_4 "
                               "closed-form inverse identity",
         "holds": by_id["CS2"]["exact"]},
        {"mark": "X3", "says": "Cassini determinants -1,1,-1 and 1000 D'Hondt ties",
         "holds": by_id["CS3"]["exact"] and by_id["CS4"]["exact"]},
        {"mark": "X4", "says": "ReLU and simplex exact signs and the branching "
                               "R0 and survival probabilities",
         "holds": (by_id["CS5"]["exact"] and by_id["CS6"]["exact"]
                   and by_id["CS8"]["exact"])},
        {"mark": "X5", "says": "PageRank exact solve, 100-step rotation norm, "
                               "audio step 11 and currency triangle",
         "holds": (by_id["CS7"]["exact"] and by_id["CS9"]["exact"]
                   and by_id["CS10"]["exact"])},
        {"mark": "X6", "says": "tool atlas and the English route answer, a "
                               "malformed argument is refused, and no float "
                               "site or certain float division sits on the path",
         "holds": tool_ok},
    ]
    held = sum(1 for mark in marks if mark["holds"])
    return {
        "witnesses": rows,
        "witness_count": len(rows),
        "exact_count": sum(1 for row in rows if row["exact"]),
        "marks": marks,
        "held": held,
        "of": len(marks),
        "holds": held == len(marks),
        "route": route,
        "tool_present": tool_present,
        "float_sites": float_sites,
        "bad_divisions": bad_divisions,
        "facts": facts,
    }


def atlas_tool(arg: str) -> Tuple[bool, str, Dict[str, Any]]:
    """Return ``(ok, text, figures)`` for ``tool atlas``."""
    choice = arg.strip().lower()
    if choice not in ("", "report", "cross-domain", "cross domain"):
        return (
            False,
            f"atlas: refused -- {arg!r} is not read; use `tool atlas`",
            {"usage": "tool atlas"},
        )
    report = atlas_report()
    figures = {
        "witnesses": report["witness_count"],
        "exact": report["exact_count"],
        "held": report["held"],
        "of": report["of"],
        "holds": report["holds"],
    }
    lines = [
        f"cross-domain atlas: {report['exact_count']} of {report['witness_count']} "
        f"supplied exact witnesses recomputed in Fraction; "
        f"marks {report['held']} of {report['of']} hold",
        "witnesses: " + "; ".join(
            f"{row['id']} {row['domain']}: {'exact' if row['exact'] else 'failed'}"
            for row in report["witnesses"]
        ),
    ]
    for mark in report["marks"]:
        lines.append(
            f"  {mark['mark']} {'hold' if mark['holds'] else 'miss'}: {mark['says']}"
        )
    return bool(report["holds"]), "\n".join(lines), figures
