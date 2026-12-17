"""Independent finite cone test on small laws by exact enumeration of bases."""
from collections import Counter
from fractions import Fraction as Q
from itertools import combinations, product
import json
from pathlib import Path

import sympy as s

from verify import construct, check


def cone(case):
    """All possible edges, in original coordinates, no ordering assumptions."""
    B = s.Matrix(case["B"]).applyfunc(s.Rational)
    c = s.Matrix(case["center"]).applyfunc(s.Rational)
    r = s.Rational(case["rho"])
    masses = [s.Rational(row[2]) for row in case["law"]]
    X = [B.inv()*(s.Matrix([s.Rational(a),s.Rational(b)])-c) for a,b,_ in case["law"]]
    N = len(X)
    edges = list(combinations(range(N),2))
    E = s.zeros(2*N,len(edges))
    for k,(i,j) in enumerate(edges):
        E[2*i:2*i+2,k] = X[i]-X[j]
        E[2*j:2*j+2,k] = X[j]-X[i]
    rhs = s.Matrix.vstack(*(p*s.diag(1,r)*v for p,v in zip(masses,X)))
    # A feasible conic combination can always be reduced to independent
    # columns, then padded by zero coefficients to a basis of col(E).
    rows = list(E.T.rref()[1])
    for basis in combinations(range(len(edges)),len(rows)):
        sub = E.extract(rows,basis)
        if sub.det()==0:
            continue
        w = sub.inv()*rhs.extract(rows,[0])
        if all(x>=0 for x in w) and E[:,list(basis)]*w==rhs:
            return True
    return False


def independent_case(kind,Z,raw,theta,rho):
    p = [Q(i,sum(raw)) for i in raw]
    c,d = [sum(t[k]*q for t,q in zip(Z,p)) for k in range(2)]
    # Place the two modal coordinates along uncorrelated directions.
    # The fast observable is y + theta*x; the slow one is orthogonal
    # to it in the covariance inner product.
    a = sum(q*(y-d+theta*(x-c))*(x-c) for (x,y),q in zip(Z,p))
    b = sum(q*(y-d+theta*(x-c))*(y-d) for (x,y),q in zip(Z,p))
    det = b+a*theta
    return dict(kind=kind,B=[[1/det,a/det],[-theta/det,b/det]],
                center=[c,d],rho=rho,law=[(*z,w) for z,w in zip(Z,p)])


def compare(data,counts):
    try:
        edges = construct(data)
    except ValueError as exc:
        reason = str(exc)
    else:
        reason = "yes"
        check(data,edges)
    assert (reason=="yes")==cone(data), (reason,data)
    counts[reason] += 1


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O")
    cases = json.loads(Path(__file__).with_name("laws.json").read_text())
    tested = Counter()
    for data in cases:
        if len(data["law"])<=4:
            compare(data,tested)
    print("Named cases with up to four sites:",dict(tested))
    layouts = [
        ("axes",[(0,0),(1,0),(3,0),(0,4)]),
        ("axes",[(1,0),(4,0),(0,2),(0,5)]),
        ("parallel",[(-2,0),(0,0),(1,1),(3,1)]),
        ("parallel",[(-4,0),(0,0),(2,0),(3,1)])]
    for number,(kind,sites) in enumerate(layouts):
        tested = Counter()
        for raw,theta,rho in product([(1,1,1,1),(1,2,3,4),(4,2,2,1)],
                                      (-3,-1,0,1,2,5),(Q(6,5),2,4,12)):
            compare(independent_case(kind,sites,raw,theta,rho),tested)
        print("Layout",number,dict(tested))
    good = construct(cases[0])
    for bad in (-1,0,good[0,1]+Q(1,10**50)):
        try:
            check(cases[0],{**good,(0,1):bad})
        except ValueError:
            continue
        raise AssertionError("accepted corrupted edge")
    print("Negative, missing and 10^-50 perturbed edge rejected")
