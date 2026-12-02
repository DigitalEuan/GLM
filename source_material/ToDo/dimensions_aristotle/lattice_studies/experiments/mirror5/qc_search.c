// EXPLORATORY local search over block-circulant [24,12] codes H=[A|I12], A = nb x nb blocks of
// m x m circulants (m*nb = 12). Integer arithmetic. Pseudo-random (xorshift, fixed seed) moves:
// discovery only -- any code it prints is re-checked exactly elsewhere.
// cost = sum_s pen(N_s), pen(n) = n<=T ? n*n : 1000*(n-T)+n*n
// Usage: ./qc_search m T seed seconds
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
#include <time.h>
static unsigned char sets[13000][4]; static unsigned char sn[13000]; static int nlw=0;
static unsigned col[24]; static int cnt[4096]; static int T,m,nb,D=0;
static unsigned B[144];
static uint64_t rs; static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static unsigned rot(unsigned x,int r){ unsigned mask=(1u<<m)-1; r%=m; if(!r) return x; return ((x<<r)|(x>>(m-r)))&mask; }
static void setcols(){ for(int bj=0;bj<nb;bj++) for(int c=0;c<m;c++){ unsigned v=0;
    for(int bi=0;bi<nb;bi++) v |= rot(B[bi*nb+bj],c) << (bi*m); col[bj*m+c]=v; } }
static long long pen(int n){ return n<=T ? (long long)n*n : 1000LL*(n-T)+(long long)n*n; }
static long long cost(int *mx,int *nat){ memset(cnt,0,sizeof cnt);
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<sn[k];t++) s^=col[sets[k][t]]; cnt[s]++; }
  long long c=0; int M=0,na=0; for(int s=0;s<4096;s++){ c+=pen(cnt[s]); if(cnt[s]>M){M=cnt[s];na=0;} if(cnt[s]==M) na++; }
  if(D>0){ unsigned r=0,prev=0; for(unsigned i=1;i<4096;i++){ unsigned g=i^(i>>1); int b=__builtin_ctz(g^prev); prev=g; r^=col[b];
      int w=__builtin_popcount(g)+__builtin_popcount(r); if(w<D) c+=200000LL*(D-w); } }
  *mx=M; *nat=na; return c; }
int main(int argc,char**argv){
  m=atoi(argv[1]); T=atoi(argv[2]); int seed=atoi(argv[3]); double secs=atof(argv[4]); nb=12/m; if(argc>5) D=atoi(argv[5]);
  rs=0x9E3779B97F4A7C15ULL ^ (uint64_t)seed*0x2545F4914F6CDD1DULL; for(int i=0;i<10;i++) rnd();
  sn[nlw++]=0;
  for(int a=0;a<24;a++){ sets[nlw][0]=a; sn[nlw++]=1; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++){ sets[nlw][0]=a;sets[nlw][1]=b; sn[nlw++]=2; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c; sn[nlw++]=3; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c;sets[nlw][3]=d; sn[nlw++]=4; }
  for(int j=12;j<24;j++) col[j]=1u<<(j-12);
  int nv=nb*nb*m; // variable bits
  for(int i=0;i<nb*nb;i++) B[i]=rnd()&((1u<<m)-1);
  setcols(); int mx,nat; long long cur=cost(&mx,&nat), best=cur; int bestmx=mx,bestnat=nat; unsigned bestB[144]; memcpy(bestB,B,sizeof B);
  static long tabu[144*12]; long it=0; clock_t t0=clock();
  while((double)(clock()-t0)/CLOCKS_PER_SEC<secs){ it++;
    long long bd=1LL<<62; int bv=-1, ties=0;
    for(int v=0;v<nv;v++){ int blk=v/m, bit=v%m; B[blk]^=1u<<bit; setcols(); int a,b; long long c=cost(&a,&b); B[blk]^=1u<<bit;
      if(tabu[v]>it && c>=best) continue;
      if(c<bd){bd=c;bv=v;ties=1;} else if(c==bd){ties++; if(rnd()%ties==0) bv=v;} }
    if(bv<0) continue;
    B[bv/m]^=1u<<(bv%m); tabu[bv]=it+3+rnd()%(nv/4+1); cur=bd; setcols(); cost(&mx,&nat);
    if(cur<best){ best=cur; memcpy(bestB,B,sizeof B); }
    if((D==0 || cur<200000LL) && (mx<bestmx || (mx==bestmx && nat<bestnat))){ bestmx=mx; bestnat=nat;
      if(cur>=200000LL && D>0) goto skip; printf("it %ld max %d at %d cols:",it,mx,nat); for(int j=0;j<12;j++) printf(" %u",col[j]); printf("\n"); fflush(stdout);
      if(mx<=T) break; skip:; }
    if(it%3000==0){ for(int r=0;r<3;r++){ int v=rnd()%nv; B[v/m]^=1u<<(v%m);} }
  }
  printf("done m %d T %d seed %d iters %ld bestmax %d nat %d\n",m,T,seed,it,bestmx,bestnat);
}
