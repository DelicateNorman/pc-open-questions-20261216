"""One-sided rank certificate in finite characteristic for a six-parameter class."""
from hashlib import sha256
from itertools import combinations_with_replacement as multisets
from math import isqrt
from flint import nmod_mat
from lattice import ORIGIN, add, demand, lattice, pivots

PAIRS=list(multisets(range(6),2))
TRIPLES=list(multisets(range(6),3))

def cubic(X,p,a):
    V,T=lattice(X,3)
    demand(len(a)==len(V) and all(0<x<p for x in a),'invalid coefficients')
    indices=pivots(nmod_mat(list(zip(*V)),p))
    demand(len(indices)==4,'no tangent basis')
    basis=[v for i,v in enumerate(V) if i not in indices]
    keys=sorted({add(v,w) for v in T for w in [ORIGIN]+V})
    col={v:i for i,v in enumerate(keys)}
    A=nmod_mat(5*len(T),len(keys),p)
    for i,v in enumerate(T):
        # r(v) = sum a_j r(v+v_j); and the four logarithmic derivatives
        A[5*i,col[v]]=1
        for c,w in zip(a,V):
            j=col[add(v,w)]
            A[5*i,j]=-c
            for k,b in enumerate(w):
                if b:
                    A[5*i+1+k,j]=b*c
    Z,g=A.nullspace()
    if g!=1:
        return None
    return {idx:int(Z[col[add(add(basis[i],basis[j]),basis[k])],0])
            for idx in TRIPLES for i,j,k in [idx]}

def test_zero(X,p=1000033,seed=0):
    demand(type(p) is int and p>3 and all(p%i for i in range(2,isqrt(p)+1)),'not prime')
    a=[1+int.from_bytes(sha256(f'{seed}:{j}'.encode()).digest(),'big')%(p-1) for j in range(10)]
    values=cubic(X,p,a)
    if values is None:
        return None
    C=nmod_mat([[values[tuple(sorted(pair+(k,)))] for pair in PAIRS]
                for k in range(6)],p)
    K,d=C.nullspace()
    if d!=15:
        return None
    cols={t:i for i,t in enumerate(TRIPLES)}
    B=nmod_mat(6*d,len(TRIPLES),p)
    for k in range(6):
        for i,pair in enumerate(PAIRS):
            j=cols[tuple(sorted(pair+(k,)))]
            for l in range(d):
                B[k*d+l,j]=K[i,l]
    rank=B.rank()
    demand(rank<=55,'inconsistent residue')
    return 55-rank  # Zero certifies zero. Positive values are upper bounds only.

if __name__=='__main__':
    from lattice import read_cases
    import sys
    data=read_cases()
    for name in sys.argv[1:]:
        value=test_zero(data[name][1])
        print(name,'zero certified' if value==0 else 'inconclusive',value)
