// EXPLORATORY (not formally verified).
// Simulated annealing over NON-LINEAR codes C in F2^24 with |C| = 4096, minimising the
// number of received words y with N(y) = |C ∩ B(y,4)| > TARGET (weighted by excess).
// cnt[y] = N(y) is maintained exactly for all 2^24 words.
// Moves: replace one codeword c by c ^ e for a random low-weight e (weight 1..3) or by a
// uniformly random word.  Usage: ./nonlinear_sa SEED TARGET SECONDS [INIT]
//   INIT = 0: random code, 1: start from the Golay code.
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
#include <time.h>
static unsigned char cnt[1<<24];
static unsigned low[12951]; static int nlow=0;
static unsigned code[4096];
static uint64_t rs;
static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static int TARGET=5;
static long long pen(int n){ return n>TARGET ? (long long)(n-TARGET)*(n-TARGET) : 0; }
static long long cost=0;
static void add(unsigned c,int s){ for(int k=0;k<nlow;k++){ unsigned y=c^low[k]; cost-=pen(cnt[y]); cnt[y]+=s; cost+=pen(cnt[y]); } }
static long long delta_move(unsigned a,unsigned b){ // cost change of removing a and adding b
  long long d=0;
  for(int k=0;k<nlow;k++){ unsigned y=a^low[k]; d-=pen(cnt[y]); cnt[y]--; d+=pen(cnt[y]); }
  for(int k=0;k<nlow;k++){ unsigned y=b^low[k]; d-=pen(cnt[y]); cnt[y]++; d+=pen(cnt[y]); }
  for(int k=0;k<nlow;k++){ unsigned y=b^low[k]; cnt[y]--; }
  for(int k=0;k<nlow;k++){ unsigned y=a^low[k]; cnt[y]++; }
  return d; }
int main(int argc,char**argv){
  int seed=atoi(argv[1]); TARGET=atoi(argv[2]); double secs=atof(argv[3]); int init=argc>4?atoi(argv[4]):0;
  rs=0x9E3779B97F4A7C15ULL^((uint64_t)seed*0x2545F4914F6CDD1DULL);
  for(unsigned v=0; v<(1u<<24); v++) if(__builtin_popcount(v)<=4) low[nlow++]=v;
  if(init==1){ unsigned gen=(1<<11)|(1<<9)|(1<<7)|(1<<6)|(1<<5)|(1<<1)|1;
    for(unsigned m=0;m<4096;m++){ unsigned c=0; for(int i=0;i<12;i++) if((m>>i)&1) c^=(gen<<i)|(1u<<23); code[m]=c; } }
  else for(int i=0;i<4096;i++) code[i]=rnd()&0xFFFFFF;
  for(int i=0;i<4096;i++) add(code[i],1);
  printf("init cost %lld\n",cost); fflush(stdout);
  double T0=2.0, T=T0; clock_t t0=clock(); long it=0; long long best=cost;
  while(1){
    double el=(double)(clock()-t0)/CLOCKS_PER_SEC; if(el>secs) break;
    T = T0*pow(0.001, el/secs);
    int i=rnd()%4096; unsigned a=code[i], b;
    if(rnd()%4==0) b=rnd()&0xFFFFFF; else { int w=1+rnd()%3; b=a; for(int t=0;t<w;t++) b^=1u<<(rnd()%24); }
    long long d=delta_move(a,b);
    if(d<=0 || exp(-d/T) > (double)(rnd()%1000000)/1e6){ add(a,-1); add(b,1); code[i]=b; }
    it++;
    if(cost<best){ best=cost; }
    if(it%20000==0){ int mx=0; long hist[32]={0}; for(unsigned y=0;y<(1u<<24);y++){ hist[cnt[y]<31?cnt[y]:31]++; if(cnt[y]>mx)mx=cnt[y]; }
      printf("it %ld t %.0f T %.4f cost %lld best %lld max %d  >T:",it,el,T,cost,best,mx); for(int k=TARGET+1;k<=mx;k++) printf(" %d:%ld",k,hist[k]); printf("\n"); fflush(stdout);
      if(cost==0) break; }
  }
  int mx=0; long hist[32]={0}; for(unsigned y=0;y<(1u<<24);y++){ hist[cnt[y]<31?cnt[y]:31]++; if(cnt[y]>mx)mx=cnt[y]; }
  printf("FINAL cost %lld max %d hist:",cost,mx); for(int k=0;k<=mx;k++) printf(" %d:%ld",k,hist[k]); printf("\n");
  // distinctness check
  return 0; }
