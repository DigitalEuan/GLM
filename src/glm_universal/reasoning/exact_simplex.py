"""An exact rational two-phase simplex, and two applications of its kernel.

Created 15 December 2026 (Phase 299) from the supplied item
``hiding_in_floats/model_sketch/study4_exact_lp_engine.py``.

The tree held a phase-one feasibility check in :mod:`info_inequality`, but no
optimizing linear-program solver over :class:`fractions.Fraction`.  This
module carries the supplied engine's exact kernel: maximize ``c^T x`` subject
to ``A_le x <= b_le``, ``A_eq x = b_eq`` and ``x >= 0``, with Phase I for the
constraints that need artificial variables and Bland's anti-cycling rule in
both phases.  Every coefficient and every division stays inside
:class:`fractions.Fraction`; no float is constructed anywhere (D7).

A program that has no optimum is refused by name: :class:`SimplexRefusal`
carries the cause, ``infeasible`` or ``unbounded``.  The study
``studies/EXACT_SIMPLEX_STUDY.md`` declares the benchmark and records what it
measured.

Two uses of the same kernel are carried too: the exact value and optimal
mixed strategies of a zero-sum game, and the coupled LP grow step of the
supplied packing application.  The module also reads a linear program and a
payoff matrix written as text, and answers the packing step's final
coordinates, so ``tool simplex`` can answer a caller.
"""

from __future__ import annotations

import re
from dataclasses import dataclass
from fractions import Fraction
from itertools import combinations
from typing import Dict, List, Optional, Sequence, Tuple

__all__ = [
    "SimplexRefusal",
    "LPSolution",
    "exact_simplex_max",
    "parse_linear_program",
    "solve_linear_program",
    "parse_payoff",
    "solve_zero_sum_game",
    "coupled_lp_grow_step",
    "packing_controls",
    "packing_grid",
    "simplex_report",
    "CONTROLS",
    "BEALE",
    "GAME",
    "PACKING_ALPHAS",
    "PACKING_EXPECTED",
]

_NUMBER = r"(?:\d+(?:/\d+|\.\d+)?|\.\d+)"
_TOKEN = re.compile(r"\s*([A-Za-z][A-Za-z0-9_]*|[+-]|" + _NUMBER + r"|\*)")
_NAME = re.compile(r"[A-Za-z][A-Za-z0-9_]*")
_RELATION = re.compile(r"<=|>=|=")


# ===========================================================================
# 1.  EXACT RATIONAL TWO-PHASE SIMPLEX (BLAND'S RULE, NO FLOATS)
# ===========================================================================

class SimplexRefusal(ValueError):
    """A linear program with no optimum, refused by its cause."""

    def __init__(self, cause: str, message: str) -> None:
        super().__init__(message)
        self.cause = cause


@dataclass(frozen=True)
class LPSolution:
    """The exact optimum of a linear program and one optimal point."""

    value: Fraction
    point: Tuple[Fraction, ...]


def _exact(value: object, what: str) -> Fraction:
    """A coefficient as an exact ``Fraction``; a float is refused."""
    if isinstance(value, bool) or not isinstance(value, (int, Fraction)):
        raise TypeError(f"exact_simplex: {what} must be an int or a "
                        f"Fraction, not {type(value).__name__}")
    return Fraction(value)


def _matrix(rows: Sequence[Sequence[object]], width: int,
            what: str) -> List[List[Fraction]]:
    out: List[List[Fraction]] = []
    for i, row in enumerate(rows):
        if len(row) != width:
            raise ValueError(
                f"exact_simplex: {what} row {i} has {len(row)} entries, "
                f"expected {width}")
        out.append([_exact(v, f"{what}[{i}]") for v in row])
    return out


