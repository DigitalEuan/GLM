"""
EXPERIMENT 6 — engineering pass: spine as a fixed global reference frame,
hysteresis linkage, ring/graph topology instead of chains, and relative
(radius-scaled) operator zones instead of fixed absolute distances.

Each of the three adjustments is implemented AND tested against the
previous design from experiment 5, head-to-head, on the same task, so the
improvement (or its limits) is measured rather than assumed.
"""
import math
import random
import statistics
from collections import Counter

UNIT = 1.0

# ============================================================================
# 0. THE SPINE — a fixed, invariant reference frame, NOT derived from any
#    cluster's own geometry. Previously "spine" meant "the z-axis through
#    THIS shape's own centre", which is why distance-from-spine went to
#    zero bits on a symmetric shape (the shape was always centred on its
#    own axis by construction). A GLOBAL spine fixed once for the whole
#    scene, independent of where any operand cluster happens to sit,
#    doesn't have that problem: two different clusters at two different
#    places in space now generally sit at two different distances from
#    the SAME line, which is real, non-degenerate information about
#    WHERE something is, not just its own internal symmetry.
# ============================================================================

SPINE_POINT = (0.0, 0.0, 0.0)
SPINE_DIR = (0.0, 0.0, 1.0)  # fixed global axis, independent of any cluster

def distance_from_spine(p):
    # radial distance from the fixed global spine line
    v = tuple(p[i] - SPINE_POINT[i] for i in range(3))
    along = sum(v[i] * SPINE_DIR[i] for i in range(3))
    perp = tuple(v[i] - along * SPINE_DIR[i] for i in range(3))
    return math.sqrt(sum(c * c for c in perp))

def centroid(pts):
    n = len(pts)
    return tuple(sum(p[i] for p in pts) / n for i in range(3))

def radius_of(pts):
    """Max distance from a cluster's own centroid to any of its members —
    the cluster's physical extent, needed for the relative operator-zone
    adjustment (#3)."""
    c = centroid(pts)
    return max(math.dist(c, p) for p in pts)

# ============================================================================
# 1. TOPOLOGY: RING instead of CHAIN
#    A chain (path) is a tree: cutting any single edge disconnects it into
#    two pieces, so the reported "operand value" (component size) breaks
#    under any single lost link. A ring (cycle) with the same UNIT edges
#    is 2-edge-connected: cutting any ONE edge still leaves every node
#    connected via the remaining path around the ring. This is a real,
#    concrete embeddable shape (a regular n-gon with side length UNIT
#    lies exactly in a plane, for any n >= 3, in 3D) — not a hand-wave.
# ============================================================================

def make_ring(n, seed=0):
    """Regular n-gon, side length exactly UNIT, in a randomly oriented
    plane in 3D (so rings for different operands aren't all coplanar)."""
    if n < 3:
        return make_chain_fallback(n, seed)  # n=1,2 have no cycle, fall back
    rng = random.Random(seed)
    circumradius = UNIT / (2 * math.sin(math.pi / n))
    # random orthonormal basis for the ring's plane
    normal = [rng.gauss(0, 1) for _ in range(3)]
    nn = math.sqrt(sum(c * c for c in normal))
    normal = [c / nn for c in normal]
    arbitrary = (1.0, 0.0, 0.0) if abs(normal[0]) < 0.9 else (0.0, 1.0, 0.0)
    u = [arbitrary[i] - normal[i] * sum(arbitrary[k] * normal[k] for k in range(3)) for i in range(3)]
    un = math.sqrt(sum(c * c for c in u))
    u = [c / un for c in u]
    v = [normal[1] * u[2] - normal[2] * u[1],
         normal[2] * u[0] - normal[0] * u[2],
         normal[0] * u[1] - normal[1] * u[0]]
    pts = []
    for i in range(n):
        theta = 2 * math.pi * i / n
        p = tuple(circumradius * math.cos(theta) * u[k] + circumradius * math.sin(theta) * v[k]
                  for k in range(3))
        pts.append(p)
    return pts

def make_chain_fallback(n, seed):
    rng = random.Random(seed)
    pts = [(0.0, 0.0, 0.0)]
    for _ in range(n - 1):
        while True:
            vec = [rng.uniform(-1, 1) for _ in range(3)]
            norm = math.sqrt(sum(c * c for c in vec))
            if norm > 1e-6:
                break
        u = [c / norm for c in vec]
        prev = pts[-1]
        pts.append(tuple(prev[k] + u[k] * UNIT for k in range(3)))
    return pts

def make_chain(n, seed=0):
    return make_chain_fallback(n, seed)

def ring_edges(n):
    return [(i, (i + 1) % n) for i in range(n)]  # cycle, incl wrap edge

def chain_edges(n):
    return [(i, i + 1) for i in range(n - 1)]

# ============================================================================
# TOPOLOGY RESILIENCE TEST: drop each edge independently with prob p
# (simulating a link failing verification because jitter pushed it just
# outside tolerance), then check whether the shape is STILL one connected
# component of the correct size, for RING vs CHAIN.
# ============================================================================

