#!/usr/bin/env python3
"""sortie3_hunt_d23.py -- the SDPA-GMP-class hunt itself, at dimension 23.

Protocol context (study sec7-attacks): the d=23 protocol gate (Gate E) opened
when the certificate-reproduction sequence passed; the smoke certificate flew
at m=9 (centre density <= 28.515043, exactly certified).  This sortie-3
module is the hunt that gate was guarding: an optimisation sweep over the
structured certificate family in d=23 -- Gaussian width ladder x contact
structure x degree ladder -- every candidate certified by exact Sturm
sequences over Q, the best structure refined through the exact rational
vertex solve (GMP integers), with the tripwire (no bound below the laminated
lattice Lambda_23's achieved centre density 1/2) enforced on every row.

Targets on the ledger:
  published CE d=23 centre-density LP bound ......... 0.71601  (m=6, 2003)
  the phantom packing's claimed density ............. 0.50635   (1.27% above
                                                      Lambda_23's 0.5)
  Lambda_23 achieved centre density (tripwire) ...... 0.5

Output: logs/sortie3_hunt_d23.log, certs/sortie3/H_*.json,
sortie3_hunt_table.csv, and the verdict paragraph data.
"""
import os, sys, json, math, time, csv
from fractions import Fraction as F
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT3 = os.path.join(ROOT, "certs", "sortie3")
os.makedirs(CERT3, exist_ok=True)
LOGFH = open(os.path.join(ROOT, "logs", "sortie3_hunt_d23.log"), "w")


def log(*a):
    s = " ".join(str(x) for x in a)
    print(s, flush=True)
    LOGFH.write(s + "\n")
    LOGFH.flush()


PUBLISHED = 0.71601
PHANTOM_LINE = 0.5 * 1.0127          # the phantom's claimed centre density
ACHIEVED = 0.5                        # Lambda_23 tripwire
CE_Z = (3705, 4994, 6341, 7812, 9520, 11708)
BETA_CE = 24.41314 / (8 * math.pi)


def beta_rat(x, dp=7):
    return F(int(math.ceil(x * 10 ** dp)), 10 ** dp)


def run_one(job):
    import ph_conic, ph_lp
    t0 = time.time()
    omegas = job.get("omegas", ())
    try:
        r = ph_conic.solve_cert_refined(
            23, None, job["m"], omegas=omegas, kappa=2,
            bits=40, n_fine=job.get("n_fine", 46),
            n_coarse=job.get("n_coarse", 150),
            nW_uni=job.get("nW_uni", 1100), beta=job["beta"],
            max_rounds=10, max_escalate=5, time_budget=300.0)
        engine = "refined"
    except Exception as e:
        r = {"ok": False, "why": f"exception: {e}"}
        engine = "refined"
    if not r.get("ok"):
        try:
            r = ph_lp.solve_cert(23, float(job["beta"]), job["m"],
                                 omegas=[float(o) for o in omegas], kappa=2,
                                 max_rounds=10, max_escalate=3)
            engine = "sortie2"
        except Exception as e:
            r = {"ok": False, "why": f"exception: {e}"}
    dt = time.time() - t0
    out = {"tag": job["tag"], "m": job["m"], "beta": str(job["beta"]),
           "nomega": len(omegas), "ok": bool(r.get("ok")),
           "engine": engine, "time": round(dt, 1)}
    if r.get("ok"):
        v = float(r["bound"])
        out["bound"] = v
        out["V0"] = str(r["V0"])
        out["T_p"] = str(r["T_p"])
        out["bound_square"] = str(r["bound_square"])
        out["U_laguerre"] = [str(c) for c in r["a_laguerre"]]
        out["refined"] = r.get("refined")
        trip = "OK" if v >= ACHIEVED * (1 - 1e-9) else "VIOLATED"
        out["tripwire"] = trip
        if trip == "VIOLATED":
            out["quarantined"] = True
            return out
        with open(os.path.join(CERT3, f"{job['tag']}.json"), "w") as f:
            json.dump(out, f, indent=1)
    else:
        out["why"] = str(r.get("why", ""))[:90]
    return out


