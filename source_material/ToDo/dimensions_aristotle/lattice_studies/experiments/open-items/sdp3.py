# EXPLORATORY float SDP: Schrijver's triple bound (Terwilliger algebra) combined with the
# "point type" moment constraints (1st, 2nd, 3rd moments of the list sizes n_a(y)).
# Question: is there C in F2^24, |C|=4096, min distance >= dmin, with every radius-4 ball
# holding <= L codewords?   Infeasible => no (pending exact certification).
import itertools, sys, time
from math import comb
import numpy as np, cvxpy as cp
from schrijver import gamma, beta
from lp3 import Q
n=24; M=4096; R=4
def canon(i,j,t):
    k=i+j-2*t
    # the three distances (i,j,k); the overlap t determined by i,j,k
    a,b,c=sorted((i,j,k))
    return (a,b,(a+b-c)//2)
def build(L,dmin,third=True,solver='CLARABEL',verbose=False):
    cfgs=[(i,j,t) for i in range(n+1) for j in range(n+1) for t in range(min(i,j)+1) if i+j-t<=n]
    can=sorted(set(canon(*c) for c in cfgs))
    bad=lambda c: any(0<d<dmin for d in (c[0],c[1],c[0]+c[1]-2*c[2]))
    var={c:k for k,c in enumerate(can)}
    x=cp.Variable(len(can))
    def X(i,j,t): 
        c=canon(i,j,t); return x[var[c]]
    cons=[X(0,0,0)==1, x>=0]
    for c in can:
        if bad(c): cons.append(x[var[c]]==0)
    for (i,j,t) in cfgs:
        cons.append(X(i,j,t)<=X(i,0,0))
        cons.append(X(i,0,0)+X(j,0,0)<=1+X(i,j,t))
    cons.append(sum(comb(n,i)*X(i,0,0) for i in range(n+1))==M)
    for k in range(n//2+1):
        idx=list(range(k,n-k+1)); m=len(idx)
        # diagonal scaling for conditioning
        s=[1/np.sqrt(float(comb(n-2*k,i-k))*comb(n,i)) for i in idx]
        B1=[[0]*m for _ in range(m)]; B2=[[0]*m for _ in range(m)]
        for a,i in enumerate(idx):
            for b,j in enumerate(idx):
                e1=0; e2=0
                for t in range(min(i,j)+1):
                    if i+j-t>n: continue
                    be=beta(n,i,j,k,t)
                    if be==0: continue
                    f=be*s[a]*s[b]
                    e1=e1+f*X(i,j,t); e2=e2+f*(X(i+j-2*t,0,0)-X(i,j,t))
                B1[a][b]=e1; B2[a][b]=e2
        M1=cp.bmat(B1); M2=cp.bmat(B2)
        cons+=[(M1+M1.T)/2>>0,(M2+M2.T)/2>>0]
    # point types
    types=[t for t in itertools.product(*[range(L+1)]*(R+1)) if sum(t)<=L and t[0]<=1]
    def ok(t):
        for a in range(R+1):
            for b in range(R+1):
                if 0<a+b<dmin:
                    if a==b and t[a]>=2: return False
                    if a!=b and t[a]>=1 and t[b]>=1: return False
        return True
    types=[t for t in types if ok(t)]
    y=cp.Variable(len(types))
    T=np.array(types,dtype=float)
    cons+=[y>=0, cp.sum(y)==2**n/M]
    for a in range(R+1): cons.append(T[:,a]@y==comb(n,a))
    for a in range(R+1):
        for b in range(a,R+1):
            rhs=sum(comb(n,w)*X(w,0,0)*sum(comb(w,i)*comb(n-w,a-i) for i in range(w+1) if 0<=a-i<=n-w and (w-i)+(a-i)==b) for w in range(n+1))
            cons.append((T[:,a]*T[:,b])@y==rhs)
    if third:
        for a in range(R+1):
            for b in range(a,R+1):
                for c in range(b,R+1):
                    rhs=0
                    for (i,j,t) in cfgs:
                        q=Q((i,j,t),a,b,c)
                        if q: rhs=rhs+q*gamma(n,i,j,t)*X(i,j,t)
                    # rescale equation
                    sc=1.0/max(1,comb(n,a)*comb(n,b)*comb(n,c))**0.5
                    cons.append(sc*((T[:,a]*T[:,b]*T[:,c])@y)==sc*rhs)
    prob=cp.Problem(cp.Minimize(0),cons)
    t0=time.time()
    prob.solve(solver=solver,verbose=verbose)
    return prob.status,time.time()-t0
if __name__=="__main__":
    jobs=[(6,8),(5,8),(4,1),(5,6),(5,7)]
    if len(sys.argv)>1: jobs=[tuple(map(int,a.split(','))) for a in sys.argv[1:]]
    for L,d in jobs:
        for third in (False,True):
            st,tm=build(L,d,third)
            print(f"L={L} dmin>={d} third={third}: {st} ({tm:.1f}s)",flush=True)
