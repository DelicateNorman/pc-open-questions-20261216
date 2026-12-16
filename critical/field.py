"""Exact affine-coordinate replay of the weighted divergence in condensed.md."""
import sympy as sp
from collections import Counter

p,L=sp.Rational(2,3),sp.Rational(4,3)
z=sp.symbols('z',real=True)
def check(n,H,a):
    N=n+1
    H=sp.Integer(H)
    last=sp.Rational(n-sum(a),n-len(a))
    r=list(map(sp.Integer,a))+[last]*(n-len(a))
    S=sum(y*y for y in r)
    eps=N*(S+H*H)/(n+H)**2
    assert 2<eps<N*H/(n+H)/2 and max(r)<=L*H
    B=H-eps*(n+H)/N
    beta=p/H
    C=sum(y*y/(1-beta*y) for y in r)
    V=[y*y/(1-beta*y)-y*C/n for y in r]
    drift=sum(y*v for y,v in zip(r,V))
    assert sum(V)==0 and drift>=0
    for y,v in zip(r,V):
        if y==0:
            assert v==0
        if y==L*H:
            assert v+L*drift/B>=0
    d=[y*(2-beta*y)/(1-beta*y)**2 for y in r]
    expr=sum(d)-(n-1)*C/n-sum(y*v for y,v in zip(r,d))/n+beta*drift
    correction=p/(B*H**2)*sum((y-S/n)*y**3/(1-beta*y)**2 for y in r)
    assert correction>0
    assert C-beta*sum(y**3/(1-beta*y) for y in r)==S
    # Change free coordinate y by z and last coordinate by -z.
    # The Euclidean volume Jacobian of this coordinate choice is constant.
    actual=0
    for y,mult in Counter(r[:-1]).items():
        b=r.copy()
        b.remove(y)
        b.remove(last)
        h=sp.symbols('h',positive=True)
        # Implicit derivative with epsilon fixed, not with H fixed.
        constraint=S+2*(y-last)*z+2*z*z+h*h-eps*(n+h)**2/N
        h1=-constraint.diff(z).subs(z,0)/constraint.diff(h).subs(h,H)
        def term(x):
            return x*x*h/(h-p*x)
        A=sum(k*term(x) for x,k in Counter(b).items())+term(y+z)+term(last-z)
        v=term(y+z)-(y+z)*A/n
        logW=-p*((1-eps/N)*h-(eps*n/N)*sp.log(h))
        direct=(v.diff(z)+h1*(v.diff(h)+v*logW.diff(h))).subs({h:H,z:0})
        actual+=mult*direct
    assert actual==expr+correction and actual!=expr

count=0
for n,H in ((100,12),(100,24),(200,24),(400,24)):
    for a in ([16,4,4,1,0],[10,6,6,0,0],[8,8,0,0,0],[5,6,7,3,2]):
        check(n,H,a)
        count+=1
print(count,'affine divergences and flux signs checked; dropping the parameter term failed throughout')
