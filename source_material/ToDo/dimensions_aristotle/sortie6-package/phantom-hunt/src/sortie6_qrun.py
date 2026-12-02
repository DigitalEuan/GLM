#!/usr/bin/env python3
"""sortie6_qrun.py -- the algebraic (r,z) probes: contacts in Q(sqrt(s)).

Protocol (all exact):
  [Q0] validation: the sortie-5 RATIONAL tie geometry run through the
       K-machinery (b = 0 elements) must certify at the identical
       bound^2 = beta^d -- a cross-check of ce_build_K against
       ph_pinned.ce_build.
  [Q1] algebraic flatness probes: omega_i -> omega_i + (-1)^i * delta * sqrt(s)
       for s in {2, 3}, delta in {1/8, 1/64}.  Certified rows with
       bound^2 EXACTLY equal to the rational row's are exact evidence of
       the flat optimal face extending into Q(sqrt(s)); any row with a
       SMALLER certified bound^2 is a new deepest certificate for the
       pinned family at that degree.
"""
import sys as _sys
try:
    _sys.set_int_max_str_digits(200000)
except AttributeError:
    pass
import os, sys, json, time
from fractions import Fraction as F

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
LEDGER = os.path.join(ROOT, "sortie6_qledger.jsonl")

# the sortie-5 certified tie geometries (ledger P3_*_t0_pub rows)
GEO = {
    2: {"beta": F(288675235781, 1000000000000), "T_p": F(9069, 1250),
        "omegas": [F(2177, 100), F(1451, 50), F(5079, 100),
                   F(3267, 50), F(9019, 100)]},
    8: {"beta": F(125003674347, 250000000000), "T_p": F(628337, 50000),
        "omegas": [F(1257, 50), F(1887, 50), F(101, 2),
                   F(1602, 25), F(7903, 100), F(9937, 100)]},
    23: {"beta": F(971367976849, 1000000000000), "T_p": F(1220657, 50000),
         "omegas": [F(741, 20), F(2497, 50), F(6341, 100),
                    F(1953, 25), F(476, 5), F(2927, 25)]},
}


def main():
    from ph_qfield import K, ce_build_K, kcertify, run_qcert
    rows = []
    for d, geo in GEO.items():
        beta, T_p, omegas = geo["beta"], geo["T_p"], geo["omegas"]
        # ---- [Q0] validation: rational geometry through the K machinery
        kK = K(2)
        om0 = [kK.el(o) for o in omegas]
        built = ce_build_K(kK, d, beta, T_p, om0)
        row0 = {"tag": f"Q0_d{d}_rational_viaK", "d": d}
        if not built.get("ok"):
            row0.update({"ok": False, "why": built["why"]})
        else:
            built["omegas"] = om0
            ok, info = kcertify(kK, d, beta, T_p, built)
            row0.update({"ok": bool(ok), "bound_square": str(F(beta) ** d),
                         "why": info.get("why", "") if not ok else ""})
        rows.append(row0)
        print(row0["tag"], "->", row0["ok"], row0.get("why", ""),
              flush=True)
        if not row0["ok"]:
            continue
        sq_ref = F(beta) ** d
        # ---- [Q1] algebraic probes
        for s in (2, 3):
            for delta in (F(1, 8), F(1, 64)):
                kK = K(s)
                oms = []
                for i, o in enumerate(omegas):
                    sgn = 1 if i % 2 == 0 else -1
                    oms.append(kK.el(o) + (0, 0) if False else
                               (o, sgn * delta))
                row = run_qcert(d, s, beta, T_p, oms,
                                tag=f"Q1_d{d}_s{s}_d{delta}",
                                note="algebraic flatness probe")
                if row.get("ok"):
                    row["flat_vs_rational"] = (F(row["bound_square"]) == sq_ref)
                    row["tighter"] = (F(row["bound_square"]) < sq_ref)
                rows.append(row)
                print(row["tag"], "->", row.get("ok"), row.get("why", ""),
                      ("flat" if row.get("flat_vs_rational") else
                       ("TIGHTER" if row.get("tighter") else ""))
                      if row.get("ok") else "", flush=True)
    with open(LEDGER, "w") as fh:
        for r in rows:
            fh.write(json.dumps(r) + "\n")
    print("ledger ->", LEDGER)


if __name__ == "__main__":
    main()