def is_connected(n, surviving_edges):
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
    for i, j in surviving_edges:
        union(i, j)
    roots = {find(i) for i in range(n)}
    return len(roots) == 1

def resilience_test(n, p_drop, trials=2000):
    ring_survive = 0
    chain_survive = 0
    r_edges = ring_edges(n)
    c_edges = chain_edges(n)
    rng = random.Random(42)
    for _ in range(trials):
        r_surv = [e for e in r_edges if rng.random() > p_drop]
        c_surv = [e for e in c_edges if rng.random() > p_drop]
        if is_connected(n, r_surv):
            ring_survive += 1
        if is_connected(n, c_surv):
            chain_survive += 1
    return ring_survive / trials, chain_survive / trials

print("=" * 90)
print("STEP A — TOPOLOGY RESILIENCE: ring vs chain under random single-link dropout")
print("=" * 90)
for n in [3, 5, 8, 12, 20]:
    for p in [0.02, 0.05, 0.10, 0.20]:
        rr, cr = resilience_test(n, p)
        print(f"  n={n:2d} nodes, per-edge dropout p={p:.2f}: "
              f"RING stays connected {rr*100:5.1f}%  vs  CHAIN {cr*100:5.1f}%  "
              f"(ring advantage: +{(rr-cr)*100:5.1f} pts)")

# ============================================================================
# 2. HYSTERESIS LINKAGE — dual-threshold, Canny-style
#    strong band: distance within STRONG_TOL of UNIT -> always linked
#    weak band: distance within WEAK_TOL of UNIT -> only linked if it
#    attaches an orphan (no strong edges yet) to an existing strong
#    cluster; two DIFFERENT already-strong clusters are never merged by a
#    weak edge alone (that would spuriously fuse two different operands).
# ============================================================================

STRONG_TOL = 0.02   # +/-2% of UNIT
WEAK_TOL = 0.15      # +/-15% of UNIT

def cluster_hysteresis(points, strong_tol=STRONG_TOL, weak_tol=WEAK_TOL):
    n = len(points)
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
            return True
        return False

    strong_deg = [0] * n
    strong_edges, weak_edges = [], []
    for i in range(n):
        for j in range(i + 1, n):
            d = math.dist(points[i], points[j])
            rel_err = abs(d - UNIT) / UNIT
            if rel_err <= strong_tol:
                strong_edges.append((i, j))
            elif rel_err <= weak_tol:
                weak_edges.append((i, j))

    for i, j in strong_edges:
        union(i, j)
        strong_deg[i] += 1
        strong_deg[j] += 1

    # weak edges only allowed to attach an orphan to an existing strong
    # cluster, never to bridge two distinct non-trivial strong clusters
    changed = True
    while changed:
        changed = False
        for i, j in weak_edges:
            ri, rj = find(i), find(j)
            if ri == rj:
                continue
            size_i = sum(1 for x in range(n) if find(x) == ri)
            size_j = sum(1 for x in range(n) if find(x) == rj)
            i_is_orphan = (strong_deg[i] == 0 and size_i == 1)
            j_is_orphan = (strong_deg[j] == 0 and size_j == 1)
            if i_is_orphan and not j_is_orphan:
                union(i, j); changed = True
            elif j_is_orphan and not i_is_orphan:
                union(i, j); changed = True
            # if both orphans or both already-established clusters: skip

    clusters = {}
    for i in range(n):
        clusters.setdefault(find(i), []).append(i)
    return list(clusters.values())

def cluster_naive(points, tol=0.02):
    """The old exp5 method: single tolerance band, no hysteresis."""
    n = len(points)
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
    for i in range(n):
        for j in range(i + 1, n):
            d = math.dist(points[i], points[j])
            if abs(d - UNIT) / UNIT <= tol:
                union(i, j)
    clusters = {}
    for i in range(n):
        clusters.setdefault(find(i), []).append(i)
    return list(clusters.values())

def jitter_points(pts, sigma, seed):
    rng = random.Random(seed)
    return [tuple(c + rng.gauss(0, sigma) for c in p) for p in pts]

print("\n" + "=" * 90)
print("STEP B — HYSTERESIS vs NAIVE single-threshold clustering, ring operand n=8, "
      "under increasing jitter (300 trials/level)")
print("=" * 90)
for sigma in [0.0, 0.005, 0.01, 0.02, 0.03, 0.05]:
    naive_ok, hyst_ok = 0, 0
    trials = 300
    for t in range(trials):
        base = make_ring(8, seed=t)
        pts = jitter_points(base, sigma, seed=t + 9999)
        naive_clusters = cluster_naive(pts)
        hyst_clusters = cluster_hysteresis(pts)
        if len(naive_clusters) == 1 and len(naive_clusters[0]) == 8:
            naive_ok += 1
        if len(hyst_clusters) == 1 and len(hyst_clusters[0]) == 8:
            hyst_ok += 1
    print(f"  jitter sigma={sigma:.3f} UNIT: NAIVE correct={naive_ok/trials*100:5.1f}%  "
          f"HYSTERESIS correct={hyst_ok/trials*100:5.1f}%")

