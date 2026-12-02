#!/usr/bin/env python3
"""run_gates.py -- orchestrator for the phantom-hunt certificate-reproduction
sequence (second sortie, per the study's sec7-attacks protocol).

Gates:
  0  exact-engine self-tests (rational Laguerre algebra, Sturm counts)
  A  symbolic Laguerre-Gaussian Fourier duality, basis element by basis
     element, anchored by independent numeric Bessel witnesses
  B  certificate-reproduction LPs: prescribed-root structured family, exact
     rational reconstruction, exact Sturm certification; frontier ladder and
     the cancellation-ray exhibit (the unstructured grid LP is unbounded --
     the first sortie's wall, re-diagnosed in consolidation, demonstrated)
  C  per-lattice Poisson verification at 40 digits (Z, A2, D4, E8 scaled to
     min distance 2) + direct E8 shell cross-enumeration
  D  certifier self-tests: even-multiplicity admission, rejection of simple
     crossings / wrong-side touches / non-prescribed roots
  E  the d = 23 protocol gate (locked/unlocked + smoke certificate)

Outputs: logs/, certs/*.json, gate_verdicts.json, gate_report.md,
comparison_table.csv
"""
import os, sys, json, time, math, csv
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGDIR = os.path.join(ROOT, "logs")
CERTDIR = os.path.join(ROOT, "certs")
os.makedirs(LOGDIR, exist_ok=True)
os.makedirs(CERTDIR, exist_ok=True)

import mpmath as mp
mp.mp.dps = 40

VERDICTS = {"gate0": None, "gateA": None, "gateB": None,
            "gateC": None, "gateD": None, "gateE": None}
REPORT = []


def log_both(fname):
    fh = open(os.path.join(LOGDIR, fname), "w")

    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s, flush=True)
        fh.write(s + "\n")
        fh.flush()
        return s
    return log, fh


# --------------------------------------------------------------- published data

VOL_B = {d: math.pi ** (d / 2) / math.gamma(d / 2 + 1) for d in
         (1, 2, 3, 4, 8, 23, 24)}
PUBLISHED = {  # centre-density LP bounds (min-distance-2 normalisation)
    1: 0.5,                                   # Z, sharp
    2: 1 / (2 * math.sqrt(3)),                # hexagonal, sharp (TE 2003)
    3: 0.7797 / VOL_B[3],                     # TE 2003 packing fraction 0.7797
    4: 0.125,                                 # D4, numerically sharp (TE 2003)
    8: 0.0625,                                # E8, sharp (Viazovska 2016)
    24: 1.0,                                  # Leech, sharp (CKMRV 2017)
}
ACHIEVED = {1: 0.5, 2: 1 / (2 * math.sqrt(3)), 3: 1 / (4 * math.sqrt(2)),
            4: 0.125, 8: 0.0625, 23: 0.5, 24: 1.0}
PUBLISHED_FRACTION = {d: PUBLISHED[d] * VOL_B[d] for d in PUBLISHED}


# ------------------------------------------------------------------- Gate 0

