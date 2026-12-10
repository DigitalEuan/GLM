// Independent second-language check (BigInt): D9 round-trip identity + reconstruction
function modInv(a,m){let[t,nm,nn,x]=[0n,m,a,1n],r=m;while(r){const q=r/nm;[t,nm]=[nm,t-q*nm];[r,nm]=[nm,r%nm];}return ((x% m)+m)%m;}
function reconstruct(a,m,h){ // returns [n,d] with |n|,d<h and n*d^-1 = a mod m, else null
  let [t0,t1]=[0n,1n],[r0,r1]=[m,((a%m)+m)%m];
  while(r1> h){const q=r0/r1;[t0,t1]=[t1,t0-q*t1];[r0,r1]=[r1,r0-q*r1];}
  if(r1===0n)return null; const s=r1>0n?r1:r1; return [((t1% m)+m)%m, r1];}
// check 1/3 round-trips exactly through BigInt rational (never materialised)
const n=1n,d=3n, v=(n*100000000n)/d, back=(v*d);
console.log("roundtrip 1/3*1e8 exactly divisible:", back===100000000n);
const m=65537n, a=((n%m)*(modInv(d,m)))%m, rec=reconstruct(a,m,181n);
console.log("reconstruct(1/3 mod 65537) =", rec[0].toString()+"/"+rec[1].toString());
