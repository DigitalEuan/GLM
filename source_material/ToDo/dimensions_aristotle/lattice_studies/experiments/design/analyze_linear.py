# Analyse a linear [24,12] code given by H=[A|I] columns (A as 12 ints). Exploratory.
import sys, itertools
from collections import Counter
cols=[int(x) for x in sys.argv[1:13]]+[1<<i for i in range(12)]
def syn(S):
    s=0
    for j in S: s^=cols[j]
    return s
low=[S for w in range(5) for S in itertools.combinations(range(24),w)]
by=dict()
for S in low: by.setdefault(syn(S),[]).append(S)
N=Counter({s:len(v) for s,v in by.items()})
mx=max(N.values())
# codewords: kernel of H
code=[]
for m in range(4096):
    # message bits on cols 0..11, parity bits chosen to make syndrome 0
    s=0
    for j in range(12):
        if (m>>j)&1: s^=cols[j]
    code.append(m | (s<<12))
wd=Counter(bin(c).count("1") for c in code)
print("weight distribution:",sorted(wd.items()))
print("max N:",mx, " #cosets at max:",sum(1 for v in N.values() if v==mx))
for s,v in by.items():
    if len(v)==mx:
        print(" coset",s,"words:",v)
