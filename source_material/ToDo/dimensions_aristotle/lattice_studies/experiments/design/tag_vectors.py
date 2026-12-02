# Construct 7 masks u_1..u_7 such that every octad o of G24 has odd |o & u_k| for some k
# (so the linear tag c -> (<u_k,c>)_k separates all codeword pairs at distance 8).
from golay_common import *
import random
random.seed(5)
def ok(us): return all(any(pc(o&u)&1 for u in us) for o in OCTADS)
# kernel on G must be a [24,5,12] subcode. Build from the subcode found before:
SUB=[9327737, 13457734, 6470264, 15780268, 715235]
span=[0]
for b in SUB: span+=[x^b for x in span]
assert all(pc(x)>=12 for x in span if x)
# vectors orthogonal to SUB: brute force over masks would be 2^24; instead random sampling
def orth(u): return all(pc(u&b)%2==0 for b in SUB)
us=[]
Gset=set(CODE)
while not ok(us):
    u=random.getrandbits(24)
    if not orth(u): continue
    # require u independent of current us modulo G: check the tag map rank increases
    cand=us+[u]
    # rank of map G -> F2^len : number of distinct images
    imgs=set(tuple(pc(c&v)&1 for v in cand) for c in CODE)
    if len(imgs)==2**len(cand): us=cand
print("masks:",us, "ok:",ok(us), "len",len(us))
