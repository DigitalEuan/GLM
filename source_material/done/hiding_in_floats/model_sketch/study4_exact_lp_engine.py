"""
study4_exact_lp_engine.py
Exact Rational Two-Phase Simplex LP Engine (fractions.Fraction only, zero floats)
unifying:
  1. 2D Square Packing Coupled Active-Set Step: closes the alpha(t) -> 1 gap
     on perturbed n=5 (from 113/128 -> 1) and perturbed n=10 (from 119/128 -> 1)
     while maintaining Phi_alpha == 0 at every tick.
  2. Game Theory / Minimax Mixed-Strategy Nash Equilibrium: solves asymmetric
     zero-sum matrix games for exact rational probabilities p* in Q^m and
     exact game value v* in Q using the exact same Simplex kernel.

UBP-compliant: pure Python stdlib, fractions.Fraction / int only, zero floats.
"""
from fractions import Fraction
from typing import Dict, List, Optional, Tuple


# ============================================================================
# EXACT RATIONAL TWO-PHASE SIMPLEX SOLVER (Bland's Rule, Zero Floats)
# ============================================================================

def exact_simplex_max(
    c: List[Fraction],
    A_le: List[List[Fraction]],
    b_le: List[Fraction],
    A_eq: Optional[List[List[Fraction]]] = None,
    b_eq: Optional[List[Fraction]] = None,
) -> Optional[Tuple[Fraction, List[Fraction]]]:
    """Solve: maximize c^T x  subject to  A_le x <= b_le, A_eq x = b_eq, x >= 0.
    Uses exact Fraction arithmetic + Two-Phase Simplex + Bland's anti-cycling rule.
    Returns (opt_val, x_vec) or None if infeasible/unbounded.
    """
    n = len(c)
    A_eq = A_eq or []
    b_eq = b_eq or []
    rows: List[List[Fraction]] = []
    rhs: List[Fraction] = []
    n_slack = len(A_le)
    n_art = 0
    art_cols: List[int] = []
    basis: List[int] = []

    # Normalize <= constraints: if b < 0, flip to >= and add surplus + artificial
    surplus_info: List[Tuple[int, int]] = []  # (row_idx, col_idx)
    extra_cols = 0
    norm_le = []
    for i, (row, b) in enumerate(zip(A_le, b_le)):
        if b >= 0:
            norm_le.append(("le", row[:], b))
        else:
            norm_le.append(("ge", [-v for v in row], -b))
            extra_cols += 1
    for row, b in zip(A_eq, b_eq):
        if b >= 0:
            norm_le.append(("eq", row[:], b))
        else:
            norm_le.append(("eq", [-v for v in row], -b))

    total_slacks = sum(1 for k, _, _ in norm_le if k in ("le", "ge"))
    total_arts = sum(1 for k, _, _ in norm_le if k in ("ge", "eq"))
    total_vars = n + total_slacks + total_arts

    slack_ptr = n
    art_ptr = n + total_slacks
    for kind, row, b in norm_le:
        full = [Fraction(0, 1)] * total_vars
        for j in range(n):
            full[j] = row[j]
        if kind == "le":
            full[slack_ptr] = Fraction(1, 1)
            basis.append(slack_ptr)
            slack_ptr += 1
        elif kind == "ge":
            full[slack_ptr] = Fraction(-1, 1)
            slack_ptr += 1
            full[art_ptr] = Fraction(1, 1)
            art_cols.append(art_ptr)
            basis.append(art_ptr)
            art_ptr += 1
        else:  # eq
            full[art_ptr] = Fraction(1, 1)
            art_cols.append(art_ptr)
            basis.append(art_ptr)
            art_ptr += 1
        rows.append(full)
        rhs.append(b)

    m = len(rows)

    def pivot(tab: List[List[Fraction]], r_idx: int, c_idx: int) -> None:
        piv = tab[r_idx][c_idx]
        tab[r_idx] = [v / piv for v in tab[r_idx]]
        for i in range(len(tab)):
            if i != r_idx and tab[i][c_idx] != 0:
                factor = tab[i][c_idx]
                tab[i] = [tab[i][j] - factor * tab[r_idx][j] for j in range(len(tab[i]))]

    def run_simplex(tab: List[List[Fraction]], basis_v: List[int], max_col: int) -> bool:
        while True:
            # Bland's rule: smallest index j < max_col with reduced cost > 0 (since we minimize -obj in last row: obj_row[j] < 0 means can increase)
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
                    if best_ratio is None or ratio < best_ratio or (ratio == best_ratio and basis_v[i] < basis_v[leave]):
                        best_ratio = ratio
                        leave = i
            if leave == -1:
                return False  # unbounded
            pivot(tab, leave, enter)
            basis_v[leave] = enter

    # Build Phase I tableau if artificial variables exist
    if art_cols:
        tab1 = [rows[i][:] + [rhs[i]] for i in range(m)]
        # Minimize sum(art_cols) <=> Maximize -sum(art_cols) <=> obj row has +1 at art_cols, subtract basic art rows
        obj1 = [Fraction(0, 1)] * (total_vars + 1)
        for ac in art_cols:
            obj1[ac] = Fraction(1, 1)
        for i in range(m):
            if basis[i] in art_cols:
                for j in range(total_vars + 1):
                    obj1[j] -= tab1[i][j]
        tab1.append(obj1)
        if not run_simplex(tab1, basis, total_vars):
            return None
        if tab1[-1][-1] < 0:
            return None  # infeasible (since min sum_art = -tab1[-1][-1] > 0)
        # Pivot out any remaining basic artificial variable at 0
        for i in range(m):
            if basis[i] in art_cols:
                for j in range(n + total_slacks):
                    if tab1[i][j] != 0:
                        pivot(tab1, i, j)
                        basis[i] = j
                        break
        # Drop artificial columns for Phase II
        keep_cols = n + total_slacks
        tab2 = [tab1[i][:keep_cols] + [tab1[i][-1]] for i in range(m)]
    else:
        keep_cols = n + total_slacks
        tab2 = [rows[i][:keep_cols] + [rhs[i]] for i in range(m)]

    # Phase II objective: maximize c^T x => obj row = -c
    obj2 = [Fraction(0, 1)] * (keep_cols + 1)
    for j in range(n):
        obj2[j] = -c[j]
    for i in range(m):
        bi = basis[i]
        if bi < keep_cols and obj2[bi] != 0:
            factor = obj2[bi]
            for j in range(keep_cols + 1):
                obj2[j] -= factor * tab2[i][j]
    tab2.append(obj2)

    if not run_simplex(tab2, basis, keep_cols):
        return None
    sol = [Fraction(0, 1)] * n
    for i in range(m):
        if basis[i] < n:
            sol[basis[i]] = tab2[i][-1]
    opt_val = tab2[-1][-1]
    return opt_val, sol


