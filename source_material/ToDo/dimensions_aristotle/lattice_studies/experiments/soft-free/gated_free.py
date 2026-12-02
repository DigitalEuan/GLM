# EXPLORATORY Monte-Carlo (numpy floats, fixed seed): NOT a proof.
# Golay G24, BPSK (+1 for bit 0), AWGN.  Compares three ways of handling the triggered
# (4-flip, six-candidate) events:
#   A  hard decoding + mirror label on every trigger            (labels, no free use)
#   B  gated free resolution: on a trigger take the nearest candidate (= least reliable tetrad,
#      Lean `sqDist_flip_tetrad`); accept it for free iff ||r - phase c||^2 < 8 (Lean
#      `soft_certificate`), otherwise ask for the label
#   C  ungated free resolution: always take the nearest candidate, never ask
#   D  posterior gate: on a trigger take the nearest candidate; accept for free iff its exact
#      posterior probability (uniform prior, known sigma, all 4096 codewords) is >= 1-eps
# plus full soft maximum-likelihood decoding over all 4096 codewords for reference.
import sys, numpy as np
sys.path.insert(0,'../design')
from golay_common import CODE
S=np.array([[1-2*((c>>i)&1) for i in range(24)] for c in CODE],dtype=np.float64)  # 4096x24
rng=np.random.default_rng(20261012)
def run(ebn0_db,N=200000,B=20000):
    sigma=np.sqrt(1/(2*0.5*10**(ebn0_db/10)))
    st=dict(n=0,trig=0,A_lab=0,A_err=0,B_lab=0,B_err=0,C_err=0,ML_err=0,gate_all=0,gate_err=0,hard_wrong=0,D2_lab=0,D2_err=0,D3_lab=0,D3_err=0,free_ok=0)
    for _ in range(N//B):
        tx=rng.integers(0,4096,B)
        r=S[tx]+sigma*rng.standard_normal((B,24))
        hpm=np.sign(r); hpm[hpm==0]=1
        corr_h=hpm@S.T                      # 24-2*dH
        dH=(24-corr_h)/2
        dmin=dH.min(axis=1)
        corr_s=r@S.T
        ml=corr_s.argmax(axis=1)
        st['ML_err']+=int((ml!=tx).sum())
        rr=(r*r).sum(axis=1)
        trig=dmin==4
        st['n']+=B; st['trig']+=int(trig.sum())
        # untriggered: unique codeword within distance 3
        hd=dH.argmin(axis=1)
        un=~trig
        wrong_un=un&(hd!=tx)
        st['hard_wrong']+=int(wrong_un.sum())
        # candidate list on trigger: codewords at distance 4
        cand=(dH==4)
        true_in=cand[np.arange(B),tx]
        # A: label resolves iff true codeword in list
        st['A_lab']+=int(trig.sum()); st['A_err']+=int(wrong_un.sum()+(trig&~true_in).sum())
        # nearest candidate
        cs=np.where(cand,corr_s,-1e9); best=cs.argmax(axis=1); bestc=cs.max(axis=1)
        sq=rr+24-2*bestc
        gate=trig&(sq<8)
        # B
        freeok=gate&(best==tx)
        st['B_lab']+=int((trig&~gate).sum())
        st['B_err']+=int(wrong_un.sum()+(gate&(best!=tx)).sum()+(trig&~gate&~true_in).sum())
        st['free_ok']+=int((trig&(best==tx)).sum())
        # D: exact posterior of the chosen candidate
        z=corr_s/sigma**2
        zm=z.max(axis=1,keepdims=True)
        lse=zm[:,0]+np.log(np.exp(z-zm).sum(axis=1))
        post=np.exp(bestc/sigma**2-lse)
        for eps,kl,ke in ((1e-2,'D2_lab','D2_err'),(1e-3,'D3_lab','D3_err')):
            acc=trig&(post>=1-eps)
            st[kl]+=int((trig&~acc).sum())
            st[ke]+=int(wrong_un.sum()+(acc&(best!=tx)).sum()+(trig&~acc&~true_in).sum())
        # C
        st['C_err']+=int(wrong_un.sum()+(trig&(best!=tx)).sum())
        # certificate on everything (nearest codeword overall)
        sqml=rr+24-2*corr_s.max(axis=1)
        g=sqml<8
        st['gate_all']+=int(g.sum()); st['gate_err']+=int((g&(ml!=tx)).sum())
    return st
print("EbN0dB P(trig) free-correct|trig  A:lab/sym A:err    B:lab/sym B:err    C:err    D(1e-2):lab/sym err   D(1e-3):lab/sym err   ML:err   cert-cov cert-wrong")
for e in [0,1,2,3,4,5,6]:
    s=run(e); n=s['n']; t=max(s['trig'],1)
    print(f"{e:4.1f}  {s['trig']/n:.4f}  {s['free_ok']/t:.4f}           {s['A_lab']/n:.5f} {s['A_err']/n:.2e}  {s['B_lab']/n:.5f} {s['B_err']/n:.2e}  {s['C_err']/n:.2e}  {s['D2_lab']/n:.5f} {s['D2_err']/n:.2e}     {s['D3_lab']/n:.5f} {s['D3_err']/n:.2e}     {s['ML_err']/n:.2e} {s['gate_all']/n:.4f}  {s['gate_err']}",flush=True)
