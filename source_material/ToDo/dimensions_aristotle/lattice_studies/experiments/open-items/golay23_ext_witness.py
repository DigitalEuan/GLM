# Generates the witness table for RequestProject/GLM/GolayExtMirror.lean (exact integers).
# For every f in F2^12 (bit k of f = coefficient of message bit k) the code
#   C_f = { (golay23(m), f.m) }  (golay23 = Golay24 punctured at coordinate 23)
# has a received word y with six codewords within distance 4.  Row f of the table is
# (y, [m1..m6]).  Message bit k <-> bit k of the integer; word bit j <-> bit j.
import itertools, sys
sys.path.insert(0,'../design')
from golay_common import ROWS
G23=[r & ((1<<23)-1) for r in ROWS]
def enc(f,m):
    c=0
    for i in range(12):
        if (m>>i)&1: c^=G23[i]
    par=bin(f&m).count('1')&1
    return c | (par<<23)
low=[0]
for w in range(1,5):
    for s in itertools.combinations(range(24),w): low.append(sum(1<<i for i in s))
rows=[]
for f in range(4096):
    code={enc(f,m):m for m in range(4096)}
    # syndrome-free approach: bucket low-weight words by coset representative = min over code? use
    # a parity-check derived from systematic form: here simply hash e -> canonical coset key.
    # Coset key: reduce e by a basis of the code to a canonical form (Gaussian elimination).
    basis=[]  # (pivotbit, vector)
    for i in range(12):
        v=enc(f,1<<i)
        for p,b in basis:
            if (v>>p)&1: v^=b
        if v:
            p=v.bit_length()-1
            basis=[(q,(b^v) if (b>>p)&1 else b) for q,b in basis]
            basis.append((p,v))
    def key(e):
        for p,b in basis:
            if (e>>p)&1: e^=b
        return e
    buckets={}
    for e in low: buckets.setdefault(key(e),[]).append(e)
    best=max(buckets.values(),key=len)
    assert len(best)>=6
    y=best[0]
    ms=[]
    for e in best[:6]:
        c=y^e
        assert c in code and bin(y^c).count('1')<=4
        ms.append(code[c])
    assert len(set(ms))==6
    rows.append((y,ms))
with open('golay23_ext_witness.txt','w') as fh:
    for y,ms in rows: fh.write(f"{y} {' '.join(map(str,ms))}\n")
print("ok", len(rows))
