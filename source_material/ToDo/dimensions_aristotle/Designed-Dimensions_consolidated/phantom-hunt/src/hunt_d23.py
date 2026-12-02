#!/usr/bin/env python3
"""hunt_d23.py -- the d=23 protocol gate (study sec7-attacks, second sortie).

Protocol: any new bound optimisation in dimension 23 is admissible ONLY after
the certificate-reproduction sequence has passed its gates:
  (1) a published-valid Cohn-Elkies bound reproduced end-to-end (Gate B),
  (2) Fourier identities verified symbolically, basis element by basis
      element (Gate A),
  (3) exact sign certificates admitting even-multiplicity roots (Gate D),
  with the per-lattice Poisson checks closed (Gate C).
When the gates pass, this rung may fly the SMOKE certificate only (a single
low-degree structured LP, no optimisation sweep); the full phantom hunt with
arbitrary-precision conic solving (SDPA-GMP class) remains the next rung.
"""
import os, sys, json

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def gates_pass(gate_file):
    try:
        with open(gate_file) as f:
            g = json.load(f)
        return g.get("gateA") and g.get("gateB") and g.get("gateC") and g.get("gateD"), g
    except Exception:
        return False, {}


def main(gate_file, log=print):
    ok, g = gates_pass(gate_file)
    log("=" * 78)
    log("THE d = 23 PROTOCOL GATE")
    log("=" * 78)
    if not ok:
        log("  VERDICT: LOCKED.  The reproduction sequence has not passed;")
        log("  no d = 23 optimisation is admissible under the second-sortie")
        log("  protocol.  The phantom's 1.27% keeps guard over dimension 23.")
        for k in ("gateA", "gateB", "gateC", "gateD"):
            log(f"    {k}: {'PASS' if g.get(k) else 'not-passed/missing'}")
        return False
    log("  VERDICT: UNLOCKED.  All reproduction gates passed:")
    for k, v in g.items():
        if k.startswith("gate") and k != "gateE":
            log(f"    {k}: {'PASS' if v else 'FAIL'}")
    log("  Per protocol, this rung flies the SMOKE certificate only")
    log("  (one structured low-degree LP, no optimisation sweep); the full")
    log("  hunt (SDPA-GMP class / exact rational SOS) is the next rung.")
    log("")
    import ph_lp
    r = ph_lp.solve_cert(23, 1.0, 9, omegas=[], kappa=2, max_rounds=8)
    if r.get("ok"):
        v = float(r["bound"])
        log(f"  SMOKE CERTIFICATE (d=23, m=9, beta=1, kappa=2):")
        log(f"    Delta_23 <= {v:.6f}   [exactly Sturm-certified]")
        log(f"    bound square (exact rational): {r['bound_square']}")
        trip = 0.5
        if v < trip * 0.99:
            log(f"    !!! below the Lambda_23 achieved-density tripwire ({trip})"
                " -- pipeline bug suspected; do not trust")
            return False
        log(f"    tripwire vs Lambda_23 achieved centre density ({trip}): OK")
        log(f"    full hunt: DEFERRED to the next rung, per protocol.")
        return {"smoke_bound": v, "cert": r}
    log(f"  smoke certificate did not certify this rung: {r.get('why','')[:70]}")
    log("  (the gates still stand; the smoke is a plumbing test only)")
    return False


if __name__ == "__main__":
    gf = sys.argv[1] if len(sys.argv) > 1 else "gate_verdicts.json"
    main(gf)
