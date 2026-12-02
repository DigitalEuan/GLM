# Exploratory tools for binary linear [24,k] codes given by generator rows (24-bit ints).
import itertools
from collections import Counter
pc = lambda x: bin(x).count("1")
N=24
LOW=[sum(1<<j for j in S) for w in range(5) for S in itertools.combinations(range(N),w)]
assert len(LOW)==12951
def span(rows):
    sp=[0]
    for r in rows: sp+= [x^r for x in sp]
    return sp
def dmin(rows):
    return min(pc(x) for x in span(rows) if x)
def systematic_check(rows):
    """parity-check style syndrome function for the code spanned by rows (dimension 12):
    returns a function e -> coset id (canonical: min element of e+C is too slow, so use a
    linear projection from the dual)."""
    raise NotImplementedError
def dual_basis(rows):
    # Gaussian elimination to get basis of C^perp
    k=len(rows); M=list(rows)
    piv=[]
    r=0
    for col in range(N):
        sel=None
        for i in range(r,k):
            if (M[i]>>col)&1: sel=i;break
        if sel is None: continue
        M[r],M[sel]=M[sel],M[r]
        for i in range(k):
            if i!=r and (M[i]>>col)&1: M[i]^=M[r]
        piv.append(col); r+=1
        if r==k: break
    assert r==k, "rows dependent"
    free=[c for c in range(N) if c not in piv]
    dual=[]
    for f in free:
        v=1<<f
        for i,pcol in enumerate(piv):
            if (M[i]>>f)&1: v|=1<<pcol
        dual.append(v)
    return dual
def metrics(rows):
    k=len(rows); C=span(rows)
    H=dual_basis(rows)
    def syn(e):
        s=0
        for i,h in enumerate(H):
            if pc(h&e)&1: s|=1<<i
        return s
    cnt=Counter(); minw={}
    for e in LOW:
        s=syn(e); cnt[s]+=1
        if s not in minw: minw[s]=pc(e)
    nco=2**(N-k)
    covered=len(minw)
    wd=Counter(pc(c) for c in C)
    d=min(w for w in wd if w)
    # silent: weight-4 e whose coset has a strictly lighter word
    silent=sum(1 for e in LOW if pc(e)==4 and minw[syn(e)]<4)
    flagged=sum(1 for e in LOW if pc(e)==4 and minw[syn(e)]==4)
    corrects3 = all(cnt[syn(e)]>=1 and minw[syn(e)]==pc(e) for e in LOW if pc(e)<=3) and d>=7
    qp = corrects3 and covered==nco
    L4=max(cnt.values())
    return dict(k=k,d=d,A=dict(sorted(wd.items())),L4=L4,silent4=silent,flagged4=flagged,
                corrects3=corrects3,quasi_perfect=qp,uncovered_cosets=nco-covered)
def max_subcode_dim_lb(rows, dmin_req=9, tries=200, rng=None):
    """Heuristic lower bound on the max dimension of a subcode with min distance >= dmin_req."""
    import random
    rng=rng or random.Random(0)
    C=span(rows)
    heavy=[c for c in C if pc(c)>=dmin_req]
    best=[]
    for t in range(tries):
        rng.shuffle(heavy); basis=[]; sp=[0]
        for c in heavy:
            if all(pc(x^c)>=dmin_req for x in sp):
                basis.append(c); sp=sp+[x^c for x in sp]
        if len(basis)>len(best): best=basis
    return len(best), best
