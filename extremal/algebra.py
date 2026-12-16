"""Algebra audit: Cartesian field components and exact profile integrals."""
import sympy as s


def check(z):
    if s.simplify(s.together(z)) != 0:
        raise ArithmeticError(z)


r,p,Q,D,x,y,u,v,e,m,k=s.symbols('r p Q D x y u v e m k',real=True)
w=x**2+y**2
j=y*u-x*v
Y=1-Q/r+k*w
S=r*Y**2/p-D
rates={r:p,p:-r*(u**2+v**2),Q:e*r**2*j,
       D:1-Q**2/r**2-m**2*r**2*w,x:u,y:v}
lhs=sum(s.diff(S,t)*z for t,z in rates.items())
first=r*Y*u/p+2*k*x-e*r*y
second=r*Y*v/p+2*k*y+e*r*x
gap=(2*k-4*k**2-(e**2-m**2)*r**2)*w+k**2*w**2
check(lhs-first**2-second**2-gap)
check((2*k-4*k**2)-(s.Rational(1,4)-4*(k-s.Rational(1,4))**2))
print("Cartesian square identity holds for symbolic amplitude coefficient k.")

t,a,z,lam=s.symbols('t a z lam',positive=True)
K=e**2+s.Rational(1,4)
main=s.integrate(2*(e**2/z**2-(z-t)*K/z**3),(z,t,s.oo))-m**2/t
check(main-(K-s.Rational(1,2)-m**2)/t)
early=s.integrate(2*(e*lam/z-(z-t)*lam**2/z**2),(z,t,1))
early+=s.integrate(2*(e**2/z**2-(z-t)*K/z**3),(z,1,s.oo))-m**2
check(early-(e**2-s.Rational(1,4)-m**2)+2*lam*(e-lam)*s.log(t)
      -(2*lam**2-K)*(1-t))
print("Both infinite-tail formulae hold, including all factors of 2.")

# Constraint propagation for the full transport system. All pairs below
# denote (real, imaginary). Directions 0,1 correspond to U,V.
E,ru,rv,lu,lv,ruu,rvv=s.symbols('E ru rv lu lv ruu rvv',real=True)
U=s.Matrix(s.symbols('U1 U2',real=True))
V=s.Matrix(s.symbols('V1 V2',real=True))
psi=s.Matrix([x,y])
I=s.Matrix([[0,-1],[1,0]])


def im(z,b):
    return z[1]*b[0]-z[0]*b[1]


ruv=-ru*rv/r+E*(-1+Q**2/r**2+m*m*r*r*w)/(4*r)
luv=2*ru*rv/r**2+E*(1-2*Q**2/r**2)/(2*r**2)-2*U.dot(V)
G=-(rv*U+ru*V)/r-E*m*m*psi/4
DuV=G+e*E*Q*I*psi/(4*r**2)
DvU=G-e*E*Q*I*psi/(4*r**2)
check(2*ru*r*im(psi,V)+r**2*(im(U,V)+im(psi,DuV))
      +2*rv*r*im(psi,U)+r**2*(im(V,U)+im(psi,DvU)))
for along,other,lap,same,Z,otherZ,sign in (
    (ru,rv,lu,ruu,U,DvU,-1),
    (rv,ru,lv,rvv,V,DuV,+1),
):
    changes={r:along,along:same,other:ruv,E:E*lap,x:Z[0],y:Z[1],
             Q:sign*e*r*r*im(psi,Z)}
    constraint=same-lap*along+r*Z.dot(Z)
    transport=sum(s.diff(ruv,k0)*d0 for k0,d0 in changes.items())
    transport+=-luv*along-lap*ruv+other*Z.dot(Z)+2*r*Z.dot(otherZ)
    check(transport+other*constraint/r)
print("Maxwell compatibility and both Raychaudhuri transport identities hold.")
