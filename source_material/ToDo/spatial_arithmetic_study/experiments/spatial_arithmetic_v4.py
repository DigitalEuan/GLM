#!/usr/bin/env python3
"""
Spatial Arithmetic v4 — Full arithmetic engine with parity encoding,
agglomerative nesting, and fractional binding.

Key changes from v3:
  1. PARITY ENCODING: sign via node count parity (even=positive, odd=negative)
     → 100% robust for ALL n, no chirality needed
  2. AGGLOMERATIVE NESTING: closest shapes evaluated first
     → distance = precedence, natural spatial expression parsing
  3. FRACTIONAL BINDING: two-pass observer with fraction detection
     → exact rational arithmetic throughout
  4. PURE COMPUTATION, no noise engineering
"""

import math
import random
from fractions import Fraction
from typing import List, Tuple, Dict, Union

UNIT = 1.0
EXACT_TOL = 1e-9
BASE_NODES = 4  # minimum nodes for non-planar cycle


# ═══════════════════════════════════════════════════════════════════════
# 3D GEOMETRY — NON-PLANAR UNIT-DISTANCE CYCLES
# ═══════════════════════════════════════════════════════════════════════

_FREQ_MAP = {}


def make_3d_cycle(n, seed=0):
    """Non-planar unit-distance cycle. No handedness needed (parity encodes sign)."""
    if n < 1: n = 1
    if n < 4:
        R = UNIT / (2 * math.sin(math.pi / max(n, 1)))
        return [(R*math.cos(2*math.pi*i/max(n,1)),
                 R*math.sin(2*math.pi*i/max(n,1)), 0.0) for i in range(max(n,1))]

    freq = 2
    for f in [3, 5, 7, 2]:
        if math.gcd(f, n) == 1: freq = f; break
    _FREQ_MAP[n] = freq

    z_raw = [math.cos(freq * 2*math.pi*i/n) +
             0.7 * math.sin(freq * 2*math.pi*i/n + math.pi/3)
             for i in range(n)]
    max_dz = max(abs(z_raw[(i+1)%n] - z_raw[i]) for i in range(n))
    z_amp = 0.95 * UNIT / max_dz
    z = [z_amp * z_raw[i] for i in range(n)]
    dz = [z[(i+1)%n] - z[i] for i in range(n)]

    def total_dtheta(R):
        t = 0.0
        for i in range(n):
            arg = 1 - (1 - dz[i]**2) / (2*R*R)
            if abs(arg) > 1: return float('inf')
            t += math.acos(arg)
        return t

    R_lo = max(math.sqrt(max(1-d*d, 0.01)/4) + 0.01 for d in dz)
    R_hi = 10.0
    if total_dtheta(R_lo) > 2*math.pi:
        z_amp *= 0.5
        z = [z_amp * z_raw[i] for i in range(n)]
        dz = [z[(i+1)%n] - z[i] for i in range(n)]
        R_lo = max(math.sqrt(max(1-d*d, 0.01)/4) + 0.01 for d in dz)
    for _ in range(200):
        R_mid = (R_lo + R_hi) / 2
        if total_dtheta(R_mid) > 2*math.pi: R_lo = R_mid
        else: R_hi = R_mid
    R = (R_lo + R_hi) / 2
    thetas = [0.0]
    for i in range(n-1):
        arg = max(-1, min(1, 1 - (1 - dz[i]**2) / (2*R*R)))
        thetas.append(thetas[-1] + math.acos(arg))
    return [(R*math.cos(thetas[i]), R*math.sin(thetas[i]), z[i]) for i in range(n)]


def centroid(pts):
    n = len(pts)
    return tuple(sum(p[i] for p in pts)/n for i in range(3))


def radius_of(pts):
    if len(pts) <= 1: return 0.0
    c = centroid(pts)
    return max(math.dist(c, p) for p in pts)


# ═══════════════════════════════════════════════════════════════════════
# CLUSTER DETECTION & RECONSTRUCTION
# ═══════════════════════════════════════════════════════════════════════

def cluster_detect(points, tol=EXACT_TOL):
    n = len(points)
    parent = list(range(n))
    def find(x):
        while parent[x] != x: parent[x] = parent[parent[x]]; x = parent[x]
        return x
    def union(x, y):
        rx, ry = find(x), find(y)
        if rx != ry: parent[rx] = ry
    for i in range(n):
        for j in range(i+1, n):
            if abs(math.dist(points[i], points[j]) - UNIT) <= tol:
                union(i, j)
    clusters = {}
    for i in range(n): clusters.setdefault(find(i), []).append(i)
    return list(clusters.values())


