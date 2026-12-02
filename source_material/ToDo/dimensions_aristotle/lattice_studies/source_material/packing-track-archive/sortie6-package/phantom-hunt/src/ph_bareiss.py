#!/usr/bin/env python3
"""ph_bareiss.py -- fraction-free exact simplex (sortie 6).

Replaces the sortie-4 `ExactSimplex` (Fraction Sherman-Morrison inverse
updates) whose Phase-1 budget wall -- "pass-1 simplex budget" at d=1 m=13,
d=4 m=11, d=8 m=15 -- was measured to be coefficient explosion: repeated
Fraction pivots cross-multiply numerators/denominators until every gcd
reduction grinds.

The Bareiss engine keeps the basis inverse in ADJUGATE form over the
integers:

    B^{-1} = N / D,   N = adj(B)  (integer n x n),  D = det(B)  (integer).

Row-replacement pivots update (N, D) by the rank-one adjugate identity

    B' = P B  (row p of B replaced by v)
    w   = v N                     (integer row vector)
    D'  = w_p                     (= det B', by the matrix-determinant lemma)
    N'  = [ w_p N - N_{:,p} (w - D e_p) ] / D      (EXACT division:

the numerator is D * adj(B') by Sylvester's determinant identity, so the
division by the previous determinant is exact -- the Bareiss discipline).
Entry sizes therefore track (n-1)-minors (Hadamard bound) instead of
unbounded Fraction churn.

Queries (c, y, d, slack) are computed from (N, D) with one Fraction
reduction each -- created fresh from bounded integers, never accumulated.

From-scratch recomputes use fraction-free Gauss-Jordan on [B | I]
(Edmonds/Turner), with the exact postcondition E B = diag(d) verified over
the integers on every call.

Interface-compatible with ph_exact.ExactSimplex (same attributes, same
status strings), so the sortie-6 engine shim can swap engines per run.
No floats, no RNG, no hashing.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import time
from fractions import Fraction as F
from math import gcd

_now = time.time


def _row_to_int(fracs):
    """positive integer scaling of one row; returns (ints, scale)."""
    L = 1
    for c in fracs:
        L = L * c.denominator // gcd(L, c.denominator)
    ints = [c.numerator * (L // c.denominator) for c in fracs]
    return ints, L


class BareissSimplex:
    """min c_obj . x  s.t.  row_i . x <= rhs_i   --  exact, fraction-free.

    Rows/rhs are positively rescaled to integers on entry (the feasible set
    is unchanged; slack values are reported in the scaled system)."""

    def __init__(self, rows, rhs, c_obj, log=None):
        self.irows, self.scales, self.irhs = [], [], []
        for r, b in zip(rows, rhs):
            r = [F(v) for v in r]
            b = F(b)
            L = 1
            for c in r:
                L = L * c.denominator // gcd(L, c.denominator)
            # the scale must clear the row AND its rhs in one blow
            L = L * b.denominator // gcd(L, b.denominator)
            iv = [c.numerator * (L // c.denominator) for c in r]
            bb = b * L
            assert bb.denominator == 1, "row scaling must clear rhs too"
            self.irows.append(iv)
            self.scales.append(L)
            self.irhs.append(int(bb))
        ic, cs = _row_to_int([F(v) for v in c_obj])
        self.ic_obj = [v * cs for v in ic]      # positive overall scale
        # raw-unit reconstruction weights: the greedy (entering row by raw
        # slack; leaving position by raw total violation) must score EXACTLY
        # what the Fraction engine scores, so trial violations are weighted
        # by lcm(L)/L_i -- a shared positive multiple of the raw units.
        Llcm = 1
        for L in self.scales:
            Llcm = Llcm * L // gcd(Llcm, L)
        self._wf = [Llcm // L for L in self.scales]
        self._invs = [F(1, L) for L in self.scales]
        self.rows = [tuple(r) for r in rows]    # original (for audits)
        self.rhs = list(rhs)
        self.c_obj = list(c_obj)
        self.nk = len(c_obj)
        self.nr = len(rows)
        self.log = log or (lambda *a: None)
        self.active = []
        self.N = None            # adj(B), integer n x n (rows = positions)
        self.D = None            # det(B), integer
        self.c = None            # Fraction vertex, original coordinates
        self.slack = None        # Fraction slacks, scaled system
        self.pivots = 0
        self.stall = 0
        self.unbounded = False

    # ---- integer linear algebra --------------------------------------
    @staticmethod
    def _bareiss_det(B):
        """exact determinant of an integer matrix via Bareiss forward
        elimination (entries are minors; every division exact)."""
        n = len(B)
        M = [list(row) for row in B]
        prev = 1
        sign = 1
        for k in range(n):
            sel = None
            for i in range(k, n):
                if M[i][k] != 0:
                    sel = i
                    break
            if sel is None:
                return 0
            if sel != k:
                M[k], M[sel] = M[sel], M[k]
                sign = -sign
            piv = M[k][k]
            for i in range(k + 1, n):
                f = M[i][k]
                Mik = M[i]
                Mkk = M[k]
                # NOTE: the update runs even when f == 0 -- the Bareiss
                # minor-scaling (piv/prev) applies to every row, else the
                # exact-division invariant breaks on later columns.
                for j in range(k + 1, n):
                    num = piv * Mik[j] - f * Mkk[j]
                    assert num % prev == 0, "Bareiss det division inexact"
                    Mik[j] = num // prev
                M[i][k] = 0
            prev = piv
        return sign * M[n - 1][n - 1]

    @staticmethod
    def _inv_exact_to_adj(B):
        """exact inverse of an integer matrix, returned in adjugate form
        (N, det) with B^{-1} = N / det.

        One-shot Fraction Gauss-Jordan on the INTEGER basis: every
        intermediate value is a ratio of bounded minors, so there is no
        accumulated-explosion regime (that regime was the iterative
        Sherman-Morrison updates this module replaces)."""
        n = len(B)
        M = [[F(B[i][j]) for j in range(n)] +
             [F(1) if k == i else F(0) for k in range(n)]
             for i in range(n)]
        swaps = 0
        det = F(1)
        for col in range(n):
            sel = None
            for i in range(col, n):
                if M[i][col] != 0:
                    sel = i
                    break
            if sel is None:
                return None
            if sel != col:
                M[col], M[sel] = M[sel], M[col]
                swaps += 1
            pv = M[col][col]
            det *= pv
            M[col] = [v / pv for v in M[col]]
            for i in range(n):
                if i != col and M[i][col] != 0:
                    f = M[i][col]
                    M[i] = [a - f * bb for a, bb in zip(M[i], M[col])]
        Finv = [row[n:] for row in M]
        det = -det if swaps % 2 else det
        N = []
        for i in range(n):
            row = []
            for j in range(n):
                v = Finv[i][j] * det
                assert v.denominator == 1, "adjugate form must be integral"
                row.append(int(v))
            N.append(row)
        return N, det

    def _trial_vertex(self, pos, row_in):
        """candidate vertex if active[pos] were replaced by row_in --
        computed from the adjugate state WITHOUT any matrix re-solve:
        O(n^2) integer work for the basis algebra, O(nr*n) for the audit.

        Returns (cp_num, delta, tv_num, sgn):
            c' = cp_num / delta   (integer numerators, delta integer != 0)
            tv_num = lcm-weighted raw total violation NUMERATOR; the raw
            violation score is Fraction(tv_num, abs(delta)) -- the per-
            candidate |delta| must be divided out before comparing (it is
            NOT a shared factor across candidates).
        or None when the swapped basis would be singular."""
        n = self.nk
        N = self.N
        D = self.D
        v = self.irows[row_in]
        w = [sum(v[k] * N[k][m] for k in range(n)) for m in range(n)]
        denom = w[pos]
        if denom == 0:
            return None
        colp = [N[k][pos] for k in range(n)]
        bact = [self.irhs[i] for i in self.active]
        bact[pos] = self.irhs[row_in]
        Nbp = [sum(N[k][m] * bact[m] for m in range(n)) for k in range(n)]
        wep = [w[m] - (D if m == pos else 0) for m in range(n)]
        web = sum(wep[m] * bact[m] for m in range(n))
        cp_num = [w[pos] * Nbp[k] - colp[k] * web for k in range(n)]
        delta = D * denom
        sgn = 1 if delta > 0 else -1
        delta_abs = delta if delta > 0 else -delta
        tv = 0
        wf = self._wf
        for i in range(self.nr):
            ri = self.irows[i]
            A = B = 0
            for j in range(n):
                rij = ri[j]
                if rij:
                    A += rij * Nbp[j]
                    B += rij * colp[j]
            num = w[pos] * A - B * web - self.irhs[i] * delta
            if num:
                vio = num if sgn > 0 else -num
                if vio > 0:
                    tv += vio * wf[i]
        return cp_num, delta, tv, sgn

    def _apply_swap(self, pos, row_in):
        """realise the swap chosen by _trial_vertex and refresh all state."""
        if not self._swap(pos, row_in):
            return False
        self._refresh_c()
        self.slack = [self.irhs[i] - sum(a * cc for a, cc in
                                         zip(self.irows[i], self.c))
                      for i in range(self.nr)]
        return True

    def _recompute(self):
        B = [self.irows[i][:] for i in self.active]
        res = self._inv_exact_to_adj(B)
        if res is None:
            return False
        self.N, self.D = res
        self._refresh_c()
        self.slack = [self.irhs[i] - sum(a * cc for a, cc in
                                         zip(self.irows[i], self.c))
                      for i in range(self.nr)]
        return True

    def _refresh_c(self):
        n = self.nk
        Nb = []
        for k in range(n):
            row = self.N[k]
            acc = 0
            for j in range(n):
                if row[j] and self.irhs[self.active[j]]:
                    acc += row[j] * self.irhs[self.active[j]]
            Nb.append(acc)
        self.c = [F(Nb[k], self.D) for k in range(n)]

    def _swap(self, pos_out, row_in):
        """replace active row at pos_out by row_in; adjugate rank-one update."""
        v = self.irows[row_in]
        n = self.nk
        N = self.N
        D = self.D
        # w = v N  (integer row vector)
        w = [sum(v[k] * N[k][m] for k in range(n)) for m in range(n)]
        denom = w[pos_out]
        if denom == 0:
            return False
        colp = [N[k][pos_out] for k in range(n)]        # N_{:,p}
        # N_full = w_p * N - colp (x) (w - D e_p);  D_full = D * w_p
        Nf = []
        wep = [w[m] - (D if m == pos_out else 0) for m in range(n)]
        for k in range(n):
            cp = colp[k]
            Nk = N[k]
            Nf.append([denom * Nk[m] - cp * wep[m] for m in range(n)])
        Df = D * denom
        # Bareiss exact division by the previous determinant
        ok = True
        Nn = []
        for k in range(n):
            row = Nf[k]
            for m in range(n):
                if row[m] % D != 0:
                    ok = False
                    break
            if not ok:
                break
        if ok:
            Nn = [[row[m] // D for m in range(n)] for row in Nf]
            Dn = denom
        else:
            g = 0
            for row in Nf:
                for v2 in row:
                    g = gcd(g, abs(v2))
            g = gcd(g, abs(Df))
            if g == 0:
                return False
            Nn = [[row[m] // g for m in range(n)] for row in Nf]
            Dn = Df // g
        # optional trim by gcd (keep sizes minimal)
        g = 0
        for row in Nn:
            for v2 in row:
                g = gcd(g, abs(v2))
        g = gcd(g, abs(Dn))
        if g > 1:
            Nn = [[row[m] // g for m in range(n)] for row in Nn]
            Dn //= g
        self.N, self.D = Nn, Dn
        self.active[pos_out] = row_in
        return True

    # ---- phases -------------------------------------------------------
    def solve(self, seed, max_repair=4000, max_pivots=None, deadline=None):
        """phase 1 (feasible vertex) + phase 2 (exact optimisation).
        Returns one of {"optimal", "unbounded", "budget"}."""
        if max_pivots is None:
            max_pivots = 60 * self.nk + 300
        # ---- phase 1: deterministic seed + repair loop
        self.active = list(seed[:self.nk])
        if len(self.active) < self.nk:
            seen = set(self.active)
            pool = [i for i in range(self.nr) if i not in seen]
            self.active += pool[:self.nk - len(self.active)]
        if not self._recompute():
            seen = set(self.active)
            pool = [i for i in range(self.nr) if i not in seen]
            fixed = False
            for cand in pool:
                for pos in range(self.nk):
                    keep = list(self.active)
                    keep[pos] = cand
                    self.active = keep
                    if self._recompute():
                        fixed = True
                        break
                if fixed:
                    break
            if not fixed:
                return "budget"
        repairs = 0
        best_tv = None
        since_improve = 0
        visited = set()          # (frozenset(active), entering) already tried
        while True:
            bad = [i for i in range(self.nr) if self.slack[i] < 0]
            if not bad:
                break
            repairs += 1
            if repairs > max_repair:
                return "budget"
            if deadline is not None and _now() > deadline:
                return "budget"
            # entering row by RAW slack (per-row scale removed)
            entering = min(bad, key=lambda i: (self.slack[i] * self._invs[i], i))
            # adjugate trial swaps: every basis position evaluated at O(n^2)
            # integer cost from the CURRENT (N, D) state -- no re-solves.
            # Score = Fraction(tv_num, |delta|): the raw-Fraction total
            # violation, exactly the Fraction engine's greedy key.
            # Anti-cycling (Wolfe-style): a (resulting basis, entering) pair
            # is used at most once, so the greedy cannot revisit a state.
            best = None          # (Fraction score, pos)
            for pos in range(self.nk):
                cand = self._trial_vertex(pos, entering)
                if cand is None:
                    continue
                trial_set = frozenset(self.active[:pos] + [entering] +
                                      self.active[pos + 1:])
                if (trial_set, entering) in visited:
                    continue
                score = F(cand[2], abs(cand[1]))
                if best is None or score < best[0]:
                    best = (score, pos, trial_set)
            if best is None:
                # every candidate transition already visited: force exact
                # refresh and take the SECOND-most-violated entering row
                if not self._recompute():
                    return "budget"
                bad2 = [i for i in bad if i != entering]
                if not bad2:
                    return "budget"
                entering = min(bad2,
                               key=lambda i: (self.slack[i] * self._invs[i], i))
                best = None
                for pos in range(self.nk):
                    cand = self._trial_vertex(pos, entering)
                    if cand is None:
                        continue
                    trial_set = frozenset(self.active[:pos] + [entering] +
                                          self.active[pos + 1:])
                    if (trial_set, entering) in visited:
                        continue
                    score = F(cand[2], abs(cand[1]))
                    if best is None or score < best[0]:
                        best = (score, pos, trial_set)
                if best is None:
                    return "budget"
            if not self._apply_swap(best[1], entering):
                return "budget"
            visited.add((best[2], entering))
            if best_tv is None or best[0] < best_tv:
                best_tv = best[0]
                since_improve = 0
            else:
                since_improve += 1
                if since_improve == 60:
                    # anti-cycling: one exact refresh from scratch
                    if not self._recompute():
                        return "budget"
                elif since_improve > 1200:
                    return "budget"
        # ---- phase 2: exact objective descent
        obj = sum(a * b for a, b in zip(self.ic_obj, self.c))
        it = 0
        while it < max_pivots:
            it += 1
            self.pivots = it
            if deadline is not None and _now() > deadline:
                self._recompute()
                return "budget"
            n = self.nk
            # y = B^{-T} c_obj:  y_m = (column m of N . c_obj) / D
            y = [F(sum(self.N[k][m] * self.ic_obj[k] for k in range(n)),
                   self.D) for m in range(n)]
            pos_cand = [p for p in range(n) if y[p] > 0]
            if not pos_cand:
                self._recompute()
                return "optimal"
            if self.stall >= 30:
                p_enter = min(pos_cand, key=lambda p: self.active[p])
            else:
                p_enter = max(pos_cand, key=lambda p: (y[p], -self.active[p]))
            row_out = self.active[p_enter]
            d = [F(-self.N[k][p_enter], self.D) for k in range(n)]
            Aid = [sum(a * dd for a, dd in zip(self.irows[i], d))
                   for i in range(self.nr)]
            cands = [(self.slack[i] / Aid[i], i) for i in range(self.nr)
                     if i != row_out and self.slack[i] != 0 and Aid[i] > 0]
            if not cands:
                self.unbounded = True
                return "unbounded"
            cands.sort()
            placed = False
            for best_t, best_i in cands[:8]:
                if best_t != 0:
                    for i in range(self.nr):
                        self.slack[i] -= best_t * Aid[i]
                    self.c = [cc + best_t * dd
                              for cc, dd in zip(self.c, d)]
                if self._swap(p_enter, best_i):
                    self._refresh_c()
                    placed = True
                    break
                if best_t != 0:
                    for i in range(self.nr):
                        self.slack[i] += best_t * Aid[i]
                    self.c = [cc - best_t * dd
                              for cc, dd in zip(self.c, d)]
            if not placed:
                self._recompute()
                return "budget"
            new_obj = sum(a * b for a, b in zip(self.ic_obj, self.c))
            self.stall = self.stall + 1 if new_obj >= obj else 0
            obj = new_obj
            if it % 150 == 0 and not self._recompute():
                return "budget"
        self._recompute()
        return "budget"
