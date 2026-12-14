#!/usr/bin/env python3
"""Promote exactly the verified bridge candidate and replay pool.

This script is intentionally bridge-only: it appends the single
(9,18,+6), f=0.7168974811842261 realization and installs the already
verified bridge replay pool. It does not merge the P7 temporary candidates.
Run from the sqloop root. Existing canonical files must be backed up first.
"""
import hashlib
import json
import pickle
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
REPLAY = ROOT / "out" / "bridge_replay_20261211"
CANON_GADGETS = ROOT / "data" / "gadgets.jsonl"
CANON_POOL = ROOT / "data" / "best_pool.pkl"

TARGET = (9, 18, 6)
TARGET_F = 0.7168974811842261

records = []
for line in (REPLAY / "candidate_store.jsonl").read_text().splitlines():
    if not line.strip():
        continue
    obj = json.loads(line)
    if (obj["w"], obj["h"], obj["d"]) == TARGET and abs(obj["f"] - TARGET_F) < 1e-15:
        records.append((line, obj))
assert len(records) == 1, f"expected one bridge record, found {len(records)}"
assert not any(
    (g["w"], g["h"], g["d"]) == TARGET and abs(g["f"] - TARGET_F) < 1e-15
    for g in map(json.loads, CANON_GADGETS.read_text().splitlines()) if g.strip()
), "bridge candidate already present"

with CANON_GADGETS.open("a") as fh:
    fh.write(records[0][0] + "\n")
shutil.copy2(REPLAY / "pool.pkl", CANON_POOL)

print(json.dumps({
    "status": "PROMOTED_BRIDGE_ONLY",
    "candidate": records[0][1],
    "pool_sha256": hashlib.sha256(CANON_POOL.read_bytes()).hexdigest(),
    "gadget_sha256": hashlib.sha256(CANON_GADGETS.read_bytes()).hexdigest(),
}, indent=2))
