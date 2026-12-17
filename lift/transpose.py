"""Paired-index contraction versus the incoming-matrix convention, exactly."""
from itertools import product
import sympy as s


def need(ok):
    if not ok:
        raise ArithmeticError("convention check failed")


def tr(M):
    return s.expand(M.trace())


def dense(M):
    return M.applyfunc(s.expand)


def norm(M):
    return dense(M/tr(M))


i=s.I
bits=list(product(range(2),repeat=2))
X=s.Matrix([[3,1+i],[1-i,2]])
Y=s.Matrix([[2,i],[-i,3]])
L=X*X
R=Y*Y
a=s.Matrix([1,1+i,2-i,-i])
G=s.eye(4)+a*a.H
kron=s.kronecker_product
# Direct summation over the paired indices in the two-edge path L-G-R.
direct=s.expand(sum(L[p,q]*G[2*p+r,2*q+t]*R[r,t]
                    for (p,q),(r,t) in product(bits,repeat=2)))
left=s.Matrix(2,2,lambda p,q:sum(G[2*p+r,2*q+t]*R[r,t] for r,t in bits))
right=s.Matrix(2,2,lambda r,t:sum(G[2*p+r,2*q+t]*L[p,q] for p,q in bits))
for flip in (True,False):
    def msg(C):
        return norm(C.T if flip else C)
    M,N=msg(L),msg(R)
    def units(a,b):
        return s.eye(2)[:,a]*s.eye(2)[b,:]
    C=s.Matrix(2,2,lambda a,b:tr(G*kron(units(b,a),N)))
    D=s.Matrix(2,2,lambda a,b:tr(G*kron(M,units(b,a))))
    P,Q=msg(C),msg(D)
    candidate=s.cancel(tr(G*kron(M,N))*tr(L*P)*tr(R*Q)/(tr(M.T*P)*tr(N.T*Q)))
    if flip:
        need(P==norm(left.T) and Q==norm(right.T))
        need(candidate==direct)
    else:
        need(candidate!=direct)
    print("transpose, Bethe value, direct sum:",flip,candidate,direct)

# Test the two inverse reductions in (5) without diagonalizing the messages.
# Use M=X^2 and N=Y^2; normalizing rays cancels from both formulas.
need(dense(L*R.T-R.T*L)!=s.zeros(2))
z=tr(L*R.T)
V=X.inv()*Y.inv().T
need(dense(z*V*V.H*X*R.T*X/z)==s.eye(2))
need(dense(z*V.T*V.conjugate()*Y*L.T*Y/z)==s.eye(2))
need(dense(V*V.H*X*R*X)!=s.eye(2))
print("noncommuting inverse reductions and negative control passed")