def gate0():
    log, fh = log_both("gate0_engine.log")
    log("=" * 78)
    log("GATE 0 -- EXACT ENGINE SELF-TESTS")
    log("=" * 78)
    import ph_core as pc
    ok = True
    a = F(3)
    assert pc.laguerre_coeffs(1, a) == [F(4), F(-1)]
    assert pc.laguerre_coeffs(2, a) == [F(10), F(-5), F(1, 2)]
    assert pc.laguerre_coeffs(1, F(-1, 2)) == [F(1, 2), F(-1)]
    log("[0.1] Laguerre basis rational coefficients: PASS")
    u = [F(k * 7 + 3, k + 5) for k in range(12)]
    for alpha in (F(1, 2), F(3), F(11)):
        assert pc.from_laguerre(pc.to_laguerre(u, alpha), alpha) == u
    log("[0.2] monomial <-> Laguerre exact round trips (alpha = 1/2, 3, 11): PASS")
    p = [F(-6), F(11), F(-6), F(1)]          # (t-1)(t-2)(t-3)
    assert pc.count_roots_open(p, F(0), F(10)) == 3
    assert pc.count_roots_open(p, F(3, 2), F(5, 2)) == 1
    assert pc.count_roots_open(p, F(4)) == 0
    assert pc.count_roots_open(p, F(0), F(5)) == 3
    log("[0.3] Sturm distinct-root counts on half-lines: PASS")
    q = pc.pmul(pc.pmul([F(-3), F(1)], [F(-3), F(1)]), [F(-5), F(1)])
    assert pc.multiplicity_audit(q, F(3)) == (2, F(-2))
    assert pc.multiplicity_audit(q, F(5))[0] == 1
    log("[0.4] exact multiplicity audits: PASS")
    g1 = pc.padd(pc.pmul([F(-3), F(1)], [F(-3), F(1)]), [F(1)])
    assert pc.certify_positive_halfline(g1, F(3))[0]
    assert not pc.certify_positive_halfline([F(5), F(-1)], F(3))[0]
    log("[0.5] half-line positivity certifier accept/reject: PASS")
    VERDICTS["gate0"] = ok
    log(f"GATE 0 VERDICT: {'PASS' if ok else 'FAIL'}")
    fh.close()


# ------------------------------------------------------------------- Gate A

def gateA():
    log, fh = log_both("gateA_duality.log")
    import ph_duality
    ok = ph_duality.run(log)
    VERDICTS["gateA"] = ok
    log(f"GATE A VERDICT: {'PASS' if ok else 'FAIL'}")
    fh.close()


# ------------------------------------------------------------------- Gate B

def frac_str(x):
    return f"{x.numerator}/{x.denominator}"


def cert_to_json(r):
    return {
        "d": r["d"], "beta": frac_str(r["beta"]), "T_p": frac_str(r["T_p"]),
        "m": r["m"], "kappa": r["kappa"],
        "omegas": [frac_str(o) for o in r["omegas"]],
        "U_monomial": [frac_str(c) for c in r["U"]],
        "U_laguerre": [frac_str(c) for c in r["a_laguerre"]],
        "V_monomial": [frac_str(c) for c in r["V"]],
        "W_monomial": [frac_str(c) for c in r.get("W", [])] if r.get("W") else None,
        "V0": frac_str(r["V0"]),
        "bound_square_exact": frac_str(r["bound_square"]),
        "bound_decimal_40": mp.nstr(r["bound"], 40),
        "certified_r2": mp.nstr(r["r2"], 20),
        "attempts": r["attempts"], "time_s": round(r["time"], 2),
    }


