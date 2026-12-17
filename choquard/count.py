"""Exact two-site stress test of the degree signs, not a continuum model theorem."""
import sympy as s

# R v = (C v^p) v^(p-1), p=3/2; powers and last multiplication componentwise.
# v=(m,m*x^2)>0. The first row solves for m, the second gives the polynomial P.
x=s.symbols('x',positive=True)
b=s.Rational(1,16)
a=s.Rational(1,2)
for ell,expected in [(s.Rational(1,8),[-1,1,-1]),(s.Rational(7,17),[0]),(a,[-1])]:
    R=s.Matrix([[1+ell,-ell],[-ell,1+ell]])
    C=s.Matrix([[1,b],[b,1]])
    m=(1+ell-ell*x**2)/(1+b*x**3)
    P=s.expand(((1+ell)*x*x-ell)*(1+b*x**3)-(1+ell-ell*x*x)*(x**3+b)*x)
    roots=s.intervals(P,inf=0,eps=s.Rational(1,10**10))
    # Direct Hessian from energy in independent amplitude variables.
    y,z=s.symbols('y z',positive=True)
    v=s.Matrix([y,z])
    w=v.applyfunc(lambda h:h**(1+a))
    action=v.dot(R*v)/2-w.dot(C*w)/(2*(1+a))
    L=s.hessian(action,(y,z)).subs({y:m,z:m*x**2})
    # On positive amplitudes sqrt(m)^2=m; the mixed term is sqrt(m)*x*sqrt(m).
    L=L.applyfunc(lambda t:s.cancel(s.powdenest(t,force=True)))
    B=R-a*m*s.diag(1+b*x**3,(x**3+b)/x)
    D=(1+a)*m*s.diag(1,x)*C*s.diag(1,x)
    assert (L-B+D).applyfunc(s.cancel)==s.zeros(2)
    def sign_at(expr,l,r):
        expr=s.cancel(expr)
        if l==r:return int(s.sign(expr.subs(x,l)))
        for f in s.fraction(expr):
            if f.has(x):
                assert f.subs(x,l)*f.subs(x,r)!=0 and s.Poly(f,x).count_roots(l,r)==0
        return int(s.sign(expr.subs(x,(l+r)/2)))
    signs=[]
    for (l,r),mult in roots:
        assert sign_at(m,l,r)==sign_at(B[0,0],l,r)==sign_at(B.det(),l,r)==1
        signs.append(sign_at(L.det(),l,r))
        assert (mult==1 and signs[-1]!=0) or (mult==3 and signs[-1]==0)
    print('coupling',ell,'positive multiplicities',[k for _,k in roots],'degrees (0 marks singular)',signs)
    assert expected==signs
    if 0 not in signs:assert sum(signs)==-1