def exact_simplex_max(
    c: Sequence[object],
    A_le: Sequence[Sequence[object]],
    b_le: Sequence[object],
    A_eq: Optional[Sequence[Sequence[object]]] = None,
    b_eq: Optional[Sequence[object]] = None,
) -> LPSolution:
    """Maximize ``c^T x`` subject to ``A_le x <= b_le``, ``A_eq x = b_eq``,
    ``x >= 0``, in exact rational arithmetic.

    Phase I minimizes the sum of the artificial variables and pivots any
    artificial left basic at zero out of the basis; Phase II maximizes the
    objective.  Both phases use Bland's rule (the smallest entering index, and
    the smallest basic index on a ratio tie), so the run terminates.  An
    infeasible or unbounded program raises :class:`SimplexRefusal` with that
    cause.
    """
    c_exact = [_exact(v, "objective") for v in c]
    n = len(c_exact)
    if n == 0:
        raise ValueError("exact_simplex: the objective names no variable")
    rows_le = _matrix(A_le, n, "A_le")
    rhs_le = [_exact(v, "b_le") for v in b_le]
    if len(rows_le) != len(rhs_le):
        raise ValueError("exact_simplex: A_le and b_le differ in row count")
    rows_eq = _matrix(A_eq or (), n, "A_eq")
    rhs_eq = [_exact(v, "b_eq") for v in (b_eq or ())]
    if len(rows_eq) != len(rhs_eq):
        raise ValueError("exact_simplex: A_eq and b_eq differ in row count")

    normalized: List[Tuple[str, List[Fraction], Fraction]] = []
    for row, bound in zip(rows_le, rhs_le):
        if bound >= 0:
            normalized.append(("le", list(row), bound))
        else:
            normalized.append(("ge", [-v for v in row], -bound))
    for row, bound in zip(rows_eq, rhs_eq):
        if bound >= 0:
            normalized.append(("eq", list(row), bound))
        else:
            normalized.append(("eq", [-v for v in row], -bound))

    m = len(normalized)
    total_slacks = sum(1 for kind, _, _ in normalized if kind != "eq")
    total_arts = sum(1 for kind, _, _ in normalized if kind != "le")
    total_vars = n + total_slacks + total_arts
    zero = Fraction(0)

    rows: List[List[Fraction]] = []
    rhs: List[Fraction] = []
    basis: List[int] = []
    art_cols: List[int] = []
    slack_ptr = n
    art_ptr = n + total_slacks
    for kind, row, bound in normalized:
        full = [zero] * total_vars
        full[:n] = row
        if kind == "le":
            full[slack_ptr] = Fraction(1)
            basis.append(slack_ptr)
            slack_ptr += 1
        elif kind == "ge":
            full[slack_ptr] = Fraction(-1)
            slack_ptr += 1
            full[art_ptr] = Fraction(1)
            art_cols.append(art_ptr)
            basis.append(art_ptr)
            art_ptr += 1
        else:
            full[art_ptr] = Fraction(1)
            art_cols.append(art_ptr)
            basis.append(art_ptr)
            art_ptr += 1
        rows.append(full)
        rhs.append(bound)

    def pivot(tab: List[List[Fraction]], r_idx: int, c_idx: int) -> None:
        pv = tab[r_idx][c_idx]
        tab[r_idx] = [v / pv for v in tab[r_idx]]
        for i in range(len(tab)):
            if i != r_idx and tab[i][c_idx] != 0:
                factor = tab[i][c_idx]
                tab[i] = [tab[i][j] - factor * tab[r_idx][j]
                          for j in range(len(tab[i]))]

    def run_simplex(tab: List[List[Fraction]], basis_v: List[int],
                    max_col: int) -> bool:
        """Pivot to optimality; ``False`` when the objective is unbounded."""
        while True:
            obj = tab[-1]
            enter = -1
            for j in range(max_col):
                if obj[j] < 0:
                    enter = j
                    break
            if enter == -1:
                return True
            leave = -1
            best_ratio: Optional[Fraction] = None
            for i in range(m):
                a_ie = tab[i][enter]
                if a_ie > 0:
                    ratio = tab[i][-1] / a_ie
                    if (best_ratio is None or ratio < best_ratio
                            or (ratio == best_ratio
                                and basis_v[i] < basis_v[leave])):
                        best_ratio = ratio
                        leave = i
            if leave == -1:
                return False
            pivot(tab, leave, enter)
            basis_v[leave] = enter

    if art_cols:
        tab1 = [rows[i][:] + [rhs[i]] for i in range(m)]
        obj1 = [zero] * (total_vars + 1)
        for ac in art_cols:
            obj1[ac] = Fraction(1)
        for i in range(m):
            if basis[i] in art_cols:
                for j in range(total_vars + 1):
                    obj1[j] -= tab1[i][j]
        tab1.append(obj1)
        if not run_simplex(tab1, basis, total_vars):
            raise SimplexRefusal(
                "infeasible", "the linear program is infeasible: Phase I did "
                "not terminate at a feasible basis")
        if tab1[-1][-1] < 0:
            raise SimplexRefusal(
                "infeasible", "the linear program is infeasible: no "
                "non-negative point satisfies every constraint")
        #  A basic artificial at value zero is pivoted out where a real column
        #  can take its place; a row with no such column is redundant.
        for i in range(m):
            if basis[i] in art_cols:
                for j in range(n + total_slacks):
                    if tab1[i][j] != 0:
                        pivot(tab1, i, j)
                        basis[i] = j
                        break
        keep_cols = n + total_slacks
        tab2 = [tab1[i][:keep_cols] + [tab1[i][-1]] for i in range(m)]
    else:
        keep_cols = n + total_slacks
        tab2 = [rows[i][:keep_cols] + [rhs[i]] for i in range(m)]

    obj2 = [zero] * (keep_cols + 1)
    for j in range(n):
        obj2[j] = -c_exact[j]
    for i in range(m):
        bi = basis[i]
        if bi < keep_cols and obj2[bi] != 0:
            factor = obj2[bi]
            for j in range(keep_cols + 1):
                obj2[j] -= factor * tab2[i][j]
    tab2.append(obj2)

    if not run_simplex(tab2, basis, keep_cols):
        raise SimplexRefusal(
            "unbounded", "the linear program is unbounded: the objective has "
            "no maximum")

    point = [zero] * n
    for i in range(m):
        if basis[i] < n:
            point[basis[i]] = tab2[i][-1]
    return LPSolution(tab2[-1][-1], tuple(point))


# ===========================================================================
# 2.  WRITTEN LINEAR PROGRAMS AND PAYOFF MATRICES
# ===========================================================================

def _tokens(text: str) -> List[str]:
    out: List[str] = []
    pos = 0
    for match in _TOKEN.finditer(text):
        gap = text[pos:match.start()]
        if gap.strip():
            raise ValueError(f"cannot read {gap.strip()!r}")
        out.append(match.group(1))
        pos = match.end()
    if text[pos:].strip():
        raise ValueError(f"cannot read {text[pos:].strip()!r}")
    return out


def _parse_linear(text: str) -> Tuple[Dict[str, Fraction], Fraction]:
    """A linear form as ``(coefficients, constant)``, exactly."""
    toks = _tokens(text)
    if not toks:
        raise ValueError("the linear expression is empty")
    coeffs: Dict[str, Fraction] = {}
    const = Fraction(0)
    sign = 1
    expect_term = True
    i = 0
    while i < len(toks):
        tok = toks[i]
        if tok in "+-":
            if expect_term:
                sign *= 1 if tok == "+" else -1
            else:
                sign = 1 if tok == "+" else -1
                expect_term = True
            i += 1
            if i >= len(toks):
                raise ValueError("a sign stands with no term after it")
            continue
        if not expect_term:
            raise ValueError(
                f"a term stands with no '+' or '-' before it: {tok!r}")
        if tok == "*":
            raise ValueError("a '*' stands with no coefficient before it")
        if re.fullmatch(_NUMBER, tok):
            try:
                coef = Fraction(tok)
            except (ValueError, ZeroDivisionError) as error:
                raise ValueError(f"cannot read coefficient {tok!r}") from error
            i += 1
            star = False
            if i < len(toks) and toks[i] == "*":
                star = True
                i += 1
                if i >= len(toks):
                    raise ValueError("a '*' stands with no term after it")
            if i < len(toks) and _NAME.fullmatch(toks[i]):
                name = toks[i]
                i += 1
                coeffs[name] = coeffs.get(name, Fraction(0)) + sign * coef
            elif star:
                raise ValueError("a '*' stands with no variable after it")
            else:
                const += sign * coef
            expect_term = False
            sign = 1
            continue
        if _NAME.fullmatch(tok):
            i += 1
            coeffs[tok] = coeffs.get(tok, Fraction(0)) + sign * Fraction(1)
            expect_term = False
            sign = 1
            continue
        raise ValueError(f"cannot read {tok!r}")
    return ({name: value for name, value in coeffs.items() if value != 0},
            const)


