# Exact integer analysis of a [24,12] code H=[A|I12] given the 12 columns of A (12-bit ints).
import sys, itertools
cols=[int(x) for x in sys.argv[1:13]]+[1<<i for i in range(12)]
def syn(e): 
    s=0
    for j in range(24):
        if e>>j&1: s^=cols[j]
    return s
# codewords: message m (12 bits) on coords 0..11, parity bits = syndrome of message part
code=[]
for m in range(4096):
    s=0
    for j in range(12):
        if m>>j&1: s^=cols[j]
    code.append(m | (s<<12))
wd=[0]*25
for c in code: wd[bin(c).count('1')]+=1
print("weight distribution", {w:a for w,a in enumerate(wd) if a})
cnt={}
low={w:[] for w in range(5)}
for w in range(5):
    for S in itertools.combinations(range(24),w):
        e=sum(1<<j for j in S); s=syn(e); cnt.setdefault(s,[]).append(e)
N=[len(cnt.get(s,[])) for s in range(4096)]
print("max N",max(N))
from collections import Counter
print("hist",sorted(Counter(N).items()))
# coset leader weights
lead=[min(bin(e).count('1') for e in cnt[s]) if s in cnt else 99 for s in range(4096)]
print("cosets with no word of weight<=4:",sum(1 for s in range(4096) if s not in cnt))
# for weight<=3 errors: is e the unique min weight in its coset?
for w in range(4):
    uniq=0; tot=0
    for S in itertools.combinations(range(24),w):
        e=sum(1<<j for j in S); L=cnt[syn(e)]; tot+=1
        if all(bin(x).count('1')>w for x in L if x!=e): uniq+=1
    print("weight",w,"errors uniquely minimal in coset:",uniq,"of",tot)
