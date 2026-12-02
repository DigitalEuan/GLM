#!/usr/bin/env python3
"""sortie5_sixcontact.py -- the six-contact pinned construction, degrees 25-40.

The named rung (consolidated edition, sortie-4 verdict): CE's published
d=23 centre-density bound 0.71601 rides on SIX prescribed dual contacts
    z = (37.05, 49.94, 63.41, 78.12, 95.20, 117.08)     (CE 2003, Table 4)
plus the pinned packing contact T_p = 8*pi*beta ~= 24.41314.  Sortie 3
could not fly the structure: at m <= 21 it is overdetermined or infeasible
at the published pins, and past m ~ 21 the sandbox budget blocked every
row.  This sortie flies the full six-contact structure at degrees 25-40
(odd, per the parity law; m=28 flies as the even control) on the S5 engine
(ph_s5): Bareiss fraction-free exact linear algebra (W1), pair-bracketed
cuts + omega-gap W-grid seeds (W2), and the tie audit -- six-fold ties are
RECORDED as geometric structure signals, never cut away (W3).

Targets on the ledger:
  published CE d=23 centre-density LP bound ....... 0.71601
  pipeline smoke mark (m=9, no contacts) .......... 28.515043
  the phantom packing's claimed density ........... 0.50635
  Lambda_23 achieved centre density (tripwire) .... 0.5

Usage:
  python3 sortie5_sixcontact.py --selftest
  python3 sortie5_sixcontact.py --phase anchor  --budget 320
  python3 sortie5_sixcontact.py --phase sweep   --budget 320 [--m 25,27]
  python3 sortie5_sixcontact.py --phase parity  --budget 320
"""
import os, sys, json, math, time
from fractions import Fraction as F
from multiprocessing import Pool

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT5 = os.path.join(ROOT, "certs", "sortie5")
os.makedirs(CERT5, exist_ok=True)
LEDGER5 = os.path.join(ROOT, "sortie5_ledger.jsonl")

ANCHOR_B = F(121421, 125000)          # certified sortie-3/4 d=23 anchor beta
CE_Z6 = (3705, 4994, 6341, 7812, 9520, 11708)   # CE 2003 Table 4 (x 100)
PUBLISHED23 = 0.71601
SMOKE23 = 28.515043
PHANTOM23 = 0.50635
ACHIEVED23 = 0.5


def rat_down(x, dp=7):
    q = 10 ** dp
    return F(int(math.floor(x * q)), q)


def tp_down(beta, dp=5):
    return rat_down(8 * math.pi * float(beta), dp)


def omega_list(zf=1.0, dp=4):
    # CE_Z6 entries are the published contacts x100 (37.05 -> 3705)
    return [rat_down(F(z, 100) * zf, dp) for z in CE_Z6]


def load_done():
    done = set()
    if os.path.exists(LEDGER5):
        for line in open(LEDGER5):
            try:
                r = json.loads(line)
                done.add(r["tag"] if r.get("ok") else r["tag"] + ":failed")
            except Exception:
                pass
    return done