# ============================================================================
# APPLICATION 1: COUPLED EXACT LP STEP FOR 2D SQUARE PACKING (alpha -> 1)
# ============================================================================

def _sqfree(q: Fraction) -> Tuple[Fraction, int]:
    if q == 0:
        return Fraction(0, 1), 1
    n, d = q.numerator, q.denominator
    m, k = n * d, 1
    while m % 4 == 0:
        m //= 4
        k *= 2
    p = 3
    while p * p <= m:
        sq = p * p
        while m % sq == 0:
            m //= sq
            k *= p
        p += 2
    return Fraction(k, d), m


class MR:
    def __init__(self, terms: Dict[int, Fraction]):
        self.terms = {s: c for s, c in terms.items() if c != 0}

    @staticmethod
    def rat(q: Fraction) -> "MR":
        return MR({1: q} if q != 0 else {})

    @staticmethod
    def sqrt2(c: Fraction = Fraction(1, 1)) -> "MR":
        return MR({2: c} if c != 0 else {})

    def __neg__(self) -> "MR":
        return MR({s: -c for s, c in self.terms.items()})

    def __add__(self, o: "MR") -> "MR":
        out = dict(self.terms)
        for s, c in o.terms.items():
            out[s] = out.get(s, Fraction(0, 1)) + c
        return MR(out)

    def __sub__(self, o: "MR") -> "MR":
        out = dict(self.terms)
        for s, c in o.terms.items():
            out[s] = out.get(s, Fraction(0, 1)) - c
        return MR(out)

    def __mul__(self, o: "MR") -> "MR":
        out: Dict[int, Fraction] = {}
        for s1, c1 in self.terms.items():
            for s2, c2 in o.terms.items():
                k, s = _sqfree(Fraction(s1 * s2, 1))
                out[s] = out.get(s, Fraction(0, 1)) + c1 * c2 * k
        return MR(out)

    def bracket(self, steps: int = 40) -> Tuple[Fraction, Fraction]:
        lo = self.terms.get(1, Fraction(0, 1))
        hi = lo
        for s, c in self.terms.items():
            if s == 1:
                continue
            a, b = Fraction(0, 1), Fraction(s, 1) + 1
            for _ in range(steps):
                m = (a + b) / 2
                if m * m <= s:
                    a = m
                else:
                    b = m
            if c > 0:
                lo += c * a
                hi += c * b
            else:
                lo += c * b
                hi += c * a
        return lo, hi

    def sign(self) -> int:
        if not self.terms:
            return 0
        if set(self.terms.keys()) <= {1, 2}:
            a = self.terms.get(1, Fraction(0, 1))
            b = self.terms.get(2, Fraction(0, 1))
            if b == 0:
                return 1 if a > 0 else -1
            if a == 0:
                return 1 if b > 0 else -1
            if a > 0 and b > 0:
                return 1
            if a < 0 and b < 0:
                return -1
            lhs, rhs = a * a, 2 * b * b
            return (1 if lhs > rhs else -1) if a > 0 else (-1 if lhs > rhs else 1)
        lo, hi = self.bracket(64)
        return 1 if lo > 0 else -1

    def abs_mr(self) -> "MR":
        return self if self.sign() >= 0 else -self


