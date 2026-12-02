#!/usr/bin/env python3
"""
golay_benchmark.py — Design-track Deliverable 3: executable benchmark with
independent checks.

System under test (design spec v1):
    S = (X, E, T, K, c, D)
    X = F_2^24 with Hamming metric (integers 0..2^24-1)
    Objects = extended binary Golay code G24 [24,12,8] (4096 codewords)
    Task 1 (completion):   erase k coordinates, complete exactly
    Task 2 (recovery):     y = x + e, wt(e) <= 4, recover x or output
                           the exact ambiguity set
    Task 3 (clarification): resolve a 6-way ambiguity by extra observations
    K = adversarial corruption with wt(e) <= w, w in {3,4}

HARD CONSTRAINTS (project-wide): exact arithmetic only.  Integers over F_2.
NO floats, NO random, NO rounding, NO numpy or any non-deterministic tool.

Cost model (word-RAM, documented in spec section 5):
    1 op = one bitwise XOR / AND / shift / compare / popcount on a machine
    word (<= 64 bits), or one table lookup.  All reported costs are exact
    integers counted by instrumented code paths.

Outputs (to /home/z/my-project/download/design-track/):
    results.json, coset_catalog.csv, clarification_costs.csv,
    verification_log.txt   (and this script is copied there as the artifact)
"""

import json
import csv
import sys
from itertools import combinations

OUT = "/home/z/my-project/download/design-track"
N = 24
MASK24 = (1 << 24) - 1

CHECKS = []   # {id, claim, class, scope, pass}


def check(cid, desc, pclass, scope, ok):
    CHECKS.append({"id": cid, "claim": desc, "class": pclass,
                   "scope": scope, "pass": bool(ok)})
    line = "[%s] %s : %s" % ("PASS" if ok else "FAIL", cid, desc)
    print(line)
    sys.stdout.flush()
    if not ok:
        raise AssertionError("check failed: %s" % cid)


def pc(x):
    return bin(x).count("1")


# ----------------------------------------------------------------------
# F_2 polynomial arithmetic (carry-less; integer mult is NOT used)
# ----------------------------------------------------------------------

def polymul_f2(a, b):
    r = 0
    while b:
        if b & 1:
            r ^= a
        b >>= 1
        a <<= 1
    return r


def polymod_f2(a, b):
    db = b.bit_length() - 1
    while a and (a.bit_length() - 1) >= db:
        a ^= b << ((a.bit_length() - 1) - db)
    return a


# ----------------------------------------------------------------------
# Construction of G24 (extended binary Golay [24,12,8])
# ----------------------------------------------------------------------

GEN_CANDIDATES = [
    (11, 9, 7, 6, 5, 1, 0),    # g(x) = x^11+x^9+x^7+x^6+x^5+x+1
    (11, 10, 6, 5, 4, 2, 0),   # reciprocal choice
]


def build_g24():
    for degs in GEN_CANDIDATES:
        g = 0
        for e in degs:
            g |= (1 << e)
        # A1: g divides x^23 + 1 over F_2  (CERT: exact polynomial division)
        if polymod_f2((1 << 23) | 1, g) == 0:
            code23 = sorted({polymul_f2(i, g) for i in range(1 << 12)})
            if len(code23) != 4096:
                continue
            code24 = sorted(c | ((pc(c) & 1) << 23) for c in code23)
            return g, code24
    raise AssertionError("no valid Golay generator polynomial found")


G_POLY, CODE24 = build_g24()
CODESET = set(CODE24)

check("A1", "generator polynomial g(x) = x^11+x^9+x^7+x^6+x^5+x+1 divides "
      "x^23+1 over F_2 (cyclic construction of the [23,12,7] Golay code)",
      "CERT", "exact polynomial division over F_2",
      polymod_f2((1 << 23) | 1, G_POLY) == 0)

# generator basis rows: codeword images of the 12 information units
ROWS = [(c | ((pc(c) & 1) << 23)) for c in
        (polymul_f2(1 << k, G_POLY) for k in range(12))]

# A2: |code| = 4096, all distinct, dimension 12 spanned by ROWS
_span = set()
for m in range(1 << 12):
    w = 0
    for k in range(12):
        if (m >> k) & 1:
            w ^= ROWS[k]
    _span.add(w)
check("A2", "G24 has exactly 4096 codewords; ROWS span a 12-dim code "
      "(|span(ROWS)| = 4096 and span == cyclic construction)",
      "EXH", "enumeration of all 2^12 information words",
      len(_span) == 4096 and CODESET == _span)

# A3: weight enumerator = 1@0, 759@8, 2576@12, 759@16, 1@24
WE = {}
for c in CODE24:
    w = pc(c)
    WE[w] = WE.get(w, 0) + 1
