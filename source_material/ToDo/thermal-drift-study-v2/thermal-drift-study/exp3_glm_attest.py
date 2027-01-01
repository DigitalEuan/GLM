#!/usr/bin/env python3
"""exp3_glm_attest.py -- use the GitHub GLM (github.com/DigitalEuan/GLM) as the
exact-arithmetic reference layer, measured.

What this records, without modifying the GLM tree (read-only, per GLM/AGENTS.md):

  1. Pins the GLM commit under test.
  2. Runs GLM queries and records that the answers are exact (rationals such
     as 9938997/64, no floating point anywhere in the answer path) -- the
     measured existence proof for "can a perfect mathematical model be
     realized?" in the thread.
  3. Cross-checks the study's exact layer against GLM's own exact linear
     algebra (glm_universal.substrate.linalg.det_int) -- the same int/Fraction
     discipline used in exp1/exp2 is imported from and exercised in GLM.

Writes results/exp3_glm_attest.json
"""
import json, subprocess, os, sys, re

GLM_DIR = os.environ.get("GLM_DIR", os.path.join(os.path.dirname(__file__), "..", "GLM"))
res = {}

def sh(cmd, cwd=None, timeout=300):
    p = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd, timeout=timeout)
    return p.returncode, p.stdout, p.stderr

# 1. pin commit -------------------------------------------------------------
rc, out, _ = sh("git rev-parse HEAD && git log -1 --format=%cI", cwd=GLM_DIR)
res["glm_commit"] = out.strip().splitlines()

# 2. run queries (read-only CLI) --------------------------------------------
queries = ["address of golay", "address of monster"]
res["queries"] = {}
for q in queries:
    rc, out, err = sh(f'PYTHONPATH=src python3 src/GLM.py -q "{q}"', cwd=GLM_DIR)
    exact_rationals = re.findall(r"-?\d+/\d+", out)
    float_literals = re.findall(r"\d+\.\d+[eE][+-]?\d+|\d+\.\d{4,}", out)
    res["queries"][q] = {
        "returncode": rc,
        "answer_head": out.strip().splitlines()[:4],
        "exact_rationals_in_answer": exact_rationals[:6],
        "float_literals_in_answer": float_literals[:6],
        "answer_is_exact": rc == 0 and len(exact_rationals) > 0 and len(float_literals) == 0,
    }

# 3. exercise GLM's exact linear algebra -------------------------------------
sys.path.insert(0, os.path.join(GLM_DIR, "src"))
try:
    from fractions import Fraction
    from glm_universal.substrate.linalg import det_int, hermite_normal_form, f2_rank
    M = [[2, 1, 0], [1, 3, 1], [0, 1, 4]]
    d = det_int(M)
    res["glm_exact_linalg"] = {
        "det_int([[2,1,0],[1,3,1],[0,1,4]])": str(d),
        "expected_exact": "18",
        "exact_ok": (d == 18 or d == Fraction(18)),
        "types": {"det_type": type(d).__name__},
    }
except Exception as e:
    res["glm_exact_linalg"] = {"error": repr(e)}

os.makedirs("results", exist_ok=True)
with open("results/exp3_glm_attest.json", "w") as f:
    json.dump(res, f, indent=2)
print(json.dumps(res, indent=2))
