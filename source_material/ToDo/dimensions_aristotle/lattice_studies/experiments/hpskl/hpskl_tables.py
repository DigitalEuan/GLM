# EXPLORATORY numbers for report 05 (HPSKL).  Exact integer arithmetic for the contact-graph
# counts; the Bures / trace-distance values are evaluated from closed-form formulas in floating
# point (formulas derived in report 05 sec. 2.3; only the trace-distance scaling is in Lean).
import sys, itertools
from math import sqrt
sys.path.insert(0,'../design')
from golay_common import CODE, OCTADS
# --- Leech minimal vectors (x sqrt8 scaling, norm 32), contact counts relative to a fixed x ---
def leech_min():
    V=[]
    for i,j in itertools.combinations(range(24),2):
        for si in (4,-4):
            for sj in (4,-4):
                v=[0]*24; v[i]=si; v[j]=sj; V.append(v)
    for o in OCTADS:
        S=[k for k in range(24) if (o>>k)&1]
        for T in range(256):
            if bin(T).count('1')%2: continue
            v=[0]*24
            for t,k in enumerate(S): v[k]= -2 if (T>>t)&1 else 2
            V.append(v)
    for c in CODE:
        base=[(2*((c>>k)&1)-1) for k in range(24)]
        for i in range(24):
            v=base[:]; v[i]*=-3; V.append(v)
    return V
V=leech_min(); assert len(V)==196560
x=V[0]; dist={}
for v in V:
    ip=sum(a*b for a,b in zip(x,v)); dist[ip]=dist.get(ip,0)+1
print("Leech: inner products with a fixed minimal vector:",dict(sorted(dist.items())))
print("  -> as rays (98280): overlap 1/2:",dist[16],"overlap 1/4:",dist[8],"overlap 0:",dist[0]//2)
# --- GLM phase states (2048 rays) ---
d={}
for c in CODE:
    w=bin(c).count('1'); ov=abs(24-2*w)/24; d[ov]=d.get(ov,0)+1
print("GLM phase codebook: |overlap| counts vs a fixed codeword:",d)
# --- Bures and trace distance after 5-qubit depolarizing noise ---
def bures(c,p,D=32):
    q=p/D
    rootF=sqrt((1-p)**2*c*c+4*q*(1-p+q))+(D-2)*q
    return sqrt(max(0.0,2*(1-rootF)))
def trace(c,p): return (1-p)*sqrt(1-c*c)
print("\noverlap  p     Bures    trace-dist   (pure-state pair, depolarizing on C^32)")
for name,c in (("Leech 1/2",0.5),("GLM 1/3",1/3),("Leech 1/4",0.25),("Hadamard 1/sqrt32",1/sqrt(32)),("orthogonal",0.0)):
    for p in (0.0,0.1,0.3):
        print(f"{name:18s} {p:.1f}  {bures(c,p):.4f}   {trace(c,p):.4f}")
