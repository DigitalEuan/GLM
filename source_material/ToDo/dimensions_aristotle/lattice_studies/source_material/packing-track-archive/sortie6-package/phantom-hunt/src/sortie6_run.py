#!/usr/bin/env python3
"""sortie6_run.py -- sortie-6 job runner: the walls, attacked with the
fraction-free engine and topological root isolation.

Foreground chunked runner (the sandbox reaps background processes): each
invocation pulls un-done jobs from the queue until the wall-clock budget is
exhausted, appending results to sortie6_ledger.jsonl.  Idempotent by tag.

Engine: sortie4_engine.solve_cert_exact via the sortie-6 shim
(BareissSimplex + VAS cuts).  Every link exact: no floats, no RNG, no
hashing, no mpmath.

Usage: python3 sortie6_run.py [--budget 1800] [--stage V|W|ALL] [--only TAG]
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
CERT6 = os.path.join(ROOT, "certs", "sortie6")
os.makedirs(CERT6, exist_ok=True)
LEDGER = os.path.join(ROOT, "sortie6_ledger.jsonl")
CERT3D = os.path.join(ROOT, "certs", "sortie3")

from sortie4_run import beta_rat, dual_shell, PUBLISHED, CE_Z, CE_TP
from sortie4_engine import g_from_V_monomial

ENGINE_TAG = ("sortie6 all-exact (VAS topological isolation + exact simplex" + ("; Bareiss simplex" if __import__("os").environ.get("BAREISS") == "1" else ""))

SORTIE4_REF = {("R_d1_m9_b1.0"): 0.596512, ("R_d2_m9_b1.0"): 0.444679,
               ("W3_d8_m11_b1.2"): 0.350827}
SORTIE4_WALL = {
    "W_d1_m13_b1.0": "pass-1 simplex budget",
    "W_d1_m15_b1.0": "pass-1 simplex budget",
    "W_d4_m11_b1.0": "pass-1 simplex budget",
    "W_d8_m13_b1.2": "W has 2 distinct roots (twin pair)",
    "W_d8_m15_b1.2": "pass-1 simplex budget",
    "W_d8_m25_ce": "pass-1/2 ladder budget",
    "W_d23_m15": "G-side 2 distinct roots (twin pair)",
}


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


def build_queue():
    jobs = []
    # ---- Stage V: matched-degree sanity (shim must not regress)
    for (d, m) in ((1, 9), (2, 9)):
        b = beta_rat(1.0)
        jobs.append({"tag": f"R_d{d}_m{m}_b1.0", "stage": "V", "d": d,
                     "m": m, "beta": b, "omegas": [dual_shell(d, b)],
                     "budget": 240.0})
    b8 = beta_rat(1.2)
    jobs.append({"tag": "W3_d8_m11_b1.2", "stage": "V", "d": 8, "m": 11,
                 "beta": b8, "omegas": [dual_shell(8, b8)], "budget": 240.0})
    # ---- Stage W: the named sortie-4 walls
    b1 = beta_rat(1.0)
    for m in (13, 15):
        jobs.append({"tag": f"W_d1_m{m}_b1.0", "stage": "W", "d": 1, "m": m,
                     "beta": b1, "omegas": [dual_shell(1, b1)], "budget": 520.0})
    jobs.append({"tag": "W_d4_m11_b1.0", "stage": "W", "d": 4, "m": 11,
                 "beta": b1, "omegas": [dual_shell(4, b1)], "budget": 520.0})
    for m in (13, 15):
        jobs.append({"tag": f"W_d8_m{m}_b1.2", "stage": "W", "d": 8, "m": m,
                     "beta": b8, "omegas": [dual_shell(8, b8)],
                     "budget": 520.0})
    om8 = [F(z, 100) for z in CE_Z[8]]
    jobs.append({"tag": "W_d8_m25_ce", "stage": "W", "d": 8, "m": 25,
                 "beta": b8, "omegas": om8, "budget": 520.0})
    b23 = beta_rat(CE_TP[23] / (8 * math.pi))
    om23 = [F(z, 100) for z in CE_Z[23][:3]]
    jobs.append({"tag": "W_d23_m15", "stage": "W", "d": 23, "m": 15,
                 "beta": b23, "omegas": om23, "budget": 520.0})
    return jobs


def run_one(job, log=print):
    import sortie6_engine
    t0 = time.time()
    import os as _os
    res = sortie6_engine.solve_cert_exact(
        job["d"], job["beta"], job["m"],
        omegas=job["omegas"], kappa=2,
        warm_V=load_warm_V(job),
        max_rounds=int(_os.environ.get("ROUNDS", "8")),
        log=lambda *a: None,
        time_budget=job.get("budget", 480.0))
    dt = time.time() - t0
    rec = {"tag": job["tag"], "d": job["d"], "m": job["m"],
           "beta": str(job["beta"]), "n_omega": len(job["omegas"]),
           "ok": bool(res.get("ok")), "time": round(dt, 1),
           "engine": ENGINE_TAG}
    if res.get("ok"):
        sq = res["bound_square"]
        b6 = res["bound6"]
        rec.update({"bound6": b6, "bound_square": str(sq),
                    "V0": str(res["V0"]), "round": res["round"],
                    "arbiter": res["arbiter"], "attempts": res["attempts"]})
        pub = PUBLISHED.get(job["d"])
        if pub and b6:
            rec["ratio_over_published"] = round(float(b6) / pub, 4)
        if job["tag"] in SORTIE4_REF:
            ref = SORTIE4_REF[job["tag"]]
            rec["sortie4_reference"] = ref
            rec["vs_sortie4_pct"] = round(
                100 * (float(b6) - ref) / ref, 2)
        certf = os.path.join(CERT6, job["tag"] + ".json")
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
                "engine": ENGINE_TAG,
            }, fh, indent=1)
    else:
        rec["why"] = res.get("why", "")[:160]
    if job["tag"] in SORTIE4_WALL:
        rec["sortie4_wall"] = SORTIE4_WALL[job["tag"]]
    return rec


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float, default=1500.0,
                    help="wall-clock budget for this invocation (seconds)")
    ap.add_argument("--stage", default="ALL")
    ap.add_argument("--only", default=None)
    args = ap.parse_args()
    t0 = time.time()
    jobs = build_queue()
    done = set()
    if os.path.exists(LEDGER):
        for ln in open(LEDGER):
            try:
                done.add(json.loads(ln)["tag"])
            except Exception:
                pass
    logf = open(os.path.join(ROOT, "logs", "sortie6_run.log"), "a")
    def log(*a):
        s = " ".join(str(x) for x in a)
        print(s, flush=True)
        logf.write(s + "\n")
        logf.flush()
    for job in jobs:
        if args.stage != "ALL" and job["stage"] != args.stage:
            continue
        if args.only and job["tag"] != args.only:
            continue
        if job["tag"] in done:
            continue
        if time.time() - t0 > args.budget:
            log(f"[budget] stopping before {job['tag']}")
            break
        log(f"[{job['stage']}] {job['tag']} start "
            f"(d={job['d']}, m={job['m']}, budget={job['budget']}s)")
        rec = run_one(job, log=log)
        log(f"    -> ok={rec['ok']} " +
            (f"bound6={rec.get('bound6')}" if rec.get("ok")
             else f"why={rec.get('why','')[:90]}") +
            f" ({rec['time']}s)")
        with open(LEDGER, "a") as fh:
            fh.write(json.dumps(rec) + "\n")
    logf.close()


if __name__ == "__main__":
    main()
