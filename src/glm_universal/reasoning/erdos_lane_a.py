"""``erdos_lefttosolve_study`` Lane A: exact finite work on the four surveyed candidates.

Created 17 December 2026 (Phase 330).  The owner's direction D-006 chooses
Lane A: run the GLM on the surveyed problem set, including the solved
candidates and the trap, for exact enumerations, candidate verdicts and shown
work; log every refusal, stall, wrong result and trap; drop the
``open-math-agents`` submission pipeline for now.

The four supplied briefs already record three candidates as solved upstream
(Erdos707 PR #5054, Erdos672 PR #902, Erdos1084 PR #7646) and Erdos723 as the
order-10 trap.  This module does not prove any universal statement and claims
no Lean verification.  It checks what exact arithmetic can check in declared
finite boxes, reads the candidate verdicts from the briefs, and makes the
refusals, stall, trap and zero wrong results explicit.
"""

from __future__ import annotations

from itertools import combinations
from math import gcd, isqrt
from pathlib import Path
from typing import Dict, List, Tuple

from ..constants import source_material_item

#: The four surveyed candidates, with the upstream PR named in each brief.
SURVEY: Tuple[Dict[str, object], ...] = (
    {
        "id": "Erdos707",
        "target": "Erdos707.erdos_707.variants.small_sidon_sets",
        "solved_upstream": True,
        "pr": "5054",
        "verdict": "already solved upstream (PR #5054); the GLM gives finite "
                   "Sidon enumeration and refuses the universal embedding",
    },
    {
        "id": "Erdos672",
        "target": "Erdos672.erdos_672.variants.oblath",
        "solved_upstream": True,
        "pr": "902",
        "verdict": "already solved upstream (PR #902); the GLM checks a finite "
                   "box and refuses the universal product statement",
    },
    {
        "id": "Erdos1084",
        "target": "Erdos1084.erdos_1084.variants.triangular_optimal_d2",
        "solved_upstream": True,
        "pr": "7646",
        "verdict": "already solved upstream (PR #7646); the GLM gives the "
                   "exact identity and finite lattice values and refuses "
                   "universal optimality",
    },
    {
        "id": "Erdos723",
        "target": "Erdos723.erdos_723.variants.leq_11",
        "solved_upstream": False,
        "pr": "",
        "verdict": "open on the desk: Bruck-Ryser excludes order 6 only; "
                   "order 10 passes it and stalls; the target is the trap",
    },
)

#: Classical Singer difference sets in Z_v: (p, v, values).
SINGER_SETS: Tuple[Tuple[int, int, Tuple[int, ...]], ...] = (
    (2, 7, (0, 1, 3)),
    (3, 13, (0, 1, 3, 9)),
)

#: The four (k, l) pairs of the supplied Erdos672 target.
OBLATH_PAIRS: Tuple[Tuple[int, int], ...] = (
    (5, 2), (3, 3), (3, 4), (3, 5),
)

#: Default finite boxes for the enumerations.
SIDON_MAX_ELEMENT = 8
SIDON_MAX_SIZE = 3
OBLATH_N_MAX = 40
OBLATH_D_MAX = 5
HARBORTH_N_MAX = 12
PRIME_POWER_N_MAX = 11


# ---------------------------------------------------------------------------
# Exact helpers
# ---------------------------------------------------------------------------


def is_sidon(values: Tuple[int, ...]) -> bool:
    """True when every pairwise difference of the set is distinct."""
    if len(set(values)) != len(values):
        return False
    diffs = [values[j] - values[i]
             for i in range(len(values))
             for j in range(i + 1, len(values))]
    return len(diffs) == len(set(diffs))


def sidon_enumeration(max_element: int = SIDON_MAX_ELEMENT,
                      max_size: int = SIDON_MAX_SIZE) -> Dict[str, object]:
    """Enumerate nonempty Sidon sets up to ``max_size`` in ``0..max_element``."""
    counts: Dict[str, int] = {}
    sample: List[Tuple[int, ...]] = []
    for size in range(1, max_size + 1):
        found = [tuple(s) for s in combinations(range(max_element + 1), size)
                 if is_sidon(s)]
        counts[str(size)] = len(found)
        if size == 3:
            sample = found[:8]
    return {
        "max_element": max_element,
        "max_size": max_size,
        "counts": counts,
        "total": sum(counts.values()),
        "sample_size_3": sample,
    }


