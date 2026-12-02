#!/usr/bin/env python3
"""
census_frames.py -- census extension, Part 3 (Task CP-3):
construct and certify deep-hole vertices of the remaining 22 sourced
Niemeier types by exact-rational frame realization.

METHOD (per type T, Coxeter number h, derived affine diagram D_T):
  1. Cartan C from D_T; node 0 = affine node of component 0.  Sourced hole
     convention: d2(v,w) = 16(2 - C_vw)  (R^2 = 16), so the u-Gram of
     u_v = lambda_v - lambda_0 is fully determined and integral.
  2. Search a realization (lambda_v in Lx, lambda_0 = 0):
     - u_a = the first norm-48 node, from deterministic -8-pair families;
     - candidate pools read off the exact census of u_a:
         minimal nodes:  {v in Min : <v,u_a> = Gu-target}
         norm-48 nodes:  {-8-pair sums with <.,u_a> = Gu-target}
     - component 0 placed first (search); X := component-0 mark sum
       (checked |X|^2 = 16 h^2); components 1.. placed with the LAST node
       of each component SOLVED from sum_{v in comp} m_v lambda_v = X;
     - full exact Gram + per-component mark-sum verification.
  3. X_frame/g, g = largest divisor of h dividing X_frame coordinatewise;
     deep_verify_fixed(X/g, h/g) must be a rank-24 deep vertex whose
     nearest-set diagram iso-matches D_T with consistent marks.

Outputs: census23_frames.json + census23_frames_log.txt (incremental).
HARD CONSTRAINTS: no floats, no randomness, no numpy, no square roots.
"""

import json, sys, time, io, argparse
import void_load as V

OUT = V.OUT_DIR
LOG = []
RES = {"types": {}}


def log(m):
    LOG.append(m)
    print(m, flush=True)


def save():
    with io.open(OUT + "/census23_frames.json", "w") as f:
        json.dump(RES, f, indent=1, default=str)
    with io.open(OUT + "/census23_frames_log.txt", "w") as f:
        f.write("\n".join(LOG) + "\n")


dot = V.dot
MIN_VECS = V.MIN_VECS
NIEMEIER = V.NIEMEIER
DIAGRAMS = V.DIAGRAMS
a_vec = V.a_vec
c_vec_oct = V.c_vec_oct
b_vector = V.b_vector
CODE24 = V.CODE24
OCTADS = V.OCTADS
OCT_SUPP = V.OCT_SUPP
B_LIST = V.B_LIST
pc = lambda x: bin(x).count("1")

MINSET = set(MIN_VECS)
OCT1 = OCTADS[0]
_a0 = a_vec(0, 1, 1, 1)
_c0 = c_vec_oct(OCT1, 0)


def partners_at(base, target):
    out = []
    for i in range(24):
        for j in range(i + 1, 24):
            for si in (1, -1):
                for sj in (1, -1):
                    v = tuple(a_vec(i, j, si, sj))
                    if dot(base, v) == target:
                        out.append(v)
    for k, supp in enumerate(OCT_SUPP):
        bs = [base[c] for c in supp]
        s0 = sum(bs)
        for pattern in range(256):
            if pc(pattern) % 2:
                continue
            s = s0
            for j in range(8):
                if (pattern >> j) & 1:
                    s -= 2 * bs[j]
            if 2 * s == target:
                out.append(tuple(V.c_vector(k, pattern)))
    S = sum(base)
    Xw = {}
    for w in CODE24:
        s = 0
        mm = w
        i = 0
        while mm:
            if mm & 1:
                s += base[i]
            mm >>= 1
            i += 1
        Xw[w] = s
    for (w, i0, sg) in B_LIST:
        if sg * (S + 4 * base[i0] - 2 * Xw[w]) == target:
            out.append(tuple(b_vector(w, i0, sg)))
    seen = set()
    out2 = []
    for v in out:
        if v not in seen:
            seen.add(v)
            out2.append(v)
    return out2


