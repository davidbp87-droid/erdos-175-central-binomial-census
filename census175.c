// Erdős 175 open remainder census to LIM (default 1e9):
// (1) n with no odd prime square dividing C(2n,n): candidates v3<=1, filter p>=5.
// (2) all n with f(n)<=6 via popcount<=6 enumeration, f exact via Kummer carries.
// f(n)=max_p v_p(C(2n,n)); v2=popcount(n); odd p>sqrt(2n) has v_p<=1.
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
#include <stdint.h>
static int primes[100000],np;
static void sieve(int n){char*s=calloc(n+1,1);for(int i=2;i<=n;i++)if(!s[i]){primes[np++]=i;if((long long)i*i<=n)for(int j=i*i;j<=n;j+=i)s[j]=1;}}
static int vp_binom(long long n,int p){ // carries adding n+n base p
  int carry=0,cnt=0; long long m=n;
  while(m>0){int d=m%p; int gen=(2*d+carry>=p); cnt+=gen; carry=gen; m/=p;}
  return cnt;
}
static int f_exact(long long n){
  int best=__builtin_popcountll(n);
  for(int i=1;i<np;i++){int p=primes[i]; if((long long)p*p>2*n)break;
    int v=vp_binom(n,p); if(v>best)best=v;}
  return best;
}
static long long LIM; static FILE*fsurv; static long long nsurv=0,ncand=0;
static void gen3(int pos,int carry,int carries,long long val,long long p3){
  if(pos==20){
    if(val<5||val>LIM)return; ncand++;
    for(int i=2;i<np;i++){int p=primes[i]; if((long long)p*p>2*val)break;
      if(vp_binom(val,p)>=2)return;}
    fprintf(fsurv,"%lld\n",val); nsurv++; return;
  }
  for(int d=0;d<3;d++){int gen=(2*d+carry>=3); if(carries+gen>1)continue;
    long long nv=val+d*p3; if(nv>LIM&&d>0&&pos>0){/* higher digits only increase */}
    gen3(pos+1,gen,carries+gen,nv,p3*3);}
}
int main(int argc,char**argv){
  LIM=atoll(argv[1]); sieve(50000);
  fsurv=fopen(argv[2],"w");
  gen3(0,0,0,0,1); fclose(fsurv);
  printf("no-odd-square: candidates_v3<=1=%lld survivors=%lld (5<=n<=%lld)\n",ncand,nsurv,LIM);
  // popcount<=6 enumeration
  FILE*ff=fopen(argv[3],"w"); long long cnt=0;
  for(long long n=5;n<=LIM;n++){
    if(__builtin_popcountll(n)>6)continue;
    int f=f_exact(n); cnt++;
    if(f<=6) fprintf(ff,"%lld %d\n",n,f);
  }
  fclose(ff);
  printf("popcount<=6 checked=%lld\n",cnt);
  return 0;
}