def perfect_difference_set(v: int, values: Tuple[int, ...]) -> bool:
    """True when the ordered differences mod ``v`` cover each nonzero residue once."""
    if len(set(values)) != len(values):
        return False
    if any(not (0 <= x < v) for x in values):
        return False
    diffs = [(a - b) % v for a in values for b in values if a != b]
    return sorted(diffs) == list(range(1, v))


def singer_checks() -> Dict[str, object]:
    """Check the two classical Singer difference sets declared in the module."""
    rows = []
    for p, v, values in SINGER_SETS:
        rows.append({
            "p": p,
            "v": v,
            "size": len(values),
            "values": values,
            "ok": (v == p * p + p + 1 and len(values) == p + 1
                   and perfect_difference_set(v, values)),
        })
    return {"rows": rows, "all_ok": all(r["ok"] for r in rows)}


def integer_nth_root(value: int, degree: int) -> int:
    """The floor of the exact nonnegative ``degree``-th root of ``value``."""
    if value < 0:
        raise ValueError("value must be nonnegative")
    if value < 2:
        return value
    lo, hi = 0, 1
    while hi ** degree < value:
        hi *= 2
    while lo + 1 < hi:
        mid = (lo + hi) // 2
        if mid ** degree < value:
            lo = mid
        else:
            hi = mid
    return hi


def is_perfect_lth_power(value: int, degree: int) -> bool:
    """True when ``value`` equals ``x ** degree`` for an integer ``x``."""
    if degree < 1:
        raise ValueError("degree must be positive")
    root = integer_nth_root(value, degree)
    return root ** degree == value


def oblath_enumeration(n_max: int = OBLATH_N_MAX,
                       d_max: int = OBLATH_D_MAX) -> Dict[str, object]:
    """Check every coprime AP product for the four supplied (k, l) pairs."""
    pairs: List[Dict[str, object]] = []
    for k, l in OBLATH_PAIRS:
        checked = 0
        violations: List[Dict[str, int]] = []
        sample: Dict[str, object] = {}
        for n in range(1, n_max + 1):
            for d in range(1, d_max + 1):
                if gcd(n, d) != 1:
                    continue
                terms = tuple(n + i * d for i in range(k))
                product = 1
                for term in terms:
                    product *= term
                checked += 1
                if not sample:
                    sample = {"n": n, "d": d, "terms": terms,
                              "product": product}
                if is_perfect_lth_power(product, l):
                    violations.append({"n": n, "d": d, "product": product})
        pairs.append({
            "k": k,
            "l": l,
            "checked": checked,
            "violations": violations,
            "sample": sample,
        })
    return {
        "n_max": n_max,
        "d_max": d_max,
        "pairs": pairs,
        "total_checked": sum(int(p["checked"]) for p in pairs),
        "total_violations": sum(len(p["violations"]) for p in pairs),
    }


def centered_hexagonal(n: int) -> int:
    """The centred hexagonal number ``3n^2 + 3n + 1``."""
    return 3 * n * n + 3 * n + 1


def harborth_value(n: int) -> int:
    """The target value ``9n^2 + 3n`` at a centred hexagonal number."""
    return 9 * n * n + 3 * n


def harborth_identity(n: int) -> bool:
    """Check the exact algebra ``3N - sqrt(12N - 3) = 9n^2 + 3n`` at ``n``."""
    N = centered_hexagonal(n)
    radicand = 12 * N - 3
    root = isqrt(radicand)
    return (radicand == (6 * n + 3) ** 2
            and root == 6 * n + 3
            and 3 * N - root == harborth_value(n))


def hex_ball_points(n: int) -> List[Tuple[int, int]]:
    """The ``3n^2 + 3n + 1`` points of the radius-``n`` triangular-lattice ball."""
    points = []
    for q in range(-n, n + 1):
        for r in range(-n, n + 1):
            if max(abs(q), abs(r), abs(q + r)) <= n:
                points.append((q, r))
    return points