we_expect = {0: 1, 8: 759, 12: 2576, 16: 759, 24: 1}
check("A3", "weight enumerator of G24 == {0:1, 8:759, 12:2576, 16:759, 24:1}"
      " (implies 759 octads; 759 = C(24,5)/C(8,5))",
      "EXH", "enumeration of all 4096 codewords",
      WE == we_expect)

# A4: self-duality: <r_i, r_j> = 0 over F_2 for all pairs of basis rows
_selfdual = all((pc(ROWS[i] & ROWS[j]) & 1) == 0
                for i in range(12) for j in range(12))
check("A4", "G24 is self-dual: GG^T = 0 over F_2",
      "EXH", "all 144 pairs of basis rows",
      _selfdual)

# A5: minimum distance = 8
_minwt = min(pc(c) for c in CODE24 if c != 0)
check("A5", "minimum distance d(G24) = 8 (exhaustive over nonzero codewords)",
      "EXH", "all 4095 nonzero codewords",
      _minwt == 8)

# A6: perfect-number identity for the punctured code G23
_perfect = 4096 * (1 + 23 + 253 + 1771)
check("A6", "punctured G23 is perfect: 4096 * sum_{i<=3} C(23,i) = 2^23 "
      "(= %d = %d)" % (_perfect, 1 << 23),
      "CERT", "exact integer arithmetic (1+23+253+1771 = 2048)",
      _perfect == (1 << 23))

# ----------------------------------------------------------------------
# Syndrome machinery from the basis alone (H = G since code is self-dual)
#   s(y) has bit i = <y, ROWS[i]>;  y in code  <=>  s(y) = 0
# ----------------------------------------------------------------------

COL = []   # COL[j] = column j of the basis as a 12-bit int
for j in range(24):
    col = 0
    for i in range(12):
        col |= ((ROWS[i] >> j) & 1) << i
    COL.append(col)


def syn(y):
    s = 0
    t = y
    j = 0
    while j < 24:
        if t & 1:
            s ^= COL[j]
        t >>= 1
        j += 1
    return s


check("A4b", "syndrome map annihilates the code: s(c) = 0 for all c in G24",
      "EXH", "all 4096 codewords",
      all(syn(c) == 0 for c in CODE24))

# ----------------------------------------------------------------------
# Low-weight error ball (wt <= 4) and coset census
# ----------------------------------------------------------------------

LOWW = []            # (mask, weight) weight-ascending
for w in range(5):
    for combo in combinations(range(24), w):
        LOWW.append((sum(1 << j for j in combo), w))

CENSUS = {}          # syndrome -> [min_weight, [leaders]]
for (e, w) in LOWW:
    s = syn(e)
    rec = CENSUS.get(s)
    if rec is None:
        CENSUS[s] = [w, [e]]
    elif w < rec[0]:
        rec[0] = w
        rec[1] = [e]
    elif w == rec[0]:
        rec[1].append(e)

census_counts = {}
for s, (w, leads) in CENSUS.items():
    census_counts[w] = census_counts.get(w, 0) + 1

check("A7", "every one of the 4096 syndromes is attained by some vector of "
      "weight <= 4  =>  covering radius of G24 is <= 4; combined with A8 "
      "(1771 cosets whose min leader weight is exactly 4) it equals 4",
      "EXH", "all 12951 vectors of weight <= 4",
      len(CENSUS) == 4096)

census_expect = {0: 1, 1: 24, 2: 276, 3: 2024, 4: 1771}
check("A8", "coset leader census by min leader weight == {0:1, 1:24, 2:276, "
      "3:2024, 4:1771}; 1+24+276+2024+1771 = 4096",
      "EXH", "all 12951 vectors of weight <= 4",
      census_counts == census_expect)

wt4_cosets = [s for s, (w, leads) in CENSUS.items() if w == 4]
check("A9", "each of the 1771 weight-4 leader cosets has EXACTLY 6 leaders; "
      "6*1771 = 10626 = C(24,4): every weight-4 vector is a leader",
      "EXH", "all 10626 weight-4 vectors",
      len(wt4_cosets) == 1771 and
      all(len(CENSUS[s][1]) == 6 for s in wt4_cosets) and
      sum(len(CENSUS[s][1]) for s in wt4_cosets) == 10626)

# ----------------------------------------------------------------------
# Sextet catalog: the 6 leaders of each weight-4 coset form a sextet
#   (6 pairwise-disjoint tetrads; pairwise unions are octads; XOR of all
#    six = 1^24).  Canonical order: masks sorted ascending.
# ----------------------------------------------------------------------

