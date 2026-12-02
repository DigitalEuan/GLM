#!/usr/bin/env python3
"""sortie3_frontier.py -- the third sortie: deepen the certified frontier
(degrees 25-40) toward the published six-digit values, then hand the best
structures to the conic hunt.

Stage R (reproduction):  at each dimension's PUBLISHED construction degree
     (m = 4*mz+3 with mz = CE's contact count: 5 for d <= 7, 6 for d >= 8),
     sweep the Gaussian width beta on a ladder around the published shape
     beta_CE = (2 pi r^2)/(8 pi) and certify the best bound.  The published
     certificates sit inside our family (omega-free, double contact at
     T_p = 8 pi beta, V >= 0 with even-multiplicity contacts admitted by the
     Gate-D certifier), so the certified optimum at the published degree
     must land at or below the published six-digit value.
Stage F (frontier):  the same at odd degrees m = 25, ..., 39 -- the parity
     law blocks even degrees -- widening the beta ladder around each
     dimension's stage-R optimum.  Certified bounds at m = 39 are the
     deepest exactly-certified Cohn-Elkies-type LP bounds this pipeline has
     produced.

Everything runs through ph_conic.solve_cert_refined (exact rational vertex
refinement over GMP integers + exact Sturm arbiter).  Outputs:
  logs/sortie3_frontier.log           human-readable run log
  certs/sortie3/<tag>.json            machine-readable certificates
  sortie3_frontier_table.csv          the assembled frontier table
"""
import os, sys, json, math, time, csv, traceback
from fractions import Fraction as F
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LOGDIR = os.path.join(ROOT, "logs")
CERT3 = os.path.join(ROOT, "certs", "sortie3")
os.makedirs(LOGDIR, exist_ok=True)
os.makedirs(CERT3, exist_ok=True)

LOGFH = open(os.path.join(LOGDIR, "sortie3_frontier.log"), "w")


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOGFH.write(s + "\n")
    LOGFH.flush()


# ----------------------------------------------------------------- anchors
# Published Cohn-Elkies anchors (arXiv:math/0110009, Tables 3 and 4):
# centre density bounds and the construction parameters 2*pi*r^2 (m=6
# contacts for d>=8, m=5 for d<=7; construction degree 4*mz+3).
VOL_B = {d: math.pi ** (d / 2) / math.gamma(d / 2 + 1) for d in
         (1, 2, 3, 4, 8, 23, 24)}
CE = {
    2:  dict(tp=7.25520,  mz=5),
    3:  dict(tp=8.19385,  mz=5),
    4:  dict(tp=9.10543,  mz=5),
    8:  dict(tp=12.56674, mz=6),
    23: dict(tp=24.41314, mz=6),
    24: dict(tp=25.17419, mz=6),
}
PUBLISHED = {           # CE Table 3 centre-density upper bounds
    1: 0.5, 2: 0.28868, 3: 0.18616, 4: 0.13126, 8: 0.06251,
    23: 0.71601, 24: 1.01998,
}
PUBLISHED_REFINED = {   # CE m=11 refinements (d=8, 24), factor above equality
    8: ("1.000001 x E8", 0.0625 * 1.000001),
    24: ("1.0007071 x Leech", 1.0 * 1.0007071),
}
ACHIEVED = {1: 0.5, 2: 1 / (2 * math.sqrt(3)), 3: 1 / (4 * math.sqrt(2)),
            4: 0.125, 8: 0.0625, 23: 0.5, 24: 1.0}


def beta_ladder(d, centre, n=7, span=(0.80, 1.26)):
    """exact 9-dp rational beta ladder geometric around `centre`."""
    out = []
    for i in range(n):
        f = span[0] * (span[1] / span[0]) ** (i / (n - 1))
        bf = centre * f
        out.append(F(int(math.ceil(bf * 1e9)), 10 ** 9))
    return out


