"""Exact discrete contraction check, including spin and a complex state."""
from itertools import combinations
import sympy as S


def require(ok):
    if not ok:
        raise ArithmeticError("operator check failed")


m=6
I=S.I
orbs=range(m)
# Two spin states on each of three sites. Coulomb-like positive kernel.
W=S.Matrix(m,m,lambda i,j:S.Rational(1,1+abs(i//2-j//2)))
h=S.Matrix(m,m,lambda i,j:(i-5 if i==j else (I*(i-j)+1 if (i-j)%2==0 else 0)))
require(h==h.H and W.is_positive_semidefinite)


def create(n):
    nxt=list(combinations(orbs,n+1))
    old=list(combinations(orbs,n))
    A=[]
    for i in orbs:
        C=S.zeros(len(nxt),len(old))
        for j,row in enumerate(old):
            if i not in row:
                k=nxt.index(tuple(sorted((i,)+row)))
                C[k,j]=(-1)**sum(x<i for x in row)
        A.append(C)
    return A


def H(n):
    H=S.diag(*(sum(W[i,j] for i,j in combinations(row,2))
                for row in combinations(orbs,n)))
    if n:
        C=create(n-1)
        for i in orbs:
            for j in orbs:
                H+=h[i,j]*C[i]*C[j].H
    return H


def test(n):
    # Use commutators before taking expectations, so the test does
    # not require this generic vector to be an eigenvector.
    H0,Hp,Hm=H(n),H(n+1),H(n-1)
    up,down=create(n),create(n-1)
    psi=S.Matrix([1+I*k+(-1)**k*k**2 for k in range(H0.rows)])
    cols=S.Matrix.hstack(*(c.H*psi for c in down))
    gamma=(cols.H*cols).T
    direct=S.diag(*(sum(W[i,j]*gamma[j,j] for j in orbs) for i in orbs))
    exchange=W.multiply_elementwise(gamma)
    f=S.Matrix([1,2+I,-I,1-I,2,-1])
    C=sum((x*c for x,c in zip(f,up)),S.zeros(Hp.rows,H0.rows))
    A=sum((x*c for x,c in zip(f,down)),S.zeros(H0.rows,Hm.rows))
    added=C.H*(Hp*C-C*H0)
    removed=(A*Hm-H0*A)*A.H
    residual=C.H*C+A*A.H-(f.H*f)[0]*S.eye(H0.rows)
    require(residual.applyfunc(S.expand)==S.zeros(H0.rows))
    lhs=(psi.H*(added-removed)*psi)[0].expand()
    rhs=(f.H*(h*(psi.H*psi)[0]+direct-exchange)*f)[0].expand()
    require(lhs==rhs)
    require((psi.H*(added+removed)*psi)[0].expand()!=rhs)
    require((f.H*exchange*f)[0].expand()>0)
    print("particles, commutator expectation:",n,lhs)


for n in range(1,m):
    test(n)
print("reversed removal sign and omitted exchange rejected in each sector")
