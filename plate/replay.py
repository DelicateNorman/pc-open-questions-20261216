"""Recompute the Li certificates without the closed angular moments."""
from math import factorial
import sympy as S
from flint import arb,ctx

ctx.prec=192
r,q,u,s,t=S.symbols('r q u s t',positive=True)
p=1+2*u/5+(r+q)/8+(r-q)**2/9
# Product rule with the nuclear Coulomb terms canceled on exp(-3r-3q).
# u is the interelectron distance. Only the linear factor 2u/5
# needs a mixed radial derivative against the exponential.
dot=(r+q)*(u**2-(r-q)**2)/(2*r*q*u)
H=(-9*p+p/u+3*(p.diff(r)+p.diff(q))+
   3*S.Rational(2,5)*dot-4/(5*u)-
   (p.diff(r,2)+p.diff(q,2))/2-p.diff(r)/r-p.diff(q)/q)
w=r*q*u


def need(ok):
    if not ok:
        raise ArithmeticError("independent replay failed")


def angular_part(G):
    P=S.cancel(G).subs({r:(s+t)/2,q:(s-t)/2})
    return S.Poly(P,s,t,u)


def radial(F):
    # Integrate s first, combining like terms before enclosure.
    a={}
    for (i,j,k),c in angular_part(F).terms():
        n=i+j+k
        need(j%2==0 and n>0)
        a[j,k]=a.get((j,k),0)+4*c*factorial(n-1)/6**n
    return {jk:arb(int(c.p))/int(c.q) for jk,c in a.items() if c}


# Test the lower energy -737/100 directly by the sign of the Temple form.
mu_num=radial(w*w*p*(H+S.Rational(45,8)*p))
temple=radial(w*w*(H+S.Rational(737,100)*p)*(H+S.Rational(45,8)*p))
L=20000
angles={}
for j,k in set(mu_num)|set(temple):
    # Sum the geometric expansion in (t/s)^2; enclose the remaining sum
    # between 0 and the integral majorant 1/[4(L-1)].
    main=sum(arb(1)/((j+2*n+1)*(j+k+2*n+1)) for n in range(L))
    angles[j,k]=main+arb(0).union(arb(1)/(4*(L-1)))
for name,terms in (("mean test",mu_num),("Temple form",temple)):
    bound=sum(c*angles[jk] for jk,c in terms.items())
    print(name,bound)
    need(bound<0)


# Neutral atom: solve the spherically averaged potential integral before
# multiplying by the second density. The direct and exchange terms
# are formed separately from the two spin orbitals.
a=S.Rational(8,3)
b=S.Rational(2,3)
f=S.exp(-a*r)
g=(1-S.Rational(10,9)*r)*S.exp(-b*r)
def integral(expr):
    return S.integrate(expr*r*r,(r,0,S.oo))

def one(h):
    return S.simplify(integral(h*(-h.diff(r,2)/2-h.diff(r)/r-3*h/r)))

def pair(x,y):
    src=x.subs(r,q)
    inside=S.integrate(q*q*src,(q,0,r))/r
    outside=S.integrate(q*src,(q,r,S.oo))
    return S.simplify(integral((inside+outside)*y))

n=integral(f*f)
m=integral(g*g)
need(integral(f*g)==0)
E=(2*one(f)/n+one(g)/m+pair(f*f,f*f)/n**2+
   (2*pair(f*f,g*g)-pair(f*g,f*g))/(n*m))
print("independent neutral energy",E)
need(E==-S.Rational(8127458,1096875))
