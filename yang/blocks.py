"""Check all singular spectra through m=9 from unsymmetrized occupation blocks."""
from math import comb,factorial
from itertools import combinations
from fractions import Fraction
from collections import Counter
from functools import lru_cache
from flint import fmpz_mat, fmpz_poly

@lru_cache(None)
def block(n,u,v):
    # Full pairs on the n sites not used by singletons.
    def subsets(size):
        return [sum(1<<i for i in S) for S in combinations(range(n),size)]
    L,R=subsets(u),subsets(v)
    M=fmpz_mat([[int(not (i&j)) for j in R] for i in L])
    gram=M*M.transpose() if len(L)<=len(R) else M.transpose()*M
    spectrum=Counter()
    for p,e in gram.charpoly().factor()[1]:
        assert p.degree()==1 and p[1]==1 and p[0]<0
        spectrum[int(-p[0])]+=e
    return spectrum

def check(a,b,c):
    m=a+b+c
    data=Counter()
    for h in range(min(a,b)+1):
        copies=comb(m,2*h)*4**h
        for z,mult in block(m-2*h,a-h,b-h).items():
            data[z]+=copies*mult
    pref=Fraction((factorial(m)//(factorial(a)*factorial(b)*factorial(c)))**2,
                  comb(m,a)*comb(m,b))
    pred=Counter()
    for k in range(min(a,b)+1):
        if k:
            pref*=Fraction((a-k+1)*(b-k+1),(m-a-k+1)*(m-b-k+1))
        assert pref.denominator==1
        pred[int(pref)]+=comb(2*m,2*k)-(comb(2*m,2*k-2) if k else 0)
    assert pred==data and sum(data.values())==min(comb(2*m,2*a),comb(2*m,2*b))
    if (a,b,c) in [(2,2,2),(2,3,4),(4,4,1)]:
        print(a,b,c,'squared singular values and counts',sorted(data.items()))

total=0
for m in range(3,10):
    for a in range(1,m-1):
        for b in range(1,m-a):
            check(a,b,m-a-b)
            total+=1
print(total,'spectra verified;',block.cache_info().currsize,'different integer matrices')
