"""Exact identities and independent Taylor check on a noncommuting ray."""
from sympy import (symbols, Matrix, eye, Rational, prod, expand, Poly,
                   trace, kronecker_product, diag, ones)

if not __debug__:
    raise RuntimeError("enable assertions")

x,y,z = symbols("x y z")
assert expand(4*(1+x)*(1+y)*(1+z)-(2+x+y+z)**2
              -4*y*z*(1+y)*(1+z)+(x-y-z-2*y*z)**2) == 0
u,p = symbols("u p")
assert expand((p+u)**3-u*(3*p-u)**2-p*(p-3*u)**2)==0
print("one-mode and scalar factorizations: OK")

# An arbitrary Hermitian two-by-two triple summing to 3I can be made
# real symmetric: diagonalize one and remove the off-diagonal phase of another.
l,m,n = symbols("l m n")
A = Matrix([[x,y],[y,z]])
B = Matrix([[l,m],[m,n]])
T = [A,B,3*eye(2)-A-B]
a = [M.det() for M in T]
R = prod(a)+sum((M.trace()-1)*a[i-1]*a[i-2]
                 +a[i]*(3*eye(2)-M).det() for i,M in enumerate(T))
K = diag(*T)+kronecker_product(ones(3), eye(2))
assert expand(K.det(method="berkowitz")-R)==0
print("2x2 identity by 6x6 block determinant: OK")

H1 = Matrix([[1,2,0],[2,-2,1],[0,1,0]])
H2 = Matrix([[0,0,1],[0,1,2],[1,2,0]])
H = [H1,H2,-H1-H2]
t = symbols("t")
U = [eye(3)+t*M for M in H]
P = diag(*U)+kronecker_product(ones(3),eye(3))
num = Poly(P.det(method="domain-ge"), t)**3
den = Poly(prod(M.det()*(3*eye(3)-M).det()**2 for M in U),t)
c = Rational(3,32)*sum(trace((M**2-L**2)**2)
                      for i,M in enumerate(H) for L in H[:i])
assert c>0 and den.nth(0)>0
assert (num-den*Poly(1+c*t**4,t)).rem(Poly(t**5,t)).is_zero
print("exp(g) quartic coefficient via 9x9 determinant:", c)
