#!/usr/bin/env python3
"""sortie4_pinned.py -- the pinned-contact (r,z) optimisation rung (stage P).

The consolidated edition's named next rung (study Section 7.4): Cohn-Elkies'
own construction optimises the positions of its forced double contacts -- the
packing-radius contact r (our T_p) and the dual contacts z (our omegas).
Sortie 3 flew fixed contact structures; this rung treats (r, z) as free
parameters, sweeps a bounded neighbourhood around each certified sortie-3
configuration, and hands every candidate to the unchanged exact-vertex +
Sturm arbiter.  Idempotent foreground chunks, as in sortie 3.

Usage: python3 sortie4_pinned.py [--budget 400] [--sweep d23|d1|d3|d4|ALL]
"""
import os, sys, json, math, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT4 = os.path.join(ROOT, "certs", "sortie4")
os.makedirs(CERT4, exist_ok=True)
LEDGER = os.path.join(ROOT, "sortie4_ledger.jsonl")

ACHIEVED = {1: 0.5, 2: 0.288675134, 3: 0.176776695, 4: 0.125, 8: 0.0625,
            23: 0.5, 24: 1.0}
PUBLISHED = {1: 0.5, 2: 0.28868, 3: 0.18616, 4: 0.13126, 8: 0.06251,
             23: 0.71601, 24: 1.01998}
# deepest sortie-3 certified bounds (the marks to beat)
S3_DEEPEST = {1: 0.539906, 2: 0.363743, 3: 0.271386, 4: 0.297433,
              8: 0.271338, 23: 28.515043}


def rat_up(x, dp=7):
    q = 10 ** dp
    return F(int(math.ceil(x * q)), q)


def rat_down(x, dp=7):
    q = 10 ** dp
    return F(int(math.floor(x * q)), q)


def rat(x, dp=7, up=True):
    return rat_up(x, dp) if up else rat_down(x, dp)


def cap_pin(b, frac=1.0, dp=5):
    """T_p pinned at frac x the 8*pi*beta cap, rounded DOWN (the structure
    requires T_p <= 8*pi*beta; ceil rounding falsely violates it)."""
    return rat_down(frac * 8 * math.pi * float(b), dp)


def load_done():
    done = set()
    if os.path.exists(LEDGER):
        for line in open(LEDGER):
            try:
                r = json.loads(line)
                done.add(r["tag"] if r.get("ok") else r["tag"] + ":failed")
            except Exception:
                pass
    return done


def run_one(d, m, beta, t_p, omegas, budget=90.0, nW=900):
    """Refined engine first, sortie-2 fallback -- exactly the sortie-3 order."""
    import ph_conic, ph_lp
    t0 = time.time()
    engine = "refined"
    try:
        r = ph_conic.solve_cert_refined(
            d, None, m, omegas=list(omegas), kappa=2, bits=40,
            n_fine=46, n_coarse=150, nW_uni=nW, beta=beta, t_p=t_p,
            max_rounds=10, max_escalate=5, time_budget=budget)
    except Exception as e:
        r = {"ok": False, "why": f"exception: {e}"}
    if not r.get("ok"):
        try:
            r2 = ph_lp.solve_cert(d, float(beta), m,
                                  omegas=[float(o) for o in omegas],
                                  kappa=2, max_rounds=8, max_escalate=3)
            if r2.get("ok"):
                r, engine = r2, "sortie2"
        except Exception as e:
            pass
    dt = time.time() - t0
    return r, engine, dt


