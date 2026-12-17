"""Check finite instances of the invariant-projection inequality.
Python with NumPy and SymPy; standard finite controls, not a limit checker.
"""
from itertools import permutations, product
from math import factorial, prod
import sympy as sp
from exchange import require


def psd(A):
    if A!=A.H:
        return False
    while A.rows:
        if any(A[i,i].is_negative for i in range(A.rows)):
            return False
        k=next((i for i in range(A.rows) if A[i,i].is_positive),None)
        if k is None:
            return A==sp.zeros(A.rows)
        A.row_swap(0,k)
        A.col_swap(0,k)
        A=A[1:,1:]-A[1:,0]*A[0,1:]/A[0,0]
    return True


def frame(d,n,weights):
    require(sum(weights)==1 and min(weights)>0)
    strings=list(product(range(d),repeat=n))
    indices={x:i for i,x in enumerate(strings)}
    columns=[]
    for perm in permutations(range(n)):
        # Inverse string action compared with exchange.py.
        v=sp.zeros(d**(2*n),1)
        for x in strings:
            a=tuple(x[i] for i in perm)
            v[indices[a]*len(strings)+indices[x]]=1
        columns.append(v)
    V=sp.Matrix.hstack(*columns)
    basis=sp.Matrix.hstack(*V.columnspace())
    pinv=(basis.T*basis).inv()
    P=basis*pinv*basis.T
    F=V*V.T/factorial(n)
    require(P*P==P and P*F==F)
    w=[prod(weights[i] for i in x) for x in strings for _ in strings]
    A=sp.diag(*w)
    # It suffices to check the quadratic form in a basis of the span.
    require(psd(basis.T*(F-P*A*P)*basis))
    require(not psd(basis.T*(F-10000*P*A*P)*basis))
    return basis.cols


if __name__=="__main__":
    ranks=[]
    for d,end in [(2,4),(3,3),(4,2)]:
        weights=[sp.Rational(2*i,d*(d+1)) for i in range(1,d+1)]
        for n in range(1,end+1):
            ranks.append((d,n,frame(d,n,weights)))
    print("dimension, copies, rank of the permutation span:",ranks)
    require(not psd(sp.Matrix([[0,1],[1,0]])))
    require(psd(sp.Matrix([[1,sp.I],[-sp.I,1]])))
    require(not psd(sp.Matrix([[1,2*sp.I],[-2*sp.I,1]])))
    print("All nine scaled-up false inequalities rejected; three PSD controls passed.")
