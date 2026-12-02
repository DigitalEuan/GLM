"""
EXPERIMENT 7 — "position dictated by value": does the embedding you
already have actually deliver that, and what does a spine anchored in
VALUE-SPACE (rather than scene-space) buy you?

Three things get tested against the LIVE engine (no assumptions):

1. The block-sum Golay->3D projection used in geometric_golay_machine_1.py
   (ox = (sum(cw[0:8])-4)*SCALE, same for oy, oz): is it actually a
   distinguishing (near-injective) map from value to position, over a
   realistic range of values? Tested exhaustively over all n in the
   12-bit message range (0..4095), using PROPER Golay encoding (not the
   SHA256-hash-then-snap method in GLM_geometric_compute.py, which is a
   separate issue flagged below).

2. A provably bijective alternative (mixed-radix decomposition into
   (x,y,z)), tested the same way, as a direct comparison.

3. The prime-factorization "value geometry" scheme (omega / lattice_type
   / angular_signature) from your §11 document: is IT distinguishing, or
   does it (as its own 144-modulus structure suggests) repeat on a fixed
   period?

Then: what "spine anchored in value-space" actually means concretely,
and a live worked test of it.
"""
import math
from collections import Counter
from ubp_unified_v5 import GOLAY_ENGINE, LEECH_ENGINE

L_SCALE = 15.0
N_RANGE = 4096  # full 12-bit message space, matches the msg12 encoding

# ---------------------------------------------------------------------
# 1. THE EXISTING BLOCK-SUM PROJECTION (from geometric_golay_machine_1.py)
# ---------------------------------------------------------------------

def golay_position(n):
    msg12 = [(n >> i) & 1 for i in range(12)]
    cw = GOLAY_ENGINE.encode(msg12)
    ox = (sum(cw[0:8]) - 4) * L_SCALE
    oy = (sum(cw[8:16]) - 4) * L_SCALE
    oz = (sum(cw[16:24]) - 4) * L_SCALE
    return (ox, oy, oz), cw

print("=" * 90)
print("STEP 1 — collision rate of the block-sum Golay->3D projection, n=0..4095 (real encode)")
print("=" * 90)
positions = {}
for n in range(N_RANGE):
    pos, cw = golay_position(n)
    positions.setdefault(pos, []).append(n)

distinct_positions = len(positions)
collision_sizes = Counter(len(v) for v in positions.values())
max_collision = max(len(v) for v in positions.values())
worst_bucket = max(positions.items(), key=lambda kv: len(kv[1]))

print(f"  {N_RANGE} distinct values tested")
print(f"  distinct 3D positions produced: {distinct_positions}")
print(f"  theoretical ceiling: each axis is sum of 8 bits -> 9 possible values (0..8) per axis, "
      f"so at most 9^3 = 729 distinct positions are possible NO MATTER HOW MANY VALUES YOU FEED IN")
print(f"  collision bucket-size distribution (how many values share one position): {dict(collision_sizes)}")
print(f"  worst single position: {worst_bucket[0]} is shared by {len(worst_bucket[1])} different values "
      f"(e.g. n={worst_bucket[1][:6]}{'...' if len(worst_bucket[1])>6 else ''})")
print(f"  -> every one of these colliding values is PHYSICALLY UNDISTINGUISHABLE by position alone")

# ---------------------------------------------------------------------
# 2. A PROVABLY BIJECTIVE ALTERNATIVE: mixed-radix decomposition
# ---------------------------------------------------------------------

BASE = 16  # 16^3 = 4096, matches N_RANGE exactly

