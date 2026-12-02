# Float LP scout (not a certificate): Delsarte LP lower bound on sum_w A_w I(w)
import numpy as np
from math import comb
from scipy.optimize import linprog
n=24; M=4096; r=4
def I(w):
    return sum(comb(w,a)*comb(n-w,b) for a in range(w+1) for b in range(n-w+1) if a+b<=r and (w-a)+b<=r)
def K(k,x):
    return sum((-1)**j*comb(x,j)*comb(n-x,k-j) for j in range(k+1))
Iw=[I(w) for w in range(n+1)]
print("I(w):",Iw[:10])
def solve(dmin=1, extra=None):
    ws=list(range(dmin,n+1))
    c=[Iw[w] for w in ws]
    A_ub=[[-K(k,w) for w in ws] for k in range(1,n+1)]
    b_ub=[K(k,0) for k in range(1,n+1)]
    A_eq=[[1]*len(ws)]; b_eq=[M-1]
    res=linprog(c,A_ub=A_ub,b_ub=b_ub,A_eq=A_eq,b_eq=b_eq,bounds=[(0,None)]*len(ws),method='highs')
    return res.fun, dict(zip(ws,np.round(res.x,3)))
for d in [1,2,3,4,5,6,7,8]:
    f,x=solve(d)
    print(f"dmin>={d}: min sum_(w>=1) A_w I(w) = {f:.3f}   ; L>= {(f+Iw[0])/Iw[0]:.4f}")