def parse_linear_program(text: str) -> Dict[str, object]:
    """Read ``max <objective>; <constraint>; ...`` exactly.

    Non-negativity of every variable is implicit.  Each constraint is a
    linear form related to another by ``<=``, ``>=`` or ``=``.  Decimal
    numbers are read as exact ``Fraction``s of their digits, never as floats.
    """
    body = text.strip()
    if not body:
        raise ValueError("write a linear program as 'max <objective>; "
                         "<constraint>; ...'")
    if not re.match(r"(?i)^max\b", body):
        raise ValueError("only a maximum is written: start with 'max'")
    parts = [part.strip() for part in body[3:].split(";")]
    if not parts or not parts[0]:
        raise ValueError("the objective is empty")
    if any(not part for part in parts):
        raise ValueError("an empty constraint is written between ';' marks")
    objective_coeffs, constant = _parse_linear(parts[0])
    names: List[str] = list(objective_coeffs)

    def intern(name: str) -> int:
        if name not in names:
            names.append(name)
        return names.index(name)

    raw_rows: List[Tuple[str, Dict[str, Fraction], Fraction]] = []
    for part in parts[1:]:
        found = list(_RELATION.finditer(part))
        if len(found) != 1:
            raise ValueError(f"constraint {part!r} needs exactly one of "
                             "'<=', '>=' or '='")
        mark = found[0]
        left, left_const = _parse_linear(part[:mark.start()])
        right, right_const = _parse_linear(part[mark.end():])
        coeff: Dict[str, Fraction] = {}
        for name, value in left.items():
            coeff[name] = coeff.get(name, Fraction(0)) + value
        for name, value in right.items():
            coeff[name] = coeff.get(name, Fraction(0)) - value
        coeff = {name: value for name, value in coeff.items() if value != 0}
        bound = right_const - left_const
        op = mark.group(0)
        for name in coeff:
            intern(name)
        raw_rows.append((op, coeff, bound))

    for name in objective_coeffs:
        intern(name)
    width = len(names)
    if width == 0:
        raise ValueError("the program names no variable")
    A_le: List[List[Fraction]] = []
    b_le: List[Fraction] = []
    A_eq: List[List[Fraction]] = []
    b_eq: List[Fraction] = []
    for op, coeff, bound in raw_rows:
        row = [coeff.get(name, Fraction(0)) for name in names]
        if op == "<=":
            A_le.append(row)
            b_le.append(bound)
        elif op == ">=":
            A_le.append([-v for v in row])
            b_le.append(-bound)
        else:
            A_eq.append(row)
            b_eq.append(bound)
    return {
        "sense": "max",
        "variables": names,
        "objective": [objective_coeffs.get(name, Fraction(0))
                      for name in names],
        "constant": constant,
        "A_le": A_le,
        "b_le": b_le,
        "A_eq": A_eq,
        "b_eq": b_eq,
    }


def solve_linear_program(text: str) -> Tuple[Dict[str, object], LPSolution]:
    """Parse and solve a written linear program exactly."""
    program = parse_linear_program(text)
    sol = exact_simplex_max(
        program["objective"], program["A_le"], program["b_le"],
        program["A_eq"], program["b_eq"])
    constant = program["constant"]
    if constant:
        sol = LPSolution(sol.value + constant, sol.point)
    return program, sol


def parse_payoff(text: str) -> List[List[Fraction]]:
    """Read a payoff matrix: rows split by ``;``, entries by ``,``."""
    if not text.strip():
        raise ValueError("give a payoff matrix as rows separated by ';' and "
                         "entries by ','")
    rows: List[List[Fraction]] = []
    width: Optional[int] = None
    for raw in text.strip().split(";"):
        cells = [cell.strip() for cell in raw.split(",")]
        if any(not cell for cell in cells):
            raise ValueError("a payoff row has an empty entry")
        try:
            row = [Fraction(cell) for cell in cells]
        except (ValueError, ZeroDivisionError) as error:
            raise ValueError(f"cannot read a payoff entry: {error}") from error
        if width is None:
            width = len(row)
        elif len(row) != width:
            raise ValueError("the payoff matrix is not rectangular")
        rows.append(row)
    return rows


# ===========================================================================
# 3.  ZERO-SUM GAMES VIA THE SAME KERNEL
# ===========================================================================

def _row_strategy(payoff: Sequence[Sequence[Fraction]]
                  ) -> Tuple[Fraction, List[Fraction]]:
    """Row player's optimal strategy and the game value, by the same LP."""
    m = len(payoff)
    n_cols = len(payoff[0])
    low = min(min(row) for row in payoff)
    shift = Fraction(1) - low if low <= 0 else Fraction(0)
    c = [Fraction(-1)] * m
    A_le = [[-(payoff[i][j] + shift) for i in range(m)]
            for j in range(n_cols)]
    b_le = [Fraction(-1)] * n_cols
    res = exact_simplex_max(c, A_le, b_le)
    sum_y = -res.value
    if sum_y <= 0:
        raise SimplexRefusal(
            "infeasible", "the shifted game has no positive value")
    v_shifted = Fraction(1) / sum_y
    probs = [y * v_shifted for y in res.point]
    return v_shifted - shift, probs


