"""Deterministic replay of saved experiment results for regression testing."""
import json, os
_DIR = os.path.join(os.path.dirname(__file__), "results")

def e5b_law_check():
    """E5b law: cap_step == log2_budget - 1 (height doubling per step)."""
    samples, ok = {}, True
    for fname in ["E5b_quad_c1-4.json", "E5b_quad_a1-10.json"]:
        p = os.path.join(_DIR, fname)
        rows = json.load(open(p)).get("rows", []) if os.path.exists(p) else None
        if rows is None: ok = False; samples[fname] = None; continue
        pairs = [(r["log2_budget"], r["cap_step"]) for r in rows]
        samples[fname] = pairs[:3]
        if any(s != lg - 1 for lg, s in pairs): ok = False
    return samples, ok
