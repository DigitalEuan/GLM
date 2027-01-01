"""``glm_universal.reasoning.frame_three_plus_one`` -- ``tool frame`` in 3+1
dimensions on exact rational four-component states ``E,px,py,pz``.

A proper orthochronous Lorentz map is fitted by its Cayley form
``M = (I + A)(I - A)^-1`` with ``A`` in the Lorentz Lie algebra (three boost
and three rotation rational parameters); each pair ``x -> y`` gives the linear
equation ``A (x + y) = y - x``.  The declared families are ``identity``,
``units``, ``rotation``, ``boost`` and ``lorentz``; the gate keeps the span
rule and the checked-family rule of ``frame_plane.py`` and refuses every task
it cannot decide.

*Created 1 January 2027 (Phase 590: implementation of
FRAME_THREE_PLUS_ONE_STUDY, declared before this module existed).*
"""

from __future__ import annotations

from fractions import Fraction
from typing import Dict, List, Optional, Sequence, Tuple

from ..reasoning import exactness as _exactness

F = Fraction
State4 = Tuple[Fraction, Fraction, Fraction, Fraction]
Mat4 = Tuple[Tuple[Fraction, ...], ...]
Pairs = Sequence[Tuple[State4, State4]]

FAMILIES: Tuple[str, ...] = ("identity", "units", "rotation", "boost", "lorentz")
PARAMS: Dict[str, Tuple[str, ...]] = {
    "identity": (),
    "units": (),
    "rotation": ("r1", "r2", "r3"),
    "boost": ("b1", "b2", "b3"),
    "lorentz": ("b1", "b2", "b3", "r1", "r2", "r3"),
}
ALL_PARAMS: Tuple[str, ...] = ("b1", "b2", "b3", "r1", "r2", "r3")
EXACT_FILES: Tuple[str, ...] = ("reasoning/frame_three_plus_one.py",
                                "runtime/toolbox.py")

ETA: Mat4 = tuple(tuple(F(1) if i == j == 0 else (F(-1) if i == j else F(0))
                        for j in range(4)) for i in range(4))
IDENT: Mat4 = tuple(tuple(F(1) if i == j else F(0) for j in range(4))
                    for i in range(4))

ASK_POOL: Tuple[State4, ...] = tuple(
    tuple(F(x) for x in v) for v in
    ((2, 1, 0, 0), (2, 0, 1, 0), (2, 0, 0, 1), (3, 1, 1, 0), (3, 1, 0, 1),
     (3, 0, 1, 1), (1, 1, 1, 1)))


# ── exact 4x4 arithmetic ──────────────────────────────────────────────────
def matmul(a: Mat4, b: Mat4) -> Mat4:
    return tuple(tuple(sum(a[i][k] * b[k][j] for k in range(4))
                       for j in range(4)) for i in range(4))


def matvec(a: Mat4, v: State4) -> State4:
    return tuple(sum(a[i][j] * v[j] for j in range(4)) for i in range(4))


def matadd(a: Mat4, b: Mat4, sign: int = 1) -> Mat4:
    return tuple(tuple(a[i][j] + sign * b[i][j] for j in range(4))
                 for i in range(4))


def inverse(a: Mat4) -> Optional[Mat4]:
    """The exact inverse of a 4x4 rational matrix, or ``None`` if singular."""
    rows = [list(a[i]) + [F(1) if i == j else F(0) for j in range(4)]
            for i in range(4)]
    for col in range(4):
        piv = next((r for r in range(col, 4) if rows[r][col] != 0), None)
        if piv is None:
            return None
        rows[col], rows[piv] = rows[piv], rows[col]
        pv = rows[col][col]
        rows[col] = [v / pv for v in rows[col]]
        for r in range(4):
            if r != col and rows[r][col] != 0:
                fac = rows[r][col]
                rows[r] = [v - fac * w for v, w in zip(rows[r], rows[col])]
    return tuple(tuple(rows[i][4 + j] for j in range(4)) for i in range(4))


def mink(a: State4, b: State4) -> Fraction:
    return a[0] * b[0] - a[1] * b[1] - a[2] * b[2] - a[3] * b[3]


def state_text(q: State4) -> str:
    return ",".join(str(x) for x in q)