# ============================================================================
# 3. RELATIVE (VORONOI-STYLE) OPERATOR ZONES vs FIXED ABSOLUTE ZONES
#    Old table: opcode = round(centroid_distance / UNIT), fixed bands
#    5,6,7,8. New table: opcode = round(centroid_distance / max(radius_A,
#    radius_B)), same bands 5,6,7,8 but measured relative to how big the
#    operand shapes actually are.
# ============================================================================

OLD_TABLE = {5: "ADD", 6: "MULTIPLY", 7: "SUBTRACT", 8: "DIVIDE"}
NEW_TABLE = {5: "ADD", 6: "MULTIPLY", 7: "SUBTRACT", 8: "DIVIDE"}

def place_two_rings(na, nb, opcode_mult, use_relative, seed=0):
    rng = random.Random(seed)
    ring_a = make_ring(na, seed=seed * 2)
    ring_b = make_ring(nb, seed=seed * 2 + 1)
    ra = radius_of(ring_a)
    rb = radius_of(ring_b)
    gap = opcode_mult * (max(ra, rb) if use_relative else UNIT)
    direction = [rng.uniform(-1, 1) for _ in range(3)]
    norm = math.sqrt(sum(c * c for c in direction))
    direction = [c / norm for c in direction]
    ctr_a = centroid(ring_a)
    ctr_b_target = tuple(ctr_a[i] + direction[i] * gap for i in range(3))
    ctr_b_actual = centroid(ring_b)
    ring_b = [tuple(p[i] - ctr_b_actual[i] + ctr_b_target[i] for i in range(3)) for p in ring_b]
    return ring_a, ring_b, ra, rb

def decode_opcode(ring_a, ring_b, ra, rb, use_relative):
    d = math.dist(centroid(ring_a), centroid(ring_b))
    denom = max(ra, rb) if use_relative else UNIT
    mult = round(d / denom)
    table = NEW_TABLE if use_relative else OLD_TABLE
    return table.get(mult), mult

def full_scene_check(na, nb, opcode_mult, use_relative, seed=0):
    ring_a, ring_b, ra, rb = place_two_rings(na, nb, opcode_mult, use_relative, seed)
    all_pts = ring_a + ring_b
    # run REAL cluster detection on the merged point set - this is what
    # catches physical overlap: if ring A and ring B's bodies intersect
    # in space, some cross-cluster pairs will accidentally land within
    # UNIT distance of each other and get unioned into one component.
    clusters = cluster_naive(all_pts, tol=0.02)
    d = math.dist(centroid(ring_a), centroid(ring_b))
    denom = max(ra, rb) if use_relative else UNIT
    mult = round(d / denom)
    table = NEW_TABLE if use_relative else OLD_TABLE
    op = table.get(mult)
    two_clean_clusters = (len(clusters) == 2 and
                          sorted(len(c) for c in clusters) == sorted([na, nb]))
    return two_clean_clusters, op, len(clusters), ra, rb, d

print("\n" + "=" * 90)
print("STEP C — FIXED-ABSOLUTE vs RELATIVE-RADIUS operator zones, as operand size scales up "
      "(now checking REAL cluster detection on the merged scene, not just the intended label)")
print("=" * 90)
for n_size in [2, 4, 6, 8, 10, 14, 18, 22, 26, 30]:
    ok_old, op_old, nclust_old, ra_o, rb_o, d_o = full_scene_check(
        n_size, n_size, opcode_mult=5, use_relative=False, seed=n_size)
    ok_new, op_new, nclust_new, ra_n, rb_n, d_n = full_scene_check(
        n_size, n_size, opcode_mult=5, use_relative=True, seed=n_size)
    print(f"  n={n_size:2d}/ring, radius~{ra_o:.2f} UNIT | "
          f"OLD-ABSOLUTE: gap={d_o:.2f} clusters_found={nclust_old} "
          f"clean_operands={'YES' if ok_old else 'NO -- OVERLAP/MERGED'} op={op_old}  |  "
          f"NEW-RELATIVE: gap={d_n:.2f} clusters_found={nclust_new} "
          f"clean_operands={'YES' if ok_new else 'NO -- OVERLAP/MERGED'} op={op_new}")

print("\n" + "=" * 90)
print("STEP C (statistical) — failure RATE over many random orientations, "
      "not a single anecdotal seed")
print("=" * 90)
for n_size in [10, 14, 18, 22, 26, 30]:
    old_fail, new_fail = 0, 0
    trials = 200
    for t in range(trials):
        ok_old, _, _, _, _, _ = full_scene_check(n_size, n_size, 5, False, seed=t * 1000 + n_size)
        ok_new, _, _, _, _, _ = full_scene_check(n_size, n_size, 5, True, seed=t * 1000 + n_size)
        if not ok_old:
            old_fail += 1
        if not ok_new:
            new_fail += 1
    print(f"  n={n_size:2d}/ring ({trials} random orientations): "
          f"OLD-ABSOLUTE overlap/merge failure rate = {old_fail/trials*100:5.1f}%  |  "
          f"NEW-RELATIVE failure rate = {new_fail/trials*100:5.1f}%")
