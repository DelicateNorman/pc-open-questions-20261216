"""Symbolic residual, independent infinite-range bound, phase-space checks."""
import sympy as sp
from flint import arb, ctx

def profile():
    x,b,n,q=sp.symbols('x b n q',positive=True)
    y=x**2-1
    G=sp.sqrt(y)/x
    u=G*(1-b**2/y**2)**2
    # Original radius equation after r=nx, multiplied by n^2 x^2
    res=x**2*u.diff(x,2)+x*u.diff(x)+(n*n*y-n*n*x**2*u**2)*u
    poly=sp.cancel(res*y**2/G)
    v=sp.cancel(q*poly.subs(x,sp.sqrt(1+b/q)))
    L=(1-q*q)**2
    target=(n**2*b**3*sum((1-q*q)**j for j in range(4))-2*b-q)*L+32*q*(b+q)**2*(2*q*q-1)
    assert sp.cancel(v-target)==0
    P=sp.Poly(target.subs(n**2,4/b**3).subs(b,sp.Rational(1,10)),q)
    assert P.count_roots(0,1)==0 and P.eval(0)>0
    print('profile residual exact; Sturm: zero roots on [0,1] at b=1/10, n^2 b^3=4')
    print('25 P:',(25*P).as_expr())

def tail():
    ctx.prec=224
    r=arb(1)/320
    b=arb(1)/29
    assert 320**2>4*29**3
    ans=(1+2*b)/2+(9+2*b)*r
    for j in range(7):
        y=2*b+arb(2*j)/7
        e=4*b**2/y
        h=(1+2/(7*(1+y))).log()/2
        for i in range(64):
            t=arb(i)/32
            # sqrt(4t^2+F^2)-2t decreases, 2t-t^2 peaks at 1.
            F=y-e
            peak=arb(i+1)/32 if i<32 else t
            R=(4*t**2+F**2).sqrt() if j or i else arb(0)
            for v in (e-F+R-2*t+peak*(2-peak), e-F-t*t-R):
                a=v.upper()
                assert a.is_finite()
                if a>0:
                    ans+=2*(arb(1)/32+r)*(r+h*a.sqrt()/arb.pi())
                else:
                    assert a<=0
    print('alternate tail bound incl. 1/n:',ans)
    assert ans<1

def limit():
    import math
    from scipy.integrate import quad
    def phase(y):
        def integrand(t):
            # Rationalize the difference at the edge of the negative region.
            z=t*t*(4-2*y-t*t)/(math.hypot(y,2*t)+y+t*t)
            return math.sqrt(max(0,z))
        return quad(integrand,0,math.sqrt(4-2*y),epsabs=2e-11,epsrel=1e-11)[0]/(1+y)
    numeric=.5+quad(phase,0,2,epsabs=3e-11,epsrel=1e-11)[0]/math.pi
    ctx.prec=224
    r=arb(3).sqrt()
    exact=1-r/2+((2+r)/2).log()
    print('closed form:',exact,'direct quadrature:',numeric)
    assert abs(float(exact)-numeric)<5e-10
    assert arb('0.75778531258')<exact<arb('0.75778531259')

if __name__=='__main__':
    profile()
    tail()
    limit()
