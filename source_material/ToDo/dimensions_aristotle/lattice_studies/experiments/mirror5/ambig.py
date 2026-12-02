# Exact integer census: for each error weight w<=4 and list size k, the number of weight-w
# errors whose coset holds k words of weight <=4. Integer arithmetic only.
import sys, itertools
from collections import Counter
def census(cols):
    cols=cols+[1<<i for i in range(12)]
    by={}
    errs=[]
    for w in range(5):
        for S in itertools.combinations(range(24),w):
            s=0
            for j in S: s^=cols[j]
            errs.append((w,s)); by[s]=by.get(s,0)+1
    t=Counter((w,by[s]) for w,s in errs)
    return t
G=None
if __name__=="__main__":
    cols=[int(x) for x in sys.argv[1:13]]
    t=census(cols)
    for w in range(5):
        print(w,{k:t[(w,k)] for k in range(1,13) if t[(w,k)]})