def run_one(job):
    import ph_s5, ph_conic, ph_lp
    kap = job.get("kappa", 2)
    t0 = time.time()
    try:
        r = ph_s5.solve_cert_six(
            23, job["m"], job["beta"], job["t_p"], omegas=job["omegas"],
            kappa=kap, bits=40, n_fine=job.get("n_fine", 46),
            n_coarse=job.get("n_coarse", 150),
            nW_uni=job.get("nW_uni", 1100),
            max_rounds=job.get("max_rounds", 8), max_escalate=4,
            time_budget=job.get("budget", 240.0),
            even_sector=bool(job.get("even", False)))
        engine = "S5k0" if kap == 0 else "S5"
    except Exception as e:
        r = {"ok": False, "why": f"S5 exception: {e}"}
        engine = "S5k0" if kap == 0 else "S5"
    if not r.get("ok") and kap == 2:
        try:
            r2 = ph_conic.solve_cert_refined(
                23, None, job["m"], omegas=list(job["omegas"]), kappa=2,
                bits=40, n_fine=job.get("n_fine", 46),
                n_coarse=job.get("n_coarse", 150),
                nW_uni=job.get("nW_uni", 1100), beta=job["beta"],
                t_p=job["t_p"], max_rounds=8, max_escalate=4,
                time_budget=job.get("budget", 240.0))
            if r2.get("ok"):
                r, engine = r2, "refined"
        except Exception as e:
            pass
    if not r.get("ok") and kap == 2:
        try:
            r2 = ph_lp.solve_cert(23, float(job["beta"]), job["m"],
                                  omegas=[float(o) for o in job["omegas"]],
                                  kappa=2, max_rounds=8, max_escalate=3,
                                  t_p=float(job["t_p"]),
                                  nW_uni=job.get("nW_uni", 1100))
            if r2.get("ok"):
                r, engine = r2, "sortie2"
        except Exception as e:
            pass
    dt = time.time() - t0
    rec = {"tag": job["tag"], "stage": "S5", "d": 23, "m": job["m"],
           "beta": str(job["beta"]), "T_p": str(job["t_p"]),
           "nomega": len(job["omegas"]), "kappa": kap,
           "engine": engine, "ok": bool(r.get("ok")),
           "time": round(dt, 1)}
    if r.get("ok"):
        v = float(r["bound"])
        rec.update(bound=v, V0=str(r["V0"]), T_p_cert=str(r["T_p"]),
                   bound_square=str(r["bound_square"]),
                   a_laguerre=[str(c) for c in r["a_laguerre"]],
                   refined=bool(r.get("refined")))
        trip = "OK" if v >= ACHIEVED23 * (1 - 1e-9) else "VIOLATED"
        rec["tripwire"] = trip
        rec["vs_published"] = round(v / PUBLISHED23, 4)
        rec["vs_smoke"] = round(v / SMOKE23, 4)
        rec["phantom"] = ("DEAD" if v < PHANTOM23 else "SURVIVES")
        for k in ("tie_signal", "g_tie"):
            if k in r:
                rec[k] = r[k]
        if "tie_omegas" in r:
            rec["tie_omegas"] = r["tie_omegas"]
        if r.get("emerged") is not None:
            rec["emerged"] = r["emerged"]
        print(f"  CERT {job['tag']}: bound={v:.6f} [{engine}] "
              f"pub x{v/PUBLISHED23:.3f} smoke x{v/SMOKE23:.4f} "
              f"tie={r.get('tie_signal','-')} ({dt:.0f}s)", flush=True)
        if trip == "OK":
            with open(os.path.join(CERT5, job["tag"] + ".json"), "w") as f:
                json.dump(rec, f, indent=1)
        else:
            rec["quarantined"] = True
    else:
        rec["why"] = str(r.get("why", ""))[:140]
        for k in ("tie_signal", "g_tie"):
            if k in r:
                rec[k] = r[k]
        if r.get("emerged") is not None:
            rec["emerged"] = r["emerged"]
        em = r.get("emerged") or []
        print(f"  fail {job['tag']}: {rec['why'][:80]} ({dt:.0f}s) "
              f"emerged={len(em)}{['%.2f' % e['mid'] for e in em]}" if em else
              f"  fail {job['tag']}: {rec['why'][:90]} ({dt:.0f}s)",
              flush=True)
    with open(LEDGER5, "a") as f:
        f.write(json.dumps(rec) + "\n")
    return rec


