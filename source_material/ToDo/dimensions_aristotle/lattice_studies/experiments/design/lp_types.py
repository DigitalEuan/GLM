# EXPLORATORY float LP (scout).  "Point-type" relaxation for codes C in F2^24, |C| = 4096.
# For each received word y let n_a(y) = #codewords at distance exactly a from y (a=0..4).
# The list size at radius 4 is N(y) = sum_a n_a(y).  If N(y) <= L for all y, then the
# numbers x_t = #{y of type t}/|C| and the distance distribution A_w satisfy:
#   sum_t x_t = 2^24/|C|,  sum_t x_t n_a = C(24,a),
#   sum_t x_t n_a n_b = sum_w A_w P_ab(w)      (pair counting),
#   Delsarte:  sum_w A_w K_k(w) >= 0,  A_0 = 1, sum_w A_w = |C|.
# Infeasibility for L proves (after exact certification) that every 4096-word code has
# some y with N(y) >= L+1.
import itertools, sys
from math import comb
import numpy as np
from scipy.optimize import linprog
n=24; M=4096; R=4
def K(k,x): return sum((-1)**j*comb(x,j)*comb(n-x,k-j) for j in range(k+1))
def P(a,b,w):
    s=0
    for i in range(0,w+1):
        j=a-i
        if j<0 or j>n-w: continue
        if (w-i)+j==b: s+=comb(w,i)*comb(n-w,j)
    return s
def run(L, dmin=1, extra_types_filter=None, verbose=True):
    types=[t for t in itertools.product(range(2),range(L+1),range(L+1),range(L+1),range(L+1)) if sum(t)<=L]
    # basic geometric sanity: n0=1 means y is a codeword; then codewords at distance 1..4 from it
    if dmin>1:
        types=[t for t in types if not (t[0]==1 and sum(t[1:dmin])>0)]
        # two codewords at distance < dmin cannot both be within ... : a+b<dmin with na,nb>0 impossible
        def ok(t):
            for a in range(R+1):
                for b in range(R+1):
                    if a+b<dmin:
                        if a==b and t[a]>=2: return False
                        if a!=b and t[a]>=1 and t[b]>=1: return False
            return True
        types=[t for t in types if ok(t)]
    nt=len(types); nw=n  # A_1..A_24
    nv=nt+nw
    Aeq=[];beq=[]
    Aeq.append([1]*nt+[0]*nw); beq.append(2**n//M)
    for a in range(R+1):
        Aeq.append([t[a] for t in types]+[0]*nw); beq.append(comb(n,a))
    for a in range(R+1):
        for b in range(a,R+1):
            row=[t[a]*t[b] for t in types]+[-P(a,b,w) for w in range(1,n+1)]
            Aeq.append(row); beq.append(P(a,b,0))
    Aeq.append([0]*nt+[1]*nw); beq.append(M-1)
    Aub=[];bub=[]
    for k in range(1,n+1):
        Aub.append([0]*nt+[-K(k,w) for w in range(1,n+1)]); bub.append(K(k,0))
    bounds=[(0,None)]*nt+[(0,0) if w<dmin else (0,None) for w in range(1,n+1)]
    res=linprog(np.zeros(nv),A_ub=Aub,b_ub=bub,A_eq=Aeq,b_eq=beq,bounds=bounds,method='highs')
    if verbose: print(f"L={L} dmin>={dmin}: #types={nt} status={res.status} ({res.message[:60]})")
    return res
for L in [4,5,6]:
    for d in [1,5,7,8]:
        run(L,d)
