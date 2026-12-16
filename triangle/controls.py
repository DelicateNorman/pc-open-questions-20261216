"""Independent integral identities, label symmetries and failure controls."""
from fractions import Fraction as Q
from itertools import permutations
from flint import arb, acb, ctx
from verify import ode, real
from enclose import kernel, value, compare, ball


def angular(k,p,q,mu):
    # Chen et al. (C.3), paired angles to truncate at just one endpoint.
    k,p,q,mu = map(real,(k,p,q,mu))
    m = acb(0,mu)
    def f(t,analytic):
        u = k*k+p*p+q*q
        v = 2*p*q*t.cos()
        return t.sin().pow(2*m,analytic)*sum((u+j*v).pow(-1.5-m,analytic) for j in (1,-1))
    eps = arb(2)**-120
    mid = acb.integral(f,eps,arb.pi()/2,abs_tol=arb(2)**-126)
    rem = ball(2*eps/k**3)
    return (2*m+1)*k*acb(p*q)**m/arb.pi()*(mid+acb(rem,rem))


def feynman(k,p):
    # (B.7), xi=t/(1-t); multiply I_Delta by p1*p2*p3.
    a,b,c = [real((k[i]**2+p[j]**2+p[l]**2)/(2*p[j]*p[l]))
             for i,j,l in [(0,1,2),(1,2,0),(2,0,1)]]
    def f(t,analytic):
        s = 1-t
        d = (t*t+2*a*t*s+s*s).sqrt(analytic)
        return 1/(d*(d+c*t+b*s))
    return acb.integral(f,0,1)/(16*arb.pi())


def agree(x,y):
    assert x.overlaps(y) and x.rad()<arb('1e-31') and y.rad()<arb('1e-31'),(x,y)


def controls():
    k = tuple(map(Q,('1','1.2','0.9')))
    for ps in [(1,2,3),('0.1',4,'0.7'),(10,10,10)]:
        p = tuple(map(Q,ps))
        agree(feynman(k,p),acb(kernel(k,p)))
        for mu in (Q(1,2),Q(2)):
            agree(angular(k[0],p[0],p[1],mu),value(k[0],p[0],p[1],mu))
    print('3 Feynman kernels and 6 angular vertex comparisons passed',flush=True)

    ref = ode(k,1,bits=320)
    agree(ref,ode(k,1,terms=1000,bits=384))
    assert ref.imag.contains(0)
    for s in permutations((10,12,9)):
        agree(1000*ode(s,-1,terms=1000,bits=384),ref.conjugate())
    assert not ref.real.contains(arb('-0.037917778468148'))
    print('6 permutations with scaling and reflection; perturbed target excluded')
    cases = [
        ((1,1,2),1,{}), ((0,1,1),1,{}), ((1,1,3),1,{}), (k,0,{}),
        (k,-1,{}), (k,0.5,{}), (k,1,{'terms':3}), (k,1,{'depth':0})]
    for shape,mu,settings in cases:
        try:
            compare(shape,mu,**settings)
        except (ArithmeticError,ValueError):
            continue
        raise AssertionError((shape,mu,settings))
    print('8 invalid or insufficient requests rejected')
    a,b,status = compare((1,1,1),'0.5',depth=5,subdivisions=2)
    assert status=='INCONCLUSIVE' and a.overlaps(acb(b)) and not (a+20).overlaps(acb(b))
    print('Coarse enclosure',b.str(8),status,'; artificial shift by 20 excluded')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError("Enable assertions")
    with ctx.workprec(184):
        controls()