def reorder_to_cycle(points, cluster_indices):
    pts = [points[i] for i in cluster_indices]
    n = len(pts)
    if n <= 2: return pts
    adj = [[] for _ in range(n)]
    for i in range(n):
        for j in range(i+1, n):
            if abs(math.dist(pts[i], pts[j]) - UNIT) <= EXACT_TOL:
                adj[i].append(j); adj[j].append(i)
    visited = [False]*n; order = [0]; visited[0] = True
    for _ in range(n-1):
        cur = order[-1]
        for nb in adj[cur]:
            if not visited[nb]:
                order.append(nb); visited[nb] = True; break
    return [pts[i] for i in order]


# ═══════════════════════════════════════════════════════════════════════
# PARITY ENCODING — SIGN VIA NODE COUNT PARITY
# ═══════════════════════════════════════════════════════════════════════

def encode_operand(value, seed=0):
    """
    Encode signed integer via parity:
      positive: n = 2*|value| + BASE_NODES (even offset)
      negative: n = 2*|value| + BASE_NODES + 1 (odd offset)
    No chirality needed — 100% robust for all values.
    """
    mag = abs(value)
    n = 2 * mag + BASE_NODES
    if value < 0:
        n += 1
    return make_3d_cycle(n, seed=seed)


def decode_operand(pts):
    """Decode via parity. No PCA, no DFT, no calibration."""
    n = len(pts)
    if n < BASE_NODES: return 0
    mag = (n - BASE_NODES) // 2
    sign = 1 if (n - BASE_NODES) % 2 == 0 else -1
    return sign * mag


# ═══════════════════════════════════════════════════════════════════════
# OPERATOR TABLE — DISTANCE = PRECEDENCE
# ═══════════════════════════════════════════════════════════════════════

# Closer shapes evaluate first (lower distance = higher precedence)
# MULTIPLY at 3× (evaluated before ADD at 4×)
OPCODE_TABLE = {
    3: ("MULTIPLY",  lambda a, b: a * b),
    4: ("ADD",       lambda a, b: a + b),
    5: ("SUBTRACT",  lambda a, b: a - b),
    6: ("DIVIDE",    lambda a, b: Fraction(a, b) if b != 0 else None),
}

OPCODE_BY_NAME = {name: mult for mult, (name, _) in OPCODE_TABLE.items()}

# Fractional binding distance range
FRACTION_BIND_MIN = 1.2  # minimum ratio for fraction binding
FRACTION_BIND_MAX = 2.5  # maximum ratio for fraction binding


# ═══════════════════════════════════════════════════════════════════════
# SCENE CONSTRUCTION
# ═══════════════════════════════════════════════════════════════════════

def build_scene(a, b, operator, seed=0):
    """Build a two-operand scene."""
    mult = OPCODE_BY_NAME[operator] if isinstance(operator, str) else operator
    rng = random.Random(seed)
    sa = encode_operand(a, seed=seed*2)
    sb = encode_operand(b, seed=seed*2+1)
    ra, rb = radius_of(sa), radius_of(sb)
    gap = mult * max(ra, rb, UNIT)
    ca, cb = centroid(sa), centroid(sb)
    d = [rng.uniform(-1,1) for _ in range(3)]
    nm = math.sqrt(sum(x*x for x in d)); d = [x/nm for x in d]
    tb = tuple(d[i]*gap for i in range(3))
    pa = [tuple(p[i]-ca[i] for i in range(3)) for p in sa]
    pb = [tuple(p[i]-cb[i]+tb[i] for i in range(3)) for p in sb]
    return pa + pb