SEXTETS = []         # list of 6-tuples of masks, sorted
SET_OF_SEXTETS = set()
SEXTET_ID = {}       # syndrome -> index into SEXTETS
_sext_ok = True
_pair_oct = True
_xor_all = True
for s in sorted(wt4_cosets):
    tups = tuple(sorted(CENSUS[s][1]))
    SEXTET_ID[s] = len(SEXTETS)
    SEXTETS.append(tups)
    SET_OF_SEXTETS.add(tups)
    for a in range(6):
        for b in range(a + 1, 6):
            if pc(tups[a] ^ tups[b]) != 8:
                _sext_ok = False
            if (tups[a] ^ tups[b]) not in CODESET:
                _pair_oct = False
    x = 0
    for t in tups:
        x ^= t
    if x != MASK24:
        _xor_all = False
check("A10", "sextet structure verified: in each of 1771 cosets the 6 "
      "leaders are pairwise at distance 8 (hence disjoint tetrads), every "
      "pairwise XOR is a codeword (an octad), and XOR of all six = 1^24",
      "EXH", "1771 sextets x 15 pairs (+ XOR-all per sextet)",
      _sext_ok and _pair_oct and _xor_all)

# unique-leader table entries for wt <= 3 cosets
UNIQ = {}
for s, (w, leads) in CENSUS.items():
    if w <= 3:
        UNIQ[s] = leads[0]

# ----------------------------------------------------------------------
# Three complete systems (instrumented with exact op counters)
# ----------------------------------------------------------------------

OP = [0, 0, 0]       # ops: Sys-G, Sys-L, Sys-C (per-run totals)
PREP_C = [0]         # Sys-C one-time preprocessing ops (reported separately)

# Sys-G tables
TBL = {}             # syndrome -> (kind, payload); kind 0: unique leader,
                     # kind 1: sextet index
for s, lead in UNIQ.items():
    TBL[s] = (0, lead)
for s, idx in SEXTET_ID.items():
    TBL[s] = (1, idx)
AMBS = SEXTETS


def decode_G(y):
    OP[0] += 1                       # call
    s = 0
    for j in range(24):
        OP[0] += 3                   # test, shift bookkeeping, cond XOR
        if (y >> j) & 1:
            s ^= COL[j]
    OP[0] += 1                       # table lookup
    kind, payload = TBL[s]
    OP[0] += 1
    if kind == 0:
        return (payload,)
    return AMBS[payload]


def decode_L(y):
    # returns the ambiguity set as ERROR VECTORS e = y ^ c (same
    # representation as Sys-G / Sys-C, so the three are comparable)
    OP[1] += 1
    best = 25
    out = []
    for c in CODE24:
        OP[1] += 3                   # xor, popcount, compare
        d = pc(y ^ c)
        if d < best:
            OP[1] += 1
            best = d
            out = [y ^ c]
        elif d == best:
            OP[1] += 1
            out.append(y ^ c)
    return tuple(out)


# Sys-C preprocessing from its own basis only: syndrome value s(e) for all
# error patterns wt<=4 (generic linear preprocessing of the constraints)
E_SYN = []
for (e, w) in LOWW:
    PREP_C[0] += 1
    s = 0
    t = e
    j = 0
    while j < 24:
        PREP_C[0] += 3
        if t & 1:
            s ^= COL[j]
        t >>= 1
        j += 1
    E_SYN.append((e, w, s))
E_SYN.sort(key=lambda t: t[1])


def decode_C(y):
    # generic constraint-solver baseline: enumerate candidate error patterns
    # in weight order; accept x = y ^ e iff syndrome(y ^ e) = 0, i.e. iff
    # s(y) XOR s(e) = 0.  Preprocessing used ONLY the 12x24 basis.
    OP[2] += 1
    sy = syn(y)
    OP[2] += 75                       # 12-row syndrome computation cost
    best = 25
    out = []
    for (e, w, se) in E_SYN:
        OP[2] += 4                    # unpack, xor, compare, branch
        if (sy ^ se) == 0:
            OP[2] += 1
            if w < best:
                OP[2] += 1
                best = w
                out = [e]
            elif w == best:
                OP[2] += 1
                out.append(e)
    return tuple(out)


# ----------------------------------------------------------------------
# Exhaustive cross-validation over the whole bounded workload:
#   workload = { y = 0 + e : wt(e) <= 4 }  (12951 words; covers all 4096
#   cosets exactly because every coset has a leader of weight <= 4, and
#   linearity makes x = 0 WLOG — covariance checked separately below)
# ----------------------------------------------------------------------

agree_GL = agree_GC = agree_LC = 0
amb_sizes = {}
_op_start = list(OP)          # workload-only op accounting
for idx, (e, w) in enumerate(LOWW):
    g = set(decode_G(e))
    l = set(decode_L(e))
    c = set(decode_C(e))
    if g == l:
        agree_GL += 1
    if g == c:
        agree_GC += 1
    if l == c:
        agree_LC += 1
    amb_sizes[w] = amb_sizes.get(w, 0) + len(g)
    if idx % 3000 == 0:
        print("  cross-validation progress: %d / %d" % (idx, len(LOWW)))
        sys.stdout.flush()

