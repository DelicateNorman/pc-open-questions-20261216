"""Exact tests of the transfer from Hermitian triples to real precisions."""
from itertools import permutations
from random import Random
import sympy as s
from sympy.polys.matrices import DomainMatrix


def det(M):
    T = DomainMatrix.from_Matrix(M, extension=True)
    return T.domain.to_sympy(T.det())


def transfer(A):
    d = A[0].rows
    I = s.eye(d)
    assert sum(A, s.zeros(d)) == 3*I
    assert all(X == X.H and X.is_positive_definite for X in A)
    lhs = (I + sum((X.inv() for X in A), s.zeros(d))).det()**3
    gap = s.cancel(lhs*s.prod((X.det()/(3*I-X).det())**2 for X in A))
    equal = (A[0]-I)**2 == (A[1]-I)**2 == (A[2]-I)**2
    # Explicit Fourier coefficients, in the real representation.
    K = ((2*A[0]-A[1]-A[2])+s.I*s.sqrt(3)*(A[1]-A[2]))/6
    def realify(M):
        R, S = M.expand().as_real_imag()
        return R.row_join(-S).col_join(S.row_join(R))
    B = realify(K)
    X = s.diag(*[s.eye(2*d)]*3)
    for k in range(3):
        i,j = 2*d*k, 2*d*((k+1)%3)
        X[i:i+2*d,j:j+2*d] = B
        X[j:j+2*d,i:i+2*d] = B.T
    # All diagonal blocks here are identity. Build the half-strength cuts.
    T = s.eye(X.rows)
    cuts = []
    for i in range(3):
        P = s.diag(*[s.eye(2*d) if i == j else s.zeros(2*d) for j in range(3)])
        cuts.append(det(X - (P*X*(T-P)+(T-P)*X*P)/2))
    q = s.cancel(det((3*T-X)/2)**2 * det(X) / s.prod(cuts))
    split = (B*B).applyfunc(s.expand).is_zero_matrix
    assert s.simplify(gap**2*q-1) == 0
    assert split == equal and ((gap==1) if equal else (gap>1))
    return gap


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("enable assertions")
    I = s.eye(2)
    Z = s.diag(1,-1)
    Y = s.Matrix([[0,-s.I],[s.I,0]])
    for r in [s.Rational(2,5), s.Rational(999,1000)]:
        h = [Z,(-Z+s.sqrt(3)*Y)/2,(-Z-s.sqrt(3)*Y)/2]
        assert transfer([I+r*X for X in h]) == 1
    print("two noncommuting equality triples matched")
    A = [I+Z/2, I+Y/3, I-Z/2-Y/3]
    print("strict example, exp(g):", transfer(A))
    for p in permutations(A):
        transfer(p)
    rng = Random(432)
    for i in range(9):
        H = []
        for j in [0,1]:
            a,b,c,d = [rng.randrange(-6,7) for _ in range(4)]
            H.append(s.Matrix([[a,b+c*s.I],[b-c*s.I,d]])/40)
        assert transfer([I+H[0],I+H[1],I-H[0]-H[1]]) > 1
    print("six permutations and nine exact Hermitian triples matched")
