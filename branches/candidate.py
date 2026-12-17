"""Exact counterexample screen for rational graphs A(u)v+B(u)=0, over Q.
Small cases only. See README.md for the input and proof. No evaluation of input code."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import prod
from pathlib import Path
import json,sys
from flint import fmpz_poly, fmpz_mpoly_ctx

def require(ok,message):
    if not ok: raise ValueError(message)

def validate(o):
    require(type(o) is dict and set(o)=={'A','B','K','points'},'keys')
    A,B,K,ts=[o[k] for k in ('A','B','K','points')]
    for v in (A,B):
        require(type(v) is list and 1<=len(v)<=13 and all(type(i) is int for i in v) and v[-1]!=0,'bad univariate')
    require(max(len(A),len(B)-1)>=2,'affine line')
    require(fmpz_poly(A).gcd(fmpz_poly(B)).degree()==0,'reducible curve')
    require(type(K) is list and 1<=len(K)<=80,'K data')
    require(all(type(t) is list and len(t)==3 and all(type(i) is int for i in t) and min(t[:2])>=0 and sum(t[:2])<=14 and t[2] for t in K),'K monomial')
    require(len(K)==len(set((i,j) for i,j,_ in K)),'repeated monomial')
    require(type(ts) is list and 4<=len(ts)<=8 and all(type(t) is int for t in ts),'parameters')
    P={}
    for i,j,c in K:
        for k,v in enumerate((B,A)):
            for a,b in enumerate(v):
                P[i+a,j+k]=P.get((i+a,j+k),0)+b*c
    P={ij:c for ij,c in P.items() if c}
    require(P and all((i+j)%2==0 and i+j for i,j in P),'P must be even and vanish at zero')
    def ev(v,x):return sum(c*x**i for i,c in enumerate(v))
    def hom(P,x,y,d,D):
        return sum(c*x**i*y**j*d**(D-j) for (i,j),c in P.items())
    R=fmpz_mpoly_ctx.get(('s','t','u'))
    Z=R.gens()
    D=max(j for i,j in P)
    require(hom({(i,j):c for i,j,c in K},Z[0],-ev(B,Z[0]),ev(A,Z[0]),D-1)!=0,'multiple component')
    den=[ev(A,z) for z in Z];num=[-ev(B,z) for z in Z]
    def factor(v):
        I=[i for i,e in enumerate(v) if e]
        d=prod(den[i] for i in I)
        return hom(P,sum(v[i]*Z[i] for i in I),
                   sum(v[i]*num[i]*prod(den[l] for l in I if l!=i) for i in I),d,D)
    val=0
    for signs in product([-1,1],repeat=3):
        a,b,c=signs
        val+=factor(signs)*factor((a,-b,0))*factor((a,0,-c))*factor((0,b,-c))
    require(val==0,'three-soliton identity failed')
    require(all(ev(A,t) for t in ts),'pole')
    points=[(t,Q(-ev(B,t),ev(A,t))) for t in ts]
    def evalP(x,y):return sum(c*x**i*y**j for (i,j),c in P.items())
    total=0
    for e in product([-1,1],repeat=len(ts)):
        v=[(s*x,s*y) for s,(x,y) in zip(e,points)]
        total+=evalP(*map(sum,zip(*v)))*prod(e[i]*e[j]*evalP(v[i][0]-v[j][0],v[i][1]-v[j][1])
                                             for i,j in combinations(range(len(ts)),2))
    require(total!=0,'higher residual is zero')
    return total
if __name__=='__main__':
    print('Nonzero exact higher residual:',validate(json.loads(Path(sys.argv[1]).read_text())))
