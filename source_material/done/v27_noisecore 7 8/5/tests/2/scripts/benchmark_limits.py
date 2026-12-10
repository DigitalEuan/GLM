"""
UBP Prime System — Limit Discovery Benchmark
=============================================
Probes the practical and theoretical limits of the existing
NoiseALU.is_prime() in ubp_unified_v5.

Strategy:
  1. Time is_prime at logarithmically-spaced magnitudes.
  2. Probe known primes near each magnitude to confirm correctness.
  3. Identify the wall where a single call exceeds 30 seconds.
  4. Record CSV + JSON for the study.

The native UBP is_prime is O(sqrt(n)) trial division.
Wall-time at 10^16 is ~10^8 ops -> minutes. Beyond 10^18 -> impractical.
"""
import time, csv, json, sys
from pathlib import Path
from ubp_unified_v5 import NoiseALU

OUT_DIR = Path(__file__).parent / "results"
OUT_DIR.mkdir(exist_ok=True)

# Known primes near each magnitude (verified)
KNOWN_PRIMES = {
    10**3:  1009,
    10**4:  10007,
    10**5:  100003,
    10**6:  1000003,
    10**7:  10000019,
    10**8:  100000007,
    10**9:  1000000007,
    10**10: 10000000019,
    10**11: 100000000003,
    10**12: 1000000000039,
    10**13: 10000000000037,
    10**14: 100000000000031,
    10**15: 1000000000000037,
    10**16: 10000000000000061,
    10**17: 100000000000000003,
    10**18: 1000000000000000003,
}

# Known composites (squares of primes near sqrt)
KNOWN_COMPOSITES = {
    10**3:  1003,    # 17 * 59
    10**4:  10001,   # 73 * 137
    10**6:  1000001, # 101 * 9901
    10**8:  100000001, # 17 * ...
    10**10: 10000000001,
    10**12: 1000000000001,
    10**14: 100000000000001,
    10**16: 10000000000000001,
}

def run(timeout_sec=60.0):
    alu = NoiseALU(mode="SV")
    rows = []
    print(f"{'Magnitude':<14} | {'Test N':<22} | {'Expected':<8} | {'Got':<8} | {'Time (s)':<10} | {'OK'}")
    print("-" * 88)

    for mag, n in sorted(KNOWN_PRIMES.items()):
        if mag < 10**3: continue
        t0 = time.perf_counter()
        try:
            r = alu.is_prime(n)
            dt = time.perf_counter() - t0
            got = r["result"]
            ok  = (got is True)
            rows.append({
                "magnitude": f"10^{len(str(mag))-1}",
                "n": n, "expected_prime": True,
                "got": got, "ok": ok, "seconds": dt
            })
            print(f"10^{len(str(mag))-1:<11} | {n:<22} | {'True':<8} | {str(got):<8} | {dt:<10.4f} | {'✓' if ok else '✗'}")
            if dt > timeout_sec:
                print(f"\n>>> WALL HIT: single is_prime call took {dt:.2f}s (>{timeout_sec}s).")
                print(f">>> Practical limit of native NoiseALU.is_prime: ~10^{len(str(mag))-1}")
                rows.append({"magnitude": "WALL", "n": n, "expected_prime": True,
                             "got": got, "ok": ok, "seconds": dt})
                break
        except Exception as e:
            dt = time.perf_counter() - t0
            print(f"10^{len(str(mag))-1:<11} | {n:<22} | ERROR: {e}")
            rows.append({"magnitude": f"10^{len(str(mag))-1}",
                         "n": n, "expected_prime": True,
                         "got": f"ERR:{e}", "ok": False, "seconds": dt})
            break

    # Also probe composites for false-positive detection
    print("\n--- Composite verification ---")
    for mag, n in sorted(KNOWN_COMPOSITES.items()):
        if mag > 10**10: continue  # cap composite testing
        t0 = time.perf_counter()
        r = alu.is_prime(n)
        dt = time.perf_counter() - t0
        got = r["result"]
        ok = (got is False)
        print(f"10^{len(str(mag))-1:<11} | {n:<22} | False    | {str(got):<8} | {dt:<10.4f} | {'✓' if ok else '✗'}")
        rows.append({
            "magnitude": f"10^{len(str(mag))-1}_C",
            "n": n, "expected_prime": False,
            "got": got, "ok": ok, "seconds": dt
        })

    out_csv  = OUT_DIR / "limit_benchmark.csv"
    out_json = OUT_DIR / "limit_benchmark.json"
    with open(out_csv, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=rows[0].keys())
        w.writeheader(); w.writerows(rows)
    with open(out_json, "w") as f:
        json.dump(rows, f, indent=2, default=str)
    print(f"\n✅ Saved: {out_csv}\n✅ Saved: {out_json}")
    return rows

if __name__ == "__main__":
    timeout = float(sys.argv[1]) if len(sys.argv) > 1 else 30.0
    run(timeout_sec=timeout)
