"""Exact checks of scaling, exponent endpoints and the secant inequality."""
from fractions import Fraction as F
from itertools import product
from math import gcd
import sympy as sym

d,alpha,p=sym.symbols('d alpha p',positive=True)
s=2*d*p/(d+alpha)
gamma=(alpha+2)/(2*(p-1))
lower=d*p-d-alpha
upper=d+alpha-(d-2)*p
assert sym.cancel((gamma*s-d)*(p-1)*(d+alpha)-d*upper)==0
assert sym.cancel((2*gamma-d+2)*(p-1)-upper)==0
# Independent dilation derivative of action, with amplitude fixed.
K,M,D=sym.symbols('K M D')
mu=sym.symbols('mu',positive=True)
action=(mu**(2-d)*K+mu**(-d)*M)/2-D*mu**(-d-alpha)/(2*p)
eq=action.diff(mu).subs({mu:1,D:K+M})
assert sym.cancel(sym.solve(eq,K)[0]/M-lower/upper)==0
print('symbolic HLS margin, cutoff margin and mass ratio checked')
pairs=excluded=0
for n in range(3,33):
    for j in range(1,4*n):
        a=F(j,4)
        lo=1+a/n
        hi=min(F(2),(n+a)/(n-2))
        for f in [F(0),F(1,1000),F(1,3),F(1,2),F(999,1000),F(1)]:
            t=lo+f*(hi-lo)
            m=2*n*t/(n+a)
            ok=2<m<F(2*n,n-2) and t<2
            if not ok:
                assert f in (0,1)
                excluded+=1
                continue
            assert f not in (0,1)
            g=(a+2)/(2*(t-1))
            assert g*m>n and 2*g>n-2
            pairs+=1
print('admissible samples',pairs,'endpoints excluded',excluded)

# Exact finite-graph analogue of (1). Choose v,w as nth powers to keep a=k/n rational.
# The two sites share an edge of conductance eta and have unit mass term.
cases=crossings=0
for n in range(2,7):
    eta=F(1,3**n)
    R=lambda v: [v[i]+eta*(v[i]-v[1-i]) for i in range(2)]
    dot=lambda x,y: sum(i*j for i,j in zip(x,y))
    for k in range(1,n):
        if gcd(n,k)>1:continue
        a=F(k,n)
        for roots in product([1,2,3],repeat=4):
            r,t=roots[:2],roots[2:]
            if r==t:continue
            v,w=([F(i)**n for i in h] for h in [r,t])
            Av,Aw=([x/F(y)**k for x,y in zip(R(z),h)] for z,h in [(v,r),(w,t)])
            assert min(Av+Aw)>0
            diff=[i-j for i,j in zip(v,w)]
            lhs=(1-a)*dot(diff,R(diff))
            rhs=sum((Av[i]-Aw[i])*max(r[i],t[i])**k*diff[i] for i in range(2))
            assert 0<lhs<=rhs
            cases+=1
            crossings+=int(diff[0]*diff[1]<0)
        # At the larger endpoint the tangent slope is a lower bound, not an upper bound.
        assert (F(2)**k-1)/(F(2)**n-1)>a*F(2)**(k-n)
print('graph secants',cases,'including opposite signs at the two sites',crossings)