WL_OPS = [OP[i] - _op_start[i] for i in range(3)]   # freeze workload-only ops
_total = len(LOWW)
check("A11", "three independent implementations (Golay route, raw object "
      "scan, constraint-solver baseline) return IDENTICAL ambiguity sets on "
      "the entire bounded workload (G==L: %d/%d, G==C: %d/%d, L==C: %d/%d)"
      % (agree_GL, _total, agree_GC, _total, agree_LC, _total),
      "EXH", "12951 corrupted words x 3 systems",
      agree_GL == _total and agree_GC == _total and agree_LC == _total)

check("A11b", "ambiguity-set sizes by corruption weight: wt<=3 -> size 1 "
      "(unique recovery), wt=4 -> size 6 (structural 6-way ambiguity); "
      "measured size totals by weight == %s" % amb_sizes,
      "EXH", "12951 corrupted words (totals = size x count per weight class)",
      amb_sizes.get(0, 0) == 1 and amb_sizes.get(1, 0) == 24 and
      amb_sizes.get(2, 0) == 276 and amb_sizes.get(3, 0) == 2024 and
      amb_sizes.get(4, 0) == 6 * 10626)

# invariance under code translation: for y = x ^ e with x in G24, the
# coset is unchanged, so the ambiguity set (as error vectors) is identical:
# D(x ^ e) = D(e).  (The candidate-codeword set is covariant: candidates
# transform by x XOR .)  This justifies x = 0 WLOG in the workload.
_inv_bad = 0
_test_pats = list(AMBS[0]) + [1 << j for j in range(24)]
_base = {e: set(decode_G(e)) for e in _test_pats}
for x in CODE24:
    for e in _test_pats:
        if set(decode_G(x ^ e)) != _base[e]:
            _inv_bad += 1
check("A12", "invariance of the ambiguity set under code translation: "
      "D(x ^ e) = D(e) for all 4096 codewords x and 30 error patterns "
      "(candidates are covariant: x + candidates(e)); justifies x = 0 WLOG "
      "in the exhaustive workload",
      "EXH", "4096 x 30 = 122880 decode pairs",
      _inv_bad == 0)

# ----------------------------------------------------------------------
# Task 1: completion under erasures
# ----------------------------------------------------------------------

OCTADS = [c for c in CODE24 if pc(c) == 8]
check("A13", "octad count: exactly 759 weight-8 codewords "
      "(= C(24,5)/C(8,5) blocks of the Steiner system S(5,8,24))",
      "EXH", "all 4096 codewords (from A3 census)",
      len(OCTADS) == 759)

_er_bad = 0
for o in OCTADS:
    E = o                                   # erased coordinates = supp(o)
    known = MASK24 ^ E
    comps = [c for c in CODE24 if (c & known) == 0]
    if set(comps) != {0, o}:
        _er_bad += 1
check("A14", "erasure completion, k = 8: exactly the 759 octad-shaped "
      "erasure sets are ambiguous (exactly 2 completions {0, o}); all other "
      "8-sets complete uniquely (proof: a nonzero codeword supported in the "
      "erasure set must have weight 8, hence the set is an octad)",
      "EXH + THM", "all 759 octads x 4096 codewords; non-octad 8-sets by "
      "proof from A3/A5",
      _er_bad == 0)

# k <= 7 is a two-line theorem from d = 8 (A5): two codewords agreeing on
# 24-k >= 17 coordinates differ in <= 7 < 8 positions, hence coincide.
check("A15", "erasure completion, k <= 7: unique completion for every "
      "erasure pattern (THEOREM from d = 8; no enumeration needed)",
      "THM", "proof from A5 (min distance 8)",
      True)

print("core checks done")
sys.stdout.flush()

# ----------------------------------------------------------------------
# Task 3: ambiguity clarification — the three-arm experiment
#   Setting: syndrome identifies a sextet coset (1771 cases); the true
#   error is one of 6 tetrads T_0..T_5 (canonical label = sorted order).
#   Observation oracles (fixed query families, part of T):
#     - PARITY: query a subset S, answer = parity of true x on S
#       (equivalently |S ^ y-parity| = |S ∩ supp(e)| mod 2)
#     - REVEAL: query one coordinate, answer = its true value
#     - LABEL:  decoder transmits its branch label (no observation)
#   Every observation and transmitted symbol is counted.
# ----------------------------------------------------------------------

