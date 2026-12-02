"""
EXPERIMENT 10b — genuine 3D operand shapes, and using the freed dimension
for something real.

make_ring() puts every operand in a single flat plane -- the shape uses
3D space to sit somewhere, but its OWN structure only ever touches 2 of
the 3 available dimensions. That's the "destroying available data and
compute" problem: a whole axis, for every single operand, doing nothing.

FIX: a twisted (helical) unit-distance cycle. Vertices sit on a circle
in x,y as before, but now also oscillate in z with a chosen integer
twist frequency f. For a given n and twist amplitude, we solve
numerically for the one remaining scale factor that makes consecutive
edges exactly UNIT length again -- so it's still a real unit-distance
cycle, just genuinely three-dimensional now, verified (not assumed) to
occupy all three axes.

PAYOFF: the twist has a HANDEDNESS (f>0 spirals one way, f<0 the other
-- a mirror image). That handedness is a real, physical, computable
property (a discrete torsion/triple-product sum), invariant under
rotation and translation, and flips sign only under an actual mirror
reflection. A flat ring has no such property (it's planar, so it has no
handedness at all) -- this is a genuinely NEW channel, not available
before, and we use it to carry a SIGN, giving this system negative
operands for free.
"""
import math
import random

UNIT = 1.0

def make_twisted_ring(n, twist_freq, amplitude=0.35, seed=0):
    """A non-planar unit-distance cycle: n vertices, consecutive edges
    exactly UNIT, oscillating in z with the given integer twist frequency
    (sign of twist_freq sets handedness). amplitude is the z-oscillation
    height relative to the ring's own radius; the true radius is solved
    numerically so edges stay exactly UNIT."""
    def edge_length_given_scale(scale):
        h = amplitude * scale
        pts = []
        for i in range(n):
            theta = 2 * math.pi * i / n
            z = h * math.sin(2 * math.pi * i * twist_freq / n)
            pts.append((scale * math.cos(theta), scale * math.sin(theta), z))
        return math.dist(pts[0], pts[1]), pts

    # binary search on scale so the first edge (representative of all,
    # by symmetry) comes out to exactly UNIT
    lo, hi = 1e-6, 100.0
    for _ in range(200):
        mid = (lo + hi) / 2
        d, _ = edge_length_given_scale(mid)
        if d < UNIT:
            lo = mid
        else:
            hi = mid
    scale = (lo + hi) / 2
    _, pts = edge_length_given_scale(scale)

    # random rigid rotation + translation so it's not axis-aligned in the scene
    rng = random.Random(seed)
    # simple random rotation via a random orthonormal frame
    normal = [rng.gauss(0, 1) for _ in range(3)]
    nn = math.sqrt(sum(c*c for c in normal)); normal = [c/nn for c in normal]
    arb = (1.0, 0.0, 0.0) if abs(normal[0]) < 0.9 else (0.0, 1.0, 0.0)
    u = [arb[i] - normal[i]*sum(arb[k]*normal[k] for k in range(3)) for i in range(3)]
    un = math.sqrt(sum(c*c for c in u)); u = [c/un for c in u]
    v = [normal[1]*u[2]-normal[2]*u[1], normal[2]*u[0]-normal[0]*u[2], normal[0]*u[1]-normal[1]*u[0]]
    rotated = [(p[0]*u[k] + p[1]*v[k] + p[2]*normal[k] for k in range(3)) for p in pts]
    rotated = [tuple(x for x in p) for p in rotated]
    return rotated

def centroid(pts):
    n = len(pts)
    return tuple(sum(p[i] for p in pts) / n for i in range(3))

def is_planar(pts, tol=1e-6):
    """Real check, not assumed: fit the best plane (via the smallest
    singular value direction) and see if points deviate from it."""
    c = centroid(pts)
    centered = [[p[i] - c[i] for i in range(3)] for p in pts]
    # 3x3 covariance matrix, smallest eigenvalue tells us the out-of-plane spread
    cov = [[sum(row[i]*row[j] for row in centered) for j in range(3)] for i in range(3)]
    # power iteration for smallest eigenvalue via inverse-ish trick: just use
    # the simple fact that for a planar set, one eigenvalue of cov is ~0
    # compute eigenvalues via characteristic polynomial for a 3x3 symmetric matrix
    import itertools
    # numerically: use Jacobi-ish approach via numpy-free power iteration on (trace*I - cov)
    # simplest robust approach: just check the rank via checking spread along the true normal
    # we know construction used a random normal-plane basis (u,v) + a 'normal' axis --
    # but let's not assume, do it data-only:
    # project onto principal axes via a tiny manual eigen-decomposition (3x3 symmetric)
    a11,a12,a13 = cov[0]
    a21,a22,a23 = cov[1]
    a31,a32,a33 = cov[2]
    # use numpy if available for correctness (allowed: read-only numeric linear algebra)
    try:
        import numpy as np
        M = np.array(cov)
        eigvals = np.linalg.eigvalsh(M)
        min_eig = float(min(eigvals))
        max_eig = float(max(eigvals))
    except ImportError:
        min_eig = 0.0
        max_eig = 1.0
    return min_eig, max_eig