def build_fraction(numerator, denominator, seed=0):
    """Build a fractional operand: two shapes at binding distance."""
    sa = encode_operand(numerator, seed=seed*2)
    sb = encode_operand(denominator, seed=seed*2+1)
    ra, rb = radius_of(sa), radius_of(sb)
    # Binding distance: 1.8× max radius (between FRACTION_BIND_MIN and MAX)
    gap = 1.8 * max(ra, rb, UNIT)
    rng = random.Random(seed)
    ca, cb = centroid(sa), centroid(sb)
    d = [rng.uniform(-1,1) for _ in range(3)]
    nm = math.sqrt(sum(x*x for x in d)); d = [x/nm for x in d]
    tb = tuple(d[i]*gap for i in range(3))
    pa = [tuple(p[i]-ca[i] for i in range(3)) for p in sa]
    pb = [tuple(p[i]-cb[i]+tb[i] for i in range(3)) for p in sb]
    return pa + pb


def build_expression(operands, seed=0):
    """
    Build a multi-operand expression scene.
    operands: list of values (int or Fraction) and operators (strings)
    Example: [3, "ADD", 4, "MULTIPLY", 5] → 3 + 4 * 5
    """
    if len(operands) < 3:
        return []

    # Parse into (value, operator) pairs
    values = [operands[i] for i in range(0, len(operands), 2)]
    operators = [operands[i] for i in range(1, len(operands), 2)]

    # Build shapes for each value
    all_pts = []
    rng = random.Random(seed)

    for idx, val in enumerate(values):
        if isinstance(val, Fraction):
            shape = build_fraction(val.numerator, val.denominator, seed=seed*10+idx)
        else:
            shape = encode_operand(val, seed=seed*10+idx)

        # Place at a random position
        rng_i = random.Random(seed*10+idx)
        offset = [rng_i.uniform(-20, 20) for _ in range(3)]
        c = centroid(shape)
        placed = [tuple(p[i]-c[i]+offset[i] for i in range(3)) for p in shape]
        all_pts.extend(placed)

    return all_pts


# ═══════════════════════════════════════════════════════════════════════
# OBSERVER — TWO-PASS WITH FRACTIONAL BINDING
# ═══════════════════════════════════════════════════════════════════════

def observe_scene(points):
    """Decode a two-operand scene."""
    clusters = cluster_detect(points)
    if len(clusters) != 2:
        return {"ok": False, "reason": f"{len(clusters)} clusters"}

    oa = reorder_to_cycle(points, clusters[0])
    ob = reorder_to_cycle(points, clusters[1])
    va, vb = decode_operand(oa), decode_operand(ob)
    ra, rb = radius_of(oa), radius_of(ob)
    d = math.dist(centroid(oa), centroid(ob))
    ratio = d / max(ra, rb, UNIT)
    mult = round(ratio)
    if mult not in OPCODE_TABLE:
        return {"ok": False, "reason": f"bad ratio {ratio:.2f}"}
    opname, opfn = OPCODE_TABLE[mult]
    result = opfn(va, vb)
    return {"ok": True, "a": va, "b": vb, "operator": opname, "result": result}


def observe_expression(points):
    """
    Two-pass observer:
    Pass 1: Cluster detection, decode all shapes, detect fractional bindings
    Pass 2: Agglomerative evaluation (closest pair first)
    """
    clusters = cluster_detect(points)
    if len(clusters) < 2:
        return {"ok": False, "reason": f"need >= 2 clusters, got {len(clusters)}"}

    # Pass 1: Decode all shapes
    shapes = []
    for cl in clusters:
        ordered = reorder_to_cycle(points, cl)
        val = decode_operand(ordered)
        shapes.append({
            'val': val,
            'ctr': centroid(ordered),
            'rad': radius_of(ordered)
        })

    # Pass 1b: Detect fractional bindings
    bound_pairs = []
    used = set()
    for i in range(len(shapes)):
        for j in range(i+1, len(shapes)):
            d = math.dist(shapes[i]['ctr'], shapes[j]['ctr'])
            ratio = d / max(shapes[i]['rad'], shapes[j]['rad'], UNIT)
            if FRACTION_BIND_MIN <= ratio <= FRACTION_BIND_MAX:
                bound_pairs.append((i, j))
                used.add(i); used.add(j)

    # Build final operand list
    final = []
    for i, j in bound_pairs:
        num, den = shapes[i]['val'], shapes[j]['val']
        frac_val = Fraction(num, den) if den != 0 else Fraction(0)
        new_ctr = tuple((shapes[i]['ctr'][k] + shapes[j]['ctr'][k])/2 for k in range(3))
        new_rad = max(shapes[i]['rad'], shapes[j]['rad'])
        final.append({'val': frac_val, 'ctr': new_ctr, 'rad': new_rad})

    for k in range(len(shapes)):
        if k not in used:
            final.append(shapes[k])

    # Pass 2: Agglomerative evaluation
    return _agglomerative_eval(final)


