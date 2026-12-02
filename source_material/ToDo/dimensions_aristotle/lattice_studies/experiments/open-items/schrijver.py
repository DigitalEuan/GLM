# Schrijver (2005) Terwilliger-algebra block diagonalisation, generic n.
from math import comb, factorial
import numpy as np, itertools, random
def gamma(n,i,j,t):
    r=n-i-j+t
    if t<0 or i-t<0 or j-t<0 or r<0: return 0
    return factorial(n)//(factorial(r)*factorial(t)*factorial(i-t)*factorial(j-t))
def beta(n,i,j,k,t):
    s=0
    for u in range(n+1):
        a=comb(u,t)*comb(n-2*k,u-k) if u>=k else 0
        if a==0: continue
        if n-k-u<0 or i-u<0 or j-u<0: continue
        s+=(-1)**(u-t)*a*comb(n-k-u,i-u)*comb(n-k-u,j-u)
    return s
def triple_x(n,C):
    # x[i,j,t] = lambda/(|C| gamma)
    lam={}
    Cs=list(C)
    for u in Cs:
        for v in Cs:
            a=u^v; i=bin(a).count('1')
            for w in Cs:
                b=u^w; j=bin(b).count('1'); t=bin(a&b).count('1')
                lam[(i,j,t)]=lam.get((i,j,t),0)+1
    x={}
    for i in range(n+1):
        for j in range(n+1):
            for t in range(min(i,j)+1):
                g=gamma(n,i,j,t)
                if g: x[(i,j,t)]=lam.get((i,j,t),0)/(len(Cs)*g)
    return x
def blocks(n,x):
    out=[]
    for k in range(n//2+1):
        idx=list(range(k,n-k+1))
        B1=np.zeros((len(idx),)*2); B2=np.zeros((len(idx),)*2)
        for a,i in enumerate(idx):
            for b,j in enumerate(idx):
                for t in range(min(i,j)+1):
                    if (i,j,t) not in x: continue
                    be=beta(n,i,j,k,t)
                    B1[a,b]+=be*x[(i,j,t)]
                    B2[a,b]+=be*(x[(i+j-2*t,0,0)]-x[(i,j,t)])
        out.append((B1,B2))
    return out
if __name__=="__main__":
    random.seed(1)
    for n in (7,8,9):
        C=set(random.sample(range(2**n),12))
        x=triple_x(n,C)
        mn=min(min(np.linalg.eigvalsh(B1).min(),np.linalg.eigvalsh(B2).min()) for B1,B2 in blocks(n,x))
        print(n,"min eig",mn)
