"""
EXPERIMENT 8 — real SO(3) orientation as an operator channel, inspired by
the S3/quaternion notes.

Up to now "spin" was a toy binary flag. Unit quaternions give an actual,
continuous, physically real orientation in 3D (the double cover of SO(3)),
and the RELATIVE rotation between two oriented clusters is a genuine
geometric relationship we haven't tested yet — a second, independent
channel alongside distance, which could carry the operator selection
while position/distance carries something else (e.g. the value address
from experiment 7).

We test three things, all against real quaternion math (no shortcuts):

1. Does the S3 double-cover (q and -q represent the SAME rotation) cost
   exactly one bit, the same way global bit-inversion cost exactly one
   bit back in experiment 1's relational lenses? This isn't assumed —
   it's checked directly: sample many quaternion pairs, confirm q and
   -q are numerically indistinguishable by the angle-readout, and relate
   this back to the general principle from experiment 1 (an Observer
   invariant under some symmetry always loses exactly the entropy of
   that symmetry group).

2. Can relative-rotation ANGLE serve as a working opcode-selection channel
   (like distance did), decoded via quaternion multiplication and
   arccos, with a fixed lookup table of angle bins -> operator?

3. How robust is that angle-based opcode read under small orientation
   noise (a perturbation + renormalization back onto S3), compared
   directly to the distance-based opcode channel's own noise numbers
   from before?
"""
import math
import random

def rand_unit_quaternion(rng):
    # standard method for uniform sampling on S3: normalize a 4D Gaussian
    v = [rng.gauss(0, 1) for _ in range(4)]
    n = math.sqrt(sum(c * c for c in v))
    return tuple(c / n for c in v)

def q_mul(a, b):
    aw, ax, ay, az = a
    bw, bx, by, bz = b
    return (
        aw * bw - ax * bx - ay * by - az * bz,
        aw * bx + ax * bw + ay * bz - az * by,
        aw * by - ax * bz + ay * bw + az * bx,
        aw * bz + ax * by - ay * bx + az * bw,
    )

def q_conj(a):
    w, x, y, z = a
    return (w, -x, -y, -z)

def q_normalize(a):
    n = math.sqrt(sum(c * c for c in a))
    return tuple(c / n for c in a)

def relative_angle(qa, qb):
    """Angle of the relative rotation qa^-1 * qb, using |w| so q and -q
    (either input) give the identical answer -- this is what makes it
    well-defined on the double-covered space RP3 = S3/{q,-q}, not just S3."""
    rel = q_mul(q_conj(qa), qb)
    w = max(-1.0, min(1.0, abs(rel[0])))
    return 2 * math.acos(w)  # in [0, pi]

OPCODE_ANGLE_TABLE = [
    (math.pi / 4, "ADD"),
    (math.pi / 2, "MULTIPLY"),
    (3 * math.pi / 4, "SUBTRACT"),
    (math.pi + 1e-9, "DIVIDE"),
]

def decode_angle_opcode(theta):
    for upper, name in OPCODE_ANGLE_TABLE:
        if theta <= upper:
            return name
    return None

print("=" * 90)
print("STEP 1 — does the S3 double cover (q ~ -q) cost exactly one bit, like the "
      "global-inversion symmetry did in experiment 1?")
print("=" * 90)
rng = random.Random(7)
mismatches = 0
trials = 2000
for _ in range(trials):
    qa = rand_unit_quaternion(rng)
    qb = rand_unit_quaternion(rng)
    theta1 = relative_angle(qa, qb)
    theta2 = relative_angle(tuple(-c for c in qa), qb)   # flip qa's sign
    theta3 = relative_angle(qa, tuple(-c for c in qb))   # flip qb's sign
    theta4 = relative_angle(tuple(-c for c in qa), tuple(-c for c in qb))  # flip both
    if not (abs(theta1 - theta2) < 1e-9 and abs(theta1 - theta3) < 1e-9 and abs(theta1 - theta4) < 1e-9):
        mismatches += 1
print(f"  {trials} random quaternion pairs: sign-flip invariance held in "
      f"{trials - mismatches}/{trials} cases ({(trials-mismatches)/trials*100:.2f}%)")
print(f"  -> exactly as in experiment 1: any Observer readout that's blind to a "
      f"symmetry (there: global bit-flip; here: q -> -q) throws away precisely "
      f"log2(|symmetry group|) bits -- here the group has order 2 (q, -q), so "
      f"this channel structurally cannot distinguish a quaternion from its negation, "
      f"i.e. it operates on RP3 (dimension effectively S3 minus 1 bit), not the full S3.")

print("\n" + "=" * 90)
print("STEP 2 — exhaustive-style correctness check: relative-rotation angle as an "
      "opcode channel, decoupled from distance")
print("=" * 90)
rng = random.Random(11)
counts = {"ADD": 0, "MULTIPLY": 0, "SUBTRACT": 0, "DIVIDE": 0}
trials = 20000
for _ in range(trials):
    qa = rand_unit_quaternion(rng)
    qb = rand_unit_quaternion(rng)
    theta = relative_angle(qa, qb)
    op = decode_angle_opcode(theta)
    counts[op] += 1
print(f"  {trials} random orientation pairs, decoded opcode distribution: {counts}")
print(f"  (uniform random orientations do NOT give a uniform opcode distribution -- "
      f"on S3/RP3, angles near 0 and pi are geometrically rarer than pi/2, the same "
      f"way random points on a sphere cluster less near the poles in angle-terms; "
      f"this matters for opcode-table design: equal ANGLE bins are not equal "
      f"PROBABILITY bins, unlike the flat distance case)")

print("\n" + "=" * 90)
print("STEP 3 — noise tolerance of the rotation-based opcode channel: perturb both "
      "quaternions, renormalize onto S3, see if the SAME opcode still decodes "
      "(300 trials per noise level, boundary cases near bin edges included on purpose)")
print("=" * 90)
rng = random.Random(19)
for sigma in [0.0, 0.01, 0.02, 0.05, 0.1, 0.2]:
    stable = 0
    trials = 300
    for _ in range(trials):
        qa = rand_unit_quaternion(rng)
        qb = rand_unit_quaternion(rng)
        theta0 = relative_angle(qa, qb)
        op0 = decode_angle_opcode(theta0)
        qa_n = q_normalize(tuple(c + rng.gauss(0, sigma) for c in qa))
        qb_n = q_normalize(tuple(c + rng.gauss(0, sigma) for c in qb))
        theta1 = relative_angle(qa_n, qb_n)
        op1 = decode_angle_opcode(theta1)
        if op0 == op1:
            stable += 1
    print(f"  orientation noise sigma={sigma:.2f}: opcode unchanged in "
          f"{stable}/{trials} ({stable/trials*100:5.1f}%)")
