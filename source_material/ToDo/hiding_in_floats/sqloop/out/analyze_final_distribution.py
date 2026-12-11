import csv
import json
import math
import os
import re
import sys
from collections import Counter, defaultdict

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
import sources

POOL = os.path.join(ROOT, "out", "final_optimized", "pool.pkl")
import pickle
pool = pickle.load(open(POOL, "rb"))
summary_path = os.path.join(ROOT, "export_final_optimized", "summary.csv")

rows = []
for n in range(1, 1001):
    side = float(pool[n]["side"])
    K = int(math.floor(math.sqrt(n - 0.5)))
    D = n - K * K
    F = side - K
    rows.append({
        "n": n,
        "side": side,
        "K": K,
        "D": D,
        "F": F,
        "normalized_excess": F / math.sqrt(n),
        "score_term": side / math.sqrt(n) - 1.0,
        "has_exact_certificate": "cert" in pool[n],
        "chain": pool[n].get("chain"),
    })

# Cluster adjacent normalized bloats at the 1e-9 geometric scale.
sorted_rows = sorted(rows, key=lambda r: r["F"])
clusters = []
for r in sorted_rows:
    if not clusters or r["F"] - clusters[-1]["max_F"] > 1e-9:
        clusters.append({"min_F": r["F"], "max_F": r["F"], "rows": [r["n"]]})
    else:
        c = clusters[-1]
        c["max_F"] = max(c["max_F"], r["F"])
        c["rows"].append(r["n"])
for c in clusters:
    c["count"] = len(c["rows"])
    c["mean_F"] = sum(rows[n - 1]["F"] for n in c["rows"]) / c["count"]
    c["n_min"] = min(c["rows"])
    c["n_max"] = max(c["rows"])
    c["certificate_rows"] = [n for n in c["rows"] if rows[n - 1]["has_exact_certificate"]]

# Parse exact-export provenance.
cert = []
pat = re.compile(r"(\d+)x(\d+)\(\+(\d+), ([0-9.]+)\)")
with open(summary_path, newline="") as fh:
    for rec in csv.DictReader(fh):
        chain = []
        for w, h, d, f in pat.findall(rec["built_from"]):
            chain.append({"w": int(w), "h": int(h), "d": int(d), "f": float(f)})
        n = int(rec["n"])
        K = int(math.floor(math.sqrt(n - 0.5)))
        cert.append({
            "n": n,
            "K": K,
            "D": n - K * K,
            "side": float(rec["new_side"]),
            "side_gain": float(rec["side_gain"]),
            "chain_length": len(chain),
            "chain": chain,
            "max_chain_f": max((g["f"] for g in chain), default=None),
            "built_from": rec["built_from"],
        })

by_K = defaultdict(list)
by_D = defaultdict(list)
by_len = defaultdict(list)
by_maxf = defaultdict(list)
for r in cert:
    by_K[r["K"]].append(r["n"])
    by_D[r["D"]].append(r["n"])
    by_len[r["chain_length"]].append(r["n"])
    by_maxf[round(r["max_chain_f"], 6)].append(r["n"])

def compact_map(m):
    return {str(k): {"count": len(v), "rows": sorted(v)} for k, v in sorted(m.items())}

# Exact rows grouped by repeated chain template.
template = defaultdict(list)
for r in cert:
    key = tuple((g["w"], g["h"], g["d"]) for g in r["chain"])
    template[str(key)].append(r["n"])

stats = {
    "pool_rows": len(rows),
    "score": sum(r["score_term"] for r in rows),
    "F_min": min(r["F"] for r in rows),
    "F_max": max(r["F"] for r in rows),
    "F_quantiles": {str(q): float(np.quantile([r["F"] for r in rows], q)) for q in [0, .1, .25, .5, .75, .9, .99, 1]},
    "normalized_excess_quantiles": {str(q): float(np.quantile([r["normalized_excess"] for r in rows], q)) for q in [0, .1, .25, .5, .75, .9, .99, 1]},
    "plateau_clusters_at_1e-9": len(clusters),
    "repeated_plateaus": sorted([c for c in clusters if c["count"] >= 2], key=lambda c: (-c["count"], c["mean_F"])),
    "certificate_count": len(cert),
    "certificate_by_K": compact_map(by_K),
    "certificate_by_D": compact_map(by_D),
    "certificate_by_chain_length": compact_map(by_len),
    "certificate_by_max_chain_f": compact_map(by_maxf),
    "certificate_chain_templates": {k: {"count": len(v), "rows": sorted(v)} for k, v in sorted(template.items(), key=lambda kv: (-len(kv[1]), kv[0]))},
    "certificate_side_gain": {
        "total_unweighted": sum(r["side_gain"] for r in cert),
        "max": max(r["side_gain"] for r in cert),
        "min": min(r["side_gain"] for r in cert),
        "weighted_score_gain": sum(r["side_gain"] / math.sqrt(r["n"]) for r in cert),
    },
}

with open(os.path.join(ROOT, "out", "final_pool_distribution.json"), "w") as fh:
    json.dump(stats, fh, indent=2)
with open(os.path.join(ROOT, "out", "final_pool_distribution.csv"), "w", newline="") as fh:
    fields = list(rows[0].keys())
    w = csv.DictWriter(fh, fieldnames=fields)
    w.writeheader(); w.writerows(rows)
with open(os.path.join(ROOT, "out", "final_certificate_structure.json"), "w") as fh:
    json.dump({"certificates": cert, "by_K": compact_map(by_K), "by_D": compact_map(by_D), "by_chain_length": compact_map(by_len), "by_max_chain_f": compact_map(by_maxf)}, fh, indent=2)
print(json.dumps(stats, indent=2))
