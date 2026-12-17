"""Rational geometry on the unit square. No mesh or floating tolerances."""
from fractions import Fraction as Q
from itertools import combinations
from math import prod
from sympy import Matrix
from verify import check


def dot(p,q):
    return sum(a*b for a,b in zip(p,q))


def diff(p,q):
    return tuple(a-b for a,b in zip(p,q))


def halfplanes(X,h,i):
    for j in range(len(X)):
        if j!=i:
            yield diff(X[j],X[i]),h[j]-h[i]


def area(X,h,i):
    poly=[(Q(x),Q(y)) for x,y in [(0,0),(1,0),(1,1),(0,1)]]
    for n,r in halfplanes(X,h,i):
        old,poly=poly,[]
        for a,b in zip(old,old[1:]+old[:1]):
            da,db=dot(n,a)-r,dot(n,b)-r
            if da<=0:
                poly.append(a)
            if da*db<0:
                poly.append(tuple((da*y-db*x)/(da-db) for x,y in zip(a,b)))
    return sum((a[0]*b[1]-a[1]*b[0] for a,b in zip(poly,poly[1:]+poly[:1])),Q(0))/2


def facet(X,h,i,j):
    # P+t v is the equal-cost line. Its speed is exactly the site distance.
    u=diff(X[j],X[i])
    v=(-u[1],u[0])
    P=tuple(c*(h[j]-h[i])/dot(u,u) for c in u)
    lo,hi=[],[]
    square=[((1,0),1),((-1,0),0),((0,1),1),((0,-1),0)]
    for n,r in square+list(halfplanes(X,h,i)):
        s=dot(n,v)
        t=r-dot(n,P)
        if s==0:
            if t<0:
                return Q(0)
        elif s>0:
            hi.append(t/s)
        else:
            lo.append(t/s)
    return max(Q(0),min(hi)-max(lo))


def check_cells(X,h,T):
    N=len(X)
    w={(i,j):facet(X,h,i,j) for i,j in combinations(range(N),2)}
    check(all(w[e]>0 for e in T))
    masses=[area(X,h,i) for i in range(N)]
    check(sum(masses)==1 and min(masses)>0)
    M=[[Q(0)]*N for _ in X]
    for (i,j),c in w.items():
        M[i][i]-=c
        M[j][j]-=c
        M[i][j]=M[j][i]=c
    # Central differences of clipped cell areas, computed as fractions.
    eps=Q(1,10**32)
    for j in range(1,N):
        r=list(h)
        l=list(h)
        r[j]+=eps
        l[j]-=eps
        for i in range(N):
            check((area(X,r,i)-area(X,l,i))/(2*eps)==M[i][j])
    # Compare the full determinant to explicit positive tree weights.
    total=Q(0)
    for E in combinations([e for e in w if w[e]],N-1):
        reached={0}
        for _ in range(N-1):
            for a,b in E:
                if a in reached or b in reached:
                    reached.update((a,b))
        if len(reached)==N:
            total+=prod(w[e] for e in E)
    reduced=Matrix([r[1:] for r in M[1:]])
    check(Q(abs(reduced.det()))==total>0)
    # Coarea determinant in coordinates y_e = d_e*(h_b-h_a)/|d_e|^2 + t_e*J d_e.
    A=Matrix.zeros(2*(N-1))
    for k,(i,j) in enumerate(T):
        d=diff(X[j],X[i])
        v=(-d[1],d[0])
        for m in range(2):
            if i:
                A[2*k+m,i-1]=-d[m]/dot(d,d)
            A[2*k+m,j-1]=d[m]/dot(d,d)
            A[2*k+m,N-1+k]=v[m]
    check(abs(A.det())==1)
    return prod(w[e] for e in T)/total
