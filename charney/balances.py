"""Exact Fourier checks of the contour identity at a nonstationary scalar jet.
These are consistency tests, not examples of distinct complete solutions."""
import sympy as s
X,Y=s.symbols('X Y',nonzero=True)
I=s.I
# X=exp(ix), Y=exp(is); s=z+G(x). Area is unchanged in (x,s).
def sin(k):return (k-1/k)/(2*I)
def cos(k):return (k+1/k)/2
def simple(a):return s.expand(a)
def ds(a):return simple(I*Y*s.diff(a,Y))
def dx0(a):return simple(I*X*s.diff(a,X))
def dx(a):return simple(dx0(a)+Gx*ds(a))
def grad(a):return s.Matrix([dx(a),ds(a)])
def J(v):return s.Matrix([-v[1],v[0]])
def adv(v,w):return s.Matrix([simple(v.dot(grad(a))) for a in w])
def lap(a):return simple(dx(dx(a))+ds(ds(a)))
def avg(a):return simple(a).coeff(X,0).coeff(Y,0)

G=sin(X)+cos(X**2)/3
Gx=dx0(G)
g=s.Matrix([Gx,1])
b=J(g)
H=dx0(Gx)
A=simple(b.dot(b))
phi=cos(X)*sin(Y**2)+cos(X**2)*cos(Y)+sin(X/Y)/2
U=J(grad(phi))
f=sin(Y)+cos(Y**2)/2
w=(f*b).applyfunc(simple)
zeta=simple(dx(w[1])-ds(w[0]))
assert simple(zeta-ds(f)*A-f*H)==0
assert simple(dx(U[0])+ds(U[1]))==0
assert simple(dx(w[0])+ds(w[1]))==0

for r in (3,5):
    nu=s.Rational(2,3)
    kappa=nu*(r-1)
    mu=s.Rational(5,7)
    St=simple(kappa*H-U.dot(g))
    wt=-adv(w,U)-adv(U,w)+nu*w.applyfunc(lap)-mu*w
    eta=simple(f**r)
    test=b*eta
    assert simple(dx(test[0])+ds(test[1]))==0
    test_t=ds(eta)*St*b+eta*J(grad(St))
    lhs=avg(wt.dot(test)+w.dot(test_t))
    diss=avg(f**(r-1)*zeta**2)
    E=avg(A*f**(r+1))
    rhs=-nu*r*diss-mu*E
    assert lhs==rhs
    # Compute the change of P paired with f^(r+1), keeping f fixed.
    Pt=avg(2*f**(r+1)*g.dot(grad(St))+ds(f**(r+1))*St*A)
    assert Pt!=0 and avg(w.dot(test_t))!=0
    # Check the exact stretching split, for the same instantaneous flow pair.
    # vartheta=z-S=-G;  w dot grad(vartheta)=w_z.
    residual=U+s.Matrix([0,3*G])
    assert avg(w.dot(adv(w,U))-w.dot(adv(w,residual)))==3*avg(w[1]**2)>0
    print('r',r,'projected time derivative',lhs,'square',diss,'P_t term',Pt)
