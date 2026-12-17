import json,math,os,pickle,sys,hashlib
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
sys.path.insert(0,os.path.join(ROOT,'src'));sys.path.insert(0,os.path.join(ROOT,'vendor','packbody'))
import sources
from loop import closure,score
from packbody.certify import verify_certificate
P=os.path.join(HERE,'pool.pkl'); EXP=os.path.join(HERE,'export'); T=sources.table(); p=pickle.load(open(P,'rb'))
assert sorted(p)==list(range(1,1001)); mx=0.0
for n in range(1,1001):
 e=p[n]; st=np.asarray(e['state'],float); assert st.shape==(n,3); assert np.isfinite(st).all(); mx=max(mx,abs(sources.side(st)-e['side']))
q=pickle.loads(pickle.dumps(p)); cc=closure(q,lambda _:None); assert cc==0
cert=[n for n in p if 'cert' in p[n]]
for n in cert:
 ok,msg=verify_certificate(p[n]['cert']);assert ok,(n,msg)
 path=os.path.join(EXP,'certificates',f'n{n}.json');assert os.path.exists(path); c=json.load(open(path));ok,msg=verify_certificate(c);assert ok,(n,msg);assert int(c['n'])==n
expected=[n for n in p if p[n]['side']<sources.side(T[n])-2e-8];assert expected==cert,(len(expected),len(cert))
p7=pickle.load(open(os.path.join(ROOT,'out','p7_replay_third_order_20261211','pool.pkl'),'rb'))
changed=[n for n in p if p[n]['side']<p7[n]['side']-1e-12]
result={'status':'VERIFIED','rows':1000,'score':score(p),'p7_score':score(p7),'gain_vs_p7':score(p7)-score(p),'changed_vs_p7':changed,'certificate_rows':len(cert),'closure_changes':cc,'max_state_side_error':mx,'n692_final_side':p[692]['side'],'canonical_gadget_store_sha256':hashlib.sha256(open(os.path.join(ROOT,'data','gadgets.jsonl'),'rb').read()).hexdigest()}
json.dump(result,open(os.path.join(HERE,'verification.json'),'w'),indent=2);print(json.dumps(result,indent=2))
