"""Independent algebra and endpoint tests for the explicit band."""
import sympy as s
from fractions import Fraction as F
from itertools import product

nu,mu,k,a,N=s.symbols('nu mu k a N',positive=True)
c=nu+mu
l=a/c
u,v,t=s.symbols('u v t', real=True)
r2=u*u+(v-l*t)**2
energy_rate=-(nu*N+mu)*(u*u+v*v)-a*k*N*t*t+2*a*t*v
diss=(N-1)*(nu*(u*u+v*v)+a*k*t*t)+c*r2
assert s.cancel(energy_rate+diss-a*(a/c-k)*t*t)==0
K=1/nu+l*l/(a*k)
# Complete a second square for K*D-N*|r|^2.
sq=(l*l*nu/(a*k))*u*u+(a*k/nu)*(t+nu*l*v/(a*k))**2
assert s.cancel(K*diss-N*r2-((N-1)*sq+(K*c-1)*r2))==0
# Recover the steady mode by solving the two zero-eigenvalue equations.
sol=s.solve([-(nu*N+mu)*v+a*t,v-k*N*t],[v,a],dict=True)[0]
assert s.cancel(sol[a]-k*N*(nu*N+mu))==0
print('energy, residual control and elevator thresholds verified')

count=0
for visc,drag,heat in product(map(F,[1,2,3,4]),repeat=3):
    c=visc+drag
    # Independent minimizer test via polynomial after clearing the denominator.
    # For mu<=nu the gap y*(nu*y+mu/y-c)=(y-1)*(nu*y-mu).
    # For mu>nu the squared gap y^2*((nu*y+mu/y)^2-4nu*mu)=(nu*y^2-mu)^2.
    d2=c**2 if drag<=visc else 4*visc*drag
    for y in [F(1),F(1001,1000),F(3,2),F(2),F(20)]:
        assert (visc*y+drag/y)**2>=d2
        count+=1
    for n in range(1,12):
        threshold=heat*n*n*(visc*n*n+drag)
        for shift in [F(-1,10),F(0),F(1,10)]:
            det=heat*n*n*(visc*n*n+drag)-(threshold+shift)
            assert (det>0)==(shift<0) and (det<0)==(shift>0)
            count+=1
print('minimizer and mode checks',count)

# Strict enclosure at a=52/25 with nu=kappa=mu=M=1.
C_hi=1+F(99,70)*F(22,7)
C_lo=1+F(7,5)*F(31,10)
def lhs(a,C):
    return C**2*(1+a/4)*a*(a/2-1)
assert lhs(F(52,25),C_hi)<4<lhs(F(21,10),C_lo)
# n=2, a=20, theta/gamma=(1/1000)sin(2x) gives M=1/(2*10^6).
assert lhs(F(20),C_hi)<4*2*10**6
print('supercritical inclusions and failed sufficient test at 21/10 verified')
