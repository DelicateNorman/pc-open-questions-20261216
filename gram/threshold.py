"""Verify the two projective thresholds and the homogeneous bifurcation."""
from sympy import symbols, Rational as Q, Poly, together, discriminant, factor

p,c=symbols('p c')


def check(v):
    if not v:
        raise ArithmeticError("threshold check failed")


lower=2*p/(1+4*(1-p)**2)
upper=(2*p+8*p**2)/(1+4*p**2)
check(factor(upper-lower-1-(2*p-1)**2*(4*p**2-4*p-5) /
             ((4*p**2+1)*(4*(1-p)**2+1)))==0)
r=(3*p+c*(6*p**2-3*p**3))/(1+c*p**2*(3-2*p))
l=3*p/(1+c*(1-p)**3)
P=together(r-l-1).as_numer_denom()[0].expand()
check(P.subs(p,0)==-c-1)
check(factor(P.subs(p,Q(1,2))-(c-4)*(5*c+16)/64)==0)
check(P.subs({c:Q(309668,100000),p:Q(3711,10000)})>0)
D=discriminant(P,p)
F=c**5-40*c**3-16*c**2+336*c+16
check(factor(D+46656*c**8*(c+1)*(c**3-3*c**2-24*c-1)*F)==0)
check(Poly(D/c**8,c).count_roots(0,4)==1)
check(Poly(F,c).count_roots(Q(3096679819,10**9),Q(3096679820,10**9))==1)
print("Unique discriminant crossing: 4.096679819 < kappa_* < 4.096679820")
for h in (2,3):
    flow=(1+c*p**h)*(1-p)-(1+c*(1-p)**h)*p
    check(factor(flow-(1-2*p)*(1-c*p*(1-p)))==0)
print("Two- and three-input all-equal factors: same bifurcation above contrast five.")
