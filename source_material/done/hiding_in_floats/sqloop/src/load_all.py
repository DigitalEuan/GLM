import sys, glob, os, math, pickle, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
from sources import *
import paths
from multiprocessing import Pool

def one(job):
    kind, path = job
    try:
        n, a = (jlevy if kind == "jlevy" else cert)(path)
        if len(a) != n:
            return kind, path, None, "count"
        return kind, path, (n, a), None
    except Exception as e:
        return kind, path, None, "%s: %s" % (type(e).__name__, str(e)[:80])

if __name__ == "__main__":
    jobs = [("jlevy", p) for p in sorted(glob.glob(JLEVY + "/*.yaml"))] if JLEVY else []
    for p in sorted(glob.glob(MISHA + "/*/*.cert")) if MISHA else []:
        m = re.search(r"n(\d+)\.cert", p)
        if m and int(m.group(1)) <= 2000:
            jobs.append(("misha", p))
    res, bad = {}, []
    with Pool(2) as pool:
        for kind, path, rec, err in pool.imap_unordered(one, jobs, chunksize=4):
            if rec:
                res[(kind, rec[0])] = rec[1]
            else:
                bad.append((path, err))
    os.makedirs(paths.DATA, exist_ok=True)
    pickle.dump(res, open(os.path.join(paths.DATA, "public.pkl"), "wb"))
    print(len(res), "loaded;", len(bad), "failed"); print(bad[:5])