def build_jobs(phase, mlist, job_budget, kwargs=0):
    jobs = []
    if phase == "anchor":
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_anchor", m=m, beta=ANCHOR_B,
                             t_p=tp_down(ANCHOR_B), omegas=omega_list(1.0),
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "sweep":
        for m in mlist:
            b = ANCHOR_B
            arms = []
            for bf in (0.97, 1.03):
                bb = rat_down(float(b) * bf, 7)
                arms.append((f"b{bf}", bb, tp_down(bb), omega_list(1.0)))
            tp0 = tp_down(b)
            arms.append(("tp097", b,
                         rat_down(float(tp0) * 0.97, 5), omega_list(1.0)))
            for zf in (0.97, 1.03):
                arms.append((f"z{zf}", b, tp0, omega_list(zf)))
            for name, bb, tpp, om in arms:
                jobs.append(dict(tag=f"S5_m{m}_{name}", m=m, beta=bb,
                                 t_p=tpp, omegas=om,
                                 nW_uni=1300 if m >= 35 else 1100,
                                 n_fine=60 if m >= 35 else 46,
                                 budget=job_budget))
    elif phase == "scout":
        # unpinned: let the optimiser place its own dual contacts
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_scout", m=m, beta=ANCHOR_B,
                             t_p=tp_down(ANCHOR_B), omegas=[],
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "emerge":
        # pin the contacts the scout rows asked for (rationalised 3 dp)
        scouts = {}
        if os.path.exists(LEDGER5):
            for line in open(LEDGER5):
                try:
                    r = json.loads(line)
                except Exception:
                    continue
                if r.get("tag", "").endswith("_scout") and r.get("emerged"):
                    scouts[r["m"]] = r["emerged"]
        for m in mlist:
            em = scouts.get(m)
            if not em:
                print(f"[S5] emerge: no scout contacts for m={m}; skipped",
                      flush=True)
                continue
            om = [rat_down(e["mid"], 3) for e in em]
            jobs.append(dict(tag=f"S5_m{m}_emg", m=m, beta=ANCHOR_B,
                             t_p=tp_down(ANCHOR_B), omegas=om,
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "seven":
        # CE 2003's actual d=23 construction, verbatim protocol: the
        # self-dual width beta = 1, the packing contact rationalised at
        # 2*pi*r^2 = 24.41314 (r < 2 -- the bound is r-independent), and
        # SEVEN exact-rational dual double zeros: the isodual r-contact
        # (same position, beta = 1) plus the six 2*pi*z_i^2 of Table 4.
        # kappa = 0: the primal side is the inequality U <= 0 beyond T_p
        # (no structural root -- the structural double root EXCLUDES CE's
        # polynomial, which is why the six-contact rows were infeasible).
        b1 = F(1)
        tp_ce = F(2441314, 100000)
        om7 = [tp_ce] + [F(z, 100) for z in CE_Z6]
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_seven", m=m, beta=b1,
                             t_p=tp_ce, omegas=list(om7), kappa=0,
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "sevenE":
        # the seven-contact construction INSIDE CE's even (Fourier-self-
        # dual) sector: a_j(U) = 0 for odd j.  nk = (m-1)/2 - 15, so the
        # entry degree is m = 33 (nk = 1).
        b1 = F(1)
        tp_ce = F(2441314, 100000)
        om7 = [tp_ce] + [F(z, 100) for z in CE_Z6]
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_sevenE", m=m, beta=b1,
                             t_p=tp_ce, omegas=list(om7), kappa=0,
                             even=True,
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "shells":
        # the certified six-contact-adjacent core (sortie-5 bisection
        # verdict): beta = 1 (CE's self-dual width), t_start = 24.41313
        # (<= 2*pi*4), kappa = 0 (free primal inequality), and the first k
        # Lambda_23* shell contacts of CE 2003 Table 4 verbatim.  k = 4 is
        # the deepest pass-1-feasible count at the 2-dp shell values.
        b1 = F(1)
        ts = F(2441313, 100000)
        k = int(kwargs)
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_sh{k}", m=m, beta=b1,
                             t_p=ts, omegas=[F(z, 100) for z in CE_Z6[:k]],
                             kappa=0,
                             nW_uni=1300 if m >= 35 else 1100,
                             n_fine=60 if m >= 35 else 46,
                             budget=job_budget))
    elif phase == "parity":
        # even degrees must NOT certify (parity law) -- flown on the
        # seven-contact structure at the CE protocol
        b1 = F(1)
        tp_ce = F(2441314, 100000)
        om7 = [tp_ce] + [F(z, 100) for z in CE_Z6]
        for m in mlist:
            jobs.append(dict(tag=f"S5_m{m}_parity", m=m, beta=b1,
                             t_p=tp_ce, omegas=list(om7), kappa=0,
                             nW_uni=1100, n_fine=46, budget=job_budget))
    return jobs