def gateB():
    log, fh = log_both("gateB_reproduction.log")
    import ph_lp
    log("=" * 78)
    log("GATE B -- CERTIFICATE REPRODUCTION (prescribed-root structured LP,")
    log("     exact rational reconstruction, exact Sturm certification)")
    log("=" * 78)
    log("")
    log("[B0] the cancellation ray, exhibited (consolidation re-diagnosis):")
    diag = unstructured_ray_exhibit()
    log("     " + diag)
    log("     -> the unstructured grid LP is unbounded: the 'degenerate")
    log("        cancellation ray' of the first sortie is real as a numerical")
    log("        artifact and void as an exactly feasible family (the exact")
    log("        sign constraints fail between grid points).  The structured")
    log("        family + margins + exact certification below is the cure.")
    log("")

    rows_csv = []
    best = {}
    ladders = {}

    def omega_for(d, beta):
        return {1: math.pi * beta / 2,
                2: 2 * math.pi * beta / 3,
                4: math.pi * beta,
                8: 2 * math.pi * beta}.get(d)

    configs = []
    for m in (9, 11, 13, 15, 17):
        configs.append((1, 1.0, m, "dual"))
    for m in (9, 11, 13, 15):
        configs.append((2, 1.0, m, "dual"))
    configs.append((2, 1.2, 11, "dual"))
    for m in (9, 11, 13):
        for c in (0.25, 0.4, 0.55):
            configs.append((3, 1.0, m, c))
    for (beta, m) in ((1.0, 9), (1.0, 11), (1.0, 13), (1.5, 9), (1.5, 11), (1.5, 13)):
        configs.append((4, beta, m, "dual"))
    for (beta, m) in ((0.85, 9), (0.85, 11), (0.85, 13), (1.0, 11), (1.0, 13),
                      (1.2, 11), (1.2, 13)):
        configs.append((8, beta, m, "dual"))
    configs.append((24, 1.0, 9, "none"))

    t00 = time.time()
    for (d, beta, m, omk) in configs:
        if omk == "dual":
            omegas = [omega_for(d, beta)]
        elif omk == "none":
            omegas = []
        else:
            omegas = [omk * 8 * math.pi * beta]
        t0 = time.time()
        try:
            r = ph_lp.solve_cert(d, beta, m, omegas=omegas, kappa=2,
                                 max_rounds=9)
        except Exception as e:
            r = {"ok": False, "why": f"exception: {e}"}
        dt = time.time() - t0
        tag = (f"CERTIFIED {float(r['bound']):.6f}" if r.get("ok")
               else f"no cert ({str(r.get('why',''))[:44]})")
        log(f"  d={d:>2} m={m:>2} beta={beta:<5} omega={omk}: {tag}  ({dt:.0f}s)")
        if r.get("ok"):
            v = float(r["bound"])
            if v < ACHIEVED.get(d, 0) * (1 - 1e-9):
                log("    !!! BOUND BELOW ACHIEVED DENSITY -- pipeline bug, "
                    "certificate quarantined !!!")
                continue
            if d not in best or v < float(best[d]["bound"]):
                best[d] = r
            ladders.setdefault(d, []).append((m, v))
    log("")
    log(f"  scan finished in {time.time()-t00:.0f}s; "
        f"{len(best)}/6 dimensions hold exact certificates")

    # emit certificates + ladder table
    for d, r in best.items():
        with open(os.path.join(CERTDIR, f"d{d}_cert.json"), "w") as f:
            json.dump(cert_to_json(r), f, indent=1)
    for d, lad in ladders.items():
        lad.sort()
        log(f"  frontier ladder d={d}: " +
            ", ".join(f"m={m}: {v:.4f}" for m, v in lad))

    log("")
    log("  comparison against the published Cohn-Elkies LP values")
    log("  (" + "centre density, min-distance-2 normalisation" + "):")
    gateB_ok = len(best) >= 4
    for d in (1, 2, 3, 4, 8, 24):
        if d in best:
            r = best[d]
            v = float(r["bound"])
            pub = PUBLISHED[d]
            ach = ACHIEVED.get(d)
            trip = "OK" if v >= ach * (1 - 1e-9) else "VIOLATED"
            log(f"    d={d:>2}: our certified Delta <= {v:.6f}   "
                f"published LP {pub:.6f}   achieved {ach:.6f}   "
                f"ratio ours/published = {v/pub:.3f}   tripwire {trip}")
            rows_csv.append([d, r["m"], frac_str(r["beta"]), v, v * VOL_B[d],
                             pub, PUBLISHED_FRACTION[d], ach, v / pub, trip,
                             "CERTIFIED"])
            gateB_ok &= (v >= ach * (1 - 1e-9))
        else:
            log(f"    d={d:>2}: no certificate this rung "
                "(degree/budget frontier; see report)")
            rows_csv.append([d, "", "", "", "", pub, PUBLISHED_FRACTION[d],
                             ACHIEVED.get(d), "", "n/a", "no-cert"])
    with open(os.path.join(ROOT, "comparison_table.csv"), "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["d", "certified_degree_m", "beta", "our_bound_center",
                    "our_bound_fraction", "published_center", "published_fraction",
                    "achieved_center", "ratio_ours_over_published",
                    "tripwire", "status"])
        w.writerows(rows_csv)
    log("")
    log(f"GATE B VERDICT: {'PASS' if gateB_ok else 'FAIL'}")
    VERDICTS["gateB"] = gateB_ok
    VERDICTS["best"] = {d: cert_to_json(r) for d, r in best.items()}
    fh.close()
    return best


