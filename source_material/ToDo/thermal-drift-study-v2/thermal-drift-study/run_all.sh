#!/usr/bin/env bash
# run_all.sh -- reproduce every figure in STUDY.md except the long soak (see run_soak.sh)
set -euo pipefail
cd "$(dirname "$0")"
mkdir -p results
echo "== exp0: environment / thermal instrumentation probe"; python3 exp0_env_probe.py
echo "== exp1: X(n) recurrence, exact vs float64/float32, cool vs loaded"; python3 exp1_recurrence.py
echo "== exp2: octonions, exact Q vs float64/float32/snorm16, S7 walk"; python3 exp2_octonion.py
echo "== exp3: GLM exact-layer attestation (read-only; needs ../GLM clone)"; python3 exp3_glm_attest.py
echo "== exp5: laundering demo + zip sensitivity + CE-counter window"; python3 exp5_zip_probe.py
echo "== exp6: prime self-verification + modular tripwires"; python3 exp6_prime_probe.py
echo "All results written to results/*.json  (long soak: ./run_soak.sh)"
