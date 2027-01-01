# THERMAL_DRIFT_STUDY — reproducible package (v2)

Measured answers to the December 2026 thread on thermal bit-flips, floating-point
drift, and exact models — extended with the January 1st discussion: the silent
correction wall, the zip question, exposure statistics, and **primes as
self-referencing checkpoints**. Start with `STUDY.md`; the send-ready thread
reply is `reply-draft.md`.

## Reproduce

```bash
# 1. clone the GLM (the exact reference layer) next to this folder
git clone https://github.com/DigitalEuan/GLM
cd GLM && git checkout 3184b63abfb0f8fa4bd5c8ba736d81626d75510e && cd ..
# 2. run the study (~4 minutes; excludes the long soak)
cd thermal-drift-study && ./run_all.sh
# 3. optionally run the heavy TMR soak (default 45 min; pass seconds to override)
./run_soak.sh            # or: ./run_soak.sh 28800  (overnight)
```

Requirements: Python ≥ 3.10, NumPy. No GPU needed. The GLM is used read-only.

## Contents

- `STUDY.md` — the study record: Q1–Q10, verdicts, full tables, the recorded
  "primes as self-referencing checkpoints" perspective (§6.2)
- `reply-draft.md` — concise friendly substantive reply for the thread (v2)
- `exp0_env_probe.py` — thermal/energy instrumentation probe
- `exp1_recurrence.py` — X(n) p-sweep: exact rational vs float64/float32, cool vs loaded
- `exp2_octonion.py` — octonions: exact Q vs float64/float32/snorm16; norm identity, associators, S⁷ walk
- `exp3_glm_attest.py` — GLM pinned + queried, answer exactness machine-checked
- `exp4_soak.py` — exposure statistics + TMR heavy soak with thermal throttle proxy
- `exp5_zip_probe.py` — ECC laundering demo; zip sensitivity to flips; CE-counter window
- `exp6_prime_probe.py` — prime self-verification vs float plausibility; modular tripwires; bare-metal protocol
- `run_all.sh`, `run_soak.sh` — rerunners
- `results/*.json` — recorded outputs of the run of 2027-01-01
- `SIGN-OFF.md` — owner sign-off block
- `MANIFEST.sha256` — checksums of all files
