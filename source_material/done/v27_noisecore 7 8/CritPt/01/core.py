# core.py — shim that exposes the real Golay / Leech / Barnes-Wall engines
# from ubp_unified_v5 under the names the legacy modules (v24, v28, MoE Cortex)
# expect. This lets v28's `UBP_CORE_AVAILABLE` path activate and lets the
# Topological ALU run in REAL mode (Gray/Golay/Leech fingerprinting) instead
# of arithmetic stub mode.
#
# No simplification: we are wiring the existing v5 engines into v28/v24 so the
# *full* substrate stack lights up.
from ubp_unified_v5 import (
    GOLAY_ENGINE,
    LEECH_ENGINE,
    BW_ENGINE,
    GolayCodeEngine,
    LeechLatticeEngine,
    BarnesWallEngine,
    BinaryLinearAlgebra,
    ExactMath,
    ExactRoot,
    UBPUltimateSubstrate,
)

# Some legacy modules expect a SUBSTRATE singleton
SUBSTRATE = UBPUltimateSubstrate()

# Public re-export
__all__ = [
    "GOLAY_ENGINE", "LEECH_ENGINE", "BW_ENGINE",
    "GolayCodeEngine", "LeechLatticeEngine", "BarnesWallEngine",
    "BinaryLinearAlgebra", "ExactMath", "ExactRoot",
    "UBPUltimateSubstrate", "SUBSTRATE",
]