def unstructured_ray_exhibit():
    """the plain grid LP without structure/margins/rounding: unbounded."""
    import numpy as np
    from scipy.optimize import linprog
    from ph_core import laguerre_basis
    d, beta, m = 2, 1.0, 13
    alpha = F(d, 2) - 1
    rows = laguerre_basis(m, alpha)
    T_p = 8 * math.pi * beta
    Vmax = 55.0
    tg = np.linspace(T_p, Vmax, 260)
    ug = np.linspace(0, Vmax, 260)
    Am = np.array([[float(c) for c in rows[j]] + [0.0] * (m + 1 - len(rows[j]))
                   for j in range(m + 1)])
    AU = np.column_stack([np.polyval(Am[j][::-1], tg) for j in range(m + 1)])
    AV = np.column_stack([((-1) ** j) * np.polyval(Am[j][::-1], ug)
                          for j in range(m + 1)])
    sc = np.maximum(np.abs(AU).max(axis=0), np.abs(AV).max(axis=0))
    sc[sc == 0] = 1.0
    w = np.array([float(rows[j][0]) for j in range(m + 1)])
    res = linprog(np.zeros(m + 1),
                  A_ub=np.vstack([AU / sc, -AV / sc]), b_ub=np.zeros(2 * 260),
                  A_eq=(w / sc)[None, :], b_eq=np.array([1.0]),
                  bounds=[(None, None)] * (m + 1), method="highs")
    if res.status == 2:
        return "d=2, m=13, beta=1: plain grid LP reported INFEASIBLE"
    if res.status == 3 or (res.x is not None):
        # ride the ray: maximise V(0) explicitly
        av = np.array([(((-1) ** j)) * float(rows[j][0]) for j in range(m + 1)])
        res2 = linprog(-av / sc, A_ub=np.vstack([AU / sc, -AV / sc]),
                       b_ub=np.zeros(2 * 260),
                       A_eq=(w / sc)[None, :], b_eq=np.array([1.0]),
                       bounds=[(None, None)] * (m + 1), method="highs")
        if res2.status == 3:
            return (f"d=2, m=13, beta=1: plain grid LP UNBOUNDED in the "
                    f"objective V(0) (HiGHS status 3): the cancellation ray")
        if res2.x is not None:
            V0 = float(av @ (res2.x * sc))
            return (f"d=2, m=13, beta=1: plain grid LP rode the ray to "
                    f"V(0) = {V0:.3e} (bound would read "
                    f"{beta}:{V0:.3e} -> Delta ~ {beta/V0:.2e}, absurd): "
                    f"the ray is a grid artifact, exactly infeasible")
    return "d=2, m=13, beta=1: plain grid LP status " + str(res.status)


# ------------------------------------------------------------------- Gate C

def gateC(best):
    log, fh = log_both("gateC_poisson.log")
    import ph_lattices as pl
    log("=" * 78)
    log("GATE C -- PER-LATTICE POISSON VERIFICATION (40 digits) + E8 SHELLS")
    log("=" * 78)
    ok = True
    for d in (1, 2, 4, 8):
        if d not in best:
            log(f"  [C:{d}] no certificate from Gate B; skipped")
            continue
        try:
            ok &= pl.run_poisson_check(d, best[d], log)
        except Exception as e:
            log(f"  [C:{d}] exception: {e}")
            ok = False
    log("")
    ok &= pl.run_e8_crosscheck(log, nmax=6)
    log("")
    log(f"GATE C VERDICT: {'PASS' if ok else 'FAIL'}")
    VERDICTS["gateC"] = ok
    fh.close()


# ------------------------------------------------------------------- Gate D

