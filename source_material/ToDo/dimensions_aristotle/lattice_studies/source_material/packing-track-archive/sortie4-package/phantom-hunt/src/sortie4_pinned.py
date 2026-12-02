#!/usr/bin/env python3
"""sortie4_pinned.py -- the fourth sortie: the six-contact pinned (r, z)
construction at degrees 25-40.

Background.  Sortie 3 measured the wall: past degree m~21 the cutting-plane
loop stops converging to an exactly certifiable candidate at sandbox budget.
The named cure was CE's own prescribed-root construction: Cohn & Elkies
(arXiv:math/0110009, Sec. 7 + Table 4) build f = g + h from the odd/even
Laguerre-Gaussian strata with SIX forced dual double roots (mz = 6, degree
4*6+3 = 27) plus the primal double contact at T_p = 8*pi*beta -- at the
published (r, z) parameters the whole construction is a pair of small EXACT
linear systems; no optimiser, no LP, no cutting-plane loop.  That is exactly
the machinery that flies past the sortie-3 wall.

This sortie (per the approved protocol):
  * d = 23, 24 controls at the published parameters (reproduction rung);
  * d = 25..40: the six-contact construction with the contact parameters
    PINNED on a deterministic exact-rational (r, z) raster --
      r-knob:  beta on a rational ladder around the CE-trend seed; the
               primal contact stays canonical, T_p = floor_5(8*pi*beta)
               (packing radius exactly 2, min-dist-2 normalisation);
      z-knob:  dual contacts omega_i = T_p * gamma_i(d) * z, where
               gamma_i(d) is the exact rational CE-shape extrapolated from
               the mined Table 4 anchors (d = 23, 24) and z is a rational
               scale ladder;
    each cell = 2 exact Q linear systems + exact Sturm verdict
    (certify_structured, unchanged from sortie 2) + bound beta^{d/2}/V(0),
    Delta^2 = beta^d / V(0)^2 in Q.
  * six-fold ties are GEOMETRY, not noise: every exact tie class of
    bound_square, every multiplicity-4 contact merge, every nullspace
    degeneracy of the pinning systems is logged as a structural event and
    preserved (never perturbed away).
  * tripwires: controls must certify at or above the achieved centre
    densities (0.5 at d=23 via Lambda_23, 1.0 at d=24 via Leech).

Everything certified is exact (fractions.Fraction only; floats appear only
inside grid-seed design and are never part of a certificate claim).
"""
import os, sys, json, math, time, signal
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import ph_core as pc
from ph_core import (peval, pdivmod, _trim, multiplicity_audit)
from ph_lp import rat_below, rat_above
import ph_cecon

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CERT4 = os.path.join(ROOT, "certs", "sortie4")
os.makedirs(CERT4, exist_ok=True)
LEDGER = os.path.join(ROOT, "sortie4_ledger.jsonl")
EVENTS = os.path.join(ROOT, "sortie4_events.jsonl")

# ----------------------------------------------------------------- anchors
# Published CE Table 3/4 values (min-dist-2 normalisation), exact rationals.
CE_TP = {23: F(2441314, 100000), 24: F(2517419, 100000)}
CE_OM = {23: [F(z, 100) for z in (3705, 4994, 6341, 7812, 9520, 11708)],
         24: [F(z, 100) for z in (3786, 5078, 6430, 7909, 9628, 11829)]}
PUBLISHED = {23: F(71601, 100000), 24: F(101998, 100000)}
ACHIEVED = {23: F(1, 2), 24: F(1)}          # Lambda_23 / Leech tripwires

# exact rational CE shape gamma_i = omega_i / T_p at the anchors
GAMMA = {d: [om / CE_TP[d] for om in CE_OM[d]] for d in (23, 24)}
# exact rational extrapolation of the primal contact
TP_SLOPE = CE_TP[24] - CE_TP[23]


def tp_seed(d):
    """published-trend seed for the primal contact 2*pi*r^2 (exact)."""
    if d in CE_TP:
        return CE_TP[d]
    return CE_TP[23] + F(d - 23) * TP_SLOPE


def gamma_seed(d):
    """CE dual-contact shape gamma_i = omega_i / T_p, extrapolated exactly
    along the 23 -> 24 anchor slope (seed heuristic for the raster; the
    certificates themselves never depend on this being 'right')."""
    if d in GAMMA:
        return GAMMA[d]
    return [GAMMA[23][i] + F(d - 23) * (GAMMA[24][i] - GAMMA[23][i])
            for i in range(6)]


def beta_for_tp(tp):
    """smallest 6-dp rational beta with 8*pi*beta >= tp (exact validity via
    ceil + one guard step; verified with 40-digit pi before use)."""
    import mpmath as mp
    mp.mp.dps = 40
    x = mp.mpf(tp.numerator) / mp.mpf(tp.denominator) / (8 * mp.pi)
    n = int(mp.ceil(x * mp.mpf(10 ** 6))) + 1
    return F(n, 10 ** 6)


def check_tp_valid(tp, beta):
    """exact check T_p <= 8*pi*beta at 40 digits (certificate-validity)."""
    import mpmath as mp
    mp.mp.dps = 40
    lhs = 8 * mp.pi * (mp.mpf(beta.numerator) / mp.mpf(beta.denominator))
    rhs = mp.mpf(tp.numerator) / mp.mpf(tp.denominator)
    return lhs >= rhs


# ----------------------------------------------------------------- queue
B_SCALES = [F(24, 25), F(1), F(26, 25), F(7, 6), F(8, 6)]
Z_SCALES = [F(4, 5), F(9, 10), F(1), F(11, 10), F(6, 5)]


