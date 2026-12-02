#!/usr/bin/env python3
"""sortie3_queue.py -- budgeted chunk runner for the sortie-3 job queue.

The sandbox reaps background processes between tool calls, so the sortie
runs as foreground chunks: each invocation pulls the next un-done jobs from
the queue and processes them until the wall-clock budget is exhausted,
appending every finished result to sortie3_ledger.jsonl.  Idempotent:
finished tags are skipped on re-run.

Usage: python3 sortie3_queue.py [--budget 540] [--stage R|F|ALL]
"""
import os, sys, json, math, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT3 = os.path.join(ROOT, "certs", "sortie3")
os.makedirs(CERT3, exist_ok=True)
LEDGER = os.path.join(ROOT, "sortie3_ledger.jsonl")

VOL_B = {d: math.pi ** (d / 2) / math.gamma(d / 2 + 1) for d in (1, 2, 3, 4, 8, 23, 24)}
CE = {2: dict(tp=7.25520, mz=5), 3: dict(tp=8.19385, mz=5),
      4: dict(tp=9.10543, mz=5), 8: dict(tp=12.56674, mz=6),
      23: dict(tp=24.41314, mz=6), 24: dict(tp=25.17419, mz=6)}
CE_Z = {2: (2177, 2902, 5079, 6534, 9019), 3: (2200, 3163, 4910, 6180, 8001),
        4: (2246, 3349, 4869, 6203, 7973), 8: (2514, 3774, 5050, 6408, 7903, 9937),
        23: (3705, 4994, 6341, 7812, 9520, 11708),
        24: (3786, 5078, 6430, 7909, 9628, 11829)}
PUBLISHED = {1: 0.5, 2: 0.28868, 3: 0.18616, 4: 0.13126, 8: 0.06251,
             23: 0.71601, 24: 1.01998}
ACHIEVED = {1: 0.5, 2: 0.288675, 3: 0.176777, 4: 0.125, 8: 0.0625,
            23: 0.5, 24: 1.0}


def beta_rat(x, dp=7):
    return F(int(math.ceil(x * 10 ** dp)), 10 ** dp)


def dual_shell(d, beta):
    lam2 = {1: F(1, 4), 2: F(1, 3), 3: F(3, 8), 4: F(1, 2), 8: F(1), 24: F(4)}
    if d not in lam2:
        return None
    return F(int(math.ceil(float(lam2[d]) * 2 * math.pi * 1e7)), 10 ** 7) / beta


def build_queue():
    jobs = []
    import math as _m
    def om_sh(d, beta, kind, c=None):
        # sortie-2 omega conventions (omega_for): d1: pi b/2, d2: 2pi b/3,
        # d4: pi b, d8: 2pi b; d3: c*8pi fractions of the packing shell
        if kind == "shell":
            f = {1: 0.25, 2: 1/3, 4: 0.5, 8: 1.0}[d]
            return F(int(_m.ceil(f * 2 * _m.pi * 1e7)), 10**7) / beta
        return F(int(_m.ceil(c * 8 * _m.pi * 100)), 100)

    # ---- Stage R': the proven sortie-2 configs through the refined engine
    ladders = {
        1: [(1.0, "shell", None, (9, 11, 13, 15, 17, 19, 21))],
        2: [(1.0, "shell", None, (9, 11, 13, 15, 17, 19, 21))],
        3: [(1.0, "c", 0.25, (11, 15, 19)), (1.0, "c", 0.4, (11, 15, 19)),
            (1.0, "c", 0.55, (11, 15, 19))],
        4: [(1.0, "shell", None, (9, 11, 13, 15, 17, 19, 21)),
            (1.5, "shell", None, (11, 15))],
        8: [(0.85, "shell", None, (9, 11, 13, 15, 17)),
            (1.0, "shell", None, (11, 13, 15)),
            (1.2, "shell", None, (11, 13))],
    }
    for d, lads in ladders.items():
        for (beta_f, kind, c, ms) in lads:
            b = beta_rat(beta_f, 7)
            for m in ms:
                om = [om_sh(d, b, kind, c)]
                jobs.append({"tag": f"R_d{d}_m{m}_b{beta_f}", "stage": "R",
                             "d": d, "m": m, "beta": b, "omegas": om,
                             "nW_uni": 900, "time_budget": 90.0})
    # d=23 hunt ladder (cfg B: the published CE contacts; cfg C: none)
    b23 = beta_rat(CE[23]["tp"] / (8 * _m.pi), 7)
    for m in (13, 17, 21):
        jobs.append({"tag": f"H_d23_B_m{m}", "stage": "H", "d": 23, "m": m,
                     "beta": b23, "omegas": [F(z, 100) for z in CE_Z[23]],
                     "nW_uni": 1000, "time_budget": 90.0})
        jobs.append({"tag": f"H_d23_C_m{m}", "stage": "H", "d": 23, "m": m,
                     "beta": b23, "omegas": [], "nW_uni": 1000,
                     "time_budget": 90.0})
    # parity-law boundary exhibits (even degrees must fail)
    for (d, m, tag) in ((23, 28, "PAR_d23_m28"), (4, 26, "PAR_d4_m26"),
                        (2, 22, "PAR_d2_m22")):
        b = beta_rat(1.0 if d in (2, 4) else CE[23]["tp"] / (8 * _m.pi), 7)
        om = [om_sh(d, b, "shell")] if d in (2, 4) else \
            [F(z, 100) for z in CE_Z[23]]
        jobs.append({"tag": tag, "stage": "PAR", "d": d, "m": m, "beta": b,
                     "omegas": om, "nW_uni": 800, "time_budget": 60.0})
    # ---- second wave: dual-engine min, deeper ladders, d=23 hunt ----
    for (d, beta_f, m) in ((8, 0.85, 11), (8, 0.85, 13), (8, 1.2, 13),
                           (2, 1.0, 15), (2, 1.0, 17), (2, 1.0, 19),
                           (4, 1.0, 13), (4, 1.0, 15), (1, 1.0, 21)):
        b = beta_rat(beta_f, 7)
        f = {1: 0.25, 2: 1/3, 4: 0.5, 8: 1.0}[d]
        om = [F(int(math.ceil(f * 2 * math.pi * 1e7)), 10**7) / b]
        jobs.append({"tag": f"W2_d{d}_m{m}_b{beta_f}", "stage": "F",
                     "d": d, "m": m, "beta": b, "omegas": om,
                     "nW_uni": 900, "time_budget": 90.0})
    for (c, m) in ((0.25, 13), (0.4, 13), (0.55, 15), (0.4, 15)):
        b = beta_rat(1.0, 7)
        om = [F(int(math.ceil(c * 8 * math.pi * 100)), 100)]
        jobs.append({"tag": f"W2_d3_c{c}_m{m}", "stage": "F",
                     "d": 3, "m": m, "beta": b, "omegas": om,
                     "nW_uni": 900, "time_budget": 90.0})
    # d=23 hunt: partial CE contact sets (full 6-contact structure needs
    # m >= 15 even to be determinate; the pair (37.05, 49.94) is determinate
    # from m = 9) + omega-free with deeper cut budgets
    b23 = beta_rat(CE[23]["tp"] / (8 * math.pi), 7)
    for m in (13, 15, 17, 19):
        for zs in ((3705, 4994), (3705, 4994, 6341)):
            om = [F(z, 100) for z in zs]
            jobs.append({"tag": f"H2_d23_w{len(zs)}_m{m}", "stage": "H",
                         "d": 23, "m": m, "beta": b23, "omegas": om,
                         "nW_uni": 1000, "time_budget": 90.0})
    return jobs


