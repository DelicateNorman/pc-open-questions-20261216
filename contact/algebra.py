"""Independent symbol derivation, exact polynomial identities and gamma comparison."""
from flint import arb, ctx
import sympy as s

if not __debug__:
    raise RuntimeError("Run without -O")

L,z = s.symbols("L z", real=True)
A,B,C,D = s.symbols("A B C D")
k,mu = s.symbols("k mu", positive=True)
u = s.Matrix([A+B*z,C+D*z])*s.exp(-k*z)
div = s.I*k*u[0]+u[1].diff(z)
navier = mu*(u.diff(z,2)-k**2*u)+(L+mu)*s.Matrix([s.I*k*div,div.diff(z)])
eq = s.simplify(navier*s.exp(k*z))
sol, = s.solve(list(eq.subs(z,0))+list(eq.diff(z)),[B,D],dict=True)
assert s.simplify(sol[D]-s.I*sol[B]) == 0
assert s.simplify(sol[B]+k*(L+mu)*(A+s.I*C)/(L+3*mu)) == 0
assert eq.subs(sol).applyfunc(s.simplify).is_zero_matrix
bad = eq.subs({B:sol[B], D:-s.I*sol[B]})
assert bad.subs({L:1,k:1,mu:1,A:1,C:0,z:0}).is_zero_matrix is False
tr = -s.Matrix([mu*(u[0].diff(z)+s.I*k*u[1]), L*div+2*mu*u[1].diff(z)])
inv = tr.subs(sol).subs(z,0).jacobian([A,C]).inv()
out = (-inv[1,:]).applyfunc(s.factor)
print("D/B",s.cancel(sol[D]/sol[B]),"opposite sign rejected; outward row",out)
assert s.simplify(out[0]-s.I/(2*k*(L+mu))) == 0
assert s.simplify(out[1]+(L+2*mu)/(2*k*mu*(L+mu))) == 0

n = s.symbols("n", integer=True, nonnegative=True)
rho = ((2*n+1)/(2*n+2))**2
assert s.factor(1/(3*n+4)-rho/(3*n+1)).is_nonnegative
R = (4*n+1)*(4*n+5)/(64*(n+1)**2)
U = R + 1/(50*(n+1)**4)
res = lambda f: s.factor(f-rho*(f.subs(n,n+1)+1/(4*n+5)))
assert s.simplify(res(R)+81/(256*(n+1)**2*(n+2)**2*(4*n+5))) == 0
for expr in s.cancel(res(U)).as_numer_denom():
    coeffs = s.Poly(expr,n).all_coeffs()
    print("upper residual coefficients",coeffs)
    assert all(c > 0 for c in coeffs)
xi = s.symbols("xi", real=True)
a = 2*n+s.Rational(1,2)
ratio = s.cancel(2*a*(s.Rational(1,4)+xi**2)/(a**2+xi**2))
assert s.simplify(ratio-1/(4*n+1)-
                  32*n*(2*n+1)*xi**2/((4*n+1)*((4*n+1)**2+4*xi**2))) == 0

ctx.prec = 180
q = arb(1)/4
value = (q.gamma()/(1-q).gamma())**2/8
print("gamma evaluation S",value,"6S",6*value)
for multiple,low in ((1,1094219807613),(6,6565318845679)):
    assert low < multiple*value*10**12 < low+1
