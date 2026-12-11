import hashlib
import json
import math
import os
import pickle
import sys
from fractions import Fraction

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)
sys.path.insert(0, os.path.join(ROOT, "src"))
sys.path.insert(0, os.path.join(ROOT, "vendor", "packbody"))
import sources
from loop import closure, score
from packbody.certify import verify_certificate

FINAL = os.path.join(ROOT, "out", "final_optimized", "pool.pkl")
INCREMENTAL = os.path.join(ROOT, "out", "next_experiments_full_transfer_incremental", "pool.pkl")
BASE_A = os.path.join(ROOT, "out", "stable_baseline_a", "pool.pkl")
BASE_B = os.path.join(ROOT, "out", "stable_baseline_b", "pool.pkl")
EXPORT = os.path.join(ROOT, "export_final_optimized")
TABLE = sources.table()

final = pickle.load(open(FINAL, "rb"))
incremental = pickle.load(open(INCREMENTAL, "rb"))
baseline_a = pickle.load(open(BASE_A, "rb"))
baseline_b = pickle.load(open(BASE_B, "rb"))
assert sorted(final) == list(range(1, 1001))

# Every row has the expected state shape and a finite side consistent with its state.
max_side_error = 0.0
for n in range(1, 1001):
    e = final[n]
    st = np.asarray(e["state"], dtype=float)
    assert st.shape == (n, 3), (n, st.shape)
    assert np.isfinite(st).all() and math.isfinite(e["side"])
    max_side_error = max(max_side_error, abs(sources.side(st) - e["side"]))
assert max_side_error < 1e-10, max_side_error

# The final optimized pool is exactly the accepted incremental pool row-by-row.
assert all(final[n]["side"] == incremental[n]["side"] for n in range(1, 1001))
assert all(np.array_equal(final[n]["state"], incremental[n]["state"]) for n in range(1, 1001))

# Fresh canonical-baseline replays agree exactly with each other, including n=692.
assert all(baseline_a[n]["side"] == baseline_b[n]["side"] for n in range(1, 1001))
assert np.array_equal(baseline_a[692]["state"], baseline_b[692]["state"])

# Closure is a fixed point on the final pool.
probe = pickle.loads(pickle.dumps(final))
changed = closure(probe, lambda _: None)
assert changed == 0, changed

# Exact certificates in the pool and exported certificate files all verify.
cert_rows = [n for n in range(1, 1001) if "cert" in final[n]]
assert len(cert_rows) == 34, len(cert_rows)
for n in cert_rows:
    ok, msg = verify_certificate(final[n]["cert"])
    assert ok, (n, msg)
    path = os.path.join(EXPORT, "certificates", "n%d.json" % n)
    assert os.path.exists(path), path
    cert = json.load(open(path))
    ok, msg = verify_certificate(cert)
    assert ok, (n, msg)
    assert int(cert["n"]) == n

# Every final row that beats the source table by MIN_GAIN is exported exactly.
expected = [n for n in range(1, 1001) if final[n]["side"] < sources.side(TABLE[n]) - 2e-8]
assert expected == cert_rows, (expected, cert_rows)

main_hash = hashlib.sha256(open(os.path.join(ROOT, "data", "gadgets.jsonl"), "rb").read()).hexdigest()
result = {
    "rows": len(final),
    "score": score(final),
    "certificate_rows": len(cert_rows),
    "expected_export_rows": len(expected),
    "closure_changes": changed,
    "max_state_side_error": max_side_error,
    "baseline_repeat_changed_rows": sum(baseline_a[n]["side"] != baseline_b[n]["side"] for n in range(1, 1001)),
    "n692_final_side": final[692]["side"],
    "main_gadgets_sha256": main_hash,
    "status": "VERIFIED",
}
print(json.dumps(result, indent=2))
json.dump(result, open(os.path.join(ROOT, "out", "final_verification.json"), "w"), indent=2)