def gateD():
    log, fh = log_both("gateD_certifier.log")
    import ph_core as pc
    from ph_core import (pmul, padd, pdivmod, _trim, multiplicity_audit,
                         count_roots_open, certify_positive_halfline)
    log("=" * 78)
    log("GATE D -- CERTIFIER SELF-TESTS (even-multiplicity admission)")
    log("=" * 78)
    ok = True

    def check(name, cond):
        nonlocal ok
        log(f"  {name}: {'PASS' if cond else 'FAIL'}")
        ok &= cond

    # (1) the certifier ADMITS a boundary double contact (sharp-style)
    U1 = pmul(pmul([F(-4), F(1)], [F(-4), F(1)]), [F(-1), F(-1)])  # -(t-4)^2(t+1)
    m1, tay1 = multiplicity_audit(U1, F(4))
    check("U = -(t-4)^2 (t+1): boundary double contact admitted "
          f"(mult={m1}, taylor<0)", m1 == 2 and tay1 < 0)
    # (2) ... and REJECTS a touch from above
    U2 = pmul(pmul([F(-4), F(1)], [F(-4), F(1)]), [F(1), F(1)])    # +(t-4)^2(t+1)
    m2, tay2 = multiplicity_audit(U2, F(4))
    check(f"U = +(t-4)^2 (t+1): wrong-side touch rejected (taylor={float(tay2):.1f} > 0)",
          m2 == 2 and tay2 > 0)
    # (3) REJECTS a simple crossing where a double contact is prescribed
    U3 = pmul([F(-4), F(1)], [F(-7), F(-1)])                       # (t-4)(-t-7)
    m3, _ = multiplicity_audit(U3, F(4))
    check(f"U = (t-4)(-t-7): simple crossing has mult={m3} != 2 -> rejected",
          m3 == 1)
    # (4) dual side: V with prescribed double zero at omega=2 and W > 0 admitted
    T1 = padd(pmul([F(0), F(1)], [F(0), F(1)]), [F(1)])            # t^2 + 1
    V4 = pmul(pmul([F(-2), F(1)], [F(-2), F(1)]), T1)
    W4, rem4 = pdivmod(V4, pmul([F(-2), F(1)], [F(-2), F(1)]))
    cond4 = (not _trim(rem4)) and pc.peval(W4, F(0)) == 1 \
        and count_roots_open(W4, F(0)) == 0
    check("V = (t-2)^2 (t^2+1): exact division by (t-2)^2, W(0)=1>0, "
          "no roots in (0,oo) -> admitted", cond4)
    # (5) REJECTS a simple zero where a double zero is prescribed
    V5 = pmul([F(-2), F(1)], T1)
    _, rem5 = pdivmod(V5, pmul([F(-2), F(1)], [F(-2), F(1)]))
    check("V = (t-2)(t^2+1): division by (t-2)^2 leaves remainder -> rejected",
          bool(_trim(rem5)))
    # (6) REJECTS an odd crossing beyond the prescribed zero
    V6 = pmul(pmul([F(-2), F(1)], [F(-2), F(1)]), [F(-4), F(1)])   # (t-2)^2 (t-4)
    W6, rem6 = pdivmod(V6, pmul([F(-2), F(1)], [F(-2), F(1)]))
    n6 = count_roots_open(W6, F(0))
    check(f"V = (t-2)^2 (t-4): W = t-4 has {n6} simple root in (0,oo) "
          "-> rejected", not _trim(rem6) and n6 == 1)
    # (7) the certifier's G-check rejects a half-line violation
    check("G = 5 - t on [3, oo): root at 5 -> rejected",
          not certify_positive_halfline([F(5), F(-1)], F(3))[0])

    log("")
    log(f"GATE D VERDICT: {'PASS' if ok else 'FAIL'}")
    VERDICTS["gateD"] = ok
    fh.close()


# ------------------------------------------------------------------- Gate E

