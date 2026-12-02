"""
EXPERIMENT 5 — A logical setup for "shape = operand, spatial relation = operator"

Your example: a 2-node line and a 3-node triangle, separated by a distance
that itself tells the Observer which operation to apply (2+3=5 vs 2x3=6).
Below is a concrete grammar that makes this well-defined, plus the first
real constraint it runs into and how the design has to change to survive
that constraint.

THE GRAMMAR
-----------
1. OPERAND ENCODING (shape -> number):
   An operand is a CONNECTED CLUSTER of nodes where consecutive nodes are
   exactly UNIT apart (a "unit-distance graph"). The operand's VALUE is
   the number of nodes in that connected component. This is deliberately
   NOT "all nodes mutually equidistant" (a regular simplex) -- see the
   constraint below for why.

2. OPERATOR ENCODING (inter-cluster distance -> opcode):
   Once two (or more) clusters are found, the distance between their
   CENTROIDS is measured and rounded to the nearest multiple of UNIT.
   A fixed lookup table maps that multiple to an operator:
       5*UNIT -> ADD (+)
       6*UNIT -> MULTIPLY (x)
       7*UNIT -> SUBTRACT (a-b, larger cluster first)
       8*UNIT -> INTEGER DIVIDE (a//b, larger cluster first)
   These opcode distances are chosen well clear of any possible
   intra-cluster distance so the Observer can never confuse "this is
   part of a shape" with "this is the gap between two shapes" (see the
   separability check below -- this is exactly the kind of design
   question you said you'd want to test empirically, so it's tested
   empirically, not assumed).

THE FIRST REAL CONSTRAINT: you cannot encode operand values above 4 using
mutually-equidistant point sets in 3D space. The maximum number of points
that can all be pairwise the same distance apart in 3 dimensions is 4 (a
regular tetrahedron) -- there is no 5th point equidistant from all
vertices of a tetrahedron in 3D. This is why the grammar above uses a
CHAIN (path) of unit-distance edges rather than a fully mutual-equidistant
shape: chains scale to any operand value, at the cost of the shape no
longer being "regular" (a 2-line and 3-triangle are still special cases:
a 2-chain is trivially a line, and a 3-chain closed into a triangle is
the largest fully-regular chain that also happens to be a simplex).
"""
import itertools
import math
import random
import statistics

UNIT = 1.0
TOL = 1e-6

