"""Interval test of a proposed discrepancy. May be very expensive or inconclusive."""
from fractions import Fraction as Q
from functools import cache
from itertools import product
from math import prod
from flint import acb, arb, ctx
from verify import ode, real


def ball(r):
    if not (r.is_finite() and r>=0):
        raise ArithmeticError("bad radius")
    return arb(0,r.upper())


def value(k,p,q,mu):
    # Original, untransformed hypergeometric formula for a single vertex.
    m = acb(0,real(mu))
    R = k*k+p*p+q*q
    z = acb(real(4*p*p*q*q/(R*R)))
    f = z.hypgeom_2f1((2*m+3)/4,(2*m+5)/4,m+1)
    amp = 2*(m+acb(3)/2).gamma()/(arb.pi().sqrt()*(1+m).gamma())
    return amp*real(k)*acb(real(p*q/R))**m*f/(real(R)*real(R).sqrt())


def kernel(k,p):
    # Keep the exact rational comparison to avoid a removable singularity.
    a,b,c = p
    g = prod(u*u+v*v for u,v in zip(k,(b+c,c+a,a+b)))
    n = (a+b)*(b+c)*(c+a)+sum(v*u*u for u,v in zip(k,p))
    root = real(g).sqrt()
    w = real(n)/root
    if n*n==g:
        f = arb(1)
    elif n*n<g:
        f = w.acos()/real(1-n*n/g).sqrt()
    else:
        f = w.acosh()/real(n*n/g-1).sqrt()
    return real(a*b*c)*f/(4*arb.pi()*root)


def outer(k,mu,lo,hi):
    m,M = min(k),max(k)
    B = real(1+4*mu**2).sqrt()
    absolute = 3*arb.pi()**2 * B**3 * real(M**3/m**6) / 4
    fraction = min(Q(1),2*lo/m+81*m*m/(8*hi*hi))
    return absolute*real(fraction)


def spectral(k,mu,depth,subdivisions):
    """k, mu positive Fractions. Each octave about min(k) gets equal subdivisions."""
    k,mu = tuple(map(Q,k)),Q(mu)
    if len(k)!=3 or min(k)<=0 or 2*max(k)>=sum(k) or mu<=0:
        raise ValueError("need a strict triangle and positive mu")
    if type(depth)!=int or type(subdivisions)!=int or min(depth,subdivisions)<1:
        raise ValueError("need positive integral depth and subdivisions")
    m = min(k)
    points = [m*Q(2)**j*(1+Q(i,subdivisions)) for j in range(-depth,depth)
              for i in range(subdivisions)]+[m*2**depth]
    n = len(points)-1
    center = [(a+b)/2 for a,b in zip(points,points[1:])]
    width = [real(b-a) for a,b in zip(points,points[1:])]
    B = real(1+4*mu*mu).sqrt()
    C = real(Q(9,4)+mu*mu).sqrt()
    sides = [(1,2),(2,0),(0,1)]
    @cache
    def component(K,j,l):
        gap = max(0,points[j]-points[l+1],points[l]-points[j+1])
        upper = B*real(K)/(real(K*K+(points[j]+points[l])**2).sqrt()*real(K*K+gap*gap))
        # sqrt(p*q)/sqrt(K^2+(p+q)^2) <= min(1/2,sqrt(p_hi*q_hi)/K).
        ratio = min(arb(1)/2,(real(points[j+1]*points[l+1]).sqrt()/real(K)).upper())
        return value(K,center[j],center[l],mu),upper*ratio
    slopes = [[real((1+2*mu)/points[j])+C*real(1/k[a]+1/k[b])
               for j in range(n)] for a,b in sides]
    total = arb(0)
    fac = 16*arb.pi()**2
    for idx in product(range(n),repeat=3):
        f = acb(1)
        bound = fac/8
        for K,(a,b) in zip(k,sides):
            v,e = component(K,idx[a],idx[b])
            f *= v
            bound *= e
        mid = fac*kernel(k,tuple(center[j] for j in idx))*f.real
        if not mid.is_finite():
            raise ArithmeticError("increase precision")
        error = bound*sum(row[j]*width[j] for row,j in zip(slopes,idx))/2
        area = (mid+ball(error)).intersection(ball(bound))
        total += prod(width[j] for j in idx)*area
    return total+ball(outer(k,mu,points[0],points[-1]))


def compare(momenta,mu,depth=3,subdivisions=1,terms=850,bits=320):
    if any(isinstance(x,float) for x in (*momenta,mu)):
        raise ValueError("rational inputs required")
    k,mu = tuple(map(Q,momenta)),Q(mu)
    if mu<=0:
        raise ValueError("mu must be positive")
    with ctx.workprec(bits):
        a = ode(k,mu,terms,bits)
        b = spectral(k,mu,depth,subdivisions)
        if not (a.is_finite() and b.is_finite()):
            raise ArithmeticError("nonfinite enclosure")
        return a,b,"INCONCLUSIVE" if a.overlaps(acb(b)) else "DISJOINT"


if __name__=='__main__':
    a,b,status = compare((1,1,1),'0.5',depth=5,subdivisions=2)
    print('ODE',a.str(16),'spectral',b.str(8),status)
