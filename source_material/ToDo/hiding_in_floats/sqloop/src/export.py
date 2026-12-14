"""Write the improved rows out so they can be checked and promoted into your repository.

    python3 -I src/export.py out/NAME/pool.pkl --to export [--table table.json]

Writes  export/certificates/n<N>.json   exact certificates for every row that beats the table
        export/summary.csv              n, old side, new side, how it was built
Every certificate is re-verified in exact rational arithmetic before it is written.

To promote with the earlier plugin (it re-checks everything with your repository's own tools):
    cp -r export/certificates  <repo>/workspace/push/packbody/loop/certificates
    cd <repo> && python3 packbody_plugin.py stage            # dry run
    cd <repo> && python3 packbody_plugin.py promote --write  # changes submission.csv and table.json
"""
import argparse
import csv
import json
import math
import os
import pickle
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "vendor", "packbody"))
import paths
import sources
from packbody.certify import verify_certificate


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("pool")
    ap.add_argument("--to", default="export")
    ap.add_argument("--table")
    a = ap.parse_args()
    table = sources.table(a.table)
    pool = pickle.load(open(a.pool, "rb"))
    cdir = os.path.join(a.to, "certificates")
    os.makedirs(cdir, exist_ok=True)
    rows, gain = [], 0.0
    for n in range(1, 1001):
        old = sources.side(table[n])
        e = pool[n]
        if "cert" not in e or not e["side"] < old - 2e-8:
            continue
        ok, msg = verify_certificate(e["cert"])
        if not ok:
            raise SystemExit("n=%d: certificate does not verify: %s" % (n, msg))
        with open(os.path.join(cdir, "n%d.json" % n), "w") as fh:
            json.dump(e["cert"], fh)
        chain = " + ".join("%dx%d(+%d, %.6f)" % (g[0], g[1], g[2], g[4]) for g in e.get("chain", []))
        rows.append((n, "%.12f" % old, "%.12f" % e["side"], "%.3e" % (old - e["side"]), chain or e["src"]))
        gain += (old - e["side"]) / math.sqrt(n)
    with open(os.path.join(a.to, "summary.csv"), "w", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(["n", "old_side", "new_side", "side_gain", "built_from"])
        w.writerows(rows)
    base = sum(sources.side(table[n]) / math.sqrt(n) - 1 for n in range(1, 1001))
    print("%d rows verified exactly and written to %s" % (len(rows), cdir))
    print("score %.9f -> %.9f  (gain %.9f)" % (base, base - gain, gain))


if __name__ == "__main__":
    main()