# ------------------------------------------------------------------ selftest

def selftest():
    import ph_s5, ph_lp, ph_conic, ph_core as pc
    from ph_lp import StructuredCert
    ok_all = True

    def check(name, cond):
        nonlocal ok_all
        print(f"  [{'PASS' if cond else 'FAIL'}] {name}")
        ok_all = ok_all and cond

    # 1. fast condition rows == original, exactly
    for (m, oms) in ((9, (F(3705, 100),)), (11, (F(3705, 100), F(4994, 100)))):
        cert = StructuredCert(23, ANCHOR_B, tp_down(ANCHOR_B), m, oms, kappa=2)
        r_orig = cert.condition_rows()
        r_fast = ph_s5.condition_rows_fast(cert)
        same = (len(r_orig[0]) == len(r_fast[0])
                and len(r_orig[1]) == len(r_fast[1]))
        if same:
            for (ro, bo), (rf, bf) in zip(r_orig[0], r_fast[0]):
                if ro != rf or bo != bf:
                    same = False
                    break
            for ro, rf in zip(r_orig[1], r_fast[1]):
                if ro != rf:
                    same = False
                    break
        check(f"condition_rows_fast == original (m={m}, "
              f"{len(oms)} omega)", same)

    # 2. bareiss_affine_basis semantics vs solve_affine_basis
    cert = StructuredCert(23, ANCHOR_B, tp_down(ANCHOR_B), 11,
                          (F(3705, 100),), kappa=2)
    rows, rhs = cert.condition_rows()[0], [b for _, b in cert.condition_rows()[0]]
    gp1, bs1 = ph_lp.solve_affine_basis([r for r, _ in rows],
                                        [b for _, b in rows], 10)
    gp2, bs2 = ph_s5.bareiss_affine_basis([r for r, _ in rows],
                                          [b for _, b in rows], 10)
    def sat(gp, bs):
        ok = all(sum(c * g for c, g in zip(r, gp)) == b for r, b in rows)
        ok = ok and all(sum(c * g for c, g in zip(r, v)) == 0
                        for v in bs for r, _ in rows)
        return ok and len(bs) == len(bs1)
    check(f"bareiss_affine_basis satisfies the system "
          f"(dim {len(bs1)} vs {len(bs2)})", sat(gp2, bs2) and len(bs2) == len(bs1))

    # 3. bareiss_active_vertex == exact_active_vertex on a consistent system
    import random
    random.seed(11)
    nk = 6
    c_star = [F(random.randint(-50, 50), 7) for _ in range(nk)]
    B = [[F(random.randint(-30, 30), 3) for _ in range(nk)] for _ in range(nk + 3)]
    ys = [sum(B[i][k] * c_star[k] for k in range(nk)) for i in range(nk + 3)]
    c1, u1 = ph_conic.exact_active_vertex(B, ys, nk)
    c2, u2 = ph_s5.bareiss_active_vertex(B, ys, nk)
    check("bareiss_active_vertex == exact_active_vertex",
          c1 is not None and c2 == c1)

    # 4. end-to-end: the certified sortie-4 d=1 row must re-certify
    ref = os.path.join(ROOT, "certs", "sortie4",
                       "P_d1_m11_b1.0_tp1.0_z1.0.json")
    ref_bound, ref_tp = None, F(12566371, 500000)
    if os.path.exists(ref):
        rj = json.load(open(ref))
        ref_bound = float(rj["bound"])
        ref_tp = F(rj["T_p_cert"] if "T_p_cert" in rj else rj["T_p"])
    r = ph_s5.solve_cert_six(1, 11, F(1), ref_tp,
                             omegas=[F(1570796, 1000000)], kappa=2,
                             bits=40, time_budget=90.0)
    if r.get("ok"):
        v = float(r["bound"])
        trip = v >= 0.5 * (1 - 1e-9)
        msg = f"end-to-end d=1 m=11: bound {v:.6f}"
        if ref_bound:
            msg += f" (sortie-4 ref {ref_bound:.6f})"
            check(msg + " within 2% of ref",
                  trip and v <= ref_bound * 1.02 + 1e-9)
        else:
            check(msg + " tripwire OK", trip)
    else:
        check(f"end-to-end d=1 m=11 FAILED: {r.get('why','')[:70]}", False)
    print("SELFTEST", "PASS" if ok_all else "FAIL")
    return ok_all