def hex_unit_edges(n: int, points: List[Tuple[int, int]] | None = None) -> int:
    """Count unit-distance pairs in the radius-``n`` triangular-lattice ball."""
    points = hex_ball_points(n) if points is None else points
    present = set(points)
    directions = ((1, 0), (-1, 0), (0, 1), (0, -1), (1, -1), (-1, 1))
    ordered = 0
    for q, r in points:
        for dq, dr in directions:
            if (q + dq, r + dr) in present:
                ordered += 1
    return ordered // 2


def harborth_enumeration(n_max: int = HARBORTH_N_MAX) -> Dict[str, object]:
    """Check the Harborth formula and hexagonal lattice counts for ``n=1..n_max``."""
    rows = []
    for n in range(1, n_max + 1):
        N = centered_hexagonal(n)
        ball = hex_ball_points(n)
        points = len(ball)
        edges = hex_unit_edges(n, ball)
        value = harborth_value(n)
        rows.append({
            "n": n,
            "N": N,
            "points": points,
            "edges": edges,
            "value": value,
            "identity": harborth_identity(n),
            "points_match": points == N,
            "edges_match": edges == value,
        })
    return {
        "n_max": n_max,
        "rows": rows,
        "all_identity": all(r["identity"] for r in rows),
        "all_points_match": all(r["points_match"] for r in rows),
        "all_edges_match": all(r["edges_match"] for r in rows),
    }


def is_prime(n: int) -> bool:
    """Trial-division primality for the small declared range."""
    if n < 2:
        return False
    for p in range(2, isqrt(n) + 1):
        if n % p == 0:
            return False
    return True


def is_prime_power(n: int) -> bool:
    """True when ``n`` is ``p ** e`` for a prime ``p`` and ``e >= 1``."""
    if n < 2:
        return False
    for p in range(2, n + 1):
        if not is_prime(p):
            continue
        x = n
        while x % p == 0:
            x //= p
        if x == 1:
            return True
    return False


def sum_of_two_squares(n: int) -> Tuple[int, int] | None:
    """Return ``(a, b)`` with ``a <= b`` and ``a^2 + b^2 = n``, or ``None``."""
    if n < 0:
        return None
    limit = isqrt(n)
    for a in range(limit + 1):
        b2 = n - a * a
        b = isqrt(b2)
        if b >= a and b * b == b2:
            return (a, b)
    return None


def bruck_ryser_excludes(n: int) -> bool:
    """Bruck-Ryser exclusion: ``n = 1 or 2 (mod 4)`` and not a sum of two squares."""
    if n < 2:
        return False
    if n % 4 not in (1, 2):
        return False
    return sum_of_two_squares(n) is None


def prime_power_enumeration(max_order: int = PRIME_POWER_N_MAX) -> Dict[str, object]:
    """Classify orders ``2..max_order`` and apply Bruck-Ryser exactly."""
    rows = []
    prime_powers = []
    non_prime_powers = []
    excluded = []
    stalled = []
    for n in range(2, max_order + 1):
        pp = is_prime_power(n)
        squares = sum_of_two_squares(n)
        br = bruck_ryser_excludes(n)
        if pp:
            prime_powers.append(n)
            status = "prime power: construction applies (not built here)"
        elif br:
            excluded.append(n)
            status = "excluded by Bruck-Ryser"
        else:
            stalled.append(n)
            status = "stall: passes Bruck-Ryser; no GLM proof"
        if not pp:
            non_prime_powers.append(n)
        rows.append({
            "order": n,
            "prime_power": pp,
            "sum_of_two_squares": squares,
            "bruck_ryser_excludes": br,
            "status": status,
        })
    return {
        "max_order": max_order,
        "rows": rows,
        "prime_powers": prime_powers,
        "non_prime_powers": non_prime_powers,
        "bruck_ryser_excluded": excluded,
        "stalled": stalled,
    }