def run_one(job):
    import ph_conic, ph_lp
    t0 = time.time()
    omegas = job.get("omegas", ())
    engine = "refined"
    try:
        r = ph_conic.solve_cert_refined(
            job["d"], None, job["m"], omegas=omegas, kappa=2, bits=40,
            n_fine=job.get("n_fine", 46), n_coarse=job.get("n_coarse", 150),
            nW_uni=job.get("nW_uni", 900), beta=job["beta"],
            max_rounds=9, max_escalate=5,
            time_budget=job.get("time_budget", 100.0))
    except Exception as e:
        r = {"ok": False, "why": f"exception: {e}"}
    r_ref = r if r.get("ok") else None
    try:
        r2 = ph_lp.solve_cert(job["d"], float(job["beta"]), job["m"],
                              omegas=[float(o) for o in omegas], kappa=2,
                              max_rounds=8, max_escalate=3)
    except Exception as e:
        r2 = {"ok": False, "why": f"exception: {e}"}
    if r_ref is None:
        r, engine = r2, "sortie2"
    elif r2.get("ok") and float(r2["bound"]) < float(r_ref["bound"]):
        r, engine = r2, "sortie2"
    else:
        r, engine = r_ref, "refined" 
    dt = time.time() - t0
    out = {"tag": job["tag"], "stage": job["stage"], "d": job["d"],
           "m": job["m"], "beta": str(job["beta"]),
           "nomega": len(job.get("omegas", ())), "engine": engine,
           "ok": bool(r.get("ok")), "time": round(dt, 1)}
    if r.get("ok"):
        v = float(r["bound"])
        out["bound"] = v
        out["V0"] = str(r["V0"])
        out["T_p"] = str(r["T_p"])
        out["bound_square"] = str(r["bound_square"])
        out["U_laguerre"] = [str(c) for c in r["a_laguerre"]]
        out["V_monomial"] = [str(c) for c in r["V"]]
        out["refined"] = r.get("refined")
        out["tripwire"] = "OK" if v >= ACHIEVED[job["d"]] * (1 - 1e-9) else "VIOLATED"
        if out["tripwire"] == "OK":
            with open(os.path.join(CERT3, f"{job['tag']}.json"), "w") as f:
                json.dump(out, f, indent=1)
    else:
        out["why"] = str(r.get("why", ""))[:90]
    return out


def main():
    budget = 540.0
    stage = "ALL"
    args = sys.argv[1:]
    for i, a in enumerate(args):
        if a == "--budget":
            budget = float(args[i + 1])
        if a == "--stage":
            stage = args[i + 1]
    done = set()
    if os.path.exists(LEDGER):
        with open(LEDGER) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["tag"])
                except Exception:
                    pass
    queue = [j for j in build_queue()
             if j["tag"] not in done and (stage == "ALL" or j["stage"] == stage)]
    print(f"queue: {len(queue)} jobs remaining (of {len(build_queue())}); "
          f"budget {budget:.0f}s", flush=True)
    t0 = time.time()
    n_ok = 0
    with open(LEDGER, "a") as lf:
        for k, job in enumerate(queue):
            if time.time() - t0 > budget:
                print(f"budget exhausted after {k} jobs this chunk", flush=True)
                break
            r = run_one(job)
            lf.write(json.dumps(r) + "\n")
            lf.flush()
            if r["ok"]:
                n_ok += 1
                print(f"  [{k+1}] {r['tag']}: CERTIFIED {r['bound']:.6f} "
                      f"[{r['engine']}{'+vtx' if r.get('refined') else ''}] "
                      f"({r['time']}s) tripwire {r['tripwire']}", flush=True)
            else:
                print(f"  [{k+1}] {r['tag']}: no cert ({r.get('why','')[:56]}) "
                      f"({r['time']}s)", flush=True)
    print(f"chunk done: +{n_ok} certified", flush=True)


if __name__ == "__main__":
    main()