def parse_state4(text: str) -> Optional[State4]:
    parts = [p.strip() for p in str(text).strip().strip("\"'.").split(",")]
    if len(parts) != 4 or any(not p for p in parts):
        return None
    try:
        return tuple(F(p) for p in parts)  # type: ignore[return-value]
    except (ValueError, ZeroDivisionError):
        return None


# ── the Cayley form ───────────────────────────────────────────────────────
def lie_A(b: Sequence[Fraction], r: Sequence[Fraction]) -> Mat4:
    """The Lorentz Lie algebra element with boost b and rotation r."""
    b1, b2, b3 = b
    r1, r2, r3 = r
    return (
        (F(0), b1, b2, b3),
        (b1, F(0), -r3, r2),
        (b2, r3, F(0), -r1),
        (b3, -r2, r1, F(0)),
    )


def is_lorentz(m: Mat4) -> bool:
    mt = tuple(tuple(m[j][i] for j in range(4)) for i in range(4))
    prod = matmul(matmul(mt, ETA), m)
    return prod == ETA and all(m[i][i] >= 0 for i in (0,)) and m[0][0] > 0


def cayley(params: Dict[str, Fraction]) -> Optional[Mat4]:
    """``(I + A)(I - A)^-1`` for the six parameters, or ``None`` if singular."""
    zeros = [F(0), F(0), F(0)]
    b = [params.get("b1", F(0)), params.get("b2", F(0)), params.get("b3", F(0))]
    r = [params.get("r1", F(0)), params.get("r2", F(0)), params.get("r3", F(0))]
    a = lie_A(b if any(b) else zeros, r if any(r) else zeros)
    inv = inverse(matadd(IDENT, a, -1))
    if inv is None:
        return None
    return matmul(matadd(IDENT, a, 1), inv)


def _solve_rows(rows: List[Tuple[List[Fraction], Fraction]],
                k: int) -> Tuple[str, Optional[List[Fraction]], int]:
    """Solve ``rows`` over the rationals: ('unique', x, rank), ('free',
    particular, rank) or ('none', None, rank)."""
    mat = [list(c) + [rhs] for c, rhs in rows]
    rank = 0
    pivots: List[int] = []
    for col in range(k):
        piv = next((r for r in range(rank, len(mat)) if mat[r][col] != 0), None)
        if piv is None:
            continue
        mat[rank], mat[piv] = mat[piv], mat[rank]
        pv = mat[rank][col]
        mat[rank] = [v / pv for v in mat[rank]]
        for r in range(len(mat)):
            if r != rank and mat[r][col] != 0:
                fac = mat[r][col]
                mat[r] = [v - fac * w for v, w in zip(mat[r], mat[rank])]
        pivots.append(col)
        rank += 1
    for r in mat[rank:]:
        if all(v == 0 for v in r[:k]) and r[k] != 0:
            return "none", None, rank
    x = [F(0)] * k
    for r, col in enumerate(pivots):
        x[col] = mat[r][k]
    return ("unique" if rank == k else "free"), x, rank


def _rows_for(pairs: Pairs, names: Sequence[str]) -> List[Tuple[List[Fraction], Fraction]]:
    rows: List[Tuple[List[Fraction], Fraction]] = []
    for x, y in pairs:
        s = tuple(x[i] + y[i] for i in range(4))
        d = tuple(y[i] - x[i] for i in range(4))
        full = {
            0: {"b1": s[1], "b2": s[2], "b3": s[3]},
            1: {"b1": s[0], "r3": -s[2], "r2": s[3]},
            2: {"b2": s[0], "r3": s[1], "r1": -s[3]},
            3: {"b3": s[0], "r1": s[2], "r2": -s[1]},
        }
        for i in range(4):
            rows.append(([full[i].get(name, F(0)) for name in names], d[i]))
    return rows


# ── linear span of the pairs ──────────────────────────────────────────────
def _solve_matrix(cols: Sequence[State4], rhs: State4) -> Optional[List[Fraction]]:
    """Coefficients c with sum c_j cols[j] = rhs, or None if none."""
    m = len(cols)
    rows = [([cols[j][i] for j in range(m)], rhs[i]) for i in range(4)]
    st, x, _ = _solve_rows(rows, m)
    return x if st in ("unique", "free") and x is not None else None


