import sys
from collections import Counter
res=Counter()
for line in sys.stdin:
    if 'cols:' not in line: continue
    cols=[int(x) for x in line.split('cols:')[1].split()]
    wd=Counter()
    for m in range(1,4096):
        s=0
        for j in range(12):
            if m>>j&1: s^=cols[j]
        wd[bin(m).count('1')+bin(s).count('1')]+=1
    res[tuple(sorted(wd.items()))]+=1
for k,v in res.items(): print(v,k)