def _brief_facts() -> Dict[str, object]:
    """Read the four supplied raw briefs and check their Step 0 facts."""
    rows = []
    for row in SURVEY:
        raw = f"{row['target']}.agent.txt"
        path = source_material_item(f"erdos_lefttosolve_study/raw/{raw}")
        exists = path.is_file()
        text = path.read_text(encoding="utf-8") if exists else ""
        already = "STATUS: ALREADY SOLVED" in text
        pr_seen = (not row["pr"]) or (f"pull/{row['pr']}" in text)
        solved_match = already == bool(row["solved_upstream"])
        rows.append({
            "id": row["id"],
            "target": row["target"],
            "raw": raw,
            "brief_exists": exists,
            "brief_says_already_solved": already,
            "pr": row["pr"],
            "pr_seen": pr_seen,
            "verdict": row["verdict"],
            "ok": exists and solved_match and pr_seen,
        })
    return {"rows": rows, "all_ok": all(r["ok"] for r in rows)}


def _finite_wrong_results(sidon: Dict[str, object],
                          singer: Dict[str, object],
                          oblath: Dict[str, object],
                          harborth: Dict[str, object],
                          prime_powers: Dict[str, object]) -> List[Dict[str, object]]:
    """Turn every failed finite check into a named wrong-result event."""
    wrong: List[Dict[str, object]] = []
    if sidon["counts"] != {"1": 9, "2": 36, "3": 68} or sidon["total"] != 113:
        wrong.append({
            "candidate": "Erdos707", "kind": "wrong_result",
            "what": f"the Sidon box returned {sidon['total']} sets with counts "
                    f"{sidon['counts']} instead of 113 and 9/36/68"})
    if not singer["all_ok"]:
        wrong.append({
            "candidate": "Erdos707", "kind": "wrong_result",
            "what": "a declared Singer difference set failed its residue cover"})
    for pair in oblath["pairs"]:
        for violation in pair["violations"]:
            wrong.append({
                "candidate": "Erdos672", "kind": "wrong_result",
                "what": f"finite AP check found a perfect {pair['l']}-th power "
                        f"at (k,l)=({pair['k']},{pair['l']}), "
                        f"n={violation['n']}, d={violation['d']}, "
                        f"product={violation['product']}"})
    bad_harborth = [
        row["n"] for row in harborth["rows"]
        if not (row["identity"] and row["points_match"]
                and row["edges_match"])]
    if bad_harborth:
        wrong.append({
            "candidate": "Erdos1084", "kind": "wrong_result",
            "what": f"Harborth check failed at n={bad_harborth}"})
    if (prime_powers["prime_powers"] != [2, 3, 4, 5, 7, 8, 9, 11]
            or prime_powers["non_prime_powers"] != [6, 10]
            or prime_powers["bruck_ryser_excluded"] != [6]
            or prime_powers["stalled"] != [10]):
        wrong.append({
            "candidate": "Erdos723", "kind": "wrong_result",
            "what": "order classification differed: prime powers "
                    f"{prime_powers['prime_powers']}, non-prime-powers "
                    f"{prime_powers['non_prime_powers']}, Bruck-Ryser excluded "
                    f"{prime_powers['bruck_ryser_excluded']}, stalled "
                    f"{prime_powers['stalled']}"})
    return wrong


def _lane_logs(wrong_results: List[Dict[str, object]]) -> Dict[str, object]:
    """Every refusal, stall, trap and wrong-result count of the Lane A reading."""
    events = [
        {"candidate": "Erdos707", "kind": "refusal",
         "what": "universal embedding of every natural Sidon set of size at most 3 "
                 "is not proved by the GLM; the finite enumeration is a sample "
                 "and the verdict comes from the supplied brief (PR #5054)"},
        {"candidate": "Erdos672", "kind": "refusal",
         "what": "no universal statement about all coprime AP products is proved "
                 "by the GLM; 556 finite checks are shown and the verdict comes "
                 "from the supplied brief (PR #902)"},
        {"candidate": "Erdos1084", "kind": "refusal",
         "what": "Harborth's universal optimality is not proved by the GLM; the "
                 "exact identity and finite lattice constructions are shown and "
                 "the verdict comes from the supplied brief (PR #7646)"},
        {"candidate": "Erdos723", "kind": "refusal",
         "what": "the universal statement for all projective planes of order at "
                 "most 11 is not proved; no Lean proof is written or verified"},
        {"candidate": "Erdos723", "kind": "stall",
         "what": "order 10 is not excluded: Bruck-Ryser passes because "
                 "10 = 1^2 + 3^2; the GLM has no projective-plane search or "
                 "Lam-Thiel-Swiercz certificate"},
        {"candidate": "Erdos723", "kind": "trap",
         "what": "Bruck-Ryser excludes order 6, not order 10; treating "
                 "non-prime-power or not-a-sum-of-two-squares as an exclusion "
                 "would give a wrong reason for order 10"},
    ] + list(wrong_results)
    counts = {
        kind: sum(1 for e in events if e["kind"] == kind)
        for kind in ("refusal", "stall", "trap", "wrong_result")
    }
    return {"events": events, "counts": counts,
            "wrong_results": list(wrong_results)}