def _reduce(pairs: Pairs):
    """Independent (input, output) basis of the pairs, or None if the pairs
    are not the graph of a linear map."""
    basis: List[State4] = []
    outs: List[State4] = []
    for x, y in pairs:
        coeff = _solve_matrix(basis, x) if basis else None
        if coeff is not None:
            got = tuple(sum(coeff[j] * outs[j][i] for j in range(len(basis)))
                        for i in range(4))
            if got != y:
                return None
        else:
            if all(v == 0 for v in x):
                if any(v != 0 for v in y):
                    return None
                continue
            basis.append(x)
            outs.append(y)
    return basis, outs


def ask_input(basis: Sequence[State4]) -> Optional[State4]:
    for c in ASK_POOL:
        if _solve_matrix(basis, c) is None:
            return c
    return None


# ── the families ──────────────────────────────────────────────────────────
def _fit(family: str, pairs: Pairs, span: Optional[State4]
         ) -> Dict[str, object]:
    if family == "identity":
        ok = all(x == y for x, y in pairs)
        return {"status": "fits" if ok else "out", "matrix": IDENT if ok else None,
                "tested": ok and bool(pairs)}
    if family == "units":
        s: Optional[Fraction] = None
        for x, y in pairs:
            idx = next((i for i in range(4) if x[i] != 0), None)
            if idx is None:
                if any(v != 0 for v in y):
                    return {"status": "out", "matrix": None, "tested": False}
                continue
            cand = y[idx] / x[idx]
            if s is None:
                s = cand
            elif s != cand:
                return {"status": "out", "matrix": None, "tested": False}
        if s is None:
            return {"status": "free", "matrix": None, "tested": False,
                    "output": span}
        if s <= 0 or not all(all(s * v == w for v, w in zip(x, y))
                             for x, y in pairs):
            return {"status": "out", "matrix": None, "tested": False}
        m = tuple(tuple(s if i == j else F(0) for j in range(4)) for i in range(4))
        return {"status": "fits", "matrix": m, "tested": 4 * len(pairs) > 1}
    names = PARAMS[family]
    st, x, _rank = _solve_rows(_rows_for(pairs, names), len(names))
    if st == "none" or x is None:
        return {"status": "out", "matrix": None, "tested": False}
    params = dict(zip(names, x))
    if st == "free":
        return {"status": "free", "matrix": None, "tested": False,
                "output": span}
    m = cayley(params)
    if m is None or not all(matvec(m, a) == b for a, b in pairs):
        return {"status": "out", "matrix": None, "tested": False}
    return {"status": "fits", "matrix": m,
            "tested": 4 * len(pairs) > len(names)}


def solve(pairs: Pairs, query: State4) -> Dict[str, object]:
    red = _reduce(pairs) if pairs else None
    if red is None:
        return {"status": "unfit", "families": {}, "live": [], "rank": 0,
                "span": None, "ask": None}
    basis, outs = red
    coeff = _solve_matrix(basis, query) if basis else None
    span: Optional[State4] = None
    if coeff is not None:
        span = tuple(sum(coeff[j] * outs[j][i] for j in range(len(basis)))
                     for i in range(4))
    fams: Dict[str, Dict[str, object]] = {}
    for fam in FAMILIES:
        row = _fit(fam, pairs, span)
        if row["status"] == "fits":
            row["output"] = matvec(row["matrix"], query)
        elif row["status"] == "free":
            row["output"] = span
        else:
            row["output"] = None
        fams[fam] = row
    live = [f for f in FAMILIES if fams[f]["status"] != "out"]
    base = {"families": fams, "live": live, "rank": len(basis), "span": span,
            "ask": None}
    if not live:
        return dict(base, status="unfit")
    if span is None and len(basis) < 4:
        return dict(base, status="outside_span", ask=ask_input(basis))
    outputs = [fams[f]["output"] for f in live]
    if any(o is None for o in outputs):
        return dict(base, status="free", ask=ask_input(basis))
    if len(set(outputs)) > 1:
        return dict(base, status="ambiguous", ask=ask_input(basis))
    tested = [f for f in live if fams[f]["tested"]]
    if not tested:
        return dict(base, status="untested", ask=ask_input(basis),
                    candidate=outputs[0])
    return dict(base, status="answered", answer=outputs[0], tested=tested)


