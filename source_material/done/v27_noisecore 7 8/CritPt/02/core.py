# core.py — direct re-export of ubp_unified_v5 under the `core` namespace.
#
# v28/v24/MoE-Cortex were written against the Core Studio module layout where
# `core` is the canonical kernel module.  In the unified v5 distribution the
# SAME engines (GOLAY_ENGINE, LEECH_ENGINE, BW_ENGINE, SUBSTRATE, ExactMath …)
# live inside ubp_unified_v5.py with identical singletons.  This file is a
# pure alias — it does NOT redefine, simplify, or shim anything.  Importing
# `core` and `ubp_unified_v5` yields the very same Python objects.
from ubp_unified_v5 import *               # noqa: F401,F403
from ubp_unified_v5 import (               # explicit re-export for static analysers
    GOLAY_ENGINE, LEECH_ENGINE, BW_ENGINE,
    GolayCodeEngine, LeechLatticeEngine, BarnesWallEngine,
    BinaryLinearAlgebra, ExactMath, ExactRoot,
    UBPUltimateSubstrate, SubstrateLibrary,
    NoiseCellV3, NoiseRegisterV3,
    NoiseALU, PhysicsALU, LinearAlgebraALU,
    MathNetNoiseRunner,
    LinearStateEncoder, UBPQualityMetrics,
    TriadActivationEngine, UBPObject,
    MonsterGroup,
)

# v24 / MoE Cortex expect a module-level SUBSTRATE singleton.
SUBSTRATE = UBPUltimateSubstrate()
