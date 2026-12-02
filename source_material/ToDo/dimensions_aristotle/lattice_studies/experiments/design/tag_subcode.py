# Search for a 5-dimensional subcode of G24 with minimum weight 12 (a [24,5,12] subcode).
# If it exists, a LINEAR non-interactive 7-bit tag separating all octad-adjacent codewords exists.
import random
from golay_common import *
random.seed(1)
heavy=[c for c in CODE if pc(c)>=12 and c]
def span_ok(basis,c):
    # all combos of basis with c must have weight >=12
    sp=[0]
    for b in basis:
        sp+= [x^b for x in sp]
    return all(pc(x^c)>=12 for x in sp)
found=None
for trial in range(2000):
    basis=[]
    cand=heavy[:]; random.shuffle(cand)
    for c in cand:
        if span_ok(basis,c):
            basis.append(c)
            if len(basis)==5: break
    if len(basis)==5: found=basis; break
print("found [24,5,12] subcode basis:", found)
