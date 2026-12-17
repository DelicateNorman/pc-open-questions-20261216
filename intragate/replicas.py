"""Exact low-order moments. Costs grow factorially in replicas; use small inputs."""
from itertools import permutations
from functools import lru_cache
from math import comb,prod
from flint import fmpq_mat, fmpq
from exact import twirl

def cycles(a,b):
    p=[a.index(v) for v in b]
    seen=set()
    c=0
    for j in range(len(p)):
        if j in seen:continue
        c+=1
        while j not in seen:
            seen.add(j)
            j=p[j]
    return c

def gram(k,S):
    return fmpq_mat([[k**cycles(a,b) for b in S] for a in S])

def basis(k,S):
    if k>=len(S[0]):return S
    g,r=gram(k,S).rref()
    cols=[next(j for j in range(len(S)) if g[i,j]!=0) for i in range(r)]
    return tuple(S[j] for j in cols)

@lru_cache(None)
def tables(D,j):
    S=tuple(permutations(range(2*j)))
    B=basis(D**2,S)
    W=gram(D**2,B).inv()
    C=W*gram(D,B)*W
    @lru_cache(None)
    def coeff(a,b):
        tr=fmpq_mat([[D**(cycles(s,a)+cycles(s,b))] for s in B])
        y=C*tr
        return [(s,y[i,0]) for i,s in enumerate(B) if y[i,0]]
    return coeff

def moment(L,T,D,j,swap):
    if j==0:return fmpq(1)
    coeff=tables(D,j)
    label=tuple(i^1 for i in range(2*j))
    ident=tuple(range(2*j))
    dist={tuple(label if swap and i<L//2 else ident for i in range(L)):fmpq(1)}
    for t in range(T,0,-1):
        for i in range(0 if t%2 else 1,L-1,2):
            nxt={}
            for pat,w in dist.items():
                for s,c in coeff(*pat[i:i+2]):
                    key=pat[:i]+(s,s)+pat[i+2:]
                    nxt[key]=nxt.get(key,0)+c*w
            dist=nxt
    return sum(dist.values())

def test():
    # Even a redundant permutation family gives the same projection traces.
    S=tuple(permutations(range(3)))
    B=basis(2,S)
    assert len(B)==5
    H=fmpq_mat([[2**cycles(a,b) for a in B] for b in S])
    assert H*gram(2,B).inv()*H.transpose()==gram(2,S)
    for D in (2,3):
        for L,T in ((2,4),(4,1),(4,2),(4,8)):
            A=[moment(L,T,D,j,True) for j in range(3)]
            N=[moment(L,T,D,j,False) for j in range(3)]
            for h,m in [(A,L//2),(N,0)]:
                exact=twirl(L,T,D,m)
                assert h[1]==fmpq(exact.numerator,exact.denominator)
                assert h[1]**2<=h[2]<=h[1]
            if L==2:
                for j in [1,2]:
                    assert N[j]==prod(fmpq(D+h,D*D+h) for h in range(2*j))**((T+1)//2)
                # Independent variance of purity of a Haar bipartite state.
                n=D*D
                mu=fmpq(2*D,n+1)
                var=fmpq(2*(n-1)**2,(n+1)**2*(n+2)*(n+3))
                assert A[2]==N[2]*(mu**2+var)
            if L==4 and T==1:assert A==N
            def poly(vals,k):
                return sum((-1)**j*comb(k,j)*vals[j] for j in range(k+1))
            lower=sum((poly(A,k)-poly(N,k))/k for k in [1,2])
            tail=poly(A,2)
            assert 0<=N[1]-A[1]<=lower and 0<=tail<1
            print('D,L,T',D,L,T,'lower B2',lower,'tail factor',tail)
    print('Gram rank 5 of 6, beta moments, purity variance, second and fourth copy checks passed')

if __name__=='__main__':
    test()