def solve_zero_sum_game(
    payoff: Sequence[Sequence[object]],
) -> Dict[str, object]:
    """The exact value and optimal mixed strategies of a zero-sum game.

    The row player maximizes and the column player minimizes.  The column
    player's strategy is the row player's strategy of the transposed, negated
    game, so the two strategies come from the same kernel and their two values
    cross-check each other.
    """
    if not payoff or not payoff[0]:
        raise ValueError("solve_zero_sum_game: the payoff matrix is empty")
    width = len(payoff[0])
    matrix: List[List[Fraction]] = []
    for i, row in enumerate(payoff):
        if len(row) != width:
            raise ValueError("solve_zero_sum_game: the payoff matrix is not "
                             "rectangular")
        matrix.append([_exact(v, f"payoff[{i}]") for v in row])
    value, row_strategy = _row_strategy(matrix)
    transposed_negative = [[-matrix[i][j] for i in range(len(matrix))]
                           for j in range(width)]
    neg_value, column_strategy = _row_strategy(transposed_negative)
    return {
        "value": value,
        "row": tuple(row_strategy),
        "column": tuple(column_strategy),
        "column_value": -neg_value,
    }


# ===========================================================================
# 4.  THE COUPLED PACKING STEP OF THE SUPPLIED ENGINE
# ===========================================================================

#: Rational replacements of ``sqrt(2)/2`` that the supplied engine declares
#: for its pure-``Q`` packing controls.
S_RAT = Fraction(724, 1024)
L5_RAT = Fraction(2) + Fraction(725, 1024)
L10_RAT = Fraction(3) + Fraction(725, 1024)