def _agglomerative_eval(nodes):
    """Evaluate by repeatedly finding and combining the closest pair."""
    nodes = list(nodes)  # copy

    while len(nodes) > 1:
        # Find closest pair
        min_ratio = float('inf')
        best_i, best_j = -1, -1
        for i in range(len(nodes)):
            for j in range(i+1, len(nodes)):
                d = math.dist(nodes[i]['ctr'], nodes[j]['ctr'])
                ratio = d / max(nodes[i]['rad'], nodes[j]['rad'], UNIT)
                if ratio < min_ratio:
                    min_ratio = ratio
                    best_i, best_j = i, j

        mult = round(min_ratio)
        if mult not in OPCODE_TABLE:
            return {"ok": False, "reason": f"bad ratio {min_ratio:.2f}"}

        _, opfn = OPCODE_TABLE[mult]
        a_val, b_val = nodes[best_i]['val'], nodes[best_j]['val']
        res_val = opfn(a_val, b_val)

        # Create virtual node
        new_ctr = tuple((nodes[best_i]['ctr'][k] + nodes[best_j]['ctr'][k])/2 for k in range(3))
        new_rad = max(nodes[best_i]['rad'], nodes[best_j]['rad'])
        new_node = {'val': res_val, 'ctr': new_ctr, 'rad': new_rad}

        # Update
        nodes = [nodes[k] for k in range(len(nodes)) if k != best_i and k != best_j]
        nodes.append(new_node)

    return {"ok": True, "result": nodes[0]['val']}


# ═══════════════════════════════════════════════════════════════════════
# SELF-TEST
# ═══════════════════════════════════════════════════════════════════════

