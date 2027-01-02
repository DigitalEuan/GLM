#!/usr/bin/env python3
"""exp4_soak.py -- is anything correcting/absorbing heat-induced bit-flips, and
would we even see one? Two parts.

PART A (instant, analytic): exposure statistics.
    From exp1/exp2 we know how long the vulnerable computations actually ran.
    Published fleet SDC rates (Meta 2021: ~several hundred corruptions per
    few million machine-hours; Google 2021: ~1 per thousand machine-years per
    component) let us compute the EXPECTED number of observable events in our
    experiments, and the Poisson exposure needed to have a 95 % chance of
    seeing one. This answers "weird to never see them" -- it is not weird,
    it is Poisson, IF the rate on this machine is fleet-like.

PART B (long, heavy): TMR soak with a thermal-throttling proxy.
    Three worker processes run IDENTICAL deterministic heavy-float64 + integer
    + recurrence blocks in lockstep (single-threaded BLAS pinned for bitwise
    determinism). Each block is checksummed; a comparator cross-checks the
    three workers per block in real time -- any divergence between identical
    deterministic computations running simultaneously is a bit-flip candidate
    that NO correction layer absorbed. This is the direct test of "is there a
    layer of correction obscuring them": a flip corrected by ECC/parity/retry
    is by definition invisible to software, but an UNcorrected flip in
    registers/ALU/cache would show up here as a divergence. We can therefore
    bound the rate of *uncorrected* silent flips, which is exactly the class
    the thread cares about ("silent, undetected numerical errors").
    Thermal proxy: wall-time per fixed-work block is logged continuously; on
    this virtualized guest CPU MHz is reported fixed, so sustained wall-time
    drift is the available throttle/heat signal.

    Usage: python3 exp4_soak.py [duration_seconds]   (default 2700 = 45 min)
    Writes results/exp4_soak.json (updated incrementally during the run).
"""
import hashlib, json, math, os, struct, sys, time, multiprocessing
from fractions import Fraction

# pin BLAS/single-thread BEFORE numpy import -- bitwise determinism
os.environ["OMP_NUM_THREADS"] = "1"
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["MKL_NUM_THREADS"] = "1"
import numpy as np

BLOCK_DIM = 256          # DGEMM size
DGEMM_REPS = 6           # matmuls per block
REC_STEPS = 1000         # X(n) recurrence steps per block
SEED = 20270101

# --------------------------- shared work ------------------------------------
_rng = np.random.default_rng(SEED)
A = _rng.standard_normal((BLOCK_DIM, BLOCK_DIM))
B = _rng.standard_normal((BLOCK_DIM, BLOCK_DIM))
A.setflags(write=False); B.setflags(write=False)

def block_work(block_idx):
    """Deterministic heavy work; returns sha256 over the raw result bytes."""
    h = hashlib.sha256()
    C = A
    for k in range(DGEMM_REPS):
        C = C @ B                       # heavy float64, AVX-512 on this Xeon
    h.update(C.tobytes())
    # integer/ALU stream (Python ints, arbitrary precision like GLM's layer)
    n = (block_idx * 2654435761) & 0xFFFFFFFFFFFFFFFF
    acc = 0
    for i in range(20000):
        n = (n * 6364136223846793005 + 1442695040888963407) & 0xFFFFFFFFFFFFFFFF
        acc ^= n >> 17
    h.update(struct.pack("<QQ", n, acc))
    # X(n) float64 recurrence stream, p = 1009 (from exp1)
    p = 1009.0
    x = 0.5
    a = (p + 1.0) / p
    for i in range(REC_STEPS):
        e = -1.0 if (i & 1) else 1.0
        x = a * x + e / p
        if (i & 63) == 0:
            h.update(struct.pack("<d", x))
    h.update(struct.pack("<d", x))
    return h.hexdigest()

def worker(worker_id, duration, out_q):
    t_end = time.time() + duration
    idx = 0
    while time.time() < t_end:
        t0 = time.perf_counter()
        chk = block_work(idx)
        dt = time.perf_counter() - t0
        out_q.put((worker_id, idx, chk, dt))
        idx += 1
    out_q.put((worker_id, -1, None, None))   # sentinel

