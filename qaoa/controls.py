"""Two-site Bloch reduction, arbitrary-angle controls and independent cross-checks."""
from collections import defaultdict
from fractions import Fraction as Q
from flint import arb, acb, ctx
from paths import compare, angle
from partitions import angles
from verify import Certificate


def two_sites(q,gamma,beta):
    # Dictionaries are coefficients of exp(i*r*J), Var(J)=1/q.
    factor = 1 if q%2 else 2
    x,y,z = {Q(0):acb(1)},{},{}
    i = acb(0,1)
    for g,b in zip(gamma,beta):
        u,v = defaultdict(acb),defaultdict(acb)
        for r in x.keys()|y.keys():
            for sign in (-1,1):
                h = (x.get(r,0)+sign*i*y.get(r,0))/2
                target = r+sign*2*Q(g)
                u[target] += h
                v[target] -= sign*i*h
        c,s = (2*factor*angle(b)).cos(),(2*factor*angle(b)).sin()
        x = u
        y,z = ({r:c*v.get(r,0)-s*z.get(r,0) for r in v.keys()|z.keys()},
               {r:s*v.get(r,0)+c*z.get(r,0) for r in v.keys()|z.keys()})
    expectation = sum(w*i*angle(r)/q*(-angle(r*r)/(2*q)).exp() for r,w in z.items())
    assert expectation.imag.contains(0)
    return expectation.real/factor


def agree(x,y):
    assert x.overlaps(y) and x.rad()<arb('1e-23') and y.rad()<arb('1e-23'),(x,y)


def check():
    # Generate the angles independently of Certificate, then start from spin paths.
    count = 0
    for q in range(2,33):
        t,theta = angles(q)
        cert = Certificate(q)
        for n in range(1,6):
            finite,limit,order = compare(q,n,[t.sqrt()/2],[theta/2],bits=256)
            agree(limit,cert.limit)
            agree(finite,cert.evaluate(1/arb(n),min(n,q)))
            assert order=='below'
            count += 1
    print('path vs occupancy and limit:',count,'cases',flush=True)
    count = 0
    for q in (2,3,6,9):
        for g,b in [(('0.3','0.6'),('0.5','0.24')),
                    (('0.3','-0.1'),('0','0.25')),
                    (('0.2','-0.6','0.3'),('0.4','0.25','-0.1'))]:
            finite,limit,_ = compare(q,2,g,b)
            agree(finite,two_sites(q,g,b))
            if b[0]=='0':
                f0,z0,_ = compare(q,2,['0.2'],['0.25'])
                agree(finite,f0)
                agree(limit,z0)
            count += 1
    print('two-site Gaussian Bloch vs paths:',count,'cases including collapsed layers')
    # Suboptimal angles cannot serve as a counterexample to the conjecture.
    f,v,order = compare(2,2,[1],[arb.pi()/8])
    assert order=='above' and v<Certificate(2).limit
    agree(f/v,arb(1).exp()/2)
    print('suboptimal control:',order,'ratio', (f/v).str(14))
    a,z,order = compare(2,3,[0,0],['0.4','0.5'])
    assert order=='inconclusive' and a.contains(0) and z.contains(0)
    for args in [(1,1,[1],[1]),(2,0,[1],[1]),(2,4,[],[]),(2,4,[1],[1,2]),
                 (2,1,[.5],[1]),(2,1,[1],[arb('nan')])]:
        try:
            compare(*args)
        except ValueError:
            continue
        raise AssertionError(args)
    print('zero-angle tie and six input rejections passed')


if __name__=='__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    with ctx.workprec(256):
        check()