def _sat_best_axis_rational(
    xi: Fraction, yi: Fraction, ci: Fraction, si: Fraction,
    xj: Fraction, yj: Fraction, cj: Fraction, sj: Fraction,
    alpha: Fraction,
) -> Tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return ``(ux, uy, r_sum, gap)`` for the best SAT axis, exactly."""
    dx, dy = xj - xi, yj - yi
    axes = [(ci, si), (-si, ci), (cj, sj), (-sj, cj)]
    half = Fraction(1, 2)
    best_gap: Optional[Fraction] = None
    best_data = (Fraction(1), Fraction(0), Fraction(1), Fraction(0))
    for ux, uy in axes:
        dot = dx * ux + dy * uy
        ri = (abs(ci * ux + si * uy) + abs(-si * ux + ci * uy)) * half
        rj = (abs(cj * ux + sj * uy) + abs(-sj * ux + cj * uy)) * half
        r_sum = ri + rj
        gap = abs(dot) - alpha * r_sum
        if best_gap is None or gap > best_gap:
            best_gap = gap
            if dot >= 0:
                best_data = (ux, uy, r_sum, gap)
            else:
                best_data = (-ux, -uy, r_sum, gap)
    return best_data


def coupled_lp_grow_step(
    coords: Sequence[Tuple[Fraction, Fraction, Fraction, Fraction]],
    box_L: Fraction,
    alpha: Fraction,
    max_move: Fraction = Fraction(1, 2),
) -> Tuple[List[Tuple[Fraction, Fraction, Fraction, Fraction]], Fraction]:
    """One coupled exact rational LP step over all ``(dx_i, dy_i, d_alpha)``.

    A square is ``(x, y, cos, sin)``.  The step maximizes ``d_alpha`` subject
    to every containment and pairwise separating-axis constraint; it returns
    the coordinates and ``alpha`` unchanged when the LP refuses.
    """
    n = len(coords)
    M = max_move
    n_vars = 2 * n + 1
    c = [Fraction(0)] * n_vars
    c[-1] = Fraction(1)
    A_le: List[List[Fraction]] = []
    b_le: List[Fraction] = []
    for i in range(n):
        r_u = [Fraction(0)] * n_vars
        r_u[2 * i] = Fraction(1)
        A_le.append(r_u)
        b_le.append(2 * M)
        r_v = [Fraction(0)] * n_vars
        r_v[2 * i + 1] = Fraction(1)
        A_le.append(r_v)
        b_le.append(2 * M)
    r_da = [Fraction(0)] * n_vars
    r_da[-1] = Fraction(1)
    A_le.append(r_da)
    b_le.append(Fraction(1) - alpha)
    for i, (xi, yi, ci, si) in enumerate(coords):
        hx = (abs(ci) + abs(si)) / 2
        r1 = [Fraction(0)] * n_vars
        r1[2 * i] = Fraction(-1)
        r1[-1] = hx
        A_le.append(r1)
        b_le.append(xi - M - hx * alpha)
        r2 = [Fraction(0)] * n_vars
        r2[2 * i] = Fraction(1)
        r2[-1] = hx
        A_le.append(r2)
        b_le.append(box_L - xi + M - hx * alpha)
        r3 = [Fraction(0)] * n_vars
        r3[2 * i + 1] = Fraction(-1)
        r3[-1] = hx
        A_le.append(r3)
        b_le.append(yi - M - hx * alpha)
        r4 = [Fraction(0)] * n_vars
        r4[2 * i + 1] = Fraction(1)
        r4[-1] = hx
        A_le.append(r4)
        b_le.append(box_L - yi + M - hx * alpha)
    for i in range(n):
        xi, yi, ci, si = coords[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj = coords[j]
            if abs(xi - xj) > Fraction(5, 2) or abs(yi - yj) > Fraction(5, 2):
                continue
            ux, uy, r_sum, gap = _sat_best_axis_rational(
                xi, yi, ci, si, xj, yj, cj, sj, alpha)
            if gap < 0:
                continue
            row = [Fraction(0)] * n_vars
            row[2 * i] = ux
            row[2 * i + 1] = uy
            row[2 * j] = -ux
            row[2 * j + 1] = -uy
            row[-1] = r_sum
            A_le.append(row)
            b_le.append((xj - xi) * ux + (yj - yi) * uy - alpha * r_sum)
    try:
        res = exact_simplex_max(c, A_le, b_le)
    except SimplexRefusal:
        return list(coords), alpha
    d_alpha = res.value
    if d_alpha <= 0:
        return list(coords), alpha
    new_coords: List[Tuple[Fraction, Fraction, Fraction, Fraction]] = []
    for i, (xi, yi, ci, si) in enumerate(coords):
        dx = res.point[2 * i] - M
        dy = res.point[2 * i + 1] - M
        new_coords.append((xi + dx, yi + dy, ci, si))
    return new_coords, alpha + d_alpha


def _n5_coords() -> List[Tuple[Fraction, Fraction, Fraction, Fraction]]:
    L = L5_RAT
    return [
        (Fraction(1, 2) + Fraction(1, 4),
         Fraction(1, 2) + Fraction(1, 4), Fraction(1), Fraction(0)),
        (L - Fraction(1, 2) - Fraction(1, 8),
         Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(1, 2),
         L - Fraction(1, 2) - Fraction(1, 8), Fraction(1), Fraction(0)),
        (L - Fraction(1, 2), L - Fraction(1, 2), Fraction(1), Fraction(0)),
        (L / 2 - Fraction(1, 4), L / 2, S_RAT, S_RAT),
    ]


def _n10_coords() -> List[Tuple[Fraction, Fraction, Fraction, Fraction]]:
    L = L10_RAT
    half = Fraction(1, 2)
    coords: List[Tuple[Fraction, Fraction, Fraction, Fraction]] = []
    for ix in range(3):
        for iy in range(3):
            if ix > iy:
                coords.append((Fraction(ix) + half + S_RAT,
                               Fraction(iy) + half, Fraction(1), Fraction(0)))
            elif ix < iy:
                coords.append((Fraction(ix) + half,
                               Fraction(iy) + half + S_RAT,
                               Fraction(1), Fraction(0)))
    for m in (1, 2, 3, 4):
        d = Fraction(m) * S_RAT
        if d + S_RAT <= L:
            coords.append((d, d, S_RAT, S_RAT))
    x, y, c, s = coords[0]
    coords[0] = (x + Fraction(1, 4), y + Fraction(1, 4), c, s)
    return coords


def packing_controls() -> List[Dict[str, object]]:
    """The two declared coupled packing controls, at most four steps each."""
    out: List[Dict[str, object]] = []
    for name, coords, box in (("n=5", _n5_coords(), L5_RAT),
                              ("n=10", _n10_coords(), L10_RAT)):
        alpha = Fraction(1, 2)
        steps = 0
        current = list(coords)
        for _ in range(4):
            current, alpha = coupled_lp_grow_step(current, box, alpha)
            steps += 1
            if alpha == Fraction(1):
                break
        out.append({"name": name, "alpha": alpha, "steps": steps,
                    "box": box, "coords": tuple(current)})
    return out


def packing_grid(grid: str) -> Dict[str, object]:
    """One declared packing control, by grid name: ``5``, ``10``, ``n=5`` or ``n=10``."""
    text = str(grid).strip().lower().replace(" ", "")
    if text.startswith("n="):
        text = text[2:]
    elif text.startswith("n"):
        text = text[1:]
    if text not in ("5", "10"):
        raise ValueError("give one of the declared packing grids: 5 or 10")
    name = f"n={text}"
    for row in packing_controls():
        if row["name"] == name:
            return row
    raise ValueError(f"the packing grid is not declared: {name}")


def _packing_valid(
    coords: Sequence[Tuple[Fraction, Fraction, Fraction, Fraction]],
    box: Fraction,
) -> bool:
    """True when every square fits the box and every pair is separated at alpha 1."""
    for x, y, c, s in coords:
        hx = (abs(c) + abs(s)) / 2
        if x - hx < 0 or x + hx > box or y - hx < 0 or y + hx > box:
            return False
    for i in range(len(coords)):
        xi, yi, ci, si = coords[i]
        for j in range(i + 1, len(coords)):
            xj, yj, cj, sj = coords[j]
            _ux, _uy, _r_sum, gap = _sat_best_axis_rational(
                xi, yi, ci, si, xj, yj, cj, sj, Fraction(1))
            if gap < 0:
                return False
    return True


def _exact_string(value: object, want: Fraction) -> bool:
    """True when ``value`` is an exact fraction string equal to ``want``."""
    if not isinstance(value, str) or "." in value:
        return False
    try:
        return Fraction(value) == want
    except (ValueError, ZeroDivisionError):
        return False


# ===========================================================================
# 5.  THE DECLARED BENCHMARK
# ===========================================================================

#: The four declared linear programs: name, text, declared optimum, declared
#: optimal point (``None`` when more than one optimum attains it).
CONTROLS: Tuple[Tuple[str, str, Fraction, Optional[Tuple[Fraction, ...]]],
                ...] = (
    ("two-constraint", "max 3x + 2y; 2x + y <= 4; x + 2y <= 5",
     Fraction(7), (Fraction(1), Fraction(2))),
    ("equality", "max x + y; x + 2y = 5; x <= 3; y <= 2",
     Fraction(4), (Fraction(3), Fraction(1))),
    ("phase-one", "max x + 2y; x + y >= 2; x <= 3; y <= 2",
     Fraction(7), (Fraction(3), Fraction(2))),
    #  The draft of the study declared 8 here; the solver and the independent
    #  brute-force enumeration both gave 9, so the optimum is 9 (for example
    #  at (1, 2, 1)) and the study records the slip.
    ("three-variable", "max 2x + 3y + z; x + y + z <= 4; x + 2y <= 5; z <= 2",
     Fraction(9), None),
)

#: Beale's cycling example: the classic program that cycles under Dantzig's
#: rule and terminates under Bland's rule, at the optimum 1.
BEALE = ("max 10x1 - 57x2 - 9x3 - 24x4; "
         "1/2x1 - 11/2x2 - 5/2x3 + 9x4 <= 0; "
         "1/2x1 - 3/2x2 - 1/2x3 + x4 <= 0; "
         "x1 <= 1")

#: The supplied engine's asymmetric zero-sum game control.
GAME: Tuple[Tuple[int, ...], ...] = ((0, -2, 3), (2, 0, -1), (-3, 1, 0))

#: The value each packing control must reach.
PACKING_ALPHAS: Tuple[Fraction, Fraction] = (Fraction(1), Fraction(1))

#: The declared final coordinates of the two packing controls, as
#: ``(x, y, cos, sin)`` in the order of ``studies/EXACT_SIMPLEX_STUDY.md`` §9.
#: The ``cos`` and ``sin`` entries use the supplied rational proxy
#: ``181/256`` for ``sqrt(2)/2`` on the rotated squares.
PACKING_EXPECTED: Dict[
    str, Tuple[Tuple[Fraction, Fraction, Fraction, Fraction], ...]
] = {
    "n=5": (
        (Fraction(1, 2), Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(2261, 1024), Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(1, 2), Fraction(2259, 1024), Fraction(1), Fraction(0)),
        (Fraction(2261, 1024), Fraction(2259, 1024), Fraction(1), Fraction(0)),
        (Fraction(2773, 2048), Fraction(2771, 2048), Fraction(181, 256),
         Fraction(181, 256)),
    ),
    "n=10": (
        (Fraction(1, 2), Fraction(2259, 1024), Fraction(1), Fraction(0)),
        (Fraction(1, 2), Fraction(3283, 1024), Fraction(1), Fraction(0)),
        (Fraction(2261, 1024), Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(3, 2), Fraction(3283, 1024), Fraction(1), Fraction(0)),
        (Fraction(3285, 1024), Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(3285, 1024), Fraction(3, 2), Fraction(1), Fraction(0)),
        (Fraction(181, 256), Fraction(181, 256), Fraction(181, 256),
         Fraction(181, 256)),
        (Fraction(2897, 2048), Fraction(2895, 2048), Fraction(181, 256),
         Fraction(181, 256)),
        (Fraction(4345, 2048), Fraction(4343, 2048), Fraction(181, 256),
         Fraction(181, 256)),
        (Fraction(755, 256), Fraction(693, 256), Fraction(181, 256),
         Fraction(181, 256)),
    ),
}


def _solve_square(matrix: List[List[Fraction]],
                  rhs: List[Fraction]) -> Optional[List[Fraction]]:
    """Solve a square exact system by pivoting, or ``None`` if singular."""
    size = len(matrix)
    rows = [list(matrix[i]) + [rhs[i]] for i in range(size)]
    for col in range(size):
        found = next((r for r in range(col, size) if rows[r][col] != 0), None)
        if found is None:
            return None
        rows[col], rows[found] = rows[found], rows[col]
        pv = rows[col][col]
        rows[col] = [v / pv for v in rows[col]]
        for r in range(size):
            if r != col and rows[r][col] != 0:
                factor = rows[r][col]
                rows[r] = [rows[r][j] - factor * rows[col][j]
                           for j in range(size + 1)]
    return [rows[i][size] for i in range(size)]


def _brute_force_max(program: Dict[str, object]) -> Optional[Fraction]:
    """The maximum over all vertices, by exact vertex enumeration.

    This is the independent certificate for the declared controls: it solves
    square systems over ``Fraction`` and tries every active set, sharing no
    code with the simplex method.
    """
    names = program["variables"]
    n = len(names)
    objective: List[Fraction] = program["objective"]
    constant: Fraction = program["constant"]
    A_le: List[List[Fraction]] = list(program["A_le"])
    b_le: List[Fraction] = list(program["b_le"])
    for i in range(n):
        row = [Fraction(0)] * n
        row[i] = Fraction(-1)
        A_le.append(row)
        b_le.append(Fraction(0))
    A_eq: List[List[Fraction]] = list(program["A_eq"])
    b_eq: List[Fraction] = list(program["b_eq"])
    active_eq = [(A_eq[i], b_eq[i]) for i in range(len(A_eq))]
    active_le = [(A_le[i], b_le[i]) for i in range(len(A_le))]
    need = n - len(active_eq)
    if need < 0:
        return None
    best: Optional[Fraction] = None
    for chosen in combinations(range(len(active_le)), need):
        system = [row for row, _ in active_eq] + [active_le[k][0]
                                                  for k in chosen]
        rhs = [bound for _, bound in active_eq] + [active_le[k][1]
                                                    for k in chosen]
        point = _solve_square(system, rhs)
        if point is None:
            continue
        if any(x < 0 for x in point):
            continue
        if any(sum((A_le[i][j] * point[j] for j in range(n)), Fraction(0))
               > b_le[i] for i in range(len(A_le))):
            continue
        if any(sum((A_eq[i][j] * point[j] for j in range(n)), Fraction(0))
               != b_eq[i] for i in range(len(A_eq))):
            continue
        value = constant + sum((objective[j] * point[j] for j in range(n)),
                               Fraction(0))
        if best is None or value > best:
            best = value
    return best


def _feasible(program: Dict[str, object], point: Sequence[Fraction]) -> bool:
    names = program["variables"]
    n = len(names)
    if len(point) != n or any(x < 0 for x in point):
        return False
    A_le: List[List[Fraction]] = program["A_le"]
    b_le: List[Fraction] = program["b_le"]
    if any(sum((row[j] * point[j] for j in range(n)), Fraction(0)) > bound
           for row, bound in zip(A_le, b_le)):
        return False
    A_eq: List[List[Fraction]] = program["A_eq"]
    b_eq: List[Fraction] = program["b_eq"]
    return all(sum((row[j] * point[j] for j in range(n)), Fraction(0)) == bound
               for row, bound in zip(A_eq, b_eq))


def _attains(program: Dict[str, object], point: Sequence[Fraction]) -> Fraction:
    names = program["variables"]
    objective: List[Fraction] = program["objective"]
    constant: Fraction = program["constant"]
    return constant + sum((objective[j] * point[j]
                           for j in range(len(names))), Fraction(0))


def _coord_strings(coords: Sequence[Tuple[Fraction, ...]]) -> List[List[str]]:
    """Exact fraction strings for one coordinate list."""
    return [[str(v) for v in c] for c in coords]


def simplex_report() -> Dict[str, object]:
    """Run the eight marks of ``studies/EXACT_SIMPLEX_STUDY.md`` §2."""
    marks: List[Dict[str, object]] = []

    #  S1 -- the four declared programs, each certified by brute force.
    rows = []
    for name, text, expected, expected_point in CONTROLS:
        program, sol = solve_linear_program(text)
        brute = _brute_force_max(program)
        point_ok = (_feasible(program, sol.point)
                    and _attains(program, sol.point) == sol.value)
        declared_ok = expected_point is None or (
            _feasible(program, expected_point)
            and _attains(program, expected_point) == expected)
        rows.append({
            "name": name,
            "value": str(sol.value),
            "expected": str(expected),
            "brute_force": str(brute),
            "point_ok": point_ok,
            "declared_ok": declared_ok,
            "holds": (sol.value == expected and brute == expected
                      and point_ok and declared_ok),
        })
    marks.append({
        "mark": "S1",
        "says": "four declared linear programs return the exact optimum and a "
                "feasible optimal point, each optimum certified by brute-force "
                "vertex enumeration",
        "holds": all(row["holds"] for row in rows),
        "rows": rows,
    })

    #  S2 -- named refusals: infeasible, unbounded, malformed.
    causes = []
    for text, cause in (("max x; x <= 1; x >= 2", "infeasible"),
                        ("max x + y; x + y >= 1", "unbounded")):
        try:
            solve_linear_program(text)
            got = "no refusal"
        except SimplexRefusal as error:
            got = error.cause
        causes.append({"text": text, "expected": cause, "got": got,
                       "holds": got == cause})
    malformed = []
    for text, needle in (
            ("min x; x <= 1", "maximum"),
            ("max x + ; x <= 1", "sign"),
            ("max x; x + y", "exactly one"),
            ("max 1/0 x; x <= 1", "coefficient"),
            ("max x 2; x <= 3", "'+' or '-'")):
        try:
            parse_linear_program(text)
            refused = False
            message = ""
        except ValueError as error:
            refused = True
            message = str(error)
        malformed.append({"text": text, "refused": refused,
                          "message": message,
                          "named": needle.lower() in message.lower()})
    marks.append({
        "mark": "S2",
        "says": "an infeasible and an unbounded program are refused with that "
                "cause, and five malformed programs are refused with what is "
                "wrong",
        "holds": (all(row["holds"] for row in causes)
                  and all(row["refused"] and row["named"]
                          for row in malformed)),
        "causes": causes,
        "malformed": malformed,
    })

    #  S3 -- Beale's cycling program terminates at 1 under Bland's rule.
    program, beale_sol = solve_linear_program(BEALE)
    beale_brute = _brute_force_max(program)
    beale_ok = (beale_sol.value == Fraction(1) and beale_brute == Fraction(1)
                and _feasible(program, beale_sol.point)
                and _attains(program, beale_sol.point) == beale_sol.value)
    marks.append({
        "mark": "S3",
        "says": "Beale's cycling program stops under Bland's rule at the "
                "exact optimum 1",
        "holds": beale_ok,
        "value": str(beale_sol.value),
        "brute_force": str(beale_brute),
        "point": [str(x) for x in beale_sol.point],
    })

    #  S4 -- the zero-sum game control, with both minmax inequalities.
    game = solve_zero_sum_game(GAME)
    payoff = [[Fraction(v) for v in row] for row in GAME]
    row_strategy: Tuple[Fraction, ...] = game["row"]
    column_strategy: Tuple[Fraction, ...] = game["column"]
    value: Fraction = game["value"]
    m, n_cols = len(payoff), len(payoff[0])
    row_guarantee = min(
        sum((row_strategy[i] * payoff[i][j] for i in range(m)), Fraction(0))
        for j in range(n_cols))
    column_cap = max(
        sum((payoff[i][j] * column_strategy[j] for j in range(n_cols)),
            Fraction(0))
        for i in range(m))
    expected_row = (Fraction(1, 6), Fraction(1, 2), Fraction(1, 3))
    game_holds = (
        value == Fraction(0)
        and game["column_value"] == Fraction(0)
        and row_strategy == expected_row
        and column_strategy == expected_row
        and row_guarantee == value
        and column_cap == value
        and sum(row_strategy, Fraction(0)) == 1
        and sum(column_strategy, Fraction(0)) == 1)
    marks.append({
        "mark": "S4",
        "says": "the declared zero-sum game has value 0, the same row and "
                "column strategy (1/6, 1/2, 1/3), and both minmax "
                "inequalities hold",
        "holds": bool(game_holds),
        "value": str(value),
        "row": [str(p) for p in row_strategy],
        "column": [str(p) for p in column_strategy],
        "row_guarantee": str(row_guarantee),
        "column_cap": str(column_cap),
    })

    #  S5 -- the coupled packing step reaches alpha = 1 on both grids.
    packing = packing_controls()
    packing_holds = all(
        row["alpha"] == PACKING_ALPHAS[k]
        for k, row in enumerate(packing))
    marks.append({
        "mark": "S5",
        "says": "the coupled packing step reaches alpha = 1 on the declared "
                "n = 5 and n = 10 grids",
        "holds": bool(packing_holds),
        "rows": [{"name": row["name"], "alpha": str(row["alpha"]),
                  "steps": row["steps"]} for row in packing],
    })

    #  S6 -- the tool answers an LP and a game, refuses badly, and has routes.
    from ..runtime import toolbox
    lp_result = toolbox.run_tool(
        "tool simplex max 3x + 2y; 2x + y <= 4; x + 2y <= 5")
    game_result = toolbox.run_tool("tool simplex game 0,-2,3; 2,0,-1; -3,1,0")
    bad_result = toolbox.run_tool("tool simplex min x; x <= 1")
    lp_phrase = toolbox.phrase_tool(
        "solve the linear program max 3x + 2y; 2x + y <= 4")
    game_phrase = toolbox.phrase_tool(
        "solve zero-sum game 0,-2,3; 2,0,-1; -3,1,0")
    tool_holds = (
        lp_result.ok and lp_result.figures.get("value") == "7"
        and "x=1" in lp_result.text and "y=2" in lp_result.text
        and game_result.ok and game_result.figures.get("value") == "0"
        and "1/6" in game_result.text
        and not bad_result.ok and "refused" in bad_result.text
        and lp_phrase == "tool simplex max 3x + 2y; 2x + y <= 4"
        and game_phrase == "tool simplex game 0,-2,3; 2,0,-1; -3,1,0")
    marks.append({
        "mark": "S6",
        "says": "the tool answers the declared linear program and game, "
                "refuses a malformed program, and one English opening each "
                "reaches them",
        "holds": bool(tool_holds),
        "lp": lp_result.text[:120],
        "game": game_result.text[:160],
        "refused": bad_result.text[:120],
    })

    #  S7 -- no float on the path.
    from . import exactness
    import pathlib
    sites = exactness.module_float_sites(pathlib.Path(__file__))
    division_sites = [hit for hit in exactness.certain_float_divisions()
                      if hit[0].endswith("reasoning/exact_simplex.py")]
    marks.append({
        "mark": "S7",
        "says": "the module holds no float literal, no float() call and no "
                "integer division that makes a float",
        "holds": not sites and not division_sites,
        "sites": sites,
        "division_sites": division_sites,
    })

    #  S8 -- the tool answers both packing grids' declared final coordinates.
    packing_rows = {row["name"]: row for row in packing}
    declared_ok = all(
        row["coords"] == PACKING_EXPECTED[row["name"]] for row in packing)
    packing_tool = []
    for grid in ("5", "10"):
        name = f"n={grid}"
        row = packing_rows[name]
        expected = PACKING_EXPECTED[name]
        result = toolbox.run_tool(f"tool simplex packing {grid}")
        figures = result.figures
        got_coords = figures.get("coords") or []
        exact = (
            result.ok
            and figures.get("grid") == name
            and figures.get("alpha") == "1"
            and figures.get("steps") == row["steps"]
            and len(got_coords) == len(expected)
            and all(
                len(got) == 4
                and all(_exact_string(v, want)
                        for v, want in zip(got, want_square))
                for got, want_square in zip(got_coords, expected))
            and "(x, y, cos, sin)" in result.text
            and "181/256 for sqrt(2)/2" in result.text
            and all(v in result.text for square in got_coords for v in square))
        packing_tool.append({
            "grid": name,
            "ok": bool(result.ok),
            "exact": bool(exact),
            "coordinates": len(got_coords),
            "constraints": bool(_packing_valid(expected, row["box"])),
            "text": result.text[:160],
        })
    coords_exact = all(
        isinstance(v, Fraction)
        for row in packing
        for square in row["coords"]
        for v in square)
    constraints_hold = all(
        _packing_valid(PACKING_EXPECTED[row["name"]], row["box"])
        for row in packing)
    route5 = toolbox.phrase_tool("run the packing step on the n=5 grid")
    route10 = toolbox.phrase_tool("solve the coupled packing step for 10")
    route_ok = False
    if route5 and route10:
        r5 = toolbox.run_tool(route5)
        r10 = toolbox.run_tool(route10)
        route_ok = (
            route5 == "tool simplex packing 5"
            and route10 == "tool simplex packing 10"
            and r5.ok and r10.ok
            and r5.figures.get("coords")
            == _coord_strings(PACKING_EXPECTED["n=5"])
            and r10.figures.get("coords")
            == _coord_strings(PACKING_EXPECTED["n=10"]))
    bad_packing = toolbox.run_tool("tool simplex packing 7")
    packing_holds = (
        declared_ok
        and coords_exact
        and constraints_hold
        and all(row["ok"] and row["exact"] and row["constraints"]
                for row in packing_tool)
        and route_ok
        and not bad_packing.ok
        and "5 or 10" in bad_packing.text)
    marks.append({
        "mark": "S8",
        "says": "the tool answers the declared final coordinates of the coupled "
                "packing step on both grids, the coordinates match the declared "
                "table, fit the box and separate every pair at alpha 1, and an "
                "executed English opening reaches the tool",
        "holds": bool(packing_holds),
        "grids": packing_tool,
        "route": [route5, route10],
        "refused": bad_packing.text[:120],
    })

    packing_figure = {row["name"]: str(row["alpha"]) for row in packing}
    return {
        "marks": marks,
        "holds": all(mark["holds"] for mark in marks),
        "held": sum(1 for mark in marks if mark["holds"]),
        "of": len(marks),
        "beale": str(beale_sol.value),
        "game": {
            "value": str(game["value"]),
            "row": [str(p) for p in game["row"]],
            "column": [str(p) for p in game["column"]],
        },
        "packing": packing_figure,
    }


if __name__ == "__main__":  # pragma: no cover
    report = simplex_report()
    for mark in report["marks"]:
        print(f"{mark['mark']}  {'holds' if mark['holds'] else 'FAILS'}  "
              f"{mark['says']}")
    print(f"{report['held']} of {report['of']} marks hold")
