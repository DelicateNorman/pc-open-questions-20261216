"""Exact complex contractions: direct permutations versus transfer-cycle traces."""
from itertools import permutations, product
from math import factorial, prod
import sympy as sp

i=sp.I
a=sp.Matrix([1,1+i,2-i,-i])
b=sp.Matrix([2-i,-1,1+2*i,1])
G=sp.eye(4)+a*a.H
H=2*sp.eye(4)+b*b.H
X=sp.Matrix([[1,i,0,0],[-i,0,2,0],[0,2,3,0],[0,0,0,-2]])


def table(C):
    return sp.Matrix(4,4,lambda j,k:C[2*(j//2)+k//2,2*(j%2)+k%2])


def cycle(A,B,n):
    T=table(A)*table(B).T
    # Exponential generating function of labeled cycles.
    coeff=[sp.S.One]
    for k in range(1,n+1):
        coeff.append(sp.expand(sum((T**l).trace()*coeff[k-l] for l in range(1,k+1))/k))
    return coeff[n]


def to_gaussian(C):
    vals=[[complex(x) for x in row] for row in C.tolist()]
    if any(abs(z)>16 or z.real!=int(z.real) or z.imag!=int(z.imag)
           for row in vals for z in row):
        raise ArithmeticError("expected small Gaussian integers")
    return vals


def contract(n,remove=0,mark=None):
    # Each edge carries an independent permutation. Left row variables index
    # the matched ket, left column variables the matched bra. Removing a
    # marked layer inserts the full Bell projector in place of the two sites.
    L,R=to_gaussian(G),to_gaussian(H)
    left=to_gaussian(mark) if mark is not None else L
    total=0j
    bits=list(product(range(4),repeat=n))
    for p,q in product(permutations(range(n)),repeat=2):
        def paired(x):
            return tuple((x[p[j]]&2)+(x[q[j]]&1) for j in range(n))
        entries=[(x,paired(x)) for x in bits if x[:remove]==paired(x)[:remove]]
        for x,u in entries:
            for y,v in entries:
                total+=prod((left if j==0 else L)[x[j]][y[j]]*R[u[j]][v[j]]
                            for j in range(remove,n))
    # Gaussian integer operations with a conservative bound on every
    # partial sum and product; binary64 represents integers up to 2^53.
    if factorial(n)**2*16**n*16**(2*n) >= 2**52:
        raise ArithmeticError("range")
    if total.imag!=0:
        raise ArithmeticError("not real")
    return sp.Rational(int(total.real),factorial(n)**2)

def check(test):
    if not test:
        raise ArithmeticError("comparison failed")


if __name__=="__main__":
    for n in (1,2,3):
        expected=cycle(G,H,n)
        check(contract(n)==expected)
        # Separate replacement at one left vertex via first variation.
        t=sp.Symbol("t",real=True)
        deriv=cycle(G+t*X,H,n).diff(t).subs(t,0)/n
        check(contract(n,mark=X)==deriv)
        mult=sp.S.One
        for k in range(1,min(n,2)+1):
            mult*=sp.Rational(n-k+4,n-k+1)**2
            check(contract(n,k)==mult*cycle(G,H,n-k))
        print("n, average, one marked contraction:",n,expected,deriv)
    check(cycle(G,H,1)!=cycle(G,H.conjugate(),1))
    print("orientation reversal detected; single and double deletions agree")
