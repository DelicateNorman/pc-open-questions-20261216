"""Independent polynomial check by restriction to an implicit curve, using SymPy."""
import sympy as s
from math import factorial,prod
x,z=s.symbols('x z')
S1=z+x*z+x**2+z**3+x**2*z
S2=x+z+2*x*x*z+2*z*z
P=x*z**2+x*x*z+z**4

def grad(h):return s.Matrix([h.diff(x),h.diff(z)])
def rot(a):return s.Matrix([-a[1],a[0]])
def lap(h):return h.diff(x,2)+h.diff(z,2)
def curl(v):return v[1].diff(x)-v[0].diff(z)
def flat(v):return v.subs({x:0,z:0})

def restrict(S,axis=False):
    # S(x,Z(x))=0. Reverse x,z roles if needed for a horizontal normal.
    r,y=(z,x) if axis else (x,z)
    den=flat(S.diff(y))
    assert den!=0 and flat(S)==0
    Z=0
    def trim(p):
        return s.rem(p,r**8,r)
    def substitute(f):
        p=0
        for h in s.Poly(f,y).all_coeffs():
            p=trim(p*Z+h)
        return s.expand(p)
    for j in range(1,8):
        Z-=r**j*substitute(S).coeff(r,j)/den
    assert substitute(S)==0
    def column(f):
        t=substitute(f)
        return s.Matrix([t.coeff(r,j) for j in range(8)])
    # Changing derivatives to Taylor coefficients changes the determinant by this factor.
    return column,den**28*prod(factorial(j) for j in range(8))

def by_curve(S,P,nu,kappa,axis=False):
    # Use the raw vorticity residual, not the expanded columns or the transport solve.
    g=grad(S)
    b=rot(g)
    v=rot(grad(P))
    H=lap(S)
    St=kappa*H-v.dot(g)
    def adv(v,w):return w.jacobian([x,z])*v
    def linear(j):
        a=S**j/factorial(j)
        aS=S**(j-1)/factorial(j-1) if j else 0
        w=a*b
        wt=aS*St*b+a*rot(grad(St))
        return curl(wt+adv(w,v)+adv(v,w))-nu*lap(curl(w))
    B=adv(b,b)
    col,scale=restrict(S,axis)
    cols=[curl(S*b),curl(b),*(linear(j) for j in (3,2,1,0)),curl(S*B),curl(B)]
    return scale*s.Matrix.hstack(*(col(f) for f in cols)).det()

def leading(S):
    # Separate determinants for AH and grad(S) dot grad(A).
    g=grad(S)
    b=rot(g)
    v=rot(grad(P))
    H,A=lap(S),g.dot(g)
    Y=v.jacobian([x,z])*b
    col,scale=restrict(S)
    data=[A,H,A**2,A*H,g.dot(grad(A)),b.dot(Y),curl(Y),b.dot(grad(A)),b.dot(grad(H))]
    t=s.Matrix.hstack(*(col(f) for f in data))
    return [scale*t[:,[0,1,2,k,5,6,7,8]].det() for k in [3,4]]

if __name__=='__main__':
    rows=s.Matrix([leading(S) for S in [S1,S2]])
    print('implicit-curve witnesses:',rows.tolist())
    print('witness determinant:',rows.det())
    assert rows.det()!=0
    for S in [S1,S2]:
        print('full residual at unit parameters:',by_curve(S,P,1,1))
