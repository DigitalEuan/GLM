// EXPLORATORY (not formally verified).
// Tabu search over binary linear [24,12] codes with parity-check matrix H = [A | I12]
// (columns 0..11 are the free columns A[j] in F2^12, columns 12..23 are unit vectors).
// Objective (lexicographic, encoded as one integer):
//   sum over syndromes s of  W(N(s))   where N(s) = #{e : wt(e) <= 4, H e = s}
//   and W penalises N(s) > TARGET heavily (default TARGET=5).
// For a linear code, N(s) is exactly the number of codewords within distance 4 of any
// received word with syndrome s, i.e. the worst-case K4 ambiguity list is max_s N(s).
// Usage: ./linear_tabu SEED TARGET SECONDS [MODE]
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static int nlw=0; static unsigned char lwset[13000][4]; static int lwn[13000];
static int inc[24][2100]; static int ninc[24];
static uint64_t rs;
static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int cnt[4096]; static unsigned syn[13000];
static unsigned col[24];
static int TARGET=5; static int MODE=0;
// MODE 0: penalty only above TARGET;  MODE 1: plus a smooth cubic flattening term
static long long W(int n){ long long base = (MODE==1)? (long long)n*n*n : 0; if(n<=TARGET) return base; long long x=n-TARGET; return x*x*100000+ (long long)n*n + base; }
static long long cost;
static void full(){ memset(cnt,0,sizeof cnt); cost=0;
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<lwn[k];t++) s^=col[lwset[k][t]]; syn[k]=s; cnt[s]++; }
  for(int s=0;s<4096;s++) cost+=W(cnt[s]); }
// delta of flipping bit b of column j (j<12)
static long long delta(int j,int b){ unsigned m=1u<<b; long long d=0;
  // apply tentatively
  for(int t=0;t<ninc[j];t++){ int k=inc[j][t]; unsigned s=syn[k];
    d-=W(cnt[s]); cnt[s]--; d+=W(cnt[s]);
    unsigned s2=s^m; d-=W(cnt[s2]); cnt[s2]++; d+=W(cnt[s2]); }
  // undo
  for(int t=ninc[j]-1;t>=0;t--){ int k=inc[j][t]; unsigned s=syn[k]; cnt[s^m]--; cnt[s]++; }
  return d; }
static void apply(int j,int b){ unsigned m=1u<<b; col[j]^=m;
  for(int t=0;t<ninc[j];t++){ int k=inc[j][t]; unsigned s=syn[k];
    cost-=W(cnt[s]); cnt[s]--; cost+=W(cnt[s]);
    unsigned s2=s^m; cost-=W(cnt[s2]); cnt[s2]++; cost+=W(cnt[s2]); syn[k]=s2; } }
static int maxN(int *nat){ int m=0,c=0; for(int s=0;s<4096;s++){ if(cnt[s]>m){m=cnt[s];c=0;} if(cnt[s]==m)c++; } *nat=c; return m; }
static int dmin(){ // codewords: x in F2^24 with H x = 0; message = cols 0..11 bits, parity = xor col
  int best=99; unsigned r=0, prev=0;
  for(unsigned i=1;i<4096;i++){ unsigned g=i^(i>>1); int b=__builtin_ctz(g^prev); prev=g; r^=col[b];
    int w=__builtin_popcount(g)+__builtin_popcount(r); if(w<best)best=w; }
  return best; }
int main(int argc,char**argv){
  int seed=atoi(argv[1]); TARGET=atoi(argv[2]); double secs=atof(argv[3]); if(argc>4) MODE=atoi(argv[4]);
  rs = 88172645463325252ULL ^ ((uint64_t)seed*2654435761ULL+12345);
  lwn[nlw++]=0;
  for(int a=0;a<24;a++){ lwset[nlw][0]=a; lwn[nlw++]=1; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++){ lwset[nlw][0]=a;lwset[nlw][1]=b; lwn[nlw++]=2; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){ lwset[nlw][0]=a;lwset[nlw][1]=b;lwset[nlw][2]=c; lwn[nlw++]=3; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){ lwset[nlw][0]=a;lwset[nlw][1]=b;lwset[nlw][2]=c;lwset[nlw][3]=d; lwn[nlw++]=4; }
  for(int k=0;k<nlw;k++) for(int t=0;t<lwn[k];t++){ int j=lwset[k][t]; inc[j][ninc[j]++]=k; }
  for(int j=12;j<24;j++) col[j]=1u<<(j-12);
  for(int j=0;j<12;j++) col[j]=rnd()&4095;
  full();
  static int tabu[12][12]; long it=0; long long best=cost; int bestmax=99,bestnat=0;
  clock_t t0=clock(); unsigned bestcol[12];
  while((double)(clock()-t0)/CLOCKS_PER_SEC < secs){
    it++;
    long long bd=1LL<<62; int bj=-1,bb=-1; int ties=0;
    for(int j=0;j<12;j++) for(int b=0;b<12;b++){
      long long d=delta(j,b);
      int ok = tabu[j][b]<=it || cost+d<best;
      if(!ok) continue;
      if(d<bd){bd=d;bj=j;bb=b;ties=1;} else if(d==bd){ ties++; if(rnd()%ties==0){bj=j;bb=b;} }
    }
    if(bj<0) continue;
    apply(bj,bb); tabu[bj][bb]=it+7+rnd()%10;
    if(cost<best){ best=cost; int nat; int m=maxN(&nat); memcpy(bestcol,col,sizeof bestcol);
      if(m<bestmax || (m==bestmax && nat<bestnat) || bestmax==99){ bestmax=m; bestnat=nat; }
    }
    if(it%20000==0){ // perturb
      for(int r=0;r<3;r++) apply(rnd()%12,rnd()%12);
    }
    if(MODE==0 && best==0) break;
    { int nat; if(MODE==1 && it%1000==0 && maxN(&nat)<=TARGET) break; }
  }
  memcpy(col,bestcol,sizeof bestcol); full(); int nat; int m=maxN(&nat);
  int hist[20]={0}; for(int s=0;s<4096;s++) hist[cnt[s]<19?cnt[s]:19]++;
  printf("seed %d target %d iters %ld bestcost %lld maxN %d (#cosets at max %d) dmin %d cols",seed,TARGET,it,best,m,nat,dmin());
  for(int j=0;j<12;j++) printf(" %u",col[j]); printf("\n hist:");
  for(int i=0;i<20;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\n");
}
