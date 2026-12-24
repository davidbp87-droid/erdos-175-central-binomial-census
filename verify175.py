# Independent stdlib verifier for census175 results.
import math, sys
def primes_upto(n):
    s=[True]*(n+1); s[0]=s[1]=False
    for i in range(2,int(n**.5)+1):
        if s[i]:
            for j in range(i*i,n+1,i): s[j]=False
    return [i for i,v in enumerate(s) if v]
PR=primes_upto(50000)
def vp_binom(n,p):
    # Legendre: (2*s_p(n)-s_p(2n))/(p-1)  [different formula from Kummer carries]
    def s(x):
        t=0
        while x: t+=x%p; x//=p
        return t
    return (2*s(n)-s(2*n))//(p-1)
def f_exact(n):
    best=bin(n).count('1')
    for p in PR[1:]:
        if p*p>2*n: break
        v=vp_binom(n,p)
        if v>best: best=v
    return best
def no_odd_square(n):
    for p in PR[1:]:
        if p*p>2*n: break
        if vp_binom(n,p)>=2: return False
    return True
surv=sorted(int(l) for l in open(sys.argv[1]))
assert all(no_odd_square(n) for n in surv), "survivor fails"
print("survivors verified:",surv)
# brute force overlap
LIM=200000
brute_surv=[n for n in range(5,LIM+1) if no_odd_square(n)]
assert brute_surv==[n for n in surv if n<=LIM], (brute_surv,)
print(f"brute no-odd-square to {LIM} matches")
rows=[tuple(map(int,l.split())) for l in open(sys.argv[2])]
brute_f=[(n,f_exact(n)) for n in range(5,LIM+1)]
assert [(n,f) for n,f in brute_f if f<=6]==[(n,f) for n,f in rows if n<=LIM]
print(f"brute f<=6 list to {LIM} matches ({sum(1 for n,f in brute_f if f<=6)} rows)")
# spot-check every 997th row + records
for n,f in rows[::997]:
    assert f_exact(n)==f,(n,f)
for n in [540928,537927682,939786752,973096960]:
    print("f(%d)=%d"%(n,f_exact(n)))
# ratio record logic
cand=[(n,f) for n,f in rows if f<=4]
# min ratio: compare f1/ln n1 vs f2/ln n2 exactly via n1^f2 vs n2^f1 (smaller ratio = larger n^f... check: f1/ln n1<f2/ln n2 iff f1*ln n2<f2*ln n1 iff n2^f1<n1^f2)
best=cand[0]
for n,f in cand[1:]:
    if pow(best[0],f)<pow(n,best[1]): best=(n,f)
print("min ratio candidate f<=4:",best,best[1]/math.log(best[0]))
assert best==(537927682,4)
assert 5/math.log(10**9)>best[1]/math.log(best[0])
print("f>=5 cannot beat it on n<=1e9: 5/ln(1e9)=%.6f"% (5/math.log(10**9)))
# negative controls
assert not no_odd_square(787)
assert f_exact(537927682)!=3
print("negative controls OK")
print("ALL CHECKS PASSED")
