// Deterministic exhaustive enumeration of structured [24,12] codes H=[A|I12].
// Integer arithmetic only. Reports codes whose every coset has <= T words of weight <= 4.
// family 1: A = 12x12 circulant (4096 codes)
// family 2: A = 2x2 block matrix of 6x6 circulants (2^24 codes)
// family 3: A = 3x3 block of 4x4 circulants (2^36: enumerated only with first block fixed via arg)
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int nlw=0; static uint32_t lw[13000]; // bitmask of support (24 bits)
static int T;
static unsigned col[24];
static unsigned char cnt[4096];
static unsigned stamp[4096]; static unsigned cur=0;
static int idx[24][2];
// precomputed list: weight<=4 supports as up to 4 indices
static unsigned char sets[13000][4]; static unsigned char sn[13000];
static int check(int *maxo){ // returns 1 if max <= T
  cur++; int mx=0;
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<sn[k];t++) s^=col[sets[k][t]];
    if(stamp[s]!=cur){stamp[s]=cur;cnt[s]=0;}
    int c=++cnt[s]; if(c>mx){mx=c; if(mx>T){*maxo=mx;return 0;}} }
  *maxo=mx; return 1; }
static void hist(){ int h[30]={0}; cur++; memset(cnt,0,sizeof cnt);
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<sn[k];t++) s^=col[sets[k][t]]; cnt[s]++; }
  for(int s=0;s<4096;s++) h[cnt[s]]++;
  printf(" hist:"); for(int i=0;i<30;i++) if(h[i]) printf(" %d:%d",i,h[i]); printf(" cols:");
  for(int j=0;j<12;j++) printf(" %u",col[j]); printf("\n"); fflush(stdout);}
static void build(){
  sn[nlw++]=0;
  for(int a=0;a<24;a++){ sets[nlw][0]=a; sn[nlw++]=1; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++){ sets[nlw][0]=a;sets[nlw][1]=b; sn[nlw++]=2; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c; sn[nlw++]=3; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c;sets[nlw][3]=d; sn[nlw++]=4; }
  for(int j=12;j<24;j++) col[j]=1u<<(j-12);
}
static unsigned rot(unsigned x,int r,int m){ unsigned mask=(1u<<m)-1; r%=m; return ((x<<r)|(x>>(m-r)))&mask; }
// block circulant: blocks B[bi][bj] (m-bit first column), A has nb x nb blocks
static void setblocks(unsigned *B,int nb,int m){
  for(int bj=0;bj<nb;bj++) for(int c=0;c<m;c++){ unsigned v=0;
    for(int bi=0;bi<nb;bi++) v |= rot(B[bi*nb+bj],c,m) << (bi*m);
    col[bj*m+c]=v; } }
int main(int argc,char**argv){
  int fam=atoi(argv[1]); T=atoi(argv[2]); build();
  long long tried=0,found=0; int best=99; int dist[30]={0};
  if(fam==1){ for(unsigned a=0;a<4096;a++){ unsigned B[1]={a}; setblocks(B,1,12); int mx; tried++;
      if(check(&mx)){found++; printf("found a=%u",a); hist();} dist[mx<29?mx:29]++; } }
  else if(fam==2){ unsigned lo=0,hi=1u<<24; if(argc>4){lo=strtoul(argv[3],0,10);hi=strtoul(argv[4],0,10);}
    for(unsigned x=lo;x<hi;x++){ unsigned B[4]={x&63,(x>>6)&63,(x>>12)&63,(x>>18)&63}; setblocks(B,2,6); int mx; tried++;
      if(check(&mx)){found++; printf("found x=%u",x); hist();} dist[mx<29?mx:29]++; } }
  else if(fam==3){ // 3x3 blocks of 4-circulants: 36 bits; enumerate lo..hi of the 36-bit space
    unsigned long long lo=strtoull(argv[3],0,10),hi=strtoull(argv[4],0,10);
    for(unsigned long long x=lo;x<hi;x++){ unsigned B[9]; for(int i=0;i<9;i++) B[i]=(x>>(4*i))&15; setblocks(B,3,4); int mx; tried++;
      if(check(&mx)){found++; printf("found x=%llu",x); hist();} dist[mx<29?mx:29]++; } }
  printf("family %d T %d tried %lld found %lld  abort-max distribution:",fam,T,tried,found);
  for(int i=0;i<30;i++) if(dist[i]) printf(" %d:%d",i,dist[i]); printf("\n");
}