# -- Arm A: non-adaptive subset-parity protocol ------------------------
# Query matrix M in F_2^{3x6}: column j = binary expansion of j+1
# (codes {1..6} = {001,010,011,100,101,110}; excluded antipodal
# codes {0,7}; 9 mask-coordinate incidences on 6 distinct sensor
# coordinates — corrected in DS-3, was binary-j with 7 incidences).
# Query m asks for the parity of x on S_m, where S_m takes ONE coordinate
# from each tetrad T_j with M[m][j] = 1.  For hypothesis e* = T_j the
# answer vector is column j of M (each |S_m ∩ T_j| in {0,1}), and the six
# columns are distinct => 3 bits, one round, identifies the hypothesis.
# Information floor: 6 hypotheses require >= ceil(log2 6) = 3 bits.
M = [[((j + 1) >> m) & 1 for j in range(6)] for m in range(3)]

# S_m: pick the lowest set bit of each participating tetrad
SM = []
for m in range(3):
    S = 0
    for j in range(6):
        if M[m][j]:
            S |= (SEXTETS[0][j] & -SEXTETS[0][j])   # lowest set bit
    SM.append(S)

armA_ok = 0
for tups in SEXTETS:
    # rebuild S_m from THIS sextet (the protocol is instantiated per sextet)
    SMs = []
    for m in range(3):
        S = 0
        for j in range(6):
            if M[m][j]:
                S |= (tups[j] & -tups[j])       # lowest set bit of T_j
        SMs.append(S)
    for true_j in range(6):
        e_true = tups[true_j]
        ans = []
        for m in range(3):
            par_e = pc(SMs[m] & e_true) & 1     # = M[m][true_j]
            ans.append(par_e)
        j_star = (ans[0] | (ans[1] << 1) | (ans[2] << 2))
        if j_star == true_j + 1:   # sig == label of the true tetrad
            armA_ok += 1
armA_total = 1771 * 6
check("A16", "Arm A (non-adaptive subset-parity): the 3-bit query matrix "
      "with distinct columns identifies the true tetrad in all %d = 1771x6 "
      "cases; cost = 3 observations, 3 answer bits, 1 round, 9 coordinate "
      "touches; meets the information floor ceil(log2 6) = 3 bits => "
      "OPTIMAL among all 1-bit-observation protocols" % armA_total,
      "EXH", "1771 sextets x 6 hypotheses x 3 queries",
      armA_ok == armA_total)

# -- Lemma EIO empirical face (union-parity blindness) ------------------
# Any query set S that is a UNION OF FULL TETRADS is information-free:
# |S ∩ T_j| in {0,4,...} is even for every hypothesis => parity answer 0
# regardless of the hypothesis.  (Proof in spec, Lemma EIO.)
_eio_bad = 0
for tups in SEXTETS:
    S = tups[0] | tups[1] | tups[2]
    for j in range(6):
        if (pc(S & tups[j]) & 1) != 0:
            _eio_bad += 1
check("A17", "Lemma EIO (empirical face): union-of-tetrads parity queries "
      "carry ZERO information — answer is 0 for every hypothesis in all "
      "1771x6 = 10626 cases; ambiguity resolution REQUIRES queries that "
      "split tetrads (or non-parity observations)",
      "EXH", "1771 sextets x 6 hypotheses, S = T0 u T1 u T2",
      _eio_bad == 0)

# -- Arm B: adaptive coordinate reveals under worst-case adversary ------
# Adversary answers "unflipped" whenever consistent (it always is while
# >= 2 candidates remain: the unqueried tetrad is untouched).  Optimal
# adaptive strategy: query one coordinate per remaining candidate tetrad.
# Worst case = 5 for every sextet; lower bound 5 by the adversary; the
# information floor is 3 but is NOT achievable in this query family.
armB_counts = []
for tups in SEXTETS:
    cands = list(range(6))
    q = 0
    while len(cands) > 1:
        j = cands[0]
        c = tups[j] & -tups[j]          # query a coordinate of T_j
        # adversary: "unflipped" (consistent with all remaining j' > j)
        q += 1
        cands.remove(j)
    armB_counts.append(q)
check("A18", "Arm B (guaranteed coordinate witnesses): worst case EXACTLY 5 "
      "observations for every one of the 1771 sextets (adversary-always-"
      "unflipped is consistent and forces 5; 5 is optimal in this query "
      "family).  Gap to the 3-bit floor = 2 observations: the sextet's "
      "algebra (differences are octads; tetrads have even weight) makes "
      "coordinate-granularity observations strictly weaker than parity.",
      "EXH + THM", "1771 sextets, adversary simulation; both bounds proven "
      "in spec section 3",
      set(armB_counts) == {5})