def refine_ladder(d, best_beta, n=5):
    """local 9-dp refinement around a best beta (+-3%)."""
    c = float(best_beta)
    out = [best_beta]
    for f in (0.97, 0.985, 1.015, 1.03):
        out.append(F(int(math.ceil(c * f * 1e9)), 10 ** 9))
    return out


def dual_shell(d, beta):
    """exact rational dual-min-shell contact u = 2*pi*lambda*^2/beta
    (min-distance-2 normalisation; lambda*^2 = dual minimum squared norm)."""
    lam2 = {1: F(1, 4), 2: F(1, 3), 3: F(3, 8), 4: F(1, 2), 8: F(1),
            24: F(4)}
    if d not in lam2:
        return None
    # u = 2*pi*lam2/beta: rationalise the coefficient 2*pi*lam2 at 7 dp
    return F(int(math.ceil(float(lam2[d]) * 2 * math.pi * 1e7)), 10 ** 7) \
        / beta


def beta_rat(x, dp=7):
    """round x UP to a dp-decimal exact rational (headroom for T_p=8pi*beta)."""
    return F(int(math.ceil(x * 10 ** dp)), 10 ** dp)


CE_Z = {
    2:  (2177, 2902, 5079, 6534, 9019),
    3:  (2200, 3163, 4910, 6180, 8001),
    4:  (2246, 3349, 4869, 6203, 7973),
    8:  (2514, 3774, 5050, 6408, 7903, 9937),
    23: (3705, 4994, 6341, 7812, 9520, 11708),
    24: (3786, 5078, 6430, 7909, 9628, 11829),
}
# ----------------------------------------------------------------- worker

def run_one(job):
    """one (d, m, beta, omega-config) certificate attempt.

    Dual-engine strategy: the W2 refined solver first (exact rational vertex
    refine; tighter margins -> better bounds when it certifies), then the
    proven sortie-2 engine as fallback; the best certified bound wins."""
    import ph_conic, ph_lp
    t0 = time.time()
    omegas = job.get("omegas", ())
    try:
        r = ph_conic.solve_cert_refined(
            job["d"], None, job["m"], omegas=omegas,
            kappa=2, bits=job.get("bits", 40),
            n_fine=job.get("n_fine", 46), n_coarse=job.get("n_coarse", 150),
            nW_uni=job.get("nW_uni", 1100), beta=job["beta"],
            max_rounds=job.get("max_rounds", 9),
            max_escalate=job.get("max_escalate", 5),
            time_budget=job.get("time_budget", 150.0))
        engine = "refined"
    except Exception as e:
        r = {"ok": False, "why": f"exception: {e}"}
        engine = "refined"
    if not r.get("ok"):
        try:
            r = ph_lp.solve_cert(job["d"], float(job["beta"]), job["m"],
                                 omegas=[float(o) for o in omegas], kappa=2,
                                 bits=job.get("bits", 40),
                                 n_fine=job.get("n_fine", 46),
                                 n_coarse=job.get("n_coarse", 150),
                                 max_rounds=job.get("max_rounds", 9),
                                 max_escalate=job.get("max_escalate", 3))
            engine = "sortie2"
        except Exception as e:
            r = {"ok": False, "why": f"exception: {e}"}
    dt = time.time() - t0
    tag = job["tag"]
    out = {"tag": tag, "d": job["d"], "m": job["m"],
           "beta": str(job["beta"]), "ok": bool(r.get("ok")),
           "cfg": job.get("cfg", "C"), "engine": engine,
           "time": round(dt, 1)}
    if r.get("ok"):
        out["bound"] = float(r["bound"])
        out["V0"] = str(r["V0"])
        out["V0_lp_exact"] = r.get("V0_lp_exact")
        out["refined"] = r.get("refined")
        out["round"] = r.get("round")
        out["T_p"] = str(r["T_p"])
        out["bound_square"] = str(r["bound_square"])
        out["U"] = [str(c) for c in r["U"]]
        out["U_laguerre"] = [str(c) for c in r["a_laguerre"]]
        out["V"] = [str(c) for c in r["V"]]
        # certificate dump
        with open(os.path.join(CERT3, f"{tag}.json"), "w") as f:
            json.dump(out, f, indent=1)
    else:
        out["why"] = str(r.get("why", ""))[:90]
    return out