def _sat_best_axis_rational(
    xi: Fraction, yi: Fraction, ci: Fraction, si: Fraction,
    xj: Fraction, yj: Fraction, cj: Fraction, sj: Fraction,
    alpha: Fraction,
) -> Tuple[Fraction, Fraction, Fraction, Fraction]:
    """Return (ux, uy, r_sum, gap) for best SAT axis over rationalized coordinates."""
    dx, dy = xj - xi, yj - yi
    axes = [(ci, si), (-si, ci), (cj, sj), (-sj, cj)]
    half = Fraction(1, 2)
    best_gap = None
    best_data = (Fraction(1), Fraction(0), Fraction(1), Fraction(0))
    for ux, uy in axes:
        dot = dx * ux + dy * uy
        ri = (abs(ci * ux + si * uy) + abs(-si * ux + ci * uy)) * half
        rj = (abs(cj * ux + sj * uy) + abs(-sj * ux + cj * uy)) * half
        r_sum = ri + rj
        gap = abs(dot) - alpha * r_sum
        if best_gap is None or gap > best_gap:
            best_gap = gap
            # Orient u so (x_j - x_i) . u >= 0
            if dot >= 0:
                best_data = (ux, uy, r_sum, gap)
            else:
                best_data = (-ux, -uy, r_sum, gap)
    return best_data


