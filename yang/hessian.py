"""Numerical Hessian diagnostic via occupation matrices, without primitive coordinates."""
from itertools import combinations
from math import comb, factorial, prod, sqrt
import numpy as np

def check(deg):
    m=sum(deg)
    dims=[comb(m,a) for a in deg]
    W=np.zeros((3,3))
    rho=0
    for i,j in combinations(range(3),2):
        a,b=deg[i],deg[j]
        W[i,j]=W[j,i]=sqrt(a*b/((m-a)*(m-b)))
        rho=max(rho,sqrt((a-1)*(b-1)/((m-a-1)*(m-b-1))))
    delta=min(1+np.linalg.eigvalsh(W)[0],1-rho)
    total=factorial(m)//prod(factorial(a) for a in deg)
    nullity=dimension=0
    maximum=-3.
    for h in range(m//2+1):
        # Fix which pairs are singly occupied. A contraction against the
        # paired third slot must complement all their orientations.
        L=[[frozenset(I) for I in combinations(range(m-2*h),a-h)]
           if a>=h else [] for a in deg]
        n=[len(x) for x in L]
        if not sum(n):
            continue
        arr=np.zeros((sum(n),sum(n)))
        for i,j in combinations(range(3),2):
            if not (n[i] and n[j]):
                continue
            A=np.array([[int(not I&J) for J in L[j]] for I in L[i]],float)
            if h==0:
                A-=A.mean()  # project orthogonal to the three paired lines
            A*=sqrt(dims[i]*dims[j])/total
            u,v=sum(n[:i]),sum(n[:j])
            arr[u:u+n[i],v:v+n[j]]=A
            arr[v:v+n[j],u:u+n[i]]=A.T
        # Each complementary-orientation pair gives a signed exchange.
        # Its two signs also occur across real vs imaginary Hessians.
        spec=np.linalg.eigvalsh(arr)
        mult=comb(m,2*h)*4**h
        dimension+=mult*sum(n)
        vals=np.concatenate((spec,-spec))-1
        assert vals.max()<1e-10
        nullity+=mult*int((abs(vals)<1e-10).sum())
        maximum=max(maximum,vals[vals<-1e-10].max())
    assert dimension==sum(comb(2*m,2*a) for a in deg)
    assert nullity==comb(2*m,2)-1
    assert maximum+delta<1e-10
    print(deg,'horizontal nullity',nullity,'gap',-maximum,'lower bound',delta)

for degrees in [(1,1,1),(1,1,3),(1,2,3),(2,2,2),(2,2,3),(2,3,4),(1,4,4),(3,3,3)]:
    check(degrees)
