// Deterministic exhaustive enumeration of bordered double-circulant [24,12] codes, integer
// arithmetic only.  H = [A | I12] with A = [[a, 1...1], [1^T, C]] (a in {0,1}, C an 11x11
// circulant, border vectors all-ones or all-zeros: 2 * 2 * 2 * 2^11 variants).
// Prints the minimum over the family of max_s N(s) and how many codes attain it.
#include <stdio.h>
#include <string.h>
static unsigned char sets[13000][4]; static unsigned char sn[13000]; static int nlw=0;
static unsigned col[24]; static int cnt[4096];
static int maxN(int *nat){ memset(cnt,0,sizeof cnt); int M=0;
  for(int k=0;k<nlw;k++){ unsigned s=0; for(int t=0;t<sn[k];t++) s^=col[sets[k][t]]; cnt[s]++; }
  int na=0; for(int s=0;s<4096;s++){ if(cnt[s]>M){M=cnt[s];na=0;} if(cnt[s]==M) na++; } *nat=na; return M; }
int main(){
  sn[nlw++]=0;
  for(int a=0;a<24;a++){ sets[nlw][0]=a; sn[nlw++]=1; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++){ sets[nlw][0]=a;sets[nlw][1]=b; sn[nlw++]=2; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c; sn[nlw++]=3; }
  for(int a=0;a<24;a++)for(int b=0;b<a;b++)for(int c=0;c<b;c++)for(int d=0;d<c;d++){ sets[nlw][0]=a;sets[nlw][1]=b;sets[nlw][2]=c;sets[nlw][3]=d; sn[nlw++]=4; }
  for(int j=12;j<24;j++) col[j]=1u<<(j-12);
  int best=99,bestn=0,hist[20]={0};
  for(int a=0;a<2;a++) for(int r=0;r<2;r++) for(int cb=0;cb<2;cb++) for(unsigned c=0;c<2048;c++){
    // column 0: a in row 0, cb in rows 1..11
    col[0]= a | (cb? (0x7FFu<<1):0);
    for(int j=1;j<12;j++){ unsigned v = r?1u:0u; // row 0 border
      unsigned rotc = ((c<<(j-1))|(c>>(11-(j-1))))&0x7FF; v |= rotc<<1; col[j]=v; }
    int nat; int m=maxN(&nat); hist[m<19?m:19]++;
    if(m<best){best=m;bestn=0;} if(m==best) bestn++;
    if(m==5){ int h[8]={0}; for(int s=0;s<4096;s++) h[cnt[s]]++; printf("K5 code hist:"); for(int i=0;i<6;i++) printf(" %d:%d",i,h[i]); printf(" cols:"); for(int j=0;j<12;j++) printf(" %u",col[j]); printf("\n"); }
  }
  printf("bordered DC family: best max list %d attained by %d codes; distribution:",best,bestn);
  for(int i=0;i<20;i++) if(hist[i]) printf(" %d:%d",i,hist[i]); printf("\n");
}
