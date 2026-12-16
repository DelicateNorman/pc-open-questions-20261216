"""Direct Euler calculation on the real unstable plane, no complex frequencies."""
import sympy as sp
from math import prod
x,y=sp.symbols('x y')
def D(f):
    return (y*f.diff(x)+(y-x)*f.diff(y)).expand()
jets=[x,y,y-x,-x,-y,x-y]
def terms(d,w,small=1):
    if d==0:
        if w==0: yield ()
        return
    for i in range(small,w//d+1):
        for c in terms(d-1,w-i,i):
            yield (i,)+c
def euler(t):
    q=0
    for i,k in enumerate(t):
        E=prod(jets[j%6] for j in t[:i]+t[i+1:])
        for _ in range(k):
            E=-D(E)
        q+=E
    r=len(t)-1
    return [sp.expand(q).coeff(x,a).coeff(y,r-a) for a in range(r+1)]
for m in range(1,7):
    for r in range(2,2*m+1,2):
        basis=list(terms(r,2*m))
        previous=list(terms(r,2*m-1))
        dim=len(basis)-len(previous)
        A=sp.Matrix([euler(t) for t in basis])
        assert A.rank()==dim-int((m,r)==(6,4))
        print(m,r,dim,A.rank())
        if (m,r)==(6,4):
            vec=sp.zeros(1,len(basis))
            for t,v in [((1,1,5,5),1),((1,2,4,5),-2),((2,2,4,4),1)]:
                vec[basis.index(t)]=v
            assert vec*A==sp.zeros(1,r)
