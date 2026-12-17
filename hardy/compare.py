"""Ball arithmetic, independent projected-coordinate integration."""
from flint import arb, ctx
from sympy import symbols, Poly, Rational, integrate

ctx.prec=230
x,t=symbols("x t")
poly=Poly(Rational(9,8)*integrate((1-x*x)*(1-(x+t)**2),(x,-1,1-t)),t)
if integrate(poly.as_expr(),(t,0,2))!=1:
    raise ArithmeticError("coordinate normalization")

def compare(a):
    g=arb.gamma
    pi=arb.pi()
    P=2**(4+a)*(g(2+a/4)/g((2-a)/4))**2
    F=a*(3+a)*(4+a)*pi.sqrt()*g((3+a)/2)/(4*g(1-a/2))
    ratio=(2*pi).sqrt()/64*a*(3+a)*(4+a)*g((3+a)/4)*g((5+a)/4)*g((2-a)/4)/(g(2+a/4)**2*g(1-a/4))
    moment=sum(arb(int(c.p))/int(c.q)*2**(a+j+1)/(a+j+1) for (j,),c in poly.terms())
    integral=moment/(6*g(1+a)*(pi*a/2).sin())
    if not (ratio-F/P).contains(0) or not (F*integral-3/(6+a)).contains(0):
        raise ArithmeticError("independent calculation mismatch")
    if (2*F*integral-3/(6+a)).contains(0):
        raise ArithmeticError("double counting pairs")
    return P,F,F-P

for k in range(1,32):
    p,f,diff=compare(arb(k)/16)
    if k==16 and not (p.contains(arb(25)/8) and f.contains(5)):
        raise ArithmeticError("biharmonic benchmark")
for k,sign in ((74854895974027151977,-1),(74854895974027151978,1)):
    a=arb(k)/10**20
    p,f,diff=compare(a)
    if not sign*diff>0:
        raise ArithmeticError("crossing")
    print(a,diff)
print("31 interior cases, both endpoints of the bracket and pair-count controls passed")