# --------------------------------------------------------------------- main

def main():
    args = sys.argv[1:]
    if "--selftest" in args:
        sys.exit(0 if selftest() else 1)
    phase, budget, job_budget = "anchor", 320.0, 240.0
    mlist, kwargs, retry = None, 4, False
    max_rounds = 8
    for i, a in enumerate(args):
        if a == "--phase":
            phase = args[i + 1]
        if a == "--budget":
            budget = float(args[i + 1])
        if a == "--job-budget":
            job_budget = float(args[i + 1])
        if a == "--m":
            mlist = [int(x) for x in args[i + 1].split(",")]
        if a == "--k":
            kwargs = int(args[i + 1])
        if a == "--retry":
            retry = True
        if a == "--max-rounds":
            max_rounds = int(args[i + 1])
    if mlist is None:
        mlist = {"anchor": [21, 25, 27, 29, 31, 33, 35, 37, 39],
                 "scout": [25, 27, 29, 31, 33, 35, 37, 39],
                 "emerge": [25, 27, 29, 31, 33, 35, 37, 39],
                 "seven": [21, 23, 25, 27, 29, 31, 33, 35, 37, 39],
                 "sevenE": [33, 35, 37, 39],
                 "shells": [25, 27, 29, 31, 33, 35, 37, 39],
                 "sweep": [25, 27],
                 "parity": [28]}[phase]
    done = load_done()
    if retry:
        done = {t for t in done if not t.endswith(":failed")}
    jobs = [j for j in build_jobs(phase, mlist, job_budget, kwargs)
            if j["tag"] not in done and j["tag"] + ":failed" not in done]
    for j in jobs:
        j["max_rounds"] = max_rounds
    print(f"[S5] phase={phase} m={mlist} driver_budget={budget}s "
          f"job_budget={job_budget}s pending={len(jobs)}", flush=True)
    t0 = time.time()
    if jobs:
        with Pool(2) as pool:
            results = []
            it = iter(jobs)
            for _ in range(2):
                try:
                    results.append(pool.apply_async(run_one, (next(it),)))
                except StopIteration:
                    break
            while True:
                time.sleep(3)
                progressed = False
                for i, r in enumerate(results):
                    if r is not None and r.ready():
                        results[i] = None
                        progressed = True
                        if time.time() - t0 <= budget:
                            try:
                                results.append(pool.apply_async(
                                    run_one, (next(it),)))
                            except StopIteration:
                                pass
                if all(r is None for r in results):
                    break
            pool.close()
            pool.join()
    print(f"[S5] chunk complete: {time.time()-t0:.0f}s wall", flush=True)


if __name__ == "__main__":
    main()