def main():
    duration = int(sys.argv[1]) if len(sys.argv) > 1 else 2700
    outfile = sys.argv[2] if len(sys.argv) > 2 else "results/exp4_soak.json"
    res = {"design": {
        "duration_s": duration, "workers": 3,
        "block": f"{DGEMM_REPS}x {BLOCK_DIM}^2 float64 DGEMM + 20k-int ALU stream + X(n) p=1009 x{REC_STEPS}",
        "blas_threads": 1, "seed": SEED,
        "purpose": "uncorrected-flip detector (TMR) + thermal throttle proxy"}}

    # ---- PART A: exposure statistics --------------------------------------
    # exp1: 38 streams x 5 runs x 2 conditions x 250 steps ~ 190k recurrence steps,
    # each step ~3 flops -> ~6e5 flops, wall time measured < 2 s. exp2 walk: 1000 steps x ~120 mul
    # -> ~1e5 octonion muls, wall ~60 s (incl. exact rational layer).
    exposure_s = 62.0                       # generous total vulnerable float time
    machine_hours = exposure_s * 3 / 3600   # 3 vCPU
    rates = {                               # published fleet SDC rates (events per machine-hour)
        "meta_2021_fleet_mid": 3e-4,        # "several hundred per few million machine-hours"
        "meta_2021_fleet_low": 1e-4,
        "pessimistic_1_per_1000h": 1e-3,    # 10x worse than fleet, deliberate pessimism
    }
    partA = {"vulnerable_float_seconds_this_study": exposure_s,
             "machine_hours": machine_hours, "expected_events": {}, "hours_for_95pct_chance": {}}
    for name, lam in rates.items():
        partA["expected_events"][name] = machine_hours * lam
        partA["hours_for_95pct_chance"][name] = 3.0 / lam   # Poisson: P(>=1)=95% at T=3/lambda
    res["partA_exposure"] = partA

    # ---- PART B: TMR soak ---------------------------------------------------
    q = multiprocessing.Queue()
    procs = [multiprocessing.Process(target=worker, args=(w, duration, q)) for w in range(3)]
    t_start = time.time()
    for p_ in procs: p_.start()

    pending = {}            # block_idx -> {worker_id: chk}
    blocktimes = []         # (t, dt) per completed block
    divergences = []
    blocks_done = 0
    finished = 0
    while finished < 3:
        wid, idx, chk, dt = q.get()
        if idx == -1:
            finished += 1
            continue
        d = pending.setdefault(idx, {})
        d[wid] = chk
        blocktimes.append((time.time() - t_start, dt))
        if len(d) == 3:
            blocks_done += 1
            if len(set(d.values())) != 1:
                divergences.append({"block": idx, "time_s": time.time() - t_start,
                                   "checksums": dict(d)})
            del pending[idx]
        if blocks_done and blocks_done % 200 == 0 and len(blocktimes) % 600 < 3:
            pass  # progress is written incrementally below
        if len(blocktimes) % 300 == 0:
            _write(res, divergences, blocks_done, blocktimes, t_start, partial=True)
    for p_ in procs: p_.join()
    _write(res, divergences, blocks_done, blocktimes, t_start, partial=False)

def _write(res, divergences, blocks_done, blocktimes, t_start, partial):
    wall = time.time() - t_start
    dts = [dt for _, dt in blocktimes]
    first100 = dts[:100] or [0.0]
    last100 = dts[-100:] or [0.0]
    res["partB_soak"] = {
        "complete": not partial,
        "wall_seconds": wall,
        "blocks_compared_3way": blocks_done,
        "block_wall_ms": {
            "mean_first100": 1000*sum(first100)/len(first100),
            "mean_last100": 1000*sum(last100)/len(last100),
            "max": 1000*max(dts) if dts else None,
        },
        "thermal_throttle_proxy": "rising block wall-time => frequency/thermal throttling",
        "tmr_divergences": divergences,
        "uncorrected_flip_candidates": len(divergences),
        "machine_hours_soak": wall * 3 / 3600,
        "upper_bound_rate_per_machine_hour_95pct": (3.0 / (wall*3/3600)) if wall > 0 and not divergences else None,
        "note": "0 divergences => no UNcorrected silent flip observed; corrected flips (ECC/parity) are invisible to software by design and are bounded only by hardware logs on the host",
    }
    os.makedirs("results", exist_ok=True)
    with open(outfile, "w") as f:
        json.dump(res, f, indent=2)
    if not partial:
        print(json.dumps(res, indent=2))
    else:
        print(f"[soak {wall:6.0f}s] blocks={blocks_done} divergences={len(divergences)} "
              f"block_ms(first/last100)={res['partB_soak']['block_wall_ms']['mean_first100']:.1f}"
              f"/{res['partB_soak']['block_wall_ms']['mean_last100']:.1f}", flush=True)

if __name__ == "__main__":
    main()
