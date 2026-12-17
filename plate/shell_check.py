"""Independently integrate the trial orbital; test the integer decision."""
from flint import arb,ctx
import sympy as s
from verify import sufficient

ctx.prec=186


def check(v):
    if not v:
        raise ArithmeticError("shell check failed")


x=s.Symbol('x',positive=True)
eta=s.sin(s.pi*(x-1))
area=4*s.pi*x*x
A=s.integrate(area*eta**2,(x,1,2))
B=s.integrate(area*s.diff(eta,x)**2,(x,1,2))
pmax=1/s.sqrt(2)
V=2*s.integrate(area,(x,0,pmax))/(2*s.pi)**3
K=2*s.integrate(area*x**2/2,(x,0,pmax))/(2*s.pi)**3
check(s.simplify(K/V)==s.Rational(3,20))
check(s.simplify(V-1/(6*s.sqrt(2)*s.pi**2))==0)
pi=arb.pi()
def ev(x):
    if x==s.pi:
        return pi
    if x.is_Rational:
        return arb(int(x.p))/int(x.q)
    if x.is_Mul:
        import math
        return math.prod(ev(p) for p in x.args)
    if x.is_Add:
        return sum(ev(p) for p in x.args)
    if x.is_Pow:
        return ev(x.base)**ev(x.exp)
    raise ValueError(str(x))
# Worst-case substitution Q r = 64 Z^(2/3), Z r >= 64.
c=ev(s.Rational(1,2)-K/V-B/(128*A)-8*(1+s.pi**2/128)/(512*A*V))
print("shell integrals:",A,B,"coefficient at conservative scales:",c)
check(c>arb(1)/6)
z,k=s.symbols("z k",integer=True,positive=True)
q=s.Symbol("q",integer=True)
exact=32*s.summation(q**2,(q,1,k))/(384*k)
check(s.simplify(exact-(k+1)*(2*k+1)/72)==0)
for Z in range(1,601):
    # Independent accumulation of all successive lower bounds.
    total=0
    for j in range(1,Z+1):
        total+=j*j
        ok=total**3 >= (12*j)**3*Z**2
        check(sufficient(Z,j)==ok)
        if j**3>=216*Z:
            check(ok)
check(sufficient(216,36) and not sufficient(216,35))
for Z,k in ((1,0),(1,2),(-2,1),(3,1.5),(True,1)):
    try:
        sufficient(Z,k)
    except ValueError:
        continue
    raise ArithmeticError("invalid input accepted")
print("180300 integer comparisons, cutoff and neighbor, 5 malformed tests passed")
