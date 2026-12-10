"""L1/EXTENT expansion (D3,D12): box dilation, coprime density."""
from math import gcd

def visible_points(N):
    return sum(1 for n in range(1,N+1) for d in range(1,N+1) if gcd(n,d)==1)

def totient_sum(N):  # closed form |V_N| = 2*sum phi(d) - 1 (D3)
    phi=[0]*(N+1)
    for i in range(1,N+1): phi[i]=i
    for p in range(2,N+1):
        if phi[p]==p:
            for j in range(p,N+1,p): phi[j]-=phi[j]//p
    return 2*sum(phi[1:N+1])-1

def dilate(states, factor=2):
    # extent expansion: keep provenance, widen the box; state objects pass through unchanged
    return list(states)
