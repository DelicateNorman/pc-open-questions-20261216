"""Symbolic checks for the tilted recursion, string and mass equations. SymPy."""
import sympy as s


def zero(expr):
    if s.simplify(expr) != 0:
        raise ArithmeticError(expr)


v, g, z, D, p, t, b, x = s.symbols("v g z D p t b x", positive=True)
k = s.symbols("k", integer=True, positive=True)
H = g+v**2*D
G = H/(1+v)
arg = 2/(1+v)
next_H = (1+v)*(G**2+(arg-1)*z**2)/arg
zero(next_H - (g**2+z**2)/2 - v**2*(g*D+(v**2*D**2-z**2)/2))
num = (1+v)**(1-k)-1+(k-1)*v
zero(s.diff(num,v,2).subs(v,0)-k*(k-1))
zero(s.diff(num,v,3).subs(v,0)+k*(k-1)*(k+1))
print("PGF propagation and the quadratic and cubic terms verified")

A, Z, Y, phi = [s.Function(name)(t) for name in ["A","Z","Y","phi"]]
rules = {s.diff(Z,t): A*Z+(Z**2-p**2)/2, s.diff(Y,t):-A*Y, s.diff(phi,t):-Z*phi/2}


def dt(expr):
    return s.simplify(s.diff(expr,t).subs(rules))


right = 2*Y*Z*phi/p**2
zero(dt(right)/Y+phi)
zero(dt(dt(right)/Y)/Y-(p/2)**2*right/Y**2)
U = Z-p+A
zero(dt(U)-p*U-U**2/2-s.diff(A,t)+A**2/2)
zero(dt(dt(phi))-A*dt(phi)-p**2*phi/4)
print("string equation, Wronskian input and Laplace equations verified")

nu = (b+1)/2
base = x**(nu-1)*s.exp(-x-p*p*t*t/(16*x))
zero(s.diff(base,t,2)-b/t*s.diff(base,t)-p**2/4*base
     -p**2/4*s.diff(base,x))
print("integral solution agrees after one integration by parts")
