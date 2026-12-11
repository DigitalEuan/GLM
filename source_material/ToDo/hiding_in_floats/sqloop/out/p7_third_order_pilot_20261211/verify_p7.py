import hashlib,json,math,os,pickle,sys
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,os.path.join(ROOT,'src')); sys.path.insert(0,os.path.join(ROOT,'vendor','packbody'))
import sources
from loop import closure,score
from packbody.certify import verify_certificate
P=os.path.join(ROOT,'out','p7_replay_third_order_20261211','pool.pkl'); EXP=os.path.join(ROOT,'out','p7_replay_third_order_20261211','export'); T=sources.table()
p=pickle.load(open(P,'rb')); assert sorted(p)==list(range(1,1001))
mx=0.0
for n in range(1,1001):
 e=p[n]; st=np.asarray(e['state'],float); assert st.shape==(n,3); assert np.isfinite(st).all(); assert math.isfinite(e['side']); mx=max(mx,abs(sources.side(st)-e['side']))
probe=pickle.loads(pickle.dumps(p)); cc=closure(probe,lambda _:None); assert cc==0
cert=[n for n in p if 'cert' in p[n]]
for n in cert:
 ok,msg=verify_certificate(p[n]['cert']); assert ok,(n,msg)
 path=os.path.join(EXP,'certificates',f'n{n}.json'); assert os.path.exists(path)
 ok,msg=verify_certificate(json.load(open(path))); assert ok,(n,msg)
 assert int(json.load(open(path))['n'])==n
expected=[n for n in p if p[n]['side'] < sources.side(T[n])-2e-8]
assert expected==cert,(len(expected),len(cert),expected,cert)
base=pickle.load(open(os.path.join(ROOT,'out','final_optimized','pool.pkl'),'rb'))
p6=pickle.load(open(os.path.join(ROOT,'out','p6_replay_broader_20261211','pool.pkl'),'rb'))
changed=[n for n in p if p[n]['side']<base[n]['side']-1e-12]
new=[n for n in p if p[n]['side']<p6[n]['side']-1e-12]
result={'status':'VERIFIED','rows':len(p),'score':score(p),'baseline_score':score(base),'p6_score':score(p6),'gain_vs_baseline':score(base)-score(p),'gain_vs_p6':score(p6)-score(p),'changed_vs_baseline':changed,'new_vs_p6':new,'certificate_rows':len(cert),'closure_changes':cc,'max_state_side_error':mx,'n692_final_side':p[692]['side'],'candidate_rows':[(n,p[n]['side'],p[n].get('chain')) for n in new],'canonical_gadget_store_sha256':hashlib.sha256(open(os.path.join(ROOT,'data','gadgets.jsonl'),'rb').read()).hexdigest()}
json.dump(result,open(os.path.join(HERE,'p7_verification.json'),'w'),indent=2); print(json.dumps(result,indent=2))