def build_jobs(sweep):
    """(r,z)-pinned neighbourhoods around the certified sortie-3 configs."""
    jobs = []
    if sweep in ("d23", "ALL"):
        # certified anchor (H2_d23_w3_m13): beta=121421/125000,
        # T_p = 8*pi*beta, omegas = (37.05, 49.94, 63.41)
        om_base = [F(3705, 100), F(4994, 100), F(6341, 100)]
        for b_f in (0.85, 0.90, 0.95):
            b = rat(b_f, 7)
            for tp_f in (0.90, 0.93, 0.97):
                t_p = cap_pin(b, tp_f)
                for z_f in (1.3, 1.5):
                    om = [rat(float(o) * z_f, 6) for o in om_base]
                    tag = f"P2_d23_b{b_f}_tp{tp_f}_z{z_f}"
                    jobs.append(dict(tag=tag, d=23, m=13, beta=b, t_p=t_p,
                                     omegas=om, nW=1000))
    if sweep in ("d1", "ALL"):
        # sortie-3 anchor (R_d1_m11_b1.0): beta=1, om=pi/(2b), T_p=8*pi*b
        for m in (11, 13):
            for b_f in (0.92, 0.96, 1.0, 1.04):
                b = rat(b_f, 7)
                cap = rat(8 * math.pi * float(b), 5)
                for tp_f in (0.95, 1.0):
                    t_p = rat(tp_f * float(cap), 5)
                    for z_f in (0.85, 1.0, 1.15):
                        om = [rat(0.25 * 2 * math.pi * float(b) * z_f, 6)]
                        tag = f"P_d1_m{m}_b{b_f}_tp{tp_f}_z{z_f}"
                        jobs.append(dict(tag=tag, d=1, m=m, beta=b, t_p=t_p,
                                         omegas=om, nW=900))
    if sweep in ("d3", "ALL"):
        # sortie-3 anchors (R_d3_m11_b1.0 at c in {0.25, 0.4, 0.55} of 8pi);
        # T_p stays near the packing contact; c drives the dual contact only
        for m in (11,):
            for c in (0.25, 0.4, 0.55):
                for b_f in (0.9, 1.0, 1.1):
                    b = rat(b_f, 7)
                    cap = rat(8 * math.pi * float(b), 5)
                    for tp_f in (0.95, 1.0):
                        t_p = rat(tp_f * float(cap), 5)
                        for z_f in (1.0,):
                            om = [rat(c * 8 * math.pi * float(b) * z_f, 6)]
                            tag = f"P_d3_m{m}_c{c}_b{b_f}_tp{tp_f}"
                            jobs.append(dict(tag=tag, d=3, m=m, beta=b,
                                             t_p=t_p, omegas=om, nW=900))
    if sweep in ("d4", "ALL"):
        # sortie-3 anchors (R_d4_m11_b1.0 / R_d4_m11_b1.5): om = pi/b
        for m in (11, 13):
            for b_f in (0.9, 1.0, 1.2, 1.5):
                b = rat(b_f, 7)
                cap = rat(8 * math.pi * float(b), 5)
                for tp_f in (0.90, 0.95, 1.0):
                    t_p = rat(tp_f * float(cap), 5)
                    for z_f in (0.85, 1.0, 1.15):
                        om = [rat(0.5 * 2 * math.pi * float(b) * z_f, 6)]
                        tag = f"P_d4_m{m}_b{b_f}_tp{tp_f}_z{z_f}"
                        jobs.append(dict(tag=tag, d=4, m=m, beta=b, t_p=t_p,
                                         omegas=om, nW=900))
    return jobs


def main():
    args = sys.argv[1:]
    budget = 400.0
    sweep = "ALL"
    for i, a in enumerate(args):
        if a == "--budget":
            budget = float(args[i + 1])
        if a == "--sweep":
            sweep = args[i + 1]
    done = load_done()
    jobs = [j for j in build_jobs(sweep)
            if j["tag"] not in done and j["tag"] + ":failed" not in done]
    print(f"[pinned] sweep={sweep} budget={budget}s pending={len(jobs)}",
          flush=True)
    t0 = time.time()
    for j in jobs:
        if time.time() - t0 > budget:
            print(f"[pinned] budget exhausted after {time.time()-t0:.0f}s",
                  flush=True)
            break
        r, engine, dt = run_one(j["d"], j["m"], j["beta"], j["t_p"],
                                j["omegas"], nW=j["nW"])
        ok = bool(r.get("ok"))
        rec = dict(tag=j["tag"], stage="P", d=j["d"], m=j["m"],
                   beta=str(j["beta"]), T_p=str(j["t_p"]),
                   nomega=len(j["omegas"]), engine=engine, ok=ok,
                   time=round(dt, 1))
        if ok:
            v = float(r["bound"])
            rec.update(bound=v, V0=str(r["V0"]), T_p_cert=str(r["T_p"]),
                       bound_square=str(r["bound_square"]),
                       a_laguerre=[str(c) for c in r["a_laguerre"]],
                       refined=bool(r.get("refined")))
            trip = "OK" if v >= ACHIEVED[j["d"]] * (1 - 1e-9) else "VIOLATED"
            rec["tripwire"] = trip
            print(f"  CERT {j['tag']}: bound={v:.6f} "
                  f"[{engine}] tripwire {trip} ({dt:.1f}s)", flush=True)
            if trip == "OK":
                with open(os.path.join(CERT4, j["tag"] + ".json"), "w") as f:
                    json.dump(rec, f, indent=1)
            mark = j["tag"] if trip == "OK" else j["tag"] + ":quarantined"
            rec["quarantined"] = trip == "VIOLATED"
        else:
            rec["why"] = str(r.get("why", ""))[:120]
            print(f"  fail {j['tag']}: {rec['why'][:80]} ({dt:.1f}s)",
                  flush=True)
        with open(LEDGER, "a") as f:
            f.write(json.dumps(rec) + "\n")
    print(f"[pinned] chunk complete: {time.time()-t0:.0f}s wall", flush=True)


if __name__ == "__main__":
    main()
