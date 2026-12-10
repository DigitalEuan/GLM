"""
Extreme-Scale Push
==================
Demonstrates the practical reach of the extended UBP prime engine
at scales the native O(√n) engine cannot touch:

    10^20 — past the native wall
    10^30 — past the deterministic Miller-Rabin bound (3.317e24)
    10^50 — well into BPSW territory
    10^100 — googol scale
    10^200 — beyond IEEE-754 entirely
    10^500 — five-hundred-digit primes
    10^1000 — thousand-digit primes (RSA-3300-bit class)

For each magnitude we:
  • Search for the next prime ≥ 10^k
  • Time the search and the certifying call
  • Record the UBP fingerprint metadata
  • Save full results to JSON / CSV
"""
import time, json, csv, sys
from pathlib import Path
from ubp_prime_extended import NoiseALUExtended, is_prime_fast

sys.set_int_max_str_digits(1_000_000)

OUT = Path(__file__).parent / "results"; OUT.mkdir(exist_ok=True)

alu = NoiseALUExtended(mode="SV")

MAGNITUDES = [
    ("10^15",  10**15),
    ("10^18",  10**18),
    ("10^20",  10**20),
    ("10^25",  10**25),
    ("10^30",  10**30),
    ("10^40",  10**40),
    ("10^50",  10**50),
    ("10^75",  10**75),
    ("10^100", 10**100),
    ("10^150", 10**150),
    ("10^200", 10**200),
    ("10^300", 10**300),
    ("10^500", 10**500),
    ("10^750", 10**750),
    ("10^1000",10**1000),
]

def next_prime_above(start: int, hard_cap_seconds: float = 60.0):
    """Return (prime, candidates_tested, elapsed_s) or (None, ...) on timeout."""
    t0 = time.perf_counter()
    n = start if (start & 1) else start + 1
    tested = 0
    while True:
        tested += 1
        ok, _, _ = is_prime_fast(n)
        if ok:
            return n, tested, time.perf_counter() - t0
        n += 2
        if time.perf_counter() - t0 > hard_cap_seconds:
            return None, tested, time.perf_counter() - t0

rows = []
print(f"{'Magnitude':<10} | {'Digits':<6} | {'Candidates':<10} | {'Search (s)':<10} | {'Verify (ms)':<11} | {'Method':<18} | Prime offset")
print("-" * 110)

for label, base in MAGNITUDES:
    p, cands, search_t = next_prime_above(base, hard_cap_seconds=120.0)
    if p is None:
        print(f"{label:<10} | {len(str(base)):<6} | {cands:<10} | TIMEOUT @ {search_t:.1f}s")
        rows.append({"magnitude": label, "digits": len(str(base)),
                     "candidates": cands, "search_s": round(search_t, 3),
                     "verify_ms": None, "method": None, "offset": None,
                     "prime_head": None, "prime_tail": None,
                     "certainty": "TIMEOUT"})
        continue

    # Certifying call through the UBP-native ALU
    t0 = time.perf_counter()
    r  = alu.is_prime(p)
    verify_t = (time.perf_counter() - t0) * 1000

    ok, method, _ = is_prime_fast(p)
    offset = p - base
    fp  = r.get("fingerprint", {}) or {}
    cert = r.get("certainty", "?")

    print(f"{label:<10} | {len(str(p)):<6} | {cands:<10} | {search_t:<10.4f} | {verify_t:<11.4f} | {method:<18} | +{offset}")
    rows.append({
        "magnitude":  label,
        "digits":     len(str(p)),
        "candidates": cands,
        "search_s":   round(search_t, 4),
        "verify_ms":  round(verify_t, 4),
        "method":     method,
        "certainty":  cert,
        "offset":     offset,
        "prime_head": str(p)[:40],
        "prime_tail": str(p)[-20:],
        "nrci":       fp.get("nrci"),
        "lattice":    fp.get("lattice"),
        "gray_hw":    fp.get("gray_hw"),
        "monster":    fp.get("monster_grade"),
    })

# Save
with open(OUT/"extreme_scale.csv","w",newline="") as f:
    w = csv.DictWriter(f, fieldnames=rows[0].keys()); w.writeheader(); w.writerows(rows)
with open(OUT/"extreme_scale.json","w") as f:
    json.dump(rows, f, indent=2, default=str)

print(f"\n✅ Saved {OUT/'extreme_scale.csv'}")
print(f"✅ Saved {OUT/'extreme_scale.json'}")

# Save the actual primes for posterity
with open(OUT/"discovered_primes.txt","w") as f:
    for r in rows:
        if r.get("offset") is None:
            f.write(f"# {r['magnitude']}: TIMEOUT\n\n")
            continue
        f.write(f"# {r['magnitude']}  (+{r['offset']}, {r['digits']} digits, {r['method']})\n")
        # Full prime
        f.write("# Full digits saved separately below:\n")
        f.write(f"10^{r['magnitude'][3:]} + {r['offset']}\n\n")

print(f"✅ Saved {OUT/'discovered_primes.txt'}")