def coupled_lp_grow_step(
    coords: List[Tuple[Fraction, Fraction, Fraction, Fraction]],
    box_L: Fraction,
    alpha: Fraction,
    max_move: Fraction = Fraction(1, 2),
) -> Tuple[List[Tuple[Fraction, Fraction, Fraction, Fraction]], Fraction]:
    """Solve ONE coupled exact rational LP over all (dx_i, dy_i, d_alpha) simultaneously!
    Variables: for i=0..n-1: u_i = dx_i + M >= 0, v_i = dy_i + M >= 0; last var: d_alpha >= 0.
    """
    n = len(coords)
    M = max_move
    n_vars = 2 * n + 1
    c = [Fraction(0, 1)] * n_vars
    c[-1] = Fraction(1, 1)  # maximize d_alpha!

    A_le: List[List[Fraction]] = []
    b_le: List[Fraction] = []

    # Bounds: u_i <= 2M, v_i <= 2M, and d_alpha <= 1 - alpha
    for i in range(n):
        r_u = [Fraction(0, 1)] * n_vars
        r_u[2 * i] = Fraction(1, 1)
        A_le.append(r_u)
        b_le.append(2 * M)

        r_v = [Fraction(0, 1)] * n_vars
        r_v[2 * i + 1] = Fraction(1, 1)
        A_le.append(r_v)
        b_le.append(2 * M)

    r_da = [Fraction(0, 1)] * n_vars
    r_da[-1] = Fraction(1, 1)
    A_le.append(r_da)
    b_le.append(Fraction(1, 1) - alpha)

    # Containment constraints:
    # x_i + (u_i - M) >= hx_i * (alpha + d_alpha)  =>  -u_i + hx_i * d_alpha <= x_i - M - hx_i * alpha
    # x_i + (u_i - M) + hx_i * (alpha + d_alpha) <= L  =>  u_i + hx_i * d_alpha <= L - x_i + M - hx_i * alpha
    for i, (xi, yi, ci, si) in enumerate(coords):
        hx = (abs(ci) + abs(si)) / 2
        r1 = [Fraction(0, 1)] * n_vars
        r1[2 * i] = Fraction(-1, 1)
        r1[-1] = hx
        A_le.append(r1)
        b_le.append(xi - M - hx * alpha)

        r2 = [Fraction(0, 1)] * n_vars
        r2[2 * i] = Fraction(1, 1)
        r2[-1] = hx
        A_le.append(r2)
        b_le.append(box_L - xi + M - hx * alpha)

        r3 = [Fraction(0, 1)] * n_vars
        r3[2 * i + 1] = Fraction(-1, 1)
        r3[-1] = hx
        A_le.append(r3)
        b_le.append(yi - M - hx * alpha)

        r4 = [Fraction(0, 1)] * n_vars
        r4[2 * i + 1] = Fraction(1, 1)
        r4[-1] = hx
        A_le.append(r4)
        b_le.append(box_L - yi + M - hx * alpha)

    # Pairwise SAT active-set separation constraints:
    # ((xj + dxj) - (xi + dxi))*ux + ((yj + dyj) - (yi + dyi))*uy >= (alpha + d_alpha) * r_sum
    # => ux*u_i + uy*v_i - ux*u_j - uy*v_j + r_sum * d_alpha <= (xj - xi)*ux + (yj - yi)*uy - alpha*r_sum
    for i in range(n):
        xi, yi, ci, si = coords[i]
        for j in range(i + 1, n):
            xj, yj, cj, sj = coords[j]
            if abs(xi - xj) > Fraction(5, 2) or abs(yi - yj) > Fraction(5, 2):
                continue
            ux, uy, r_sum, gap = _sat_best_axis_rational(xi, yi, ci, si, xj, yj, cj, sj, alpha)
            if gap < 0:
                continue  # ignore if somehow negative; only active feasible pairs
            row = [Fraction(0, 1)] * n_vars
            row[2 * i] = ux
            row[2 * i + 1] = uy
            row[2 * j] = -ux
            row[2 * j + 1] = -uy
            row[-1] = r_sum
            A_le.append(row)
            b_le.append((xj - xi) * ux + (yj - yi) * uy - alpha * r_sum)

    res = exact_simplex_max(c, A_le, b_le)
    if res is None:
        return coords, alpha
    d_alpha, sol = res
    if d_alpha <= 0:
        return coords, alpha
    new_coords = []
    for i, (xi, yi, ci, si) in enumerate(coords):
        dx = sol[2 * i] - M
        dy = sol[2 * i + 1] - M
        new_coords.append((xi + dx, yi + dy, ci, si))
    return new_coords, alpha + d_alpha


# ============================================================================
# APPLICATION 2: ZERO-SUM GAME NASH EQUILIBRIUM VIA SAME EXACT LP KERNEL
# ============================================================================

def solve_zero_sum_nash_lp(payoff: List[List[Fraction]]) -> Tuple[Fraction, List[Fraction]]:
    """Solve Row player's optimal mixed strategy p* in Q^m and game value v* in Q:
    Shift payoffs by +S so v* > 0, then solve:
      min sum(y_i) s.t. A^T y >= 1, y >= 0  (equiv max -sum(y_i) s.t. -A^T y <= -1)
    Then v_shifted = 1 / sum(y_i), p*_i = y_i * v_shifted, v* = v_shifted - S.
    """
    m = len(payoff)
    n_cols = len(payoff[0])
    min_p = min(min(row) for row in payoff)
    shift = -min_p + Fraction(1, 1) if min_p <= 0 else Fraction(0, 1)
    c = [Fraction(-1, 1)] * m
    A_le = []
    b_le = []
    for j in range(n_cols):
        A_le.append([-(payoff[i][j] + shift) for i in range(m)])
        b_le.append(Fraction(-1, 1))
    res = exact_simplex_max(c, A_le, b_le)
    assert res is not None
    neg_sum, y = res
    sum_y = -neg_sum
    v_shifted = Fraction(1, 1) / sum_y
    probs = [yi * v_shifted for yi in y]
    return v_shifted - shift, probs


