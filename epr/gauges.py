"""Bell and computational bases; exact and stress tests for the obstruction."""
from fractions import Fraction as Q
from itertools import product
import sympy as S
import numpy as np
from verify import demand, oriented

I=S.eye(2)
X,Y,Z=(S.Matrix(t) for t in ([[0,1],[1,0]],[[0,-S.I],[S.I,0]],[[1,0],[0,-1]]))
op=S.kronecker_product
gen=[op(m,I) for m in (X,Y,Z)]+[op(I,m) for m in (X,Y,Z)]
b,t=S.symbols('b t',real=True)


def projector(v):
    w=S.Matrix(v)
    return w*w.T/2


K=(b+1)*projector([0,1,1,0])+(b-1)*projector([1,0,0,-1])


def algebra():
    demand(S.simplify(2*K-b*S.eye(4)-op(X,X)-b*op(Y,Y)+op(Z,Z))==S.zeros(4))
    R=(I-S.I*(X+Y+Z))/2
    demand(all(S.simplify(R*u*R.H-v)==S.zeros(2) for u,v in [(X,Y),(Y,Z),(Z,X)]))
    H=op(R,R)*K*op(R,R).H
    B=op(I,X)*H*op(I,X)
    expected=S.Matrix([[1,0,0,0],[0,1-t*b,t,0],[0,t,1-t*b,0],[0,0,0,1]])
    demand(S.simplify(S.eye(4)-t*B-expected)==S.zeros(4))
    W=S.Matrix.hstack(*(S.Matrix(v) for v in [[1,0,0,1],[0,1,-1,0],[0,1,1,0],[1,0,0,-1]]))/S.sqrt(2)
    demand(S.simplify(W.H*K*W)==S.diag(0,0,b+1,b-1))
    seen=set()
    for sign in (-1,1):
        for j in range(3):
            A=S.simplify(W.H*(gen[j]+sign*gen[j+3])*W)
            u,v=sorted((r,c) for r,c in product(range(4),repeat=2) if A[r,c]!=0)
            demand(u==v[::-1] and u[0]!=u[1] and abs(A[u])==2)
            demand((u==(0,1))==(sign==-1 and j==1))
            seen.add(u)
    demand(len(seen)==6)
    print("Pauli expansion, two rotations and all six Bell pairs passed")


def kernel(h):
    G=S.eye(4)-S.Rational(1,8)*K.subs(b,h)
    cols=[*(G*x for x in gen),*(-x*G for x in gen)]
    mat=S.Matrix.hstack(*(u.reshape(16,1) for u in cols))
    N=mat.nullspace()
    if -1<h<1:
        demand(len(N)==1 and N[0]==S.Matrix([0,-1,0,0,1,0]*2))
    else:
        demand(len(N)==3)
    return len(N)


def stress():
    rng=np.random.default_rng(140426)
    basis=np.array([np.array(m,dtype=complex) for m in gen])
    count=0
    for h in [-.99,-.6,0,.3,.99]:
        for l in [.0001,.125,.25]:
            G=np.eye(4)-l*np.array(K.subs(b,h),dtype=complex)
            for scale in [0,1e-5,.03,.6,2]:
                for _ in range(36):
                    v=np.tile([[0.,1,0],[0,-1,0]],(2,1))+scale*rng.normal(size=(4,3))
                    v/=np.linalg.norm(v,axis=1)[:,None]
                    A,B=np.einsum("ai,ijk->ajk",v.reshape(2,6),basis)
                    cost=np.linalg.norm(B @ G-G @ A)
                    gap=l*(1-abs(h))
                    for pair in [v[:2],v[2:]]:
                        loss=8-2*(pair[0,1]-pair[1,1])**2
                        demand(2*cost**2+1e-12>=loss*gap**2)
                    demand(np.linalg.norm(B-A)<=2*cost+1e-12)
                    if cost<gap:
                        demand(np.all(v[:,1]*np.array([1,-1,1,-1])>0) or
                               np.all(v[:,1]*np.array([1,-1,1,-1])<0))
                    count+=1
    print("residual stress cases",count)


def triangle_test():
    totals=[]
    for p in (X,Y,Z):
        totals.append(op(p,p,I)+op(I,p,p)+op(p,I,p))
    xx,yy,zz=totals
    m=(3*b*S.eye(8)+xx+b*yy-zz)/2
    n=(3*b*S.eye(8)-xx-yy-b*zz)/2
    u=S.symbols("u")
    for H,target in [(m,(u-b)**4*(u*u-4*b*u+3*b*b-3)**2),
                     (n,u**2*(u-2*b+2)**2*(u-2*b-1)**4)]:
        demand(S.expand(H.charpoly(u).as_expr()-target)==0)
        print(S.factor(target))


def controls():
    triangle=[(i,j,Q(1,8),Q(1,3)) for i,j in [(0,1),(1,2),(0,2)]]
    for n,e,m in [(3,triangle,1),(2,[(0,0,Q(1,8),0)],1),
                  (2,[(0,1,Q(1,8),Q(-6,5))],1),(2,[(0,1,Q(1,3),0)],1),
                  (2,[(0,1,Q(0),0)],1),(3,triangle,0)]:
        try:
            oriented(n,e,m)
        except ValueError:
            continue
        raise AssertionError("invalid certificate")
    print("six rejected cases: odd cycle, self-loop, b, step, weight, repetitions")


if __name__=="__main__":
    algebra()
    triangle_test()
    print("kernel dimensions, b=-1,-5/6,...,1:",[kernel(S.Rational(n,6)) for n in range(-6,7)])
    stress()
    controls()
