// EXPLORATORY Monte Carlo (not formally verified).
// Block error rate of [24,12] binary codes on the BPSK/AWGN channel with
//   (a) soft maximum-likelihood decoding (exhaustive correlation over all 4096 codewords),
//   (b) hard-decision minimum-distance decoding (ties broken uniformly at random),
// at several Eb/N0 values.  Codes are given by 12 generator rows (24-bit masks) in a file,
// one code per line: NAME r0 r1 ... r11.
// Usage: ./awgn_ml CODEFILE TRIALS SEED
#include <stdio.h>
#include <stdlib.h>
#include <stdint.h>
#include <string.h>
#include <math.h>
static uint64_t rs;
static inline uint64_t rnd(){ rs^=rs<<13; rs^=rs>>7; rs^=rs<<17; return rs; }
static double urand(){ return ((rnd()>>11)+0.5)*(1.0/9007199254740992.0); }
static double gauss(){ double u=urand(), v=urand(); return sqrt(-2*log(u))*cos(2*M_PI*v); }
int main(int argc,char**argv){
  FILE*f=fopen(argv[1],"r"); long trials=atol(argv[2]); rs=0x1234567ULL+atol(argv[3])*0x9E3779B97F4A7C15ULL;
  char name[64]; unsigned rows[12];
  double ebn0s[]={1,2,3,4,5,6};
  printf("%-14s","code"); for(int s=0;s<6;s++) printf(" soft@%.0fdB hard@%.0fdB",ebn0s[s],ebn0s[s]); printf("\n");
  while(fscanf(f,"%63s",name)==1){
    for(int i=0;i<12;i++) if(fscanf(f,"%u",&rows[i])!=1) return 1;
    static unsigned C[4096]; static signed char S[4096][24];
    for(unsigned m=0;m<4096;m++){ unsigned c=0; for(int i=0;i<12;i++) if((m>>i)&1) c^=rows[i]; C[m]=c;
      for(int j=0;j<24;j++) S[m][j]=((c>>j)&1)?-1:1; }
    printf("%-14s",name);
    for(int s=0;s<6;s++){
      double R=0.5, ebn0=pow(10,ebn0s[s]/10), sigma=sqrt(1/(2*R*ebn0));
      long errS=0, errH=0;
      for(long t=0;t<trials;t++){
        unsigned m=rnd()&4095; double y[24]; unsigned hard=0;
        for(int j=0;j<24;j++){ y[j]=S[m][j]+sigma*gauss(); if(y[j]<0) hard|=1u<<j; }
        // soft ML
        double best=-1e300; int bi=-1;
        for(int k=0;k<4096;k++){ double corr=0; for(int j=0;j<24;j++) corr+=S[k][j]*y[j]; if(corr>best){best=corr;bi=k;} }
        if(bi!=(int)m) errS++;
        // hard min-distance with random tie-breaking
        int bd=99, nt=0, hi=-1;
        for(int k=0;k<4096;k++){ int d=__builtin_popcount(C[k]^hard); if(d<bd){bd=d;nt=1;hi=k;} else if(d==bd){ nt++; if(rnd()%nt==0) hi=k; } }
        if(hi!=(int)m) errH++;
      }
      printf("  %.2e  %.2e", (double)errS/trials, (double)errH/trials); fflush(stdout);
    }
    printf("\n");
  }
}
