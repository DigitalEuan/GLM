"""Polish pass: squeeze every row of an existing table (positions AND angles
jointly) and certify any gain exactly."""
import json
import os
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

from .certify import certify
from .squeeze import squeeze
from .tables import grid_side, load

NOISE = 1e-7   # gains below this are recovered render clearance, not geometry


def _one(job):
    n, side, state, seconds = job
    t0 = time.time()
    z, L, info = squeeze(state, radius=0.002, max_iter=300, deadline=t0 + seconds)
    iterations = info.get("iterations")
    # a row that moved may have stalled on a small trust region: reopen it and go again
    while z is not None and side - L > NOISE and time.time() < t0 + seconds:
        z2, L2, info = squeeze(z, radius=0.02, max_iter=300, deadline=t0 + seconds)
        iterations += info.get("iterations")
        if L2 > L - 1e-8:
            break
        z, L = z2, L2
    out = {"n": n, "table_side": side, "squeezed_side": L, "gain": side - L,
           "iterations": iterations, "timed_out": time.time() > t0 + seconds}
    cert = None
    if z is not None and L < side:
        cert = certify(z)
        out["certified_side"] = float(cert["side_upper_bound"])
        out["certified_gain"] = side - out["certified_side"]
    out["seconds"] = round(time.time() - t0, 2)
    return out, cert


def run(table, out_dir, rows=None, workers=1, seconds=90.0, log=print):
    t = load(table)
    if rows is None:
        rows = [n for n, (L, _) in t.items() if L < grid_side(n) - 1e-6]
    os.makedirs(os.path.join(out_dir, "certificates"), exist_ok=True)
    path = os.path.join(out_dir, "polish.jsonl")
    done = set()
    if os.path.exists(path):
        with open(path) as fh:
            done = {json.loads(line)["n"] for line in fh}
    jobs = [(n, t[n][0], t[n][1], seconds) for n in sorted(rows) if n not in done]
    log("polish: %d rows to do, %d already in %s" % (len(jobs), len(done), path))
    with ProcessPoolExecutor(workers) as ex, open(path, "a") as fh:
        for k, f in enumerate(as_completed([ex.submit(_one, j) for j in jobs]), 1):
            rec, cert = f.result()
            fh.write(json.dumps(rec) + "\n"); fh.flush()
            if cert and rec.get("certified_gain", 0) > NOISE:
                with open(os.path.join(out_dir, "certificates", "n%d.json" % rec["n"]), "w") as cf:
                    json.dump(cert, cf)
                log("  n=%d gain %.3e (certified)" % (rec["n"], rec["certified_gain"]))
            if k % 50 == 0:
                log("  ... %d/%d" % (k, len(jobs)))
    return summarise(path)


def close(table, out_dir, log=print):
    """Push every certified gain to the other n it also lowers (exactly)."""
    import math
    from .closure import propagate
    sides = {n: v[0] for n, v in load(table).items()}
    cdir = os.path.join(out_dir, "certificates")
    improved = {}
    for name in os.listdir(cdir):
        with open(os.path.join(cdir, name)) as fh:
            c = json.load(fh)
        if c["n"] in sides and float(c["side_upper_bound"]) < sides[c["n"]] - NOISE:
            improved[c["n"]] = c
    extra = propagate(sides, improved)
    for n, (c, how) in extra.items():
        with open(os.path.join(cdir, "n%d.json" % n), "w") as fh:
            json.dump(c, fh)
        improved[n] = c
        log("  n=%d side %s (%s)" % (n, c["side_upper_bound"], how))
    rows = [{"n": n, "table_side": sides[n], "certified_side": float(c["side_upper_bound"]),
             "gain": sides[n] - float(c["side_upper_bound"])} for n, c in sorted(improved.items())]
    summary = {"rows_improved": len(rows), "score_gain": sum(r["gain"] / math.sqrt(r["n"]) for r in rows),
               "rows": rows}
    with open(os.path.join(out_dir, "improvements.json"), "w") as fh:
        json.dump(summary, fh, indent=1)
    return summary


def summarise(path):
    import math
    with open(path) as fh:
        R = [json.loads(line) for line in fh]
    big = [r for r in R if r.get("certified_gain", 0) > NOISE]
    return {"rows": len(R),
            "rows_with_gain_above_1e-7": len(big),
            "score_gain_from_those": sum(r["certified_gain"] / math.sqrt(r["n"]) for r in big),
            "score_gain_render_clearance_only": sum(max(r.get("certified_gain", 0), 0) / math.sqrt(r["n"])
                                                    for r in R if r not in big),
            "timed_out": sum(r["timed_out"] for r in R),
            "largest": sorted(((r["certified_gain"], r["n"]) for r in big), reverse=True)[:10]}