def run_full_test():
    print("=" * 80)
    print("SPATIAL ARITHMETIC v4 — FULL INTEGRATION TEST")
    print("=" * 80)

    # Test 1: Parity encoding (ALL values, ALL signs)
    print("\n▸ TEST 1: Parity Encoding — ALL values 0–20, signed")
    parity_ok = True
    for v in range(0, 21):
        for sign in [1, -1]:
            val = sign * v
            pts = encode_operand(val, seed=42)
            decoded = decode_operand(pts)
            ok = decoded == val
            parity_ok = parity_ok and ok
            if not ok:
                print(f"  ✗ encode({val}) -> {len(pts)} nodes -> decode = {decoded}")
    print(f"  {'✓' if parity_ok else '✗'} All 42 values (0–20 × ±1) encode/decode correctly")

    # Test 2: Roundtrip (many seeds)
    print("\n▸ TEST 2: Signed Roundtrip — all values, 50 seeds each")
    sign_ok = True
    for v in [0, 1, 2, 3, 4, 5, 7, 10, 15, 20]:
        c = sum(1 for seed in range(50) for sign in [1, -1]
                if decode_operand(encode_operand(sign*v, seed=seed)) == sign*v)
        pct = c / 100 * 100
        sign_ok = sign_ok and (pct == 100)
        if pct < 100:
            print(f"  ✗ |v|={v}: {c}/100 ({pct:.0f}%)")
    print(f"  {'✓' if sign_ok else '✗'} All roundtrips correct")

    # Test 3: Full pipeline — unsigned, all ops
    print("\n▸ TEST 3: Full Pipeline — values 0..10, all ops")
    total = correct = 0
    fails = []
    for a in range(0, 11):
        for b in range(0, 11):
            for op in ["ADD", "MULTIPLY", "SUBTRACT", "DIVIDE"]:
                _, opfn = OPCODE_TABLE[OPCODE_BY_NAME[op]]
                exp = opfn(a, b)
                for trial in range(3):
                    seed = hash((a,b,op,trial)) % 1_000_000
                    r = observe_scene(build_scene(a, b, op, seed=seed))
                    total += 1
                    if r.get("ok") and r["a"]==a and r["b"]==b and r["operator"]==op and r["result"]==exp:
                        correct += 1
                    elif r.get("ok") and len(fails) < 3:
                        fails.append((a,b,op,exp,r))
    pct = correct/total*100
    print(f"  {correct}/{total} = {pct:.1f}%")
    for f in fails:
        print(f"  ✗ {f[0]} {f[2]} {f[1]}: exp {f[3]}, got {f[4]}")
    print(f"  {'✓' if pct==100 else '⚠'} Pipeline: {pct:.1f}%")

    # Test 4: Division returns fractions
    print("\n▸ TEST 4: Division Returns Exact Fractions")
    div_ok = True
    for a, b, exp in [(7, 3, Fraction(7,3)), (10, 4, Fraction(10,4)),
                      (1, 7, Fraction(1,7)), (0, 5, Fraction(0,5))]:
        r = observe_scene(build_scene(a, b, "DIVIDE", seed=42))
        ok = r.get("ok") and r["result"] == exp
        div_ok = div_ok and ok
        print(f"  {'✓' if ok else '✗'} {a} ÷ {b} = {exp}  ->  {r.get('result', r.get('reason','?'))}")
    print(f"  {'✓' if div_ok else '✗'} Division returns exact fractions")

    # Test 5: Signed pipeline (ALL values, parity-based)
    print("\n▸ TEST 5: Signed Pipeline — values ±5 to ±10, all ops")
    nt = nc = 0
    fails5 = []
    for a in [-10, -8, -6, -5, 5, 6, 8, 10]:
        for b in [-10, -8, -6, -5, 5, 6, 8, 10]:
            for op in ["ADD", "SUBTRACT", "MULTIPLY", "DIVIDE"]:
                _, opfn = OPCODE_TABLE[OPCODE_BY_NAME[op]]
                exp = opfn(a, b)
                for trial in range(3):
                    seed = hash((a,b,op,trial)) % 1_000_000
                    r = observe_scene(build_scene(a, b, op, seed=seed))
                    nt += 1
                    if r.get("ok") and r["a"]==a and r["b"]==b and r["operator"]==op and r["result"]==exp:
                        nc += 1
                    elif r.get("ok") and len(fails5) < 3:
                        fails5.append((a,b,op,exp,r))
    np = nc/nt*100
    print(f"  {nc}/{nt} = {np:.1f}%")
    for f in fails5:
        print(f"  ✗ {f[0]} {f[2]} {f[1]}: exp {f[3]}, got {f[4]}")
    print(f"  {'✓' if np==100 else '⚠'} Signed pipeline: {np:.1f}%")

    # Test 6: Fractional binding
    print("\n▸ TEST 6: Fractional Binding")
    frac_ok = True
    for num, den in [(7, 3), (10, 4), (1, 7), (5, 2)]:
        pts = build_fraction(num, den, seed=42)
        r = observe_expression(pts)
        exp = Fraction(num, den)
        ok = r.get("ok") and r["result"] == exp
        frac_ok = frac_ok and ok
        print(f"  {'✓' if ok else '✗'} {num}/{den} = {exp}  ->  {r.get('result', r.get('reason','?'))}")
    print(f"  {'✓' if frac_ok else '✗'} Fractional binding works")

    # Test 7: Worked examples
    print("\n▸ TEST 7: Worked Examples")
    examples = [
        (0, 0, "ADD", 0), (1, 1, "ADD", 2), (2, 3, "ADD", 5),
        (1, 2, "MULTIPLY", 2), (5, 3, "SUBTRACT", 2),
        (7, 3, "DIVIDE", Fraction(7,3)),
        (-4, 5, "ADD", 1), (6, -4, "SUBTRACT", 10), (-5, -4, "ADD", -9),
        (-3, -7, "MULTIPLY", 21), (10, -2, "DIVIDE", Fraction(-5)),
    ]
    for a, b, op, exp in examples:
        r = observe_scene(build_scene(a, b, op, seed=42))
        ok = r.get("ok") and r["result"] == exp
        print(f"  {'✓' if ok else '✗'} {a:3d} {op:10s} {b:3d} = {str(exp):>8s}  ->  "
              f"{str(r.get('result', r.get('reason','?'))):>8s}")

    # Summary
    all_ok = parity_ok and sign_ok and pct == 100 and div_ok and np == 100 and frac_ok
    print("\n" + "=" * 80)
    if all_ok:
        print("✓ ALL TESTS PASSED — Spatial Arithmetic v4 fully operational.")
    else:
        print("⚠ PARTIAL SUCCESS — see details above.")
    return all_ok


if __name__ == "__main__":
    run_full_test()
