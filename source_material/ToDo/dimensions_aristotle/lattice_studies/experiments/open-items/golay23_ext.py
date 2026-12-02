# EXPLORATORY exhaustive check (exact integer arithmetic): all 4096 linear codes obtained from the
# perfect [23,12,7] Golay code by appending one linear parity coordinate f(m) (f in F2^12).
# These are the natural candidates for "distance 7, mirror 5".  For each code: min distance and
# worst radius-4 list size (= max number of weight<=4 words in a coset, linear code).
import itertools, sys
import numpy as np
sys.path.insert(0,'../design')
from golay_common import ROWS
G23=[r & ((1<<23)-1) for r in ROWS]      # puncture coordinate 23 -> [23,12,7]
low=[0]
for w in range(1,5):
    for s in itertools.combinations(range(24),w):
        low.append(sum(1<<i for i in s))
low=np.array(low,dtype=np.int64)
def parity_check(gen):
    # gen: 12 ints over 24 bits; return function word->syndrome via systematic reduction
    rows=list(gen); piv=[]
    for col in range(24):
        for i in range(len(piv),12):
            if (rows[i]>>col)&1:
                rows[len(piv)],rows[i]=rows[i],rows[len(piv)]
                for k in range(12):
                    if k!=len(piv) and (rows[k]>>col)&1: rows[k]^=rows[len(piv)]
                piv.append(col); break
        if len(piv)==12: break
    free=[c for c in range(24) if c not in piv]
    # H columns: for pivot col p_i -> A-part, free col f_j -> unit e_j ; codeword c satisfies
    # c_free = sum ... ; syndrome(y) = y_free + sum_i y_{p_i} * (rows[i] restricted to free)
    colsyn=[0]*24
    for j,f in enumerate(free): colsyn[f]=1<<j
    for i,p in enumerate(piv):
        v=0
        for j,f in enumerate(free):
            if (rows[i]>>f)&1: v|=1<<j
        colsyn[p]=v
    return np.array(colsyn,dtype=np.int64)
res={}
best=None
for f in range(4096):
    gen=[G23[i] | ((((f>>i)&1))<<23) for i in range(12)]
    cs=parity_check(gen)
    syn=np.zeros(len(low),dtype=np.int64)
    for b in range(24):
        syn^=np.where((low>>b)&1,cs[b],0)
    cnt=np.bincount(syn,minlength=4096)
    # min distance: weight of lightest nonzero codeword
    code=[0]
    for i in range(12):
        code=code+[c^gen[i] for c in code]
    d=min(bin(c).count('1') for c in code[1:])
    for c in code[:64]:   # sanity: codewords have zero syndrome
        sc=0
        for b in range(24):
            if (c>>b)&1: sc^=int(cs[b])
        assert sc==0
    key=(d,int(cnt.max()))
    res[key]=res.get(key,0)+1
print("(min distance, worst radius-4 list) : number of codes among the 4096 extensions")
for k in sorted(res): print(k, res[k])