def mixed_radix_position(n):
    x = n % BASE
    y = (n // BASE) % BASE
    z = (n // (BASE * BASE)) % BASE
    return (x, y, z)

print("\n" + "=" * 90)
print("STEP 2 — mixed-radix bijective embedding, same n range, for direct comparison")
print("=" * 90)
mr_positions = {}
for n in range(N_RANGE):
    pos = mixed_radix_position(n)
    mr_positions.setdefault(pos, []).append(n)
print(f"  distinct 3D positions produced: {len(mr_positions)} / {N_RANGE} values "
      f"(collisions: {sum(1 for v in mr_positions.values() if len(v) > 1)})")
print(f"  -> every value gets its own unique address; distance-from-spine, "
      f"distance-between-values etc. are now meaningful per-value signals, "
      f"not shared across hundreds of colliding values")

# ---------------------------------------------------------------------
# 3. THE §11 VALUE-GEOMETRY SCHEME (prime factorization)
# ---------------------------------------------------------------------

def distinct_prime_factors(n):
    if n < 2:
        return []
    factors = set()
    d = 2
    temp = n
    while d * d <= temp:
        while temp % d == 0:
            factors.add(d)
            temp //= d
        d += 1
    if temp > 1:
        factors.add(temp)
    return sorted(factors)

def value_geometry_signature(n):
    primes = distinct_prime_factors(n)
    omega = len(primes)
    lp = max(primes) if primes else n
    if lp % 4 == 1:
        lattice = "gaussian"
    elif lp % 3 == 1:
        lattice = "eisenstein"
    elif lp == 2:
        lattice = "dyadic"
    else:
        lattice = "rectangular"
    angular = round((n % 144) / 144 * 360.0, 2)
    return (omega, lattice, angular)

print("\n" + "=" * 90)
print("STEP 3 — §11 value-geometry scheme: is (omega, lattice_type, angular_signature) "
      "distinguishing, n=1..4095?")
print("=" * 90)
vg_positions = {}
for n in range(1, N_RANGE):
    sig = value_geometry_signature(n)
    vg_positions.setdefault(sig, []).append(n)
print(f"  distinct signatures produced: {len(vg_positions)} for {N_RANGE-1} values")
worst_vg = max(vg_positions.items(), key=lambda kv: len(kv[1]))
print(f"  worst single signature {worst_vg[0]} shared by {len(worst_vg[1])} values "
      f"(first few: {worst_vg[1][:8]})")
print(f"  angular_signature alone has period 144 by construction (n and n+144 always match) "
      f"-> confirmed empirically: value_geometry_signature(10)[2] == value_geometry_signature(154)[2] "
      f"is {value_geometry_signature(10)[2] == value_geometry_signature(154)[2]}")
print(f"  -> this scheme is a CLASSIFIER (which family a number belongs to), not an ADDRESS "
      f"(which specific number it is) -- useful for grouping, not for giving each value its own spot")

# ---------------------------------------------------------------------
# 4. SPINE ANCHORED IN VALUE-SPACE: concrete worked version
# ---------------------------------------------------------------------

print("\n" + "=" * 90)
print("STEP 4 — spine anchored at a fixed VALUE (not a scene centroid), worked example")
print("=" * 90)
print("""
  Instead of a spine through the geometric centre of whatever's currently
  in the scene (which collapses distinctions for any symmetric layout,
  as shown in experiment 4a), anchor the spine at the position of a fixed
  REFERENCE VALUE -- e.g. n=0, the additive identity -- using whichever
  embedding you commit to. Concretely, using the bijective mixed-radix
  embedding above:
""")
spine_origin = mixed_radix_position(0)   # (0,0,0) by construction
print(f"  spine origin = position(0) = {spine_origin}  (fixed forever, independent of scene contents)")
for n in [1, 15, 255, 256, 4095]:
    p = mixed_radix_position(n)
    d = math.dist(spine_origin, p)
    print(f"  n={n:5d} -> position={p}  distance-from-spine-origin={d:.3f}")
print(f"""
  Note this distance is NOT monotonic in n (e.g. n=15 -> dist={math.dist(spine_origin, mixed_radix_position(15)):.3f}, "
  n=256 -> dist={math.dist(spine_origin, mixed_radix_position(256)):.3f}) because mixed-radix spreads a
  number across three axes by DIGIT, not by magnitude. If you want
  distance-from-spine to track magnitude directly, you need a different
  embedding (e.g. literally place n along a single spine axis, position
  = (0,0,n)) -- but that throws away all use of the extra 2 dimensions,
  trading distinguishability/robustness for direct readability. Which
  trade-off you want depends on whether the Observer needs to recover
  the EXACT value (favor bijective, spread-out coding) or just its
  APPROXIMATE magnitude at a glance (favor direct proportional coding)
  -- these pull in different directions and neither is free.
""")
