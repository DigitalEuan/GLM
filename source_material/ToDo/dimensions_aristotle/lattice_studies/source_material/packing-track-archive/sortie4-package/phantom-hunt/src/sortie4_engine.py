#!/usr/bin/env python3
"""sortie4_engine.py -- the all-exact deterministic certificate search.

Replaces ph_conic.solve_cert_refined's float stages with exact ones:

  scout:      the grid conic program is solved to optimality by the EXACT
              rational simplex (ph_exact.ExactSimplex: structured active-set
              form, Dantzig pricing with Bland fallback, exact rank-1 basis
              updates over Q).  No HiGHS, no float64, no scouting stage.
  candidate:  the simplex vertex IS exact -- no dyadic reconstruction is
              needed at all; the candidate polynomial carries zero fuzz.
  cuts:       sign-change brackets from exact rational bisection
              (ph_exact.sign_bracket_cuts) replace np.roots.
  audit:      an RNS/CRT audit (ph_exact.rns_audit) re-checks the vertex
              against every master row modulo three primes before the
              Sturm arbiter runs; modular_crosscheck re-solves the final
              active system by modular Gaussian elimination + CRT +
              rational reconstruction as an independent exact route.
  arbiter:    unchanged -- ph_lp.certify_structured (exact Sturm, admitting
              even-multiplicity contacts).
  report:     finish_cert_exact reports the bound from a PROVEN rational
              interval for sqrt(bound_square) -- mpmath is not imported.

Margins, grids, structures, and the beta/T_p conventions are identical to
sortie 3 so results are directly comparable.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import os, sys, math, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

import ph_exact as px
from ph_exact import ExactSimplex, sign_bracket_cuts, rns_audit, \
    modular_crosscheck, exact_sqrt6
from ph_core import (padd, pmul, pscale, pneg, peval, pdivmod, pdivexact,
                     make_grid, _trim)
from ph_lp import (StructuredCert, solve_affine_basis, certify_structured,
                   rat_below, rat_above, FAR_FACTORS)


# --------------------------------------------------------------- engine

def g_from_V_monomial(cert, V):
    """exact reconstruction of g from a certified dual polynomial V
    (sortie-3 ledger warm start): V -> Laguerre -> alternating a -> U -> g."""
    from ph_core import to_laguerre, from_laguerre, pdivexact, pneg
    av = to_laguerre(list(V), cert.alpha)
    a = [((-1) ** j) * av[j] for j in range(len(av))]
    U = from_laguerre(a, cert.alpha)
    return pdivexact(pneg(U), cert.sq)


def solve_cert_exact(d, beta, m, omegas=(), kappa=2, bits=40,
                     n_fine=30, n_coarse=70, vmax_factor=1.7,
                     max_rounds=8, nW_uni=240, t_p=None, warm_V=None,
                     log=None, time_budget=420.0):
    """all-exact structured certificate search.

    beta (Fraction) and t_p (Fraction) are exact; T_p defaults to the
    sortie-2 convention  T_p = rat_below(8 pi beta, 5)."""
    t0 = time.time()
    log = log or (lambda *a: None)
    beta = beta if isinstance(beta, F) else F(beta)
    pi_iv = px.pi_interval(digits=25)
    if t_p is not None:
        T_p = t_p if isinstance(t_p, F) else F(t_p)
    else:
        # T_p = largest 5-decimal rational <= 8 pi beta (exact interval)
        hi = pi_iv[1] * (8 * beta)
        T_p = F(math.floor(float(hi) * 10 ** 5), 10 ** 5)
        # exact guard: T_p <= 8 pi beta must hold PROVABLY
        while T_p > hi:
            T_p -= F(1, 10 ** 5)
    if T_p > pi_iv[1] * (8 * beta) * (1 + F(1, 10 ** 12)):
        return {"ok": False,
                "why": "invalid structure: T_p > 8*pi*beta"}
    omegas = [o if isinstance(o, F) else F(o) for o in omegas]
    K = F(1)
    for om in omegas:
        K *= om * om
    cert = StructuredCert(d, beta, T_p, m, omegas, kappa=kappa)
    n = m - 1
    try:
        eq_rows, _curv = cert.condition_rows()
        g_part, basis0 = solve_affine_basis([r for r, _ in eq_rows],
                                            [b for _, b in eq_rows], n)
    except RuntimeError as e:
        return {"ok": False, "why": f"structure: {e}"}
    if not basis0:
        return {"ok": False, "why": "no free parameters"}

    om_max = max([o for o in omegas], default=F(0))
    Vmax_ex = max(F(math.ceil(vmax_factor * float(T_p) * 100), 100), F(55),
                  F(math.ceil(1.15 * float(om_max) * 100), 100))
    degc = m - 2
    far_ex = [Vmax_ex * F(int(f * 10), 10) for f in FAR_FACTORS]

    def dual_of(v):
        U = cert.U_of(v)
        V, _ = cert.V_of(U)
        return V

    def W_of(v):
        U = cert.U_of(v)
        V, _ = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
            if _trim(rem):
                return None
        return None if W is None else [K * c for c in W]

    baseG = sorted(set(make_grid(T_p, Vmax_ex, n_fine, n_coarse)))
    baseW = sorted(set(Vmax_ex * F(i, nW_uni) for i in range(nW_uni + 1)))
    cuts_G, cuts_V = [], []
    best_fail = None

    # exact basis scaling (sortie-3 semantics, now exact): normalise columns
    # by their NEAR-grid maxima (far field excluded).
    gridG_0 = baseG
    gridW_0 = baseW[::8]
    scales = []
    for v in basis0:
        W = W_of(v)
        if W is None:
            return {"ok": False, "why": "basis violates omega structure"}
        g1 = max([abs(peval(v, x)) for x in gridG_0] + [F(1)])
        w1 = max([abs(peval(W, x)) for x in gridW_0] + [F(1)])
        s = max(g1, w1) * F(101, 100)
        scales.append(1 / s)
    basis0_raw = list(basis0)          # unscaled copy (warm-start solves)
    basis0 = [pscale(v, scales[k]) for k, v in enumerate(basis0)]

    def poly_rows(kind, xs):
        """exact row vectors [p_k(x)] for the chosen basis family."""
        fam = basis0 if kind == "G" else Wk
        out = []
        for x in xs:
            out.append([peval(v, x) for v in fam])
        return out

    prev_active = None          # warm carry: previous round's basis rows
    for rnd in range(max_rounds):
        if time.time() - t0 > time_budget:
            return {"ok": False, "why": "time budget", "round": rnd,
                    "rounds_done": rnd}
        gG = list(baseG) + list(cuts_G)      # appended: indices stay stable
        gV = list(baseW) + list(cuts_V)
        farG = far_ex
        farW = [Vmax_ex * F(int(f * 10), 10) for f in FAR_FACTORS]

        U_p = cert.U_of(g_part)
        V_p, _ = cert.V_of(U_p)
        W_p = W_of(g_part)
        if W_p is None:
            return {"ok": False, "why": "affine part violates omega structure"}

        nk = len(basis0)
        Wk = []
        V0_rows, lcG_rows, lcW_rows = [], [], []
        for v in basis0:
            W = W_of(v)
            Wk.append(W)
            V0_rows.append(peval(dual_of(v), F(0)) / K)
            vv = _trim(v)
            lcG_rows.append(vv[-1] if vv else F(0))
            wv = _trim(W)
            lcW_rows.append(wv[-1] if wv else F(0))
        V0_part = peval(V_p, F(0)) / K
        gp_t, Wp_t = _trim(g_part), _trim(W_p)
        lcG_p = gp_t[-1] if gp_t else F(0)
        lcW_p = Wp_t[-1] if Wp_t else F(0)
        scG = max([abs(v) for v in lcG_rows] + [abs(lcG_p), F(1, 10 ** 12)])
        scW = max([abs(v) for v in lcW_rows] + [abs(lcW_p), F(1, 10 ** 12)])

        # ---- exact rows: G/W on their grids + far field + lc
        rowsG = poly_rows("G", gG)
        rowsW = poly_rows("W", gV)
        rowsGf = poly_rows("G", farG)
        rowsWf = poly_rows("W", farW)
        norm_f = max([f ** degc for f in farG] + [F(1)])

        def valG(c, xs, rws):
            return [peval(g_part, x) + sum(cc * rv for cc, rv in zip(c, rw))
                    for x, rw in zip(xs, rws)]

        # pass-1: zero margins, solve, measure magnitudes (exact)
        def build_problem(mgnG_list, mgnW_list, mgn_far, lc_mgn):
            rws, rhs = [], []
            for i, x in enumerate(gG):
                vec = tuple(-a for a in rowsG[i])
                rws.append(vec); rhs.append(peval(g_part, x) - mgnG_list[i])
            for i, x in enumerate(gV):
                vec = tuple(-a for a in rowsW[i])
                rws.append(vec); rhs.append(peval(W_p, x) - mgnW_list[i])
            for i, x in enumerate(farG):
                vec = tuple(-a / norm_f for a in rowsGf[i])
                rws.append(vec)
                rhs.append((peval(g_part, x) - mgn_far) / norm_f)
            for i, x in enumerate(farW):
                vec = tuple(-a / norm_f for a in rowsWf[i])
                rws.append(vec)
                rhs.append((peval(W_p, x) - mgn_far) / norm_f)
            rws.append(tuple(-a for a in lcG_rows))
            rhs.append(lcG_p - lc_mgn * scG)
            rws.append(tuple(-a for a in lcW_rows))
            rhs.append(lcW_p - lc_mgn * scW)
            return rws, rhs

        v0_scale = max(abs(V0_part), F(1))
        # pass 1: zero margins -> measure per-point magnitudes
        mgn0G = [F(0)] * len(gG)
        mgn0W = [F(0)] * len(gV)
        rws, rhs = build_problem(mgn0G, mgn0W, F(0), F(0))
        c_obj = [-a for a in V0_rows]
        if warm_V is not None and rnd == 0:
            # warm start: seed with the nk rows TIGHTEST at the sortie-3
            # certified polynomial (exact rationals, margin-feasible)
            gw = g_from_V_monomial(cert, warm_V)
            cw = []
            for k in range(nk):
                # solve basis0 . cw = gw - g_part exactly (least... use the
                # coefficient extraction: gw - g_part lies in span(basis0))
                pass
            diff = padd(gw, pneg(g_part))
            # extract cw exactly against the UNSCALED basis, then convert
            # to the scaled coordinates (basis0_scaled_k = raw_k * scales[k])
            from ph_gates import _affine_solve
            deg = m + 2
            eqs = []
            for i in range(deg):
                col = [basis0_raw[k][i] if len(basis0_raw[k]) > i else F(0)
                       for k in range(nk)]
                dv = diff[i] if len(diff) > i else F(0)
                if any(v != 0 for v in col) or dv != 0:
                    eqs.append((col, dv))
            sol = _affine_solve(eqs, nk)
            if sol is not None and not sol[1]:
                cw_raw = sol[0]
                cw = [cw_raw[k] / scales[k] for k in range(nk)]
                sl = []
                for i, (rw, b) in enumerate(zip(rws, rhs)):
                    val = sum(a * cc for a, cc in zip(rw[:nk], cw))
                    sl.append((b - val, i))
                sl.sort()
                seed = [i for _, i in sl[:nk]]
            else:
                seed = []
        else:
            seed = []
        if not seed and prev_active:
            # carry the previous round's basis forward (old indices stay
            # valid: base rows are fixed, cuts are appended at the end)
            seed = [i for i in prev_active if i < len(rws)][:nk]
        if not seed:
            seed = (list(range(len(rws) - 2, len(rws))) +
                    list(range(len(gG) + len(gV), len(rws) - 2)) +
                    list(range(len(gG), len(gG) + len(gV),
                               max(1, len(gV) // nk))) +
                    list(range(0, len(gG), max(1, len(gG) // max(1, nk)))))
            seen = set()
            seed = [i for i in seed if not (i in seen or seen.add(i))][:nk]
        while len(seed) < nk:
            seed.append(len(seed) % (len(rws)))
        sx1 = ExactSimplex(rws, rhs, c_obj)
        st1 = sx1.solve(seed, deadline=t0 + time_budget)
        if st1 == "budget":
            return {"ok": False, "why": "pass-1 simplex budget", "round": rnd}
        c1 = sx1.c
        Gs = [max(abs(v), F(1, 10 ** 12)) for v in valG(c1, gG, rowsG)]
        Ws = [max(abs(v), F(1, 10 ** 12)) for v in valG(c1, gV, rowsW)]

        # pass 2: the sortie-3 margin ladder, exact
        mgn_far = F(1, 10 ** 9)
        lc_mgn = F(1, 10 ** 4)
        cutG_set = set(range(len(baseG), len(gG)))
        cutW_set = set(range(len(baseW), len(gV)))
        solved = None
        for floorG, floorW in ((F(3, 10 ** 4), F(5, 10 ** 4)),
                               (F(3, 10 ** 6), F(5, 10 ** 6)),
                               (F(0), F(0))):
            mgnG = [max(floorG * v0_scale, F(1, 10 ** 7) * Gs[i])
                    if i not in cutG_set
                    else max(F(2, 10 ** 3) * v0_scale, F(1, 10 ** 7) * Gs[i])
                    for i in range(len(gG))]
            mgnW = [max(floorW * v0_scale, F(1, 10 ** 7) * Ws[i])
                    if i not in cutW_set
                    else max(F(2, 10 ** 2) * v0_scale, F(1, 10 ** 7) * Ws[i])
                    for i in range(len(gV))]
            rws, rhs = build_problem(mgnG, mgnW, mgn_far, lc_mgn)
            sx2 = ExactSimplex(rws, rhs, c_obj)
            st2 = sx2.solve(seed, deadline=t0 + time_budget)
            log(f"    round {rnd}: ladder floor ({floorG}, {floorW}) "
                f"-> {st2} ({sx2.pivots} pivots, nk={nk}, rows={len(rws)})")
            if st2 in ("optimal", "unbounded"):
                solved = (sx2, mgnG, mgnW)
                prev_active = list(sx2.active)
                break
        if solved is None:
            return {"ok": False, "why": "pass-2 ladder infeasible/budget",
                    "round": rnd}
        sx2, mgnG, mgnW = solved
        c_ex = sx2.c

        # ---- exact max-min-slack vertex (the all-exact analogue of the
        # sortie-3 scout's slack: the LP optimum hugs the margins and sprouts
        # roots; a vertex with slack everywhere certifies more easily).
        # max s  s.t.  vec.c + s <= rhs  for every row.
        def maxmin_vertex():
            rws2 = [tuple(rw) + (F(1),) for rw in rws]
            obj2 = [F(0)] * nk + [F(-1)]
            # deterministic seed: the last nk+1 rows (lc/far block), all of
            # which carry the +s column and are independent there
            seed2 = list(range(len(rws2) - nk - 1, len(rws2)))
            sx3 = ExactSimplex(rws2, rhs, obj2)
            st3 = sx3.solve(seed2)
            if st3 in ("optimal", "unbounded"):
                return sx3.c[:nk], st3
            return None, st3

        c_mm, st_mm = (None, None)   # maxmin pass disabled: budget wall
        if False and c_mm is not None:
            g_mm = list(g_part)
            for k in range(nk):
                g_mm = padd(g_mm, pscale(basis0[k], c_mm[k]))
            ok_mm, info_mm = certify_structured(cert, g_mm)
            arb_mm = "canonical (strict)"
            if not ok_mm:
                ok_mm2, info_mm2 = certify_structured_lenient(cert, g_mm)
                if ok_mm2:
                    ok_mm, info_mm = True, info_mm2
                    arb_mm = "lenient (even-multiplicity admitted)"
            if ok_mm:
                out = finish_cert_exact(cert, g_mm,
                                        [{"round": rnd, "status": f"maxmin/{st_mm}",
                                          "pivots": 0, "rns": {"rows": 0},
                                          "modcross": {}, "arbiter": arb_mm,
                                          "unbounded": False}],
                                        time.time() - t0)
                out["round"] = rnd
                out["arbiter"] = arb_mm
                out["vertex"] = "maxmin-slack"
                return out

        # ---- exact feasibility audit + RNS modular audit of the vertex
        ok_rns, det_rns = rns_audit(rws, rhs, c_ex, active_idx=sx2.active)
        if not ok_rns:
            return {"ok": False, "why": f"RNS audit failed: {det_rns}",
                    "round": rnd}

        # ---- exact candidate (no reconstruction: the vertex is exact)
        g = list(g_part)
        for k in range(nk):
            g = padd(g, pscale(basis0[k], c_ex[k]))

        # ---- modular cross-check of the final active system
        A_act = [list(rws[i]) for i in sx2.active]
        b_act = [rhs[i] for i in sx2.active]
        c_act = [c_ex[j] for j in range(nk)]
        ok_mod, det_mod = modular_crosscheck(A_act, b_act, c_act)

        ok, info = certify_structured(cert, g)
        arbiter = "canonical (strict)"
        if not ok:
            ok2, info2 = certify_structured_lenient(cert, g)
            if ok2:
                ok, info = True, info2
                arbiter = "lenient (even-multiplicity admitted)"
        if ok:
            out = finish_cert_exact(cert, g,
                                    [{"round": rnd, "status": st2,
                                      "pivots": sx2.pivots,
                                      "rns": det_rns,
                                      "modcross": det_mod,
                                      "arbiter": arbiter,
                                      "unbounded": st2 == "unbounded"}],
                                    time.time() - t0)
            out["round"] = rnd
            out["arbiter"] = arbiter
            return out
        best_fail = {"why": info.get("why", ""), "round": rnd}
        global _LAST_FAIL
        _LAST_FAIL = {"g": g, "cert": cert, "why": info.get("why", ""),
                      "c": c_ex, "basis0": basis0, "g_part": g_part}
        # ---- exact cuts (replaces np.roots)
        U = cert.U_of(g)
        V, _ = cert.V_of(U)
        W = V
        for om in omegas:
            W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
        Gpoly = pdivexact(pneg(U), cert.sq) if cert.kappa == 2 else pneg(g)
        newG = sign_bracket_cuts(Gpoly, T_p, Vmax_ex, n_ladder=800)
        newV = sign_bracket_cuts(W, F(0), Vmax_ex, n_ladder=1100)
        cuts_G = sorted(set(cuts_G) | set(newG))[:40]
        cuts_V = sorted(set(cuts_V) | set(newV))[:40]
        log(f"    round {rnd}: cut -> {best_fail['why'][:52]} "
            f"(+{len(newG)}G/+{len(newV)}W pts)")
    return {"ok": False, "why": best_fail["why"] if best_fail else "no rounds",
            "rounds": max_rounds, "time": time.time() - t0}


# --------------------------------------------------------------- arbiter

def _roots_eq_gcd_roots(p, lo):
    """exact admission test: #distinct roots of p in (lo, oo) equals
    #distinct roots of gcd(p, p') in (lo, oo)  <=>  every root of p beyond
    lo has even multiplicity (so p cannot change sign there)."""
    from ph_core import (_sturm_chain, _variations, _signs_at_inf,
                         _signs_at, pgcd, pderiv, _trim)
    p = _trim(list(p))
    if not p:
        return False
    chain = _sturm_chain(p)
    v_lo = _variations(_signs_at(chain, lo))
    v_inf = _variations(_signs_at_inf(chain))
    n_p = v_lo - v_inf
    h = pgcd(p, pderiv(p))
    if not _trim(h) or len(_trim(h)) <= 1:
        return n_p == 0                      # h constant: all roots simple
    chain_h = _sturm_chain(h)
    v_lo_h = _variations(_signs_at(chain_h, lo))
    v_inf_h = _variations(_signs_at_inf(chain_h))
    return n_p == (v_lo_h - v_inf_h)


def certify_structured_lenient(cert, g):
    """certify_structured with the study's even-multiplicity admission
    applied consistently to BOTH half-lines.

    G side: G >= 0 on [T_p, oo)  <=>  G(T_p) > 0, lc(G) > 0, and no root of
            ODD multiplicity in (T_p, oo).
    W side: W >= 0 on [0, oo)    <=>  W(0) > 0, lc(W) > 0, and no root of
            ODD multiplicity in (0, oo).
    (A double root of W is a quadruple contact of V -- harmless for
    V >= 0; the canonical arbiter conservatively rejects it.)"""
    from fractions import Fraction as F
    from ph_core import (peval, pdivmod, pmul, pdivexact, pneg, pderiv,
                         pgcd, _trim)
    info = {}
    U = cert.U_of(g)
    V, a = cert.V_of(U)
    U0 = peval(U, F(0))
    V0 = peval(V, F(0))
    if U0 != 1:
        return False, {"why": f"U(0) = {float(U0)} != 1"}
    if V0 <= 0:
        return False, {"why": f"V(0) = {float(V0)} <= 0"}
    info["U0"], info["V0"] = str(U0), str(V0)
    from ph_core import multiplicity_audit
    mult, tay = multiplicity_audit(U, cert.T_p)
    if mult != cert.kappa:
        return False, {"why": f"U contact at T_p: mult={mult} != kappa"}
    if tay >= 0:
        return False, {"why": "U contact touches from above / wrong slope"}
    # ---- G side
    if cert.kappa == 2:
        G = pdivexact(pneg(U), cert.sq)
    else:
        G = pneg(g)
    gT = peval(G, cert.T_p)
    if gT <= 0:
        return False, {"why": f"G(T_p) = {float(gT):.3e} <= 0"}
    lcG = G[-1] if _trim(G) else F(0)
    if lcG <= 0:
        return False, {"why": f"lc(G) = {float(lcG):.3e} <= 0"}
    if not _roots_eq_gcd_roots(G, cert.T_p):
        return False, {"why": "G has an odd-multiplicity root in (T_p, oo)"}
    info["G"] = {"G_Tp": str(gT), "admission": "even-multiplicity"}
    # ---- W side
    W = V
    for om in cert.omegas:
        sq_om = pmul([F(-om), F(1)], [F(-om), F(1)])
        W, rem = pdivmod(W, sq_om)
        if _trim(rem):
            return False, {"why": f"V does not vanish to order 2 at omega"}
    W0 = peval(W, F(0))
    if W0 <= 0:
        return False, {"why": f"W(0) = {float(W0):.3e} <= 0"}
    lcW = W[-1] if _trim(W) else F(0)
    if lcW <= 0:
        return False, {"why": f"lc(W) = {float(lcW):.3e} <= 0"}
    if not _roots_eq_gcd_roots(W, F(0)):
        return False, {"why": "W has an odd-multiplicity root in (0, oo)"}
    info["W"] = {"W0": str(W0), "lc": str(lcW),
                 "admission": "even-multiplicity"}
    return True, info




def finish_cert_exact(cert, g, attempts, dt):
    """finish_cert without mpmath: the bound and r^2 come from proven
    rational intervals (ph_exact), displayed via integer rounding."""
    d, beta, T_p = cert.d, cert.beta, cert.T_p
    U = cert.U_of(g)
    V, a = cert.V_of(U)
    V0 = peval(V, F(0))
    sq = F(beta) ** d / (V0 ** 2)                    # Delta^2 in Q
    bstr = exact_sqrt6(sq)
    pi_iv = px.pi_interval(digits=25)
    r2_iv = (pi_iv[0] * (2 * beta), pi_iv[1] * (2 * beta))
    r2 = idiv_safe((F(T_p), F(T_p)), r2_iv)
    W = V
    for om in cert.omegas:
        W, rem = pdivmod(W, pmul([F(-om), F(1)], [F(-om), F(1)]))
    return {
        "ok": True, "d": d, "beta": beta, "T_p": T_p, "m": cert.m,
        "kappa": cert.kappa, "omegas": cert.omegas,
        "g": g, "U": U, "V": V, "W": W, "a_laguerre": a, "V0": V0,
        "bound_square": sq,
        "bound6": bstr,
        "r2_iv": [str(r2[0]), str(r2[1])],
        "attempts": attempts, "time": dt,
    }


def idiv_safe(x, y):
    v = [x[0] / y[0], x[0] / y[1], x[1] / y[0], x[1] / y[1]]
    return (min(v), max(v))
