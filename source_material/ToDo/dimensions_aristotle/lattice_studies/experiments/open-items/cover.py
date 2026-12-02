import sys
sys.path.insert(0,'../design')
from golay_common import ROWS
G23=[r & ((1<<23)-1) for r in ROWS]
def enc(f,m):
    c=0
    for i in range(12):
        if (m>>i)&1: c^=G23[i]
    return c | ((bin(f&m).count('1')&1)<<23)
W=set()
for line in open('golay23_ext_witness.txt'):
    a=list(map(int,line.split())); W.add((a[0],tuple(a[1:])))
W=list(W); print("distinct witnesses",len(W))
def covers(w):
    y,ms=w
    return frozenset(f for f in range(4096) if all(bin(y^enc(f,m)).count('1')<=4 for m in ms))
cov=[covers(w) for w in W]
left=set(range(4096)); chosen=[]
while left:
    k=max(range(len(W)),key=lambda i:len(cov[i]&left))
    chosen.append(W[k]); left-=cov[k]
print("cover size",len(chosen))
for w in chosen: print(w)