def main():
    t00 = time.time()
    log("=" * 78)
    log("THE SDPA-GMP-CLASS HUNT ITSELF -- d = 23")
    log("targets: published %.5f | phantom %.5f | tripwire %.1f"
        % (PUBLISHED, PHANTOM_LINE, ACHIEVED))
    log("=" * 78)

    jobs = []
    # sweep 1: contact structure x width ladder at the published degree (27)
    for f in (0.92, 0.9713, 1.03, 1.10):
        b = beta_rat(BETA_CE * f, 7)
        jobs.append({"tag": f"H_B_m27_b{f}", "m": 27, "beta": b,
                     "omegas": [F(z, 100) for z in CE_Z]})
        jobs.append({"tag": f"H_C_m27_b{f}", "m": 27, "beta": b, "omegas": []})
    # the parity-law boundary: even degree must fail certification
    jobs.append({"tag": "H_PARITY_m28", "m": 28,
                 "beta": beta_rat(BETA_CE, 7),
                 "omegas": [F(z, 100) for z in CE_Z]})

    res = []
    with Pool(2) as pool:
        for i, r in enumerate(pool.imap_unordered(run_one, jobs)):
            res.append(r)
            if r["ok"]:
                log(f"  [{i+1}/{len(jobs)}] {r['tag']}: CERTIFIED "
                    f"{r['bound']:.6f} ({r['time']}s, {r['engine']}) "
                    f"tripwire {r['tripwire']}")
            else:
                log(f"  [{i+1}/{len(jobs)}] {r['tag']}: no cert "
                    f"({r.get('why','')[:56]})")

    # sweep 2: degree ladder at the best structure
    ok = [r for r in res if r.get("ok") and not r.get("quarantined")]
    if ok:
        best = min(ok, key=lambda r: r["bound"])
        b_best = F(best["beta"])
        cfg_om = ([F(z, 100) for z in CE_Z] if best["nomega"] else [])
        jobs2 = []
        for m in (29, 33, 35, 37, 39):
            if m <= best["m"]:
                continue
            jobs2.append({"tag": f"H2_m{m}", "m": m, "beta": b_best,
                          "omegas": cfg_om,
                          "nW_uni": 1300 if m >= 35 else 1100,
                          "n_fine": 60 if m >= 35 else 46})
        res2 = []
        with Pool(2) as pool:
            for i, r in enumerate(pool.imap_unordered(run_one, jobs2)):
                res2.append(r)
                if r["ok"]:
                    log(f"  [{i+1}/{len(jobs2)}] {r['tag']}: CERTIFIED "
                        f"{r['bound']:.6f} ({r['time']}s, {r['engine']})")
                else:
                    log(f"  [{i+1}/{len(jobs2)}] {r['tag']}: no cert "
                        f"({r.get('why','')[:56]})")
        res += res2

    # verdict
    ok = [r for r in res if r.get("ok") and not r.get("quarantined")]
    rows = sorted(ok, key=lambda r: r["bound"])
    log("")
    log("HUNT LEDGER (certified d=23 centre-density bounds, best last):")
    with open(os.path.join(ROOT, "sortie3_hunt_table.csv"), "w",
              newline="") as f:
        w = csv.writer(f)
        w.writerow(["tag", "m", "beta", "n_omega", "certified_bound",
                    "engine", "exact_vertex", "tripwire", "time_s"])
        for r in rows:
            log(f"  m={r['m']:>2} beta={float(F(r['beta'])):.7f} "
                f"nomega={r['nomega']}: {r['bound']:.6f} [{r['engine']}]")
            w.writerow([r["tag"], r["m"], r["beta"], r["nomega"],
                        r["bound"], r["engine"], r.get("refined"),
                        r["tripwire"], r["time"]])
    if rows:
        best = rows[0]
        log("")
        log("VERDICT:")
        log(f"  best certified d=23 bound: {best['bound']:.6f} "
            f"(m={best['m']}, beta={float(F(best['beta'])):.7f}, "
            f"{best['nomega']} prescribed dual contacts)")
        log(f"  vs published CE (0.71601): ratio {best['bound']/PUBLISHED:.4f} "
            f"-> {'IMPROVES the published value' if best['bound'] < PUBLISHED else 'above published'}")
        log(f"  vs the phantom's line ({PHANTOM_LINE:.5f}): "
            f"{'the phantom is DEAD (bound below its claim)' if best['bound'] < PHANTOM_LINE else 'the phantom SURVIVES the LP rung (living space shrunk from 0.71601 to %.4f)' % best['bound']}")
        log(f"  tripwire vs Lambda_23 ({ACHIEVED}): "
            f"{'held' if best['bound'] >= ACHIEVED else 'VIOLATED'}")
    else:
        log("  no certified hunt row this rung")
    # parity exhibit
    par = [r for r in res if r["tag"] == "H_PARITY_m28" and not r["ok"]]
    if par:
        log(f"  parity law exhibit (m=28, even): rejected as predicted "
            f"({par[0].get('why','')[:60]})")
    log("")
    log(f"total {time.time()-t00:.0f}s")
    LOGFH.close()


if __name__ == "__main__":
    main()
