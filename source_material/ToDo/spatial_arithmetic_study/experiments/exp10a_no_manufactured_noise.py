"""
EXPERIMENT 10a — remove the noise that was never really there.

Every jitter level tested in spatial_arithmetic.py (0.01, 0.02 * UNIT) was
a number I chose, not a measurement of anything real. This is pure
software: positions are computed by sqrt/sin/cos and read back by the
same process, with no sensor, no transmission channel, no physical
measurement anywhere in between. The real noise floor, measured directly
in the previous step, is ~5e-15 -- twelve orders of magnitude below
anything tested so far.

So: strip out hysteresis and the fragment-merge pass entirely (they were
built to survive noise this system doesn't have), use one tight
tolerance matched to actual float precision, and confirm this is not
just "good enough" but the RIGHT default -- with far simpler code.
"""
import math
import random

UNIT = 1.0
EXACT_TOL = 1e-9  # matched to real float precision (~5e-15), not to an invented noise budget

OPCODE_TABLE = {
    3: ("ADD", lambda a, b: a + b),
    4: ("MULTIPLY", lambda a, b: a * b),
    5: ("SUBTRACT", lambda a, b: max(a, b) - min(a, b)),
    6: ("DIVIDE", lambda a, b: max(a, b) // min(a, b) if min(a, b) else None),
}


def make_ring(n, seed=0):
    rng = random.Random(seed)
    circumradius = UNIT / (2 * math.sin(math.pi / n))
    normal = [rng.gauss(0, 1) for _ in range(3)]
    nn = math.sqrt(sum(c * c for c in normal)); normal = [c / nn for c in normal]
    arb = (1.0, 0.0, 0.0) if abs(normal[0]) < 0.9 else (0.0, 1.0, 0.0)
    u = [arb[i] - normal[i] * sum(arb[k] * normal[k] for k in range(3)) for i in range(3)]
    un = math.sqrt(sum(c * c for c in u)); u = [c / un for c in u]
    v = [normal[1]*u[2]-normal[2]*u[1], normal[2]*u[0]-normal[0]*u[2], normal[0]*u[1]-normal[1]*u[0]]
    return [tuple(circumradius*math.cos(2*math.pi*i/n)*u[k] + circumradius*math.sin(2*math.pi*i/n)*v[k]
                  for k in range(3)) for i in range(n)]

def centroid(pts):
    n = len(pts)
    return tuple(sum(p[i] for p in pts) / n for i in range(3))

def radius_of(pts):
    if len(pts) == 1:
        return 0.0
    c = centroid(pts)
    return max(math.dist(c, p) for p in pts)

def cluster_simple(points, tol=EXACT_TOL):
    """No hysteresis, no merge pass -- just union-find on one tight
    tolerance band. This is ALL that's needed once there's no real noise."""
    n = len(points)
    parent = list(range(n))
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry: parent[rx] = ry
    for i in range(n):
        for j in range(i + 1, n):
            if abs(math.dist(points[i], points[j]) - UNIT) <= tol:
                union(i, j)
    clusters = {}
    for i in range(n):
        clusters.setdefault(find(i), []).append(i)
    return list(clusters.values())

def build_scene(a, b, operator, seed=0):
    mult = next(m for m, (name, _) in OPCODE_TABLE.items() if name == operator)
    rng = random.Random(seed)
    shape_a = make_ring(max(a, 3), seed=seed*2) if a >= 3 else [(0.,0.,0.)]*a
    shape_b = make_ring(max(b, 3), seed=seed*2+1) if b >= 3 else [(0.,0.,0.)]*b
    ra, rb = radius_of(shape_a), radius_of(shape_b)
    gap = mult * max(ra, rb, UNIT)
    direction = [rng.uniform(-1, 1) for _ in range(3)]
    norm = math.sqrt(sum(c*c for c in direction)); direction = [c/norm for c in direction]
    ctr_a, ctr_b = centroid(shape_a), centroid(shape_b)
    target_b = tuple(direction[i]*gap for i in range(3))
    pts_a = [tuple(p[i]-ctr_a[i] for i in range(3)) for p in shape_a]
    pts_b = [tuple(p[i]-ctr_b[i]+target_b[i] for i in range(3)) for p in shape_b]
    return pts_a + pts_b

def observe(points):
    clusters = cluster_simple(points)
    if len(clusters) != 2:
        return {"ok": False, "reason": f"expected 2 clusters, found {len(clusters)}"}
    idx_a, idx_b = clusters
    pts_a, pts_b = [points[i] for i in idx_a], [points[i] for i in idx_b]
    val_a, val_b = len(pts_a), len(pts_b)
    ra, rb = radius_of(pts_a), radius_of(pts_b)
    d = math.dist(centroid(pts_a), centroid(pts_b))
    mult = round(d / max(ra, rb, UNIT))
    if mult not in OPCODE_TABLE:
        return {"ok": False, "reason": f"unrecognised opcode ratio={d/max(ra,rb,UNIT):.3f}"}
    opname, opfn = OPCODE_TABLE[mult]
    return {"ok": True, "a": val_a, "b": val_b, "operator": opname, "result": opfn(val_a, val_b)}

print("=== exhaustive correctness, ZERO manufactured noise, tight exact tolerance, no hysteresis ===")
total, correct = 0, 0
for a in range(3, 16):
    for b in range(3, 16):
        for op in ["ADD", "MULTIPLY", "SUBTRACT", "DIVIDE"]:
            expected = OPCODE_TABLE[next(m for m,(n,_) in OPCODE_TABLE.items() if n==op)][1](a, b)
            for trial in range(10):
                seed = hash((a, b, op, trial)) % 1_000_000
                pts = build_scene(a, b, op, seed=seed)
                r = observe(pts)
                total += 1
                if r.get("ok") and r["a"]==a and r["b"]==b and r["operator"]==op and r["result"]==expected:
                    correct += 1
print(f"{correct}/{total} correct = {correct/total*100:.4f}%")
print(f"(code complexity: no hysteresis, no fragment-merge pass, one union-find loop -- "
      f"~40 lines removed for free once the invented noise source was removed)")