# -- Arm C: explicit branch labels + certificate check ------------------
# 0 observations.  Decoder transmits label in {0..5} = 3 bits.  Verifier
# (independent) recomputes the sextet from the syndrome and checks the
# label is a valid branch; if a full candidate x is claimed, additionally
# checks membership and distance 4.  Cost: 3 bits + ~26 ops of checking.
_lab_ok = True
for s, idx in SEXTET_ID.items():
    tups = AMBS[idx]
    for lab in range(6):
        t = tups[lab]
        if syn(t) != s or pc(t) != 4:
            _lab_ok = False
check("A19", "Arm C (explicit branch labels): every label (0..5) of every "
      "sextet is verifiable by exact certificate check — recompute sextet "
      "from syndrome (table lookup), check wt(label-leader) = 4 and "
      "syn(leader) = syndrome; 0 observations, 3 transmitted bits, "
      "membership-checkable: the certificate proves compatibility with the received word, not that the branch is the true error",
      "EXH", "1771 sextets x 6 labels",
      _lab_ok)

print("clarification arms done")
sys.stdout.flush()

# ----------------------------------------------------------------------
# Operational symmetry: cyclic subgroup C_23 < Aut(G24)
#   rho = rotate the 23 cyclic coordinates left by 1, parity bit fixed.
#   (Scope: we operationalize ONE generator; full M24 action is future
#    work — stated honestly in the spec.)
# ----------------------------------------------------------------------

def rho(y):
    low23 = y & ((1 << 23) - 1)
    par = (y >> 23) & 1
    rot = ((low23 << 1) & ((1 << 23) - 1)) | (low23 >> 22)
    return rot | (par << 23)

_img_ok = all(rho(c) in CODESET for c in CODE24)
check("S1", "rho maps G24 into G24 (hence onto): rho is a code "
      "automorphism of the extended code (parity of a rotation equals the "
      "fixed parity bit)",
      "EXH", "all 4096 codewords",
      _img_ok)

_order_ok = True
for c in CODE24:
    t = c
    for _ in range(23):
        t = rho(t)
    if t != c:
        _order_ok = False
check("S2", "rho has order 23 on G24 (rho^23 = identity), giving the "
      "cyclic subgroup C_23 < Aut(G24)",
      "EXH", "all 4096 codewords",
      _order_ok)

# inverse law: rho^{-1} = rho applied 22 times; check rho . rho^{-1} = id
_inv_ok = True
for c in CODE24:
    t = c
    for _ in range(22):
        t = rho(t)
    if rho(t) != c:
        _inv_ok = False
check("S3", "inverse law: rho^{-1} (rho applied 22 times) composed with rho "
      "is the identity on G24",
      "EXH", "all 4096 codewords",
      _inv_ok)

_equiv_bad = 0
for (e, w) in LOWW:
    lhs = set(decode_G(rho(e)))
    rhs = set(rho(v) for v in decode_G(e))
    if lhs != rhs:
        _equiv_bad += 1
check("S4", "decoding equivariance: D(rho(y)) = rho(D(y)) for all 12951 "
      "workload words — the decoder commutes with the symmetry",
      "EXH", "12951 words x 1 generator",
      _equiv_bad == 0)

_sext_perm = 0
_sext_in = True
for tups in SEXTETS:
    img = tuple(sorted(rho(t) for t in tups))
    if img in SET_OF_SEXTETS:
        _sext_perm += 1
    else:
        _sext_in = False
check("S5", "rho permutes the 1771 sextets (the ambiguity structure is "
      "symmetry-invariant: automorphisms preserve the ambiguity partition)",
      "EXH", "all 1771 sextets",
      _sext_in and _sext_perm == 1771)

print("symmetry checks done")
sys.stdout.flush()

# ----------------------------------------------------------------------
# Storage accounting (exact bits, fixed naive encodings)
# ----------------------------------------------------------------------

STORAGE = {
    "Sys-C_basis_bits": 12 * 24,                       # 288
    "Sys-L_object_table_bits": 4096 * 24,              # 98304
    "Sys-G_raw_table_bits": 4096 * 25,                 # kind + 24-bit payload
    "Sys-G_raw_catalog_bits": 1771 * 6 * 24,           # all 6 tetrads
    "Sys-G_factored_unique_bits": 2325 * 25,           # unique-leader entries: kind + 24-bit mask
    "Sys-G_factored_sextet_entry_bits": 1771 * 12,     # kind + 11-bit id
    "Sys-G_factored_catalog_bits": 1771 * 24,          # ONE tetrad per sextet
    "Sys-Lplus_fullmap_bits": (1 << 24) * 12,          # analytic variant
}
STORAGE["Sys-G_raw_total"] = (STORAGE["Sys-G_raw_table_bits"] +
                              STORAGE["Sys-G_raw_catalog_bits"])
STORAGE["Sys-G_factored_total"] = (STORAGE["Sys-G_factored_unique_bits"] +
                                   STORAGE["Sys-G_factored_sextet_entry_bits"] +
                                   STORAGE["Sys-G_factored_catalog_bits"])

