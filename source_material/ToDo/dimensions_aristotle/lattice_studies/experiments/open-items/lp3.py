# EXPLORATORY float LP with third moments ("point types + triple configurations").
# For every code C in F2^24, |C|=4096, define for each received word y the type
# t(y) = (n_0..n_R) with n_a = #codewords at distance exactly a.  If every radius-R ball
# holds <= L codewords then the type multiset and the triple-configuration counts satisfy
# the linear constraints below.  Infeasibility => no such code (after exact certification).
import itertools, sys
from math import comb
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
n=24; M=4096; R=4
def Kr(k,x): return sum((-1)**j*comb(x,j)*comb(n-x,k-j) for j in range(k+1))
def configs(dmin):
    out=[]
    for i in range(n+1):
        for j in range(n+1):
            for t in range(min(i,j)+1):
                if i+j-t>n: continue
                k=i+j-2*t
                ok=all(not(0<d<dmin) for d in (i,j,k))
                if ok: out.append((i,j,t))
    return out
def Q(cfg,a,b,c):
    i,j,t=cfg; r=n-i-j+t; s=0
    for al in range(t+1):
        for be in range(i-t+1):
            for ga in range(j-t+1):
                de=a-al-be-ga
                if de<0 or de>r: continue
                if (t-al)+(i-t-be)+ga+de!=b: continue
                if (t-al)+be+(j-t-ga)+de!=c: continue
                s+=comb(t,al)*comb(i-t,be)*comb(j-t,ga)*comb(r,de)
    return s
def run(L,dmin=1,third=True):
    types=[t for t in itertools.product(*[range(L+1)]*(R+1)) if sum(t)<=L and t[0]<=1]
    def ok(t):
        for a in range(R+1):
            for b in range(R+1):
                if 0<a+b<dmin or (a+b==0 and False):
                    if a==b and t[a]>=2: return False
                    if a!=b and t[a]>=1 and t[b]>=1: return False
        return True
    types=[t for t in types if ok(t)]
    cf=configs(dmin); ci={c:k for k,c in enumerate(cf)}
    nt=len(types); nA=n+1; nX=len(cf) if third else 0
    oA=nt; oX=nt+nA; nv=nt+nA+nX
    rows=[];rhs=[]
    def add(d,b): rows.append(d); rhs.append(b)
    add({k:1 for k in range(nt)}, 2**n/M)
    for a in range(R+1):
        add({k:types[k][a] for k in range(nt)}, comb(n,a))
    def P(a,b,w):
        return sum(comb(w,i)*comb(n-w,a-i) for i in range(w+1) if 0<=a-i<=n-w and (w-i)+(a-i)==b)
    for a in range(R+1):
        for b in range(a,R+1):
            d={k:types[k][a]*types[k][b] for k in range(nt)}
            for w in range(n+1):
                p=P(a,b,w)
                if p: d[oA+w]=d.get(oA+w,0)-p
            add(d,0)
    add({oA+0:1},1)
    add({oA+w:1 for w in range(n+1)},M)
    for w in range(1,dmin): add({oA+w:1},0)
    if third:
        for a in range(R+1):
            for b in range(a,R+1):
                for c in range(b,R+1):
                    d={k:types[k][a]*types[k][b]*types[k][c] for k in range(nt)}
                    for k,cfg in enumerate(cf):
                        q=Q(cfg,a,b,c)
                        if q: d[oX+k]=d.get(oX+k,0)-q
                    add(d,0)
        for i in range(n+1):
            d={oX+k:1 for k,c in enumerate(cf) if c[0]==i}
            d[oA+i]=-M; add(d,0)
        for k,(i,j,t) in enumerate(cf):
            if (i,j,t)!=(j,i,t) and (j,i,t) in ci and ci[(j,i,t)]>k: add({oX+k:1,oX+ci[(j,i,t)]:-1},0)
            o=(i,i+j-2*t,i-t)
            if o in ci and ci[o]>k: add({oX+k:1,oX+ci[o]:-1},0)
            if j==0: add({oX+k:1,oA+i:-1},0)
    A=lil_matrix((len(rows),nv))
    for r,d in enumerate(rows):
        for k,v in d.items(): A[r,k]=v
    Aub=lil_matrix((n,nv)); bub=[]
    for kk in range(1,n+1):
        for w in range(n+1): Aub[kk-1,oA+w]=-Kr(kk,w)
        bub.append(0)
    res=linprog(np.zeros(nv),A_ub=Aub.tocsr(),b_ub=bub,A_eq=A.tocsr(),b_eq=rhs,bounds=[(0,None)]*nv,method='highs')
    return res,types,cf
if __name__=="__main__":
    for (L,dmin) in [(4,1),(5,6),(5,7),(5,1)]:
        for third in (False,True):
            res,types,cf=run(L,dmin,third)
            print(f"L={L} dmin>={dmin} third={third} #types={len(types)} #cfg={len(cf)} status={res.status} {res.message[:40]}",flush=True)