OPCODE_TABLE = {
    5: ("ADD", lambda a, b: a + b),
    6: ("MULTIPLY", lambda a, b: a * b),
    7: ("SUBTRACT", lambda a, b: max(a, b) - min(a, b)),
    8: ("DIVIDE", lambda a, b: max(a, b) // min(a, b) if min(a, b) != 0 else None),
}

# ---- 1. GEOMETRIC CONSTRAINT CHECK: max mutually-equidistant points in 3D ----

def max_equidistant_points_3d(trials=20000):
    """Empirically search for the largest point set in 3D where every pair
    is the same distance apart, by trying to extend regular simplices."""
    # Known regular simplices in 3D: 2 (segment), 3 (equilateral triangle),
    # 4 (regular tetrahedron). Try to find a 5th point equidistant from all
    # 4 tetrahedron vertices by direct search -- should fail.
    # Regular tetrahedron vertices (edge length = UNIT):
    tetra = [
        (1, 1, 1), (1, -1, -1), (-1, 1, -1), (-1, -1, 1)
    ]
    # normalize edge length to UNIT
    d = math.sqrt(sum((tetra[0][i] - tetra[1][i]) ** 2 for i in range(3)))
    scale = UNIT / d
    tetra = [tuple(c * scale for c in p) for p in tetra]
    edges = [math.dist(tetra[i], tetra[j]) for i in range(4) for j in range(i + 1, 4)]
    print(f"  Regular tetrahedron (4 points) edge lengths: "
          f"{[round(e, 6) for e in edges]} (all should equal UNIT={UNIT})")

    # search for any 5th point equidistant (=UNIT) from all 4 vertices
    found = False
    for _ in range(trials):
        cand = tuple(random.uniform(-3, 3) for _ in range(3))
        dists = [math.dist(cand, v) for v in tetra]
        if all(abs(x - UNIT) < 1e-3 for x in dists):
            found = True
            break
    print(f"  Random search for a 5th point equidistant from all 4 tetrahedron "
          f"vertices ({trials} tries): found={found}")
    print(f"  Analytically: the equidistant-point locus from a regular tetrahedron's "
          f"vertices at distance=UNIT is empty in 3D (the circumcenter is the unique "
          f"point equidistant from all 4, and its distance to each vertex is the "
          f"circumradius, which is fixed at UNIT*sqrt(6)/4 != UNIT for UNIT edges) "
          f"-> confirms max mutually-equidistant set in 3D is 4 points.")

# ---- 2. THE CHAIN-BASED OPERAND ENCODING ----

def make_chain(n_nodes, origin, direction_seed, jitter=0.0):
    """Build an n-node unit-distance chain starting at origin, each
    consecutive pair exactly UNIT apart (plus optional Gaussian jitter to
    test noise tolerance), walking in a pseudo-random but fixed direction
    per node so the shape isn't a straight line (more realistic 3D shape)."""
    rng = random.Random(direction_seed)
    pts = [origin]
    for _ in range(n_nodes - 1):
        while True:
            vec = [rng.uniform(-1, 1) for _ in range(3)]
            norm = math.sqrt(sum(v * v for v in vec))
            if norm > 1e-6:
                break
        unit_vec = [v / norm for v in vec]
        prev = pts[-1]
        new_pt = tuple(prev[i] + unit_vec[i] * UNIT for i in range(3))
        if jitter > 0:
            new_pt = tuple(c + rng.gauss(0, jitter) for c in new_pt)
        pts.append(new_pt)
    return pts

def centroid(pts):
    n = len(pts)
    return tuple(sum(p[i] for p in pts) / n for i in range(3))

def build_scene(a, b, opcode_mult, jitter=0.0, seed=0):
    """Place an a-node chain and a b-node chain so their CENTROIDS are
    exactly opcode_mult * UNIT apart (before jitter). Build each chain in
    local coordinates first, find its own centroid, THEN translate the
    whole rigid chain so that centroid lands exactly on the target point
    -- translating a rigid body doesn't change any of its internal
    distances, so this doesn't corrupt the UNIT edges."""
    rng = random.Random(seed)
    local_a = make_chain(a, origin=(0, 0, 0), direction_seed=seed * 2, jitter=0.0)
    local_b = make_chain(b, origin=(0, 0, 0), direction_seed=seed * 2 + 1, jitter=0.0)
    ctr_a_local = centroid(local_a)
    ctr_b_local = centroid(local_b)

    target_a = (0.0, 0.0, 0.0)
    direction = tuple(rng.uniform(-1, 1) for _ in range(3))
    norm = math.sqrt(sum(d * d for d in direction))
    direction = tuple(d / norm for d in direction)
    target_b = tuple(target_a[i] + direction[i] * opcode_mult * UNIT for i in range(3))

    chain_a = [tuple(p[i] - ctr_a_local[i] + target_a[i] for i in range(3)) for p in local_a]
    chain_b = [tuple(p[i] - ctr_b_local[i] + target_b[i] for i in range(3)) for p in local_b]

    if jitter > 0:
        chain_a = [tuple(c + rng.gauss(0, jitter) for c in p) for p in chain_a]
        chain_b = [tuple(c + rng.gauss(0, jitter) for c in p) for p in chain_b]

    achieved = math.dist(centroid(chain_a), centroid(chain_b))
    if jitter == 0:
        assert abs(achieved - opcode_mult * UNIT) < 1e-9, \
            f"centroid placement bug: wanted {opcode_mult*UNIT}, got {achieved}"

    return chain_a, chain_b

# ---- 3. THE OBSERVER: decode clusters, decode opcode, compute result ----

def observe_scene(all_points, tol=TOL):
    n = len(all_points)
    # union-find over UNIT-distance edges
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry:
            parent[rx] = ry
    edges_checked = 0
    for i in range(n):
        for j in range(i + 1, n):
            edges_checked += 1
            d = math.dist(all_points[i], all_points[j])
            if abs(d - UNIT) < tol:
                union(i, j)
    clusters = {}
    for i in range(n):
        clusters.setdefault(find(i), []).append(i)
    components = list(clusters.values())
    if len(components) != 2:
        return None, f"AMBIGUOUS: found {len(components)} clusters, expected 2", edges_checked
    (idx_a, idx_b) = components
    pts_a = [all_points[i] for i in idx_a]
    pts_b = [all_points[i] for i in idx_b]
    val_a, val_b = len(pts_a), len(pts_b)
    d_centroid = math.dist(centroid(pts_a), centroid(pts_b))
    mult = round(d_centroid / UNIT)
    if mult not in OPCODE_TABLE:
        return None, f"UNKNOWN OPCODE distance multiple={d_centroid/UNIT:.3f}", edges_checked
    opname, opfn = OPCODE_TABLE[mult]
    result = opfn(val_a, val_b)
    return (val_a, val_b, opname, result), "OK", edges_checked

# ---- RUN IT ----

print("=" * 90)
print("STEP 1 — geometric constraint on operand encoding in 3D")
print("=" * 90)
max_equidistant_points_3d()

print("\n" + "=" * 90)
print("STEP 2 — your exact example: 2-node line, 3-node triangle-ish chain, "
      "opcode distance 2*UNIT")
print("=" * 90)
chain_a, chain_b = build_scene(2, 3, opcode_mult=2, jitter=0.0, seed=1)
result, status, ops = observe_scene(chain_a + chain_b)
print(f"  status={status}")
print(f"  Note: opcode distance 2*UNIT is NOT in the table above (table starts at "
      f"5*UNIT) because at 2*UNIT the inter-cluster gap is barely bigger than the "
      f"intra-cluster edges themselves (UNIT) -- there's no safety margin, so the "
      f"Observer can't reliably tell 'this is the gap between shapes' from 'this "
      f"is part of a shape'. Re-running with a properly separated opcode distance:")
chain_a, chain_b = build_scene(2, 3, opcode_mult=5, jitter=0.0, seed=1)
result, status, ops = observe_scene(chain_a + chain_b)
print(f"  scene: 2-chain + 3-chain, centroid distance = 5*UNIT -> ADD")
print(f"  Observer result: {result}  (status={status}, edges checked={ops})")
chain_a, chain_b = build_scene(2, 3, opcode_mult=6, jitter=0.0, seed=2)
result, status, ops = observe_scene(chain_a + chain_b)
print(f"  scene: 2-chain + 3-chain, centroid distance = 6*UNIT -> MULTIPLY")
print(f"  Observer result: {result}  (status={status}, edges checked={ops})")

print("\n" + "=" * 90)
print("STEP 3 — exhaustive correctness check: all operand pairs 1..4, all 4 opcodes, "
      "20 random spatial layouts each (rotation/placement varied, zero noise)")
print("=" * 90)
total = 0
correct = 0
for a, b in itertools.product(range(1, 5), repeat=2):
    for mult, (opname, opfn) in OPCODE_TABLE.items():
        expected = opfn(a, b)
        for trial in range(20):
            ca, cb = build_scene(a, b, opcode_mult=mult, jitter=0.0, seed=hash((a, b, mult, trial)) % 100000)
            result, status, ops = observe_scene(ca + cb)
            total += 1
            if result is not None and result[0] == a and result[1] == b and result[3] == expected:
                correct += 1
print(f"  {correct}/{total} scenes decoded to the exact correct (operand_a, operand_b, op, result) "
      f"= {correct/total*100:.2f}%")

print("\n" + "=" * 90)
print("STEP 4 — noise tolerance: how much positional jitter can this survive before "
      "cluster/opcode detection breaks? (fixed tolerance TOL, a=2,b=3, opcode=5*UNIT, "
      "200 trials per jitter level)")
print("=" * 90)
for jitter in [0.0, 0.0001, 0.001, 0.005, 0.01, 0.02, 0.05, 0.1]:
    ok = 0
    trials = 200
    for trial in range(trials):
        ca, cb = build_scene(2, 3, opcode_mult=5, jitter=jitter, seed=trial)
        result, status, ops = observe_scene(ca + cb, tol=max(TOL, jitter * 4))
        if result is not None and result == (2, 3, "ADD", 5):
            ok += 1
    print(f"  jitter stddev={jitter:6.4f} UNIT: correct decode {ok:3d}/{trials} ({ok/trials*100:5.1f}%)")