def lane_a_report() -> Dict[str, object]:
    """Recompute marks A1-A6 of ``studies/ERDOS_LANE_A_STUDY.md`` §3."""
    briefs = _brief_facts()
    sidon = sidon_enumeration()
    singer = singer_checks()
    oblath = oblath_enumeration()
    harborth = harborth_enumeration()
    prime_powers = prime_power_enumeration()
    wrong_results = _finite_wrong_results(
        sidon, singer, oblath, harborth, prime_powers)
    logs = _lane_logs(wrong_results)

    from . import exactness
    float_sites = exactness.module_float_sites(Path(__file__))
    bad_divisions = exactness.module_certain_float_divisions(Path(__file__))

    from ..runtime import toolbox
    tool_present = toolbox.tool_named("erdos lane") is not None
    route_ok = (toolbox.phrase_tool("run the erdos lane a study")
                == "tool erdos lane")

    a1 = (briefs["all_ok"] and len(briefs["rows"]) == 4
          and [r["id"] for r in briefs["rows"]]
          == ["Erdos707", "Erdos672", "Erdos1084", "Erdos723"])
    a2 = (sidon["counts"] == {"1": 9, "2": 36, "3": 68}
          and sidon["total"] == 113 and singer["all_ok"])
    a3 = (len(oblath["pairs"]) == 4
          and [p["checked"] for p in oblath["pairs"]] == [139, 139, 139, 139]
          and oblath["total_checked"] == 556
          and oblath["total_violations"] == 0)
    a4 = (len(harborth["rows"]) == HARBORTH_N_MAX
          and harborth["all_identity"] and harborth["all_points_match"]
          and harborth["all_edges_match"])
    counts = logs["counts"]
    a5 = (prime_powers["prime_powers"] == [2, 3, 4, 5, 7, 8, 9, 11]
          and prime_powers["non_prime_powers"] == [6, 10]
          and prime_powers["bruck_ryser_excluded"] == [6]
          and prime_powers["stalled"] == [10]
          and sum_of_two_squares(10) == (1, 3)
          and counts == {"refusal": 4, "stall": 1, "trap": 1,
                         "wrong_result": 0})
    a6 = (tool_present and route_ok and not float_sites
          and not bad_divisions)

    marks: List[Dict[str, object]] = [
        {"mark": "A1",
         "says": "the four supplied briefs are read and keep their Step 0 "
                 "verdicts: 707/672/1084 already solved upstream with PRs "
                 "#5054/#902/#7646, 723 still open on the desk",
         "holds": a1},
        {"mark": "A2",
         "says": "the Sidon box 0..8 has 9 size-1, 36 size-2 and 68 size-3 "
                 "sets (113 total), and the Singer checks at (v,k)=(7,3) and "
                 "(13,4) hold",
         "holds": a2},
        {"mark": "A3",
         "says": "the four (k,l) pairs each check 139 coprime APs at n<=40, "
                 "d<=5 (556 total) and none has a perfect l-th power product",
         "holds": a3},
        {"mark": "A4",
         "says": "for n=1..12 the exact identity 3N-sqrt(12N-3)=9n^2+3n holds, "
                 "the hexagonal ball has N=3n^2+3n+1 points and its unit-edge "
                 "count equals 9n^2+3n",
         "holds": a4},
        {"mark": "A5",
         "says": "orders 2..11 give prime powers 2,3,4,5,7,8,9,11 and "
                 "non-prime-powers 6,10; Bruck-Ryser excludes 6 only; 10 "
                 "stalls with the 1^2+3^2 witness; the logs hold 4 refusals, "
                 "1 stall, 1 trap and 0 wrong results",
         "holds": a5},
        {"mark": "A6",
         "says": "`tool erdos lane` and the English route exist, and the "
                 "module has no float site or certain float division",
         "holds": a6},
    ]
    held = sum(1 for m in marks if m["holds"])
    return {
        "marks": marks,
        "held": held,
        "of": len(marks),
        "holds": all(m["holds"] for m in marks),
        "briefs": briefs,
        "sidon": sidon,
        "singer": singer,
        "oblath": oblath,
        "harborth": harborth,
        "prime_powers": prime_powers,
        "logs": logs,
        "exactness": {"float_sites": float_sites,
                      "certain_float_divisions": bad_divisions},
    }