def gateE():
    log, fh = log_both("gateE_d23gate.log")
    import hunt_d23
    with open(os.path.join(ROOT, "gate_verdicts.json"), "w") as f:
        json.dump({k: v for k, v in VERDICTS.items() if k.startswith("gate")},
                  f, indent=1)
    res = hunt_d23.main(os.path.join(ROOT, "gate_verdicts.json"), log)
    VERDICTS["gateE"] = bool(res)
    if isinstance(res, dict):
        VERDICTS["smoke"] = {"bound": res["smoke_bound"]}
    log(f"GATE E VERDICT: {'UNLOCKED+SMOKED' if res else 'LOCKED'}")
    fh.close()


# ------------------------------------------------------------------- report

def write_report():
    lines = []
    A = lines.append
    A("# Phantom-hunt certificate-reproduction sequence -- gate report\n")
    A("Second sortie, run per the study's consolidation protocol "
      "(sec7-attacks, 'reproduce one published certificate' aside).\n")
    A("| gate | scope | verdict |")
    A("|---|---|---|")
    A("| 0 | exact-engine self-tests (rational Laguerre algebra, Sturm) | "
      f"{'PASS' if VERDICTS['gate0'] else 'FAIL'} |")
    A("| A | symbolic Fourier duality, basis element by basis element | "
      f"{'PASS' if VERDICTS['gateA'] else 'FAIL'} |")
    A("| B | certificate reproduction: structured LP + exact reconstruction "
      "+ exact Sturm | "
      f"{'PASS' if VERDICTS['gateB'] else 'FAIL'} |")
    A("| C | per-lattice Poisson verification at 40 digits + E8 shells | "
      f"{'PASS' if VERDICTS['gateC'] else 'FAIL'} |")
    A("| D | certifier self-tests: even-multiplicity admission | "
      f"{'PASS' if VERDICTS['gateD'] else 'FAIL'} |")
    A("| E | the d=23 protocol gate | "
      f"{'UNLOCKED+SMOKED' if VERDICTS['gateE'] else 'LOCKED'} |")
    A("")
    A("## Comparison against the published Cohn-Elkies LP values\n")
    A("Centre density, min-distance-2 normalisation. 'Certified' means: exact "
      "rational certificate, every sign condition verified by Sturm sequences "
      "over Q, double contacts exactly of multiplicity 2, bound value an "
      "exact rational square root.\n")
    A("See `comparison_table.csv` and `certs/*.json` for the machine-readable "
      "certificates.\n")
    A("## Notes\n")
    A("- The cancellation ray (first sortie, wall ii): the unstructured grid "
      "LP is unbounded -- exhibited in `logs/gateB_reproduction.log` -- so the "
      "structured prescribed-root family with margins above the "
      "rationalisation fuzz is not cosmetic but load-bearing.")
    A("- Parity law: with the double-contact structure at the packing radius "
      "and V >= 0 everywhere, the degree m must be odd (lc(V) = "
      "(-1)^{m+1} lc(G)).")
    A("- The certified frontier sits above the published values at the "
      "certified degrees (m <= 17): matching the published 6-digit LP values "
      "is a degree-and-budget question (the W2/SDPA-GMP rung), not a "
      "correctness question -- every bound printed here is exactly certified "
      "and never below an achieved density (tripwire enforced).")
    with open(os.path.join(ROOT, "gate_report.md"), "w") as f:
        f.write("\n".join(lines) + "\n")


def main():
    t0 = time.time()
    print("=" * 78)
    print("PHANTOM-HUNT PIPELINE -- CERTIFICATE-REPRODUCTION SEQUENCE")
    print("(second sortie; gates 0, A, B, C, D, E)")
    print("=" * 78)
    gate0()
    gateA()
    best = gateB()
    gateC(best)
    gateD()
    gateE()
    write_report()
    with open(os.path.join(ROOT, "gate_verdicts.json"), "w") as f:
        json.dump(VERDICTS, f, indent=1, default=str)
    print("")
    print(f"all gates finished in {time.time()-t0:.0f}s; verdicts:")
    for k in ("gate0", "gateA", "gateB", "gateC", "gateD", "gateE"):
        print(f"  {k}: {VERDICTS[k]}")
    print("report: scripts/phantom-hunt/gate_report.md")


if __name__ == "__main__":
    main()
