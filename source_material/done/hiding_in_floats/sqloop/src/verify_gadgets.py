"""Independent check of a gadget file: no overlaps, inside the rectangle.

    python3 -I src/verify_gadgets.py data/gadgets.jsonl
"""
import json, sys, math, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import paths
import numpy as np
def overlap(a):
    # separating-axis penetration over all close pairs
    n=len(a); x,y,t=a[:,0],a[:,1],a[:,2]
    c,s=np.cos(t),np.sin(t)
    d=(x[:,None]-x[None,:])**2+(y[:,None]-y[None,:])**2
    I,J=np.nonzero(np.triu(d<2.0+1e-9,1))
    ax=np.stack([np.c_[c[I],s[I]],np.c_[-s[I],c[I]],np.c_[c[J],s[J]],np.c_[-s[J],c[J]]],1)
    dv=np.c_[x[J]-x[I],y[J]-y[I]]
    dist=np.abs((ax*dv[:,None,:]).sum(-1))
    def half(k): return (np.abs(ax[...,0]*c[k][:,None]+ax[...,1]*s[k][:,None])+np.abs(-ax[...,0]*s[k][:,None]+ax[...,1]*c[k][:,None]))/2
    gap=dist-half(I)-half(J)
    return float(-gap.max(1).min()) if len(I) else -1
worst=0; wout=0; lines=open(sys.argv[1]).readlines()
for L in lines:
    g=json.loads(L); a=np.array(g["state"])
    assert len(a)==g["w"]*g["h"]+g["d"]
    h=(np.abs(np.cos(a[:,2]))+np.abs(np.sin(a[:,2])))/2
    lo=min((a[:,0]-h).min(),(a[:,1]-h).min())
    hi=max((a[:,0]+h).max()-g["w"]-g["f"],(a[:,1]+h).max()-g["h"]-g["f"])
    worst=max(worst,overlap(a)); wout=max(wout,hi,-lo)
print(len(lines),"gadgets; worst overlap %.3g; worst containment violation %.3g"%(worst,wout))
