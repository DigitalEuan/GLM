# EXPLORATORY: design [24,12] codes that contain a large subcode of minimum distance >= 9,
# so that a short LINEAR sender-side tag (12 - k' bits) resolves every weight<=4 corruption.
import random, sys, json
from codetools import *
rng=random.Random(int(sys.argv[1]) if len(sys.argv)>1 else 1)
def grow(basis, target_k, dreq, attempts=20000):
    sp=span(basis)
    for _ in range(attempts):
        if len(basis)==target_k: break
        v=rng.getrandbits(24)
        if all(pc(x^v)>=dreq for x in sp):
            basis=basis+[v]; sp=sp+[x^v for x in sp]
    return basis
results=[]
for kp in [8,7,6]:
    best=None
    for trial in range(300):
        D=grow([],kp,9)
        if len(D)<kp: continue
        C=grow(D,12,7,attempts=200000)
        if len(C)<12: continue
        m=metrics(C)
        key=(not m['quasi_perfect'], m['silent4'])
        if best is None or key<best[0]: best=(key,C,m)
        if trial>40 and best: break
    if best:
        print(f"k'={kp}: tag bits {12-kp}: metrics {best[2]}")
        results.append(dict(kprime=kp,tag_bits=12-kp,rows=best[1],metrics=best[2]))
    else:
        print(f"k'={kp}: no [24,12,>=7] extension found")
json.dump(results,open('tag_design_results.json','w'),indent=1)
