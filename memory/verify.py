"""Exact checks of the contraction certificate and its invariances."""
from fractions import Fraction as Q
from itertools import combinations, product
from math import isqrt

import sympy as S


def require(t):
    if not t:
        raise ValueError("unverified")


def compound(m):
    i=list(combinations(range(m.rows),2))
    j=list(combinations(range(m.cols),2))
    return S.Matrix([[m[a,k]*m[b,l]-m[a,l]*m[b,k] for k,l in j] for a,b in i])


def volume(m):
    return sum(abs(t) for t in compound(m))


def ceil_root(x,scale=10**12):
    f=Q(x)*scale**2
    y=isqrt(f.numerator//f.denominator)
    return Q(y+int(y*y<f),scale)


def bound(T,n):
    terms=[S.eye(T[0].rows)]
    for _ in range(n):
        terms=[x*y for x in terms for y in T]
    return sum(ceil_root(volume(m)) for m in terms)


def chain(mats,rho):
    n=len(rho)
    A=sum(mats,S.zeros(n))
    require(all(x>=0 for g in mats for x in g))
    require(A*S.ones(n,1)==S.ones(n,1) and rho*A==rho and sum(rho)==1 and min(rho)>=0)
    return mats,rho


def test_model(name,T,pi,words):
    T,pi=chain(T,pi)
    d=T[0].rows
    def mat(w):
        u=S.eye(d)
        for k in w:
            u=u*T[int(k)]
        return u
    def h(w):
        return S.Matrix([[(pi*mat(i+w+j)*S.ones(d,1))[0] for j in words] for i in words])
    H=h("")
    require(H.det()!=0 and len(words)==d)
    U=[h(str(j))*H.inv() for j in range(len(T))]
    blocks=[""]+list(map(str,range(len(T))))+["01","10","001","111"]
    for w in blocks:
        v=S.eye(d)
        for j in w:
            v=v*U[int(j)]
        require(v*H==h(w))
        for x in T:
            require(compound(v*x)==compound(v)*compound(x))
            require(volume(v*x)<=volume(v)*volume(x))
    for k in range(1,12):
        # A finite linear representation need not be in the Hankel basis.
        upper=bound(T,k)
        if upper<1:
            print(name,"rank",d,"det H",H.det(),"length",k,"upper",upper)
            return
    raise ValueError("no small contraction found")

if __name__=="__main__":
    test_model("forbidden 11",[S.Matrix([[1,0],[2,0]])/2,S.Matrix([[0,1],[0,0]])/2],
               S.Matrix([[2,1]])/3,["","1"])
    p=S.Rational(3,4)
    test_model("biased parity",[S.diag(p,1-p),S.Matrix([[0,1-p],[p,0]])],
               S.Matrix([[p,1-p]]),["","0"])
    test_model("nonergodic mixture",[S.diag(1-p,p),S.diag(p,1-p)],
               S.Matrix([[1,1]])/2,["","0"])
    mats=[S.Matrix(a)/5 for a in [[[3,1,0],[0,0,2],[0,1,0]],[[0,1,0],[1,2,0],[1,1,2]]]]
    test_model("sparse, nonunifilar",mats,S.Matrix([[5,6,4]])/15,["","0","00"])
    require(bound(mats,1)>1 and bound(mats,2)>1 and bound(mats,3)<1)
    fair=[S.eye(2)/2,S.Matrix([[0,1],[1,0]])/2]
    require(all(bound(fair,k)==1 for k in range(1,5)))
    print("fair parity: unreduced hidden presentation does not contract; visible rank one")