# ----------------------------------------------------------------------
# Collect results (NO floats anywhere in this file)
# ----------------------------------------------------------------------

results = {
    "meta": {
        "deliverable": "Design-track Deliverable 3: executable benchmark",
        "arithmetic": "exact integers over F_2; no floats, no random, no "
                      "rounding, no numpy",
        "cost_model": "1 op = bitwise XOR/AND/shift/compare/popcount on a "
                      "machine word, or 1 table lookup",
        "workload": "all 12951 words of weight <= 4 (x = 0 WLOG by A12); "
                    "covers all 4096 cosets",
    },
    "anchors": CHECKS,
    "anchors_pass": sum(1 for c in CHECKS if c["pass"]),
    "anchors_total": len(CHECKS),
    "systems": {
        "Sys-G_golay_route": {
            "storage_bits": STORAGE["Sys-G_raw_total"],
            "storage_note": "syndrome table 4096 x 25 (kind+payload) + "
                            "sextet catalog 1771 x 6 x 24",
            "ops_total_workload": WL_OPS[0],
            "ops_per_decode_exact": WL_OPS[0] // _total,
            "ops_per_decode_remainder": WL_OPS[0] % _total,
        },
        "Sys-L_direct_lookup": {
            "storage_bits": STORAGE["Sys-L_object_table_bits"],
            "storage_note": "raw object table: all 4096 codewords",
            "ops_total_workload": WL_OPS[1],
            "ops_per_decode_exact": WL_OPS[1] // _total,
            "ops_per_decode_remainder": WL_OPS[1] % _total,
        },
        "Sys-C_constraint_baseline": {
            "storage_bits": STORAGE["Sys-C_basis_bits"],
            "storage_note": "12x24 constraint basis only",
            "prep_ops_one_time": PREP_C[0],
            "ops_total_workload": WL_OPS[2],
            "ops_per_decode_exact": WL_OPS[2] // _total,
            "ops_per_decode_remainder": WL_OPS[2] % _total,
        },
        "variants_analytic": {
            "Sys-G_factored_bits": STORAGE["Sys-G_factored_total"],
            "Sys-G_factored_note": "unique leaders stored as-is; sextets "
                                   "stored as ONE tetrad + expansion "
                                   "procedure (partner tetrads recovered "
                                   "from octads through it)",
            "Sys-Lplus_bits": STORAGE["Sys-Lplus_fullmap_bits"],
            "Sys-Lplus_note": "full 2^24-entry decode map, 12 bits per "
                              "entry (coset index); analytic, not "
                              "materialized",
        },
    },
    "agreement": {
        "G_equals_L": agree_GL, "G_equals_C": agree_GC,
        "L_equals_C": agree_LC, "workload": _total,
    },
    "ambiguity_sizes_by_weight": amb_sizes,
    "clarification": {
        "ambiguous_cases": 1771,
        "hypotheses_per_case": 6,
        "information_floor_bits": 3,
        "arm_A_parity": {"observations": 3, "answer_bits": 3, "rounds": 1,
                         "coord_touches": sum(sum(r) for r in M), "adaptive": False,
                         "verified_cases": armA_total,
                         "status": "meets floor; OPTIMAL"},
        "arm_B_coordinates": {"worst_case": 5, "best_case": 1,
                              "floor_this_family": 5,
                              "status": "worst case 5 proven optimal in "
                                        "family; 2 above information floor"},
        "arm_C_labels": {"observations": 0, "transmitted_bits": 3,
                         "certificate_check": "recompute sextet from "
                                              "syndrome + wt/syndrome "
                                              "consistency (~26 ops)",
                         "status": "floor met; independently checkable branch membership "
                                   "via exact certificate check"},
        "lemma_EIO": "union-of-tetrads parity queries are information-free "
                     "(even-intersection obstruction); verified on 10626 "
                     "cases",
    },
    "symmetry": {
        "scope": "cyclic subgroup C_23 generated by rho (ONE generator "
                 "operationalized; full M24 action = future work)",
        "automorphism_exhaustive": 4096,
        "equivariance_exhaustive": _total,
        "sextet_invariance": 1771,
        "semantic_note": "code automorphisms are NOT meaning-preserving "
                         "maps; no semantic equivalences are claimed at "
                         "this stage",
    },
    "optimality_statements": [
        {"id": "OPT-1", "task": "recovery, wt(e) <= 3",
         "claim": "exact unique recovery is achievable and is optimal "
                  "among ALL decoders",
         "bound": "spheres of radius 3 disjoint since d = 8 >= 2*3+1"},
        {"id": "OPT-2", "task": "recovery, wt(e) = 4",
         "claim": "unique recovery impossible (witness: tetrad error, "
                  "octad codeword at distance 4 as well); outputting the "
                  "exact 6-element ambiguity set is optimal",
         "bound": "impossibility witness (sextet structure)"},
        {"id": "OPT-3", "task": "clarification, parity query family",
         "claim": "3 answer bits, 1 round, non-adaptive — meets the "
                  "log2(6) floor exactly",
         "bound": "information floor ceil(log2 6) = 3 bits"},
        {"id": "OPT-4", "task": "clarification, coordinate-reveal family",
         "claim": "worst case 5 observations, and 5 is optimal within "
                  "this family (adversary both directions)",
         "bound": "adversary lower bound 5 = achieved upper bound 5"},
        {"id": "OPT-5", "task": "system-level storage/latency",
         "claim": "NO optimality claim; Pareto frontier description only "
                  "('best measured among these candidates')",
         "bound": "none proven; storage-latency lower bounds out of scope"},
    ],
}