def lane_a_tool_text(report: Dict[str, object]) -> Dict[str, object]:
    """The marks-first text and figures of ``tool erdos lane``."""
    briefs = {row["id"]: row for row in report["briefs"]["rows"]}
    sidon = report["sidon"]
    oblath = report["oblath"]
    harborth = report["harborth"]
    prime_powers = report["prime_powers"]
    logs = report["logs"]
    counts = logs["counts"]
    marks = f"{report['held']}/{report['of']}"
    singer_pairs = ", ".join(
        f"({row['v']},{row['size']})" for row in report["singer"]["rows"])
    singer_word = "hold" if report["singer"]["all_ok"] else "FAIL"
    h_rows = harborth["rows"]
    first = h_rows[0] if h_rows else {}
    last = h_rows[-1] if h_rows else {}
    pp_list = ", ".join(map(str, prime_powers["prime_powers"]))
    non_list = ", ".join(map(str, prime_powers["non_prime_powers"]))
    excluded_list = ", ".join(map(str, prime_powers["bruck_ryser_excluded"]))
    stalled_list = ", ".join(map(str, prime_powers["stalled"]))
    harborth_ok = (harborth["all_identity"] and harborth["all_points_match"]
                   and harborth["all_edges_match"])
    text = (
        f"erdos lane a: marks {marks} met; {len(briefs)} surveyed candidates "
        f"are read under Lane A. Erdos707: {sidon['total']} Sidon sets of size "
        f"1..{SIDON_MAX_SIZE} in 0..{SIDON_MAX_ELEMENT} "
        f"({sidon['counts']['1']}/{sidon['counts']['2']}/"
        f"{sidon['counts']['3']}); Singer checks at {singer_pairs} "
        f"{singer_word}; verdict: {briefs['Erdos707']['verdict']}. "
        f"Erdos672: {oblath['total_checked']} coprime AP products checked for "
        f"{len(oblath['pairs'])} (k,l) pairs, {oblath['total_violations']} "
        f"perfect powers; verdict: {briefs['Erdos672']['verdict']}. "
        f"Erdos1084: exact identity and {len(h_rows)} hexagonal lattice cases "
        f"from n={first.get('n')} to {last.get('n')} "
        f"({first.get('points')} points/{first.get('edges')} edges to "
        f"{last.get('points')}/{last.get('edges')}), all match: "
        f"{harborth_ok}; verdict: {briefs['Erdos1084']['verdict']}. "
        f"Erdos723: prime powers {pp_list}; non-prime-powers {non_list}; "
        f"Bruck-Ryser excludes {excluded_list}; stalled orders {stalled_list}; "
        f"verdict: {briefs['Erdos723']['verdict']}. Logs: "
        f"{counts['refusal']} refusals, {counts['stall']} stall, "
        f"{counts['trap']} trap, {counts['wrong_result']} wrong results.")
    return {
        "text": text,
        "figures": {
            "marks": marks,
            "held": report["held"],
            "of": report["of"],
            "candidates": len(briefs),
            "sidon_sets": sidon["total"],
            "ap_checks": oblath["total_checked"],
            "harborth_cases": len(h_rows),
            "prime_power_orders": len(prime_powers["prime_powers"]),
            "excluded_orders": prime_powers["bruck_ryser_excluded"],
            "stalled_orders": prime_powers["stalled"],
            "refusals": counts["refusal"],
            "stalls": counts["stall"],
            "traps": counts["trap"],
            "wrong_results": counts["wrong_result"],
        },
    }


if __name__ == "__main__":  # pragma: no cover
    rep = lane_a_report()
    for mark in rep["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    print(lane_a_tool_text(rep)["text"])