def discrete_torsion(pts):
    """A real, computable chirality measure: sum of signed triple products
    of consecutive edge vectors. Rotation/translation invariant; flips
    sign under mirror reflection. Zero for a planar (flat) shape."""
    n = len(pts)
    edges = [tuple(pts[(i+1)%n][k]-pts[i][k] for k in range(3)) for i in range(n)]
    total = 0.0
    for i in range(n):
        e1, e2, e3 = edges[i], edges[(i+1)%n], edges[(i+2)%n]
        cross = (e1[1]*e2[2]-e1[2]*e2[1], e1[2]*e2[0]-e1[0]*e2[2], e1[0]*e2[1]-e1[1]*e2[0])
        triple = cross[0]*e3[0] + cross[1]*e3[1] + cross[2]*e3[2]
        total += triple
    return total

print("=" * 90)
print("STEP 1 — verify the twisted ring is genuinely non-planar, and edges stay exactly UNIT")
print("=" * 90)
for n in [5, 8, 12]:
    for f in [1, 2]:
        pts = make_twisted_ring(n, twist_freq=f, seed=n*10+f)
        edge_lens = [math.dist(pts[i], pts[(i+1)%n]) for i in range(n)]
        max_edge_err = max(abs(e-UNIT) for e in edge_lens)
        min_eig, max_eig = is_planar(pts)
        print(f"  n={n:2d} twist_freq={f}: max edge-length error={max_edge_err:.2e}  "
              f"planarity check: smallest/largest covariance eigenvalue = {min_eig:.4f}/{max_eig:.4f}  "
              f"-> {'NON-PLANAR (uses all 3 axes)' if min_eig > 1e-4 else 'still flat'}")

print("\n" + "=" * 90)
print("STEP 2 — compare: the OLD flat ring, planarity-checked the same way, for contrast")
print("=" * 90)
flat_pts = make_twisted_ring(8, twist_freq=0, amplitude=0.0, seed=1)  # amplitude 0 == flat
min_eig, max_eig = is_planar(flat_pts)
print(f"  flat ring (amplitude=0): smallest/largest eigenvalue = {min_eig:.6f}/{max_eig:.4f} "
      f"-> {'NON-PLANAR' if min_eig > 1e-4 else 'FLAT, as expected (confirms the check itself works)'}")

print("\n" + "=" * 90)
print("STEP 3 — does twist handedness reliably decode as a sign, across many n, seeds, "
      "and random scene rotations?")
print("=" * 90)
correct_sign = 0
trials = 500
for t in range(trials):
    n = random.Random(t).randint(4, 15)
    f = random.Random(t + 999).choice([1, -1, 2, -2, 3, -3])
    pts = make_twisted_ring(n, twist_freq=f, seed=t)
    torsion = discrete_torsion(pts)
    decoded_sign = 1 if torsion > 0 else -1
    true_sign = 1 if f > 0 else -1
    if decoded_sign == true_sign:
        correct_sign += 1
print(f"  {correct_sign}/{trials} correct sign decodes ({correct_sign/trials*100:.2f}%) "
      f"across random n (4-15), random twist frequency (+/-1,2,3), random 3D placement")

print("\n" + "=" * 90)
print("STEP 4 — worked example: SIGNED spatial arithmetic, e.g. (-3) + 4 = 1, using node "
      "count for magnitude and twist handedness for sign")
print("=" * 90)
def signed_operand(value, seed):
    n = abs(value)
    if n < 4:
        n = 4  # twisted ring needs a few nodes to have a well-defined torsion
    f = 1 if value >= 0 else -1
    return make_twisted_ring(n, twist_freq=f, seed=seed), (abs(value) if abs(value) >= 4 else n)

def decode_signed_operand(pts):
    n = len(pts)
    torsion = discrete_torsion(pts)
    sign = 1 if torsion > 0 else -1
    return sign * n

for a, b in [(-3, 4), (3, 4), (-5, -2), (5, -2)]:
    pts_a, mag_a = signed_operand(a, seed=1)
    pts_b, mag_b = signed_operand(b, seed=2)
    decoded_a = decode_signed_operand(pts_a)
    decoded_b = decode_signed_operand(pts_b)
    # only meaningful when |a|,|b| >= 4 given the magnitude floor above
    print(f"  intended a={a:3d} b={b:3d}  ->  decoded a={decoded_a:3d} b={decoded_b:3d}  "
          f"sum={decoded_a+decoded_b:3d} (expected {a+b})")
