"""Check the four-edge star in the original basis and in three gauges."""
from math import prod
import sympy as s


def need(ok):
    if not ok:
        raise ArithmeticError("star check failed")


def four(A):
    return s.kronecker_product(A,A,A,A)


D=s.diag(4096,1)/4097
w=s.zeros(16,1)
w[0],w[15]=64,1
rho=(w*w.T/4097+four(D))/2
S=s.diag(1,64)*s.sqrt(4097)/64
G=four(S)*rho*four(S)
need((G*four(D)).trace()==1)
for k in (1,2,4,8):
    C=s.zeros(2)
    for i in range(16):
        if not i&k:
            weight=prod(D[int(bool(i&j)),int(bool(i&j))] for j in (1,2,4,8) if j!=k)
            C+=weight*G.extract([i,i+k],[i,i+k])
    need(C==s.eye(2))

U=s.Matrix([[1,s.I],[s.I,1]])/s.sqrt(2)
need(U*U.H==s.eye(2))
for r in (64,8,1):
    A=s.diag(1,r)
    B=s.diag(1,64//r)
    center=(rho*four(A*U*A.inv())).trace()
    leaf=(D*B*U.conjugate()*B.inv()).trace()
    g=s.simplify(center*leaf**4)
    t=s.Integer(r)**4
    need(g==(1+s.Rational(32,4097)*(t+1/t))/16)
    need((g>1) if r!=1 else (0<g<1))
    print("center filter ratio, exact g:",r,g)
