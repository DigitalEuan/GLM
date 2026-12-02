// EXPLORATORY (not formally verified): simulated-annealing search over binary linear [24,12]
// codes [I|A] for small max_s #{weight<=4 words in coset s}.  Usage: ./a.out SEED MIN_D.
// In all runs reported in STUDY-REPORT.md the best value found was 6 (the Golay value).
// Search binary linear [24,12] codes minimizing the maximum number of weight<=4 words per coset.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <math.h>
#include <stdint.h>
static int nlw=0; static int lw[13000][4]; static int lwn[13000];
static uint64_t rs;
static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int cnt[4096];
int dmin(unsigned *A){ // codeword: msg m (12 bits) | parity = xor A[i] for bits i
  int best=99; unsigned r=0; unsigned prev=0;
  for(unsigned i=1;i<4096;i++){ unsigned g=i^(i>>1); unsigned b=__builtin_ctz(g^prev); prev=g; r^=A[b];
    int w=__builtin_popcount(g)+__builtin_popcount(r); if(w<best)best=w; }
  return best; }
// cost: max count, then number of cosets above target
long long evalc(unsigned *A, int *mx){
  unsigned col[24]; for(int j=0;j<12;j++) col[j]=A[j]; for(int j=12;j<24;j++) col[j]=1u<<(j-12);
  memset(cnt,0,sizeof cnt);
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<lwn[k];t++) s^=col[lw[k][t]]; cnt[s]++; }
  int m=0; long long ss=0; for(int s=0;s<4096;s++){ if(cnt[s]>m)m=cnt[s]; ss+=(long long)cnt[s]*cnt[s]*cnt[s]; }
  *mx=m; return ss; }
int main(int argc,char**argv){
  rs = 88172645463325252ULL ^ (uint64_t)atoi(argv[1])*2654435761ULL;
  int needd = argc>2? atoi(argv[2]) : 0;
  double secs = argc>3? atof(argv[3]) : 60;
  lw[nlw][0]=0; lwn[nlw++]=0;
  for(int a=0;a<24;a++){ lw[nlw][0]=a; lwn[nlw++]=1; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++){ lw[nlw][0]=a;lw[nlw][1]=b; lwn[nlw++]=2; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){ lw[nlw][0]=a;lw[nlw][1]=b;lw[nlw][2]=c; lwn[nlw++]=3; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){ lw[nlw][0]=a;lw[nlw][1]=b;lw[nlw][2]=c;lw[nlw][3]=d; lwn[nlw++]=4; }
  unsigned A[12]; int bestmx=99;
  long iters=0; double T=0;
  for(int restart=0;;restart++){
    for(int i=0;i<12;i++) A[i]=rnd()&4095;
    int mx; long long ss=evalc(A,&mx); int d=dmin(A);
    double cost = mx*1e9 + ss + (d<needd? (needd-d)*1e12:0);
    T=2e6;
    for(int it=0;it<20000;it++){
      int i=rnd()%12, j=rnd()%12; A[i]^=1u<<j;
      int mx2; long long ss2=evalc(A,&mx2); int d2 = needd? dmin(A):0;
      double c2 = mx2*1e9 + ss2 + (d2<needd? (needd-d2)*1e12:0);
      if(c2<=cost || exp((cost-c2)/T) > (rnd()%1000000)/1e6){ cost=c2; mx=mx2; d=d2; ss=ss2; }
      else A[i]^=1u<<j;
      T*=0.9997;
      if(mx<bestmx && (needd==0 || d>=needd)){ bestmx=mx; d=dmin(A);
        printf("restart %d it %d: maxlist %d dmin %d ss %lld A=",restart,it,mx,d,ss);
        for(int k=0;k<12;k++)printf("%u,",A[k]); printf("\n"); fflush(stdout);
        // histogram
        int h[64]={0}; for(int s=0;s<4096;s++) h[cnt[s]]++; for(int k=0;k<64;k++) if(h[k]) printf(" %d:%d",k,h[k]); printf("\n"); fflush(stdout);
      }
    }
    if(restart>200) break;
  }
}
