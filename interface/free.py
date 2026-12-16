"""Independent enclosure of free-field controls in Kusuki et al. (S4)-(S9).
Python 3.12, python-flint 0.9.0. Coefficients, not divided by central charge.
"""
from flint import arb, acb, ctx


def mode(s,bose,variance):
    if s.is_zero():
        return arb(0)
    if not (0<s and s<=1):
        raise ValueError('bad transmission amplitude')
    sig = 1 if bose else -1
    def integrand(x,analytic):
        if s==1:
            E = 2*x
        else:
            u = (x.sinh() if bose else x.cosh())/s
            E = 2*(u+(u*u+sig).sqrt(analytic)).log(analytic)
        q = (-E).exp()
        norm = 1-sig*q
        if variance:
            return E*E*q/(norm*norm)
        return -sig*norm.log(analytic)+E*q/norm

    eps,M = arb(2)**-95,arb(46)
    raw = acb.integral(integrand,eps,M,abs_tol=arb(2)**-93,rel_tol=arb(2)**-93)
    tail = eps*(2-eps.log())+(8*M*M+8*M+4)*(-2*M).exp()
    if not (raw.is_finite() and raw.imag.contains(0)):
        raise ArithmeticError("quadrature failed")
    return 6*(raw.real+arb(0,tail.upper()))/arb.pi()**2


def check():
    for s in (arb(0),arb(1)/16,arb(3)/5,arb(999)/1000,arb(1)):
        SB,CB,SF,CF = [mode(s,b,v) for b in (True,False) for v in (False,True)]
        assert all(w.rad()<arb('1e-22') for w in (SB,CB,SF,CF))
        assert (SB+SF).overlaps(3*s/2) and (CB+CF).overlaps(3*s*(2-s)/2)
        if 0<s<1:
            assert CB>SB and CF>SF
            # Basu and Jejjala (S117)-(S120): the transport upper bound has
            # opposite signs in these two examples.
            assert CB*s*s<SB*SB and CF*s*s>SF*SF
        else:
            assert SB.overlaps(s) and CB.overlaps(s)
            assert SF.overlaps(s/2) and CF.overlaps(s/2)
        print('s',s.str(6),'B,F gaps',(CB-SB).str(12),(CF-SF).str(12))
    for bad in (arb(-1)/5,arb(101)/100):
        try:
            mode(bad,True,False)
        except ValueError:
            continue
        raise AssertionError('accepted an amplitude outside the stated range')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("enable assertions")
    with ctx.workprec(176):
        check()