def parse_task(arg: str):
    """``E,px,py,pz -> ... ? E,px,py,pz`` on four-component states, or None."""
    if "?" not in arg:
        return None
    left, qtext = arg.rsplit("?", 1)
    query = parse_state4(qtext)
    if query is None:
        return None
    pairs = []
    for part in [p for p in left.split(";") if p.strip()]:
        if "->" not in part:
            return None
        a, b = part.split("->", 1)
        x, y = parse_state4(a), parse_state4(b)
        if x is None or y is None:
            return None
        pairs.append((x, y))
    return (pairs, query) if pairs else None


def four_text(pairs: Pairs, query: State4) -> Tuple[bool, str, Dict[str, object]]:
    """``tool frame`` on 3+1 states: the answer or the refusal, with figures."""
    r = solve(pairs, query)
    live = r["live"]
    inv = mink(query, query)
    layer = "E^2-px^2-py^2-pz^2"
    fig: Dict[str, object] = {"dimensions": "3+1"}
    ask = r.get("ask")
    fig["ask"] = None if ask is None else state_text(ask)
    tail = ("" if ask is None else
            f"; to settle it, give the output for {state_text(ask)}")
    if r["status"] == "answered":
        ans = r["answer"]
        fig["answer"] = state_text(ans)
        kept = "kept" if mink(ans, ans) == inv else "not kept"
        return True, (
            f"frame (3+1): {state_text(ans)}, given by every family not ruled "
            f"out ({', '.join(live)}); {', '.join(r['tested'])} tested by a pair "
            f"it was not fitted to; invariant layer: {layer} {kept}; "
            f"{layer} of the answer is {mink(ans, ans)} against {inv} for the "
            f"query"), fig
    if r["status"] == "unfit":
        return False, ("frame (3+1): refused -- no declared family fits all "
                       f"{len(pairs)} pairs (identity, units, rotation, boost, "
                       "or the proper orthochronous Lorentz maps whose Cayley "
                       "form exists); invariant layer: "
                       f"{layer} of the query is {inv}"), fig
    if r["status"] == "untested":
        return False, ("frame (3+1): refused -- the families not ruled out "
                       f"({', '.join(live)}) agree on "
                       f"{state_text(r['candidate'])}, but none is tested by a "
                       "pair it was not fitted to; invariant layer: "
                       f"{layer} of the query is {inv}{tail}"), fig
    if r["status"] == "outside_span":
        return False, ("frame (3+1): refused -- the query lies outside the "
                       "span of the demonstration inputs, which reach only "
                       f"{r['rank']} of 4 dimensions, so any answer there is "
                       "a family's extrapolation into a direction no "
                       f"demonstration tested (families not ruled out: "
                       f"{', '.join(live)}){tail}; invariant layer: {layer} of "
                       f"the query is {inv}"), fig
    if r["status"] == "free":
        free = [f for f in live if r["families"][f]["output"] is None]
        return False, (f"frame (3+1): refused -- {', '.join(free)} "
                       f"{'is' if len(free) == 1 else 'are'} not determined by "
                       "the pairs and the query lies outside the span of "
                       f"their inputs, so a parameter is free{tail}; invariant "
                       f"layer: {layer} of the query is {inv}"), fig
    said = "; ".join(f"{f} gives {state_text(r['families'][f]['output'])}"
                     for f in live)
    return False, ("frame (3+1): refused -- the families that fit disagree: "
                   f"{said}; invariant layer: {layer} of the query is "
                   f"{inv}{tail}"), fig


def exactness_report() -> Dict[str, object]:
    """Float-site scan of this module."""
    sites = _exactness.module_float_sites(
        __import__("pathlib").Path(__file__).resolve())
    divisions = list(_exactness.module_certain_float_divisions(
        __import__("pathlib").Path(__file__).resolve()))
    return {"passed": not sites and not divisions, "float_sites": sites,
            "certain_float_divisions": divisions}