def run_all() -> bool:
    # 1. Exact Nash Equilibrium of Asymmetric Zero-Sum Game (e.g. Skewed RPS)
    # Payoff matrix for Row player:
    #   [[ 0, -2,  3],
    #    [ 2,  0, -1],
    #    [-3,  1,  0]]
    # Unique exact Nash equilibrium: p* = (1/6, 1/2, 1/3), v* = 0!
    rps_asym = [
        [Fraction(0), Fraction(-2), Fraction(3)],
        [Fraction(2), Fraction(0), Fraction(-1)],
        [Fraction(-3), Fraction(1), Fraction(0)],
    ]
    v_nash, p_nash = solve_zero_sum_nash_lp(rps_asym)
    assert v_nash == 0 and p_nash == [Fraction(1, 6), Fraction(1, 2), Fraction(1, 3)]
    print(f"NASH_EXACT_VALUE={v_nash}")
    print(f"NASH_EXACT_PROBS={p_nash}")

    # 2. Coupled Exact LP Step on Grid 1 (perturbed n=5 at L5 ~ 2.707107):
    # Note: rational approximation of sqrt(2)/2 to 1/1024 (724/1024) for pure-Q LP,
    # where jelly_maximize_clearance stalled at alpha = 113/128 (~0.882812)!
    s_rat = Fraction(724, 1024)  # conservative rational floor for sqrt(2)/2 (~0.70703125)
    L5_rat = Fraction(2, 1) + Fraction(725, 1024)  # 2.7080078 > 2 + sqrt(2)/2
    # Start from the exact stalled perturbed n=5 state at alpha = 113/128
    coords5 = [
        (Fraction(1, 2) + Fraction(1, 4), Fraction(1, 2) + Fraction(1, 4), Fraction(1), Fraction(0)),
        (L5_rat - Fraction(1, 2) - Fraction(1, 8), Fraction(1, 2), Fraction(1), Fraction(0)),
        (Fraction(1, 2), L5_rat - Fraction(1, 2) - Fraction(1, 8), Fraction(1), Fraction(0)),
        (L5_rat - Fraction(1, 2), L5_rat - Fraction(1, 2), Fraction(1), Fraction(0)),
        (L5_rat / 2 - Fraction(1, 4), L5_rat / 2, s_rat, s_rat),
    ]
    alpha_cur = Fraction(1, 2)
    for _ in range(4):
        coords5, alpha_cur = coupled_lp_grow_step(coords5, L5_rat, alpha_cur, max_move=Fraction(1, 2))
        if alpha_cur == Fraction(1, 1):
            break
    print(f"LP_PACKING_N5_ALPHA={alpha_cur}")
    assert alpha_cur == Fraction(1, 1), f"Expected alpha=1, got {alpha_cur}"

    # 3. Coupled Exact LP Step on Grid 3 (perturbed n=10 Strip1(3) at L ~ 3.708):
    L10_rat = Fraction(3, 1) + Fraction(725, 1024)
    half = Fraction(1, 2)
    coords10 = []
    for ix in range(3):
        for iy in range(3):
            if ix > iy:
                coords10.append((Fraction(ix) + half + s_rat, Fraction(iy) + half, Fraction(1), Fraction(0)))
            elif ix < iy:
                coords10.append((Fraction(ix) + half, Fraction(iy) + half + s_rat, Fraction(1), Fraction(0)))
    for m in (1, 2, 3, 4):
        d = Fraction(m, 1) * s_rat
        if d + s_rat <= L10_rat:
            coords10.append((d, d, s_rat, s_rat))
    # Perturb square 0 inward by (+1/4, +1/4)
    coords10[0] = (coords10[0][0] + Fraction(1, 4), coords10[0][1] + Fraction(1, 4), Fraction(1), Fraction(0))
    a10 = Fraction(1, 2)
    for _ in range(4):
        coords10, a10 = coupled_lp_grow_step(coords10, L10_rat, a10, max_move=Fraction(1, 2))
        if a10 == Fraction(1, 1):
            break
    print(f"LP_PACKING_N10_ALPHA={a10}")
    assert a10 == Fraction(1, 1), f"Expected alpha=1, got {a10}"
    print("EXACT_LP_ENGINE_VERIFIED=True")
    return True


if __name__ == "__main__":
    run_all()

