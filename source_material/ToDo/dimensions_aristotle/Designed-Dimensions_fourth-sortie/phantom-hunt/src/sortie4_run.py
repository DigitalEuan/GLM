#!/usr/bin/env python3
"""sortie4_run.py -- the all-exact sortie-4 job runner.

Foreground chunked runner (the sandbox reaps background processes): each
invocation pulls un-done jobs from the queue until the wall-clock budget is
exhausted, appending results to sortie4_ledger.jsonl.  Idempotent.

Every engine link is exact: rational simplex (Bland/Dantzig), exact Sturm
cuts, RNS audit, modular cross-check, exact-interval reporting.  No floats,
no RNG, no hashing, no mpmath, no numpy/scipy.

Usage: python3 sortie4_run.py [--budget 540] [--stage V|F|GATES|ALL] [--only TAG]
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import os, sys, json, math, time, argparse
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT4 = os.path.join(ROOT, "certs", "sortie4")
os.makedirs(CERT4, exist_ok=True)
LEDGER = os.path.join(ROOT, "sortie4_ledger.jsonl")

PUBLISHED = {1: 0.5, 2: 0.28868, 3: 0.18616, 4: 0.13126, 8: 0.06251,
             23: 0.71601, 24: 1.01998}
SORTIE3 = {("R_d1_m9_b1.0"): 0.593362, ("R_d1_m11_b1.0"): 0.539906,
           ("R_d2_m9_b1.0"): 0.440431, ("R_d2_m11_b1.0"): 0.363743,
           ("R_d3_m11_b1.0"): 0.271386, ("R_d4_m9_b1.0"): 0.371141,
           ("R_d4_m11_b1.0"): 0.297433, ("W3_d8_m11_b1.2"): 0.271338}

CE_Z = {8: (2514, 3774, 5050, 6408, 7903, 9937),
        23: (3705, 4994, 6341, 7812, 9520, 11708)}
CE_TP = {23: 24.41314}


def beta_rat(x, dp=7):
    return F(int(math.ceil(x * 10 ** dp)), 10 ** dp)


def dual_shell(d, beta):
    lam2 = {1: F(1, 4), 2: F(1, 3), 3: F(3, 8), 4: F(1, 2), 8: F(1)}
    return F(int(math.ceil(float(lam2[d]) * 2 * math.pi * 1e7)), 10 ** 7) / beta


def build_queue():
    jobs = []
    # ---- Stage V: matched-degree validation (all-exact vs sortie-3)
    for (d, ms) in ((1, (9, 11, 13)), (2, (9, 11)), (4, (9, 11))):
        for m in ms:
            b = beta_rat(1.0)
            jobs.append({"tag": f"R_d{d}_m{m}_b1.0", "stage": "V", "d": d,
                         "m": m, "beta": b, "omegas": [dual_shell(d, b)],
                         "budget": 420.0})
    b8 = beta_rat(1.2)
    jobs.append({"tag": "W3_d8_m11_b1.2", "stage": "V", "d": 8, "m": 11,
                 "beta": b8, "omegas": [dual_shell(8, b8)], "budget": 480.0})
    # ---- Stage F: the degree frontier (all-exact)
    for m in (15, 17, 19):
        b = beta_rat(1.0)
        jobs.append({"tag": f"R_d1_m{m}_b1.0", "stage": "F", "d": 1,
                     "m": m, "beta": b, "omegas": [dual_shell(1, b)],
                     "budget": 420.0})
    for m in (13, 15):
        jobs.append({"tag": f"W3_d8_m{m}_b1.2", "stage": "F", "d": 8,
                     "m": m, "beta": b8, "omegas": [dual_shell(8, b8)],
                     "budget": 480.0})
    # the 25-40 push: d=8 with the published CE contact structure
    for m in (25, 27):
        om = [F(z, 100) for z in CE_Z[8]]
        jobs.append({"tag": f"CE_d8_m{m}_b1.2", "stage": "F", "d": 8,
                     "m": m, "beta": b8, "omegas": om, "budget": 540.0})
    # d=23 rows (published contact structure, 3 contacts like sortie-3 H2)
    b23 = beta_rat(CE_TP[23] / (8 * math.pi))
    om23 = [F(z, 100) for z in CE_Z[23][:3]]
    for m in (13, 15):
        jobs.append({"tag": f"H3_d23_m{m}", "stage": "F", "d": 23, "m": m,
                     "beta": b23, "omegas": om23, "budget": 540.0})
    return jobs


def load_warm_V(job):
    """exact V_monomial from the matched sortie-3 certificate, if any."""
    tag = job["tag"]
    cand = os.path.join(CERT3D, tag + ".json")
    if os.path.exists(cand):
        try:
            r = json.load(open(cand))
            if r.get("ok") and r.get("V_monomial"):
                return [F(c) for c in r["V_monomial"]]
        except Exception:
            pass
    return None


CERT3D = os.path.join(ROOT, "certs", "sortie3")


def run_one(job, log=print):
    from sortie4_engine import solve_cert_exact, certify_structured_lenient
    from ph_lp import certify_structured
    t0 = time.time()
    res = solve_cert_exact(job["d"], job["beta"], job["m"],
                           omegas=job["omegas"], kappa=2,
                           warm_V=load_warm_V(job),
                           log=lambda *a: None,
                           time_budget=job.get("budget", 480.0))
    dt = time.time() - t0
    rec = {"tag": job["tag"], "d": job["d"], "m": job["m"],
           "beta": str(job["beta"]), "n_omega": len(job["omegas"]),
           "ok": bool(res.get("ok")), "time": round(dt, 1),
           "engine": "sortie4 all-exact"}
    if res.get("ok"):
        sq = res["bound_square"]
        b6 = res["bound6"]
        rec.update({"bound6": b6, "bound_square": str(sq),
                    "V0": str(res["V0"]), "round": res["round"],
                    "arbiter": res["arbiter"],
                    "attempts": res["attempts"]})
        pub = PUBLISHED.get(job["d"])
        if pub and b6:
            rec["ratio_over_published"] = round(float(b6) / pub, 4)
        if job["tag"] in SORTIE3:
            rec["sortie3_reference"] = SORTIE3[job["tag"]]
            rec["vs_sortie3_pct"] = round(
                100 * (float(b6) - SORTIE3[job["tag"]]) /
                SORTIE3[job["tag"]], 2)
        # persist certificate
        certf = os.path.join(CERT4, job["tag"] + ".json")
        with open(certf, "w") as fh:
            json.dump({
                "tag": job["tag"], "d": job["d"], "m": job["m"],
                "beta": str(job["beta"]), "T_p": str(res["T_p"]),
                "omegas": [str(o) for o in res["omegas"]],
                "V0": str(res["V0"]), "bound_square": str(sq),
                "bound6": b6, "arbiter": res["arbiter"],
                "U": [str(c) for c in res["U"]],
                "V": [str(c) for c in res["V"]],
                "g": [str(c) for c in res["g"]],
                "engine": "sortie4 all-exact (rational simplex, exact Sturm)",
            }, fh, indent=1)
        # Gates C' and F on certified certificates
        try:
            import ph_gates as pg
            logf = []
            okC, detC = pg.gate_cprime(job["d"], res, log=lambda *a: logf.append(" ".join(map(str, a))))
            rec["gateCprime"] = {"ok": okC,
                                 "err_bound": detC["err_bound"]}
            okF, detF = pg.gate_f(res, log=lambda *a: logf.append(" ".join(map(str, a))))
            rec["gateF"] = {
                "G": {"ok": detF["G"][0],
                      "route": detF["G"][1].get("route") if detF["G"][0] else detF["G"][1].get("why", detF["G"][1].get("gram", {}).get("why", ""))},
                "W": {"ok": detF["W"][0],
                      "route": detF["W"][1].get("route") if detF["W"][0] else detF["W"][1].get("why", detF["W"][1].get("gram", {}).get("why", ""))}}
        except Exception as e:
            rec["gates_error"] = repr(e)[:200]
    else:
        rec["why"] = res.get("why", "")[:160]
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=540.0)
    ap.add_argument("--stage", default="ALL")
    ap.add_argument("--only", default=None)
    args = ap.parse_args()
    done = set()
    if os.path.exists(LEDGER):
        with open(LEDGER) as fh:
            for line in fh:
                try:
                    r = json.loads(line)
                    if r.get("ok"):
                        done.add(r["tag"])     # failed entries are retried
                except Exception:
                    pass
    jobs = build_queue()
    # tighten per-job budgets so each job completes inside one tool window
    for j in jobs:
        j["budget"] = min(j.get("budget", 480.0), 240.0)
    t0 = time.time()
    for job in jobs:
        if args.stage != "ALL" and job["stage"] != args.stage:
            continue
        if args.only and args.only != job["tag"]:
            continue
        if job["tag"] in done:
            continue
        if time.time() - t0 > args.budget:
            print(f"[budget] stopping before {job['tag']}")
            break
        print(f"=== {job['tag']} (d={job['d']} m={job['m']} "
              f"omega x{len(job['omegas'])}) ===", flush=True)
        try:
            rec = run_one(job)
        except Exception as e:
            rec = {"tag": job["tag"], "ok": False, "attempted": True,
                   "error": repr(e)[:300]}
        rec["attempted"] = True
        with open(LEDGER, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
        print("   ->", json.dumps({k: rec.get(k) for k in
                                   ("ok", "bound6", "why", "time", "error",
                                    "vs_sortie3_pct", "arbiter")}),
              flush=True)


if __name__ == "__main__":
    main()