def type_data(name):
    dg = DIAGRAMS[name]
    n = dg["n"]
    W = {}
    for (i, j) in dg["edges"]:
        W[(i, j)] = W[(j, i)] = 1
    for (i, j) in dg.get("double_edges", []):
        W[(i, j)] = W[(j, i)] = 2
    node_comp = []
    for ci, (kind, k) in enumerate(dg["components"]):
        node_comp += [ci] * (k + 1)
    node0 = dg["components"][0][1]
    d2 = {}
    for v in range(n):
        for w in range(n):
            d2[(v, w)] = 0 if v == w else 32 + 16 * W.get((v, w), 0)
    return {"n": n, "W": W, "marks": dg["marks"],
            "comps": dg["components"], "node_comp": node_comp,
            "node0": node0, "d2": d2, "h": dg["h"]}


def ugram(td):
    n0 = td["node0"]
    Gu = {}
    for v in range(td["n"]):
        if v == n0:
            continue
        for w in range(td["n"]):
            if w == n0:
                continue
            Gu[(v, w)] = (td["d2"][(v, n0)] + td["d2"][(w, n0)]
                          - td["d2"][(v, w)]) // 2
    return Gu


def divisors(h):
    return [d for d in range(1, h + 1) if h % d == 0]


class FrameSearch(object):
    def __init__(self, name, budget):
        self.name = name
        self.td = type_data(name)
        self.Gu = ugram(self.td)
        self.t0 = time.time()
        self.budget = budget
        td = self.td
        self.n = td["n"]
        self.node0 = td["node0"]
        self.marks = td["marks"]
        self.node_comp = td["node_comp"]
        self.nodes48 = [v for v in range(self.n) if v != self.node0
                        and td["d2"][(v, self.node0)] == 48]
        self.nodes32 = [v for v in range(self.n) if v != self.node0
                        and td["d2"][(v, self.node0)] == 32]
        self.MIN_by_t = {}
        self.N48_by_T = {}

    def expired(self):
        return time.time() - self.t0 > self.budget

    def gram_ok(self, v, vec, assigned):
        Gu = self.Gu
        for w, xw in assigned.items():
            if Gu[(v, w)] != dot(vec, xw):
                return False
        return True

    def min_pool(self, t):
        if t not in self.MIN_by_t:
            self.MIN_by_t[t] = [v for v, tt in self.a_ua.items() if tt == t]
        return self.MIN_by_t[t]

    def n48_pool(self, T):
        if T not in self.N48_by_T:
            pairs, _ = V.neg8_pairs_in_hyperplane(self.ua, T)
            self.N48_by_T[T] = pairs
        return self.N48_by_T[T]

    def pool_for(self, v):
        t = self.Gu[(v, self.nodes48[0])]
        if v in set(self.nodes48):
            return self.n48_pool(t)
        return self.min_pool(t)

    # ---- component 0 (search; no enforced-sum pruning available) ------
    def place_comp0(self, k, assigned):
        if self.expired():
            return None
        c0 = [v for v in range(self.n) if v != self.node0
              and self.node_comp[v] == 0]
        if k == len(c0):
            return assigned
        v = c0[k]
        pool = self.pool_for(v)
        cands = [x for x in pool if self.gram_ok(v, x, assigned)]
        for x in cands[:250]:
            a2 = dict(assigned)
            a2[v] = x
            got = self.place_comp0(k + 1, a2)
            if got is not None:
                return got
        return None

    # ---- components >= 1 (search + enforced-sum solve) ----------------
    def place_comp(self, ci, assigned):
        if self.expired():
            return None
        if ci >= len(self.td["comps"]):
            return assigned
        cnodes = [v for v in range(self.n) if v != self.node0
                  and self.node_comp[v] == ci and v not in assigned]
        if not cnodes:
            return self.place_comp(ci + 1, assigned)
        v = cnodes[0]
        if len(cnodes) == 1:
            vec = self.solve_node(v, ci, assigned)
            if vec is None:
                return None
            a2 = dict(assigned)
            a2[v] = vec
            return self.place_comp(ci + 1, a2)
        pool = self.min_pool(self.Gu[(v, self.nodes48[0])])
        cands = [x for x in pool if self.gram_ok(v, x, assigned)]
        for x in cands[:150]:
            a2 = dict(assigned)
            a2[v] = x
            got = self.place_comp(ci, a2)
            if got is not None:
                return got
        return None

    def solve_node(self, v, ci, assigned):
        X = self.X
        mv = self.marks[v]
        num = list(X)
        for u in range(self.n):
            if self.node_comp[u] == ci and u != self.node0 and u != v:
                if u not in assigned:
                    return None
                mu = self.marks[u]
                for i in range(24):
                    num[i] -= mu * assigned[u][i]
        if any(x % mv for x in num):
            return None
        vec = tuple(x // mv for x in num)
        if vec not in MINSET:
            return None
        if not self.gram_ok(v, vec, assigned):
            return None
        return vec

    def run(self, u_a):
        self.ua = u_a
        self.a_ua, _ = V.a_census_fixed(list(u_a))
        assigned = {self.nodes48[0]: u_a}
        base = self.place_comp0(0, assigned)
        if base is None:
            return None
        # X = component-0 mark sum
        Xc = [0] * 24
        td = self.td
        for u in range(self.n):
            if self.node_comp[u] == 0 and u != self.node0:
                for i in range(24):
                    Xc[i] += td["marks"][u] * base[u][i]
        if dot(Xc, Xc) != 16 * td["h"] * td["h"]:
            return None
        self.X = tuple(Xc)
        full = self.place_comp(1, dict(base))
        if full is None:
            return None
        return self.finish(full)

    def finish(self, assigned):
        td = self.td
        n, node0 = self.n, self.node0
        lam = {v: (0,) * 24 if v == node0 else tuple(assigned[v])
               for v in range(n)}
        for v in range(n):
            for w in range(v + 1, n):
                diff = [lam[v][k] - lam[w][k] for k in range(24)]
                if dot(diff, diff) != td["d2"][(v, w)]:
                    return None
        X = self.X
        for comp in range(len(td["comps"])):
            s = [0] * 24
            for v in range(n):
                if self.node_comp[v] == comp:
                    for i in range(24):
                        s[i] += self.marks[v] * lam[v][i]
            if tuple(s) != tuple(X):
                return None
        h = td["h"]
        g = 1
        for cand in divisors(h):
            if cand > g and all(x % cand == 0 for x in X):
                g = cand
        Xv = [x // g for x in X]
        nn = h // g
        rec = V.classify_center(Xv, nn, target_name=self.name)
        rec["type"] = self.name
        rec["g_divisor"] = g
        rec["n_denom"] = nn
        rec["frame_seconds"] = time.time() - self.t0
        return rec


def realize_type(name, time_budget, max_ua=20):
    t0 = time.time()
    for fam in ("a0", "c0"):
        base = _a0 if fam == "a0" else _c0
        tried = 0
        for r in partners_at(base, -8):
            if tried >= max_ua or time.time() - t0 > time_budget:
                break
            u_a = tuple(base[k] + r[k] for k in range(24))
            if dot(u_a, u_a) != 48:
                continue
            tried += 1
            fs = FrameSearch(name, time_budget - (time.time() - t0))
            if fs.expired():
                break
            rec = fs.run(u_a)
            if rec is not None:
                rec["ua_family"] = fam
                rec["ua_index"] = tried
                return rec, tried
            if tried % 5 == 0:
                log("    ua trial %d (%s), %.0fs elapsed"
                    % (tried, fam, time.time() - t0))
        if time.time() - t0 > time_budget:
            break
    return None, tried if 'tried' in dir() else 0


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--types", default="all")
    ap.add_argument("--budget", type=int, default=600)
    ap.add_argument("--max-ua", type=int, default=20)
    args = ap.parse_args()
    names = [n for (n, c, h) in NIEMEIER if n != "A1^24"]
    if args.types != "all":
        names = args.types.split(",")
    log("census_frames start; base load %.0fs" % V.LOAD_SECONDS)
    for name in names:
        t0 = time.time()
        log("=== type %s ===" % name)
        rec, tried = realize_type(name, args.budget, args.max_ua)
        if rec is not None:
            log("  %s RESULT: deep=%s vertex=%s match=%s marks=%s "
                "(ua trials=%d, %.0fs)" %
                (name, rec.get("is_deep"), rec.get("is_vertex"),
                 rec.get("diagram_match"), rec.get("marks_consistent"),
                 tried, time.time() - t0))
        else:
            rec = {"type": name, "status": "open", "ua_trials": tried,
                   "budget_s": args.budget}
            log("  %s OPEN after %d ua trials (%.0fs)"
                % (name, tried, time.time() - t0))
        RES["types"][name] = rec
        save()
    cert = [k for k, v in RES["types"].items()
            if v.get("is_vertex") and v.get("marks_consistent")]
    log("certified types: %d/%d -> %s" % (len(cert), len(RES["types"]),
                                          cert))
    save()