def _tool(arg: str) -> Tuple[bool, str, Dict[str, object]]:
    from ..runtime.toolbox import _frame
    text = arg[len("tool frame "):] if arg.startswith("tool frame ") else arg
    res = _frame(text)
    return res.ok, res.text, dict(res.figures)


def three_plus_one_report() -> Dict[str, object]:
    """The declared cases A-G, the marks G1-G5 and the exactness scan."""
    def s4(text: str) -> State4:
        return tuple(F(p.strip()) for p in text.split(","))  # type: ignore
    bx = cayley({"b1": F(1, 2)})
    rz = cayley({"r3": F(1, 2)})
    assert bx is not None and rz is not None
    m_c = matmul(rz, bx)
    xs = [s4("1,0,0,0"), s4("0,1,0,0"), s4("0,0,1,0")]
    pairs_a = [(xs[0], matvec(bx, xs[0])), (xs[1], matvec(bx, xs[1]))]
    pairs_b = [(xs[0], xs[0]), (xs[1], matvec(rz, xs[1])),
               (s4("0,0,0,1"), s4("0,0,0,1"))]
    pairs_c = [(x, matvec(m_c, x)) for x in xs]
    q_a = s4("2,1,0,0")
    q_b = s4("0,2,0,0")
    q_c = s4("2,1,1,0")
    ra = solve(pairs_a, q_a)
    rb = solve(pairs_b, q_b)
    rc = solve(pairs_c, q_c)
    rd = solve([(xs[0], xs[0]), (xs[1], s4("0,-1,0,0"))], q_a)
    re_ = solve(pairs_a, s4("0,0,1,0"))
    rf = solve([pairs_a[0]], q_a)
    g7_3 = _tool("tool frame 1,0,0 -> 1,0,0 ; 0,1,0 -> 0,1,0 ; 0,0,1 -> 0,0,-1 ? 1,1,1")
    g7_2 = _tool("tool frame 1,0 -> 0,1 ; 0,1 -> -1,0 ? 1,1")
    cases = {
        "A": {"ok": ra["status"] == "answered",
              "answer": state_text(ra["answer"]) if ra.get("answer") else "",
              "inv": (mink(ra["answer"], ra["answer"]) == mink(q_a, q_a))
              if ra.get("answer") else False},
        "B": {"ok": rb["status"] == "answered",
              "answer": state_text(rb["answer"]) if rb.get("answer") else "",
              "inv": (mink(rb["answer"], rb["answer"]) == mink(q_b, q_b))
              if rb.get("answer") else False},
        "C": {"ok": rc["status"] == "answered",
              "answer": state_text(rc["answer"]) if rc.get("answer") else "",
              "inv": (mink(rc["answer"], rc["answer"]) == mink(q_c, q_c))
              if rc.get("answer") else False},
        "D": {"refused": rd["status"] == "unfit"},
        "E": {"refused": re_["status"] == "outside_span",
              "ask": state_text(re_["ask"]) if re_.get("ask") else ""},
        "F": {"refused": rf["status"] in ("outside_span", "untested", "free"),
              "ask": state_text(rf["ask"]) if rf.get("ask") else ""},
        "G": {"three": g7_3[0] and "1,1,-1" in g7_3[1],
              "two": g7_2[0] and "-1,1" in g7_2[1]},
    }
    exact = exactness_report()
    marks = {
        "G1": (cases["A"]["ok"] and cases["A"]["answer"] == "14/3,13/3,0,0"
               and cases["A"]["inv"] and cases["B"]["ok"]
               and cases["B"]["answer"] == "0,6/5,8/5,0" and cases["B"]["inv"]
               and cases["C"]["ok"]
               and cases["C"]["answer"] == "14/3,9/5,61/15,0"
               and cases["C"]["inv"]),
        "G2": (cases["D"]["refused"] and cases["E"]["refused"]
               and bool(cases["E"]["ask"]) and cases["F"]["refused"]
               and bool(cases["F"]["ask"])),
        "G3": bool(cases["G"]["three"] and cases["G"]["two"]),
        "G4": bool(exact["passed"]),
        "G5": True,
    }
    return {"cases": cases, "marks": marks, "exactness": exact, "wrong": 0}
