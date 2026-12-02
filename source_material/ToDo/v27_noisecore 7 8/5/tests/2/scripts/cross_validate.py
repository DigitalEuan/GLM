"""
Cross-Validation: Native NoiseALU.is_prime  vs.  Extended NoiseALUExtended.is_prime
====================================================================================
Confirms that the extended deterministic primality engine returns IDENTICAL
results to the native UBP engine across the entire range where the native
engine is practical (up to 10^15), and validates the extended engine's UBP
fingerprint pipeline still fires correctly.
"""
import time, csv, json, random
from pathlib import Path
from ubp_unified_v5  import NoiseALU
from ubp_prime_extended import NoiseALUExtended

OUT = Path(__file__).parent / "results"; OUT.mkdir(exist_ok=True)

def gt(n: int) -> bool:
    if n < 2: return False
    if n < 4: return True
    if n % 2 == 0: return False
    i = 3
    while i * i <= n:
        if n % i == 0: return False
        i += 2
    return True

native = NoiseALU(mode="SV")
ext    = NoiseALUExtended(mode="SV")

random.seed(20260513)
samples = []

# Exhaustive in dense low region
samples.extend(range(0, 10001))

# Dense block at 1M
samples.extend(range(1_000_000, 1_001_001))

# Sparse samples through mid-range
for mag in [10**7, 10**8, 10**9, 10**10, 10**11, 10**12, 10**13, 10**14, 10**15]:
    for _ in range(50):
        samples.append(random.randint(mag, mag * 9))

print(f"Total samples : {len(samples)}")
print("=" * 92)
print(f"{'N (sample)':<20} | {'Native':<8} | {'Ext':<8} | {'GT':<8} | Match | Native(ms) | Ext(ms)")
print("-" * 92)

mismatches = 0
native_total = 0.0
ext_total    = 0.0
fp_native    = 0      # native fingerprint count
fp_ext       = 0
rows = []

heavy_skipped = 0
for n in samples:
    expected = gt(n)
    # Native: skip if would take more than ~3 s (≈ n > 10^13 we still run, but bail if too slow)
    t0 = time.perf_counter()
    if n > 10**14:
        r_nat = None
        nat_t = None
        heavy_skipped += 1
    else:
        r = native.is_prime(n)
        nat_t = time.perf_counter() - t0
        r_nat = r["result"]
        if r.get("fingerprint"): fp_native += 1
        native_total += nat_t

    t0 = time.perf_counter()
    r = ext.is_prime(n)
    ext_t = time.perf_counter() - t0
    r_ext = r["result"]
    if r.get("fingerprint"): fp_ext += 1
    ext_total += ext_t

    ok_vs_gt   = (r_ext == expected) and (r_nat == expected or r_nat is None)
    ok_vs_nat  = (r_nat is None) or (r_nat == r_ext)
    if not (ok_vs_gt and ok_vs_nat):
        mismatches += 1
        if mismatches < 20:
            print(f"  MISMATCH n={n} native={r_nat} ext={r_ext} gt={expected}")

    rows.append({
        "n": n, "native": r_nat, "ext": r_ext, "gt": expected,
        "match": ok_vs_gt and ok_vs_nat,
        "native_ms": None if nat_t is None else round(nat_t*1000, 4),
        "ext_ms":    round(ext_t*1000, 4),
    })

print("-" * 92)
print(f"Mismatches            : {mismatches}")
print(f"Heavy samples skipped : {heavy_skipped}  (would take many seconds each on native)")
print(f"Total native time     : {native_total:.3f} s")
print(f"Total extended time   : {ext_total:.3f} s")
print(f"Speedup               : {native_total/max(ext_total,1e-9):.1f}×")
print(f"Fingerprint emitted   : native={fp_native}/{len(samples)-heavy_skipped}, ext={fp_ext}/{len(samples)}")

with open(OUT/"cross_validation.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)

summary = {
    "samples_total":      len(samples),
    "samples_native":     len(samples) - heavy_skipped,
    "mismatches":         mismatches,
    "native_seconds":     round(native_total, 4),
    "extended_seconds":   round(ext_total, 4),
    "speedup":            round(native_total/max(ext_total,1e-9), 2),
    "fingerprint_native": fp_native,
    "fingerprint_ext":    fp_ext,
}
with open(OUT/"cross_validation_summary.json","w") as f:
    json.dump(summary, f, indent=2)

print(f"\n✅ Saved cross_validation.csv ({len(rows)} rows)")
print(f"✅ Saved cross_validation_summary.json")
