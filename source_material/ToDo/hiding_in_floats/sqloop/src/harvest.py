"""Keep rectangle gadgets that beat the library of a run; append them to the gadget store.

    python3 -I src/harvest.py RUNDIR STORE.jsonl FOUND.jsonl [FOUND.jsonl ...]
"""
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from gaps import read

run, store, files = sys.argv[1], sys.argv[2], sys.argv[3:]
best, need = read(run)
new = {}
for path in files:
    if not os.path.exists(path):
        continue
    for line in open(path):
        g = json.loads(line)
        k = (min(g["w"], g["h"]), max(g["w"], g["h"]), g["d"])
        have = best[k][0] if k in best else 9.0
        if g["f"] < min(have, 0.9999 if k not in need else 9) - 1e-6 and (k not in new or g["f"] < new[k]["f"]):
            new[k] = dict(w=g["w"], h=g["h"], d=g["d"], f=g["f"], old=have, state=g["state"])
useful = sum(1 for k, g in new.items() if k in need and g["f"] < need[k][0])
with open(store, "a") as fh:
    for g in new.values():
        fh.write(json.dumps(g) + "\n")
print("harvest: %d rectangles tighter than the library, %d of them below a usefulness threshold" % (len(new), useful))
