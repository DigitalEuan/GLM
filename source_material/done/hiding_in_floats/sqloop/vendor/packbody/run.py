#!/usr/bin/env python3
"""PackBody command line.   python3 run.py <command> -h"""
import argparse
import json
import math
import os
import sys
import time

os.environ.setdefault("OMP_NUM_THREADS", "1")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))


def rows(text):
    out = []
    for part in text.split(","):
        a, _, b = part.partition("-")
        out += range(int(a), int(b or a) + 1)
    return out


def cmd_evolve(a):
    from packbody import view
    from packbody.brain import Organism
    from packbody.tables import grid_side, load
    targets = rows(a.n)
    org = Organism(a.memory, targets, seed=a.seed, workers=a.workers, hops=a.hops)
    if a.warm:
        from packbody.certify import certify
        from packbody.squeeze import squeeze
        t = load(a.warm)
        near = sorted({m for n in targets for m in (n - 1, n, n + 1) if m in t and m > 0})
        for n in near:
            z, side, info = squeeze(t[n][1], radius=0.002, want_forces=True)
            cert = certify(z)
            if org.m.offer(n, side, z, "imported", info.get("forces")) == "best":
                with open(os.path.join(a.memory, "certificates", "n%d.json" % n), "w") as fh:
                    json.dump(cert, fh)
        print("warm start: imported %d rows from the table" % len(near))
    refs = load(a.ref or a.warm) if (a.ref or a.warm) else None
    out = os.path.join(a.memory, "report.html")
    show = lambda o: view.report(o.m, targets, out, refs)
    print("targets %s | %d worker(s) | live view: %s" % (a.n, a.workers, out))
    try:
        done, secs = org.live(minutes=a.minutes, episodes=a.episodes, on_round=show)
        print("%d episodes in %.0f s" % (done, secs))
    except KeyboardInterrupt:
        org.m.save(); show(org)
        print("stopped; memory saved. Run the same command again to carry on.")
    view.report(org.m, targets, out, refs, refresh=False)
    summary(org.m, targets, refs)


def summary(m, targets, refs):
    from packbody.tables import grid_side
    print("\n   n          side   grid" + ("     reference        gap" if refs else ""))
    for n in targets:
        b = m.best(n)
        if not b:
            print("%4d   (nothing yet)" % n)
            continue
        line = "%4d  %12.9f  %5d" % (n, b["side"], grid_side(n))
        if refs and n in refs:
            line += "  %12.9f  %+.2e" % (refs[n][0], b["side"] - refs[n][0])
        print(line)


def cmd_bench(a):
    """Blind runs: empty memory, one n at a time; the reference is only a stopwatch."""
    import shutil
    from packbody.brain import Organism
    from packbody.tables import load
    refs = load(a.ref)
    os.makedirs(a.out, exist_ok=True)
    with open(os.path.join(a.out, "bench.jsonl"), "a") as fh:
        for n in rows(a.n):
            mem = os.path.join(a.out, "n%d_seed%d" % (n, a.seed))
            shutil.rmtree(mem, ignore_errors=True)
            org = Organism(mem, [n], seed=a.seed, workers=a.workers, hops=a.hops, log=lambda s: None)
            t0 = time.time(); hit = None
            while time.time() - t0 < a.minutes * 60 and hit is None:
                org.live(episodes=6 * a.workers)
                b = org.m.best(n)
                if b and b["side"] <= refs[n][0] + 2e-7:
                    hit = round(time.time() - t0, 1)
            b = org.m.best(n)
            rec = {"n": n, "seed": a.seed, "workers": a.workers, "budget_min": a.minutes,
                   "reference": refs[n][0], "found": b["side"], "gap": b["side"] - refs[n][0],
                   "seconds_to_reference": hit, "episodes": org.m.d["episodes"], "born": b["born"]}
            fh.write(json.dumps(rec) + "\n"); fh.flush()
            print("n=%-3d ref %.9f  found %.9f  gap %+.2e  %s" % (
                n, refs[n][0], b["side"], rec["gap"], "in %ss" % hit if hit else "NOT reached"), flush=True)


def cmd_polish(a):
    from packbody import polish
    print(json.dumps(polish.run(a.table, a.out, rows=rows(a.n) if a.n else None,
                                workers=a.workers, seconds=a.seconds), indent=1))
    c = polish.close(a.table, a.out)
    print("improvements after exact closure: %d rows, score gain %.3e  (%s/improvements.json)"
          % (c["rows_improved"], c["score_gain"], a.out))


def cmd_certify(a):
    from packbody.certify import verify_certificate
    bad = 0
    for path in a.files:
        with open(path) as fh:
            ok, msg = verify_certificate(json.load(fh))
        bad += not ok
        print(("PASS " if ok else "FAIL ") + path + ": " + msg)
    sys.exit(1 if bad else 0)


def cmd_export(a):
    from packbody.export import document
    with open(a.out, "w") as fh:
        json.dump(document(a.files), fh)
    print("wrote %s (%d certificates)" % (a.out, len(a.files)))


def main():
    p = argparse.ArgumentParser(description=__doc__)
    s = p.add_subparsers(dest="cmd", required=True)
    cores = os.cpu_count() or 1
    e = s.add_parser("evolve", help="let the body search a set of n")
    e.add_argument("--n", required=True, help="e.g. 11,17-19,29")
    e.add_argument("--minutes", type=float, help="default: until Ctrl-C")
    e.add_argument("--episodes", type=int)
    e.add_argument("--memory", default="memory")
    e.add_argument("--warm", help="table.json to import as starting knowledge")
    e.add_argument("--ref", help="table.json used only to print gaps")
    e.add_argument("--workers", type=int, default=cores)
    e.add_argument("--seed", type=int, default=1)
    e.add_argument("--hops", type=int, default=150)
    e.set_defaults(f=cmd_evolve)
    b = s.add_parser("bench", help="blind rediscovery benchmark")
    b.add_argument("--n", required=True)
    b.add_argument("--ref", required=True)
    b.add_argument("--minutes", type=float, default=5)
    b.add_argument("--out", default="results/bench")
    b.add_argument("--workers", type=int, default=cores)
    b.add_argument("--seed", type=int, default=1)
    b.add_argument("--hops", type=int, default=150)
    b.set_defaults(f=cmd_bench)
    q = s.add_parser("polish", help="squeeze every row of a table and certify gains")
    q.add_argument("--table", required=True)
    q.add_argument("--out", default="results/polish")
    q.add_argument("--n")
    q.add_argument("--workers", type=int, default=cores)
    q.add_argument("--seconds", type=float, default=90, help="time cap per row")
    q.set_defaults(f=cmd_polish)
    c = s.add_parser("certify", help="re-verify certificate files exactly")
    c.add_argument("files", nargs="+")
    c.set_defaults(f=cmd_certify)
    x = s.add_parser("export", help="write certificates in the galois-certificate/1 format")
    x.add_argument("files", nargs="+")
    x.add_argument("--out", required=True)
    x.set_defaults(f=cmd_export)
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