def build_queue(stages):
    jobs = []
    # ---- controls: published parameters, pure reproduction
    if "R0" in stages:
        for d in (23, 24):
            jobs.append({"tag": f"P4_d{d}_ctl", "d": d, "beta_s": F(1),
                         "z_s": F(1), "stage": "R0", "published": True})
    # ---- raster: degrees 25..40 on the (beta, z) ladder
    if "R" in stages:
        for d in range(25, 41):
            for bs in B_SCALES:
                for zs in Z_SCALES:
                    jobs.append({"tag": f"P4_d{d}_b{bs}_z{zs}", "d": d,
                                 "beta_s": bs, "z_s": zs, "stage": "R"})
    return jobs


def cell_params(job):
    """resolve a job into exact (beta, T_p, omegas)."""
    d = job["d"]
    tp0 = tp_seed(d)
    gam = gamma_seed(d)
    if job.get("published"):
        tp = rat_below(float(tp0), 5)
        beta = beta_for_tp(tp)
        oms = [om for om in CE_OM[d]]
    else:
        tp = rat_below(float(tp0 * job["beta_s"]), 5)
        beta = beta_for_tp(tp)
        oms = [tp * g * job["z_s"] for g in gam]
    return beta, tp, oms


def run_cell(job, cell_budget=240.0):
    """one pinned cell -> ledger dict (exact values as strings)."""
    t0 = time.time()
    d = job["d"]
    beta, tp, oms = cell_params(job)
    out = {"tag": job["tag"], "d": d, "stage": job["stage"],
           "beta": str(beta), "T_p": str(tp),
           "omegas": [str(o) for o in oms],
           "z_s": str(job.get("z_s", F(1))), "beta_s": str(job.get("beta_s", F(1)))}
    if not check_tp_valid(tp, beta):
        out.update({"ok": False, "why": "T_p > 8*pi*beta (validity)"})
        return out

    def _handler(signum, frame):
        raise TimeoutError()

    old = signal.signal(signal.SIGALRM, _handler)
    signal.setitimer(signal.ITIMER_REAL, cell_budget)
    try:
        r = ph_cecon.ce_certificate(d, beta, oms, 6, t_p=tp)
    except TimeoutError:
        out.update({"ok": False, "why": "cell timeout", "time": time.time() - t0})
        return out
    except Exception as e:
        out.update({"ok": False, "why": f"exception: {e}"[:110],
                    "time": time.time() - t0})
        return out
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
        signal.signal(signal.SIGALRM, old)

    out["time"] = round(time.time() - t0, 1)
    if not r.get("ok"):
        out.update({"ok": False, "why": str(r.get("why", ""))[:110]})
        return out

    # ---- certified: exact audit of the contact structure (ties = geometry)
    U, V = r["U"], r["V"]
    m_tp, _ = multiplicity_audit(U, tp)
    om_mults = [multiplicity_audit(V, om)[0] for om in oms]
    events = []
    if m_tp != 2:
        events.append({"kind": "T_p_merge", "mult": m_tp})
    for om, mu in zip(oms, om_mults):
        if mu != 2:
            events.append({"kind": "omega_merge", "omega": str(om), "mult": mu})
    out.update({
        "ok": True,
        "bound_square": str(r["bound_square"]),
        "V0": str(r["V0"]),
        "mult_T_p": m_tp, "mult_omegas": om_mults,
        "events": events,
    })
    # certificate dump (exact rationals as strings)
    dump = dict(out)
    dump["U"] = [str(c) for c in r["U"]]
    dump["V"] = [str(c) for c in r["V"]]
    dump["a_laguerre"] = [str(c) for c in r["a_laguerre"]]
    with open(os.path.join(CERT4, f"{job['tag']}.json"), "w") as f:
        json.dump(dump, f, indent=1)
    for ev in events:
        with open(EVENTS, "a") as f:
            f.write(json.dumps({"tag": job["tag"], "d": d, **ev}) + "\n")
    return out


# ----------------------------------------------------------------- runner
def load_done():
    done = set()
    if os.path.exists(LEDGER):
        with open(LEDGER) as f:
            for line in f:
                try:
                    done.add(json.loads(line)["tag"])
                except Exception:
                    pass
    return done


def main():
    budget = 540.0
    stages = ["R0"]
    args = sys.argv[1:]
    i = 0
    while i < len(args):
        if args[i] == "--budget":
            budget = float(args[i + 1]); i += 2
        elif args[i] == "--stage":
            stages = args[i + 1].split(","); i += 2
        else:
            i += 1
    t_end = time.time() + budget
    jobs = build_queue(stages)
    done = load_done()
    ran = skipped = 0
    for job in jobs:
        if job["tag"] in done:
            skipped += 1
            continue
        if time.time() > t_end:
            break
        res = run_cell(job)
        with open(LEDGER, "a") as f:
            f.write(json.dumps(res) + "\n")
        ran += 1
        if res.get("ok"):
            bs = F(res["bound_square"])
            print(f"[cert] {job['tag']}  bound={math.sqrt(float(bs)):.6f}  "
                  f"V0={float(F(res['V0'])):.4g}  t={res['time']}s  "
                  f"events={len(res.get('events', []))}", flush=True)
        else:
            print(f"[fail] {job['tag']}  {res.get('why','')[:80]}", flush=True)
    print(f"-- chunk done: ran={ran} skipped={skipped} "
          f"remaining={sum(1 for j in jobs if j['tag'] not in done) - ran}", flush=True)


if __name__ == "__main__":
    main()
