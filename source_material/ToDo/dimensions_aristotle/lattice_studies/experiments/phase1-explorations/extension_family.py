#!/usr/bin/env python3
"""
EXPLORATORY (not formally verified).

The 4096 one-bit extensions of the [23,12,7] Golay code G23: the 24th bit of the codeword
for message m is parity(m & f) for a 12-bit mask f.  (f = all ones gives the extended
Golay code G24; f = 0 gives G23 with a dead coordinate.)

Every such code has minimum distance >= 7 (so it corrects all <= 3-bit errors) and covering
radius <= 4, so by the quasi-perfect criterion proved in Lean
(GLM.successProb_eq_qpBound_of_quasiPerfect) they all tie with G24 on the binary symmetric
channel.  This script measures how they differ on the negative space:

  * silent  = number of weight-4 error patterns whose coset contains a word of weight <= 3
              (a bounded-distance decoder silently returns the wrong codeword);
  * profile = histogram of (number of weight<=4 words per coset).

Pure Python, ~10 minutes.  Output summarised in STUDY-REPORT.md, section 5.
"""
from itertools import combinations
import collections

g = (1 << 11) | (1 << 9) | (1 << 7) | (1 << 6) | (1 << 5) | (1 << 1) | 1
rows23 = [g << i for i in range(12)]
pc = lambda x: bin(x).count('1')

lw = [0]
for w in range(1, 5):
    for S in combinations(range(24), w):
        v = 0
        for j in S:
            v |= 1 << j
        lw.append(v)


def reducer(rows):
    piv = {}
    for r in rows:
        x = r
        while x:
            h = x.bit_length() - 1
            if h in piv:
                x ^= piv[h]
            else:
                piv[h] = x
                break
    order = sorted(piv, reverse=True)

    def red(v):
        x = v
        for h in order:
            if x >> h & 1:
                x ^= piv[h]
        return x
    return red


summary = collections.Counter()
for f in range(4096):
    rows = [rows23[i] | (((f >> i) & 1) << 23) for i in range(12)]
    red = reducer(rows)
    cnt = collections.Counter()
    wmin = {}
    syn = {}
    for v in lw:
        s = red(v)
        syn[v] = s
        cnt[s] += 1
        wmin[s] = min(wmin.get(s, 99), pc(v))
    silent = sum(1 for v in lw if pc(v) == 4 and wmin[syn[v]] <= 3)
    prof = tuple(sorted(collections.Counter(cnt.values()).items()))
    summary[(len(cnt), max(cnt.values()), silent, prof)] += 1

for k, v in sorted(summary.items(), key=lambda kv: kv[0][2]):
    ncos, maxl, silent, prof = k
    print(f"{v:5d} codes | cosets hit {ncos} | max list {maxl} | silent wt-4 {silent:5d} | profile {prof}")
