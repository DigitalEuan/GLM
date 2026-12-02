# Float Delsarte LP scout for A(n,d) (not a certificate)
from math import comb
from scipy.optimize import linprog
def K(n,k,x): return sum((-1)**j*comb(x,j)*comb(n-x,k-j) for j in range(k+1))
def lpA(n,d):
    ws=list(range(d,n+1))
    res=linprog([-1]*len(ws),A_ub=[[-K(n,k,w) for w in ws] for k in range(1,n+1)],b_ub=[K(n,k,0) for k in range(1,n+1)],bounds=[(0,None)]*len(ws),method='highs')
    return 1-res.fun
for n,d in [(24,9),(25,10),(24,10),(24,12),(24,8),(23,7)]:
    print(n,d,round(lpA(n,d),3))