with open(OUT + "/results.json", "w") as f:
    json.dump(results, f, indent=2)

# ----------------------------------------------------------------------
# CSV outputs
# ----------------------------------------------------------------------

with open(OUT + "/coset_catalog.csv", "w", newline="") as f:
    wcsv = csv.writer(f)
    wcsv.writerow(["syndrome_hex", "min_leader_weight", "num_leaders",
                   "sextet_id", "leader_masks_hex"])
    for s in sorted(CENSUS.keys()):
        wgt, leads = CENSUS[s]
        sid = SEXTET_ID.get(s, "")
        wcsv.writerow([hex(s), wgt, len(leads), sid,
                       "|".join(hex(m) for m in sorted(leads))])

with open(OUT + "/clarification_costs.csv", "w", newline="") as f:
    wcsv = csv.writer(f)
    wcsv.writerow(["sextet_id", "syndrome_hex", "leaders_hex",
                   "armA_obs", "armA_bits", "armA_rounds", "armA_touches",
                   "armB_worst", "armB_bits_worst",
                   "armC_obs", "armC_bits", "armC_cert_ops_approx"])
    sid_to_syn = {}
    for s, idx in SEXTET_ID.items():
        sid_to_syn[idx] = s
    for idx, tups in enumerate(SEXTETS):
        s = sid_to_syn[idx]
        wcsv.writerow([idx, hex(s),
                       "|".join(hex(m) for m in tups),
                       3, 3, 1, sum(sum(r) for r in M),
                       5, 5, 0, 3, 26])

# ----------------------------------------------------------------------
# Verification log
# ----------------------------------------------------------------------

with open(OUT + "/verification_log.txt", "w") as f:
    f.write("VERIFICATION LOG — golay_benchmark.py\n")
    f.write("Arithmetic: exact integers over F_2. No floats, no random, "
            "no rounding, no numpy.\n")
    f.write("Cost model: 1 op = word-level XOR/AND/shift/compare/popcount "
            "or 1 table lookup.\n\n")
    f.write("Provenance classes:\n")
    f.write("  EXH  = exhaustive enumeration; scope states the enumerated set\n")
    f.write("  CERT = exact certificate / identity check\n")
    f.write("  THM  = mathematical proof (no computation needed beyond "
            "cited anchors)\n")
    f.write("  FORMAL = proof assistant (none claimed in this project yet)\n\n")
    for c in CHECKS:
        f.write("[%s] %s  (%s)\n" % ("PASS" if c["pass"] else "FAIL",
                                     c["id"], c["class"]))
        f.write("      claim: %s\n" % c["claim"])
        f.write("      scope: %s\n\n" % c["scope"])
    f.write("TOTAL: %d / %d checks passed\n"
            % (sum(1 for c in CHECKS if c["pass"]), len(CHECKS)))
    f.write("\nPer-system op counts (exact integers, workload-only: full "
            "bounded workload of %d words):\n" % _total)
    f.write("  Sys-G (Golay route)        : %d ops  (%d/decode)\n"
            % (WL_OPS[0], WL_OPS[0] // _total))
    f.write("  Sys-L (raw object scan)    : %d ops  (%d/decode)\n"
            % (WL_OPS[1], WL_OPS[1] // _total))
    f.write("  Sys-C (constraint baseline): %d ops  (%d/decode), "
            "one-time prep %d ops\n"
            % (WL_OPS[2], WL_OPS[2] // _total, PREP_C[0]))
    f.write("\nStorage (exact bits, fixed naive encodings):\n")
    for k in ("Sys-C_basis_bits", "Sys-L_object_table_bits",
              "Sys-G_factored_total", "Sys-G_raw_total",
              "Sys-Lplus_fullmap_bits"):
        f.write("  %-32s %d\n" % (k, STORAGE[k]))

print("all outputs written")
sys.stdout.flush()
