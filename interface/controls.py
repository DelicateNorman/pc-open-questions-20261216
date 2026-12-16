"""Algebraic and boundary controls. SymPy 1.14.0 and python-flint 0.9.0."""
import sympy as sp
from flint import ctx,arb
from verify import trials,angular


def check_algebra():
    a,b,d,s = sp.symbols('a b d s',positive=True)
    harmonic = lambda x,y: 2*x*y/(x+y)
    # Piecewise linear residual in the compact length coordinate.
    l,r,h = sp.symbols("l r h")
    sol = sp.solve([h-l*a,h+r*b,r-l-2*s],(l,r,h),dict=True)[0]
    assert sp.cancel(sol[h]+s*harmonic(a,b))==0
    # Replacing the harmonic mean by the arithmetic one changes the jump.
    wrong = s*(a+b)/2*(1/a+1/b)
    assert sp.factor(wrong-2*s-s*(a-b)**2/(2*a*b))==0
    gap = harmonic(a,b)-harmonic(a-d,b-d)-d
    assert sp.factor(gap-d*(a-b)**2/((a+b)*(a+b-2*d)))==0
    x,y,t = sp.symbols('x y t',positive=True)
    assert sp.factor(2*(t**2*x+(1-t)**2*y)-harmonic(x,y)
                     -2*(t*x-(1-t)*y)**2/(x+y))==0
    # Angular kernel identity before integration, and its two energy terms.
    u,z = sp.symbols('u z',positive=True)
    f = u**2/(u**2+y**2)
    flux = 2*u**3*(1-u**2)/(u**2+y**2)**2
    assert sp.cancel(2*f-sp.diff((1+y*y)*sp.diff(f,y),y)+sp.diff(flux,u))==0
    Z = (1-z**2)*sp.integrate(u*(u+2*z)/(u+z)**2,(u,z,1))
    H = (1-z**2)*z/2
    assert sp.cancel(Z+H-(1-z))==0
    mass = 2*sp.integrate(u/(u+1),(u,0,1))/3
    assert sp.simplify(mass-2*(1-sp.log(2))/3)==0
    print('matching, wrong-jump residual, gap, variational and kernel identities passed')


def check_numbers():
    # At t=4 the resolvent reduces to pi^2/16 by half-integer gamma values.
    _,K,L,M = angular([0,4])
    assert K[0,1].overlaps(arb.pi()**2/16)
    assert L[0,0].overlaps(2*(1-arb(2).log())/3)
    assert M[0,0]>L[0,0]**2
    # Different poles and precision. Intervals must nest inside the coarse
    # original bounds and have a nonempty intersection with the fine bounds.
    lo,hi = trials(8,[0,2,7,23,150,900])
    assert lo>arb('0.16376') and hi<arb('0.17365')
    assert lo<arb('0.1684178') and hi>arb('0.1683837')
    print('alternate poles',lo.str(12),hi.str(12))
    for args in [(-1,[0]),(1,[]),(2,[1,3]),(2,[0,4,4]),(2,[0,2,1]),(1,[0,2.0])]:
        try:
            trials(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    print('six bad trial specifications rejected')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('enable assertions')
    check_algebra()
    with ctx.workprec(512):
        check_numbers()
