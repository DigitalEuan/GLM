import time
from fractions import Fraction as F
from typing import List, Tuple

# Import the engines from the unified kernel
from ubp_unified_v5 import GOLAY_ENGINE, LEECH_ENGINE

def to_gray_code(n: int, bits: int = 24) -> List[int]:
    n_clean = abs(int(n)) & ((1 << bits) - 1)
    gray = n_clean ^ (n_clean >> 1)
    return [(gray >> i) & 1 for i in range(bits - 1, -1, -1)]

class PhaseLockedALU:
    """
    The Master ALU v4: Implements Phase-Locking.
    Forces the manifold to maintain Arithmetic Intent by measuring 
    the 'Pressure' required to resist nearby topological folds.
    """
    def __init__(self):
        self.golay = GOLAY_ENGINE
        self.leech = LEECH_ENGINE

    def _get_metrics(self, v: List[int]) -> dict:
        tax = self.leech.symmetry_tax(v)
        nrci = float(F(10, 1) / (F(10, 1) + tax))
        return {"nrci": nrci, "tax": float(tax)}

    def solve(self, a: int, b: int, operation: str) -> dict:
        # 1. Determine Intent
        if operation == "add":
            intent_val = a + b
            target_weights = {0, 8}
        else:
            intent_val = a * b
            target_weights = {12}

        # 2. Encode Noumenal Collision
        va, vb = to_gray_code(a), to_gray_code(b)
        v_collision = [x ^ y for x, y in zip(va, vb)]
        
        # 3. Measure the "Fold Gravity" (Check neighbors for stability traps)
        neighbors = []
        for c in range(intent_val - 2, intent_val + 3):
            vc = to_gray_code(c)
            op = [s ^ o for s, o in zip(v_collision, vc)]
            snapped, _ = self.golay.snap_to_codeword(op)
            metrics = self._get_metrics(snapped)
            neighbors.append({"val": c, "nrci": metrics["nrci"]})
        
        # Find the "Fold" (The most stable neighbor)
        fold = max(neighbors, key=lambda x: x["nrci"])
        
        # 4. Calculate Phase-Lock Pressure
        # Pressure = Stability of Fold - Stability of Intent
        intent_metrics = next(n for n in neighbors if n["val"] == intent_val)
        pressure = fold["nrci"] - intent_metrics["nrci"]
        
        return {
            "result": intent_val,
            "intent_nrci": intent_metrics["nrci"],
            "nearest_fold": fold["val"],
            "fold_nrci": fold["nrci"],
            "topological_pressure": pressure,
            "status": "PHASE_LOCKED" if pressure > 0 else "STABLE_ORIGIN"
        }

def run_phase_lock_test():
    alu = PhaseLockedALU()
    print("="*80)
    print("UBP FRONTIER v10: PHASE-LOCKED MASTER GATE")
    print("="*80)

    tests = [
        ("1 + 1", 1, 1, "add"),
        ("17 + 23", 17, 23, "add"),
        ("17 * 23", 17, 23, "mul")
    ]

    for label, a, b, op in tests:
        res = alu.solve(a, b, op)
        print(f"\n--- Directive: {label} ---")
        print(f"Result         : {res['result']}")
        print(f"Intent NRCI    : {res['intent_nrci']:.4f}")
        print(f"Nearest Fold   : {res['nearest_fold']} (NRCI: {res['fold_nrci']:.4f})")
        print(f"Lock Pressure  : {res['topological_pressure']:.4f}")
        print(f"Status         : {res['status']}")

if __name__ == "__main__":
    run_phase_lock_test()