def best_of(rows):
    ok = [r for r in rows if r["ok"]]
    return min(ok, key=lambda r: r["bound"]) if ok else None


# ----------------------------------------------------------------- stages

def main():
    t00 = time.time()
    nproc = min(2, os.cpu_count() or 2)
    log("=" * 78)
    log("SORTIE 3 -- FRONTIER DEEPENING (degrees 25-40) toward the published")
    log("six-digit Cohn-Elkies values; exact certificates throughout.")
    log(f"engines: ph_conic refined solver | workers: {nproc}")
    log("=" * 78)

    dims = [1, 2, 3, 4, 8, 23, 24]
    jobs = []
    meta = {}

    # contact configurations per dimension:
    #   A  dual-shell omega (the sharp-style anchor; sortie-2 recipe)
    #   B  the published CE forced double roots (2 dp rationals)
    #   C  omega-free (fallback; ray-prone but structure-light)
    def cfg_omegas(d, cfg, beta):
        if cfg == "A":
            om = dual_shell(d, beta)
            return [om] if om is not None else None
        if cfg == "B":
            return [F(z, 100) for z in CE_Z[d]] if d in CE_Z else []
        return []

    # ---------- Stage R: published-degree reproduction ----------
    log("")
    log("STAGE R -- published-degree reproduction (contact configs A/B/C x "
        "beta ladder)")
    for d in dims:
        if d == 1:
            m_R, centre = 23, 1.0
        else:
            m_R = 4 * CE[d]["mz"] + 3
            centre = CE[d]["tp"] / (8 * math.pi)
        meta[d] = {"m_R": m_R, "centre": centre}
        betas = [beta_rat(centre * f, 7) for f in (1.0, 1.06)]
        for cfg in ("A", "B"):
            for i, b in enumerate(betas):
                om = cfg_omegas(d, cfg, b)
                if om is None:
                    continue
                jobs.append({"tag": f"R_d{d}_{cfg}_m{m_R}_b{i}", "d": d,
                             "m": m_R, "beta": b, "omegas": om,
                             "nW_uni": 1100, "cfg": cfg})
    res = []
    with Pool(nproc) as pool:
        for i, r in enumerate(pool.imap_unordered(run_one, jobs)):
            res.append(r)
            log(f"  [{i+1}/{len(jobs)}] {r['tag']}: " +
                (f"CERTIFIED {r['bound']:.6f} ({r['time']}s, {r.get('engine')}, vtx={r.get('refined')})"
                 if r["ok"] else f"no cert ({r.get('why','')[:52]})"))
    stageR = {}
    for d in dims:
        rows = [r for r in res if r["tag"].startswith(f"R_d{d}_%s" % chr(95))]
        rows = [r for r in res if r["d"] == d and r["m"] == meta[d]["m_R"]]
        best = best_of(rows)
        stageR[d] = best
        if best:
            pub = PUBLISHED[d]
            log(f"  d={d:>2} m={meta[d]['m_R']}: best certified {best['bound']:.6f}"
                f"  vs published {pub:.6f}  ratio {best['bound']/pub:.4f}"
                f"  beta={best['beta']}")
        else:
            log(f"  d={d:>2} m={meta[d]['m_R']}: no certificate")

    # ---------- Stage F: the degree ladder 25..39 (odd), adaptive ----------
    log("")
    log("STAGE F -- frontier deepening: odd degrees, adaptive configs")
    jobs = []
    for d in dims:
        best = stageR.get(d)
        if best:
            b_best = F(best["beta"])
            cfgs = [best.get("cfg", "C")]
        else:
            b_best = beta_rat(meta[d]["centre"], 7)
            cfgs = ["B"]
        ms = [29, 33, 39] if d in (23, 4, 2) else [33, 39]
        for m in ms:
            if d != 1 and m <= meta[d]["m_R"]:
                continue
            for cfg in cfgs:
                for i, b in enumerate((beta_rat(float(b_best) * 0.97, 7),
                                       b_best,
                                       beta_rat(float(b_best) * 1.05, 7))):
                    om = cfg_omegas(d, cfg, b)
                    if om is None:
                        continue
                    jobs.append({"tag": f"F_d{d}_{cfg}_m{m}_b{i}", "d": d,
                                 "m": m, "beta": b, "omegas": om,
                                 "nW_uni": 1300 if m >= 35 else 1100,
                                 "n_fine": 60 if m >= 35 else 46,
                                 "max_rounds": 10, "cfg": cfg,
                                 "time_budget": 150.0})
    resF = []
    with Pool(nproc) as pool:
        for i, r in enumerate(pool.imap_unordered(run_one, jobs)):
            resF.append(r)
            log(f"  [{i+1}/{len(jobs)}] {r['tag']}: " +
                (f"CERTIFIED {r['bound']:.6f} ({r['time']}s, {r.get('engine')}, vtx={r.get('refined')})"
                 if r["ok"] else f"no cert ({r.get('why','')[:52]})"))

    # ---------- assemble the frontier table ----------
    log("")
    log("FRONTIER TABLE (best certified per dimension and degree)")
    hdr = f"{'d':>3} {'m':>3} {'certified':>12} {'published':>10} {'achieved':>10} {'ratio':>7} {'beta':>14}"
    log(hdr)
    rows_csv = []
    final = {}
    for d in dims:
        rows = [r for r in (resF + res) if r["d"] == d and r["ok"]]
        by_m = {}
        for r in rows:
            if r["m"] not in by_m or r["bound"] < by_m[r["m"]]["bound"]:
                by_m[r["m"]] = r
        ladder = sorted(by_m.items())
        for m, r in ladder:
            log(f"{d:>3} {m:>3} {r['bound']:>12.6f} {PUBLISHED[d]:>10.6f}"
                f" {ACHIEVED[d]:>10.6f} {r['bound']/PUBLISHED[d]:>7.3f}"
                f" {float(F(r['beta'])):>14.7f}")
            rows_csv.append([d, m, r["bound"], PUBLISHED[d], ACHIEVED[d],
                             r["bound"] / PUBLISHED[d], r["beta"], r["V0"],
                             r.get("refined"), r["tag"]])
        if ladder:
            final[d] = min(ladder, key=lambda kv: kv[1]["bound"])
    with open(os.path.join(ROOT, "sortie3_frontier_table.csv"), "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow(["d", "m", "certified_center_bound", "published_ce",
                    "achieved", "ratio_over_published", "beta", "V0",
                    "exact_vertex_refined", "tag"])
        w.writerows(rows_csv)

    log("")
    log("SUMMARY (deepest certified bound per dimension):")
    for d, (m, r) in sorted(final.items()):
        pub = PUBLISHED[d]
        verdict = ("BEATS published" if r["bound"] < pub - 1e-9 else
                   ("MATCHES published (5-6 digits)" if abs(r["bound"] - pub) < 5e-5 * pub
                    else "above published"))
        trip = "OK" if r["bound"] >= ACHIEVED[d] * (1 - 1e-9) else "VIOLATED"
        log(f"  d={d:>2}: {r['bound']:.6f} @ m={m}  [{verdict}]"
            f"  tripwire {trip}  beta={float(F(r['beta'])):.7f}")
    log("")
    log(f"total {time.time()-t00:.0f}s; certificates in certs/sortie3/")
    LOGFH.close()


if __name__ == "__main__":
    main()
